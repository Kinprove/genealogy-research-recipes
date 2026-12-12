"""Exercise real Hermes discovery and skill reads in a disposable profile.

Run with the pinned Hermes runtime on PYTHONPATH and its Python interpreter.
No existing Hermes profile is read or changed.
"""

import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(os.environ.get("HERMES_PLUGIN_ROOT", Path(__file__).resolve().parents[1]))
PLUGIN = "genealogy-research-recipes"
QUALIFIED_SKILL = f"{PLUGIN}:{PLUGIN}"


def check_topic_delivery(expected_skill, skill_view):
    # A release rebuild uses today's checker against the tagged plugin. Older
    # snapshots contain recipe rows directly and predate the inline budget.
    text = expected_skill.read_text(encoding="utf-8")
    catalog = text.partition("<!-- recipe-catalog:start -->")[2].partition("<!-- recipe-catalog:end -->")[0]
    if (not (expected_skill.parent / "references").exists()
            and "references/" not in catalog
            and re.search(r"(?m)^- `recipes/[a-z0-9-]+\.md` — ", catalog)):
        return

    # CI pins the pre-consolidation runtime. Newer Hermes releases group both in tools.results.
    if importlib.util.find_spec("tools.results") is None:
        from tools.budget_config import budget_for_context_window
        from tools.tool_result_storage import maybe_persist_tool_result
    else:
        from tools.results import budget_for_context_window, maybe_persist_tool_result

    budget = budget_for_context_window(1_000_000)

    def inline(relative=None):
        raw = skill_view(QUALIFIED_SKILL, file_path=relative)
        delivered = maybe_persist_tool_result(raw, "skill_view", "catalog-test", config=budget)
        assert raw == delivered, f"Truncated or persisted result for {relative or 'SKILL.md'}"
        response = json.loads(delivered)
        assert response.get("success"), relative
        return response

    main_view = inline()
    topics = re.findall(r"(?m)^- \[[^]]+\]\((references/[a-z0-9-]+\.md)\)", main_view["content"])
    assert len(topics) == 10 and sorted(topics) == sorted(main_view["linked_files"]["references"])
    for topic in topics:
        page = inline(topic)["content"]
        assert page == (expected_skill.parent / topic).read_text(encoding="utf-8"), topic
        target = re.search(r"(?m)^- `(recipes/[a-z0-9-]+\.md)` — ", page)[1]
        served = json.loads(skill_view(QUALIFIED_SKILL, file_path=target))
        assert served["content"] == (expected_skill.parent / target).read_text(encoding="utf-8"), target


def main():
    with tempfile.TemporaryDirectory(prefix="kinprove-hermes-test-", dir=os.environ.get("TMPDIR")) as directory:
        home = Path(directory).resolve()
        package = home / "plugins" / PLUGIN
        package.mkdir(parents=True)
        for name in ("plugin.yaml", "__init__.py"):
            shutil.copy2(ROOT / name, package / name)
        shutil.copytree(ROOT / "skills", package / "skills")
        (home / "config.yaml").write_text(
            f"plugins:\n  enabled: [{PLUGIN}]\n  disabled: []\n"
            "skills:\n  external_dirs: []\n"
            "security:\n  allow_lazy_installs: false\n",
            encoding="utf-8",
        )
        # A colliding bare name must remain a separate, user-owned skill.
        local_skill = home / "skills" / PLUGIN / "SKILL.md"
        local_skill.parent.mkdir(parents=True)
        local_skill.write_text(
            f"---\nname: {PLUGIN}\ndescription: Local collision fixture.\n---\n\n"
            "Local fixture, not the plugin bundle.\n",
            encoding="utf-8",
        )
        os.environ["HERMES_HOME"] = str(home)
        os.environ["HERMES_SAFE_MODE"] = "0"

        # Import only after the temporary profile is selected.
        from hermes_cli.plugins import get_plugin_manager
        from tools.skills_tool import skill_view, skills_list

        manager = get_plugin_manager()
        manager.discover_and_load()
        registered = manager.find_plugin_skill(QUALIFIED_SKILL)
        expected_skill = package / "skills" / PLUGIN / "SKILL.md"
        assert registered == expected_skill, "Native discovery did not register the bundled skill"
        listing = json.loads(skills_list())
        assert listing.get("success"), listing
        assert QUALIFIED_SKILL in {item["name"] for item in listing["skills"]}, listing
        skill = json.loads(skill_view(QUALIFIED_SKILL, preprocess=False))
        assert skill.get("success"), skill
        assert expected_skill.read_text(encoding="utf-8") in skill["content"], "Wrong skill contents"

        check_topic_delivery(expected_skill, skill_view)

        for relative in (
            "recipes/ai-for-dna-research.md",
            "sources/ai-for-dna-research.md",
            "scripts/lookup_beider_name.py",
        ):
            served = json.loads(skill_view(QUALIFIED_SKILL, file_path=relative, preprocess=False))
            assert served.get("success"), served
            assert served["content"] == (expected_skill.parent / relative).read_text(encoding="utf-8"), relative

        bare = json.loads(skill_view(PLUGIN, preprocess=False))
        assert bare.get("success"), bare
        assert bare["content"] == local_skill.read_text(encoding="utf-8"), "Plugin replaced the bare skill"
        assert {path.name for path in (home / "skills").iterdir()} == {PLUGIN}, "Plugin copied skills into the user tree"

        lookup = subprocess.run(
            [sys.executable, "-B", str(expected_skill.parent / "scripts" / "lookup_beider_name.py"), "--sex", "male", "--name", "Гершель"],
            cwd=home,
            capture_output=True,
            text=True,
            check=True,
            timeout=30,
        )
        assert json.loads(lookup.stdout)["status"] == "found", "Bundled resource lookup failed"
        print("PASS: native discovery, listing, skill/recipe/source/script reads, bare-name isolation and offline Beider lookup")


class HermesRuntimeTests(unittest.TestCase):
    def test_only_inline_release_catalogs_skip_the_topic_budget(self):
        def read(*args, **kwargs):
            raise AssertionError("budget checked")

        with tempfile.TemporaryDirectory() as directory:
            skill = Path(directory) / "SKILL.md"
            row = "- `recipes/example.md` — Example"
            for body in (row, "", "- [DNA](references/dna.md)", row + "\n- [DNA](references/dna.md)"):
                skill.write_text(f"<!-- recipe-catalog:start -->\n{body}\n<!-- recipe-catalog:end -->\n")
                if body == row:
                    check_topic_delivery(skill, read)
                else:
                    with self.assertRaisesRegex(AssertionError, "budget checked"):
                        check_topic_delivery(skill, read)
            skill.write_text(f"<!-- recipe-catalog:start -->\n{row}\n<!-- recipe-catalog:end -->\n")
            (skill.parent / "references").mkdir()
            with self.assertRaisesRegex(AssertionError, "budget checked"):
                check_topic_delivery(skill, read)

    def test_native_bundle_access_and_namespace_isolation(self):
        main()


if __name__ == "__main__":
    unittest.main()

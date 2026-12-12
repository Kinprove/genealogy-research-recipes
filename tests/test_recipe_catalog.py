"""Catalog invariants and mutation tests for the authoring/export boundary."""

import copy
import datetime as dt
import importlib.util
import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("recipe_catalog", ROOT / "scripts/recipe_catalog.py")
catalog = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(catalog)


class RecipeCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.today = dt.date.today()
        cls.items = catalog.load_catalog(today=cls.today)

    def setUp(self):
        self.metadata, self.body = copy.deepcopy(self.items[0])

    def assert_invalid(self, metadata, message, body=None):
        with self.assertRaisesRegex(catalog.CatalogError, message):
            catalog.validate_header(metadata, body or self.body, metadata["id"] + ".md", self.today)

    def test_every_recipe_has_a_valid_header_and_both_outputs_are_current(self):
        files = list((ROOT / catalog.SKILL_PATH / "recipes").glob("*.md"))
        self.assertEqual(len(self.items), len(files))
        for path, expected in catalog.generated_files(ROOT, self.items):
            self.assertEqual(path.read_text(encoding="utf-8"), expected, f"run --write: {path}")

    def test_header_round_trip_preserves_unicode_lists_and_body(self):
        text = catalog.emit_recipe(self.metadata, self.body)
        self.assertEqual(catalog.parse_recipe(text), (self.metadata, self.body))

    def test_schema_rejects_missing_unknown_duplicate_and_malformed_fields(self):
        for field in ("scope", "guardrails", "capabilities", "checked"):
            m = copy.deepcopy(self.metadata)
            del m[field]
            self.assert_invalid(m, "header fields")
        for field in ("extra", "triggers"):  # triggers was retired: only scope.tasks routes
            m = copy.deepcopy(self.metadata)
            m[field] = ["a phrase"]
            self.assert_invalid(m, "header fields")
        for header in ('id: "one"\nid: "two"', 'id: [broken', 'id: plain-yaml'):
            with self.subTest(header=header), self.assertRaises(catalog.CatalogError):
                catalog.parse_recipe("---\n" + header + "\n---\n# Body\n")

    def test_schema_rejects_empty_rules_bad_ids_and_wrong_titles(self):
        for key, value, error in (("guardrails", [], "guardrails"), ("id", "../escape", "invalid id"),
                                  ("title", "Other title", "title differs")):
            m = copy.deepcopy(self.metadata)
            m[key] = value
            self.assert_invalid(m, error)

    def test_tasks_are_optional_and_add_to_the_summary(self):
        m = copy.deepcopy(self.metadata)
        m["scope"]["tasks"] = []
        catalog.validate_header(m, self.body, m["id"] + ".md", self.today)
        m["summary"] = "Route a birth, marriage or death by county, successor state and record type."
        # The whole summary, any case, and the summary cut at commas add nothing to route on.
        for task in (m["summary"].upper(), "marriage or death by county", "successor state and record type."):
            m["scope"]["tasks"] = [task]
            with self.subTest(task=task):
                self.assert_invalid(m, "task repeats the summary")
        m["scope"]["tasks"] = ["Search a county marriage register by the groom's parish"]
        catalog.validate_header(m, self.body, m["id"] + ".md", self.today)

    def test_every_guardrail_is_an_excerpt_of_the_body(self):
        m = copy.deepcopy(self.metadata)
        body = ("# " + m["title"] + "\n\nNever treat a title match as\nproof of the   contents. "
                "Keep unchecked cases.\n")
        m["guardrails"] = [{"id": "T-01", "text": "Never treat a title match as proof of the contents."}]
        catalog.validate_header(m, body, m["id"] + ".md", self.today)  # a line wrap and extra spaces
        for text in ("never treat a title match as proof of the contents.", "Never treat a title as proof."):
            m["guardrails"][0]["text"] = text
            with self.subTest(text=text):
                self.assert_invalid(m, "guardrail T-01 is not an excerpt", body)
        # Later guardrails are checked too, not only the first (core) rule.
        m["guardrails"] = [{"id": "T-01", "text": "Keep unchecked cases."},
                           {"id": "T-02", "text": "A rule the body never states."}]
        self.assert_invalid(m, "guardrail T-02 is not an excerpt", body)

    def test_summary_is_one_short_line_without_a_count(self):
        m = copy.deepcopy(self.metadata)
        m["summary"] = " ".join(["word"] * (catalog.SUMMARY_MAX_WORDS + 1)) + "."
        self.assert_invalid(m, "summary longer than")
        for opening in ("Eight practical Geni workflows.", "12 workflows for matches."):
            m["summary"] = opening
            with self.subTest(opening=opening):
                self.assert_invalid(m, "summary opens with a count")
        m["summary"] = "Use Geni for name variants and merges."
        catalog.validate_header(m, self.body, m["id"] + ".md", self.today)

    def test_router_prints_sections_groups_and_one_line_per_recipe(self):
        first = self.items[0]
        other = next(item for item in self.items if item[0]["router"]["section"] != first[0]["router"]["section"]
                     and item[0]["checked"] and item[0]["scope"]["tasks"])
        index = catalog.render_router(self.items)
        pages = catalog.render_topics(self.items)
        self.assertEqual(len(pages), 10)
        router = "\n".join(pages.values())
        for m, _ in self.items:
            route = m["router"]
            path = catalog.topic_path(route["section"])
            self.assertIn(f"]({path})", index)
            self.assertNotIn(f"recipes/{m['id']}.md", index)
            group = pages[path].split("## " + route["group"] + "\n")[1].split("\n## ")[0]
            self.assertIn(f"- `recipes/{m['id']}.md` — {m['summary']}\n", group)
        m = other[0]
        self.assertNotIn(m["guardrails"][0]["text"], router)
        self.assertNotIn(m["scope"]["tasks"][0], router)
        self.assertNotIn(str(m["checked"]), router)

    def test_related_groups_lead_to_the_target_row(self):
        pages = catalog.render_topics(self.items)
        for source, target in (("MyHeritage", "myheritage-dna-match-investigation"),
                               ("France, Belgium, the Netherlands and Switzerland", "ancien-regime-french-sephardic-records"),
                               ("Wars, persecution and displacement", "chechen-ingush-1944-deportation-records")):
            page = next(body for body in pages.values() if f"## {source}\n" in body)
            group = page.split(f"## {source}\n", 1)[1].split("\n## ", 1)[0]
            name, anchor = re.search(r"\]\(([a-z-]+\.md)#([a-z0-9-]+)\)", group).groups()
            self.assertIn(f"in `references/{name}`.", group)
            groups = pages["references/" + name].split("\n## ")[1:]
            dest = next(part for part in groups if catalog.heading_anchor(part.splitlines()[0]) == anchor)
            self.assertIn(f"`recipes/{target}.md`", dest)

    def test_renamed_source_group_cannot_silently_drop_a_cross_reference(self):
        items = copy.deepcopy(self.items)
        for metadata, _ in items:
            if metadata["router"]["group"] == "MyHeritage":
                metadata["router"]["group"] = "Renamed"
        with self.assertRaisesRegex(catalog.CatalogError, "missing cross-reference groups.*MyHeritage"):
            catalog.render_topics(items)

    def test_an_adjacent_topic_with_the_same_first_group_still_has_a_heading(self):
        items = copy.deepcopy(self.items[:2])
        for (metadata, _), section in zip(items, ("DNA", "Research method")):
            metadata["router"].update(section=section, group="Evidence")
        pages = catalog.render_topics(items)
        self.assertEqual(len(pages), 2)
        for page in pages.values():
            self.assertIn("\n## Evidence\n", page)

    def test_a_split_router_section_or_group_fails(self):
        m, body = copy.deepcopy(self.items[0])
        m["router"]["order"] = max(item[0]["router"]["order"] for item in self.items) + 1
        with self.assertRaisesRegex(catalog.CatalogError, "router section is split"):
            catalog.load_catalog(replacement=(m["id"] + ".md", catalog.emit_recipe(m, body)))
        m["router"]["section"] = "A section of its own"
        with self.assertRaisesRegex(catalog.CatalogError, "router group is split"):
            catalog.load_catalog(replacement=(m["id"] + ".md", catalog.emit_recipe(m, body)))

    def test_dangling_references_fail_in_body_and_handoff(self):
        for reference in ("[other](no-such-recipe.md)", "**`recipes/no-such-recipe.md`**",
                          "recipe **no-such-recipe**", "**recipes/no-such-recipe.md**",
                          "when this recipe names `russian-empire-immigration-research`",
                          "[other](./no-such-recipe.md)", "[other][r]\n\n[r]: no-such-recipe.md",
                          "[other](../recipes/no-such-recipe.md#part)"):
            with self.subTest(reference=reference), self.assertRaisesRegex(catalog.CatalogError, "missing recipe"):
                catalog.load_catalog(replacement=(self.metadata["id"] + ".md",
                    catalog.emit_recipe(self.metadata, self.body + "\n" + reference)))
        self.metadata["handoff"].append("no-such-recipe")
        with self.assertRaisesRegex(catalog.CatalogError, "missing recipe"):
            catalog.load_catalog(replacement=(self.metadata["id"] + ".md",
                catalog.emit_recipe(self.metadata, self.body)))

    def test_external_links_and_non_recipe_bold_labels_are_not_handoffs(self):
        text = "[paper](https://example.org/paper.md) **segment-level** `foo.csv` [source](../sources/a.md)"
        self.assertEqual(list(catalog.recipe_references(text)), [])

    def test_removing_a_recipe_can_regenerate_its_stale_old_catalog_entry(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill = root / catalog.SKILL_PATH
            skill.mkdir(parents=True)
            keep, remove = self.items[:2]
            (skill / "SKILL.md").write_text(catalog.render_router([keep, remove]))
            (root / "README.md").write_text(
                "# Recipes\n\n## Recipes\n\n" + catalog.render_readme_list([keep, remove]) + "\n\n"
                + catalog.render_capabilities([keep, remove]))
            outputs = list(catalog.generated_files(root, [keep]))
            for path, text in outputs:
                path.parent.mkdir(exist_ok=True)
                self.assertNotIn(remove[0]["id"], text)
                path.write_text(text)
            self.assertEqual(outputs, list(catalog.generated_files(root, [keep])))

    def test_jewishgen_uses_actual_documentation_checks_and_platform_freshness(self):
        m, body = next(item for item in self.items if item[0]["id"] == "jewishgen-search-family-reconstruction")
        self.assertEqual(m["kind"], "platform")
        self.assertIn("jewishgen", m["scope"]["platforms"])
        expired = dt.date.fromisoformat(m["checked"]) + dt.timedelta(days=catalog.MAX_PLATFORM_AGE_DAYS + 1)
        with self.assertRaisesRegex(catalog.CatalogError, "older than"):
            catalog.validate_header(m, body, m["id"] + ".md", expired)
        m = copy.deepcopy(m)
        m.update(kind="records", checked="2009-08-18", checked_basis="opened 2009-08-18")
        with self.assertRaisesRegex(catalog.CatalogError, "topic opening date"):
            catalog.load_catalog(replacement=(m["id"] + ".md", catalog.emit_recipe(m, body)))

    def test_router_dangling_reference_and_changed_summary_fail(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill = root / catalog.SKILL_PATH
            skill.mkdir(parents=True)
            source = (ROOT / catalog.SKILL_PATH / "SKILL.md").read_text(encoding="utf-8")
            (skill / "SKILL.md").write_text(source + "\n**`recipes/not-a-recipe.md`**\n")
            with self.assertRaisesRegex(catalog.CatalogError, "SKILL.md: missing recipe"):
                list(catalog.generated_files(root, self.items))
        original = catalog.render_topics(self.items)
        changed = copy.deepcopy(self.items)
        changed[0][0]["summary"] = "A different summary."
        self.assertNotEqual(original, catalog.render_topics(changed))
        self.assertIn(f"`recipes/{changed[0][0]['id']}.md` — A different summary.", "\n".join(catalog.render_topics(changed).values()))
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill = root / catalog.SKILL_PATH
            skill.mkdir(parents=True)
            source = (ROOT / catalog.SKILL_PATH / "SKILL.md").read_text(encoding="utf-8")
            summary = self.items[0][0]["summary"]
            (skill / "SKILL.md").write_text(source)
            (skill / "references").mkdir()
            for path, page in original.items():
                (skill / path).write_text(page.replace(summary, "A stale summary.", 1))
            (root / "README.md").write_text((ROOT / "README.md").read_text(encoding="utf-8"))
            with patch.object(catalog, "ROOT", root), patch.object(catalog, "load_catalog", return_value=self.items):
                self.assertEqual(catalog.main(["--check"]), 1)

    def test_readme_list_shows_every_recipe_once_under_its_group(self):
        listed, section, group = {}, None, None
        link = re.compile(r"- \[.+\]\(" + re.escape(catalog.SKILL_PATH.as_posix()) + r"/recipes/(.+)\.md\)")
        for line in catalog.render_readme_list(self.items).splitlines():
            if line.startswith("### "):
                section = line[4:]
            elif line.startswith("#### "):
                group = line[5:]
            elif line.startswith("- ["):
                rid = link.fullmatch(line)[1]
                self.assertNotIn(rid, listed)
                listed[rid] = (section, group)
        self.assertEqual(listed, {m["id"]: (m["router"]["section"], m["router"]["group"]) for m, _ in self.items})

    def test_readme_index_links_each_group_heading_with_its_count(self):
        rendered = catalog.render_readme_list(self.items)
        topics = list(dict.fromkeys(m["router"]["section"] for m, _ in self.items))
        self.assertEqual(re.findall(r"^- \*\*\[([^]]+)\]\(#([^)]+)\)\*\*", rendered, re.M),
                         [(title, catalog.heading_anchor(title)) for title in topics])
        counts = Counter(m["router"]["group"] for m, _ in self.items)
        index = re.findall(r"\[([^\]]+)\]\(#([^)]+)\) \((\d+)\)", rendered)
        self.assertEqual([group for group, _, _ in index], list(counts))
        for group, anchor, count in index:
            with self.subTest(group=group):
                self.assertIn(f"\n#### {group}\n", rendered)
                self.assertEqual(anchor, catalog.heading_anchor(group))
                self.assertEqual(int(count), counts[group])

    def test_heading_anchor_matches_github_slug(self):
        self.assertEqual(catalog.heading_anchor("Finland: archives, parishes and population"),
                         "finland-archives-parishes-and-population")

    def test_hand_edited_readme_list_fails_check(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / catalog.SKILL_PATH).mkdir(parents=True)
            (root / catalog.SKILL_PATH / "SKILL.md").write_text(
                (ROOT / catalog.SKILL_PATH / "SKILL.md").read_text(encoding="utf-8"), encoding="utf-8")
            readme = (ROOT / "README.md").read_text(encoding="utf-8")
            title = self.items[0][0]["title"]
            start = readme.index(catalog.LIST_START)
            self.assertIn(f"[{title}]", readme[start:readme.index(catalog.LIST_END)])
            edited = readme[:start] + readme[start:].replace(f"[{title}]", "[A hand-edited title]", 1)
            (root / "README.md").write_text(edited, encoding="utf-8")
            with patch.object(catalog, "ROOT", root), patch.object(catalog, "load_catalog", return_value=self.items):
                self.assertEqual(catalog.main(["--check"]), 1)

    def test_guardrail_ids_are_unique_across_recipes(self):
        self.metadata["guardrails"][0]["id"] = self.items[1][0]["guardrails"][0]["id"]
        with self.assertRaisesRegex(catalog.CatalogError, "duplicate guardrail id"):
            catalog.load_catalog(replacement=(self.metadata["id"] + ".md",
                catalog.emit_recipe(self.metadata, self.body)))

    def test_each_outbound_capability_needs_a_gate_even_without_inventory(self):
        for key in ("extensions", "data_transfer", "contact"):
            m = copy.deepcopy(self.metadata)
            m["gates"], m["privacy"] = [], "none"
            m["capabilities"] = {field: [] for field in catalog.CAPABILITIES}
            m["capabilities"][key] = ["new action"]
            with self.subTest(key=key):
                self.assert_invalid(m, "require privacy-transfer")

    def test_inventory_catches_underdeclared_actions(self):
        m, body = copy.deepcopy(next(item for item in self.items if item[0]["id"] == "gedmatch-practical-dna-workflows"))
        m["capabilities"]["data_transfer"] = []
        with self.assertRaisesRegex(catalog.CatalogError, "capability omits inventoried"):
            catalog.load_catalog(replacement=(m["id"] + ".md", catalog.emit_recipe(m, body)))

    def test_platform_freshness_has_a_fixed_boundary_and_needs_evidence(self):
        m, body = next(item for item in self.items if item[0]["kind"] == "platform")
        m = copy.deepcopy(m)
        date = dt.date.fromisoformat(m["checked"])
        catalog.validate_header(m, body, m["id"] + ".md", date + dt.timedelta(days=catalog.MAX_PLATFORM_AGE_DAYS))
        with self.assertRaisesRegex(catalog.CatalogError, "older than"):
            catalog.validate_header(m, body, m["id"] + ".md", date + dt.timedelta(days=catalog.MAX_PLATFORM_AGE_DAYS + 1))
        m["checked"] = (date - dt.timedelta(days=1)).isoformat()  # never the basis date, even on a recheck day
        with self.assertRaisesRegex(catalog.CatalogError, "differs from checked_basis"):
            catalog.validate_header(m, body, m["id"] + ".md", self.today)
        m["checked"], m["checked_basis"] = None, None
        with self.assertRaisesRegex(catalog.CatalogError, "dated source check"):
            catalog.validate_header(m, body, m["id"] + ".md", self.today)
        m["checked"], m["checked_basis"] = self.today.isoformat(), "published " + self.today.isoformat()
        with self.assertRaisesRegex(catalog.CatalogError, "not a publication"):
            catalog.validate_header(m, body, m["id"] + ".md", self.today)
        # Sidecars record a dated reading as "read YYYY-MM-DD".
        m["checked_basis"] = "read " + self.today.isoformat()
        catalog.validate_header(m, body, m["id"] + ".md", self.today)

    def test_expiring_platform_checks_are_announced_once_before_ci_fails(self):
        platform, _ = next(item for item in self.items if item[0]["kind"] == "platform")
        records, _ = next(item for item in self.items if item[0]["kind"] == "records")
        today = dt.date(2027, 3, 1)

        def platform_check(rid, days_left):
            m = copy.deepcopy(platform)
            m.update(id=rid, checked=(today + dt.timedelta(days=days_left - catalog.MAX_PLATFORM_AGE_DAYS)).isoformat())
            return m, ""

        # More than the ten warning annotations GitHub keeps per step.
        fake = [platform_check(f"platform-{n}", catalog.WARN_DAYS - n) for n in range(12)]
        fake.append(platform_check("platform-later", catalog.WARN_DAYS + 1))
        old_records = dict(copy.deepcopy(records), checked="2000-01-01")
        fake.append((old_records, ""))
        due = dict(catalog.expiring_checks(fake, today))
        self.assertEqual(sorted(due), sorted(f"platform-{n}" for n in range(12)))
        self.assertEqual(due["platform-0"], today + dt.timedelta(days=catalog.WARN_DAYS))
        out = io.StringIO()
        with patch.object(catalog, "load_catalog", return_value=fake), \
                patch.object(catalog, "generated_files", return_value=[]), \
                patch.object(catalog, "utc_today", return_value=today), redirect_stdout(out):
            self.assertEqual(catalog.main(["--check"]), 0)
        warnings = [line for line in out.getvalue().splitlines() if line.startswith("::warning ")]
        self.assertEqual(len(warnings), 1)
        for n in range(12):
            self.assertIn(f"platform-{n} valid until {due[f'platform-{n}']}", warnings[0])
        self.assertNotIn("platform-later", warnings[0])
        self.assertNotIn(old_records["id"], warnings[0])

    def test_export_emits_header_and_regenerates_both_consumers(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill = root / catalog.SKILL_PATH
            (skill / "recipes").mkdir(parents=True)
            (root / "tests").mkdir()
            (root / "tests/privacy_gate_inventory.json").write_text("[]")
            (skill / "SKILL.md").write_text(catalog.ROUTER_START + "\n" + catalog.ROUTER_END)
            (root / "README.md").write_text(
                "# Recipes\n\n## Recipes\n\n" + catalog.LIST_START + "\n" + catalog.LIST_END + "\n\n"
                + catalog.TABLE_START + "\n" + catalog.TABLE_END)
            m = copy.deepcopy(self.metadata)
            m.update(id="new-recipe", kind="judgment", checked=None, checked_basis=None, handoff=[],
                     guardrails=[{"id": "NEW-01", "text": "Quote the reviewed rule."}])
            body = "# " + m["title"] + "\n\nA reviewed body. Quote the reviewed rule.\n"
            (root / "body.md").write_text(body)
            (root / "header.json").write_text(json.dumps(m))
            args = ["--export-body", str(root / "body.md"), "--metadata", str(root / "header.json")]
            with patch.object(catalog, "ROOT", root):
                invalid = copy.deepcopy(m)
                invalid["handoff"] = ["missing-recipe"]
                (root / "header.json").write_text(json.dumps(invalid))
                before = (skill / "SKILL.md").read_text(), (root / "README.md").read_text()
                self.assertEqual(catalog.main(args), 1)
                self.assertFalse((skill / "recipes/new-recipe.md").exists())
                self.assertEqual(before, ((skill / "SKILL.md").read_text(), (root / "README.md").read_text()))
                (root / "header.json").write_text(json.dumps(m))
                self.assertEqual(catalog.main(args), 0)
                self.assertEqual(catalog.main(["--check"]), 0)
                self.assertEqual(catalog.main(args), 1)  # must not overwrite a public recipe
            m2, b2 = catalog.parse_recipe((skill / "recipes/new-recipe.md").read_text())
            self.assertEqual((m2, b2), (m, body))
            readme = (root / "README.md").read_text()
            listed = readme[readme.index(catalog.LIST_START):readme.index(catalog.LIST_END)]
            self.assertIn(f"[{m['title']}]({catalog.SKILL_PATH.as_posix()}/recipes/new-recipe.md)", listed)
            self.assertIn(f"- `recipes/new-recipe.md` — {m['summary']}",
                          (skill / catalog.topic_path(m["router"]["section"])).read_text())

    def test_command_check_runs_without_optional_host_dependencies(self):
        process = subprocess.run([sys.executable, "-B", "scripts/recipe_catalog.py", "--check"],
                                 cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(process.returncode, 0, process.stderr)


if __name__ == "__main__":
    unittest.main()

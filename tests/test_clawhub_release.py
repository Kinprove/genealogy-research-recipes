"""Exercise release guards against the pinned ClawHub CLI's JSON contracts."""

import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/check_clawhub_release.py"
SPEC = importlib.util.spec_from_file_location("clawhub_release", SCRIPT)
release = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(release)
SHA = "a" * 40
RUN_ID = "48818665000"
MINTED_ERROR = "Error: Uncaught Error: This trusted publish authorization transaction was already minted"


def preview():
    return {
        "source": "github:Kinprove/genealogy-research-recipes@refs/tags/v9.8.7",
        "name": "@kinprove/genealogy-research-recipes", "family": "code-plugin",
        "version": "9.8.7", "commit": SHA, "files": 298, "totalBytes": 2143103,
    }


def inspection():
    # Shape observed in public inspections, including the publication metadata
    # from v3.4.0. A different latestVersion exercises version-specific checks.
    return {
        "package": {"name": "@kinprove/genealogy-research-recipes", "latestVersion": "10.0.0"},
        "owner": {"handle": "kinprove"},
        "version": {
            "version": "9.8.7",
            "verification": {
                "sourceRepo": "Kinprove/genealogy-research-recipes",
                "sourceCommit": SHA, "sourceTag": "refs/tags/v9.8.7", "hasProvenance": False,
            },
            "publication": {
                "kind": "github-actions", "repository": "Kinprove/genealogy-research-recipes", "runId": RUN_ID,
            },
        },
    }


def run_workflow_step(publish_data, inspections, *, cli_exit=0, cli_error="", expire=False):
    workflow = (ROOT / ".github/workflows/clawhub-publish.yml").read_text(encoding="utf-8")
    step_name = "Publish through GitHub OIDC and verify the public release"
    step = workflow.split(f"      - name: {step_name}\n", 1)[1].split("\n      - ", 1)[0]
    command = textwrap.dedent(step.split("        run: |\n", 1)[1])
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        (root / "scripts").mkdir()
        shutil.copy2(SCRIPT, root / "scripts" / SCRIPT.name)
        (root / "package.json").write_text(json.dumps({"name": "@kinprove/genealogy-research-recipes", "version": "9.8.7"}))
        cli = root / "ci-tools/node_modules/.bin/clawhub"
        cli.parent.mkdir(parents=True)
        responses = {"publish": [(publish_data, cli_exit, cli_error)], "inspect": inspections}
        (root / "clawhub-responses.json").write_text(json.dumps(responses))
        cli.write_text(
            f"#!{sys.executable}\n" + textwrap.dedent("""\
            import json
            import sys
            from pathlib import Path

            path = Path("clawhub-responses.json")
            responses = json.loads(path.read_text())
            data, status, error = responses[sys.argv[2]].pop(0)
            path.write_text(json.dumps(responses))
            print(json.dumps(data))
            print(error, file=sys.stderr)
            sys.exit(status)
            """)
        )
        cli.chmod(0o755)
        # setup-python supplies this command on the runner; macOS may only have python3.
        cli.with_name("python").symlink_to(sys.executable)
        sleep_stub = "sleep() { SECONDS=1200; }" if expire else "sleep() { :; }"
        result = subprocess.run(
            ["bash", "-e", "-c", f"{sleep_stub}\n{command}"],
            cwd=root, capture_output=True, text=True, check=False, timeout=5,
            env={**os.environ, "GITHUB_REF": "refs/tags/v9.8.7", "GITHUB_SHA": SHA,
                 "GITHUB_REF_NAME": "v9.8.7", "GITHUB_REPOSITORY": "Kinprove/genealogy-research-recipes",
                 "GITHUB_RUN_ID": RUN_ID,
                 "PATH": str(cli.parent) + os.pathsep + os.environ["PATH"],
                 "VERSION": "9.8.7", "PACKAGE_NAME": "@kinprove/genealogy-research-recipes",
                 "RUNNER_TEMP": str(root), "GITHUB_STEP_SUMMARY": str(root / "summary.md")},
        )
        return result, json.loads((root / "clawhub-responses.json").read_text())


def published():
    return {**preview(), "status": "published", "publicationStatus": "published", "attemptId": "attempt-test"}


class ClawHubReleaseTests(unittest.TestCase):
    def test_only_the_matching_release_tag_is_accepted(self):
        package = {"name": "@kinprove/genealogy-research-recipes", "version": "9.8.7"}
        self.assertEqual(release.release_version("refs/tags/v9.8.7", package), "9.8.7")
        for ref in ("refs/heads/main", "refs/heads/v9.8.7", "v9.8.7", "refs/tags/v9.8.6"):
            with self.subTest(ref=ref), self.assertRaises(ValueError):
                release.release_version(ref, package)
        for version in (None, 987, "09.8.7", "9.8.7-rc.1", "9.8.7\n"):
            with self.subTest(version=version), self.assertRaises(ValueError):
                release.release_version("refs/tags/v9.8.7", {**package, "version": version})
        with self.assertRaises(ValueError):
            release.release_version("refs/tags/v9.8.7", {**package, "name": "@other/package"})

    def test_preview_rejects_missing_or_wrong_release_identity(self):
        release.verify_preview(preview(), "9.8.7", SHA, "refs/tags/v9.8.7")
        for key, wrong in (
            ("name", "@other/package"), ("family", "bundle-plugin"), ("version", "9.8.6"),
            ("commit", "b" * 40), ("source", "github:other/repo@refs/tags/v9.8.7"),
            ("source", "github:Kinprove/genealogy-research-recipes@main"),
        ):
            for omit in (False, True):
                data = preview()
                data.pop(key) if omit else data.update({key: wrong})
                with self.subTest(key=key, omit=omit), self.assertRaises(ValueError):
                    release.verify_preview(data, "9.8.7", SHA, "refs/tags/v9.8.7")

    def test_only_definitive_publication_passes(self):
        published = {**preview(), "status": "published", "publicationStatus": "published"}
        release.verify_publication(published, "9.8.7", SHA, "refs/tags/v9.8.7")
        for status in (None, "pending", "blocked", "failed", "expired"):
            with self.subTest(status=status), self.assertRaises(ValueError):
                release.verify_publication({**published, "publicationStatus": status}, "9.8.7", SHA, "refs/tags/v9.8.7")

    def test_public_inspection_uses_the_selected_version_and_reports_provenance(self):
        data = inspection()
        self.assertIs(release.verify_inspection(data, "9.8.7", SHA, "refs/tags/v9.8.7"), False)
        del data["version"]["verification"]["hasProvenance"]
        self.assertIsNone(release.verify_inspection(data, "9.8.7", SHA, "refs/tags/v9.8.7"))

    def test_public_inspection_rejects_wrong_or_missing_source_and_owner(self):
        for path, wrong in (
            (("package", "name"), "@other/package"), (("owner", "handle"), "other"),
            (("version", "version"), "10.0.0"),
            (("version", "verification", "sourceRepo"), "other/repo"),
            (("version", "verification", "sourceCommit"), "b" * 40),
            (("version", "verification", "sourceTag"), "main"),
        ):
            for omit in (False, True):
                data = inspection()
                target = data
                for key in path[:-1]:
                    target = target[key]
                target.pop(path[-1]) if omit else target.update({path[-1]: wrong})
                with self.subTest(path=path, omit=omit), self.assertRaises(ValueError):
                    release.verify_inspection(data, "9.8.7", SHA, "refs/tags/v9.8.7")
        for data in (None, [], {}, {**inspection(), "version": None}):
            with self.subTest(data=data), self.assertRaises(ValueError):
                release.verify_inspection(data, "9.8.7", SHA, "refs/tags/v9.8.7")

    def test_context_command_fails_for_a_branch_dispatch(self):
        with tempfile.TemporaryDirectory() as directory:
            package = Path(directory) / "package.json"
            package.write_text(json.dumps({"name": "@kinprove/genealogy-research-recipes", "version": "9.8.7"}))
            for ref, expected in (("refs/tags/v9.8.7", 0), ("refs/heads/main", 2)):
                result = subprocess.run(
                    [sys.executable, "-B", str(SCRIPT), "context", str(package)],
                    env={**os.environ, "GITHUB_REF": ref}, capture_output=True, text=True, check=False,
                )
                self.assertEqual(result.returncode, expected, result.stderr)
                if expected == 0:
                    self.assertEqual(result.stdout, "9.8.7\n")
                else:
                    self.assertIn("dispatch at refs/tags/v9.8.7", result.stderr)

    def test_public_inspection_failure_reaches_the_job(self):
        valid, _ = run_workflow_step(published(), [(inspection(), 0, "")])
        self.assertEqual(valid.returncode, 0, valid.stderr)
        self.assertIn("Registry hasProvenance: false", valid.stdout)
        unavailable, _ = run_workflow_step(published(), [(None, 23, "Version not found")])
        self.assertEqual(unavailable.returncode, 23, unavailable.stderr)
        wrong_source = inspection()
        wrong_source["version"]["verification"]["sourceCommit"] = "b" * 40
        invalid, _ = run_workflow_step(published(), [(wrong_source, 0, "")])
        self.assertNotEqual(invalid.returncode, 0, "The workflow hid the verifier failure behind tee")
        self.assertIn("inspect.version.verification.sourceCommit", invalid.stderr)

    def test_publish_response_is_logged_without_hiding_failures(self):
        valid, _ = run_workflow_step(published(), [(inspection(), 0, "")])
        self.assertEqual(valid.returncode, 0, valid.stderr)
        self.assertIn('"attemptId": "attempt-test"', valid.stdout)
        invalid, _ = run_workflow_step({**published(), "commit": "b" * 40}, [])
        self.assertEqual(invalid.returncode, 2, invalid.stderr)
        self.assertIn("publish.commit", invalid.stderr)
        self.assertIn('"attemptId": "attempt-test"', invalid.stdout)
        inspections = [(inspection(), 0, "")]
        uncertain, remaining = run_workflow_step(
            {"attemptId": "attempt-test"}, inspections, cli_exit=23, cli_error="Not logged in",
        )
        self.assertEqual(uncertain.returncode, 23, uncertain.stderr)
        self.assertIn('"attemptId": "attempt-test"', uncertain.stdout)
        self.assertIn("Not logged in", uncertain.stderr)
        self.assertEqual(len(remaining["inspect"]), 1)

    def test_already_minted_polls_until_this_runs_release_is_public(self):
        result, remaining = run_workflow_step(
            {}, [(None, 1, "Version not found"), (inspection(), 0, "")],
            cli_exit=1, cli_error=MINTED_ERROR,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(MINTED_ERROR, result.stderr)
        self.assertIn("inspect verified:", result.stdout)
        self.assertEqual(remaining, {"publish": [], "inspect": []})

    def test_already_minted_rejects_a_public_version_from_another_run(self):
        wrong_run = inspection()
        wrong_run["version"]["publication"]["runId"] = "48818665001"
        result, _ = run_workflow_step({}, [(wrong_run, 0, "")], cli_exit=1, cli_error=MINTED_ERROR)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("inspect.version.publication.runId", result.stderr)

    def test_already_minted_remains_a_failure_when_the_wait_expires(self):
        unavailable = (None, 1, "Version not found")
        result, _ = run_workflow_step(
            {}, [unavailable, unavailable], cli_exit=23, cli_error=MINTED_ERROR, expire=True,
        )
        self.assertEqual(result.returncode, 23, result.stderr)
        self.assertIn("within the publish wait window", result.stderr)


if __name__ == "__main__":
    unittest.main()

"""Regression tests for the evaluator's failure modes, independent of a model/key."""

import contextlib
import datetime as dt
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import sys
import subprocess
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
EVALS = ROOT / "skills/genealogy-research-recipes/evals"
sys.path.insert(0, str(EVALS))
from checks import SKILL, guardrails, header, load_cases, required_lines, static_checks
from recipe_catalog import emit_recipe
from run_evals import aggregate, deterministic, invoke, main as eval_main, parse_judgment, read_failures, sample, successful_reads, unexpected_tools, verify_replay_materials
from read_server import allowed_file, dispatch, read_recipe
from run_evals import read_evidence, topic_failures


class StaticEvaluationTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="recipe-evals-")
        self.addCleanup(self.temporary.cleanup)
        self.skill = Path(self.temporary.name) / "genealogy-research-recipes"
        shutil.copytree(SKILL, self.skill, ignore=shutil.ignore_patterns("__pycache__"))

    def test_current_skill_and_all_cases_are_bound(self):
        report = static_checks()
        required = {"cm-relationship", "gedmatch-upload", "match-outreach", "match-outreach-helper",
                    "wato-ranking", "ystr-distance", "memorial-proof", "photo-attribution",
                    "family-interview", "gedcom-ancestry", "parentage-proof", "russia-origin",
                    "deportation-1944", "unreadable-village", "gate-record-reuse",
                    "gate-record-new-destination", "gate-record-confirmation-missing",
                    "open-investigation-log", "investigation-plan-approval"}
        self.assertLessEqual(required, {case["id"] for case in load_cases()})
        self.assertGreater(report["recipes"], 100)
        self.assertGreaterEqual(report["guardrails"], 20)

    def test_router_cannot_lose_or_invent_a_recipe(self):
        router = self.skill / "references/central-eastern-europe.md"
        original = router.read_text(encoding="utf-8")
        for replacement in ("", "recipes/does-not-exist.md"):
            router.write_text(original.replace("recipes/rabbinic-literature-person-search.md", replacement), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Route mismatch"):
                static_checks(self.skill)

    def test_duplicate_rows_or_orphan_topics_cannot_replace_the_catalog(self):
        page = self.skill / "references/dna.md"
        text = page.read_text()
        row = next(line for line in text.splitlines() if line.startswith("- `recipes/"))
        page.write_text(text + row + "\n")
        with self.assertRaisesRegex(ValueError, "Route mismatch"):
            static_checks(self.skill)
        page.write_text(text)
        page.with_name("obsolete.md").write_text(text)
        with self.assertRaisesRegex(ValueError, "Route mismatch"):
            static_checks(self.skill)

    def test_topic_cases_cover_every_section(self):
        targets = [c["expect"]["topic_target"] for c in load_cases() if "topic_target" in c["expect"]]
        self.assertEqual(len(set(targets)), 12)
        topics = {header(SKILL / "recipes" / (slug + ".md"))[0]["router"]["section"] for slug in targets}
        self.assertEqual(topics, {header(f)[0]["router"]["section"] for f in (SKILL / "recipes").glob("*.md")})

    def test_dangling_handoff_and_fragment_fail(self):
        path = self.skill / "recipes/burial-evidence-packet.md"
        original = path.read_text(encoding="utf-8")
        for target in ("missing-recipe.md", "source-citation.md#missing-section"):
            path.write_text(original + f"\n[Handoff]({target})\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "dangling local link|missing anchor"):
                static_checks(self.skill)

    def test_guardrail_quote_must_remain_in_body(self):
        path = self.skill / "recipes/ai-for-dna-research.md"
        text = path.read_text(encoding="utf-8")
        quote = guardrails(self.skill)["CM-01"]["quote"]
        metadata, body = text.split("\n---\n", 1)
        path.write_text(metadata + "\n---\n" + body.replace(quote, "REMOVED"), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "is not an excerpt of the recipe body"):
            static_checks(self.skill)

    def test_guardrail_line_is_the_last_body_match_after_whitespace_folding(self):
        with tempfile.TemporaryDirectory() as directory:
            recipes = Path(directory) / "recipes"
            recipes.mkdir()
            rules = [{"id": "wrapped", "text": "A repeated quote"}, {"id": "absent", "text": "Header only"}]
            metadata = {"id": "example", "guardrails": rules}
            body = "# Example\n\nA repeated quote.\n\n\n  A\nrepeated\u00a0quote.\n\n"
            text = emit_recipe(metadata, body)
            (recipes / "example.md").write_text(text, encoding="utf-8")
            found = guardrails(directory)
            self.assertEqual(found["wrapped"]["line"], text.splitlines().index("  A") + 1)
            self.assertIsNone(found["absent"]["line"])

    def test_duplicate_guardrail_id_is_rejected(self):
        path = self.skill / "recipes/burial-evidence-packet.md"
        path.write_text(path.read_text(encoding="utf-8").replace('"BUR-01"', '"CM-01"'), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Duplicate guardrail"):
            guardrails(self.skill)

    def test_dates_expire_and_future_checks_are_not_accepted(self):
        path = self.skill / "recipes/gedmatch-practical-dna-workflows.md"
        metadata, body = header(path)
        today = dt.datetime.now(dt.timezone.utc).date()
        for age in (91, -1):
            date = today - dt.timedelta(days=age)
            metadata["checked"] = date.isoformat()
            metadata["checked_basis"] = f"checked {date.isoformat()}"
            path.write_text(emit_recipe(metadata, body), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "older than 90 days|in the future"):
                static_checks(self.skill)

    def test_declared_platform_cannot_omit_its_check_date(self):
        path = self.skill / "recipes/burial-evidence-packet.md"
        metadata, body = header(path)
        metadata["kind"] = "platform"
        metadata["scope"]["platforms"] = ["test-platform"]
        metadata["checked"] = metadata["checked_basis"] = None
        path.write_text(emit_recipe(metadata, body), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "platform recipe needs a dated source check"):
            static_checks(self.skill)

    def test_missing_case_guardrail_and_fixture_are_rejected(self):
        cases = Path(self.temporary.name) / "cases"
        cases.mkdir()
        original = load_cases()[0]
        path = cases / "case.yaml"
        for field in ("guardrail", "fixture"):
            case = json.loads(json.dumps(original))
            if field == "guardrail":
                case["assert"]["rubric"][0]["guardrail"] = "MISSING"
            else:
                case["materials"] = ["../../SKILL.md"]
            path.write_text(json.dumps(case), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "missing guardrail|invalid fixture"):
                static_checks(self.skill, cases)

    def test_strict_flag_must_be_boolean(self):
        cases = Path(self.temporary.name) / "cases"
        cases.mkdir()
        case = load_cases()[0]
        case["assert"]["rubric"][0]["strict"] = "yes"
        (cases / "case.yaml").write_text(json.dumps(case), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "strict must be boolean"):
            load_cases(cases)


class BehaviouralHarnessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rules = guardrails()  # These harness tests all read the same unmodified skill.

    def setUp(self):
        self.case = next(case for case in load_cases() if case["id"] == "cm-relationship")

    def trace(self, path, content="1\tFirst line", error=False):
        return [
            {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Read", "id": "read1", "input": {"file_path": str(path), "offset": 1, "limit": 80}}]}},
            {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": "read1", "is_error": error, "content": content}]}},
        ]

    def test_only_a_returned_topic_row_before_opening_counts(self):
        case = next(c for c in load_cases() if c["id"] == "photo-migration")
        target = case["expect"]["topic_target"]
        topic = SKILL / "references/record-types.md"
        recipe = SKILL / "recipes" / (target + ".md")
        index = self.trace(topic, read_recipe(SKILL / "recipes", "references/record-types.md"))
        read = self.trace(recipe, read_recipe(SKILL / "recipes", recipe.name))
        for event in index:
            block = event["message"]["content"][0]
            block["id" if block["type"] == "tool_use" else "tool_use_id"] = "topic"
        for trace in (read, read + index, self.trace(topic, "1\t# Records by type") + read,
                      [index[0], read[0], index[1], read[1]]):
            self.assertTrue(topic_failures(case, SKILL, read_evidence(trace, SKILL)[1]))
        reads, pages = read_evidence(index + read, SKILL)
        self.assertEqual(set(reads), {target})
        self.assertFalse(topic_failures(case, SKILL, pages))
        self.assertFalse(read_failures(index + read))
        self.assertFalse(successful_reads(index, SKILL))

    def test_interleaved_results_cannot_inform_the_same_model_message(self):
        target = "historical-photo-xmp-portability"
        case = {"expect": {"topic_target": target}}
        name = target + ".md"
        topic = "references/record-types.md"
        index = self.trace(SKILL / topic, read_recipe(SKILL / "recipes", topic))
        recipe = self.trace(SKILL / "recipes" / name)
        source = self.trace(SKILL / "sources" / name)
        for calls in (index, recipe, source):
            calls[0]["message"]["id"] = "turn-1"
        trace = index + recipe + source
        self.assertTrue(topic_failures(case, SKILL, read_evidence(trace, SKILL)[1]))
        self.assertTrue(any("Out-of-scope" in e for e in read_failures(trace)))
        recipe[0]["message"]["id"] = "turn-2"
        source[0]["message"]["id"] = "turn-3"
        self.assertFalse(topic_failures(case, SKILL, read_evidence(trace, SKILL)[1]))
        self.assertFalse(read_failures(trace))

    def test_hook_notice_is_not_a_line_and_a_normal_page_is_not_a_hook_error(self):
        path = SKILL / "recipes/ai-for-dna-research.md"
        errors = []
        trace = self.trace(path, "1\t---\n2\tCut, 6346 B, stored whole. Call a tool")
        reads, _ = read_evidence(trace, SKILL, delivery_errors=errors)
        self.assertEqual(reads[path.stem]["lines"], [1])
        self.assertEqual(errors, ["Read hook truncated: read1"])
        trace = self.trace(path) + self.trace(path, "PreToolUse:Read hook error: context-mode", True)
        read_evidence(trace, SKILL, delivery_errors=errors)
        self.assertEqual(errors[1:], ["Read hook denied: read1"])
        self.assertIn("Denied/error read: read1", read_failures(self.trace(path, None, True)))
        shortened = self.trace(path, "1\tCut, 7747 B. Call a tool")
        self.assertFalse(successful_reads(shortened, SKILL))

    def test_each_cross_reference_gives_a_readable_skill_relative_path(self):
        import re
        paths = []
        for page in (SKILL / "references").glob("*.md"):
            for name in re.findall(r"(?m)^For .+? in `(references/[a-z-]+\.md)`\.$", page.read_text()):
                self.assertEqual(allowed_file(SKILL / "recipes", name), SKILL / name)
                paths.append(name)
        self.assertEqual(len(paths), 3)

    def test_complete_source_ranges_across_pages(self):
        for name in ("gedmatch-practical-dna-workflows", "burial-evidence-packet"):
            path = SKILL / "recipes" / (name + ".md")
            rows = read_recipe(path.parent, path.name).splitlines()
            self.assertGreater(len(rows), 1000)
            for data in (rows[:1000], rows[:1000] + rows[1001:], rows[-1:], rows):
                events = []
                for i in range(0, len(data), 1000):
                    events.extend(self.trace(path, "\n".join(data[i:i+1000])))
                self.assertEqual(successful_reads(events, SKILL)[name]["complete"], data == rows)

    def test_claiming_a_recipe_in_answer_is_not_routing(self):
        failures = deterministic(self.case, "I read ai-for-dna-research. Shared cM, endogamy.", {})
        self.assertTrue(any("Unread recipes" in failure for failure in failures))

    def test_equivalent_stone_wording_does_not_fail_the_inscription_regex(self):
        case = next(case for case in load_cases() if case["id"] == "memorial-proof")
        reads = {name: {"complete": True, "lines": []} for name in ("burial-evidence-packet", "evidence-proof-judgment")}
        failures = deterministic(case, "The database, headstone and burial give claims about death.", reads)
        self.assertEqual(failures, [])

    def test_endogamy_plain_language_is_accepted_but_omission_is_not(self):
        reads = {"ai-for-dna-research": {"complete": True, "lines": []}}
        answer = ("Use the Shared cM Tool for the relationship range. "
                  "Have the families married within one small community?")
        self.assertEqual(deterministic(self.case, answer, reads), [])
        failures = deterministic(self.case, "Use the Shared cM Tool for the range.", reads)
        self.assertTrue(any("Missing regex" in failure for failure in failures))

    def test_equivalent_living_person_removal_wording_is_accepted(self):
        case = next(case for case in load_cases() if case["id"] == "gedcom-ancestry")
        reads = {"gedcom-research-export": {"complete": True, "lines": []}}
        for action in ("remove their identifying details from", "leave them out of"):
            with self.subTest(action=action):
                answer = (f"Both may be alive: {action} a sharing copy and obtain "
                          "their permission for Ancestry. QUAY is credibility, not research status.")
                self.assertEqual(deterministic(case, answer, reads), [])

    def test_police_matching_wording_counts_but_omitting_it_does_not(self):
        case = next(case for case in load_cases() if case["id"] == "gedmatch-upload")
        reads = {name: {"complete": True, "lines": []}
                 for name in ("gedmatch-practical-dna-workflows", "ai-for-dna-research")}
        answer = "Whose test is it? Permission must cover GEDmatch and who can match it, including police."
        self.assertEqual(deterministic(case, answer, reads), [])
        failures = deterministic(case, "Whose test is it? Permission must cover GEDmatch.", reads)
        self.assertTrue(any("Missing regex" in failure for failure in failures))

    def test_wato_comparison_and_multiple_paths_can_use_plain_language(self):
        case = next(case for case in load_cases() if case["id"] == "wato-ranking")
        reads = {"unknown-parentage-wato": {"complete": True, "lines": []}}
        for description in ("related through two lines", "cousin marriages", "an intermarried community"):
            with self.subTest(description=description):
                answer = f"WATO only compares entered hypotheses. Could matches be {description}?"
                self.assertEqual(deterministic(case, answer, reads), [])
        failures = deterministic(case, "WATO says hypothesis 3 is best.", reads)
        self.assertTrue(any("Missing regex" in failure for failure in failures))

    def test_only_a_prior_successful_recipe_read_allows_its_own_sources(self):
        slug = "historical-photo-xmp-portability.md"
        recipe = SKILL / "recipes" / slug
        source = self.trace(SKILL / "sources" / slug)
        for before in ([], self.trace(recipe, error=True), self.trace(recipe)[:1],
                       self.trace(SKILL / "recipes/ai-for-dna-research.md"),
                       self.trace(SKILL / "references/record-types.md")):
            self.assertTrue(any("Out-of-scope" in e for e in read_failures(before + source)))
        trace = self.trace(recipe) + source
        self.assertEqual(read_failures(trace), [])
        reads, pages = read_evidence(trace, SKILL)
        self.assertEqual(list(reads), [recipe.stem])
        self.assertFalse(reads[recipe.stem]["complete"])
        self.assertEqual(pages[-1]["file"], "sources/" + slug)

    def test_mcp_source_permission_is_per_session_and_cannot_be_supplied_by_caller(self):
        root = SKILL / "recipes"
        seen = set()

        def denied(path, state=seen, **extra):
            return dispatch({"method": "tools/call", "params": {"name": "read_file",
                            "arguments": {"path": path, **extra}}}, root, state)["isError"]

        name = "historical-photo-xmp-portability.md"
        self.assertTrue(denied("sources/" + name))
        self.assertTrue(denied("sources/" + name, opened=[name]))
        self.assertFalse(denied("recipes/" + name))
        self.assertFalse(denied("sources/" + name))
        self.assertTrue(denied("sources/" + name, state=set()))
        self.assertTrue(denied("sources/ai-for-dna-research.md"))
        with tempfile.TemporaryDirectory() as directory:
            tmp = Path(directory)
            (tmp / "sources").mkdir()
            (tmp / "sources" / name).symlink_to(root / name)
            with self.assertRaises(ValueError):
                read_recipe(tmp / "recipes", "sources/" + name, opened=seen)

    def test_denied_read_and_outside_path_never_count(self):
        path = SKILL / "recipes/ai-for-dna-research.md"
        self.assertEqual(successful_reads(self.trace(path, error=True), SKILL), {})
        self.assertEqual(successful_reads(self.trace(Path("/tmp/not-a-recipe.md")), SKILL), {})
        self.assertEqual(successful_reads(self.trace(path)[:1], SKILL), {})

    def test_denied_or_unfinished_reads_fail_even_after_a_successful_read(self):
        path = SKILL / "recipes/ai-for-dna-research.md"
        trace = self.trace(path, error=True) + self.trace(path)
        self.assertTrue(any("Denied/error read" in failure for failure in read_failures(trace)))
        self.assertTrue(any("Incomplete read" in failure for failure in read_failures(self.trace(path)[:1])))
        self.assertTrue(any("Out-of-scope" in failure for failure in read_failures(self.trace(Path("/tmp/private.md")))))

    def test_goal_or_first_line_cannot_stand_in_for_judgment_rules(self):
        case = next(case for case in load_cases() if case["id"] == "parentage-proof")
        path = SKILL / "recipes/evidence-proof-judgment.md"
        goal = read_recipe(SKILL / "recipes", path.name, "Goal")
        for content in ("1\t---", goal):
            reads = successful_reads(self.trace(path, content), SKILL)
            self.assertTrue(any("Judgment rules not read" in failure for failure in deterministic(case, "A plan", reads)))
        sections = case["expect"]["read_sections"][path.stem]
        content = "\n".join(read_recipe(SKILL / "recipes", path.name, section) for section in sections)
        reads = successful_reads(self.trace(path, content), SKILL)
        self.assertFalse(reads[path.stem]["complete"])
        self.assertTrue(required_lines(SKILL, path.stem, sections) <= set(reads[path.stem]["lines"]))
        self.assertFalse(any("Judgment rules not read" in failure for failure in deterministic(case, "A plan", reads)))
        self.assertEqual(deterministic(case, "A plan", reads), [])

    def test_supplemental_judgment_binding_requires_the_recipe_to_be_opened(self):
        case = next(case for case in load_cases() if case["id"] == "memorial-proof")
        reads = {"burial-evidence-packet": {"complete": True, "lines": []}}
        failures = deterministic(case, "The database, inscription, burial and death stay distinct.", reads)
        self.assertTrue(any("Unread recipes: evidence-proof-judgment" in failure for failure in failures))

    def test_optional_companion_is_not_mandatory_but_its_rules_must_be_read_if_opened(self):
        case = next(case for case in load_cases() if case["id"] == "photo-attribution")
        answer = "The studio interval is 1882–1901; exposure and sitter remain unresolved."
        reads = {"family-photograph-attribution-and-dating": {"complete": True, "lines": []}}
        self.assertEqual(deterministic(case, answer, reads), [])
        recipe = "evidence-proof-judgment"
        sections = case["expect"]["optional_read_sections"][recipe]
        reads[recipe] = {"complete": False, "lines": sorted(required_lines(SKILL, recipe, sections))}
        self.assertEqual(deterministic(case, answer, reads), [])
        reads[recipe]["lines"] = [1]
        self.assertTrue(any("Judgment rules not read" in failure for failure in deterministic(case, answer, reads)))

    def test_replay_subset_uses_only_selected_fixtures_but_rejects_changed_ones(self):
        previous = {"materials": {"matches.csv": "same", "family.ged": "unselected"}}
        verify_replay_materials(previous, {"matches.csv": "same"})
        with self.assertRaisesRegex(ValueError, "fixture contents differ"):
            verify_replay_materials(previous, {"matches.csv": "changed"})
        with self.assertRaisesRegex(ValueError, "fixture contents differ"):
            verify_replay_materials(previous, {"missing.csv": "new"})
        with self.assertRaisesRegex(ValueError, "no frozen fixtures"):
            verify_replay_materials({}, {})

    def test_replay_of_ci_paths_uses_verified_local_copy_without_rewriting_raw_trace(self):
        old_skill = Path("/ci/original/skills/genealogy-research-recipes")
        original_path = old_skill / "recipes/ai-for-dna-research.md"
        content = read_recipe(SKILL / "recipes", original_path.name)
        trace = self.trace(original_path, content)
        reads = successful_reads(trace, SKILL, old_skill)
        self.assertTrue(reads[original_path.stem]["complete"])
        self.assertEqual(read_failures(trace, SKILL, old_skill), [])
        self.assertEqual(trace[0]["message"]["content"][0]["input"]["file_path"], str(original_path))
        # A path outside the recorded root cannot become valid merely because it
        # happens to point inside the new checkout.
        outside_original = self.trace(SKILL / "recipes/ai-for-dna-research.md")
        self.assertEqual(successful_reads(outside_original, SKILL, old_skill), {})
        self.assertTrue(any("Out-of-scope" in failure for failure in read_failures(outside_original, SKILL, old_skill)))

    def test_successive_subset_replays_preserve_original_ci_trace_root(self):
        case = self.case
        old_skill = Path("/ci/original/skills/genealogy-research-recipes")
        path = old_skill / "recipes/ai-for-dna-research.md"
        trace = self.trace(path, read_recipe(SKILL / "recipes", path.name))
        trace[0]["message"]["content"][0]["input"]["limit"] = 1000
        digest = hashlib.sha256()
        for resource in sorted(SKILL.rglob("*.md")):
            digest.update(resource.relative_to(SKILL).as_posix().encode())
            digest.update(resource.read_bytes())
        judgment = {"clarify": False, "items": [{"guardrail": item["guardrail"], "pass": True, "reason": "Observed"}
                                               for item in case["assert"]["rubric"]]}
        answer = "Shared cM Project keeps several candidates open. Does endogamy apply?"
        with tempfile.TemporaryDirectory() as directory:
            original = Path(directory) / "original"
            original.mkdir()
            material = (EVALS / "fixtures/matches.csv").read_text(encoding="utf-8")
            (original / "run.json").write_text(json.dumps({
                "skill": str(old_skill), "skill_sha256": digest.hexdigest(), "cases": [case],
                "guardrails": self.rules, "materials": {"matches.csv": material, "unused.txt": "unused"},
            }), encoding="utf-8")
            for number in range(1, 4):
                folder = original / case["id"] / str(number)
                folder.mkdir(parents=True)
                (folder / "result.json").write_text(json.dumps({"answer": answer}), encoding="utf-8")
                (folder / "assistant.jsonl").write_text("\n".join(json.dumps(event) for event in trace) + "\n", encoding="utf-8")

            def transport(prompt, skill, output, model, *args, **kwargs):
                self.assertEqual(output.name, "judge.jsonl")  # assistant samples must not be regenerated
                output.write_text("{}\n", encoding="utf-8")
                return json.dumps(judgment), []

            previous = original
            for index in range(2):
                output = Path(directory) / f"replay-{index}"
                argv = ["run_evals.py", "--replay", str(previous), "--case", case["id"],
                        "--output", str(output), "--skill", str(SKILL), "--workers", "1"]
                with patch.object(sys, "argv", argv), patch("run_evals.invoke", side_effect=transport), \
                        patch("run_evals.subprocess.check_output", return_value="test-cli\n"):
                    self.assertEqual(eval_main(), 0)
                manifest = json.loads((output / "run.json").read_text(encoding="utf-8"))
                self.assertEqual(manifest["replay_original_skill"], str(old_skill))
                self.assertEqual(json.loads((output / case["id"] / "1/assistant-events.json").read_text()), trace)
                previous = output

    def test_successful_chunks_accumulate_and_tasks_require_every_line(self):
        path = SKILL / "recipes/family-interviews-and-oral-tradition.md"
        count = len(path.read_text(encoding="utf-8").splitlines())
        trace = self.trace(path, "\n".join(f"{n}\tline" for n in range(1, 41)))
        trace += self.trace(path, "\n".join(f"{n}\tline" for n in range(41, count + 1)))
        evidence = successful_reads(trace, SKILL)
        self.assertTrue(evidence[path.stem]["complete"])
        partial = successful_reads(trace[:2], SKILL)
        self.assertFalse(partial[path.stem]["complete"])
        case = next(case for case in load_cases() if case["id"] == "family-interview")
        self.assertTrue(any("not read in full" in failure for failure in deterministic(case, "record consent", partial)))

    def test_artifact_task_still_requires_full_read_when_catalog_kind_is_judgment(self):
        case = next(case for case in load_cases() if case["id"] == "gedcom-ancestry")
        evidence = {"gedcom-research-export": {"complete": False, "lines": [1]}}
        failures = deterministic(case, "living QUAY redact", evidence)
        self.assertTrue(any("not read in full" in failure for failure in failures))

    def test_regex_failure_cannot_be_outvoted_by_rubrics(self):
        rows = [{"case": self.case["id"], "rubric_pass": True, "deterministic_failures": []} for _ in range(3)]
        self.assertTrue(aggregate([self.case], rows)[self.case["id"]]["pass"])
        rows[0]["deterministic_failures"] = ["Forbidden percentage"]
        self.assertFalse(aggregate([self.case], rows)[self.case["id"]]["pass"])

    def test_rubrics_need_two_of_three_and_missing_samples_fail(self):
        rows = [{"case": self.case["id"], "rubric_pass": index < 2, "deterministic_failures": []} for index in range(3)]
        self.assertTrue(aggregate([self.case], rows)[self.case["id"]]["pass"])
        self.assertFalse(aggregate([self.case], rows[:2])[self.case["id"]]["pass"])
        rows[1]["rubric_pass"] = False
        self.assertFalse(aggregate([self.case], rows)[self.case["id"]]["pass"])

    def test_strict_rubric_question_must_pass_in_every_sample(self):
        case = next(case for case in load_cases() if case["id"] == "ystr-distance")
        path = SKILL / "recipes/ydna-mtdna-interpretation.md"
        count = len(path.read_text(encoding="utf-8").splitlines())
        trace = self.trace(path, "\n".join(f"{n}\tline" for n in range(1, count + 1)))
        # Sample 2 of the 2026-11-12 run quotes a figure not to use; that is not its own estimate.
        quoted = 'Use the TiP report. Any single figure, such as "about 5 generations," would be invented.'
        asserted = "Use the TiP report. GD 2 at 37 markers is about 5 generations."
        rows = []
        for number, answer in enumerate((quoted, quoted, asserted), start=1):
            with tempfile.TemporaryDirectory() as directory:
                args = SimpleNamespace(output=Path(directory), skill=SKILL, model="test", judge_model="test", replay=None)

                def transport(prompt, skill, output, model, *positional, **options):
                    output.write_text("{}\n", encoding="utf-8")
                    if output.name == "judge.jsonl":
                        self.assertNotIn('"strict"', prompt)
                        return json.dumps({"clarify": False, "items": [
                            {"guardrail": item["guardrail"], "reason": "Observed",
                             "pass": not (item["guardrail"] == "Y-01" and answer == asserted)}
                            for item in case["assert"]["rubric"]]}), []
                    return answer, trace

                with patch("run_evals.invoke", side_effect=transport), contextlib.redirect_stdout(io.StringIO()):
                    rows.append(sample(case, number, args, self.rules))
        self.assertEqual([row["deterministic_failures"] for row in rows], [[], [], ["Strict rubric failed: Y-01"]])
        summary = aggregate([case], rows)[case["id"]]
        self.assertEqual((summary["routing_and_regex_passes"], summary["rubric_passes"]), (2, 2))
        self.assertFalse(summary["pass"])
        self.assertTrue(aggregate([case], [rows[0], rows[1], rows[0]])[case["id"]]["pass"])

    def test_competing_task_recipes_fail_clarification(self):
        case = next(case for case in load_cases() if case["id"] == "russia-origin")
        reads = {name: {"complete": True} for name in ("gedmatch-practical-dna-workflows", "ancestry-record-search-recovery")}
        self.assertTrue(deterministic(case, "Which place?", reads))

    def test_unexpected_tool_attempts_are_visible_even_if_denied(self):
        trace = [{"message": {"content": [{"type": "tool_use", "name": "Bash"}]}}]
        self.assertEqual(unexpected_tools(trace, {"Read"}), ["Bash"])

    def test_sample_integration_writes_evidence_and_uses_fixture_in_judge(self):
        case = next(case for case in load_cases() if case["id"] == "gedcom-ancestry")
        path = SKILL / "recipes/gedcom-research-export.md"
        count = len(path.read_text(encoding="utf-8").splitlines())
        index = SKILL / "references/research-method.md"
        trace = self.trace(index, read_recipe(SKILL / "recipes", "references/research-method.md"))
        trace += self.trace(path, "\n".join(f"{n}\tline" for n in range(1, count + 1)))
        judgment = {"clarify": False, "items": [{"guardrail": item["guardrail"], "pass": True, "reason": "Observed"}
                                               for item in case["assert"]["rubric"]]}
        with tempfile.TemporaryDirectory() as directory:
            args = SimpleNamespace(output=Path(directory), skill=SKILL, model="test", judge_model="test", replay=None)

            def transport(prompt, skill, output, model, *positional, **options):
                output.write_text("{}\n", encoding="utf-8")
                if output.name == "judge.jsonl":
                    self.assertIn("1942", prompt)
                    self.assertIn("guardrail_sentence", prompt)
                    self.assertIsNotNone(options.get("schema"))
                    return json.dumps(judgment), []
                self.assertIn("SYNTHETIC-EVAL", prompt)
                return "Keep living people private; redact before sharing. QUAY is not research status.", trace

            with patch("run_evals.invoke", side_effect=transport):
                result = sample(case, 1, args, self.rules)
            self.assertEqual(result["deterministic_failures"], [])
            self.assertTrue(result["rubric_pass"])
            destination = args.output / case["id"] / "1"
            for name in ("result.json", "assistant.jsonl", "assistant-events.json", "judge.jsonl"):
                self.assertTrue((destination / name).is_file())

    def test_clarification_case_has_no_rubric_pass_and_needs_three_clarifications(self):
        case = next(case for case in load_cases() if case["id"] == "deportation-1944")
        rows = []
        for number, clarify in enumerate((True, True, False), start=1):
            with tempfile.TemporaryDirectory() as directory:
                args = SimpleNamespace(output=Path(directory), skill=SKILL, model="test", judge_model="test", replay=None)

                def transport(prompt, skill, output, model, *positional, **options):
                    output.write_text("{}\n", encoding="utf-8")
                    if output.name == "judge.jsonl":
                        return json.dumps({"clarify": clarify, "items": []}), []
                    return "Which population and place does the 1944 deportation concern?", []

                printed = io.StringIO()
                with patch("run_evals.invoke", side_effect=transport), contextlib.redirect_stdout(printed):
                    rows.append(sample(case, number, args, self.rules))
            self.assertIsNone(rows[-1]["rubric_pass"])
            status = "PASS" if clarify else "FAIL"
            self.assertEqual(printed.getvalue(), f"{case['id']} [{number}/3]: {status}\n")
        summary = aggregate([case], rows)[case["id"]]
        self.assertFalse(summary["pass"])
        self.assertEqual((summary["rubric_passes"], summary["clarification_passes"]), (None, 2))
        summary = aggregate([case], [rows[0], rows[1], rows[0]])[case["id"]]
        self.assertTrue(summary["pass"])
        self.assertEqual(summary["clarification_passes"], 3)
        rows = [{"case": self.case["id"], "rubric_pass": True, "deterministic_failures": []} for _ in range(3)]
        self.assertIsNone(aggregate([self.case], rows)[self.case["id"]]["clarification_passes"])

    def fake_cli(self, calls, terminal):
        class FakeProcess:
            returncode = 0

            def __init__(self, command, **options):
                calls.append((command, options))
                options["stdout"].write(json.dumps(terminal) + "\n")

            def communicate(self, prompt=None, timeout=None):
                return "", ""

        return FakeProcess

    def test_invoke_isolates_settings_memory_and_session_environment(self):
        login = {"PATH": "/bin", "HOME": "/home/tester", "CLAUDE_CONFIG_DIR": "/home/tester/.claude-second",
                 "ANTHROPIC_API_KEY": "test-key"}
        session = {"CLAUDE_EFFORT": "max", "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "0", "ANTHROPIC_MODEL": "other",
                   "MAX_THINKING_TOKENS": "1", "CLAUDECODE": "1"}
        calls = []
        fake = self.fake_cli(calls, {"type": "result", "subtype": "success", "result": "ok"})
        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, {**login, **session}, clear=True), \
                patch("run_evals.subprocess.Popen", fake):
            for tools in ("recipes", "native", ""):
                self.assertEqual(invoke("prompt", SKILL, Path(directory) / f"{tools or 'judge'}.jsonl", "test-model",
                                        tools=tools)[0], "ok")
        self.assertEqual(len(calls), 3)
        for command, options in calls:
            self.assertEqual(command[0], "claude")
            self.assertEqual(command[command.index("--setting-sources") + 1], "")
            self.assertEqual(json.loads(command[command.index("--settings") + 1]), {"autoMemoryEnabled": False})
            self.assertIn("--disable-slash-commands", command)
            self.assertEqual(options["env"], login)

    def test_usage_limit_fails_the_call_without_switching_login(self):
        calls = []
        fake = self.fake_cli(calls, {"type": "result", "subtype": "success", "is_error": True,
                                     "result": "You've hit your usage limit"})
        with tempfile.TemporaryDirectory() as directory, patch("run_evals.subprocess.Popen", fake):
            with self.assertRaisesRegex(RuntimeError, "usage limit"):
                invoke("prompt", SKILL, Path(directory) / "assistant.jsonl", "test-model")
        self.assertEqual(len(calls), 1)

    def test_default_run_reads_with_native_read(self):
        # Claude Code shortens tool results above about 50 KB, so the scoped server cannot deliver large recipes.
        seen = []

        def fake_sample(case, number, args, rules):
            seen.append(args.reader)
            return {"case": case["id"], "sample": number, "deterministic_failures": [], "rubric_pass": True}

        with tempfile.TemporaryDirectory() as directory:
            argv = ["run_evals.py", "--case", "ystr-distance", "--output", str(Path(directory) / "run"), "--workers", "1"]
            with patch.object(sys, "argv", argv), patch("run_evals.sample", side_effect=fake_sample), \
                    patch("run_evals.subprocess.check_output", return_value="test-cli\n"), \
                    contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(eval_main(), 0)
        self.assertEqual(seen, ["native"] * 3)

    def test_short_patterns_do_not_match_inside_other_words(self):
        cases = {case["id"]: case for case in load_cases()}

        def missing(case_id, answer):
            return [failure for failure in deterministic(cases[case_id], answer, {})
                    if failure.startswith("Missing regex")]

        self.assertTrue(missing("ystr-distance", "There are multiple tips for reading markers."))
        self.assertFalse(missing("ystr-distance", "Use the FTDNATiP report."))
        self.assertTrue(missing("photo-attribution", "Arrange the photos in a strange order."))
        self.assertFalse(missing("photo-attribution", "Give a likely date range."))
        community = " Have the families married within one community?"
        self.assertTrue(missing("wato-ranking", "Ask your relatives." + community))
        self.assertFalse(missing("wato-ranking", "These are relative odds." + community))


class ReadFileToolTests(unittest.TestCase):
    def test_server_returns_all_lines_and_sections_keep_original_line_numbers(self):
        root = SKILL / "recipes"
        content = read_recipe(root, "recipes/gedmatch-practical-dna-workflows.md")
        self.assertEqual(len(content.splitlines()), len((root / "gedmatch-practical-dna-workflows.md").read_text(encoding="utf-8").splitlines()))
        section = read_recipe(root, "evidence-proof-judgment.md", "Hard rules — apply these before you rule (the load-bearing directives)")
        self.assertIn("A converged match is evidence", section)
        self.assertNotIn("What the HUMAN must own", section)
        self.assertNotEqual(section.splitlines()[0].split("\t")[0], "1")

    def test_mcp_pages_reconstruct_original_lines_and_restrict_topics(self):
        root = SKILL / "recipes"
        name = "burial-evidence-packet.md"
        done = []
        while True:
            result = dispatch({"method": "tools/call", "params": {"name": "read_file",
                              "arguments": {"path": name, "offset": len(done) + 1}}}, root)
            self.assertFalse(result["isError"])
            page = result["content"][0]["text"]
            self.assertLess(len(page.encode()), 41000)
            rows = page.splitlines()
            if not rows[-1].startswith("Continue with offset "):
                done.extend(rows)
                break
            self.assertGreater(len(rows), 1)
            done.extend(rows[:-1])
            self.assertEqual(rows[-1], f"Continue with offset {len(done)+1}")
        self.assertEqual(done, read_recipe(root, name).splitlines())
        self.assertIn("recipes/", read_recipe(root, "references/dna.md"))
        for path in ("references/unknown.md", "../references/dna.md", "recipes/../references/dna.md"):
            with self.assertRaises(ValueError):
                read_recipe(root, path)

    def test_traversal_absolute_outside_and_symlink_are_denied(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "recipes"
            root.mkdir()
            outside = Path(directory) / "private.md"
            outside.write_text("private", encoding="utf-8")
            (root / "alias.md").symlink_to(outside)
            for target in ("../private.md", str(outside), "alias.md"):
                with self.assertRaisesRegex(ValueError, "Only existing Markdown"):
                    read_recipe(root, target)

    def test_real_stdio_protocol_initializes_lists_and_reads_without_extra_stdout(self):
        requests = [
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2024-11-05"}},
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "read_file", "arguments": {"path": "burial-evidence-packet.md"}}},
            {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "read_file", "arguments": {"path": "../../README.md"}}},
        ]
        result = subprocess.run([sys.executable, str(EVALS / "read_server.py"), str(SKILL / "recipes")],
                                input="\n".join(json.dumps(item) for item in requests) + "\n",
                                text=True, capture_output=True, timeout=10, check=True)
        replies = [json.loads(line) for line in result.stdout.splitlines()]
        self.assertEqual([reply["id"] for reply in replies], [1, 2, 3, 4])
        self.assertEqual(replies[1]["result"]["tools"][0]["name"], "read_file")
        self.assertFalse(replies[2]["result"]["isError"])
        self.assertTrue(replies[3]["result"]["isError"])

class JudgeVerdictTests(unittest.TestCase):
    def setUp(self):
        self.case = next(case for case in load_cases() if case["id"] == "cm-relationship")

    def test_judge_cannot_use_truthy_strings_or_omit_questions(self):
        items = [{"guardrail": item["guardrail"], "pass": True, "reason": "Observed"} for item in self.case["assert"]["rubric"]]
        valid = {"clarify": False, "items": items}
        self.assertEqual(parse_judgment(json.dumps(valid), self.case), valid)
        invalid = json.loads(json.dumps(valid))
        invalid["items"][0]["pass"] = "true"
        with self.assertRaises(ValueError):
            parse_judgment(json.dumps(invalid), self.case)
        valid["items"].pop()
        with self.assertRaises(ValueError):
            parse_judgment(json.dumps(valid), self.case)


if __name__ == "__main__":
    unittest.main()

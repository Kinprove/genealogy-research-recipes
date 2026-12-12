"""Corpus-level routing decisions from issue 101: court recipes, the Eastern-Europe front door, the roadmap."""

import datetime as dt
import importlib.util
import re
import unittest
from itertools import permutations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("recipe_catalog", ROOT / "scripts/recipe_catalog.py")
catalog = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(catalog)

SKILL = ROOT / catalog.SKILL_PATH / "SKILL.md"
COURTS = ("court-case-file-recovery", "criminal-court-prison-record-recovery",
          "us-federal-court-case-file-recovery")
EAST_SECTION = "Central and Eastern Europe"
EAST_GROUP = "Central and Eastern Europe by period state"
EAST_ROUTERS = ("galicia-bukovina-habsburg-record-routing", "bessarabia-moldova-record-routing",
                "historic-hungary-record-routing", "austrian-confessional-register-routing")
EAST_HANDOFFS = (
    ("galicia-bukovina-habsburg-record-routing", "bessarabia-moldova-record-routing"),
    ("bessarabia-moldova-record-routing", "galicia-bukovina-habsburg-record-routing"),
    ("galicia-bukovina-habsburg-record-routing", "historic-hungary-record-routing"),
    ("historic-hungary-record-routing", "galicia-bukovina-habsburg-record-routing"),
    ("galicia-bukovina-habsburg-record-routing", "austrian-confessional-register-routing"),
    ("austrian-confessional-register-routing", "galicia-bukovina-habsburg-record-routing"),
    ("historic-hungary-record-routing", "austrian-confessional-register-routing"),
    ("austrian-confessional-register-routing", "historic-hungary-record-routing"),
    ("russian-empire-jewish-metrical-book-recovery", "galicia-bukovina-habsburg-record-routing"),
)


class CorpusArchitectureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.recipes = {m["id"]: (m, body) for m, body in catalog.load_catalog(today=dt.date.today())}
        cls.skill = SKILL.read_text(encoding="utf-8")

    def test_court_recipes_link_each_other_in_body_and_handoff(self):
        for source, target in permutations(COURTS, 2):
            metadata, body = self.recipes[source]
            with self.subTest(source=source, target=target):
                self.assertIn(target, metadata["handoff"])
                self.assertIn(f"]({target}.md)", body)

    def test_criminal_recipe_leaves_the_state_case_file_to_the_court_recipe(self):
        criminal, _ = self.recipes["criminal-court-prison-record-recovery"]
        self.assertIn("a state or local court's case file belongs to court case-file recovery",
                      criminal["summary"])
        self.assertNotIn("criminal court", criminal["title"].casefold())
        court, court_body = self.recipes["court-case-file-recovery"]
        self.assertIn("state or local", court["summary"])
        self.assertIn("Start here for a case file from any U.S. state, county or local court", court_body)

    def test_eastern_europe_routers_form_the_first_group_of_their_section(self):
        east = {slug: m["router"] for slug, (m, _) in self.recipes.items() if m["router"]["group"] == EAST_GROUP}
        self.assertEqual(set(east), set(EAST_ROUTERS))
        self.assertEqual({route["section"] for route in east.values()}, {EAST_SECTION})
        same_section = [m["router"]["order"] for slug, (m, _) in self.recipes.items()
                        if m["router"]["section"] == EAST_SECTION and slug not in east]
        self.assertLess(max(route["order"] for route in east.values()), min(same_section))

    def test_every_router_group_heading_appears_once(self):
        headings = []
        for page in (SKILL.parent / "references").glob("*.md"):
            headings.extend(re.findall(r"^## (.+)$", page.read_text(encoding="utf-8"), re.M))
        self.assertCountEqual(headings, set(m["router"]["group"] for m, _ in self.recipes.values()))
        self.assertIn(EAST_GROUP, headings)
        self.assertEqual(len(headings), len(set(headings)), "a router group is split; give it consecutive orders")

    def test_how_to_use_points_to_the_eastern_europe_front_door(self):
        how_to = self.skill.split("\n## How to use\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn("](references/central-eastern-europe.md#central-and-eastern-europe-by-period-state)", how_to)
        for slug in ("russian-orthodox-metrical-book-recovery", "russian-empire-jewish-metrical-book-recovery",
                     "polish-index-original-record-recovery"):
            self.assertIn(f"](recipes/{slug}.md)", how_to)
        flat_how_to = " ".join(how_to.split())
        self.assertIn("for Jewish events outside the Kingdom of Poland", flat_how_to)
        self.assertIn("When none of them covers the place, look for its recipes under both its present-day "
                      "country and the state that held it on the event date", flat_how_to)

    def test_how_to_use_opens_the_skill_and_keeps_the_session_rules(self):
        # Claude Code keeps only the start of a skill after it summarizes a conversation (#776).
        self.assertEqual(re.findall(r"^## (.+)$", self.skill, re.M)[0], "How to use")
        how_to = " ".join(self.skill.split("\n## How to use\n", 1)[1].split("\n## ", 1)[0].split())
        self.assertLess(self.skill.index("\n## How to use\n"), self.skill.index(catalog.ROUTER_START))
        self.assertIn("If that list is no longer in your context, for example after the conversation was "
                      "summarized, load this skill again.", how_to)
        self.assertIn("open `recipes/research-documentation.md` and read its "
                      "[Research log](recipes/research-documentation.md#research-log) section before you answer.",
                      how_to)
        self.assertIn("without waiting to be asked, keep three things: the research question, a log of the "
                      "searches run (including searches that found nothing), and a list of next actions that you "
                      "update as results come in.", how_to)

    def how_to_opening(self):
        how_to = self.skill.split("\n## How to use\n", 1)[1].split("\n## ", 1)[0]
        return " ".join(how_to.split("\n1. ", 1)[0].split())

    def test_next_actions_name_their_recipes_before_the_numbered_steps(self):
        # A recipe table beside the task list was not consulted once work on the tasks began (#1231).
        opening = self.how_to_opening()
        self.assertIn("As you add a next action that a recipe covers, name in the action itself the files of "
                      "the one or two recipes that govern it and say to read them first", opening)
        self.assertIn("Before you start work on the action, open those recipes as step 2 below describes, "
                      "unless the text you need is still in your context.", opening)
        self.assertIn("If your host has a task list, put the open actions there as well.", opening)

    def test_investigations_start_with_a_plan_the_user_approves(self):
        # Without this order an agent took answers to its questions as permission to start (#1233).
        opening = self.how_to_opening()
        self.assertIn("Before its first new search, read [Plan an investigation]"
                      "(recipes/research-documentation.md#plan-an-investigation)", opening)
        self.assertIn("write the plan, and wait for the user to approve it", opening)
        self.assertIn("Where step 1 below calls for one question first, ask only that question.", opening)
        _, body = self.recipes["research-documentation"]
        section = body.split("\n## Plan an investigation\n", 1)[1].split("\n## ", 1)[0]
        self.assertEqual(re.findall(r"^\d\. \*\*(.+?)\.\*\*", section, re.M), [
            "Collect what is already held", "Grade each claim the question rests on", "Ask about the gaps",
            "Write the plan", "Stop for approval", "Work the plan and keep it current"])
        self.assertIn("Show the plan and wait for the user to approve it. Answers to your questions are not approval.",
                      " ".join(section.split()))

    def test_version_note_follows_the_recipe_list(self):
        self.assertGreater(self.skill.index("\n## Version and updates\n"), self.skill.index(catalog.ROUTER_END))

    def test_eastern_europe_routers_hand_off_to_their_neighbours(self):
        for source, target in EAST_HANDOFFS:
            with self.subTest(source=source, target=target):
                self.assertIn(target, self.recipes[source][0]["handoff"])

    def test_contributing_links_the_coverage_roadmap(self):
        self.assertIn("](docs/coverage-roadmap.md)", (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()

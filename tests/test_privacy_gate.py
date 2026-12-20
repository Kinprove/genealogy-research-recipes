"""Every listed privacy-relevant recipe step sits behind its own Privacy gate checkpoint.

`SKILL.md` holds the one privacy gate. A recipe step that uploads, exports, links, publishes,
contacts a person, pastes data into a third-party tool, or requests a record about a person
who may be living, is preceded in its section by a checkpoint line of the form

    **Privacy gate:** <!-- privacy-gate: export --> What leaves, whose data ...

`privacy_gate_inventory.json` lists each such step with the checkpoint that guards it. The
list came from reading every recipe; a new step needs a checkpoint and an entry.
"""

import json
import re
import unittest
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills/genealogy-research-recipes"
SKILL = SKILL_DIR / "SKILL.md"
RECIPES = SKILL_DIR / "recipes"
INVENTORY = json.loads((Path(__file__).parent / "privacy_gate_inventory.json").read_text(encoding="utf-8"))

KINDS = {"upload", "export", "link", "publish", "contact", "request", "third-party-tool"}
MARKER = re.compile(r"<!--\s*privacy-gate:([^>]*?)-->")
LABEL_BEFORE_MARKER = re.compile(r"\*\*[^*\n]*Privacy gate[^*\n]*\*\*\s*$")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^#{1,6} (.*)$", re.MULTILINE)

GATE_HEADING = "## Privacy gate"
GATE_ITEMS = ["People", "Data", "Destination", "Audience", "Controls", "Permission", "Redaction", "Retention", "Jurisdiction"]
GATE_SUBHEADINGS = [
    "### Reusing a gate record",
    "### Living people",
    "### Record requests",
    "### Third persons in sensitive files",
]

PRIVACY_LINK = "ai-for-dna-research.md#verification--privacy-discipline"
DNA_RECIPES = [
    "23andme-match-research.md",
    "ftdna-practical-dna-workflows.md",
    "gedmatch-practical-dna-workflows.md",
    "unknown-parentage-wato.md",
    "wikitree-dna-tester-links.md",
]
# (file whose text links the anchor, target file, anchor); paths relative to the skill folder
ANCHORS = [
    ("SKILL.md", "SKILL.md", "privacy-gate"),
    ("SKILL.md", "SKILL.md", "reusing-a-gate-record"),
    ("SKILL.md", "SKILL.md", "living-people"),
    ("SKILL.md", "recipes/ai-for-dna-research.md", "verification--privacy-discipline"),
    ("SKILL.md", "recipes/japanese-koseki-honseki-recovery.md", "4-check-eligibility-before-requesting"),
    ("SKILL.md", "recipes/soviet-personal-file-recovery.md", "5-log-each-catalogue-hit-as-a-candidate-with-its-own-locator"),
    ("recipes/unknown-parentage-wato.md", "recipes/ai-for-dna-research.md", "verification--privacy-discipline"),
    ("recipes/unknown-parentage-wato.md", "recipes/unknown-parentage-wato.md", "ethics-and-the-human-layer"),
]


def blank_fences(text):
    """Blank frontmatter and fenced code blocks while retaining body line numbers.

    The fence rule matches `test_recipe_contents.py`: a fence is indented at most three
    spaces and closes only on a line of the same character, at least as long, with nothing
    after it. Line numbers stay the same, so nothing inside a code block counts.
    """
    metadata = re.match(r"\A---\n.*?\n---(?:\n|$)", text, re.DOTALL)
    if metadata:
        text = "\n" * metadata[0].count("\n") + text[metadata.end():]
    fence = None
    lines = []
    for line in text.split("\n"):
        match = FENCE.match(line)
        if fence:
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not match[2].strip():
                fence = None
            lines.append("")
        elif match and (match[1][0] == "~" or "`" not in match[2]):
            fence = match[1]
            lines.append("")
        else:
            lines.append(line)
    return "\n".join(lines)


@lru_cache(maxsize=1)
def folded_with_offsets(text):
    """Keep the current recipe's index for successive inventory lookups."""
    folded, origin = [], []
    for index, char in enumerate(text):
        if char.isspace():
            if folded and folded[-1] == " ":
                continue
            char = " "
        for part in char.casefold():  # one character can fold to several ("ß" -> "ss")
            folded.append(part)
            origin.append(index)
    return "".join(folded), origin


def find_once(text, needle):
    """Return the offset in `text` where `needle` starts; it must occur exactly once.

    Case, line breaks and runs of spaces are ignored, so a rewrapped line still matches.
    """
    folded, origin = folded_with_offsets(text)
    target = re.sub(r"\s+", " ", needle.strip()).casefold()
    count = folded.count(target)
    if count != 1:
        raise AssertionError(f"expected exactly once, found {count}: {needle!r}")
    return origin[folded.index(target)]


def line_of(text, offset):
    return text.count("\n", 0, offset)


def markers(text):
    """Return (line index, kinds, line, column) for each marker outside code blocks."""
    found = []
    for index, line in enumerate(blank_fences(text).split("\n")):
        for match in MARKER.finditer(line):
            kinds = [kind.strip() for kind in match[1].split(",") if kind.strip()]
            found.append((index, kinds, line, match.start()))
    return found


def check_marker_format(line, start, kinds):
    if not kinds or not set(kinds) <= KINDS:
        raise AssertionError(f"unknown or missing kind in {line!r}")
    if not LABEL_BEFORE_MARKER.search(line[:start]):
        raise AssertionError(f"a bold 'Privacy gate' label must come right before the marker: {line!r}")


def check_entry(text, kind, action, checkpoint):
    """Fail unless `checkpoint` guards `action`: before it, same section, marker of `kind`."""
    live = blank_fences(text)
    lines = live.split("\n")
    action_at = find_once(live, action)
    checkpoint_at = find_once(live, checkpoint)
    if checkpoint_at > action_at:
        raise AssertionError(f"checkpoint comes after the action: {checkpoint!r}")
    action_line, checkpoint_line = line_of(live, action_at), line_of(live, checkpoint_at)
    for line in lines[checkpoint_line + 1 : action_line + 1]:
        if HEADING.match(line):
            raise AssertionError(f"a heading separates the checkpoint from the action: {line!r}")
    checkpoint_column = checkpoint_at - (live.rfind("\n", 0, checkpoint_at) + 1)
    if not any(
        kind in marker_kinds
        for index, marker_kinds, _, start in markers(live)
        if index == checkpoint_line and start < checkpoint_column
    ):
        raise AssertionError(f"no {kind!r} marker before the checkpoint on its line: {lines[checkpoint_line]!r}")


def github_slug(heading):
    slug = re.sub(r"[^\w\- ]", "", heading.strip().lower())
    return slug.replace(" ", "-")


def section(text, heading):
    """Return the text from `heading` to the next heading of the same or a higher level."""
    level = heading.split(" ", 1)[0]
    start = text.index(f"\n{heading}\n") + 1
    rest = re.search(rf"^#{{1,{len(level)}}} ", text[start + len(heading) :], re.MULTILINE)
    return text[start : start + len(heading) + rest.start()] if rest else text[start:]


class PrivacyGateSectionTests(unittest.TestCase):
    def test_skill_has_one_gate_with_its_items_in_order(self):
        text = SKILL.read_text(encoding="utf-8")
        self.assertEqual(blank_fences(text).split("\n").count(GATE_HEADING), 1)
        gate = section(text, GATE_HEADING)
        positions = [gate.index(f"- **{item}.**") for item in GATE_ITEMS]
        positions += [gate.index(f"\n{heading}\n") for heading in GATE_SUBHEADINGS]
        self.assertEqual(positions, sorted(positions))

    def test_how_to_use_points_to_the_gate(self):
        self.assertIn("](#privacy-gate)", section(SKILL.read_text(encoding="utf-8"), "## How to use"))

    def test_site_notice_is_scoped_and_does_not_replace_the_gate(self):
        how_to = section(SKILL.read_text(encoding="utf-8"), "## How to use")
        notice = " ".join(how_to.partition("\n6. ")[2].split("\n\n")[0].split())
        self.assertTrue(notice.startswith("For MyHeritage and GEDmatch, briefly mention"), notice[:80])
        for phrase in (
            "briefly mention the relevant restriction once",
            "For Geni, give the user the steps to carry out themselves and use independent records and "
            "notes free of Geni content",
            "recipes/geni-practical-research-workflows.md#inputs-and-routing",
            "recipes/gedmatch-practical-dna-workflows.md#before-starting",
            "Skip the notice for general guidance and work from permitted independent sources",
            "Keep all existing privacy checks",
            "[its terms, §§2.6.1–2.6.2](https://www.myheritage.com/terms-and-conditions)",
            "prohibit external AI tools from accessing or interacting with the site or account or using site content.",
            "Give the researcher permitted steps to carry out manually in MyHeritage, "
            "including built-in features such as **View insights** in Scribe AI and **AI Biography**.",
            "For external AI processing, use permitted independent records and notes free of MyHeritage content, "
            "including when the user offers account access or a copy of the site's results.",
            "keep permitted comparisons manual and stop prohibited collection",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, notice)
        self.assertNotIn("leave the choice to the user", notice)
        self.assertNotIn("let the user decide", notice.lower())
        self.assertIn(
            "follow the user's instructions within the provider restrictions in item 6",
            " ".join(how_to.split()),
        )

    def test_gedmatch_keeps_prohibited_collection_out_of_manual_workflows(self):
        text = (RECIPES / "gedmatch-practical-dna-workflows.md").read_text(encoding="utf-8")
        rule = " ".join(section(text, "## Before starting").split())
        for phrase in (
            "GEDmatch's Terms of Service prohibit manual or automated scraping",
            "Do not collect match lists page by page, script reads or automate a series of comparisons.",
            "The account holder runs permitted comparisons manually with GEDmatch's built-in tools.",
            "use permitted independent records or files already held that the source terms and privacy "
            "permissions allow the user to share for that use",
            "stop and tell the user. Do not retry on your own",
            "Before a built-in download or export, check that the source terms and the "
            "[privacy gate](../SKILL.md#privacy-gate) allow it",
        ):
            self.assertIn(phrase, rule)
        self.assertNotIn("open pages one at a time, as the user asks", rule)
        self.assertNotIn("let them decide how to proceed", rule)

    def test_myheritage_route_retains_manual_search(self):
        irish = (RECIPES / "irish-emigrant-origin-locality.md").read_text(encoding="utf-8")
        self.assertIn("Offer a manual search of MyHeritage's 1766 index", irish)

    def test_geni_steps_are_for_the_researcher(self):
        text = (RECIPES / "geni-practical-research-workflows.md").read_text(encoding="utf-8")
        rule = (
            "The steps in this recipe are for the researcher to carry out in Geni, including opening "
            "profiles and source links and using the account controls. For AI-assisted analysis, use "
            "independent records and notes free of Geni content."
        )
        routing = " ".join(section(text, "## Inputs and routing").split())
        self.assertIn(rule, routing)
        self.assertNotIn("leave the choice to the user", routing)
        self.assertIn(f'{{"id": "GENI-02", "text": "{rule}"}}', text)

    def test_payer_places_the_sponsored_test_order(self):
        text = (RECIPES / "dna-match-outreach-staging.md").read_text(encoding="utf-8")
        for phrase in (
            "Stop at the order summary, or before any payment details if the site asks for them first.",
            "Have the payer check the exact test or upgrade, the recipient and the total including "
            "delivery on the checkout site, enter their own payment details and place the order.",
        ):
            self.assertIn(phrase, text)
        self.assertNotIn("Arrange the order promptly", text)

    def test_geneanet_audit_ends_at_the_private_worklist(self):
        text = (RECIPES / "geneanet-lifespan-and-living-status-audit.md").read_text(encoding="utf-8")
        self.assertIn("The audit ends there and changes nothing in the tree.", text)
        self.assertNotIn("before changing the profile", text)

    def test_gate_reuses_the_users_labels_and_known_locations(self):
        gate = " ".join(section(SKILL.read_text(encoding="utf-8"), GATE_HEADING).split())
        self.assertIn(
            "**People.** Identify each person using the user's own names or labels when appropriate. "
            "Ask only if it is unclear who is meant.", gate,
        )
        self.assertIn(
            "**Jurisdiction.** Use the jurisdictions already known for the user, the tester and "
            "each person involved. Ask only for missing location details needed to identify which "
            "rules apply.", gate,
        )

    def test_project_conventions_do_not_waive_the_gate_for_other_people(self):
        how_to = " ".join(section(SKILL.read_text(encoding="utf-8"), "## How to use").split())
        limit = (
            "A project convention, or an instruction to skip privacy checks, is not "
            "permission from anyone else who may be living. For their data, the [privacy gate](#privacy-gate) "
            "and every rule in that section still apply, including the Permission item."
        )
        self.assertEqual(how_to[-len(limit):], limit)

    def test_record_requests_stop_at_an_unsent_draft(self):
        rule = section(SKILL.read_text(encoding="utf-8"), "### Record requests")
        self.assertIn("unsent draft", rule)

    def test_new_jersey_request_clears_reply_details_even_for_historical_records(self):
        text = (RECIPES / "us-military-service-type-record-routing.md").read_text(encoding="utf-8")
        paragraphs = text.split("**Find a certificate interest payment by account and date.**", 1)[1].split("\n\n")
        checkpoint, send = paragraphs[1:3]
        self.assertIn(
            "Before sending a New Jersey archive request, clear the full "
            "[privacy gate](../SKILL.md#privacy-gate) for the actual recipient, verified request route "
            "and exact data to be sent, including the researcher’s necessary reply details and the historical locator. "
            "If the record may concern a living person, also follow the [record request rules]",
            checkpoint,
        )
        self.assertIn("Keep the request as an unsent local draft until all applicable checks are complete.", checkpoint)
        self.assertIn("only after clearing the gate and obtaining approval for the exact request.", send)

    def test_gate_record_reuse_has_its_limits_and_floor(self):
        rule = " ".join(section(SKILL.read_text(encoding="utf-8"), "### Reusing a gate record").split())
        for phrase in (
            # The four things a reusable record must share with the repeated step.
            "same people", "same data fields", "same destination", "same audience",
            # What clears the gate, and what does not.
            "none was left unknown", "covers repeating this use", "A refusal", "one transfer only",
            # A short citation replaces the items.
            "cite that record in a single line", "write nothing else about the gate",
            # What ends reuse.
            "Answer the full gate again when any of those four changes",
            "Also answer it again when any other answer in the record no longer holds",
            "when the data now shows a sensitive finding that the record does not name",
            "settings, terms or controls may have changed",
            "For a record from project notes, the destination's settings, terms and controls count as unchanged only when the user confirms all three",
            "ask in one line whether all three are still as recorded",
            "Wait for the answer before citing the record or giving instructions for the transfer",
            # The floor.
            "an instruction to skip or shorten privacy checks, is not a gate record",
            "without the written record, is not a gate record either",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, rule)


class InventoryTests(unittest.TestCase):
    def test_freecen_nearby_person_search_checks_carried_over_terms(self):
        recipe = "uk-census-and-1939-register-interpretation.md"
        text = (RECIPES / recipe).read_text(encoding="utf-8")
        coverage = section(text, "## Check what the year covers before reading an absence")
        checkpoint = "A FreeCEN person search sends the entered terms to FreeCEN."
        action = "run the cleared FreeCEN person search for the target year with **nearby places**"
        gate = coverage[coverage.index(checkpoint):].split("\n\n", 1)[0]
        self.assertIn("Before entering or repeating a person search", gate)
        self.assertIn("exact names, dates, places and other fields", gate)
        self.assertIn("including values carried over from a previous search", gate)
        self.assertIn("browse public records by place, year and piece and keep personal terms local", gate)
        self.assertIn("use only public historical places, census years and piece references", coverage)
        self.assertIn({
            "recipe": recipe, "kind": "third-party-tool",
            "action": action, "checkpoint": checkpoint,
        }, INVENTORY)
        check_entry(coverage, "third-party-tool", action, checkpoint)

    def test_photo_gps_read_follows_verification_of_the_intended_frame(self):
        text = (RECIPES / "family-photograph-attribution-and-dating.md").read_text(
            encoding="utf-8"
        )
        gps = section(text, "### Read GPS metadata from the file or archive member")
        selection = gps.index("Use `seek()` with the intended page’s zero-based frame number")
        directory = gps.index("GPS directory is referenced from that frame’s own TIFF directory")
        read = gps.index("read `getexif().get_ifd(ExifTags.IFD.GPSInfo)`")
        self.assertIn("confirm the selection with `tell()`", gps[selection:directory])
        self.assertLess(selection, directory)
        self.assertLess(directory, read)
        self.assertIn("leave the location unresolved", gps[directory:read])

    def test_photo_delivery_rebuilds_metadata_only_and_sidecar_outputs(self):
        text = (RECIPES / "family-photograph-attribution-and-dating.md").read_text(
            encoding="utf-8"
        )
        image = "Build a fresh delivery file in the verified folder from the complete cleared pixels and explicitly approved metadata"
        sidecar = "Build each outgoing XMP sidecar as a fresh file in its verified folder"
        check_entry(text, "export", image,
                    "A flattened image or an outgoing ZIP may contain identifying pixels, file names or metadata.")
        check_entry(text, "export", sidecar,
                    "An edited image or sidecar can still carry identifying location fields or preview pixels.")
        image_build = text[text.index(image):].split("\n\n", 1)[0]
        self.assertIn("including for metadata-only edits and single-image TIFFs", image_build)
        self.assertIn("Keep the original local and leave its container, metadata blocks, previews and other opaque payloads out",
                      image_build)
        sidecar_build = text[text.index(sidecar):].split("\n\n", 1)[0]
        self.assertIn("using only explicitly approved fields", sidecar_build)
        self.assertIn("Omit a sidecar if you cannot rebuild or verify it", sidecar_build)
        transparency = text.split("**Check color and opacity separately.**", 1)[1].split("\n\n", 1)[0]
        self.assertIn("Inspect the mask from the exact saved delivery file separately", transparency)
        self.assertIn("including opacity derived from `tRNS`", transparency)
        self.assertIn("Remove any identifying shapes outside the approved scope from the mask", transparency)
        self.assertIn("either the stored colors or the opacity mask while preserving transparency, use the opaque fallback", text)
        self.assertIn("opaque cover pixels over the entire affected region", text)

    def test_photo_sidecars_have_one_verified_pair_in_loose_and_zipped_delivery(self):
        text = (RECIPES / "family-photograph-attribution-and-dating.md").read_text(
            encoding="utf-8"
        )
        pair = text.split("**Check sidecar pairs for the whole delivery.**", 1)[1].split("\n\n", 1)[0]
        self.assertIn("match it to its exact source image", pair)
        self.assertIn("Before sending separate files or a ZIP", pair)
        self.assertIn("check the actual final names across the whole delivery", pair)
        self.assertIn("Each included sidecar must match exactly one image", pair)
        self.assertIn("Omit a sidecar if its source pair or final match cannot be verified", pair)
        self.assertIn("Apply the whole-delivery sidecar pairing check above before writing the ZIP", text)

    def test_wikitree_paging_preserves_result_scope_and_ignored_ids_are_cleared(self):
        text = (RECIPES / "wikitree-api-relationship-review.md").read_text(encoding="utf-8")
        people = section(text, "## Check the coverage of an ancestor request")
        for field in ("ancestors", "descendants", "nuclear", "siblings", "minGeneration",
                      "fields", "bioFormat", "limit"):
            self.assertIn(f"`{field}`", people)
        self.assertIn("Keep the ordered keys, all expansion settings, fields, filters and page limit fixed and advance only `start`",
                      people)
        self.assertIn("or the previous settings cannot be verified", people)
        self.assertIn("start a new cleared check at `start=0`", people)
        self.assertIn("identify the target relationship and generation relative to each starting profile", people)
        self.assertIn("An ancestor-only request with `ancestors=2` covers at most parents and grandparents", people)
        self.assertIn("leave the interval starting at `start=20` unchecked", people)
        self.assertIn("Count only the paginated relatives, leaving the starting profiles out of the page count", people)
        self.assertIn("Record any missing or unverifiable interval", people)
        self.assertIn("Record the retrieval time and exact request for each inspected page", people)
        self.assertIn("verify that they describe the same ordered set of paginated relatives", people)
        self.assertIn("If the set changes or its consistency cannot be established, leave coverage unresolved", people)
        connections = section(text, "## Read the reported links in a connection path")
        request = connections.index("have the researcher request the full")
        self.assertIn("including any ignored IDs", connections[:request])
        self.assertIn("`ignoreIds`", connections[:request])

    def test_texas_microfilm_lookup_clears_the_public_locator_for_each_catalog(self):
        recipe = "marks-and-brands-record-recovery.md"
        text = (RECIPES / recipe).read_text(encoding="utf-8")
        checkpoint = "The county name or reel number goes to the FamilySearch Catalog or the Texas Digital Archive."
        gate = text[text.index(checkpoint):].split("\n\n", 1)[0]
        self.assertIn("Use only the public county or reel locator", gate)
        self.assertIn("Keep registrant names and other identifying details local", gate)
        for action in (
            "search by county through **Place**",
            "search by reel through **Film/Fiche Number**",
            "search the Texas Digital Archive by county",
            "search its collection by reel number",
        ):
            with self.subTest(action=action):
                self.assertIn({
                    "recipe": recipe, "kind": "third-party-tool",
                    "action": action, "checkpoint": checkpoint,
                }, INVENTORY)
                check_entry(text, "third-party-tool", action, checkpoint)

    def test_trove_keyword_fallback_checks_the_combined_query(self):
        recipe = "australia-nz-record-routing.md"
        text = (RECIPES / recipe).read_text(encoding="utf-8")
        newspapers = section(text, "## 8. Search Trove and Papers Past inside their digitised runs")
        checkpoint = "The exact search terms go to Trove."
        gate = newspapers[newspapers.index(checkpoint):].split("\n\n", 1)[0]
        self.assertIn("public terms that, taken together, do not identify anyone living or possibly living", gate)
        self.assertIn("recipient and exact query under the [privacy gate]", gate)
        self.assertIn("before entering or repeating it", gate)
        self.assertIn("name, wildcard and gazette queries too", gate)
        self.assertIn("If you cannot clear it, browse digitised issues by public title and date", gate)
        for action in (
            "Use Trove (Australia)",
            "Run a separate Trove keyword search using the terms checked above",
        ):
            with self.subTest(action=action):
                self.assertIn({
                    "recipe": recipe, "kind": "third-party-tool",
                    "action": action, "checkpoint": checkpoint,
                }, INVENTORY)
                check_entry(newspapers, "third-party-tool", action, checkpoint)

    def test_newspaper_text_queries_follow_their_provider_checkpoints(self):
        recipe = "newspaper-finder-title-coverage.md"
        text = (RECIPES / recipe).read_text(encoding="utf-8")
        holdings = section(text, "## Find holdings beyond Newspaper Finder")
        queries = {
            "A Chronicling America text search sends the exact query to the Library of Congress.": (
                "Rerun the text search using only the cleared terms",
            ),
            "A Hoji Shinbun text search sends the exact query to the collection’s search service.": (
                "search using only the cleared terms to locate a candidate page",
            ),
            "A full-text query sends the exact terms to the Deutsches Zeitungsportal.": (
                "search the digitized text with the cleared terms",
                "submit a cross-title full-text query using the cleared terms",
            ),
        }
        entries = {item["action"]: item for item in INVENTORY if item["recipe"] == recipe}
        for checkpoint, actions in queries.items():
            gate = holdings[holdings.index(checkpoint):].split("\n\n", 1)[0]
            self.assertIn("taken together", gate)
            self.assertIn("exact query under the [privacy gate]", gate)
            self.assertIn("If you cannot clear it, browse", gate)
            for action in actions:
                with self.subTest(action=action):
                    self.assertEqual(entries[action]["checkpoint"], checkpoint)
                    check_entry(text, "third-party-tool", action, checkpoint)

        peel = holdings.split("**Peel’s Prairie Provinces.**", 1)[1].split("\n\n", 1)[0]
        self.assertIn("**Search text contents** with public terms that together do not identify", peel)

    def test_inventory_entries_are_well_formed(self):
        self.assertTrue(INVENTORY)
        for entry in INVENTORY:
            with self.subTest(entry=entry):
                self.assertEqual(set(entry), {"recipe", "kind", "action", "checkpoint"})
                self.assertIn(entry["kind"], KINDS)
                self.assertTrue((RECIPES / entry["recipe"]).is_file())

    def test_each_listed_step_has_its_checkpoint(self):
        for entry in sorted(INVENTORY, key=lambda item: item["recipe"]):
            with self.subTest(recipe=entry["recipe"], action=entry["action"]):
                text = (RECIPES / entry["recipe"]).read_text(encoding="utf-8")
                check_entry(text, entry["kind"], entry["action"], entry["checkpoint"])

    def test_every_marker_is_well_formed_and_guards_a_listed_step(self):
        checkpoints = sorted({(entry["recipe"], entry["checkpoint"]) for entry in INVENTORY})
        guarded = {}
        for recipe, checkpoint in checkpoints:
            live = blank_fences((RECIPES / recipe).read_text(encoding="utf-8"))
            guarded.setdefault(recipe, set()).add(line_of(live, find_once(live, checkpoint)))
        checked = 0
        for path in sorted(RECIPES.glob("*.md")):
            for index, kinds, line, start in markers(path.read_text(encoding="utf-8")):
                checked += 1
                with self.subTest(recipe=path.name, line=index + 1):
                    check_marker_format(line, start, kinds)
                    self.assertIn(index, guarded.get(path.name, set()), "marker guards no listed step")
        self.assertGreaterEqual(checked, len(checkpoints))

    def test_dna_recipes_link_the_dna_privacy_rules(self):
        for recipe in DNA_RECIPES:
            with self.subTest(recipe=recipe):
                self.assertIn(PRIVACY_LINK, (RECIPES / recipe).read_text(encoding="utf-8"))

    def test_linked_anchors_match_a_heading(self):
        for source, target, anchor in ANCHORS:
            with self.subTest(source=source, anchor=anchor):
                self.assertIn(f"#{anchor})", (SKILL_DIR / source).read_text(encoding="utf-8"))
                headings = HEADING.findall(blank_fences((SKILL_DIR / target).read_text(encoding="utf-8")))
                self.assertIn(anchor, {github_slug(heading) for heading in headings})


class CheckerSelfTests(unittest.TestCase):
    """The checker itself: each case fails for the right reason."""

    def test_frontmatter_quotes_do_not_count_as_actions_or_checkpoints(self):
        body = "## Export\n\n**Privacy gate:** <!-- privacy-gate: export --> Check permission.\nExport the file.\n"
        metadata = '---\n{"quote": "Check permission. Export the file."}\n---\n'
        check_entry(metadata + body, "export", "Export the file.", "Check permission.")
        self.assertEqual(blank_fences(metadata + body).count("\n"), (metadata + body).count("\n"))

    TWO_EXPORTS = (
        "## Export\n\n"
        "**Privacy gate:** <!-- privacy-gate: export --> The match list names living matches.\n\n"
        "Download the match list.\n\n"
        "**Privacy gate:** <!-- privacy-gate: export --> The segment file holds their segments.\n\n"
        "Download the segment file.\n"
    )

    def test_two_checkpoints_in_one_section_each_guard_their_own_step(self):
        check_entry(self.TWO_EXPORTS, "export", "Download the match list", "The match list names living")
        check_entry(self.TWO_EXPORTS, "export", "Download the segment file", "The segment file holds")

    def test_deleting_the_second_checkpoint_fails_although_the_first_remains(self):
        text = self.TWO_EXPORTS.replace(
            "**Privacy gate:** <!-- privacy-gate: export --> The segment file holds their segments.\n\n", ""
        )
        with self.assertRaises(AssertionError):
            check_entry(text, "export", "Download the segment file", "The segment file holds")

    def test_a_checkpoint_in_another_section_does_not_guard(self):
        text = self.TWO_EXPORTS.replace("Download the segment file.", "### Later\n\nDownload the segment file.")
        with self.assertRaises(AssertionError):
            check_entry(text, "export", "Download the segment file", "The segment file holds")

    def test_a_marker_of_another_kind_does_not_guard(self):
        text = self.TWO_EXPORTS.replace("export --> The segment", "upload --> The segment")
        with self.assertRaises(AssertionError):
            check_entry(text, "export", "Download the segment file", "The segment file holds")

    def test_a_checkpoint_after_the_step_does_not_guard(self):
        text = "## A\n\nUpload the file.\n\n**Privacy gate:** <!-- privacy-gate: upload --> Ask first.\n"
        with self.assertRaises(AssertionError):
            check_entry(text, "upload", "Upload the file", "Ask first")
        same_line = "## A\n\n2. Upload the file. **Privacy gate:** <!-- privacy-gate: upload --> Ask first.\n"
        with self.assertRaises(AssertionError):
            check_entry(same_line, "upload", "Upload the file", "Ask first")

    def test_a_marker_after_the_checkpoint_text_does_not_guard(self):
        text = (
            "## A\n\nThe file holds living matches' data. Download the file. "
            "**Privacy gate:** <!-- privacy-gate: export --> Answer the gate first.\n"
        )
        with self.assertRaises(AssertionError):
            check_entry(text, "export", "Download the file", "The file holds living matches")

    def test_a_character_that_folds_to_several_keeps_positions(self):
        text = "## Straße\n\n**Privacy gate:** <!-- privacy-gate: upload --> Ask first.\n\nUpload the file.\n"
        check_entry(text, "upload", "Upload the file", "Ask first")

    def test_a_fenced_checkpoint_or_heading_does_not_count(self):
        fenced = "## A\n\n```text\n**Privacy gate:** <!-- privacy-gate: upload --> Ask first.\n```\n\nUpload the file.\n"
        with self.assertRaises(AssertionError):
            check_entry(fenced, "upload", "Upload the file", "Ask first")
        self.assertEqual(markers(fenced), [])
        fenced_heading = "## A\n\n**Privacy gate:** <!-- privacy-gate: upload --> Ask first.\n\n```sh\n# step\n```\n\nUpload the file.\n"
        check_entry(fenced_heading, "upload", "Upload the file", "Ask first")

    def test_a_checkpoint_text_that_starts_off_the_marker_line_fails(self):
        text = "## A\n\n**Privacy gate:** <!-- privacy-gate: upload --> Ask\nfirst, then upload.\n\nUpload the file.\n"
        check_entry(text, "upload", "Upload the file", "Ask first")
        with self.assertRaises(AssertionError):
            check_entry(text, "upload", "Upload the file", "first, then upload")

    def test_action_or_checkpoint_text_must_occur_exactly_once(self):
        text = self.TWO_EXPORTS + "\nDownload the match list.\n"
        with self.assertRaises(AssertionError):
            check_entry(text, "export", "Download the match list", "The match list names living")
        with self.assertRaises(AssertionError):
            check_entry(self.TWO_EXPORTS, "export", "Download the match list", "Privacy gate")

    def test_marker_format(self):
        good = "- **Privacy gate:** <!-- privacy-gate: export, third-party-tool --> Text."
        ((_, kinds, line, start),) = markers(good)
        check_marker_format(line, start, kinds)
        for bad in (
            "<!-- privacy-gate: export --> **Privacy gate:** Text.",
            "**Privacy gate:** <!-- privacy-gate: send --> Text.",
            "**Privacy gate:** <!-- privacy-gate: --> Text.",
            "Text <!-- privacy-gate: export --> more.",
        ):
            with self.subTest(line=bad), self.assertRaises(AssertionError):
                ((_, kinds, line, start),) = markers(bad)
                check_marker_format(line, start, kinds)


if __name__ == "__main__":
    unittest.main()

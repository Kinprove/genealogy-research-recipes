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
        action = "ask the researcher to run the cleared FreeCEN person search for the target year with **nearby places**"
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

    def test_ancestry_network_verifies_living_profile_denial_before_attachment(self):
        text = (RECIPES / "ancestry-pro-tools-tree-worklists.md").read_text(encoding="utf-8")
        neighbor = section(text, "### Add a verified neighbor")
        profile = section(text, "### Verify the linked profile’s status and audience")
        attachment = section(text, "### Add the census source for a participant")
        correction = section(text, "### Correct a linked-tree census attachment or audience")

        self.assertIn("If actual profile access exceeds approval even when the saved settings match", profile)
        self.assertIn("[shared correction checks](#correct-a-linked-tree-census-attachment-or-audience)", profile)
        self.assertIn("For a Network participant, reopen the roster entry", profile)
        self.assertIn("For an approved census destination who is outside the Network, verify the existing profile directly in the exact linked tree", profile)
        self.assertIn("Leave that person’s Network membership unchanged", profile)
        self.assertIn("For every verified destination profile, read the saved status and audience", profile)
        self.assertIn("apply the linked-tree checks to every selected person and require the roster match for each Network participant", attachment)
        new_profile = neighbor.split("After saving, check the Network roster", 1)[1]
        self.assertIn("(#verify-the-linked-profiles-status-and-audience), even if no census citation will be saved", new_profile)
        mismatch = profile.split("If the profile match is wrong or unverified,", 1)[1].split("\n\n", 1)[0]
        self.assertIn("alert the user immediately", mismatch)
        self.assertIn("(#correct-a-linked-tree-census-attachment-or-audience) even without a saved citation", mismatch)
        self.assertIn("Independently locate the profile actually saved in the approved linked tree", mismatch)
        self.assertIn("check its saved status and who can see it", mismatch)
        self.assertIn("Check its saved Living status and applicable access from the profile itself", correction)
        invitation_check = "(#check-outstanding-invitations-before-a-linked-tree-write)"
        invites = section(text, "#### Check outstanding invitations before a linked-tree write")
        self.assertIn("even if they are absent from the current roster or cannot open the tree today", invites)
        self.assertIn("Require independent evidence for each identified outstanding attempt", invites)
        self.assertIn("Keep the write pending if access could be restored outside the approved audience", invites)
        self.assertLess(neighbor.index(invitation_check), neighbor.index("choose **Add new person**"))
        self.assertLess(attachment.index(invitation_check), attachment.index("use the record’s **Save** control"))
        status = attachment.index("(#verify-the-linked-profiles-status-and-audience)")
        self.assertLess(status, attachment.index("use the record’s **Save** control"))
        self.assertLess(status, attachment.index("choose **Add from saved sources**"))
        self.assertIn("Keep new census attachments and additions to saved facts pending", correction)
        self.assertIn("ancestry-tree-invitation-and-access-audit.md#restrict-confirmed-excess-access", correction)
        regrant = correction.index("ancestry-tree-invitation-and-access-audit.md#check-invitations-that-could-restore-withdrawn-access")
        denial = correction.index("verify from the same verified account that access to the exact previously exposed living-profile details is denied")
        first_save = correction.index("If the profile access problem arose before the first census attachment")
        self.assertLess(regrant, first_save)
        self.assertLess(denial, first_save)
        self.assertIn("without revealing additional details", correction)
        self.assertIn("if any invitation could restore unapproved access or its ability to do so is unverified", correction)

    def test_ancestry_network_checks_the_public_profile_and_living_restriction_before_the_first_save(self):
        text = (RECIPES / "ancestry-pro-tools-tree-worklists.md").read_text(encoding="utf-8")
        profile = section(text, "### Verify the linked profile’s status and audience")
        attachment = section(text, "### Add the census source for a participant")
        saved = section(text, "#### Verify the saved linked-tree census citation")
        action = "ask the verified non-invited viewer to check the exact linked-tree profile’s public view"
        checkpoint = "A public profile access check can disclose the exact linked-tree profile and family associations."
        check_entry(text, "contact", action, checkpoint)
        public = profile.index("For a public linked tree, before attaching a census or adding facts")
        self.assertIn("neither ownership nor invited access to that tree", profile[public:profile.index(action)])
        self.assertIn("can use only the approved public route", profile[public:profile.index(action)])
        self.assertIn("same clearance and independent check to the exact former public profile route", profile[public:profile.index(action)])
        self.assertIn("including after the linked tree becomes private and unsearchable", profile[public:profile.index(action)])
        self.assertIn("exact non-invited account, private channel, message and approved public profile locator or route", profile[:public])
        self.assertIn("the check could disclose a new detail about anyone who is or may be living", profile[:public])
        self.assertIn("verifies the public restriction on their details without revealing any new details", profile[public:])
        self.assertIn("Record the public result separately from saved settings and invited access", profile[public:])
        self.assertIn("keep census attachments and additions to facts pending", profile[public:])
        self.assertIn("require a denial on the exact former route and rule out membership or other access prerequisites", profile[public:])
        self.assertIn("follow the [shared correction checks](#correct-a-linked-tree-census-attachment-or-audience)", profile[public:])
        approval = attachment.index("require the independent public profile result before saving")
        self.assertIn("when withdrawing earlier direct public profile access", attachment[:approval])
        self.assertLess(approval, attachment.index("use the record’s **Save** control for that profile"))
        self.assertIn("ask the separately cleared non-invited viewer to check the exact saved census citation", saved)
        citation_request = saved.index("ask the separately cleared non-invited viewer to check the exact saved census citation")
        citation_public_check = saved.index("independently verify that the chosen account has no ownership or invited access")
        self.assertIn("can use only the cleared public route", saved[citation_public_check:citation_request])
        self.assertIn("Withhold the request if either check is unverified", saved[citation_public_check:citation_request])
        self.assertLess(text.index(action), text.index("use the record’s **Save** control for that profile"))
        self.assertLess(text.index("use the record’s **Save** control for that profile"),
                        text.index("ask the separately cleared non-invited viewer to check the exact saved census citation"))
        marker = "**Privacy gate:** <!-- privacy-gate: contact --> " + checkpoint
        premature = text.replace(action, "", 1).replace(marker, action + "\n\n" + marker, 1)
        with self.assertRaisesRegex(AssertionError, "checkpoint comes after the action"):
            check_entry(premature, "contact", action, checkpoint)

    def test_ancestry_network_verifies_private_search_discoverability_at_both_saves(self):
        recipe = "ancestry-pro-tools-tree-worklists.md"
        text = (RECIPES / recipe).read_text(encoding="utf-8")
        profile = section(text, "### Verify the linked profile’s status and audience")
        attachment = section(text, "### Add the census source for a participant")
        saved = section(text, "#### Verify the saved linked-tree census citation")
        selection = section(text, "#### Add or verify the Network citation")
        correction = section(text, "### Correct a linked-tree census attachment or audience")
        profile_action = "ask that non-invited viewer to check the exact profile’s discoverability through the applicable Ancestry search result or hint"
        source_action = "ask that non-invited viewer to check the exact saved census citation’s discoverability through the applicable Ancestry search result or hint"
        checked_routes = (
            (profile, profile_action, "A public profile access check can disclose the exact linked-tree profile and family associations."),
            (saved, source_action, "A public census citation access check can disclose the exact linked-tree citation and family associations."),
        )
        rows = {item["action"]: item for item in INVENTORY if item["recipe"] == recipe}
        for block, action, checkpoint in checked_routes:
            with self.subTest(action=action):
                self.assertEqual(rows[action]["checkpoint"], checkpoint)
                check_entry(text, "contact", action, checkpoint)
                before_action = block[block.index(checkpoint):block.index(action)]
                self.assertIn("neither ownership nor invited access to that tree", before_action)
                self.assertIn("or when verifying withdrawal of earlier private-tree search or hint exposure", before_action)
                self.assertIn("Use only a cleared existing result or a cleared non-identifying browsing route", before_action)
                self.assertIn("Do not send the viewer a new identifying query or submit one to Ancestry", before_action)
                moved = text.replace(action, "", 1).replace(checkpoint, action + "\n\n" + checkpoint, 1)
                with self.assertRaisesRegex(AssertionError, "checkpoint comes after the action"):
                    check_entry(moved, "contact", action, checkpoint)
        public_withdrawal = "or when verifying withdrawal of earlier public access"
        self.assertIn(public_withdrawal, saved)
        self.assertIn("including one that has always been private", saved)
        self.assertIn("A direct citation view leaves discoverability unverified", saved)
        self.assertIn("Verify search and hint exposure on each applicable route", saved)
        self.assertIn("including the saved census row, attached facts and identifying profile details or family associations", saved)
        self.assertIn("keep discoverability unverified and the Network selector closed", saved)
        self.assertIn("alert the user and follow the [shared correction checks]", profile[profile.index(profile_action):])
        self.assertIn("require the independent profile discoverability result and clearance of proposed exposure", attachment[:attachment.index("use the record’s **Save** control")])
        routes = profile[profile.index("Identify every applicable search-result and hint route"):]
        self.assertIn("After clearance for each route", routes[:routes.index(profile_action)])
        self.assertIn("Verify both when both apply", routes)
        self.assertIn("clear what the proposed citation and facts could expose through each applicable route separately", routes)
        self.assertIn("mark that route unverified and keep the attachment and any added facts pending", routes)
        self.assertIn("for every applicable search-result and hint route before that same save",
                      attachment[:attachment.index("use the record’s **Save** control")])
        self.assertLess(text.index(profile_action), text.index("use the record’s **Save** control"))
        self.assertLess(text.index(source_action), text.index("Open the Network source selector"))
        self.assertTrue(selection.split("\n\n", 1)[1].startswith("Open the Network source selector only after the [linked-tree citation and access checks]"))
        self.assertIn("on the same cleared search or hint route and from the same verified account under the corrected saved settings", correction)

    def test_ancestry_network_verifies_the_full_census_save_selection_and_readback(self):
        recipe = "ancestry-pro-tools-tree-worklists.md"
        text = (RECIPES / recipe).read_text(encoding="utf-8")
        attachment = section(text, "### Add the census source for a participant")
        saved = section(text, "#### Verify the saved linked-tree census citation")
        selector = section(text, "#### Add or verify the Network citation")
        action = "use the record’s **Save** control for that profile."
        checkpoint = "Saving the census to a profile attaches the record and may add facts to that profile in Ancestry."
        check_entry(text, "link", action, checkpoint)
        selection = attachment[attachment.index(checkpoint):attachment.index(action)]
        for required in (
            "for that full selection before saving",
            "Inspect every selected person and fact, including any offered relatives",
            "Deselect every unapproved person, fact or relationship, even if the census supports it",
            "cannot clear an extra selection, keep the citation local",
            "Recheck the final selection against the approval immediately before saving",
        ):
            self.assertIn(required, selection)
        readback = saved.split("For a first, corrected or already attached citation,", 1)[0]
        for required in (
            "ancestry-record-search-recovery.md#check-the-saved-record-on-each-intended-person",
            "Independently reopen every selected profile and any other profile the save indicates it changed",
            "each person’s own row, and resulting facts and relationships with that person’s approved change",
            "Check those authorized unchecked profiles for an unexpected attachment or added fact",
            "if you cannot establish the complete affected scope or verify a required profile, keep the selector closed",
            "for each affected profile and change. Correct or contain only exact changes authorized under that gate",
        ):
            self.assertIn(required, readback)
        self.assertIn("for every approved destination profile before attaching a census", attachment[:attachment.index(action)])
        self.assertIn("clear what each proposed audience can see through the citation", selection)
        self.assertIn("the underlying index, transcription and schedule image reachable from it", selection)
        self.assertIn("Check details of unselected people, including living or possibly living relatives", selection)
        self.assertIn("Keep the citation local if any reachable material is outside approval or its disclosure cannot be established and cleared", selection)
        self.assertIn("Open the Network source selector only after the [linked-tree citation and access checks]", selector)

    def test_ancestry_network_separates_tree_visibility_and_collection_entitlement(self):
        text = (RECIPES / "ancestry-pro-tools-tree-worklists.md").read_text(encoding="utf-8")
        profile = section(text, "### Verify the linked profile’s status and audience")
        saved = section(text, "#### Verify the saved linked-tree census citation")
        correction = section(text, "### Correct a linked-tree census attachment or audience")
        check = "[viewer entitlement check](#check-the-viewers-tree-and-record-entitlement)"
        help_heading = "##### Check the viewer’s tree and record entitlement"
        entitlement = section(text, help_heading)
        self.assertIn("Apply the " + check + " before treating a denial as proof", profile)
        self.assertIn("Apply the " + check + " to every affected profile and applicable route", saved)
        self.assertIn("Apply the " + check + " before recording any denial as proof", correction)
        for required in (
            "record which citation details and attached facts the viewer can see in the tree",
            "Record separately whether the viewer can open the underlying census index entry, transcription or image",
            "A visible citation or fact is still visible when the underlying image is blocked",
            "check the exact account’s current tree-view eligibility and its plan’s coverage for the record’s country, host and collection",
            "If a free account, subscription level or collection entitlement could explain a denial needed to verify the audience, leave that result unverified and keep the Network selector closed",
        ):
            self.assertIn(required, entitlement)
        self.assertLess(text.index(help_heading), text.index("Open the Network source selector"))

    def test_ancestry_network_verifies_and_contains_relationship_only_census_changes(self):
        recipe = "ancestry-pro-tools-tree-worklists.md"
        text = (RECIPES / recipe).read_text(encoding="utf-8")
        attachment = section(text, "### Add the census source for a participant")
        saved = section(text, "#### Verify the saved linked-tree census citation")
        correction = section(text, "### Correct a linked-tree census attachment or audience")
        before_save = attachment[:attachment.index("use the record’s **Save** control for that profile")]
        baseline = before_save.index("record the relevant existing relationships alongside the prior sources and facts")
        self.assertIn("For every profile the multi-person save could affect", before_save[:baseline])
        self.assertIn("Before every initial or replacement save to a single profile, record that profile’s relevant saved sources, facts and relationships", before_save[:baseline])
        self.assertIn("If you cannot verify the prior sources or facts needed for readback, keep the citation local", before_save[baseline:])
        self.assertIn("both exact profile references, its relationship type and direction where applicable, or the verified absence of that link", before_save[baseline:])
        self.assertIn("If you cannot establish the relevant relationship baseline for the proposed save, keep the citation local", before_save[baseline:])
        self.assertIn("Compare each affected profile’s relevant saved relationships with the recorded baseline and the approved changes", saved)
        self.assertIn("Record the saved profile, citation, facts and relationship results separately", saved)
        self.assertIn("even if only a relationship changed and the citation and facts are correct", saved)
        relationship_access = saved.split("For each relationship added or changed by the save,", 1)[1]
        self.assertIn("both affected linked-tree profiles before opening the Network selector", relationship_access)
        self.assertIn("separately authorized read-only item access check for each applicable audience and exact profile route", relationship_access)
        self.assertIn("Keep the selector closed", relationship_access)
        self.assertIn("either route can reveal the link beyond approval or its access remains unverified", relationship_access)
        action = "Use the supported relationship control for the authorized correction"
        checkpoint = "An audience correction can change who sees the Network, linked-tree profile or census source. Correcting a census attachment can also change the citation or facts saved in the linked tree."
        entry = {"recipe": recipe, "kind": "publish", "action": action, "checkpoint": checkpoint}
        self.assertIn(entry, INVENTORY)
        check_entry(text, "publish", action, checkpoint)
        self.assertIn("same containment checks to a wrong or unresolved linked-tree relationship even if the citation and facts are correct", correction)
        self.assertIn("obtain approval for both exact linked profiles, the prior and intended relationship type and direction", correction[correction.index(checkpoint):correction.index(action)])
        self.assertIn("keep the relationship correction and any retry pending", correction[correction.index(action):])
        self.assertIn("reopen both exact affected profiles within the authorized read scope", correction)
        self.assertIn("Read back the saved profile, citation and facts separately from the relationship and its applicable access", correction)
        self.assertIn("Keep the selector closed and repeat saves pending if any required relationship result remains unverified", correction)
        marker = "**Privacy gate:** <!-- privacy-gate: publish --> " + checkpoint
        premature = text.replace(action, "", 1).replace(marker, action + "\n\n" + marker, 1)
        with self.assertRaisesRegex(AssertionError, "checkpoint comes after the action"):
            check_entry(premature, "publish", action, checkpoint)

    def test_ancestry_network_verifies_the_saved_source_audience_before_opening_selector(self):
        text = (RECIPES / "ancestry-pro-tools-tree-worklists.md").read_text(encoding="utf-8")
        attachment = section(text, "### Add the census source for a participant")
        self.assertIn("#### Verify the saved linked-tree census citation", attachment)
        self.assertIn("#### Add or verify the Network citation", attachment)
        saved = section(text, "#### Verify the saved linked-tree census citation")
        selection = section(text, "#### Add or verify the Network citation")
        entry = "(#verify-the-saved-linked-tree-census-citation)"
        save = attachment.index("use the record’s **Save** control for that profile")
        self.assertIn("If it is already attached, continue directly to the [saved linked-tree citation check]" + entry,
                      attachment[:save])
        self.assertIn("Immediately continue to the [saved linked-tree citation check]" + entry,
                      attachment[save:attachment.index("#### Verify the saved linked-tree census citation")])
        for required in ("saved citation identifies the intended census row", "saved facts match the approved selection",
                         "Verify the saved audience of the exact census source and attached facts against their approval",
                         "verify-actual-access-from-the-approved-account", "verified linked-tree citation locator or route",
                         "each applicable independent access result"):
            self.assertIn(required, saved)
        self.assertIn("source audience or applicable independent access exceeds approval or remains unverified", saved)
        self.assertIn("For every saved citation, including one already attached when you started", saved)
        self.assertIn("ancestry-tree-invitation-and-access-audit.md#check-invitations-that-could-restore-withdrawn-access", saved)
        self.assertIn("Require independent evidence tied to each identified invitation", saved)
        self.assertIn("Keep the selector closed and dependent sharing on hold while any relevant invitation", saved)
        self.assertIn("alert the user immediately and use the [shared correction checks]", saved)
        self.assertIn("even if the row and facts are correct, no Network source exists or you plan no Network operation", saved)
        self.assertIn("Keep the selector closed", saved)
        self.assertLess(selection.index("Open the Network source selector only after"),
                        selection.index("choose **Add from saved sources**"))
        self.assertIn("before reopening it", selection)

    def test_ancestry_network_verifies_the_public_citation_route_without_invited_access(self):
        text = (RECIPES / "ancestry-pro-tools-tree-worklists.md").read_text(encoding="utf-8")
        saved = section(text, "#### Verify the saved linked-tree census citation")
        network = section(text, "#### Add or verify the Network citation")
        action = "ask the separately cleared non-invited viewer to check the exact saved census citation"
        checkpoint = "A public census citation access check can disclose the exact linked-tree citation and family associations."
        check_entry(text, "contact", action, checkpoint)
        public = saved.index("For a public linked tree, or when verifying withdrawal of earlier public access")
        before_contact = saved[saved.index(checkpoint):public]
        for required in ("exact non-invited account, private channel, message and verified public item locator or route",
                         "saved census row, attached facts and associated profile information",
                         "Keep the locator local if the reach or clearance is uncertain"):
            self.assertIn(required, before_contact)
        check = saved[public:]
        self.assertIn("no ownership or invited access to that tree", check)
        self.assertIn("only the cleared public route", check)
        self.assertIn("exact saved census row, attached facts and any identifying details or associations", check)
        self.assertIn("Record the public result separately from invited-account results and saved settings", check)
        self.assertIn("record public access as unverified and keep the Network selector closed", check)
        self.assertIn("Open the Network source selector only after the [linked-tree citation and access checks]", network)
        marker = "**Privacy gate:** <!-- privacy-gate: contact --> " + checkpoint
        moved = text.replace(action, "", 1).replace(marker, action + "\n\n" + marker, 1)
        with self.assertRaisesRegex(AssertionError, "checkpoint comes after the action"):
            check_entry(moved, "contact", action, checkpoint)

    def test_ancestry_network_corrects_the_exact_initial_source_without_a_network_attachment(self):
        text = (RECIPES / "ancestry-pro-tools-tree-worklists.md").read_text(encoding="utf-8")
        correction = section(text, "### Correct a linked-tree census attachment or audience")
        start = "This correction starts in the linked tree even without a Network source"
        self.assertIn(start, correction)
        self.assertLess(correction.index(start), correction.index("<!-- privacy-gate: publish -->"))
        self.assertIn("If a census attachment was already saved, read back its correction in the source list", correction)
        self.assertIn("verify denial for that exact linked-tree citation or those facts from the same verified account", correction)
        self.assertIn("resume at the [saved linked-tree citation check](#verify-the-saved-linked-tree-census-citation)", correction)
        self.assertIn("exact source audience and applicable independent access match approval", correction)

    def test_ancestry_network_verifies_the_complete_selected_and_saved_source_set(self):
        text = (RECIPES / "ancestry-pro-tools-tree-worklists.md").read_text(encoding="utf-8")
        add = section(text, "#### Add or verify the Network citation")
        saved = section(text, "##### Verify the complete saved Network source set")
        correction = section(text, "### Correct a linked-tree census attachment or audience")
        action = "use **Add selected sources** for the checked census entry"
        checkpoint = "The Network adds a source already saved to a participant, and that source in the linked tree follows the tree’s privacy settings."
        check_entry(text, "link", action, checkpoint)
        start = add.index("record the complete current set of participant–citation associations that the save could affect")
        choose = add.index("choose **Add from saved sources**")
        save = add.index(action)
        self.assertIn("including every saved source for the intended participant", add[start:choose])
        self.assertIn("exact Network, linked-tree profile and verified citation references", add[start:choose])
        self.assertIn("If you cannot establish the complete relevant baseline, keep the addition pending", add[start:choose])
        self.assertIn("full selection of source associations", add[add.index(checkpoint):choose])
        self.assertIn("Use the individual checkbox for the approved citation", add[choose:save])
        self.assertIn("Inspect every checked entry, including any selection already present", add[choose:save])
        self.assertIn("Deselect every extra entry and confirm that all and only the approved association is selected", add[choose:save])
        self.assertIn("close the selector without saving", add[choose:save])
        self.assertIn("Immediately use the [complete saved Network source check]", add[save:])
        self.assertIn("Use the complete list for that scope before applying any filter", saved)
        self.assertIn("Compare the exact saved associations with the baseline plus all and only the approved additions", saved)
        self.assertIn("Check for extra, duplicate, missing or changed associations, including an unexpected citation for the intended participant", saved)
        self.assertIn("A matching count or one matching citation leaves the set unverified", saved)
        self.assertIn("separately verify the [saved participant, citation and audiences]", saved)
        self.assertIn("pause dependent use, further saves and sharing", saved)
        self.assertIn("Correct or contain only exact changes authorized under that gate", saved)
        self.assertIn("no other change remains unresolved", saved)
        self.assertIn("with a fresh baseline and the same original approval scope", saved)
        self.assertIn("compare the whole relevant saved set against the recorded baseline and the remaining originally approved changes", correction)

    def test_ancestry_network_verifies_the_saved_participant_independently_of_the_census_row(self):
        text = (RECIPES / "ancestry-pro-tools-tree-worklists.md").read_text(encoding="utf-8")
        selection = section(text, "#### Add or verify the Network citation")
        self.assertIn("##### Verify the saved Network participant and citation", selection)
        saved = section(text, "##### Verify the saved Network participant and citation")
        before_save = selection[:selection.index("use **Add selected sources**")]
        self.assertIn("select the participant who resolves to the recorded exact approved linked-tree profile", before_save)
        self.assertIn("If it is already listed, use the [saved Network participant and citation check]", before_save)
        self.assertIn("Keep a replacement save pending until the earlier association is verified or corrected", before_save)
        exact = saved.index("Compare its exact tree and profile reference with the approved reference recorded before selection")
        self.assertIn("Through the verified roster entry of that saved participant", saved[:exact])
        self.assertIn("mark the participant unverified", saved[exact:])
        stop = saved.index("If the saved participant resolves to a different profile or remains unverified")
        row = saved.index("After verifying the participant, confirm that the reopened citation")
        self.assertLess(exact, stop)
        self.assertLess(stop, row)
        self.assertIn("[shared correction checks](#correct-a-linked-tree-census-attachment-or-audience)", saved[stop:row])
        self.assertIn("even when the census row, saved facts and audiences otherwise match approval", saved[stop:row])

    def test_ancestry_network_contains_a_wrong_participant_and_retries_only_the_approved_profile_and_row(self):
        text = (RECIPES / "ancestry-pro-tools-tree-worklists.md").read_text(encoding="utf-8")
        correction = section(text, "### Correct a linked-tree census attachment or audience")
        gate = correction.index("<!-- privacy-gate: publish -->")
        remove = correction.index("use **Remove from network** for that exact citation")
        self.assertIn("include the Network association and its possible disclosure in the access check", correction[:gate])
        self.assertIn("leave edits or removals of that association pending while you verify it", correction[gate:remove])
        self.assertIn("wrong saved Network citation or participant association is exactly identified", correction[gate:remove])
        self.assertIn("record the complete current set of affected participant–citation associations", correction[gate:remove])
        self.assertIn("even for an already-listed source without an addition baseline", correction[gate:remove])
        self.assertIn("Keep removal pending if the exact association or complete baseline is unverified", correction[gate:remove])
        self.assertIn("the pre-removal set minus only the authorized association", correction[remove:])
        self.assertIn("Verify that exact association is gone and the other relevant associations are retained", correction[remove:])
        self.assertIn("only once the removal and applicable audience checks are verified", correction[remove:])
        self.assertIn("same originally approved exact tree profile and census row", correction[remove:])
        self.assertIn("[saved Network participant and citation](#verify-the-saved-network-participant-and-citation) against the original approved profile and row", correction[remove:])

    def test_ancestry_audio_contains_unsafe_content_even_with_approved_access(self):
        recipe = "ancestry-browser-audio-upload.md"
        text = (RECIPES / recipe).read_text(encoding="utf-8")
        verify = section(text, "### Verify the saved recording")
        correction = section(text, "### Correct the saved recording")
        self.assertIn("If the saved title, description, links or audience differ from approval", verify)
        self.assertIn("If playback reveals unapproved content, stop and use the [correction checks]", verify)
        self.assertIn("Check any offered transcript for uncleared details", verify)
        self.assertIn("If playback is unavailable, incomplete or inconclusive, mark it unverified and use the correction checks if other viewers may already reach the item.", verify)
        self.assertIn("if the offered transcript cannot be verified and other viewers may already reach it", verify)
        self.assertIn("even when the saved audience and profile links match approval", correction)
        self.assertIn("Use the same containment if complete playback, either saved detail or an offered transcript cannot be verified and other viewers may already reach it.", correction)
        visibility_trigger = "Use the same containment for confirmed excess visibility even when the file, details and links match approval"
        self.assertIn(visibility_trigger, correction)
        visibility = correction.index(visibility_trigger)
        unknown = correction.index("if actual audience remains unverified and the recording may already be accessible")
        locator = correction.index("Record the exact item locator and all known linked locations locally before changing anything")
        removal = correction.index("seek separate authorization for permanent removal")
        self.assertLess(visibility, unknown)
        self.assertLess(locator, visibility)
        self.assertLess(unknown, removal)
        audit = correction.index("(ancestry-tree-invitation-and-access-audit.md#restrict-confirmed-excess-access)")
        self.assertLess(audit, correction.index("restrict the exact unsafe recording using a supported control"))
        actions = (
            "restrict the exact unsafe recording using a supported control",
            "remove the exact unsafe recording using the verified removal control",
            "choose **Delete audio** and confirm **Delete**",
        )
        entries = {entry["action"]: entry for entry in INVENTORY if entry["recipe"] == recipe}
        marker = "**Privacy gate:** <!-- privacy-gate: publish --> Restricting"
        for action in actions:
            with self.subTest(action=action):
                entry = entries[action]
                self.assertEqual(entry["kind"], "publish")
                check_entry(text, entry["kind"], action, entry["checkpoint"])
                moved = text.replace(action, "", 1).replace(marker, action + "\n\n" + marker, 1)
                with self.assertRaisesRegex(AssertionError, "checkpoint comes after the action"):
                    check_entry(moved, entry["kind"], action, entry["checkpoint"])
        self.assertIn("For a retained item, reopen the exact recording", correction)
        self.assertIn("For a removed item, check the preserved item locator, the whole-tree Gallery and each known linked location", correction)

    def test_ancestry_audio_contains_unsafe_associations_when_unlink_is_unverified(self):
        recipe = "ancestry-browser-audio-upload.md"
        text = (RECIPES / recipe).read_text(encoding="utf-8")
        correction = section(text, "### Correct the saved recording")
        actual = section(text, "### Verify actual recording access")
        unlink_action = "choose **Unlink Person** only if that control is offered"
        steps = (
            "Record the exact item locator and all known linked locations locally",
            unlink_action,
            "verify the link’s absence from the item and affected profile routes",
            "an unsafe association that cannot be identified, unlinked or independently verified gone",
            "If the complete saved profile list cannot be verified and an unsafe association remains possible",
            "restrict the exact unsafe recording using a supported control",
            "seek separate authorization for permanent removal",
        )
        for step in steps:
            self.assertIn(step, correction)
        offsets = [correction.index(step) for step in steps]
        self.assertEqual(offsets, sorted(offsets))
        audience = correction.split("Before unlinking, establish who could hear the recording", 1)[1]
        before_unlink = audience.split(unlink_action, 1)[0]
        self.assertIn("whether losing a link to a living person could widen access in a public tree", before_unlink)
        self.assertIn("the release covers that audience’s access to the exact recording and any transcript", before_unlink)
        self.assertIn("obtain authorization for a supported recording restriction first", before_unlink)
        self.assertIn("its protection does not depend on the link to be removed", before_unlink)
        self.assertIn("Keep unlinking pending if that restriction cannot be verified", before_unlink)
        self.assertIn("even when the media, details and audience match approval", correction)
        self.assertIn("If a restriction leaves excess access or an unsafe association visible", correction)
        self.assertIn("while an unapproved profile link remains saved, keep the link unresolved and hold dependent sharing", correction)
        self.assertIn("after the latest save, unlink, restriction or removal", actual)
        self.assertIn("Verify the visibility of the association separately from access to the audio and its details", actual)
        self.assertIn("Check the preserved item locator and every affected linked route, including formerly linked profiles", actual)
        self.assertIn("including any profile and association the route may reveal, even when you expect denial", actual)
        entry = next(row for row in INVENTORY if row["recipe"] == recipe and row["action"] == unlink_action)
        check_entry(text, entry["kind"], unlink_action, entry["checkpoint"])

    def test_ancestry_audio_uses_same_actual_access_check_before_sharing(self):
        text = (RECIPES / "ancestry-browser-audio-upload.md").read_text(encoding="utf-8")
        save = section(text, "## Save and verify the audio item")
        verify = section(text, "### Verify the saved recording")
        correction = section(text, "### Correct the saved recording")
        recheck = "verify the exact tree, profile and approved audience again"
        self.assertIn(recheck, save)
        self.assertLess(save.index(recheck), save.index("select **Done**"))
        gate = "(#verify-actual-recording-access)"
        self.assertIn(gate + " before any dependent sharing", verify)
        metadata = verify.split("Before marking an existing recording verified", 1)[1]
        metadata = metadata.split("Before marking an existing interview verified", 1)[0]
        self.assertIn("embedded tags, comments, artwork and other metadata", metadata)
        self.assertIn("evidence tied to the exact saved copy", metadata)
        self.assertIn("Matching playback, duration, name and Gallery details leave embedded metadata unverified", metadata)
        self.assertIn("keep verification and dependent sharing pending", metadata)
        storage = verify.split("Before marking an existing interview verified", 1)[1]
        storage = storage.split(gate, 1)[0]
        self.assertIn("continued storage on Ancestry covers the exact saved recording or excerpt and any transcript", storage)
        self.assertIn("even if the narrator is deceased and no release change is known", storage)
        self.assertIn("continued storage permission separately from the approved viewer scope", storage)
        self.assertIn("hold sharing and follow the [correction checks](#correct-the-saved-recording)", storage)
        self.assertIn("compare the current release with everyone who can already hear the recording or read its transcript", storage)
        self.assertIn("Verify ordinary playback and transcript access for those audiences separately from storage", storage)
        self.assertIn("even when no release change is known", storage)
        self.assertIn("alert the user and follow the [authorized restriction and readback](#correct-the-saved-recording)", storage)
        self.assertIn("for both a newly uploaded recording and an existing recording found in the tree", verify)
        destination = section(text, "## Confirm the destination")
        self.assertIn("(#verify-the-saved-recording) on that item, including the independent access check before dependent sharing", destination)
        self.assertIn(gate + " for the final retained or removed state", correction)
        actual = section(text, "### Verify actual recording access")
        self.assertIn("separately authorized independent read-only view", actual)
        self.assertIn("same recording and verified account", actual)
        self.assertIn("before involving any viewer", actual)
        self.assertIn("even when you expect denial", actual)
        self.assertIn("each required retained viewer can open the item and play the cleared recording", actual)
        self.assertIn("each affected excluded account or route", actual)
        outstanding = actual.split("For any retained recording, including one you found already saved", 1)[1]
        outstanding = outstanding.split("**Privacy gate:**", 1)[0]
        self.assertIn("ancestry-tree-invitation-and-access-audit.md#check-invitations-that-could-restore-withdrawn-access", outstanding)
        self.assertIn("including a first grant to someone who has never had access", outstanding)
        self.assertIn("Require independent evidence tied to each exact attempt", outstanding)
        self.assertIn("Keep verification and dependent sharing pending until each relevant invitation is resolved", outstanding)
        self.assertIn("each applicable outstanding invitation is verified unable to grant access outside approval", actual)
        self.assertIn("For a permanent removal, verify denial along each affected former route", actual)
        self.assertIn("Keep dependent sharing on hold if any required check fails or cannot be verified", actual)

        audit_recipe = "ancestry-tree-invitation-and-access-audit.md"
        self.assertIn(f"({audit_recipe}#verify-actual-access-from-the-approved-account)", actual)
        audit = (RECIPES / audit_recipe).read_text(encoding="utf-8")
        check = section(audit, "## Verify actual access from the approved account")
        checkpoint, = [line for line in check.splitlines() if "<!-- privacy-gate: contact -->" in line]
        self.assertIn("exact account, private channel, message, route and everything the account could reach", checkpoint)
        self.assertIn("even for an expected denial", checkpoint)
        self.assertIn("For a tree-wide check, send only the verified and approved tree locator and access question", checkpoint)
        self.assertIn("For a required item check, send only the verified exact item locator separately approved for that route and the access question", checkpoint)

    def test_ancestry_audio_verification_stops_before_delivery(self):
        text = (RECIPES / "ancestry-browser-audio-upload.md").read_text(encoding="utf-8")
        actual = section(text, "### Verify actual recording access")
        self.assertIn("End this workflow by reporting the verification result.", actual)
        self.assertIn("Approval for a read-only check covers that observation only.", actual)
        self.assertIn(
            "Any later delivery of a retained item requires a separate [privacy gate](../SKILL.md#privacy-gate) "
            "for the exact recording or link and accompanying details, the verified recipient, and the delivery channel.",
            actual,
        )
        self.assertIn("Keep any delivery draft local until that separate authorization is complete.", actual)
        self.assertNotIn("Share a retained item only after", actual)

    def test_ancestry_audio_requires_a_release_before_selecting_an_interview(self):
        text = (RECIPES / "ancestry-browser-audio-upload.md").read_text(encoding="utf-8")
        destination = section(text, "## Confirm the destination")
        choose = destination.index("Use **Choose files** for a single recording")
        gate = destination.index("<!-- privacy-gate: upload -->")
        self.assertLess(gate, choose)
        before_choice = destination[gate:choose]
        self.assertIn("For an interview, verify its [recording consent, release and restrictions]", before_choice)
        self.assertIn("before choosing a file, whether the narrator is living or deceased", before_choice)
        self.assertIn("its upload to the intended Ancestry tree, profile and audience", before_choice)
        self.assertIn("consent basis or release is unknown or the terms do not cover that use", before_choice)
        save = section(text, "## Save and verify the audio item")
        self.assertIn("check that any interview release covers the change", save[:save.index("select **Done**")])
        invitation_check = "ancestry-tree-invitation-and-access-audit.md#check-invitations-that-could-restore-withdrawn-access"
        self.assertIn(invitation_check, destination[:choose])
        self.assertIn("even if they no longer appear on the collaborator roster", destination[:choose])
        self.assertIn("Keep the file local if an invitation still works or its grant or usability is unverified", destination[:choose])
        self.assertIn("Reconfirm that no known or outstanding invitation can grant access outside the approved recording or transcript audience",
                      save[:save.index("select **Done**")])

    def test_ancestry_gallery_checks_for_existing_audio_before_routing_to_upload(self):
        text = (RECIPES / "ancestry-gallery-albums.md").read_text(encoding="utf-8")
        route = text.split("## Create a working album in the intended tree", 1)[0]
        self.assertIn("for a new recording after establishing it is not already saved in the intended tree", route)
        self.assertIn("[whole-tree Gallery and linked-profile check](#find-media-missing-from-a-persons-gallery)", route)
        self.assertIn("Keep a duplicate upload pending while the existing recording or its association is unresolved", route)
        gallery = section(text, "## Find media missing from a person’s Gallery")
        before_open = gallery[:gallery.index("Open that copy and inspect **Linked to**")]
        self.assertIn("Before opening any candidate audio recording from the whole-tree Gallery", before_open)
        self.assertIn("ancestry-browser-audio-upload.md#clear-possible-transcription-for-a-recording-route", before_open)
        self.assertIn("even if no upload is planned", before_open)
        self.assertIn("Keep the player closed and leave the recording and its links unverified", before_open)
        upload = (RECIPES / "ancestry-browser-audio-upload.md").read_text(encoding="utf-8")
        destination = section(upload, "## Confirm the destination")
        before_selection = destination[:destination.index("Use **Choose files**")]
        self.assertIn("Before selecting an audio file, check the intended tree’s [whole-tree Gallery and Linked to list]", before_selection)
        self.assertIn("Keep a new upload pending while an existing copy or its association is unresolved", before_selection)

    def test_ancestry_audio_checks_transcription_scope_before_file_selection(self):
        text = (RECIPES / "ancestry-browser-audio-upload.md").read_text(encoding="utf-8")
        destination = section(text, "## Confirm the destination")
        before_choice = destination.split("Use **Choose files** for a single recording", 1)[0]
        self.assertIn("automatic transcription in its app audio guide", before_choice)
        before_local_playback = before_choice[:before_choice.index("Listen to the full recording locally")]
        self.assertIn("the current release covers the exact local recording, listener and purpose of the initial inspection before playing it", before_local_playback)
        self.assertIn("leave transcription for that upload route unverified", before_choice)
        self.assertIn("Before selecting or otherwise submitting the file", before_choice)
        self.assertIn("If transcription is possible or unverified", before_choice)
        self.assertIn("require its verified release to cover automatic transcription of this exact recording or excerpt on Ancestry", before_choice)
        self.assertIn("resulting text’s possible audience, separately from playback", before_choice)
        self.assertIn("Keep the file local if transcription or its scope is outside authorization or cannot be cleared", before_choice)
        saved = section(text, "### Verify the saved recording")
        route_check = "(#clear-possible-transcription-for-a-recording-route)"
        rule = section(text, "### Clear possible transcription for a recording route")
        self.assertIn("Before opening the player, playing a recording or granting access to it", rule)
        self.assertIn("If transcription is possible or unverified", rule)
        self.assertIn("listening to the exact recording or excerpt for the intended purpose by each exact listener or granted audience", rule)
        self.assertIn("verify this playback permission in the current release even if the narrator is deceased", rule)
        self.assertIn("keep the player closed if playback permission is missing or unclear", rule)
        self.assertIn("whether it can show an existing transcript and whether that exact reader or audience may read the reachable text for the intended purpose", rule)
        self.assertIn("verify this permission in the current release even when opening the route cannot generate a new transcript", rule)
        self.assertIn("Hold the route if it could reveal text outside approval or its existing transcript access cannot be cleared", rule)
        self.assertIn("the transcript’s reachable audience for that route", rule)
        self.assertIn("separately from playback", rule)
        self.assertIn("For an interview, also verify that the current release covers that generation and possible audience", rule)
        route = saved[:saved.index("Reopen the item from the intended profile")]
        self.assertIn("Before opening the player or playing any saved recording", route)
        self.assertIn(route_check, route)
        self.assertIn("hold playback and dependent sharing", route)
        actual = section(text, "### Verify actual recording access")
        before_request = actual[:actual.index("ask the verified viewer to check the exact recording")]
        self.assertIn("Before asking an independent viewer to check any recording", before_request)
        self.assertIn(route_check + " to their exact route", before_request)
        self.assertIn("Use a route verified unable to generate or change a transcript for the independent read-only check", before_request)
        self.assertIn("If generation is possible or unverified, hold the request and dependent sharing", before_request)
        self.assertIn("(#verify-the-saved-recording), then recheck the saved transcript and its audience", before_request)
        self.assertIn("Resume independent verification only through a verified read-only route after that readback", before_request)
        checkpoint = "Opening or playing saved audio through some routes may result in Ancestry processing the recording for transcription."
        action = "Reopen the item from the intended profile’s Gallery"
        self.assertIn({"recipe": "ancestry-browser-audio-upload.md", "kind": "third-party-tool",
                       "action": action, "checkpoint": checkpoint}, INVENTORY)
        check_entry(saved, "third-party-tool", action, checkpoint)
        self.assertIn('"third-party-tool"', text.split("\n---\n", 1)[0])
        self.assertIn("generation and availability fall within the approval for transcription, even when all of the text is accurate", saved)
        self.assertIn("a transcript appears outside its approved scope, use the [correction checks]", saved)
        self.assertIn("reassess permission to store the recording or transcript on Ancestry separately from permission for viewer access", saved)
        correction = section(text, "### Correct the saved recording")
        deletion = correction.index("choose **Delete audio**")
        self.assertIn("seek separate authorization to remove the exact recording, transcript or both, even if playback and viewer access are already blocked",
                      correction[:deletion])
        remove_transcript = "Use a verified removal control for the authorized scope"
        checkpoint = ("Restricting access changes who can open the recording. "
                      "Unlinking changes where it appears and can leave it available through the tree or other profiles.")
        self.assertIn({"recipe": "ancestry-browser-audio-upload.md", "kind": "publish",
                       "action": remove_transcript, "checkpoint": checkpoint}, INVENTORY)
        check_entry(text, "publish", remove_transcript, checkpoint)
        self.assertIn("record which affected materials were verified removed and which remain or cannot be verified", correction[deletion:])
        self.assertIn("Keep unverified removal pending", correction[deletion:])
        self.assertIn("preserve the prior authorization, the observed or unverified transcription and reach", correction)
        self.assertIn("Keep that evidence through restriction or removal", correction)
        self.assertIn("including accurate text from an interview cleared only for playback", correction)
        self.assertIn("Apply the same separately authorized restriction and actual access verification when embedded metadata is outside approval or cannot be verified", correction)
        self.assertIn("through the recording, a download or a displayed detail", correction)
        self.assertIn("the affected viewer can reach any file or displayed fields that may expose the uncleared metadata", actual)

    def test_ancestry_audio_public_access_excludes_owner_and_invited_routes(self):
        text = (RECIPES / "ancestry-browser-audio-upload.md").read_text(encoding="utf-8")
        actual = section(text, "### Verify actual recording access")
        self.assertIn("neither owns the exact tree being tested nor has invited access to it", actual)
        request = actual.index("ask the verified viewer to check the exact recording")
        self.assertIn("the account’s current membership lets it view the tree through the relevant public route", actual[:request])
        self.assertIn("mark public access unverified and hold the request", actual[:request])
        self.assertIn("a denial that might be explained by membership leaves the recording restriction or removal unverified", actual)
        self.assertIn("unless the verified release covers everything that viewer could reach on the proposed route, even for an expected denial", actual)
        self.assertIn("Use only the cleared public route to the exact recording", actual)
        self.assertIn("including private access through a linked tree", actual)
        self.assertIn("isolate the public route, mark public access unverified", actual)

    def test_ancestry_audio_checks_saved_restriction_despite_unchanged_uncleared_content(self):
        text = (RECIPES / "ancestry-browser-audio-upload.md").read_text(encoding="utf-8")
        correction = section(text, "### Correct the saved recording")
        retained = correction.split("For a retained item, reopen the exact recording", 1)[1]
        self.assertIn("confirm the saved restriction and record its exact scope", retained)
        self.assertIn("(#clear-possible-transcription-for-a-recording-route)", retained)
        self.assertIn("verify the restriction through saved settings or other readback that leaves the player closed", retained)
        self.assertIn("Leave playback and any details that require the held route unverified", retained)
        self.assertIn("Check full playback and any offered transcript only once their routes have been cleared", retained)
        self.assertIn("Record any known unchanged uncleared content separately from the saved restriction", retained)
        self.assertIn("Keep content correction and dependent sharing pending while that material remains uncleared", retained)
        self.assertIn("proceed to the separately authorized access check below without repeating the same correction solely because that content is unchanged", retained)
        self.assertNotIn("(#verify-the-saved-recording)", retained)
        self.assertIn("If the correction reveals a new or changed exposure route", retained)
        self.assertIn("use further separately authorized containment", retained)
        actual = section(text, "### Verify actual recording access")
        self.assertIn("Record containment separately and keep dependent sharing pending while any content issue remains", actual)
        self.assertIn("Report a retained item as verified for sharing only after its full contents", actual)

    def test_ancestry_audio_tracks_contact_and_checks_clearance_before_asking(self):
        recipe = "ancestry-browser-audio-upload.md"
        text = (RECIPES / recipe).read_text(encoding="utf-8")
        header = text.split("\n---\n", 1)[0]
        self.assertIn('"contact": ["contact"]', header)
        actual = section(text, "### Verify actual recording access")
        action = "ask the verified viewer to check the exact recording using only the cleared route"
        entry = next(row for row in INVENTORY if row["recipe"] == recipe and row["action"] == action)
        self.assertEqual(entry["kind"], "contact")
        check_entry(text, "contact", action, entry["checkpoint"])
        marker = "**Privacy gate:** <!-- privacy-gate: contact --> " + entry["checkpoint"]
        before = actual[actual.index(marker):actual.index(action)]
        self.assertIn("shared viewer-contact gate", before)
        self.assertIn("verified account, private channel, message, exact route, item locator", before)
        self.assertIn("unless the verified release covers everything that viewer could reach on the proposed route, even for an expected denial", before)
        self.assertIn("Keep the request local if its scope or clearance is unresolved", before)
        moved = text.replace(action, "", 1).replace(marker, action + "\n\n" + marker, 1)
        with self.assertRaisesRegex(AssertionError, "checkpoint comes after the action"):
            check_entry(moved, "contact", action, entry["checkpoint"])

    def test_ancestry_audio_audits_access_before_restricting_it(self):
        recipe = "ancestry-browser-audio-upload.md"
        text = (RECIPES / recipe).read_text(encoding="utf-8")
        correction = section(text, "### Correct the saved recording")
        audit_link = "(ancestry-tree-invitation-and-access-audit.md#restrict-confirmed-excess-access)"
        self.assertIn(audit_link, correction)
        invitations = correction.index("(ancestry-tree-invitation-and-access-audit.md#check-invitations-that-could-restore-withdrawn-access)")
        self.assertLess(correction.index(audit_link), invitations)
        restriction_steps = (
            "follow the audit’s separately authorized narrower restriction",
            "use the [full revocation for the exact account]",
            "restrict the exact unsafe recording using a supported control",
        )
        step_entries = {entry["action"]: entry for entry in INVENTORY if entry["recipe"] == recipe}
        marker = "**Privacy gate:** <!-- privacy-gate: publish --> Restricting"
        for action in restriction_steps:
            with self.subTest(action=action):
                entry = step_entries[action]
                self.assertEqual(entry["kind"], "publish")
                self.assertLess(invitations, correction.index(action))
                check_entry(text, entry["kind"], action, entry["checkpoint"])
                moved = text.replace(action, "", 1).replace(marker, action + "\n\n" + marker, 1)
                with self.assertRaisesRegex(AssertionError, "checkpoint comes after the action"):
                    check_entry(moved, entry["kind"], action, entry["checkpoint"])
        self.assertIn("(ancestry-tree-invitation-and-access-audit.md#end-all-invited-access-for-the-exact-account)", correction)
        self.assertIn("verify the saved restriction and actual retained and withdrawn capabilities separately", correction)
        self.assertIn("verify loss of invited access from the exact account independently of saved roster readback", correction)

    def test_ancestry_access_reduction_checks_invitation_regrant_separately(self):
        text = (RECIPES / "ancestry-tree-invitation-and-access-audit.md").read_text(encoding="utf-8")
        prerequisite = "(#check-invitations-that-could-restore-withdrawn-access)"
        change = section(text, "## Verify a saved access change")
        self.assertIn(prerequisite, change)
        self.assertLess(change.index(prerequisite), change.index("Choose **Save Changes**"))
        self.assertIn("You can proceed with the authorized reduction while an earlier invitation remains unresolved.", change)
        self.assertIn("keep dependent sharing pending until both checks are complete", change)
        readback = change.split("reopen **Invitations**", 1)[1]
        self.assertIn("alert the tree owner immediately, regardless of whether the intended change increased or reduced access", readback)
        self.assertIn("For any other confirmed excess, start the [separately authorized restriction procedure]", readback)
        restriction = section(text, "## Restrict confirmed excess access")
        self.assertIn("If no supported narrower control can remove the confirmed excess", restriction)
        self.assertIn("even if the currently saved role or permission differs from approval", restriction)
        fallback = section(text, "### Respond to a confirmed failed restriction")
        self.assertIn("no supported narrower control can remove confirmed excess", fallback)
        self.assertIn("Seek separate authorization to suspend all invited access for the exact account", fallback)
        self.assertIn("If an attempted reduction still shows a verified excessive role or living-person permission", readback)
        self.assertIn("[failed restriction response](#respond-to-a-confirmed-failed-restriction) immediately", readback)
        self.assertIn("Keep any unreadable result unverified", readback)

        shared = section(text, "### Check invitations that could restore withdrawn access")
        for phrase in (
            "exact tree and verified account",
            "role capability or permission to see living people",
            "separate authorization",
            "independent evidence tied to the exact invitation",
            "leaves the invitation unopened",
            "an independent denial of current access as insufficient",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, shared)
        revocation = section(text, "## End all invited access for the exact account")
        self.assertIn(prerequisite, revocation)
        release_check = "(#clear-interview-releases-for-a-tree-access-check)"
        release = section(text, "### Clear interview releases for a tree access check")
        self.assertIn("even if the narrator is deceased and even for an expected denial", release)
        self.assertIn("that exact account, route and access-check use on Ancestry", release)
        self.assertIn("ancestry-browser-audio-upload.md#clear-possible-transcription-for-a-recording-route", release)
        self.assertIn("every recording the account could open or play along the proposed check route", release)
        self.assertIn("withhold the request and leave access unverified", release)
        self.assertLess(revocation.index(release_check), revocation.index("ask the cleared account holder"))
        actual = section(text, "## Verify actual access from the approved account")
        self.assertLess(actual.index(release_check), actual.index("ask the cleared collaborator to open"))
        hold = revocation.split("Keep exposure unresolved and dependent sharing and replacement invitations on hold until", 1)[1]
        self.assertIn("the owner’s readback confirms that the exact account’s invited entry and permissions are gone", hold)
        self.assertIn("the independent check verifies that invited access ended", hold)
        self.assertIn("every outstanding invitation that could restore access is verified unable to do so", hold)
        self.assertIn(prerequisite, section(text, "## Restrict confirmed excess access"))

    def test_ancestry_access_expansion_checks_interview_releases_before_grant(self):
        text = (RECIPES / "ancestry-tree-invitation-and-access-audit.md").read_text(encoding="utf-8")
        prerequisite = "(#verify-interview-releases-before-widening-tree-access)"
        release = section(text, "### Verify interview releases before widening tree access")
        self.assertIn("even if the narrator is deceased", release)
        self.assertIn("without access to living profiles", release)
        self.assertIn("that exact viewer’s access on this tree to the recording or excerpt and, separately, any reachable transcript", release)
        self.assertIn("hold the invitation or widening", release)
        self.assertIn("ancestry-browser-audio-upload.md#clear-possible-transcription-for-a-recording-route", release)
        self.assertIn("every recording the exact account could reach under the proposed grant", release)
        self.assertIn("across browser and app routes the grant would allow", release)
        self.assertIn("transcription is possible or unverified and generation or its resulting audience is outside the privacy clearance or the applicable interview release", release)
        self.assertIn("[sent-invitation containment check](#contain-a-sent-invitation-with-unsafe-permissions) immediately", release)
        self.assertIn("even when the recipient, role and living-person permissions are unchanged", release)
        containment = section(text, "## Contain a sent invitation with unsafe permissions")
        self.assertIn("a delivered invitation could let someone reach an interview or transcript outside the narrator’s current release", containment)
        self.assertIn("Use independent evidence tied to the exact invitation to confirm it can no longer grant unapproved access", containment)
        accepted = containment.split("If the invitation was accepted,", 1)[1].split("\n\n", 1)[0]
        self.assertIn("including any change before or after acceptance", accepted)
        self.assertIn("ancestry-browser-audio-upload.md#correct-the-saved-recording", accepted)
        self.assertIn("even while an authorized reduction or removal is underway", accepted)
        actions = (
            ("## Send an invitation link to one recipient", ("use **Invite link** → **Copy link**", "choose **Send Invites**")),
            ("## Recover a missing invitation", ("choose **Reinvite** from the row’s **Tools**",)),
            ("## Verify a saved access change", ("Choose **Save Changes**",)),
        )
        for heading, sends in actions:
            block = section(text, heading)
            for action in sends:
                with self.subTest(action=action):
                    self.assertLess(block.index(prerequisite), block.index(action))
        accepting = section(text, "## Verify the accepting session before granting access")
        self.assertIn("Before any step that can grant access through a pending invitation", accepting)
        self.assertIn(prerequisite, accepting)
        self.assertIn("which profiles, facts, records and media the approved account could reach", accepting)
        self.assertIn("compare the account’s current prospective reach with that approved scope", accepting)
        self.assertIn("for any change in people, data, audience or route", accepting)
        self.assertIn("pause the go-ahead and apply the [sent-invitation containment check]", accepting)
        direct = section(text, "## Send an invitation link to one recipient").split("For Ancestry’s initial direct delivery,", 1)[1]
        pending = direct.split("choose **Send Invites**", 1)[1].split("Apply the [shared session check]", 1)[0]
        self.assertIn("Compare its saved email address or display name with the independently confirmed recipient details", pending)
        self.assertIn("If the saved destination is wrong or unverified", pending)
        self.assertIn("[contain the sent invitation](#contain-a-sent-invitation-with-unsafe-permissions) before giving any go-ahead", pending)
        self.assertIn("the same pending invitation, saved destination and both saved permissions still match", direct)

    def test_ancestry_retry_checks_wrong_address_even_when_current_row_is_correct(self):
        text = (RECIPES / "ancestry-tree-invitation-and-access-audit.md").read_text(encoding="utf-8")
        prerequisite = "[earlier-invitation check](#check-earlier-invitations-before-retrying)"
        retry = section(text, "## Recover a missing invitation")
        self.assertIn("Check earlier attempts even when the pending row for the intended recipient is correct.", retry)
        self.assertIn("its delivery address or display name and any known accepting account separate", retry)
        hold = retry.index("Keep Reinvite, a corrected invitation and every alternative route pending")
        for action in (
            "use the cleared route to ask the verified recipient",
            "choose **Reinvite** from the row’s **Tools**",
            "send a new invitation using the verified Ancestry display name or email address",
            "use the [cleared link route above]",
        ):
            with self.subTest(action=action):
                self.assertLess(hold, retry.index(action))
        send = section(text, "## Send an invitation link to one recipient")
        self.assertIn(prerequisite, send.split("**Privacy gate:**", 1)[0])
        self.assertIn(prerequisite, retry.split("If delivery still fails,", 1)[1])

    def test_familysearch_checks_interview_release_before_restore_or_replacement_upload(self):
        text = (RECIPES / "familysearch-practical-record-workflows.md").read_text(
            encoding="utf-8"
        )
        recovery = section(text, "### 18. Recover a missing Memory from an independent copy")
        for kind, action, checkpoint, audience, pending in (
            ("publish", "choose **Actions > Move to My Memories**",
             "Before restoring a deleted Memory, clear the item and its associations for the FamilySearch audience that may regain access.",
             "everyone who may regain access", "Keep restoration pending"),
            ("upload", "Select only the fully verified replacement file",
             "A replacement photo, PDF or audio file can disclose living people’s details.",
             "including the initial contributor-only upload", "Keep the replacement local and pending"),
        ):
            with self.subTest(kind=kind):
                check_entry(recovery, kind, action, checkpoint)
                before_action = recovery[recovery.index(checkpoint):recovery.index(action)]
                gate = before_action.split("\n\n", 1)[0]
                self.assertIn("family-interviews-and-oral-tradition.md#get-consent-before-recording-and-authorization-before-sharing",
                              gate)
                for required in ("even if the narrator is deceased", "this exact recording or excerpt",
                                 "on FamilySearch", "if the consent basis is unknown", audience, pending):
                    self.assertIn(required, gate)
                self.assertIn("verifying any required interview release", before_action)
        playback_gate = "(#clear-playback-for-an-interview-check)"
        deleted = recovery[:recovery.index("compare its actual image, complete story or audio")]
        self.assertIn("Before opening a deleted interview candidate for audio comparison", deleted)
        self.assertIn(playback_gate, deleted)
        self.assertIn("Keep the player closed and recovery pending", deleted)
        reading_gate = "(#clear-reading-for-an-interview-check)"
        self.assertIn(reading_gate, deleted)
        self.assertIn("Before opening a deleted story, scan or PDF containing interview material", deleted)
        self.assertIn("Keep the comparison pending if the reader, inspection purpose or applicable release cannot be cleared", deleted)
        replacement = recovery.split("Use the replacement steps only", 1)[1].split("Compare its complete image", 1)[0]
        self.assertIn(playback_gate, replacement)
        self.assertIn("that exact recording, listener and comparison purpose", replacement)
        self.assertIn("Keep the replacement pending if playback clearance is missing or unclear", replacement)
        self.assertIn(reading_gate + " before opening either version to compare interview text", replacement)
        reading = section(text, "#### Clear reading for an interview check")
        self.assertIn("that the exact reader may inspect the exact excerpt, transcript or scanned text for that purpose", reading)
        self.assertIn("Keep reading and the dependent content check pending", reading)
        playback = section(text, "#### Clear playback for an interview check")
        self.assertIn("the exact listener to hear the exact recording or excerpt for the intended inspection purpose on that route", playback)
        self.assertIn("Hold playback and leave the item unverified", playback)
        saved = section(text, "#### Check a saved Memory before contacting viewers")
        storage = saved[:saved.index("first inspect **Information > Visibility**")]
        self.assertIn("including an original found in Gallery or My Archive", storage)
        self.assertIn("FamilySearch may continue storing the exact recording, excerpt or transcript", storage)
        self.assertIn("Check storage separately from permission to play the recording or let viewers read the text", storage)
        self.assertIn("seek separate authorization for removal of the exact item or affected material", storage)
        saved_audience = saved.split("Before accepting a saved audience", 1)[1]
        saved_audience = saved_audience.split("If the complete saved audience is verified", 1)[0]
        self.assertIn("the current release for every interview already reachable from the Memory", saved_audience)
        self.assertIn("everyone who can already hear or read it through the current settings and actual routes", saved_audience)
        self.assertIn("even if the audience matches an earlier approval and no viewer contact or widening is planned", saved_audience)
        self.assertIn("pause dependent use and alert the user", saved_audience)
        self.assertIn("use the authorized restriction and readback below", saved_audience)
        self.assertIn(playback_gate, storage)
        restore_gate = recovery.split("Before restoring a deleted Memory,", 1)[1].split("\n\n", 1)[0]
        self.assertIn("For every interview that could become reachable", restore_gate)
        self.assertIn("interviews reachable through returning profile, tag or album associations, including after a photo restoration",
                      restore_gate)
        self.assertIn("its use on FamilySearch through the returning route, and everyone who may regain access", restore_gate)
        self.assertIn("For a native FamilySearch story, follow the [Write a Story workflow and its privacy gate]", recovery)
        tags = recovery.split("For each tag that returns on a restored Memory", 1)[1].split("\n\n", 1)[0]
        self.assertIn("(#use-a-current-viewer-access-result) for each affected audience after the restoration", tags)
        self.assertIn("(#verify-viewer-access-to-the-linked-tree-profile) to the separately cleared viewers", tags)
        self.assertIn("whether the Memory opens, whether the name is visible and whether the profile link is visible as separate results", tags)
        self.assertIn("Keep reliance on the identification and dependent sharing pending", tags)
        album = recovery.split("If restoration returns a Memory to an album", 1)[1].split("\n\n", 1)[0]
        self.assertIn("(#verify-album-access-from-affected-memories) from the restored item and from each affected existing item", album)
        self.assertIn("even when no addition or album-link delivery is planned", album)
        self.assertIn("(#verify-previously-distributed-album-links)", album)
        self.assertIn("Hold dependent sharing until the applicable results are verified and any unapproved access is resolved", album)
        story = section(text, "### Write a story with photos")
        story_gate = story.split("<!-- privacy-gate: upload, link, publish -->", 1)[1].split("\n\n", 1)[0]
        self.assertIn("For a new or recreated story containing interview text", story_gate)
        self.assertIn("before entering any of that text, even if the narrator is deceased", story_gate)
        self.assertIn("the exact excerpt or transcript and its initial deposit on FamilySearch with the approved contributor-only setting", story_gate)
        self.assertIn("Keep the text local and the story pending", story_gate)
        before_image = story[:story.index("Use **Add Image**")]
        self.assertIn("Before selecting a story image that contains interview material", before_image)
        self.assertIn("even if the narrator is deceased and the story has no typed interview text", before_image)
        self.assertIn("its deposit on FamilySearch for a new file, and the exact story association and audience", before_image)
        self.assertIn("Keep the image local or leave it unattached if any applicable terms are unknown or insufficient", before_image)
        self.assertIn("check how pairing each proposed photo with the story could identify an interview narrator", before_image)
        self.assertIn("Include Gallery photos and check their captions, profile tags and other reachable associations together with the story excerpt", before_image)
        self.assertIn("verify that the release permits that identification for the intended audience and use", before_image)
        self.assertIn("Leave the photo unattached if the permission or reachable information cannot be established", before_image)

    def test_familysearch_clears_each_interview_before_selecting_a_memory_batch(self):
        text = (RECIPES / "familysearch-practical-record-workflows.md").read_text(
            encoding="utf-8"
        )
        batch = section(text, "### Review a Memory batch and its audience")
        checkpoint = "A batch upload sends the files, their embedded metadata, and the details you enter to FamilySearch."
        action = "Select or drop the approved files only"
        check_entry(batch, "upload", action, checkpoint)
        gate = batch[batch.index(checkpoint):batch.index(action)].split("\n\n", 1)[0]
        single = batch.split("Recheck the upload route after excluding or deferring any file", 1)[1]
        single = single.split(action, 1)[0]
        self.assertIn("If only one file remains and the intended entry point is a person’s page", single)
        self.assertIn("(#17-reuse-one-documentary-source-across-the-people-it-names)", single)
        self.assertIn("Before selecting the file, clear the profile association", single)
        self.assertIn("After saving, verify the exact profile link in both directions", single)
        self.assertIn("stop before committing it and complete the single Memory route before selecting again", batch)
        for required in ("Before selecting or dropping any files",
                         "family-interviews-and-oral-tradition.md#get-consent-before-recording-and-authorization-before-sharing",
                         "each interview in the prospective batch, even if its narrator is deceased",
                         "including the initial contributor-only upload",
                         "keep the file local and exclude it from the prospective batch before selecting or dropping files"):
            self.assertIn(required, gate)

    def test_familysearch_reconciles_every_approved_file_in_a_saved_memory_batch(self):
        text = (RECIPES / "familysearch-practical-record-workflows.md").read_text(encoding="utf-8")
        batch = section(text, "### Review a Memory batch and its audience")
        chosen = batch.index("record the exact final selection for this attempt")
        visible = batch.index("In the authorized contributor’s Gallery, open each saved Memory")
        reconciled = batch.index("Match the complete final selection one-to-one with the exact saved Memory references")
        sharing = batch.index("For a verified item cleared to share")
        self.assertLess(chosen, visible)
        self.assertLess(visible, reconciled)
        self.assertLess(reconciled, sharing)
        self.assertIn("the original approved list minus only files explicitly deferred for this attempt", batch[chosen:visible])
        self.assertIn("Keep the batch pending if the selected set is unverified or any file is unexpectedly missing, duplicated or extra", batch[chosen:visible])
        self.assertIn("Record missing files, duplicate saves and unexpected items separately from unverified matches", batch[reconciled:sharing])
        self.assertIn("Keep the affected items contributor-only and the batch incomplete", batch[reconciled:sharing])

    def test_familysearch_rechecks_interview_release_before_widening_visibility(self):
        text = (RECIPES / "familysearch-practical-record-workflows.md").read_text(
            encoding="utf-8"
        )
        change = section(text, "#### Change saved Memory visibility")
        checkpoint = ("Changing a saved Memory’s audience can expose the file, the people shown or named, "
                      "and its displayed associations to additional FamilySearch viewers.")
        check_entry(change, "publish", "Use the pencil beside **Visibility** to change a saved Memory",
                    checkpoint)
        gate = change[change.index(checkpoint):].split("\n\n", 1)[0]
        for required in ("Before making a Memory **Public** or adding any Family Group",
                         "family-interviews-and-oral-tradition.md#get-consent-before-recording-and-authorization-before-sharing",
                         "even if the narrator is deceased",
                         "interviews newly reachable through a photo, profile, tag or album association, even if no link will be sent",
                         "the exact recording or excerpt on FamilySearch, the route and use, and the full proposed audience",
                         "keep the current narrower setting and leave widening pending"):
            self.assertIn(required, gate)
        self.assertLess(change.index(gate) + len(gate), change.index("confirm with **Continue**"))
        self.assertLess(change.index(gate) + len(gate), change.index("use **Choose Group** for the approved Family Groups"))
        verify = section(change, "##### Verify access after changing visibility")
        album_routes = verify.split("When a visibility or Family Group change alters what someone could reach through an associated album", 1)[1]
        album_routes = album_routes.split("\n\n", 1)[0]
        self.assertIn("(#verify-album-access-from-affected-memories)", album_routes)
        self.assertIn("(#verify-previously-distributed-album-links)", album_routes)
        self.assertIn("even if the album membership is unchanged and no new URL is being sent", album_routes)
        photo_routes = verify.split("If an attached photo’s visibility or groups change who should be able to see it", 1)[1]
        photo_routes = photo_routes.split("\n\n", 1)[0]
        self.assertIn("identify each affected story", photo_routes)
        self.assertIn("(#use-a-current-viewer-access-result) for each affected story audience that should no longer see that photo", photo_routes)
        self.assertIn("even if a check on the photo’s own page already returned a denial", photo_routes)
        self.assertIn("Keep the restriction and dependent sharing unverified", photo_routes)
        linked_tags = verify.split("After any visibility or Family Group change on a Memory with a profile-linked tag or a name-only tag", 1)[1]
        linked_tags = linked_tags.split("\n\n", 1)[0]
        self.assertIn("(#use-a-current-viewer-access-result)", linked_tags)
        self.assertIn("each newly admitted or retained audience’s separately authorized check after saving", linked_tags)
        self.assertIn("each added or retained Family Group and each applicable Public audience", linked_tags)
        self.assertIn("For a name-only tag, verify the exact displayed wording and absence of a linked profile", linked_tags)
        self.assertIn("including a name left by Detach", linked_tags)
        self.assertIn("Record access to the exact Memory, visibility of the displayed name and visibility of the profile link separately", linked_tags)
        self.assertIn("Keep the identification and dependent sharing pending until each required result is verified", linked_tags)
        self.assertIn("(#verify-viewer-access-to-the-linked-tree-profile)", linked_tags)
        self.assertIn("(#contain-unexpected-tag-visibility)", linked_tags)

    def test_familysearch_interview_tag_requires_permission_to_identify_the_narrator(self):
        text = (RECIPES / "familysearch-practical-record-workflows.md").read_text(encoding="utf-8")
        tag = section(text, "#### Tag a person in a story or audio file")
        before_tag = tag.split("choose **Tag People** and type the cleared name", 1)[0]
        self.assertIn("before entering any name or saving either tag or attachment", before_tag.lower())
        self.assertIn("the release covers identifying the narrator through the exact displayed name or profile association on this Memory for its audience", before_tag)
        self.assertIn("even if the narrator is deceased", before_tag)
        self.assertIn("Keep both name-only tags and profile links pending if the narrator agreed only to anonymous use", before_tag)
        self.assertIn("even when the profile is for someone other than the narrator and the narrator will remain anonymous", before_tag)
        self.assertIn("Include interviews reachable through a linked photo or shared album even when the item being tagged is not itself an interview", before_tag)
        self.assertIn("every applicable release covers that exact profile association, route and all viewers", before_tag)
        photo = section(text, "#### Tag a person in a photo")
        before_photo = photo[:photo.index("save with the green check mark")]
        self.assertIn("If the photo can be reached with an interview or story and its tag could identify the narrator", before_photo)
        self.assertIn("(#tag-a-person-in-a-story-or-audio-file) before entering a name", before_photo)
        self.assertIn("Keep the tag or profile link pending if the narrator’s terms are unknown or do not cover that identification", before_photo)
        association = before_photo.split("Before attaching any profile to the photo", 1)[1]
        self.assertIn("every reachable interview’s release covers the exact new association, route and audience", association)
        self.assertIn("even if the linked profile belongs to someone else and the narrator remains anonymous", association)
        self.assertIn("Keep the link pending if reach or release terms cannot be established", association)

    def test_familysearch_confirmed_wrong_tag_blocks_reliance_without_requiring_restriction(self):
        text = (RECIPES / "familysearch-practical-record-workflows.md").read_text(encoding="utf-8")
        verify = section(text, "#### Verify a saved Memory tag")
        mismatch = verify.split("If a saved profile or box placement is confirmed wrong,", 1)
        self.assertEqual(len(mismatch), 2)
        unsafe, correction = mismatch
        self.assertIn("Do the same for a confirmed unsafe profile or position mismatch.", unsafe)
        self.assertIn("obtain authorization to restrict it and confirm the saved restriction", unsafe)
        self.assertIn("pause work that relies on the tag", correction)
        self.assertIn("even when the displayed name matches the approved wording and the mismatch exposes no uncleared information", correction)
        hold = correction.index("pause work that relies on the tag")
        readback = correction.index("Reopen the exact Memory after the authorized correction")
        for gate in (
            "[photo tag gate and adjustment](#tag-a-person-in-a-photo)",
            "[authorized tag or profile removal](#remove-a-tag-or-profile-link)",
        ):
            with self.subTest(gate=gate):
                self.assertLess(hold, correction.index(gate))
                self.assertLess(correction.index(gate), readback)
        self.assertIn("confirm the wrong association is gone and the required name, profile link, profile entry and box match", correction)
        self.assertIn("Keep dependent work pending if authorization or any required readback is missing.", correction)

        removal = section(text, "##### Remove a tag or profile link")
        self.assertIn("For a confirmed error that exposes no uncleared information, keep the saved audience", removal)
        self.assertIn("If an unsafe association is shared or you cannot verify the audience, obtain authorization to restrict", removal)
        self.assertLess(removal.index("Obtain the user’s approval under"), removal.index("use the offered **Detach this tag**"))
        self.assertLess(removal.index("use the offered **Detach this tag**"), removal.index("confirm the exact tag or profile link is absent"))

    def test_familysearch_verifies_all_saved_tags_before_and_after_each_change(self):
        text = (RECIPES / "familysearch-practical-record-workflows.md").read_text(encoding="utf-8")
        verify = section(text, "#### Verify a saved Memory tag")
        self.assertIn("record the complete current set of tags on the exact Memory", verify)
        self.assertIn("Record the one approved change and the complete expected set after it", verify)
        self.assertIn("compare the complete saved tag set with the baseline and the approved change", verify)
        self.assertIn("even on an already shared Memory and when no further viewer contact is planned", verify)
        self.assertIn("Check for unexpected or missing tags or links and changes to other displayed names or boxes", verify)
        self.assertIn("pause further tags and dependent sharing", verify)
        entry_points = (
            ("#### Tag a person in a photo", "save with the green check mark"),
            ("#### Tag a person in a story or audio file", "choose **Tag People** and type the cleared name"),
            ("##### Remove a tag or profile link", "use the offered **Detach this tag**"),
        )
        for heading, action in entry_points:
            with self.subTest(action=action):
                block = section(text, heading)
                self.assertLess(block.index("[complete saved tag baseline and approved change]"), block.index(action))
        story = section(text, "#### Tag a person in a story or audio file")
        self.assertIn("use its complete verified tag set as the new baseline before attachment", story)
        before_attach = story[:story.index("choose **Attach to Tree**")]
        self.assertIn("establish independent access with the saved name-only tag in place before the second save", before_attach)
        self.assertIn("Keep the profile link pending if the updated check cannot be cleared or completed", before_attach)
        name_only = verify.split("After a name-only save on a shared Memory", 1)[1]
        name_only = name_only.split("After a profile attachment,", 1)[0]
        self.assertIn("including when the name alone is the approved final tag", name_only)
        self.assertIn("(#use-a-current-viewer-access-result) for each affected audience", name_only)
        self.assertIn("a separately cleared viewer and a current result from after that save", name_only)
        self.assertIn("Verify the exact displayed wording and absence of a linked profile from the viewer’s account separately from whether the Memory opens", name_only)
        linked = verify.split("After a profile attachment,", 1)[1]
        self.assertIn("(#use-a-current-viewer-access-result)", linked)
        self.assertIn("a separately authorized independent result from each affected audience after that save", linked)
        self.assertIn("(#verify-viewer-access-to-the-linked-tree-profile)", linked)
        profile = section(text, "##### Verify viewer access to the linked Tree profile")
        self.assertIn("verify each test account’s access to the exact Tree profile independently of its access to the Memory", profile)
        self.assertIn("use separately cleared viewers for both cases", profile)
        self.assertIn("Leave each untested case unverified", profile)
        self.assertIn("Record whether the Memory opens, whether the tag’s wording is visible and whether the profile association is visible as separate results", linked)
        self.assertIn("Keep the identification and dependent sharing pending until each required result is current and verified", linked)
        self.assertIn("(#contain-unexpected-tag-visibility)", linked)
        exposure = section(text, "##### Contain unexpected tag visibility")
        self.assertIn("pause dependent sharing and alert the user", exposure)
        self.assertIn("even when the viewer may open the Memory and the saved wording, profile and placement match approval", exposure)
        self.assertIn("Obtain separate authorization to restrict access or correct the exact saved association", exposure)
        self.assertIn("(#check-a-removed-tag-from-previously-exposed-accounts) under the final saved settings", exposure)
        self.assertIn("until the same verified account can no longer see the unapproved name or link", exposure)
        removal = section(text, "##### Remove a tag or profile link")
        self.assertIn("Compare the complete tag set with the approved result", removal)

    def test_familysearch_clears_the_remaining_living_tag_before_detaching(self):
        text = (RECIPES / "familysearch-practical-record-workflows.md").read_text(encoding="utf-8")
        removal = section(text, "##### Remove a tag or profile link")
        action = removal.index("use the offered **Detach this tag** control and confirm **Detach**")
        before, after = removal[:action], removal[action:]
        self.assertIn("An unattached tag containing that person’s name is visible to everyone who can see the Memory", before)
        check = before.index("Before detaching a profile link for a living or possibly living person")
        self.assertLess(check, before.index("Clear any wording that could remain for everyone in the full current saved audience"))
        self.assertIn("If you cannot establish what will remain or its wording is outside that approval", before[check:])
        self.assertIn("Obtain authorization to restrict it when needed and reopen it to verify **Private** with no Family Groups before continuing.", before[check:])
        self.assertIn("If a required authorization or saved restriction cannot be verified, keep Detach pending.", before[check:])
        self.assertIn("verify the exact remaining wording for the full saved audience", after)

    def test_familysearch_rechecks_removed_tags_from_the_same_viewer_under_final_settings(self):
        recipe = "familysearch-practical-record-workflows.md"
        text = (RECIPES / recipe).read_text(encoding="utf-8")
        removal = section(text, "##### Remove a tag or profile link")
        self.assertIn("Preserve each verified account known to have reached the unapproved association", removal)
        verify = section(text, "##### Check a removed tag from previously exposed accounts")
        action = "ask that exact account to check whether the withdrawn name or link is still visible"
        checkpoint = "Rechecking a withdrawn tag or link can expose the Memory locator, names and profile associations."
        self.assertIn({"recipe": recipe, "kind": "contact", "action": action, "checkpoint": checkpoint}, INVENTORY)
        check_entry(verify, "contact", action, checkpoint)
        before_request = verify[:verify.index(action)]
        self.assertIn("readback of the approved final audience", before_request)
        self.assertIn("the same verified account, exact Memory and affected route", before_request)
        self.assertIn("Carry forward each still-excluded account from the pre-Detach checks", removal)
        self.assertIn("If Detach left a name-only tag, include every still-excluded account from the pre-Detach checks", before_request)
        self.assertIn("Require a fresh, separately cleared denial from each of those accounts after detachment and under the final verified settings", before_request)
        self.assertIn("Record whether they can open the Memory separately from whether the withdrawn name or link is visible", verify)
        self.assertIn("Keep dependent sharing pending if the required result is unsafe to obtain or cannot be verified", verify)
        visibility = section(text, "##### Verify access after changing visibility")
        self.assertIn("(#check-a-removed-tag-from-previously-exposed-accounts) under the final verified settings", visibility)

    def test_familysearch_rejects_a_denial_older_than_the_same_accounts_unwanted_access(self):
        text = (RECIPES / "familysearch-practical-record-workflows.md").read_text(encoding="utf-8")
        reusable = section(text, "##### Use a current viewer access result")
        self.assertIn("A reused denial must also follow the latest demonstrated unwanted access to that exact Memory by the same verified account", reusable)
        self.assertIn("even if the saved settings and memberships stayed the same", reusable)
        failure = section(text, "##### Act on a failed restriction")
        self.assertIn("the time of its latest observed access and the saved scope at that observation", failure)
        self.assertIn("If the item was already verified contributor-only when access was observed, keep that setting and leave the exposure unresolved.", failure)
        recheck = section(text, "##### Recheck previously exposed accounts")
        self.assertIn("[current viewer check requirements](#use-a-current-viewer-access-result)", recheck)
        self.assertIn("Require a denial under the verified current settings after that account’s latest demonstrated unwanted access to this Memory.", recheck)
        self.assertIn("Earlier denials leave the exposure unresolved even if the item is already contributor-only and the settings and memberships are unchanged.", recheck)
        self.assertIn("Confirm each exact account’s denial under that saved scope before widening.", recheck)

    def test_familysearch_rejects_a_grant_older_than_the_same_accounts_denial(self):
        text = (RECIPES / "familysearch-practical-record-workflows.md").read_text(encoding="utf-8")
        reusable = section(text, "##### Use a current viewer access result")
        self.assertIn("Use the latest conclusive applicable observation for that account and Memory.", reusable)
        self.assertIn("A later denial supersedes an earlier grant even if the saved settings and memberships stayed the same.", reusable)
        self.assertIn("If a later outcome or the order of applicable results and changes is unclear, leave access unverified until a fresh, separately cleared check.", reusable)

    def test_gemini_still_keeps_temporary_mode_required_after_redaction(self):
        text = (RECIPES / "ai-for-documentary-records.md").read_text(encoding="utf-8")
        live_gate = "Gemini Live sends speech and, when the camera is on, the camera view to Google."
        live_check = text.split(live_gate, 1)[1].split("\n\n", 1)[0]
        self.assertIn("Keep Live off for any record about a living or possibly living person", live_check)
        self.assertIn("even with redacted or pseudonymized inputs", live_check)

        still_gate = "A still and the accompanying prompt go to Google when submitted in Gemini chat."
        fallback = text.split(still_gate, 1)[1].split(
            "Generating a gallery transcript gives Ancestry", 1
        )[0]
        requirement = fallback.index("If the still or prompt is based on a record about a living or possibly living person")
        verification = fallback.index("before entering the prompt or opening the attachment picker")
        regular = fallback.index("Use a fresh regular chat only when Temporary chat is not required")
        attachment = fallback.index("Choose **Add files** → **Photos**")
        self.assertIn("answer the [privacy gate](../SKILL.md#privacy-gate) for both", fallback[:requirement])
        self.assertIn("Include the exact filename when it is sent or may be sent with the attachment", fallback[:requirement])
        self.assertIn("even if both inputs have been redacted or pseudonymized", fallback[requirement:verification])
        self.assertIn("including through the exact filename that the upload sends or may send", fallback[requirement:verification])
        self.assertIn("Confirm the Temporary chat indicator in the exact conversation", fallback[requirement:verification])
        self.assertIn("Keep both inputs local if the required mode or isolation cannot be verified", fallback[verification:regular])
        self.assertIn("cannot use past-chat memory or personal connected context", fallback[regular:attachment])
        self.assertLess(verification, attachment)

    def test_notebooklm_video_checks_studio_sources_and_separate_notebook_intake(self):
        text = (RECIPES / "ai-for-documentary-records.md").read_text(encoding="utf-8")
        video = section(text, "### Prepare a source-based Video Overview")
        self.assertIn("Where your exact Studio setup offers a per-item source list", video)
        self.assertIn("verify the actual list for this generation", video)
        check_entry(video, "third-party-tool",
                    "add only the exact cleared source copies and titles to the dedicated notebook",
                    "Adding source copies to a separate Gemini Notebook sends their titles and contents to Google through the destination notebook.")
        expected = (
            "Verify that its full source list matches the cleared set",
            "verify the effective source set and any notes, prior context or handoff",
            "Keep the work local if the source set or its isolation from uncleared context cannot be verified",
            "enter the exact cleared prompt",
            "choose **Generate** only after confirming the match",
        )
        positions = [video.index(step) for step in expected]
        self.assertEqual(positions, sorted(positions))

    def test_chatgpt_checks_actual_saved_photos_before_first_and_follow_up_attachments(self):
        text = (RECIPES / "ai-for-documentary-records.md").read_text(encoding="utf-8")
        photo = text.split("The photograph and any follow-up names, family details", 1)[1].split(
            "Before starting Live on Android", 1
        )[0]
        checkpoint = "Preparing a ChatGPT photo attachment can write a delivery copy, autosave or recovery file containing identifying image data."
        action = "build the delivery copy"
        self.assertIn({"recipe": "ai-for-documentary-records.md", "kind": "export",
                       "action": action, "checkpoint": checkpoint}, INVENTORY)
        check_entry(text, "export", action, checkpoint)
        prep = photo.index("Before the first ChatGPT attachment or any follow-up with a photo")
        self.assertIn("the actual local working, export and recovery destinations, including their sync and backup settings", photo[photo.index(checkpoint):prep])
        first = photo.index("For a first pass on a historical photograph")
        follow_up = photo.index("For the follow-up, prepare the evidence and prompt locally")
        for required in (
            "family-photograph-attribution-and-dating.md#recover-the-camera-location-from-a-file",
            "build the delivery copy from cleared pixels and approved metadata",
            "After the last edit and save, independently decode the exact saved copy",
            "inspect the full stored frame",
            "Confirm the file contains only the intended frame",
            "every embedded preview or thumbnail",
            "Inspect the saved file for identifying metadata",
            "Keep the copy local if you cannot verify the saved pixels, previews, metadata or attachment name",
        ):
            self.assertIn(required, photo[prep:first])
        public_check = photo[photo.index("Before entering any first-pass or follow-up prompt"):first]
        self.assertIn("[public-post rule](#verification--privacy-discipline)", public_check)
        self.assertIn("including temporary chat", public_check)
        self.assertIn("each photo and filename, any verified observations and any retained context individually and in combination", public_check)
        self.assertIn("Keep the inputs local if any part or their combination fails that rule", public_check)
        self.assertIn("Apply the saved-file checks above to the exact first photo", photo[first:follow_up])
        self.assertLess(photo.index("clearing both inputs and verifying the required conversation mode"),
                        photo.index("attach the exact cleared copy"))
        follow_check = photo.index("apply the same saved-file checks to every proposed photo", follow_up)
        follow_clearance = photo.index("Before entering text or attaching a file, clear the complete prompt", follow_up)
        follow_attach = photo.index("select and attach only that copy", follow_up)
        self.assertLess(follow_check, follow_clearance)
        self.assertLess(follow_clearance, follow_attach)
        self.assertIn("visual observations you checked against the original", photo[follow_up:follow_clearance])
        self.assertIn("including when the photo must be supplied again in a fresh chat", photo[follow_attach:])

    def test_chatgpt_photo_fallback_preserves_the_temporary_mode_check(self):
        text = (RECIPES / "ai-for-documentary-records.md").read_text(encoding="utf-8")
        first_pass = text.split("For a first pass on a historical photograph", 1)[1].split("\n\n", 1)[0]
        attach = first_pass.index("attach the exact cleared copy")
        self.assertIn("regular ChatGPT conversation only for inputs eligible for regular chat", first_pass[:attach])
        self.assertIn("even after redaction or pseudonymization", first_pass[:attach])
        self.assertIn("confirm a fresh temporary chat before supplying either", first_pass[:attach])
        first_upload = first_pass[:attach]
        self.assertIn("Use a neutral filename for the first-pass photo and remove identifying person labels from the delivery copy", first_upload)
        self.assertIn("keep proposed names and identifications for the follow-up", first_upload)
        first_mode = first_upload.split("Choose the mode from the cleared first-pass prompt and photo together", 1)[1]
        self.assertIn("including any retained photo metadata", first_mode)
        self.assertIn("the exact filename that the upload sends or may send", first_mode)
        self.assertIn("Require a fresh temporary chat if either input or their combination identifies a living or possibly living person", first_mode)
        self.assertIn("Before entering text or attaching a file", first_upload)
        self.assertIn("the exact conversation is fresh and in the required mode, whether regular or temporary", first_upload)
        self.assertIn("isolation from earlier messages, saved memories and other uncleared context", first_upload)
        self.assertIn("Leave names and identifications from those sources out of the first pass", first_upload)
        self.assertIn("Clear the complete first-pass prompt and the exact verified photo together under the privacy gate", first_upload)
        self.assertIn("Keep both inputs local if conversation freshness, mode, isolation or clearance cannot be verified", first_upload)
        follow_up = text.split("For the follow-up, prepare the evidence and prompt locally", 1)[1].split(
            "Before starting Live on Android", 1
        )[0]
        clearance = follow_up.index("Before entering text or attaching a file, clear the complete prompt")
        mode = follow_up.index("Confirm the required mode in the exact conversation")
        attach = follow_up.index("select and attach only that copy")
        send = follow_up.index("Send only the exact cleared follow-up prompt")
        self.assertIn("Keep all proposed inputs local until the combined clearance and conversation checks below pass", follow_up[:clearance])
        self.assertNotIn("supply the verified copy or observations anew", follow_up[:clearance])
        self.assertIn("visual observations you checked against the original", follow_up[:clearance])
        self.assertIn("Keep the earlier chat’s transcript and unchecked AI suggestions local", follow_up[:clearance])
        self.assertIn("each photo or verified observation and any earlier context", follow_up[clearance:mode])
        self.assertIn("require a fresh temporary chat even after redaction or pseudonymization", follow_up[clearance:mode])
        self.assertIn("Determine the required mode from the same combined inputs, including the exact attachment filename of each proposed photo", follow_up[clearance:mode])
        self.assertIn("Use a fresh temporary chat if the prompt, any photo, verified observations or prior context identifies a living or possibly living person alone or in combination",
                      follow_up[clearance:mode])
        self.assertIn("verify its isolation from uncleared context", follow_up[mode:attach])
        self.assertIn("check for **+ → Add photos & files** in the verified mode", follow_up[mode:attach])
        self.assertIn("Verify the exact cleared copy in the picker before selecting it", follow_up[mode:attach])
        self.assertIn("Keep the image-dependent follow-up local", follow_up[mode:attach])
        self.assertLess(clearance, mode)
        self.assertLess(mode, attach)
        self.assertLess(attach, send)
        self.assertIn("including when the photo must be supplied again in a fresh chat", follow_up[attach:send])
        self.assertIn("including the verified observations for a text-only question", follow_up[send:])
        self.assertIn("In a fresh chat, include those observations anew in that cleared prompt", follow_up[send:])

    def test_familysearch_album_checks_the_exact_items_before_every_add_or_drop(self):
        text = (RECIPES / "familysearch-practical-record-workflows.md").read_text(encoding="utf-8")
        album = section(text, "### Assemble a FamilySearch album")
        selection = album.index("For any **Add** or drop, match every item")
        before = album[:album.index("click **Add** for the verified Gallery selection")]
        self.assertIn("its complete saved membership by verified Memory references", before)
        action = "ask the verified contributor to inspect that exact saved photo in their contributor view"
        checkpoint = "An authorized contributor check can expose the exact Memory, its audience and family associations."
        self.assertIn({"recipe": "familysearch-practical-record-workflows.md", "kind": "contact",
                       "action": action, "checkpoint": checkpoint}, INVENTORY)
        check_entry(text, "contact", action, checkpoint)
        contributor = before.split(action, 1)[1]
        self.assertIn("complete saved contents, details, visibility and any saved Family Groups", contributor)
        correction_action = "ask the verified contributor to apply the separately authorized restriction"
        correction_gate = "A pre-addition restriction request can disclose the original Memory and unexpected saved access."
        self.assertIn({"recipe": "familysearch-practical-record-workflows.md", "kind": "contact",
                       "action": correction_action, "checkpoint": correction_gate}, INVENTORY)
        check_entry(text, "contact", correction_action, correction_gate)
        self.assertIn("separately clear the exact contributor, Memory locator, private channel, message and any information the request would reveal", contributor)
        self.assertIn("under the [saved Memory restriction gate]", contributor[contributor.index(correction_action):])
        self.assertIn("Limit the manager’s changes to the album membership", contributor)
        self.assertIn("Keep the addition pending if required contributor evidence or a required correction is unavailable or unverified", contributor)
        self.assertIn("all and only those approved items are selected for the exact destination", before[selection:])
        self.assertIn("A selection count, matching title or thumbnail alone leaves identity unverified", before[selection:])
        self.assertIn("If you cannot confirm the exact selection or destination, keep the action pending", before[selection:])
        for action in ("click **Add** for the verified Gallery selection", "click **Add** for the verified single Memory",
                       "release when the album name changes color"):
            self.assertLess(selection, album.index(action))
        self.assertIn("Verify that the open Memory is the exact cleared item", album)
        self.assertIn("verify the full selected set and intended album before starting", album)

    def test_familysearch_album_flags_an_unexpected_saved_item_at_the_same_count(self):
        text = (RECIPES / "familysearch-practical-record-workflows.md").read_text(encoding="utf-8")
        album = section(text, "### Assemble a FamilySearch album")
        readback = album.index("Compare the complete saved membership by exact Memory reference")
        self.assertIn("the baseline plus all and only the approved additions", album[readback:])
        self.assertIn("the newly saved entries are A and C, record B as missing and C as unexpected", album[readback:])
        keep_pending = album.index("Hold further additions, routine viewer contact and sharing", readback)
        self.assertIn("[authorized album membership removal](#remove-a-memory-from-an-album-you-manage)", album[keep_pending:])
        self.assertIn("Do not retry an uncertain batch", album[keep_pending:])
        share = album.index("send the verified album link for ordinary use")
        self.assertLess(keep_pending, share)
        self.assertIn("Once the membership comparison succeeds", album[keep_pending:share])

    def test_familysearch_album_sharing_requires_current_cleared_viewer_access(self):
        text = (RECIPES / "familysearch-practical-record-workflows.md").read_text(encoding="utf-8")
        album = section(text, "### Assemble a FamilySearch album")
        share = album.index("send the verified album link for ordinary use")
        check = album.index("Once the membership comparison succeeds")
        self.assertLess(check, share)
        before_share = album[check:share]
        for required in ("[local association check](#inspect-a-memory-before-widening-or-contacting-viewers)",
                         "[current viewer check and contact gate](#use-a-current-viewer-access-result)",
                         "for the outgoing URL and the intended viewer’s exact verified account",
                         "Clear the complete reachable album scope for that viewer before sending anything",
                         "current independent result", "If there is no such result, withhold ordinary sharing"):
            self.assertIn(required, before_share)
        local_preview = "review the outgoing URL locally before any link test or ordinary delivery"
        reuse_check = "Compare the outgoing URL with the locator in any prior access result for that recipient"
        self.assertLess(before_share.index(local_preview), before_share.index(reuse_check))
        outgoing = before_share.split(reuse_check, 1)[1]
        self.assertIn("current independent result for this exact outgoing URL, verified intended account and unchanged reachable scope", outgoing)
        self.assertIn("If no current independent result covers this exact URL and those checks pass", outgoing)
        self.assertIn("(#clear-reachable-interviews-for-a-viewer-check)", outgoing)
        action = "ask that exact verified account for a fresh read-only access check using the outgoing URL"
        checkpoint = "Checking a new or changed outgoing album URL can disclose the album and every Memory or association reachable through it."
        self.assertIn({"recipe": "familysearch-practical-record-workflows.md", "kind": "contact",
                       "action": action, "checkpoint": checkpoint}, INVENTORY)
        check_entry(text, "contact", action, checkpoint)
        clearance = outgoing[outgoing.index(checkpoint):outgoing.index(action)]
        self.assertIn("clear the exact outgoing URL, verified intended account, private channel, message and everything reachable", clearance)
        self.assertIn("the intended recipient can open the exact outgoing URL, reach the intended album and see each Memory they are approved and expected to reach", outgoing)
        self.assertIn("Keep sharing on hold after a denial, incomplete access or an unverified result", outgoing)
        exposure = section(album, "#### Correct unexpected album access")
        self.assertIn("If any album link check shows unapproved access,", exposure)
        self.assertIn("alert the user immediately", exposure)
        self.assertIn("Record the verified account, exact URL and route", exposure)
        self.assertIn("even when the saved membership matches approval", exposure)
        self.assertIn("same authorized account and exact URL", exposure)
        self.assertIn("Leave the exposure unresolved and dependent sharing pending until that check succeeds", exposure)
        delivery = outgoing.split("Before ordinary delivery, apply the [interview release rules]", 1)[1]
        self.assertIn("each interview reachable through the outgoing album link", delivery)
        self.assertIn("ordinary delivery over this exact route to the intended verified recipient or audience for the intended purpose", delivery)
        self.assertIn("an existing album with no additions, a deceased narrator, or the same URL and recipient", delivery)
        self.assertIn("Withhold the link if the delivery terms are unknown or insufficient", delivery)
        memory_checkpoint = "Checking the album through an affected Memory can disclose the item, album and reachable family associations."
        memory_action = "ask a separately cleared, independent Memory viewer to check the album from the exact affected Memory"
        self.assertIn({"recipe": "familysearch-practical-record-workflows.md", "kind": "contact",
                       "action": memory_action, "checkpoint": memory_checkpoint}, INVENTORY)
        check_entry(text, "contact", memory_action, memory_checkpoint)
        linked_route = album[album.index(memory_action):share]
        self.assertIn("both newly added Memories and retained Memories whose viewers could find a changed album", linked_route)
        self.assertIn("starting from each affected Memory separately from an album-link result", linked_route)
        self.assertIn("Hold sharing if any required route remains unverified", linked_route)
        partial = album.split("If you have verified the entire saved album and the only remaining difference is a missing approved addition", 1)[1]
        partial = partial.split("#### Verify album access from affected Memories", 1)[0]
        self.assertIn("keep routine viewer contact and ordinary sharing on hold", partial)
        self.assertIn("separately clear and complete the applicable [access checks from affected Memories]", partial)
        self.assertIn("(#verify-previously-distributed-album-links)", partial)
        self.assertIn("Use current results for the actual saved membership", partial)
        self.assertLess(partial.index("hold the retry if a required result remains unverified"),
                        partial.index("Obtain approval for a separate attempt"))
        previous = section(album, "#### Verify previously distributed album links")
        previous_action = "ask the verified earlier recipient to check the previously distributed album URL"
        previous_gate = "Checking a previously distributed album link may expose changed membership and family associations to the recipient."
        self.assertIn({"recipe": "familysearch-practical-record-workflows.md", "kind": "contact",
                       "action": previous_action, "checkpoint": previous_gate}, INVENTORY)
        check_entry(previous, "contact", previous_action, previous_gate)
        self.assertIn("including restoration or removal", previous)
        self.assertIn("a change to an item’s visibility or associations that changes what is reachable", previous)
        self.assertIn("any later change to what is reachable", previous)
        self.assertIn("even when no new link is being sent or no previous exposure was observed", previous)
        self.assertIn("from after the latest membership change", previous)
        self.assertIn("Hold dependent sharing if any applicable route, audience or result remains unverified", previous)
        self.assertIn("End an album audit after recording the results and addressing any unexpected access", previous)
        self.assertNotIn("open the album’s **Share** control", previous)
        requested = section(album, "#### Prepare a requested album link delivery")
        self.assertLess(requested.index("only if the user separately requested ordinary delivery"),
                        requested.index("open the album’s **Share** control"))
        self.assertIn("For a separately requested delivery, send the verified album link for ordinary use", requested)
        self.assertNotIn("send the verified album link for ordinary use", exposure)
        contributor_checkpoint = "A corrective request to a Memory contributor can disclose the affected item, access incident and family associations."
        contributor_action = "ask that verified contributor to handle the authorized restriction and confirm the saved result"
        self.assertIn({"recipe": "familysearch-practical-record-workflows.md", "kind": "contact",
                       "action": contributor_action, "checkpoint": contributor_checkpoint}, INVENTORY)
        check_entry(text, "contact", contributor_action, contributor_checkpoint)
        self.assertIn("clear the verified contributor, private channel, exact message, Memory locator and any incident information",
                      exposure[exposure.index(contributor_checkpoint):exposure.index(contributor_action)])
        release = album.index("Before any **Add** or drop, apply the [interview release rules]")
        selection = album.index("For any **Add** or drop, match every item")
        self.assertLess(release, selection)
        self.assertIn("the proposed album association and use, and everyone who could reach it", album[release:selection])
        self.assertIn("a viewer result can be reused or the narrator is deceased", album[release:selection])
        self.assertIn("Keep the addition pending if the reach or any release terms are unknown or insufficient", album[release:selection])

    def test_familysearch_rechecks_former_album_exposure_after_membership_removal(self):
        recipe = "familysearch-practical-record-workflows.md"
        text = (RECIPES / recipe).read_text(encoding="utf-8")
        remove = section(text, "##### Remove a Memory from an album you manage")
        preserve = "Before restricting the original or removing an unsafe membership, preserve the exact album locator"
        self.assertIn(preserve, remove)
        remove_action = remove.index("**Actions > Remove From Album**")
        self.assertLess(remove.index(preserve), remove_action)
        self.assertIn("record the exact album’s complete saved membership by verified Memory reference", remove[:remove_action])
        self.assertIn("verify that exactly one Memory is checked and its reference matches the authorized removal", remove[:remove_action])
        self.assertIn("Deselect every other item", remove[:remove_action])
        self.assertIn("the complete baseline, exact membership to remove or final selection cannot be verified", remove[:remove_action])
        self.assertIn("the baseline minus only the approved removal", remove[remove_action:])
        self.assertIn("every retained Memory still appears, with no unexpected entries", remove[remove_action:])
        self.assertIn("If membership differs from the expected set or either list is incomplete", remove[remove_action:])
        self.assertIn("keep the correction pending and hold dependent actions", remove[remove_action:])
        self.assertIn("account known to have reached unapproved album information", remove)
        recheck = section(text, "##### Verify an album correction from a formerly exposed account")
        action = "ask the verified former viewer to recheck the exact album along the recorded routes"
        entry = next(row for row in INVENTORY if row["recipe"] == recipe and row["action"] == action)
        self.assertEqual(entry["kind"], "contact")
        check_entry(text, entry["kind"], action, entry["checkpoint"])
        self.assertIn("After verifying the corrected saved album membership", recheck)
        self.assertIn("original album locator and each recorded affected route", recheck)
        self.assertIn("everything else the account could reach for each check even when denial is expected", recheck)
        self.assertIn("If any scope or permission is unresolved, keep the request and locator local.", recheck)
        self.assertIn("Ask for the access result only and keep the observation read-only", recheck)
        self.assertIn("demonstrated unwanted access by that account", recheck)
        self.assertIn("routine viewer contact and sharing until the applicable former-account checks are verified", recheck)
        album = section(text, "### Assemble a FamilySearch album")
        before_share = album.split("send the verified album link for ordinary use", 1)[0]
        self.assertIn("(#verify-an-album-correction-from-a-formerly-exposed-account) before a dependent retry or release", before_share)
        self.assertIn("applicable former album viewer checks are current and verified", before_share)

    def test_familysearch_rejects_an_access_result_from_before_restoration(self):
        text = (RECIPES / "familysearch-practical-record-workflows.md").read_text(encoding="utf-8")
        reusable = section(text, "##### Use a current viewer access result")
        self.assertIn("A reused grant or denial must postdate the latest restoration of the exact Memory", reusable)
        self.assertIn("even if its locator, contents, associations, settings and memberships match their pre-deletion values", reusable)
        self.assertIn("A change followed by a return to the same recorded state still requires a newer result", reusable)
        recovered = section(text, "#### Check a saved Memory before contacting viewers")
        self.assertIn("including one found in Gallery or My Archive without restoration or a visibility change", recovered)
        self.assertIn("use the [same-account rechecks](#recheck-previously-exposed-accounts) after verifying its current saved audience", recovered)
        self.assertIn("Require a current denial from each verified account that remains excluded", recovered)
        self.assertIn("including after a change to the contents", recovered)
        self.assertIn("Keep dependent sharing and any widening pending until every required result is verified", recovered)
        recheck = section(text, "##### Recheck previously exposed accounts")
        self.assertIn("unless a denial from that same account meets the [current viewer check requirements](#use-a-current-viewer-access-result)", recheck)

    def test_familysearch_pdf_attachment_clears_the_profile_link_and_visible_citation(self):
        recipe = "familysearch-practical-record-workflows.md"
        text = (RECIPES / recipe).read_text(encoding="utf-8")
        action = "select the exact PDF through Add New Memory Source"
        checkpoint = "Attaching a PDF as a Family Tree source exposes its profile association and visible citation fields."
        self.assertIn({"recipe": recipe, "kind": "link", "action": action, "checkpoint": checkpoint}, INVENTORY)
        check_entry(text, "link", action, checkpoint)
        before_attach = text[text.index(checkpoint):text.index(action)]
        self.assertIn("exact verified PDF, destination profile, association, visible source and reason fields and the audience", before_attach)
        self.assertIn("even when the PDF stays contributor-only", before_attach)
        self.assertIn("each current release covers reaching the exact excerpt or transcript through the proposed profile association for that audience", before_attach)
        self.assertIn("even when the citation is anonymous or links a profile other than the narrator’s", before_attach)
        self.assertIn("Hold the attachment if the release terms for that profile route cannot be verified or do not cover it", before_attach)
        self.assertIn("any interview text in the visible citation or reason fields for their own purpose and audience", before_attach)
        self.assertIn("identifying the narrator from the proposed profile association or visible metadata", before_attach)
        self.assertIn("even if the fields contain no quoted text or the narrator is deceased", before_attach)
        self.assertIn("Omit uncleared details if the resulting fields and association are cleared. Otherwise hold attachment.", before_attach)
        upload = text.index("Upload the chosen PDF to Memories")
        release_check = text.index("Before uploading any report containing interview text")
        self.assertLess(release_check, upload)
        before_upload = text[release_check:upload]
        self.assertIn("each exact excerpt or transcript in the chosen PDF and its initial deposit on FamilySearch", before_upload)
        self.assertIn("even if the narrator is deceased", before_upload)
        self.assertIn("Keep the report local if the terms cannot be verified or do not cover the deposit", before_upload)
        readback = text[text.index("Reopen the exact saved attachment on each approved profile", text.index(action)):]
        readback = readback.split("**Privacy gate:**", 1)[0]
        self.assertIn("compare the saved association, visible citation and reason fields with the precise values cleared for their audience", readback)
        self.assertIn("only approved identifying details are visible", readback)
        self.assertIn("Hold dependent sharing if the association or any saved field differs from approval or cannot be verified", readback)
        self.assertIn("Obtain separate authorization to correct each affected attachment or field", readback)
        self.assertIn("(#use-a-current-viewer-access-result)", readback)
        self.assertIn("Record separately whether the verified collaborator account can read the visible summary and whether it can open the report PDF", readback)
        self.assertIn("can read the cleared summary and receives a denial for the exact PDF", readback)
        before_check = readback[:readback.index("For the exact attachment, use the [current viewer check and contact gate]")]
        self.assertIn("For a report approved for wider access, first verify the complete saved PDF and its details", before_check)
        self.assertIn("Apply and verify that separately approved audience through the [saved visibility change and access checks]", before_check)
        self.assertIn("(#change-saved-memory-visibility) before testing collaborator access", before_check)
        self.assertIn("Keep the report contributor-only when that is the approved final audience", before_check)
        self.assertIn("require the expected access to the exact report through the approved attachment route under its verified final settings", readback)
        self.assertIn("Hold dependent sharing if either result differs from the intended access or remains unverified", readback)
        add_document = text.index("Upload an identified photo or document")
        single_gate = text[text.rindex("<!-- privacy-gate: upload, publish -->", 0, add_document):add_document]
        self.assertIn("Before selecting a photo or document that contains interview material", single_gate)
        self.assertIn("even if the narrator is deceased", single_gate)
        self.assertIn("the exact excerpt or transcript, its initial deposit and contributor-only audience on FamilySearch", single_gate)
        self.assertIn("Keep the file local if any of that scope is unknown or outside the release", single_gate)
        original = text[text.index("Before treating the initial upload as complete", add_document):
                        text.index("Before each additional subject’s tag", add_document)]
        self.assertIn("verify the original profile association in both directions", original)
        self.assertIn("match the person ID with the intended profile", original)
        self.assertIn("its Memories tab shows the same exact saved item", original)
        self.assertIn("even if the Memory stays contributor-only and no additional tag is planned", original)
        self.assertIn("Keep the upload and dependent work pending", original)
        additional = text[text.index("Before each additional subject’s tag", add_document):
                          text.index("Tag the same Memory for each additional identified subject", add_document)]
        self.assertIn("For a document or photo that contains or gives access to interview material", additional)
        self.assertIn("even if the narrator is deceased", additional)
        self.assertIn("that exact additional profile association, route and audience", additional)
        self.assertIn("Hold the tag if its reach or any required release term is unverified or outside approval", additional)
        self.assertIn("obtain authorization for the applicable restriction or attachment correction", readback)

    def test_familysearch_requires_current_memory_access_before_album_additions(self):
        text = (RECIPES / "familysearch-practical-record-workflows.md").read_text(encoding="utf-8")
        album = section(text, "### Assemble a FamilySearch album")
        check = album.index("Before adding each Memory, establish its applicable actual access")
        first_add = album.index("click **Add** for the verified Gallery selection")
        self.assertLess(check, first_add)
        before_add = album[check:first_add]
        self.assertIn("(#use-a-current-viewer-access-result)", before_add)
        self.assertIn("each affected audience that could discover the destination album through the new Memory or a Memory already in that album", before_add)
        self.assertIn("including the album title, associated identifying details and other Memories", before_add)
        self.assertIn("Keep the addition pending if a required current viewer result", before_add)
        self.assertIn("Check the saved album and its resulting access separately after the addition", before_add)

    def test_familysearch_acts_on_an_unverified_narrowing_with_possible_access(self):
        text = (RECIPES / "familysearch-practical-record-workflows.md").read_text(encoding="utf-8")
        visibility = section(text, "#### Change saved Memory visibility")
        branch = visibility.split("After a narrowing-only save", 1)
        self.assertEqual(len(branch), 2)
        self.assertIn("its scope cannot be verified and former viewers may still reach the item", branch[1])
        self.assertIn("alert the user immediately", branch[1])
        self.assertIn("Preserve the original audience and prior access evidence for the exact Memory.", branch[1])
        self.assertIn("[separately authorized restriction and verification steps](#check-a-saved-memory-before-contacting-viewers)", branch[1])
        self.assertIn("carry forward every outstanding removal", branch[1])

    def test_familysearch_detach_holds_on_unresolved_access_despite_private_settings(self):
        text = (RECIPES / "familysearch-practical-record-workflows.md").read_text(encoding="utf-8")
        workflow = section(text, "#### Remove an unsafe Memory association")
        self.assertIn("Hold release and routine viewer contact while an unsafe association remains unresolved.", workflow)
        self.assertIn("[separately authorized read-only denial check](#recheck-previously-exposed-accounts)", workflow)
        removal = section(text, "##### Remove a tag or profile link")
        before_detach = removal.split("use the offered **Detach this tag**", 1)[0]
        guard = before_detach.split("If detaching could leave a name", 1)
        self.assertEqual(len(guard), 2)
        self.assertIn("even if the Memory is saved as **Private** with no Family Groups", guard[1])
        self.assertIn("(#recheck-previously-exposed-accounts)", guard[1])
        self.assertIn("It must follow that account’s latest demonstrated access, including any unwanted access.", guard[1])
        self.assertIn("Keep Detach pending when a required current denial is unavailable", guard[1])
        self.assertIn("For a separately approved removal of the entire tag", removal)
        recheck = section(text, "##### Recheck previously exposed accounts")
        denial_check = recheck.index("For a denial check before Detach")
        contact_gate = recheck.index("<!-- privacy-gate: contact -->")
        request = recheck.index("Request a fresh denial check from each verified account")
        self.assertLess(denial_check, contact_gate)
        self.assertLess(contact_gate, request)
        scope = recheck[denial_check:contact_gate]
        self.assertIn("exact unchanged Memory with the tag still attached", scope)
        self.assertIn("Verify the saved visibility and Family Groups", scope)
        self.assertIn("same verified account that remains excluded", scope)
        self.assertIn("every file, association, name and other identifying detail the account could reach", scope)
        self.assertIn("even if the association remains unsafe for ordinary sharing", scope)
        self.assertIn("Keep Detach pending if any part of that reach or clearance is unknown", scope)
        self.assertIn("including permission from each living person whose information could be seen", recheck[contact_gate:request])
        self.assertIn("after that account’s latest demonstrated unwanted access", recheck[request:])

    def test_familysearch_checks_withdrawal_of_previously_approved_access_before_detach(self):
        recipe = "familysearch-practical-record-workflows.md"
        text = (RECIPES / recipe).read_text(encoding="utf-8")
        removal = section(text, "##### Remove a tag or profile link")
        withdrawal = removal.index("When Detach relies on a restriction to protect the name")
        detach = removal.index("use the offered **Detach this tag**")
        before_detach = removal[withdrawal:detach]
        self.assertIn("including Public access, previously selected Family Groups and overall access", before_detach)
        self.assertIn("formerly approved access to the Memory when the living name was hidden", before_detach)
        self.assertIn("under the verified restricted settings, with the tag still attached", before_detach)
        self.assertIn("Keep Detach pending if a required withdrawal is unverified", before_detach)

        recheck = section(text, "##### Recheck previously exposed accounts")
        check_scope = recheck.index("For a withdrawal required before Detach")
        gate = recheck.index("<!-- privacy-gate: contact -->")
        action = "For each applicable withdrawal before Detach, request a denial check from a cleared former viewer"
        request = recheck.index(action)
        self.assertLess(check_scope, gate)
        self.assertLess(gate, request)
        self.assertIn("prior-access, same-account and viewer-isolation criteria", recheck[check_scope:gate])
        self.assertIn("even when the restrictions are temporary", recheck[check_scope:gate])
        self.assertIn("If a qualifying denial or its clearance is unavailable, keep Detach pending.", recheck[request:])
        entry, = [entry for entry in INVENTORY if entry["recipe"] == recipe and entry["action"] == action]
        check_entry(text, "contact", action, entry["checkpoint"])
        marker = "**Privacy gate:** <!-- privacy-gate: contact --> " + entry["checkpoint"]
        moved = text.replace(action, "", 1).replace(marker, action + "\n\n" + marker, 1)
        with self.assertRaisesRegex(AssertionError, "checkpoint comes after the action"):
            check_entry(moved, "contact", action, entry["checkpoint"])

    def test_familysearch_detach_checks_every_former_account_after_a_group_denial(self):
        recipe = "familysearch-practical-record-workflows.md"
        text = (RECIPES / recipe).read_text(encoding="utf-8")
        removal = section(text, "##### Remove a tag or profile link")
        before_detach = removal.split("use the offered **Detach this tag**", 1)[0]
        self.assertIn("every known former account that remains excluded", before_detach)
        self.assertIn("whose prior access was authorized while the linked name was hidden", before_detach)
        recheck = section(text, "##### Recheck previously exposed accounts")
        action = "Before Detach, request a current denial from each verified former account that remains excluded"
        self.assertIn(action, recheck)
        detach_check = recheck.split(action, 1)[1].split("\n\n", 1)[0]
        self.assertIn("Obtain separate clearance for each check", detach_check)
        self.assertIn("with the tag still attached", detach_check)
        self.assertIn("A denial from a different viewer only establishes that viewer’s result", detach_check)
        self.assertIn("Keep Detach pending if any required account, clearance or denial is unverified", detach_check)
        entry = next(row for row in INVENTORY if row["recipe"] == recipe and row["action"] == action)
        check_entry(text, "contact", action, entry["checkpoint"])

    def test_familysearch_rechecks_each_exposed_account_after_narrowing(self):
        text = (RECIPES / "familysearch-practical-record-workflows.md").read_text(encoding="utf-8")
        release_anchor = "(#clear-reachable-interviews-for-a-viewer-check)"
        release = section(text, "##### Clear reachable interviews for a viewer check")
        self.assertIn("exact recording or excerpt on FamilySearch for that viewer and this use", release)
        self.assertIn("even for an expected denial and even if the narrator is deceased", release)
        self.assertIn("withhold the locator and leave access unverified", release)
        story_access = section(text, "##### Use a current viewer access result")
        photo_check = story_access.split("For a public or group-shared story", 1)[1]
        self.assertIn("from the story itself that each attached photo stays hidden from every applicable story audience without approved photo access", photo_check)
        self.assertIn("whenever the audiences overlap only partly", photo_check)
        self.assertIn("Verify the viewer’s effective access through relevant group memberships and other grants independently for the story and photo", photo_check)
        self.assertIn("Include recovered or restored stories", photo_check)
        self.assertIn("a separately cleared viewer who can open the exact story and lacks access to that photo", photo_check)
        self.assertIn("Keep the photo restriction and dependent sharing unverified if the check cannot be made safely", photo_check)
        photo_action = "ask that story reader whether the exact photograph is visible through the story"
        photo_checkpoint = ("A saved Memory access check can disclose the exact item link, its contents and family associations. "
                            "Hold the link if the recipient’s reachable associations or identifying details cannot be established and cleared.")
        check_entry(story_access, "contact", photo_action, photo_checkpoint)
        self.assertIn("seek separate authorization to restrict the exact story itself or to remove that exact photo from the story", photo_check)
        self.assertIn("confirm the saved restriction or photo removal", photo_check)
        removal = "use the verified control to remove only that photo from the story"
        removal_gate = "Removing a photo from a story changes the saved attachment and what its readers can reach."
        self.assertIn({"recipe": "familysearch-practical-record-workflows.md", "kind": "link",
                       "action": removal, "checkpoint": removal_gate}, INVENTORY)
        check_entry(story_access, "link", removal, removal_gate)
        self.assertIn("Recheck the same story route from that verified account under the final saved settings", photo_check)
        routine = section(text, "##### Use a current viewer access result")
        routine_gate = routine.split("<!-- privacy-gate: contact -->", 1)[1].split("\n\n", 1)[0]
        self.assertIn(release_anchor + " before contact, including for a Memory already in Gallery with no visibility change", routine_gate)
        verify = section(text, "##### Verify access after changing visibility")
        self.assertIn("After any saved visibility or Family Group change, including a narrowing-only save", verify)
        self.assertIn("every verified account that previously had unwanted access and remains excluded", verify)
        self.assertIn("Require a denial under the latest saved scope from each of those accounts", verify)
        self.assertIn("even if a different viewer has already verified a group withdrawal", verify)
        self.assertIn("Keep actions that depend on the saved scope on hold until all required same-account checks succeed", verify)
        public = verify.split("After changing a Public Memory to Private", 1)[1].split("\n\n", 1)[0]
        self.assertIn("the same verified account actually opened that exact Memory through the Public setting", public)
        self.assertIn("Verify that the item was Public at that observation and that contributor access or a selected Family Group cannot explain it", public)
        self.assertIn("record only the current denial and leave Public revocation unverified", public)
        verify_gate = verify.split("<!-- privacy-gate: contact -->", 1)[1].split("\n\n", 1)[0]
        self.assertIn(release_anchor + " before contact, including when revocation is expected", verify_gate)
        self.assertIn("Withhold the link and leave revocation unverified for that viewer", verify_gate)
        recheck = section(text, "##### Recheck previously exposed accounts")
        self.assertIn("including a change that only narrows access", recheck)
        self.assertIn("A result from a different member of the same Family Group leaves the exposed account’s access unverified", recheck)
        recheck_gate = recheck.split("<!-- privacy-gate: contact -->", 1)[1].split("\n\n", 1)[0]
        self.assertIn("[interview release check for this recording, viewer and use]" + release_anchor, recheck_gate)
        self.assertIn("before contacting the account, even for an expected denial", recheck_gate)
        self.assertIn("withhold the link and leave this account’s revocation unverified", recheck_gate)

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

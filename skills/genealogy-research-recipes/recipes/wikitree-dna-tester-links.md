---
id: "wikitree-dna-tester-links"
title: "WikiTree: Link DNA Tests to the Correct Tester and External Kit"
summary: "Register a DNA test on the actual tester's WikiTree profile and verify links to FamilyTreeDNA, GEDmatch or mitoYDNA."
kind: "platform"
scope: {"platforms": ["wikitree", "familytreedna", "gedmatch", "mitoydna"], "tasks": ["tester/kit crosswalks, external tree links, visibility settings, propagated DNA Connections or pedigree leads needing documentary follow-up."]}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "WIKITREE-DNA-TESTER-LINKS-01", "text": "Do not mark a relationship DNA-confirmed solely because a tester appears in a list or because the external tree link works."}]
handoff: ["ai-for-dna-research"]
checked: "2026-11-12"
checked_basis: "Rechecked 2026-11-12"
capabilities: {"browse": ["wikitree", "familytreedna", "gedmatch", "mitoydna", "authorized autosomal match lists"], "local_script": [], "extensions": [], "data_transfer": ["link", "third-party-tool"], "contact": []}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 290}
---

# WikiTree: Link DNA Tests to the Correct Tester and External Kit

## Contents

- Goal
- The failure to prevent
- 1\. Register the test on the tested person's profile
- 2\. Verify the correct external linking mechanism
- 3\. Turn propagated connections into a bounded research queue
- Check an already authorized ancestor-sticker category
- Prompt pattern

## Goal

Make a WikiTree profile and its external DNA-test links point to the actual tested person,
then preserve what each displayed DNA connection represents. The output is a private
tester/link register plus a source-linked list of pedigree leads.

## The failure to prevent

Adding test details to WikiTree does not upload genotype data or establish a DNA match.
A DNA Connections list follows the tree and registered tests. An external tree link can
open the right website while pointing to the wrong relative. Verify the person, provider
and link destination independently. [S1, S2, S3]

Use the existing AncestryDNA match-investigation workflow for general tester-versus-manager
identity checks and cross-site kit confirmation. Use the DNA research judgment recipes for
measured sharing, inheritance-path eligibility and relationship conclusions.

## 1. Register the test on the tested person's profile

A Family Member account is sufficient to register your own test [S17 @2026-12-12].

For your own test, open **Add → Add DNA Info** on your profile to reach **DNA Tests**
[S15 @2026-12-11] [S16 @2026-12-11].

Use the tester's profile name menu to open **DNA → DNA Tests** [S4 @2026-12-12]
[S2 @2026-12-12]. The new-entry form is under **Add New Test Information**
[S4 @2026-12-12]. Its save button is **Add Test** [S4 @2026-12-12] [S2 @2026-12-12].

1. Establish which WikiTree profile represents the tester. Preserve its ID and the
   documentary identity basis; the signed-in member and kit manager can be different people.
2. Open that person's DNA Tests page. Read the named person in the page header before
   selecting an existing test or adding one. WikiTree takes a test only for the signed-in
   member or for a deceased tester whose kit the member manages; a living tester enters
   their own (2020 tutorial; read the notice on the page) [S3 @2026-11-08]. Confirm
   permission to edit both this profile and the test information. [S2 @2026-11-08],
   [S3 @2026-11-08] **Privacy checkpoint:** edit permission is not the
   privacy decision. A registered test feeds DNA Connections lists on related profiles, and a
   GEDmatch kit ID links GEDmatch results to the WikiTree pedigree. Before saving any test,
   identifier, kit ID or the FamilyTreeDNA WikiTree setting in section 2, make the separate
   privacy decision by answering the privacy gate in `SKILL.md`: record the
   tester, the values to be entered and who can see the affected profiles under their current
   privacy settings, and require the tester's explicit permission for these links. If it is
   unclear, keep the details in the private register and save nothing. Apply the consent rules
   in [AI for DNA research](ai-for-dna-research.md#verification--privacy-discipline).
3. **Privacy gate:** <!-- privacy-gate: link --> Provider identifiers, usernames, haplogroup
   labels, a GEDmatch kit ID and any further test registration link the living tester's DNA
   tests to their WikiTree profile and pedigree; answer the privacy gate in `SKILL.md` first.
   Select the testing company and actual test type/level. Enter only verified provider
   identifiers, usernames and haplogroup labels in the applicable fields. Keep a reported
   haplogroup's laboratory/test basis beside it; a consumer autosomal haplogroup label
   does not become a dedicated Y-DNA or mtDNA test.
4. For a transferred test, keep the original testing company and the external uploaded-kit
   association distinct. Add the GEDmatch kit ID in the applicable WikiTree test field;
   do not describe GEDmatch as the laboratory that performed the original test. [S3 @2026-11-08]
5. Save, reopen the test entry and check the company, type, identifier and tester again.
   Repeat for a genuinely separate test or provider registration, without counting the
   same person's repeated registrations as independent evidence. [S2 @2026-11-08],
   [S4 @2026-11-08]

To correct an existing autosomal test, choose **Edit or Enter Details** beside that test
on the tester's **DNA Tests** page. To unlink only GEDmatch, clear the GEDmatch ID and
save the entry. Use the entry's delete action only to withdraw the test registration
[S20 @2026-12-12].

Before entering a replacement GEDmatch ID on the existing test, clear the link checkpoint
in step 3. For an authorized deletion, verify the selected test before confirming. Reopen
the list and check that only the intended entry was removed [S3].

**Artifact:** `tested_person_handle, wikitree_id, manager_handle, permission_reference,
provider, test_type_and_level, external_kit_reference, username_if_required,
haplogroup_report_reference, saved_at, reopened_entry_check`.

**Checkpoint:** the DNA Tests header names the tester; every entered value can be traced
to that person's provider account or report. Keep kit numbers and living-person details
in the private register.

## 2. Verify the correct external linking mechanism

These routes use different inputs. Completing one does not establish that the other link
works or that a pedigree connection is genetically confirmed. Before saving a connection,
answer the privacy gate in `SKILL.md` for that provider and the link's audience (section 1, step 2).

**Privacy gate:** <!-- privacy-gate: link --> Saving the WikiTree ID in FamilyTreeDNA or the
GEDmatch kit ID on WikiTree links the living tester's kit to their WikiTree tree and pedigree;
answer the privacy gate in `SKILL.md` first.

In the FamilyTreeDNA row below, a match's Profile Card never serves as the view to select from. Use the card only to compare the displayed WikiTree ID, and check the destination only through a separately authorized route.

| Provider | Connection route | Destination check |
| --- | --- | --- |
| FamilyTreeDNA | In the intended kit's Account Settings → Genealogy → Family Tree area, enter the tester's WikiTree ID in the WikiTree field and save. This can coexist with a connected MyHeritage or archived FamilyTreeDNA tree. [S1] | Reopen the setting. Where an authorized match/profile view offers the tree, select WikiTree and verify the tester's ID and expected immediate family. |
| GEDmatch | Enter the correct GEDmatch kit ID on the tester's WikiTree test entry. The documented integration uses that association to link GEDmatch results to the WikiTree compact pedigree. [S2, S3] | After the link appears, follow it from the intended kit's available view. Inspect the kit's current public-link/alias settings and the actual displayed visibility before broadening sharing. |

For FamilyTreeDNA, a tree menu may offer several trees; selecting the first icon without
checking its destination is insufficient. The vendor also documents a WikiTree link on
the match's Profile Card. A missing option means the view supplied no usable link; record
that state before investigating the saved ID and access. [S1]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify which match identifiers and signed-in account identifiers the card request sends to FamilyTreeDNA, including any name or kit ID. Clear all identifying data for submission to FamilyTreeDNA, confirm authorized access to the card, and verify the exact identity, profile and genetic fields it returns. Separately obtain explicit permission from each living person whose identifying or genetic data is sent or returned. Keep the review local if any field, access right, return scope or permission is unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Click the match’s name in the authorized FamilyTreeDNA match list to open the **Match Profile Card**. Compare any displayed WikiTree link target with the expected tester’s profile ID in your private register and stop if it does not match. This step ends with comparing the displayed ID; do not follow the link from the match card. If the ID matches but the destination cannot be checked through a separately authorized route, record “ID matched; destination pending” in the private link register. Leave the destination unverified until the intended tester and immediate family can be checked. [S25 @2026-12-22]

For GEDmatch, the older tutorial shows alias settings affecting whether a WikiTree link
is public. Preserve the current setting and inspect the offered control; do not change an
alias or expose a link merely to make the tutorial's screenshot match. Test registration
and external link visibility can update separately. Record `pending` and a later check
date rather than promising the tutorial's historical processing time. [S3]

If the GEDmatch link is missing shortly after saving the kit ID on WikiTree, recheck an
authorized **One-to-Many** view about a day after the save. WikiTree documents that the
link usually appears within 24 hours [S20 @2026-12-12].

In an authorized GEDmatch **One-to-Many** report, look in the match row's **Ged** column
for the WikiTree link [S21 @2026-12-12]. If available, open the compact pedigree to look
for shared-ancestor leads [S2 @2026-12-12] [S20 @2026-12-12]. WikiTree says this link
requires a public WikiTree tree and a nonanonymous GEDmatch kit [S20 @2026-12-12].
If the link is missing, record what the view shows and preserve the existing settings.

On legacy reports, read **GED** as the attached GEDCOM and **Wiki** as the WikiTree
pedigree. If the row shows both, use **Wiki** for the WikiTree destination check [S3] [S23].

**Privacy gate:** <!-- privacy-gate: link --> WikiTree receives the living tester's mitoYDNA kit ID and links it to their profile and pedigree. Check which viewers can reach the linked result. Answer the privacy gate in `SKILL.md` first.

For an existing mitoYDNA kit, enter the mitoYDNA kit ID in the corresponding Y-DNA or
mtDNA entry on the tester's WikiTree **DNA Tests** page [S2 @2026-12-12] [S22 @2026-12-12].
Keep the original testing company in the register. For the destination check, see
[Open a linked kit](#open-a-linked-kit).

**Artifact:** one row per provider: `tested_person_handle, provider, private_kit_reference,
link_input_type, saved_input, previous_setting, saved_at, observed_at, view,
link_status, destination_wikitree_id, destination_mitoydna_kit_id, visibility_checked,
remaining_action`.

When several FamilyTreeDNA kits show the same WikiTree ID, keep a separate private row for each kit number. FamilyTreeDNA assigns kit numbers by sample. Check the donor of each sample against kit records the tester has authorized you to use. If all you have is a shared profile ID or manager, leave the donor unresolved and keep that kit out of pedigree conclusions. [S26]

**Checkpoint:** each observed link reaches the intended tester. A saved setting,
an unavailable match view and a verified destination are different completion states.

## 3. Turn propagated connections into a bounded research queue

Use the [external lookup checkpoint](#open-a-linked-kit) before following a kit link
from DNA Connections.

1. On one relevant ancestor's profile, inspect DNA Connections or the Ancestors/Descendants
   view. Record the ancestor and tester IDs, displayed test/company and the tree path
   connecting them. [S2] Treat a Y-DNA or mtDNA haplogroup shown there as the label
   entered with the tester's registered test, not a live provider result. FamilyTreeDNA
   shares no DNA data with WikiTree, so the label stays as entered after a newer Y-DNA or
   Mitotree assignment. Record it as `displayed_haplogroup` and compare it with the
   tester's current provider report before using it to place a line. [S1, S5]
2. Preserve the date and exact view. Inspect the parent-child links needed by the path and
   mark undocumented links for research. Adding a test and extending a tree can populate
   further connections; that propagation supplies candidates for investigation. [S2]
3. Open an external company link only with authorized access. Save an actual comparison
   separately with its tested pair, tool and settings when one is obtained.
4. Keep separate columns for `tree-derived_connection`, `measured_comparison_available`
   and `relationship_confirmation_basis`. Leave unavailable comparisons unavailable.
   Do not mark a relationship DNA-confirmed solely because a tester appears in a list
   or because the external tree link works.
5. Hand the relevant pedigree paths and actual comparison records to the existing
   autosomal, Y/mtDNA or X-DNA judgment recipe. Stop this workflow once the registrations,
   observed links and remaining research tasks are recorded.

Allow up to 24 hours after registering a test for WikiTree to display it on eligible
linked profiles [S2 @2026-12-12] [S7 @2026-12-12]. Mark an early absence as `pending`
and recheck the same eligible profile after that window before troubleshooting registration.

For two registered Big Y-700 testers with documented father-to-son paths to the same earliest known paternal ancestor, check each tester separately in an authorized, dated **DNA Connections** view of that ancestor. Keep each display status beside its paternal path in the private register. Apply the recheck window to a missing entry, then check that tester’s registration and tree path. Require independent evidence for a genetic match or an ancestral haplogroup assignment. [S2]

When a DNA Connections entry is attributed to a research sample, check the original study
to verify whose DNA was sampled and what the assay measured [S18] [S19]. Keep the
displayed result as a lead until you can link it to the study sample and establish whether
it came from the profiled person or from a relative on the documented line.

After saving an mtDNA test with a haplogroup, check **DNA Connections** on a direct
maternal ancestor's profile and on another eligible descendant's profile for the same
tester and label [S15 @2026-12-11] [S7 @2026-12-11]. WikiTree follows the test up the
linked maternal line to the earliest known maternal ancestor. From her, it includes
sons and daughters and continues through daughters' children [S7 @2026-12-11].

In **DNA Connections**, follow the mtDNA tester's linked name to their WikiTree profile
[S24 @2026-12-12]. Use the visible **DNA Ancestors** pedigree to trace the tester's direct
maternal line [S2 @2026-12-12]. If the profiled ancestor is absent from that line, trace
both maternal paths to a shared earlier ancestor. WikiTree can show a tester from a
different daughter's branch [S7 @2026-12-12]. Leave undocumented links unresolved.

**Artifact:** `ancestor_wikitree_id, tester_wikitree_id, observed_at, view,
registered_test, displayed_haplogroup, displayed_path, unsupported_links, external_comparison_reference,
confirmation_basis, next_document_or_comparison`.

**Checkpoint:** a reader can distinguish a registered test, a pedigree-derived display
and a measured DNA observation without inferring one from another.

### Open a linked kit

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The destination service receives the tester's kit identifier and the request to view its report. The tester may be living. Answer the privacy gate in `SKILL.md` first.

In **DNA Connections**, follow a linked company or kit ID only through an authorized
session [S2 @2026-12-12]. For GEDmatch, sign in to WikiTree and GEDmatch before
following the kit ID to the kit's **One-to-Many** results [S20 @2026-12-12]. For
mitoYDNA, verify that the linked result shows the expected kit ID and test type
[S2 @2026-12-12] [S22 @2026-12-12]. Keep the documented paternal or maternal path
with any lineage comparison you obtain.

### Check differing Y-DNA labels against the surname project

When FamilyTreeDNA Y-DNA labels on the same WikiTree ancestor differ, match the displayed
kit numbers to the relevant surname project's rows, as Estes suggests [S10 @2026-12-11].
Open the public **Y-DNA Results Overview**, where available, and compare the displayed
**Kit Number** values locally. Record the row's **Haplogroup** and **Test** in the private
register [S11 @2026-12-11]. Check for an older WikiTree assignment [S10 @2026-12-11]
or different test resolutions that place the testers at different depths on the same
branch [S12 @2026-12-11]. Leave a missing row or unknown test basis unresolved.

FamilyTreeDNA can add a branch when additional results share a previously private variant. If later reports show a newly distinguished branch, reopen the ancestral assignment and compare the dated labels, branch placements and test resolutions. Record when the reports describe different depths on the same branch. If they support a split, verify both documented father-to-son paths before revising the assignment. Leave it open if either path or branch placement remains unresolved. [S27]

### Find autosomal candidates for a brick wall

If the target ancestor has no WikiTree profile, start with the known child on the focal
tester's line, as Estes suggests [S6 @2026-12-11]. Use the displayed pedigree to select
descendants among the registered testers in DNA Connections [S7 @2026-12-11].

In autosomal DNA Connections, follow the tester's linked name to their WikiTree profile
and use **Ancestors** to look for the path to the profiled ancestor [S13 @2026-12-11].
Leave any links hidden by privacy settings unresolved [S14 @2026-12-11].

Read the autosomal percentage as expected sharing between the profile subject and the
listed tester [S7 @2026-12-11]. Keep it out of the measured kit comparison. Follow
both testers' pedigrees to their most recent documented common ancestor. If both descend
through the same child, look for a more recent common ancestor on that branch before
assigning the lead to the profiled ancestor [S6 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> WikiTree receives the two testers' profile IDs and the pair being checked. Both testers may be living. Answer the privacy gate in `SKILL.md` first.

Open **Find → Relationships** [S6 @2026-12-11]. In the Relationship Finder, enter the
focal tester's and candidate's WikiTree IDs. Treat the displayed parent-child path
as a lead to document. The Connections tool can include paths through marriage [S8 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Each testing service receives the candidate's name as a query against the focal tester's match list. Both people may be living. Answer the privacy gate in `SKILL.md` first.

Check each candidate against the focal tester's authorized autosomal match lists, including
services absent from the candidate's WikiTree entry. Where the list offers a name search,
clear the previous query and filters before submitting the candidate's name [S6 @2026-12-11].
In Family Finder, use the **Name** option to search the tester's name [S9 @2026-12-11].

### Screen WikiTree leads for lineage testing

If **DNA Connections** shows no mtDNA entry, record `no mtDNA entry visible` for the dated
view [S18 @2026-12-12]. Keep test availability open because the display depends on test
registration and a linked maternal path [S7 @2026-12-12].

When DNA Connections lists autosomal testers but offers no suitable lineage test, open a
listed tester's profile. Choose **DNA** from the profile's name menu and use **DNA Ancestors**
to check the direct paternal or maternal path to the target [S2 @2026-12-11] [S5 @2026-12-11].
Estes suggests screening same-surname men first for Y-DNA [S5 @2026-12-11]. Use the surname
to order the work and require a documented father-to-son path for eligibility. For mtDNA,
trace each candidate's path through mothers. The final tester can be a son or daughter [S7 @2026-12-11].

Following Estes's advice, keep each autosomal lead in the private register even if the
descent path rules out the tester for that line. Record the tester's name, descent path, displayed
testing companies and kit IDs, and most recent common ancestor with the focal tester for
later autosomal comparisons [S5]. Leave the common ancestor open until both paths are documented.

If the autosomal list yields no eligible lead, open **DNA** from the target ancestor's
profile menu [S2 @2026-12-11]. Switch from **DNA Ancestors** to **DNA Descendants**
[S5 @2026-12-11]. Use the Y-DNA section for paternal-line leads from a male ancestor,
the X-DNA section for possible X-inheritance paths, or the mitochondrial section for
maternal-line leads from a female ancestor [S10 @2026-12-11] [S7 @2026-12-11]. Treat
the paths as leads and verify the parent-child links against the underlying records.

If the mitochondrial view stops at a daughter with an empty or incomplete child list, use the
[descendancy gap worklist](descendancy-gap-worklist.md) to check for missing children and
extend the documented maternal branch in the private worklist [S5]. For follow-up about anyone who may be living,
use the user's supplied materials under the [Living people rule](../SKILL.md#living-people).

For a proposed testing invitation, use [DNA match outreach staging](dna-match-outreach-staging.md#4-inviting-an-untested-relative-to-test)
before drafting a message.

## Check an already authorized ancestor-sticker category

After a separately authorized and verified ancestor-sticker save, inspect the categories on that approved public profile of a deceased person within the cleared return scope. The YDNA 700 Earliest Known Ancestor template documentation describes a DNA Maintenance category when a category for the supplied haplogroup does not yet exist. Record the category actually displayed and compare it with the entered value. Category availability leaves the ancestral assignment dependent on the genetic and pedigree evidence. [S28 @2026-12-22]

## Prompt pattern

> Build a WikiTree tester/link register for these authorized profiles and kit records.
> Verify the DNA Tests header and distinguish tester from manager. Use the provider-specific
> linking route, then record saved settings and independently observed destinations.
> Return pending, inaccessible and verified links separately. Extract pedigree-derived
> DNA Connections as leads; attach measured comparisons only when their actual records
> are supplied. Do not infer a DNA match or confirmed parent-child link from a tree icon.

---
id: "ftdna-practical-dna-workflows"
title: "Maintaining FamilyTreeDNA exports and tree links"
summary: "Keep FamilyTreeDNA match and segment exports, tree links, Family Matching and Y-DNA Group Time Tree observations reproducible."
kind: "platform"
scope: {"platforms": ["familytreedna"], "tasks": ["Family Finder CSV scope, opaque note handles, selected-match segment files, transferred links that need confirmation, dated parental-bucket inventories, subgroup selections, branch estimates, obscured map nodes, hidden details or authorized project-display checks."]}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "FTDNA-PRACTICAL-DNA-WORKFLOWS-01", "text": "A match name is a join key, not a unique person identifier. Matching Bucket and Linked Relationship are values observed at download. Record link changes separately from the retrieval date, keep the export choice and kit with the rows, and refresh match metadata after relinking."}]
handoff: ["ai-for-dna-research", "dna-comparison-controls", "myheritage-dna-match-investigation", "xdna-phasing-judgment", "ydna-mtdna-interpretation"]
checked: "2026-11-12"
checked_basis: "Rechecked 2026-11-12"
capabilities: {"browse": ["familytreedna", "myheritage", "wikitree", "ancestry"], "local_script": [], "extensions": [], "data_transfer": ["export", "link", "publish", "upload", "third-party-tool"], "contact": ["contact"]}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 230}
---

# Recipe: Maintaining FamilyTreeDNA exports and tree links

## Contents

- Goal
- The failure to prevent
- Before starting
- Ten workflows
- Hand off interpretation

## Goal

Keep a usable FamilyTreeDNA (FTDNA) match/segment dataset through exports, name collisions and tree
relinking. The output is a paired export, a name-safe joined table and a dated link/bucket inventory.

For a public Y-DNA project, the output can instead be a dated Group Time Tree view packet:
selected subgroups, visible branches/estimates, display exceptions and any authorized
administrator configuration check. This route does not require Family Finder exports.
For a Family Finder Matrix question, save a dated comparison roster and metric-labeled cells,
with separate references for any focal and direct-pair interval evidence. This route also works
without the paired exports.
For a supplied animated map, preserve the node and time view actually inspected, including
any displayed upstream substitute. Its locations and dates remain attributed model output.
For two supplied Y-haplogroup labels, retain their report basis and the actual comparison
reference before interpreting the observed joining node or shared display categories.
For an mtDNA report, record test coverage, any pending assignment and the match groups displayed.
All worked dataset examples below are synthetic.

## The failure to prevent

A match name is a join key, not a unique person identifier. Matching Bucket and Linked Relationship
are values observed at download. Record link changes separately from the retrieval date, keep the
export choice and kit with the rows, and refresh match metadata after relinking.
A Matrix pair value reports sharing between two matches; it does not locate that sharing on
an interval where both overlap the focal kit.

## Before starting

For a 2013 FamilyTreeDNA order labeled **Comprehensive Genome**, record Family Finder, Y-67
and mtDNA Full Sequence as separate tests in the bundle [S293], [S294]. Require a separate
laboratory report or assay record that explicitly identifies whole-genome sequencing before
recording that method for the tester.

Match the order to the same kit's supplied Family Finder, Y-67 and mtDNA Full Sequence results.
If you have authorized kit access, check **Order History** for a **Completed** status on the
row for each product [S173 @2026-12-19]. Use the test name and dates to distinguish later tests
from the original order. Leave completion unresolved for any component without a corresponding
result or completion record. Keep the tester's kit identifiers and reports in private notes.

When choosing a new test to find relatives in FamilyTreeDNA's match database, select a dedicated
Y-DNA test for the direct paternal line or mtFull Sequence for the direct maternal line
[S50 @2026-11-20]. Shannon Combs-Bennett also recommended FamilyTreeDNA for Y-DNA or mtDNA
matches in a 2023 interview, with access limited to a transcript excerpt [S49 @2026-11-20].
If the supplied results contain only autosomal matches or haplogroup labels, mark the
line-specific match list `not supplied` [S50 @2026-11-20]. Record the database searched with
each Y-DNA or mtDNA match list [S50 @2026-11-20], [S51 @2026-11-20].

When a tester supplies only a haplogroup, establish whether a match report is available through
authorized kit access. Record `report not available to this researcher` if you have the label
alone. Reserve an empty-list finding for an inspected match view with its test and level recorded
[S26 @2026-12-11], [S93 @2026-12-11], [S43 @2026-12-11].

Before interpreting a missing Family Finder match, use the supplied test history or authorized kit
views to establish whether the expected relative has results in the database from a Family Finder
test or autosomal transfer [S41 @2026-12-11], [S82 @2026-12-11]. If the relative only tested
elsewhere and did not transfer, record `no Family Finder comparison`. If participation is unknown,
record `Family Finder participation unresolved`.

When an expected match is missing, inspect **Account Settings → Privacy & Sharing → Matching
Preferences** in the authorized kit. A general matching opt-out hides the kit from other
matches and blocks its own match list. With matching on, both kits must allow the relevant
matching level to see the pair. Investigative Genetic Genealogy Matching has a separate
setting [S149 @2026-12-11], [S91 @2026-12-11]. Record the settings as found. If the other kit's
preferences are unknown, leave visibility unresolved.

For a new kit with an empty match list, allow for the onboarding defaults. Both Matching and
Investigative Genetic Genealogy Matching start off [S282 @2026-12-12], [S283 @2026-12-12].

When reviewing a supplied investigative match list, allow for kits excluded by matching
preferences [S284 @2026-12-12], [S285 @2026-12-12]. A tester appears on a registered
investigative account's list only if both matching settings are enabled and the results
meet the matching criteria. The tester's own match list hides registered investigative
kits regardless of those settings [S285 @2026-12-12].

For an existing tester adding a different test, start from that tester's kit so both results
stay under one kit number [S172 @2026-12-11], [S150 @2026-12-11]. Before checkout, compare the
name and kit number at the upper right of the dashboard with the intended tester's details
[S172 @2026-12-11], [S173 @2026-12-11].

To check a lineage upgrade, open **Add-Ons & Upgrades** from the dashboard of the kit with the
earlier test [S29 @2026-12-11], [S122 @2026-12-11]. Look for **Big Y-700** after an earlier Y-STR
test or **mtFull Sequence** after mtDNA or mtDNA Plus. Use the offer on that kit to confirm
availability. A grey test badge alone does not establish upgrade eligibility
[S29 @2026-12-11], [S122 @2026-12-11], [S123 @2026-12-11].

For a sponsored lineage upgrade, confirm the tester's permission and verify the existing kit
number before checkout. The lab uses the sample stored under that kit if it can. If the lab
needs more DNA, expect a notice at the kit's primary email address and a replacement collection
kit for the same tester. Read **Order History** for the upgrade's status
[S129 @2026-12-11], [S122 @2026-12-11], [S142 @2026-12-11].

For a legacy National Geographic Genographic Project result, check the tester's existing
authorized FamilyTreeDNA kit for a previously transferred result. FamilyTreeDNA has retired
new Geno 2 and 2+ transfers [S122 @2026-12-11]. Check sample custody separately from result
availability, following the example from the available excerpt of Greenspan's talk
[S154 @2026-12-11]. Leave sample availability unresolved until confirmed for that kit.

Identify the phase of a legacy Genographic transfer before interpreting the kit's Y-DNA
match coverage. For a first-phase transfer, check for the original 12-marker STR panel.
For Geno 2.0 or 2.0 Next Generation, record the transfer's Y haplogroup where available
and record `no STR panel from this transfer`. Check for a separate Y-STR result before
assessing match coverage for the kit as a whole [S263], [S118].

**Privacy gate:** <!-- privacy-gate: contact --> A Genographic sample inquiry sends the
tester's existing kit number and proposed upgrade to FamilyTreeDNA Customer Service.
Answer the privacy gate in `SKILL.md` before sending it. Keep DNA results and other
testers' data out of the inquiry.

After the sample-inquiry gate clears, have the authorized kit holder ask Customer Service
whether the lab still holds a sample under that kit and whether further testing is feasible.
Record the answer and date. A sample in storage can still be insufficient for the requested
test [S32 @2026-12-11].

Before an authorized mtFull Sequence purchase for someone new to FamilyTreeDNA, sign out of
any existing kit and confirm the cart shows **New Kit**. An order assigned to an existing kit
is for the tester whose sample is tied to that kit [S43 @2026-12-11], [S150 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: contact --> An order correction request sends the
requester's contact details and the affected testers' kit numbers and order details to
FamilyTreeDNA Customer Service. Answer the privacy gate in `SKILL.md` before sending.
Limit the request to the identifiers and order details support needs.

If an upgrade went on the wrong tester's kit or a new kit was ordered in place of an add-on,
have the authorized kit holder use FamilyTreeDNA's **Contact Us** form as soon as the gate
clears [S172 @2026-12-11], [S174 @2026-12-11]. Ask about correcting the order before lab
processing begins. For an add-on or upgrade refund, submit the request within 24 hours of
ordering and before processing begins [S174 @2026-12-11]. If a duplicate kit for the same
tester has entered processing, ask whether the kits qualify for a merge after testing is
complete. Keep each result under its own kit number until the provider confirms the merge
[S172 @2026-12-11], [S174 @2026-12-11], [S175 @2026-12-11].

When full siblings have autosomal results at different companies, use Family Finder as a
common match database if each sibling has a usable result there or an eligible file to transfer
[S79 @2026-12-11], [S80 @2026-12-11]. Check each file that needs transfer against FamilyTreeDNA's
accepted providers and test versions [S80 @2026-12-11]. If using an existing destination kit,
confirm that it belongs to that sibling and has no Family Finder order or previous autosomal
transfer [S81 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: upload --> Each sibling's raw autosomal DNA file goes to
FamilyTreeDNA, as does any tester's raw file in a transfer. For a new kit, the tester's name
and email also go to FamilyTreeDNA. Answer the privacy gate in `SKILL.md` per tester before
uploading, including explicit permission and a check of matching visibility and law-enforcement
matching.

For any transfer, verify the source test version and the destination kit's eligibility
[S80 @2026-12-11], [S81 @2026-12-11]. After clearing the upload gate, start a new-kit
transfer from FamilyTreeDNA's DNA upload page with **Create an account**. For an eligible
existing kit, sign in to that kit and use **Add Ons & Upgrades → DNA Transfer options →
Autosomal Transfer → Transfer now**. Follow the prompts to upload the unaltered file.
Open **Family Finder Matches** from the destination kit's dashboard once results are
available and the tester participates in matching [S130 @2026-12-11], [S131 @2026-12-11],
[S61 @2026-12-11], [S82 @2026-12-11].

Once the privacy gate clears, upload the original raw data file for each sibling who needs a
transfer. Use that sibling's eligible kit, or let the upload create one if the sibling has no kit
[S80 @2026-12-11], [S81 @2026-12-11]. Compare the siblings' **Family Finder Matches** lists
through authorized access once the results are available and both siblings participate in matching
[S82 @2026-12-11]. Record each kit, original testing company and comparison date. If either list
is unavailable, record `comparison unavailable`. Keep lists from the original companies under
their own database labels [S79 @2026-12-11]. Even within Family Finder, differences in test
coverage can affect which distant matches a transfer shows [S80 @2026-12-11].

When a free transfer still shows **Pending Results** for matches, record `processing pending`
and the upload time. Recheck within the provider's usual 72-hour posting window. Read the
status of the matches themselves. A pending myOrigins message does not establish that the
match list is still processing [S130 @2026-12-11], [S81 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: contact --> A transfer inquiry can disclose the tester's
kit number and upload status to FamilyTreeDNA Customer Service. Answer the privacy gate
in `SKILL.md` before sending it. Keep the raw file and match details out of the inquiry.

If Family Finder Matches still shows **Pending Results** after 72 hours, have the authorized
kit holder contact FamilyTreeDNA Customer Service after the gate clears. Record the roster
as unavailable while the transfer is pending [S81 @2026-12-11].

For workflows 1–4, use authorized account access and start with the paired export in workflow 1. FTDNA downloads
require two-factor authentication. [H6]
Keep original files and profile details private; use opaque handles in shared summaries.
Authorized access covers analysis, not tree changes: workflows 3 and 4 also need the privacy
gate in `SKILL.md`, set out at the start of workflow 3, before any tree connection or
match link.

Start a read-only [myOrigins comparison](#compare-a-myorigins-painting-with-match-intervals)
or [known-relative match screen](#4-anchor-family-matching-with-side-specific-relatives) in
the authorized kit view. Use the paired export when the question calls for joining segment
rows or inventorying tree links and buckets.

For an authorized kit-continuity handoff, distinguish present access from a recorded kit
manager and any separately recorded beneficiary. Leave missing or unconfirmed designations
unresolved; shared credentials do not establish either designation. The [2023 update](https://dna-explained.com/2023/12/11/familytreedna-2023-update-past-present-and-future/)
motivates this distinction.

When working in several ordinary kit accounts, sign out of the current kit and sign in with
the next authorized kit's number and password. Verify the kit number before reading results
or checking an upgrade. Use the separate **Group Administrator Page (GAP)** sign-in for
project administration [S134 @2026-12-11], [S135 @2026-12-11], [S136 @2026-12-11].

For a tester who has died, FamilyTreeDNA's kit-access FAQ asks for proof of death (a death
certificate or an unambiguous obituary) and then gives access to the listed beneficiary, who may
pass it on. With no beneficiary, or a deceased one, it asks for the document appointing the
executor or personal representative; anyone else needs that person's written authorization
[S34 @2026-11-12]. FamilyTreeDNA also says it can give a recorded Kit Manager access when the
tester has died and no beneficiary is named [S35 @2026-11-12]. Record which route the requester
has and which documents exist; until one is in place, record the kit as `access route not
established`, not as lost. A living tester who wants the kit usable later names a beneficiary (a
person or a Group Project) and a Kit Manager in Account Settings [S35 @2026-11-12]. Estes reports
that a project administrator given Advanced access in Project Preferences can order upgrades
that the administrator pays for [S36 @2026-11-12]. These are the tester's own settings: describe
them, and do not change them for the tester.

For an intended mtDNA/autosomal match intersection, record the verified tested person,
each kit identifier and which test results are available to the actual query. If results
are held under separate kit identities and the available query cannot combine them, record
the intersection as unavailable, not an empty match result. Before any separately authorized
transfer or additional test, verify the intended destination kit and current provider handling.
Retain the test-to-kit mapping and query scope. The [2025 discussion](https://www.youtube.com/watch?v=essG5JYMERw)
motivates this check without establishing a current kit-merging rule. [S19] Read a returned
multiple-test roster with the Advanced Matches checks at the end of
[workflow 6](#6-record-a-family-finder-matrix-comparison).

## Ten workflows

### 1. Export the match and segment pair, and record its scope

**Privacy gate:** <!-- privacy-gate: export --> The match list and segment file, including any
re-export, hold living matches' names and DNA data; answer the privacy gate in `SKILL.md` first.

On Family Finder Matches, use **Export CSV → All Matches** for the match list. In the Chromosome
Browser, use **Download All Segments** for all matches' segment rows; **Download Segments** produces
only the comparison subset. [S1, S2, H6, H7]

Record kit, retrieval date/time, export choice, active filters and row counts for both files. Compare
match-file rows with the displayed All Matches count; count distinct segment-file names separately
from interval rows. Compare the distinct-name sets in both directions for the all/all pair.
If names are absent from the segment file, check that **Download All Segments**, rather than
**Download Segments**, was used. If names are absent from the match file, check **All Matches**
rather than a filtered export. After correcting the export choice, re-export both files in the same
session. Resolve remaining name mismatches through the note-handle procedure below before joining. Record intentional filtered or
selected exports as subsets with their criteria and actual export choice.

For an anchor search confined to one Family Matching tab, select that tab and use
**Export CSV → Filtered Matches** if offered [S64 @2026-12-11], [H7 @2026-12-11],
[S67 @2026-12-11]. Verify the resulting **Matching Bucket** values. Use the **All Matches**
export if the filtered option is unavailable or you need rows beyond one tab. Narrow the file
locally using the bucket coverage checks in [workflow 4](#4-anchor-family-matching-with-side-specific-relatives).

Search the local match CSV for the target ancestor's surname and the surnames of the spouses of
the ancestor's daughters. Open any shared candidate tree and trace the descent through the
relevant child before promoting a surname hit to an anchor [S64].

Search the **Notes** column in the local match CSV for a recorded most recent common ancestor,
additional descent paths, or a note that the match's segments were already painted. Use the
hits to find the corresponding prior work [S64 @2026-12-11], [S67 @2026-12-11].

On Family Finder Matches, record the full **Relationship Range**. When it lists first through
third cousins, great or half aunts and uncles and their reciprocal relationships, and
great-grandparents and great-grandchildren, test all listed paths against documented generations
[S58 @2026-11-22]. Keep both parental sides open until you have evidence for a side [S57 @2026-11-22].

To screen Family Finder matches by a DNA measurement, sort by **Shared DNA** for total cM
or **Longest Block** for the largest segment. Select the corresponding column in **Table View**
or the metric under **Sort by** in **Detail View** [H7 @2026-12-11]. Apply any numeric cutoff
to that column in the local match CSV and record its threshold and roster scope
[S155 @2026-12-11], [H7 @2026-12-11].

Family Finder list order follows the selected sort [H7 @2026-12-12]. Leave a match's branch
unresolved when its only clue is its position between two documented relatives on the same
branch [S57 @2026-12-12]. Use the branch checks in
[workflow 4](#4-anchor-family-matching-with-side-specific-relatives).

To see newly listed Family Finder matches, open **Detail View** and select
**Sort by → Most Recent Matches** [S237 @2026-12-12], [H7 @2026-12-12]. Check that the
displayed **Match Date** runs from newest to oldest. Selecting the sort again reverses it
[S238 @2026-12-12].

For a Family Finder **Immediate** range that includes **Parent/Child**, check the documented
generations and keep an identical twin or a second kit for the same tester in consideration
until the kit identities and relationship are established [S68 @2026-12-11], [S58 @2026-12-11].

Record **Shared DNA** and **Longest Block** alongside **Relationship Range**. FamilyTreeDNA's
match introduction names total cM and longest block as inputs to its estimate
[S61 @2026-12-11], [S41 @2026-12-11]. Keep a documented closer path open when the pair shares
less DNA than expected [S41 @2026-12-11], [S61 @2026-12-11].

For an X-DNA question, start with the existing Family Finder result. The test includes X
[S41 @2026-12-11], [S176 @2026-12-11]. In **Family Finder Matches**, sort by **X Match** and
record the X amount separately from **Shared DNA** [H7 @2026-12-11], [S176 @2026-12-11].

When the match list is filtered by ancestral surname or haplogroup, treat the result as a search
subset. A surname search may return similar spellings: check each returned row's surname fields for
the target surname, and mark the others `similar-name hit` before following their shared matches. A
haplogroup field records what the platform shows for that kit. In Eberle’s 2021 search, a haplogroup known from another vendor’s test did not appear. Record the result as `haplogroup not shown` and retain the other vendor’s label with its source [S10].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A query drawn from a potentially living
person's result would send that person's haplogroup to FamilyTreeDNA. Answer the privacy gate
in `SKILL.md` before using it as a search term. Keep names and kit numbers out of a haplogroup query.

For a known lineage label, run a **Y-DNA Haplogroup** or **mtDNA Haplogroup** search in the
authorized Family Finder list. Clear the previous search and filters before switching terms
or categories. Inspect longer labels returned by the search in the haplotree to establish
whether they are downstream of the target branch. Use any shared tree to check the required
descent path [S29 @2026-12-11], [H7 @2026-12-11].

To find a Big Y-tested candidate for a surname, use **Filter → Test Taken** and include
both **Big Y-500** and **Big Y-700** when offered. Search the historical surname under
**Ancestral Surname** for reported ancestry and separately under **Name** for the match's
own name. Read the actual test on each returned row before using its haplogroup
[S29 @2026-12-11], [H7 @2026-12-11].

Read a displayed Family Finder match's mtDNA haplogroup as coming from a separate mtDNA test.
If the field is blank, check the tests listed in **Detail View** and record the result as
`mtDNA haplogroup not shown`. A Y-DNA haplogroup can come from Family Finder itself
[S29 @2026-12-11], [H7 @2026-12-11], [H12 @2026-12-11].

For a same-surname search, also compare the Y haplogroups shown for male matches. A label may
be STR-predicted, derived from the Family Finder test (partial, SNP-based) or SNP-tested; a
more refined Family Finder label replaces the STR prediction. Record a blank as
`haplogroup not shown` and leave branch compatibility unresolved [H12 @2026-11-12].
Check differently sourced or differently resolved labels in Discover's **Compare** as in
[workflow 8](#8-preserve-the-inputs-and-reference-in-a-two-label-comparison). If they fall
in the same lineage, keep the man as a candidate for Y-DNA testing or for shared-match and
triangulation work. Reliable, incompatible SNP-defined lineages rule him out as a recent direct
paternal-line candidate, even within one major haplogroup; he can still be an autosomal relative.
Different upstream and downstream labels alone do not establish incompatibility.
[S24 @2026-11-12], [S26 @2026-11-12], [S27 @2026-11-12], [S28 @2026-11-12]

Run the surname query separately under **Name** and **Ancestral Surname** in Family Finder.
Keep hits in the match's own name distinct from surnames reported in their ancestry. In
**Detail View**, read the tests listed beneath a male match's name before using his
haplogroup. Record whether a dedicated Y-DNA test appears. A Family Finder-only SNP
assignment covers the SNPs available to that test and supplies no STR match panel
[S26 @2026-12-11], [S28 @2026-12-11], [H7 @2026-12-11], [H12 @2026-12-11],
[S117 @2026-12-11].

When choosing a pair for new Y-DNA testing, read the tests beneath the Family Finder
match's name in **Detail View** to check whether a dedicated Y-DNA result exists
[H7 @2026-12-12]. Among candidates with a documented father-to-son path, prioritize a
pair where either tester has only a Family Finder result. If both have dedicated Y-DNA
results, check the existing match panels at their shared test levels first
[S269 @2026-12-12], [S111 @2026-12-12].

When a paternal line lacks a dedicated Y-DNA result, check the Y-DNA badge on any existing
Family Finder kit for a documented direct paternal descendant. Also screen the authorized
Family Finder lists of cousins from that line for matches whose direct paternal pedigrees can
be traced to it. Keep an autosomal-derived branch as a preliminary lead tied to the exact test
and pedigree. A shared surname or a Family Finder match alone leaves that pedigree unresolved
[S28 @2026-12-11], [H12 @2026-12-11], [S93 @2026-12-11].

To verify a Family Finder Y-DNA assignment, read the **Y-DNA Haplogroup** badge on the
authorized kit's dashboard. Under **Y-DNA Results & Tools → Haplotree & SNPs**, record the
kit's placement on the tree with the badge label [S27 @2026-12-12], [H12 @2026-12-12].

For a Y-DNA label derived from a direct Family Finder test, record the assay that produced
the assignment. Use the processing-start date for the result behind the label. Tests that
began processing before March 2, 2026 used a microarray. Tests that began processing on or
after that date used the targeted NGS panel [S236 @2026-12-12]. Tie the label to the result
version, including any completed NGS upgrade [S27 @2026-12-12], [S236 @2026-12-12].

For `haplogroup not shown`, use the original vendor, transfer date and prior unlock status only
where known. FamilyTreeDNA distinguishes eligible legacy MyHeritage lab-to-lab results from
transfers it cannot verify to the same standard. The tester's own eligible transfer-derived
label can be available even when matches cannot see it. For a hidden label, use a report the
kit holder has supplied or the tester's authorized result view. Verify any change in the
dedicated Y-DNA report itself and keep its assay with the assignment [S26 @2026-12-11],
[S28 @2026-12-11], [H12 @2026-12-11], [S81 @2026-12-11].

An AncestryDNA or 23andMe transfer-derived Y-DNA assignment, when issued, is visible only to
the tester. Expect it to be absent from match views, Group Project results and Haplotree or
Discover statistics [S27 @2026-12-12], [H12 @2026-12-12], [S117 @2026-12-12]. For a
MyHeritage transfer, check for the former lab-to-lab route and sufficient Y-SNP coverage
[S80 @2026-12-12]. If an NGS upgrade is already complete, treat any haplogroup it supplies
as a new in-house result and check visibility for that result [S27 @2026-12-12],
[S81 @2026-12-12].

If the tester's own autosomal results have posted and the expected Y-DNA label is still
blank, check the test version. For a transfer, record the original vendor and chip
version where known and check for compatible Y-SNP coverage. A usable autosomal match
list can coexist with a blank Y-DNA label [S22 @2026-12-11], [H12 @2026-12-11],
[S81 @2026-12-11].

If the tester's dashboard lacks a Y-DNA badge, check whether the tester is genetically male
and has a direct Family Finder result or an eligible previously unlocked transfer
[S27 @2026-12-12], [H12 @2026-12-12], [S81 @2026-12-12]. Look for an NGS assignment with
the kit's results. If an NGS upgrade is still posting results in stages, recheck the badge
when processing finishes [S27 @2026-12-12], [S236 @2026-12-12].

To find shared pedigrees in **Family Finder Matches**, open **Filter → Family Tree Type**
and select **Public Trees** [H7 @2026-12-12], [S268 @2026-12-12]. Check that the selected
tree opens for the authorized viewer. A disabled tree icon means no shared tree is available
from that row. Leave tree existence unresolved unless the filter distinguishes a private tree
from an empty one [S266 @2026-12-12], [H7 @2026-12-12].

For a MyHeritage pedigree, open the match row's pedigree icon and select MyHeritage if a menu
lists several trees [S52 @2026-11-21], [S54 @2026-11-21]. Use the tree view the match has shared. A public MyHeritage
tree can open without a MyHeritage sign-in. A members-only tree requires sign-in as a site member
[S55 @2026-11-21]. If the tree is missing or access is blocked, log it as `tree unavailable to this
kit` and use the supplied profile clues below.

When a match has shared a WikiTree pedigree, open the match row's pedigree icon and choose
**WikiTree** if it offers several trees [S54 @2026-12-11], [S177 @2026-12-11]. On the resulting
profile, open **Ancestors** where available and record WikiTree as the source for that pedigree
[S177 @2026-12-11].

If the match row's pedigree icon opens or lists a shared archived FamilyTreeDNA tree,
record the source as `FamilyTreeDNA archived tree` and use the read-only view for pedigree
leads [S22 @2026-12-11], [S54 @2026-12-11], [S181 @2026-12-11]. Check the icon even when the
match has no connected MyHeritage tree.

If an accessible match tree stops at a living generation, record the tree provider and the
viewer's access. A shared FamilyTreeDNA-hosted tree can omit living profiles, and a linked
MyHeritage tree can mask their details from guests [S91 @2026-12-11], [S156 @2026-12-11].
Mark the visible pedigree `coverage unresolved` at that generation and keep the path open
[S155 @2026-12-11]. Use the [Living people rule](../SKILL.md#living-people) for that gap.

Read a match's ancestral surname list as self-reported. Its order carries no fixed meaning: a list may run by generation, alphabetically or in order of appearance, and a [2020 FamilyTreeDNA walkthrough](https://dna-explained.com/?p=31186) shows surnames shared with the viewer moved to the top in bold. Do not infer side, generation or line from a surname's position. To reconstruct the tree of a match without a usable tree, search compiled trees for combinations of the listed surnames and any most distant paternal and maternal ancestors named on the profile. Record a couple found this way as `candidate couple` until descendancy research accounts for the other listed surnames; list any surname it leaves unexplained. A [2024 case-study article](https://www.legacytree.com/blog/genetic-genealogy-proceed-if-a-dna-match-never-responds) motivates this check. [S20, S21]

Read **Ancestral Surnames** on each unfamiliar match's profile card [S59 @2026-11-22]. Compare the
available lists with one another and with your documented tree to find leads for a common branch
[S57 @2026-11-22]. Record `ancestral surnames not shown` for an unavailable list. Use
`no surname overlap` only when the lists compared are available and contain no names in common.

On the match row, open **View Details** beside **Ancestral Surnames** to inspect the full list
and any reported locations [S269 @2026-12-12]. Use the matched surnames to spot overlaps,
then check the full list for a research surname missing from the overlap [S266 @2026-12-12],
[H7 @2026-12-12].

Read profile **Ancestral Surnames** as entries from the match's **Account Settings → Genealogy →
Surnames** list [S59 @2026-12-11], [S65 @2026-12-11]. The list can include entries imported
from an archived FamilyTreeDNA tree [S66 @2026-12-11]. If a surname is missing from this field,
inspect the relevant branch in the match's shared tree when available [S64 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A potentially living match's surname would
go to FamilyTreeDNA's public project search. Answer the privacy gate in `SKILL.md` before using
that surname. Keep first names, kit identifiers and DNA results in the private notes.

While signed out, search the public **Group Projects** directory by surname [S69 @2026-12-11].
Open relevant project pages and check whether each project lists the surname. Repeat for the
other surnames to find recurring ancestral places or regions. Use the reported places to choose
records to search and leave the match's connection to the project unresolved [S68 @2026-12-11].

To look for a kit described by the Ancient Autosomal DNA project, search the unfiltered Family
Finder match list by name for `Ancient` and check any hit against the project's sample descriptions
[S60 @2026-11-22]. If the search returns nothing, record `no Ancient name hit` with the kit and
date [S57 @2026-11-22]. Limit that finding to the search you ran.

Record the date displayed on the match row separately from test and chip dates. A Family Finder discussion reports a July 2021 recalculation that gave older matches 2021 dates. One kit’s order history and administrator lab-results view also showed a later chip procedure for an earlier order [S13]. Where authorized, record both dates from those views. Otherwise leave the test date unknown.

Compare dated exports of the same kit before interpreting a missing match. During the 2012–2013 Family Finder reruns, testers reported losing matches and then seeing some return [S17]. Label the row `absent in later export` or `new in later export`, with both retrieval dates. The list change alone cannot establish a relationship.

When comparing Family Finder snapshots across the July 2021 update, record the matching version
with each snapshot. A shift to a more distant relationship range or the loss of a distant match can
reflect the recalculation. When the roster shrinks, consider the revision's effort to remove more
chance matches, with adjustments for endogamy [S266], [S267]. For a growing transfer roster,
allow for imputation across chip versions before attributing the increase to new testers [S266], [S267].

Record the reference build with each segment file that straddles the July 2021 update. The new
matching version used Build 37, which changed positions and reported cM. Compare coordinates
on a common build and retain the original cM values with their calculation version [S266], [S267].
The 5.0 reported total excludes segments under 6 cM. When one is missing from the report, leave
its detection unresolved [S266], [S267].

**Artifact:** export manifest, one row per file: kit handle, retrieval date/time, file name, tool, export
choice, active filters, scope (`all`, `filtered: <criteria>`, `selected: <n>`), row count, interface
count, `links_as_of`, check results. **Stop when** the recorded scope, displayed match count and
cross-file name check reconcile. Carry that scope into the joined table.

**Synthetic manifest example:** kit `K1`, retrieval date/time `2026-10-03T10:00:00Z`, file `K1-matches.csv`, tool
`Family Finder Matches`, export choice `All Matches`, active filters `none`, scope `all`, row count
`240`, interface count `240`, links as of `2026-10-02`, checks `passed`.

#### Preserve and compare an upgrade

Continue using existing Family Finder microarray results and accepted autosomal transfers
to look for matches to NGS kits [S12 @2026-12-12]. Verify that both kits participate in
Family Finder matching before interpreting an absence [S82 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: export --> Preserved files hold the tester's raw data and
origins report and living matches' match and segment data; answer the privacy gate in `SKILL.md`
before saving them.

Before an independently authorized upgrade or replacement of an existing Family Finder
result, preserve the currently available match and segment files, raw data and origins
report, or the supplied views where exports are unavailable. Record each saved product's
kit, date and processing/test version, plus anything unavailable to save. Keep later results
separate. The [2026 upgrade notice](https://blog.familytreedna.com/family-finder-ngs-upgrade/)
warned that prior results would be removed and described different export access for transfer
kits. [S12]

Complete the gated preservation above before placing an authorized NGS upgrade order.
For a previously unlocked transfer, verify that the archive includes the available match
and segment downloads or screenshots. When the NGS result posts, it permanently replaces
the previous direct-test or transfer result regardless of unlock status [S12 @2026-12-12],
[S115 @2026-12-12].

For an in-place Family Finder NGS upgrade, verify the kit and the status of the pre-upgrade
export before the new results post. Match notes and linked relationships carry over to this kit.
Verify them in the new view before reusing its parental buckets [S114 @2026-12-11],
[S115 @2026-12-11].

Before relying on upgrades that may need a fresh sample, check the kit's order history for a
prior direct test. A transfer alone supplies no sample. If a replacement collection kit may
be needed, have the kit holder verify the mailing address already on their account
[S114 @2026-12-11], [S115 @2026-12-11].

Check whether the legacy Family Finder result is a direct test, a previously unlocked transfer
or a free transfer before choosing what to preserve. For a direct test, use **Autosomal DNA
Results & Tools → See More → Data Download** where offered. For a transfer, use the original
raw file from the testing company because FamilyTreeDNA does not offer a raw download of
the uploaded file. Apply the export gate above before downloading either copy and record the
source beside it [S114 @2026-12-11], [S115 @2026-12-11], [S116 @2026-12-11],
[S81 @2026-12-11].

For a supplied legacy/NGS pair, put the two exports in one local comparison with a version
column, and preserve the date and scope of each. Use exact names to find candidate row pairs.
Hold repeated names out of changes in cM, range and roster membership until kit evidence ties
each row to one match. Record `legacy only` or `NGS only` only when both scopes include the search
for that match. Use `both` for a resolved pair.
When a match disappears, check the saved legacy list before interpreting the change. A match
can appear in only one version of the results [S114].

For a direct microarray-to-NGS upgrade, allow for newly reported distant matches and small
changes in shared segment data for existing matches. Use FamilyTreeDNA's expectation of a
largely stable roster, especially for closer matches, as a baseline for checking the two
snapshots [S12 @2026-12-12]. Leave the cause of an individual change unresolved from timing
alone.

For each resolved pair, calculate NGS minus legacy **Shared DNA cM** and **Longest Block cM**
independently. Keep both displayed relationship ranges beside any documented relationship. In
Estes's comparison, a small drop moved a match to another range that still included the known
relationship [S114]. Keep the documented relationship if the only new evidence is the range
change. Compare maternal and paternal counts only after checking that the same qualifying
relatives are linked in both snapshots [S114].

When interpreting a change from a chip-based transfer to a Family Finder NGS upgrade, record
the change in measurement basis. FamilyTreeDNA fills gaps between chip versions by imputation
for transferred results. Its NGS upgrade sequences the sample directly and relies less on
imputation. Keep the cause of any individual match change unresolved unless other evidence
establishes it [S266 @2026-12-12], [S270 @2026-12-12].

A kit transferred from another company holds only that company's data file. No DNA comes with an
upload, so the upload gives FamilyTreeDNA no sample [S30 @2026-11-12]. For a transfer customer who
has never submitted a sample to FamilyTreeDNA, the Family Finder NGS upgrade is the first time
FamilyTreeDNA sequences that person's DNA, and a collection kit is mailed after the order
[S12 @2026-11-12].

The Autosomal Unlock has been retired [S46 @2026-11-12], [S31 @2026-11-12].
A transfer that was never unlocked has its matches and the Family Finder Matrix [S12 @2026-11-12]
but no Chromosome Browser, Chromosome Painter, myOrigins or ancientOrigins [S31 @2026-11-12],
[S46 @2026-11-12]. A missing Chromosome Browser there reflects the lock, not missing data, and
workflow 2's single-match segment files cannot be made: keep held-out persons out of the join as
`unresolved`. For workflow 1's export pair the sources disagree. Estes's August 2026 table lists a
segment download as free [S31 @2026-11-12]; FamilyTreeDNA says a locked transfer cannot save its
data before an upgrade [S12 @2026-11-12]. Record each file the account does not offer as
`unavailable`, not as an empty result.

If a free transfer needs Chromosome Painter, check **Add Ons and Upgrades → Family Ancestry**
in the authorized kit for **Autosomal Transfer to Family Finder Upgrade**. Expect the painter
once the NGS upgrade results are fully processed [S258 @2026-12-12], [S115 @2026-12-12].
If the kit had the legacy Autosomal Unlock, check its existing painter access before
recommending an upgrade [S258 @2026-12-12], [S115 @2026-12-12].

Before concluding that a tester who has died or cannot swab again can get no further
FamilyTreeDNA test, have the account holder ask Customer Service whether samples from an earlier
test remain in storage, how many and how old [S31 @2026-11-12], [S32 @2026-11-12]. Stored samples
degrade, and older ones are less likely to give a result [S32 @2026-11-12]. Record the answer and
its date. Estes ordered Family Finder on her late mother’s stored sample, then uploaded the result to MyHeritage. She could still compare with her mother there and at FamilyTreeDNA, despite having no result for her at AncestryDNA or 23andMe [S33 @2026-11-12]. Record which relative is represented in each database and how the result got there.

### 2. Join matches to segments without collisions

The match file has one row per match; the segment file repeats a match for each reported interval.
Use the match CSV's full-name column, rather than its separate first/middle/last-name columns,
and compare its exact values with names in the segment CSV. [S1, S2] Use files from the same kit
and export session. Hold out duplicated names and any unmatched spelling for the note-handle
procedure below.

**Privacy gate:** <!-- privacy-gate: export --> The re-exported pair and each single-match segment
file hold living matches' names, note handles and DNA data; answer the privacy gate in `SKILL.md` first.

For each held-out person, open the separate match profiles and assign opaque local handles in the
private working ledger. Append that person's handle to their FTDNA match note, preserving the
existing note. Notes are included in the match CSV: re-export the pair through workflow 1 and
verify that each handle identifies exactly one metadata row. [S1, H7]

On the Matches page, select only the row for one handled person and click **Compare Relationship**.
In the Chromosome Browser, use **Download Segments** and label the resulting file with that handle.
Repeat for each other person. Keep the original ambiguous segment rows out of the join; replace
them with the labeled single-match files, joined to their handled metadata rows. [H6, H7]
Use the displayed **Shared DNA**, **Longest Block** and linked relationship as cross-checks; the
note handle binds the row even when those values tie. Keep views by match and by chromosome/start/end.

Carry **Linked Relationship**, **Matching Bucket** and **X-Match cM** from the match export into the
joined table. Those columns preserve the tree relationship, provider side assignment and X amount
without retyping the screen. FTDNA reports X matches only for people who also match on an autosome;
X-only relatives do not appear in this Family Finder match export. [S1] Keep the original exports and
save the join as a separate file.

**Artifact:** joined table and a collision ledger mapping note handles to selected-match files.
**Stop when** every held-out person has a unique note handle and a labeled single-match
segment file. Do not join a held-out person until both conditions hold.

#### Compare a myOrigins painting with match intervals

In **Chromosome Painter → Chromosome**, select **Super Population** or **Continent** and use
the legend to find the target population's color. Click its painted intervals and record the
displayed Super Population, chromosome, cM and build 37 start/end positions in Mb
[S88 @2026-12-11], [S89 @2026-12-11]. For a trace estimate, check **Filter → Show Trace
Results Only** for painted intervals. A small population percentage alone cannot tell you
which intervals the painter displays. Keep a trace paint as a population estimate with a
higher risk of misattribution [S88 @2026-12-11], [S89 @2026-12-11].

For a painted interval, use the local **Download All Segments** file from the gated export in
workflow 1. Check that the painting and segment file are for the same focal kit and put the
coordinates in the same build and units before comparing. Filter to the chromosome, then use
both endpoints to find rows that cover or overlap the interval. Use the joined table to resolve
match names and record the rows as candidates for interval checks [S88 @2026-12-11],
[S89 @2026-12-11], [S76 @2026-12-11].

If a tested parent's painting is already available through authorized access, inspect both
of that parent's painted copies at the focal interval. Compare the population labels at the
same build and population level. Use a matching label there as a lead to that parent's side
[S193 @2026-12-12], [S89 @2026-12-12].

The two painted copies of a chromosome can appear in either order. To investigate a side, use
the direct-pair interval check in workflow 6 with a documented maternal or paternal relative.
Keep the painting's side open until you can tie the population call to the same inherited copy.
A colored track, matching endpoints or a Family Matching bucket alone cannot make that assignment
[S88 @2026-12-11], [S89 @2026-12-11], [S76 @2026-12-11].

To compare reported population labels with a match, open **myOrigins → Compare Origins** and
select the match when both testers already share origins. If the comparison is unavailable,
record `origins comparison unavailable`. Leave sharing settings as found. A shared population
label gives no evidence that the estimate comes from the same inherited interval in both kits
[S88 @2026-12-11], [S90 @2026-12-11], [S91 @2026-12-11].

### 3. Inventory links before any tree change; relink deliberately

**Privacy gate before connecting a tree or linking a match:** <!-- privacy-gate: link --> A link ties a tester's DNA
result to a person in the tree, and the tree's settings decide who else can see that person and
relationship. Before connecting or switching a tree, or linking or relinking a match, answer the
privacy gate in `SKILL.md`: record each match and tree person involved, inspect the current tree and
profile visibility settings, and require explicit permission covering each link from the kit
holder and from the linked tester. Account access does not establish it. If permission or
visibility is unclear, keep the ledger rows local and leave the current link unchanged. Apply the
consent rules in [AI for DNA research](ai-for-dna-research.md#verification--privacy-discipline).

Before connecting, switching or disconnecting the MyHeritage tree, seed a link inventory from the
match export's **Linked Relationship** and **Matching Bucket** columns, then record the corresponding
tree person from your existing link ledger and documented pedigree path for each linked match.
[S1, S4] The MyHeritage tree does not mark who is linked, so the inventory comes from the FTDNA
side. [H3] After a tree transfer, formerly linked people arrive flagged in the GEDCOM, but each must be searched and confirmed again through Account Settings → Genealogy →
Link your matches: **Search**, then confirm each suggested person. These are suggestions, not
preserved links. [H3]

**Privacy gate:** <!-- privacy-gate: link, upload --> Account linkage sends the kit holder's account details to MyHeritage.
Transferring the tree sends profiles, relationships and any included photos of the
tester and relatives, including living people, to MyHeritage. Before approving, apply the privacy
gate in `SKILL.md` for each kit and tree. Check which account fields the permissions screen lists
and who can see the linked tree under both services' settings. Check the option to send later
updates from a transferred tree back to FamilyTreeDNA. Keep it off unless the permissions cover
that return transfer [S52 @2026-11-21], [S55 @2026-11-21].

Open the connection prompt in the authorized FamilyTreeDNA kit. If the tree notice appears, use
**Learn more** → **Get started now**. Otherwise look under **Account Settings** → **Genealogy** →
**Family Tree** for the MyHeritage connection [S52 @2026-11-21], [S53 @2026-11-21],
[S54 @2026-11-21]. Review the requested permissions. Once the privacy gate clears, select
**I approve** to proceed with account linkage, sign in to or create the intended MyHeritage account, and
review any linking terms before confirming [S52 @2026-11-21], [S53 @2026-11-21].

For each kit, choose whether to transfer the archived FamilyTreeDNA tree, connect an existing
MyHeritage tree, or start a new one. Select **Continue** to apply the choice. The integration links
one MyHeritage tree per kit and offers no tree merge. Genetic results stay on FamilyTreeDNA
[S52 @2026-11-21], [S53 @2026-11-21].

After transferring the archived tree, verify the automatically selected **Home Person**
[S53 @2026-12-12]. For a new or existing MyHeritage tree, clear the link gate and select the
tester with **Link Home Person** under FamilyTreeDNA **Account Settings → Genealogy →
Family Tree** [S53 @2026-12-12], [S55 @2026-12-12]. Use the inventory to confirm each former
match link after either kind of connection [S53 @2026-12-12].

For a wrong account, tree or Home Person, preserve the link inventory and check who could
see any archived tree. After the tree-link gate clears, use **Disconnect** in the kit's
**Family Tree** settings. Disconnecting returns the kit to its archived
FamilyTreeDNA tree if it had one. The MyHeritage account and tree persist after disconnection
[S53 @2026-12-12], [S55 @2026-12-12]. Clear the account-linkage gate for the correct destination
before reconnecting, then verify the Home Person and rebuild links from the inventory.

When checking for a DNA match across FamilyTreeDNA and MyHeritage, verify that both testers
have usable results in each service's own DNA database even when their trees are connected
[S194 @2026-12-12], [S80 @2026-12-12], [S195 @2026-12-12]. On MyHeritage, look for results
from its own test or an eligible past upload [S195 @2026-12-12]. MyHeritage has closed
new DNA uploads [S196 @2026-12-12].

For multiple authorized kits, repeat the connection from each kit's FamilyTreeDNA account and
sign in to the same MyHeritage account. Choose the intended tree for each kit. Several kits can
use the same tree, or separate trees can sit under the same account. Record the kit-to-tree
mapping before restoring links [S52 @2026-11-21], [S53 @2026-11-21].

**Privacy gate:** <!-- privacy-gate: upload --> Adding the missing branch sends the profiles
and relationships of the match and any intervening relatives to MyHeritage. Answer the privacy
gate in `SKILL.md` for those people and the connected tree's audience before entering their data.

If the match's branch is missing from the connected tree, trace the documented descent from the
shared ancestor to the match. After the branch gate clears, add missing relatives from the
shared ancestor down using **+** on the relevant MyHeritage profile cards
[S278 @2026-12-12], [S279 @2026-12-12]. If a parent-child link is unresolved, keep that part
of the branch in private notes and leave the match unlinked. Use the match-link step below once
the tree contains the verified path and the link gate clears.

To link a match: **Link on Family Tree** beside it, then search the person's name as written in
MyHeritage, including prefixes and the maiden surname. [S4, H3] Candidates return with relationship
to the kit, full name and birth/death years; choose by the documented path recorded beforehand, not the first
name hit.

Read **Linked Relationship** against the kit's designated **Home Person**. If the displayed
relationship or side is unexpected, verify the Home Person and trace the path from the linked
profile in the connected tree. Record the **Predicted Relationship Range** separately as the
shared-DNA estimate [S55 @2026-12-12], [H4 @2026-12-12].

**Artifact:** link ledger — match handle, tree person, relationship, side, documentary basis, date,
status (`linked`, `suggested-unconfirmed`, `not in tree`, `deliberately changed`). **Stop when**
every inventoried person is linked again, absent from the new tree, or deliberately changed with
a recorded corrected path/removal reason. There must be zero `suggested-unconfirmed` rows at
completion; those rows are work still to do.

**Synthetic link-ledger example:** match `M1`, tree person `P1`, relationship `maternal second
cousin`, side `maternal`, documentary basis `synthetic record set D1`, date `2026-10-03`, status
`suggested-unconfirmed`. Leave it in that state until its FTDNA link is confirmed.

After a completed transfer, check MyHeritage email notifications for **Smart Matches** to other trees
and **Record Matches** to historical records [S52 @2026-11-21]. If no email arrives, open
**Discoveries** → **Matches by people** and filter to the transferred tree [S56 @2026-11-21].
Track these suggestions as research leads separate from the FamilyTreeDNA match links.

#### Inspect a project member's connected tree and its access

In authorized GAP access, open **Reports → Member Reports → Member Information** and select
the **Family Tree** icon on the member's row [S223 @2026-12-12], [S224 @2026-12-12]. Check
what the linked provider shows to the signed-in viewer. If a MyHeritage tree requires site
membership, record that requirement and the viewer's access separately from the GAP permission
[S55 @2026-12-12], [S224 @2026-12-12].

If a match or administrator cannot view a connected tree, have the MyHeritage site owner open
their name menu and select **My Privacy → Access** for the relevant family site. Check whether
guests can see limited tree information and whether the intended viewer is signed in as a
site member. Keep the existing audience while diagnosing the failure [S228 @2026-12-12],
[S55 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: link, upload --> Delegating the connection gives the named project administrator
authority to connect the tester's kit [S225 @2026-12-12]. Answer the privacy gate in `SKILL.md`
for the delegation. Apply the account-linkage and transfer gate above for the tester's account
details and any tree data about the tester and relatives that the administrator will send to
MyHeritage. Verify the approved account, tree and audience.

When the kit holder wants an administrator to handle the connection, open **Account Settings →
Project Preferences** and use the pencil beside the project to find that administrator's row.
After the delegation gate clears, have the kit holder enable **Allow MyHeritage Connection**
for the chosen administrator and save with **Accept Project Preferences** [S225 @2026-12-12],
[S55 @2026-12-12]. Have the administrator connect the kit to the approved MyHeritage account
and tree after the account-linkage gate clears [S232 @2026-12-12]. If the choice is transfer,
clear the upload gate before the administrator sends the archived tree.

**Privacy gate:** <!-- privacy-gate: contact, link --> A site invitation sends the recipient's name
and email to MyHeritage and discloses the family site's invitation to the recipient
[S231 @2026-12-12], [S229 @2026-12-12]. Membership can expose the site's trees and visible
profiles, relationships and photos to that person [S226 @2026-12-12], [S231 @2026-12-12].
A manager grant also gives broader control, including tree downloads [S227 @2026-12-12].
Answer the privacy gate in `SKILL.md` for the invite or role change before acting.

For authorized editing help, inspect **Family Tree → Manage trees → Edit tree settings →
Permissions** in MyHeritage [S226 @2026-12-12]. After the invitation gate clears, invite the
administrator as a **Site Member** [S229 @2026-12-12]. Use that role for editing if the tree
settings permit it [S226 @2026-12-12]. If editing is restricted to Site Managers and the
broader grant is approved, promote the invited member to **Site Manager** [S227 @2026-12-12],
[S230 @2026-12-12]. Check membership and editing permissions on MyHeritage, even when the
administrator already has access through GAP [S224 @2026-12-12].

When the administrator controls the destination site, clear the invitation gate and have the
administrator invite the kit holder as a **Site Member**. Verify that the kit holder can open
the connected tree from their own MyHeritage sign-in [S229 @2026-12-12], [S55 @2026-12-12].

### 4. Anchor Family Matching with side-specific relatives

Family Matching requires a Family Finder result, matches, a connected MyHeritage tree for new
links, the tester set as Home Person in the FamilyTreeDNA Family Tree Settings before linking, and
at least one linked maternal or paternal match. Any linked match related through only one parent
can phase other matches, however close or distant. To assign a match, FTDNA detects a shared
phased DNA block between the tester, match and linked relative: the block is carried by the same
alleles and meets the special Family Matching threshold. The linked relative's tree position
supplies the parental side. ICW is not used for bucketing. [H4 @2026-11-12], [S5 @2026-11-12]

For a branch screen in **Family Finder Matches**, open the common-matches control on a known
relative's row and choose **In Common With**. In the Chromosome Browser the same choice is in
the relative's three-dot menu [S86 @2026-12-11], [H7 @2026-12-11], [S76 @2026-12-11]. Use the
returned group to prioritize that relative's branch. An intersection with a tested mother makes
the maternal side a candidate. Check the same interval before assigning its side, and keep a
possible paternal path open [S87 @2026-12-11], [S76 @2026-12-11].

If both tested parents are on the focal kit's Family Finder list, open **In Common With** on
one parent's row and check for the other parent. Clear other filters first. Record whether
Family Finder displays a match between them and keep shared ancestry open if the second
parent is absent [S271 @2026-12-12], [H7 @2026-12-12].

To screen matches outside a known relative's shared-match list, open the common-matches
control on that relative's row and choose **Not In Common With**. In the Chromosome Browser,
choose the same option from the relative's three-dot menu [S155 @2026-12-11],
[H7 @2026-12-11], [S76 @2026-12-11]. Record the reference match, filter and roster scope.
Keep the parental side unresolved for a match returned only by this screen.

When a tested mother has a Family Finder kit you are authorized to inspect, work her full
**Family Finder Matches** list for the maternal question. Her list can include relatives who
share DNA she did not transmit to the focal tester. Keep matches found only in her kit on the
maternal worklist with her kit as the source, without counting them as matches to the focal
tester [S87 @2026-12-11], [S61 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: link, export --> Each anchor link puts a relative's DNA result on the tree, and each re-export saves living matches' data. Apply the
workflow 3 checkpoint (the privacy gate in `SKILL.md`) to every anchor before linking or relinking, including that
relative's own permission; keep each re-exported file on the user's device and delete it when the question is answered.

Link documented relatives who identify one side first: parents and grandparents, then aunts,
uncles and cousins. Children and full siblings share both sides and cannot split them. [S5] An
anchor linked under the wrong parent supplies the wrong side to phasing. The shared-cM relationship check does
not validate a relative's tree position: trace each anchor's path to the kit holder's mother or
father.

If a match's pedigree leaves the shared ancestor unresolved, sketch its documented branch in
private notes. Mark the proposed join at its candidate generation, for example
`Unknown great-great-grandparent` [S147 @2026-12-11]. Use only documented placements as
Family Matching anchors. A tentative placement can send the match and others who share a
qualifying block to the wrong parental bucket [H4 @2026-12-11].

For an anchor on a specific ancestral line in an isolated or endogamous population, check for
other shared lines, including ones through the same parent. Prefer a candidate with a single
documented shared line and no other identified path [S64], [S41].

Capture maternal, paternal, both and unassigned counts before each anchor link. After linking,
check that the anchor's Matches row shows the expected **Linked Relationship**, then re-export
the match list. Record the link-change time separately from the export time and save the bucket
counts shown in that dated export. [H3, H4]

Compare the dated counts and known-side paths. If counts are unchanged, check H4's conditions:
the correct person linked at the correct tree position, an anchor related to the tester through only one
parent, and processing finished after the link [H4 @2026-11-12]. If a bucket conflicts with a documented path,
check the tree positions of the linked kits on the reported side and look for an additional path
through that parent. Correct or remove a misplaced link and re-export. With anchor identities and
tree positions verified, the bucket means FTDNA found a qualifying phased block shared with a
linked relative on that side. A documented relationship through the other parent does not refute
that assignment. Record both and test the additional descent path using `ai-for-dna-research.md`.
Preserve the provider's assignments exactly, including unassigned rows, in each snapshot.

When comparing existing direct and transferred Family Finder results for the same tester,
use dated, unfiltered rosters with the same qualifying anchors linked and Family Matching
processing complete. For each kit, count all matches and tally maternal-only, paternal-only,
both and unassigned rows separately. Check whether the unassigned count accounts for most of
the gap in the totals. Similar bucket counts leave the identity of the matches in each bucket
open [S193 @2026-12-12], [H4 @2026-12-12], [H7 @2026-12-12].

Before a separately authorized Genetic Affairs AutoTree analysis that includes AutoCluster,
check that the intended parental buckets appear in the kit's **Family Finder Matches**. If
the needed assignments are missing, use the documented-anchor and processing checks above
[H4 @2026-12-11]. Read **P** and **M** on the resulting AutoCluster chart as the paternal
and maternal labels imported from Family Matching. Keep them with the kit and run date
[S147 @2026-12-11], [S148 @2026-12-11].

Read **Both** as Family Matching assigning the match to both parental sides [H4 @2026-12-11].
Check whether the match is the tester's descendant, a full sibling or that sibling's descendant,
or has separate ancestral paths through each parent, including through a shared endogamous
population. Keep the specific paths unresolved until documented [S64 @2026-12-11].

Before interpreting the **Both** share, check the dated link inventory for a qualifying
relative on each side. With only one side linked, even a full sibling or child can appear only
in that side's bucket. Mark the **Both** share `insufficient anchor coverage` if either side
lacks an anchor [H4 @2026-12-11], [S68 @2026-12-11].

When comparing the **Both** share across kits with both parents linked, divide the **Both** count
by the unfiltered total from the same snapshot. Check how many **Both** entries are explained by
close relatives or documented pedigree collapse before using the share as a lead to endogamy in
the same population on both sides. A low share leaves endogamy through one parent open [S68].

When paternal and maternal bucket counts differ, compare which branches have documented
descendants tested in Family Finder's database and which are represented among the linked
relatives. Record the count difference with its cause unresolved if participation or anchor
coverage is unknown [S64 @2026-12-11], [S41 @2026-12-11].

When a Family Finder tester has Ashkenazi ancestry, allow for background sharing when
interpreting a large match roster [S168], [S169]. Use the total to describe the dated
roster. Judge coverage of a recent branch by the matches with documented paths through
that branch.

To work one grandparent's line, do not filter to that parent's bucket. A match is bucketed only
when it shares a segment with a linked relative on that side, and some matches stay unassigned
even with close relatives linked [S41 @2026-11-12]. If neither that parent nor any relative from that
grandparent's line is linked, many of the line's matches sit in the unassigned rows. Work that
side's bucket and the unassigned matches together, and set aside only the opposite side's bucket
[S42 @2026-11-12]. Keep any match from that bucket that also has a documented or plausible path through the
target grandparent: a match related through both parents sits in one side's bucket when only that
side has a qualifying linked relative [S41 @2026-11-12].

Keep both parental sides open for an unassigned match. The Family Matching overlap threshold
is higher than the threshold to appear on the match list. A match can stay unassigned even
with close anchors [S41 @2026-12-11], [H4 @2026-12-11]. Use the interval comparisons below
to assess chance sharing.

When testing an unassigned match against a branch, compare its intervals separately with those of
each documented relative from that branch for whom you have usable segment data. Keep the branch
open when one relative's comparison yields no shared interval [S61]. Check the direct pair in
[workflow 6](#6-record-a-family-finder-matrix-comparison) before treating an overlap as
triangulated. In one June 2023 Family Finder account, two known relatives from the same branch
shared different DNA with the tester [S57].

**Artifact:** before-link and later dated exports, bucket counts and a `links_as_of` note.
**Stop when** each new anchor is confirmed on its match row, checked against H4's one-parent,
tree-position and processing conditions, and included in a post-link export. Record
unavailable anchors separately. Compare that export with the baseline and send any remaining
side/path conflicts to `ai-for-dna-research.md` with the two exports and the link ledger.

### 5. Record a Group Time Tree view and its display scope

#### Review the kit's Y-DNA matches

In the authorized kit, open **Y-DNA Results & Tools → Y-DNA Matches** for STR panels. For a
Big Y kit, also open its separate **Big Y → Matching** view for the SNP-based roster
[S26 @2026-12-11], [S106 @2026-12-11], [S108 @2026-12-11]. In the STR view, check each
offered level, including Y-12 if available. The list opens at the highest level tested.
A lower level can show a tester who never tested at the higher level. Record the panel
with each observation and use lower-panel-only hits as leads [S26 @2026-12-11],
[S107 @2026-12-11].

For a Y-37 kit that needs a finer STR comparison, check **Add-Ons & Upgrades** for a
**Y-111** offer [S123 @2026-12-12]. Once an authorized Y-111 upgrade posts, review the
names displayed on the **Y-111** match panel for the target surname. Record a same-surname
hit with its panel as a lead for checking the paternal pedigree
[S286 @2026-12-12], [S111 @2026-12-12].

Record **Markers Tested** as the match's own STR test coverage and the selected tab as the
panel on which the pair matches. A Big Y test can appear on a lower STR tab. Keep the
tab's **Genetic Distance** with that panel [S138 @2026-12-11], [S111 @2026-12-11],
[S107 @2026-12-11].

For a report of the original Big Y upgrade, take its STR coverage from the prerequisite
Y-STR panel. The original upgrade added no STRs. Verify any later STR result separately
in the kit's test history [S263], [S264].

When comparing Big Y-500 with Big Y-700, record the version and compare the markers
actually called in both results. Big Y-500 added a supplementary panel to Y-111
[S263 @2026-12-12], with an original minimum of 389 additional calls [S264 @2026-12-12].
Big Y-700 includes at least 589 additional STRs beyond Y-111, with matching limited to
the first 111 [S265 @2026-12-12]. Treat the reported 50% increase in Big Y-700 SNP
coverage as an average and check the call at each SNP the comparison needs [S166 @2026-12-12].

If a documented line's Big Y label stops upstream of the expected branch, check whether the
kit still has Big Y-500 results. Inspect the defining SNP's call in the authorized result
before questioning the pedigree. An untested site or a no-call leaves the placement open.
A reliable ancestral call is evidence to compare with the paternal path [S276 @2026-12-12],
[S166 @2026-12-12].

For a Y-STR match with a proposed common paternal ancestor, open **Time Predictor** (the
calendar icon) on the match row and select the highlighted estimate for that pair. Record
the panel, genetic distance, time range and confidence level. Compare the candidate's
documented birth date with the range. If it fits, keep the candidate open and verify both
paternal pedigrees [S187 @2026-12-11], [S188 @2026-12-11], [S189 @2026-12-11].

In the TiP report, select a genetic-distance cell in the column for the shared marker level
to inspect that distance's probability graph. Use the bottom-row option in the same column
to compare all displayed distances together. For the actual pair, record the report's
highlighted cell [S262 @2026-12-12], [S188 @2026-12-12].

On the selected STR tab, use **Filter → Genetic Distance** for a specific distance,
**Groups** for shared project membership, or **Test Taken** for test coverage. Record
the active filters and rerun without them before treating a missing row as a miss for
the whole panel [S138 @2026-12-11], [S111 @2026-12-11].

When reopening a case with an initially empty Y-37 panel, recheck that same panel in the
authorized kit. Keep the earlier empty result tied to its observation date
[S249 @2026-12-12], [S250 @2026-12-12]. If rows now appear, use **Sort by → Most Recent
Matches** and check **Match Date** to record additions [S250 @2026-12-12]. If it is still
empty, record the new check date.

To find a pedigree you can inspect, use **Family Tree Types → Public Trees**, then try
opening the shared tree. The filter can include trees shared only with matches and trees
linked from MyHeritage or WikiTree. **Private Trees** and **Empty Trees** represent
different states. If a returned tree cannot be opened, record it as unavailable to this
kit [S138 @2026-12-11], [S111 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A living match's name or a living
tester's haplogroup used as a query goes to FamilyTreeDNA. Answer the privacy gate in
`SKILL.md` before sending the term. Prefer a historical ancestor's country when it answers
the question.

After clearing the gate where it applies, set the Y-DNA Matches search criterion to
**Name**, **Y-DNA Haplogroup** or
**Paternal Country of Origin** to match the clue. Use **Exact Search** for a haplogroup
only when the specified branch label is the whole question. Leave it off when more or
less refined labels matter. A country search requires the exact country
[S138 @2026-12-11], [S111 @2026-12-11].

When a Big Y branch needs a tester from a different documented paternal line, follow its
parents in the authorized kit's **Discover → Ancestral Path** to choose upstream labels
[S22 @2026-12-11], [S171 @2026-12-11]. After the query gate clears where it applies, search each upstream label
under **Y-DNA Haplogroup** in both **Y-DNA Matches** and **Family Finder Matches**
[S22 @2026-12-11], [S111 @2026-12-11], [H7 @2026-12-11]. Record the list, reported branch
and known test for each candidate. Check the documented father-to-son path before adding
a candidate to the private tester worklist.

Read the flag and **Paternal Country of Origin** on a Y-DNA match row as the match's
reported country where their earliest known direct paternal ancestor was born or lived.
Keep the tester's own location and any documented ancestral locality in separate fields
[S138 @2026-12-11], [S111 @2026-12-11].

On **Y-DNA Matches**, use **Paternal Country of Origin**, the reported paternal
**Earliest Known Ancestor**, and any shared tree to look for families in the same locality
at the relevant time. Keep different-surname matches in the screen. A surname can change
without changing the Y line. Record where the pedigrees place the families and leave
the connection open until documented [S26 @2026-12-11], [S111 @2026-12-11].

If the records for your earliest documented paternal ancestor leave his parents unresolved,
open the **Family Tree** from a Y-DNA match on another branch [S111 @2026-12-12]. Look for
candidate parents in that branch's pedigree and use their names, places and dates to
choose records that could test the proposed connection [S269 @2026-12-12]. Keep the
parentage unresolved until the evidence connects your ancestor to them.

For the focal kit's own marker values, open **Results & Tools → Y-DNA → Y-STR Results**
[S26 @2026-12-11], [S109 @2026-12-11]. For a match's values, check the relevant project's
Y-DNA results for a row the project and member have made visible. Record the displayed
subgroup and reported ancestor with the values. If you have only the match-list distance
or the project row is unavailable, leave the match's marker values unknown [S26 @2026-12-11],
[S110 @2026-12-11].

#### Find and join relevant projects

Find projects by the historical paternal surname and its variants, or by the question's
locality or public haplogroup label. From a signed-in kit use **Group Projects → Join a Project** to
review the project's stated scope, required test and access terms [S104 @2026-12-11],
[S105 @2026-12-11], [S114 @2026-12-11].

When several Big Y matches share a surname absent from the tester's documented paternal line,
use the historical surname to select a candidate surname project [S207], [S208]. Check the
relevant Y-DNA subgroup for paternal pedigrees to compare. Keep descent from a named ancestor
open until the father-to-son links are documented.

If a lineage society covers the historical family, check its website or journal for a
surname-project lead. Check that the corresponding FamilyTreeDNA project's published
results cover the line before using its roster [S162], [S163], [S164].

In the signed-out **Group Projects** directory, also try a historical population or region term.
Administrators can add those terms to their project profiles. Read each returned project's stated
scope and check which ancestor or haplogroup groups it displays before using a directory hit
as a lead for the line [S29 @2026-12-11], [S126 @2026-12-11].

An administrator can add a historical surname as a directory search term. Read a hit as a
lead to check against the project description and results. For an mtDNA line whose surnames
change across generations, start with a geographic or heritage project that covers the
documented line and displays mtDNA results [S129 @2026-12-11], [S126 @2026-12-11],
[S105 @2026-12-11].

When an mtDNA result is the starting point, compare its branch locally with the published
scope of candidate **mtDNA Haplogroup Projects**. Choose a project that covers the reported
branch or a broader clade that includes it, and check its admission rules
[S292 @2026-12-12], [S105 @2026-12-12]. Use any connections as leads for maternal pedigree checks.

**Privacy gate:** <!-- privacy-gate: contact --> A private project application sends the applicant's
name, contact details, the supplied kit holder's kit number and the project proposal to
FamilyTreeDNA. A surname project application can disclose the same fields. Answer the privacy
gate in `SKILL.md` before submitting either application. Keep relatives' genetic results and
unnecessary identities out of the proposal.

When relatives want to keep their individual kit accounts while granting a family researcher
project access, submit a private family Group Project application after clearing the application
gate. If approved, use your own **GAP** sign-in and the membership and access steps below.
Each kit keeps its individual account [S134 @2026-12-11], [S136 @2026-12-11],
[S137 @2026-12-11], [S105 @2026-12-11].

If Y-DNA matches point to a surname, check for projects with overlapping research goals before
starting one [S137 @2026-12-12], [S211 @2026-12-12]. If none overlaps, define the proposed project
by the historical surname, spelling variants and area of study [S210 @2026-12-12],
[S211 @2026-12-12]. After clearing the application gate, submit the surname project proposal
for FamilyTreeDNA review [S137 @2026-12-12], [S211 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: link --> Project membership exposes the kit holder's
profile and genetic results to Group Project administrators and can show project-profile
fields to members or the public. Answer the privacy gate in `SKILL.md` before joining.

Once the project-membership gate clears, join the eligible project with the intended kit
when the comparison requires membership. Record the project's scope and the administrator
access and profile-sharing settings. Use the accessible result rows for the comparison
[S104 @2026-12-11], [S105 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: contact --> A haplogroup project inquiry discloses
the sender's identity and any approved details about the tester's Y branch and paternal-line
question to the project administrator. Answer the privacy gate in `SKILL.md` first and stage
the request through [DNA match outreach staging](dna-match-outreach-staging.md). Keep match
identities and raw results private.

If the inspected Y-DNA match panels are empty and the kit has an assigned haplogroup,
check for an eligible project that covers the branch. Use the membership gate above if
joining. After the contact gate clears, ask the haplogroup project administrator which
paternal-line comparisons to pursue. Use the project's listed contact route and treat any
cousin leads as candidates pending pedigree checks [S260 @2026-12-12], [S105 @2026-12-12],
[S145 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: contact --> A project invitation sends the researcher's
identity and a question about the recipient's own paternal or maternal line to that person. A
recruitment invitation can also disclose that the researcher is asking them to take a Y-DNA test.
Answer the privacy gate in `SKILL.md` and stage the request through
[DNA match outreach staging](dna-match-outreach-staging.md).

If a tester wants to keep managing their kit, send the tester a private invitation to the
family project after the contact gate clears. If they agree and the project-membership gate
above clears, have the tester join from their own kit. The tester chooses the administrator's
access in **Project Preferences**. Inspect only the results covered by that grant
[S29 @2026-12-11], [S105 @2026-12-11], [H8 @2026-12-11].

For an approved surname project, choose prospective testers whose documented father-to-son
lines could distinguish the branches under study. After clearing the invitation gate, privately
invite candidates to take part in Y-DNA testing through the surname project
[S210 @2026-12-12], [S212 @2026-12-12].

#### Record the public project view

Use this workflow for a project's public Y-DNA Group Time Tree. It does not require the
Family Finder exports above. A public project view contains selected participating Big Y
lineages; it is shaped by subgroup selection and publication settings. [S6–S8]

1. Open the project's public website and its **DNA Results → Group Time Tree** entry, or find
   the project through Discover's **Group Project** search. Select the relevant subgroup(s)
   before reading the tree. Record the project URL, retrieval time and selected subgroup names.
   A broad selection can combine distant branches and compress the recent part of the
   timeline; narrow the selection to the documented project question. [S6, S8]
2. Save the visible view and record the displayed branch label, time estimate and interval
   exactly as shown, together with the selected display options. Distinguish a branch estimate
   from a named historical person's dates. A dashed connection can represent collapsed
   intermediate branches in this selected view. It does not show that those branches or their
   SNPs are absent from the underlying tree. [S6, S8]
3. If the view is blank or a known participant's details are missing, diagnose the display in
   order: selected subgroup, presence of participating Big Y results, public project results
   settings, member sharing and update timing. A padlock can hide a member's name or earliest
   known ancestor. Record `details withheld` rather than inventing the missing identity or
   classifying that kit as absent. Save the retrieval date and recheck date; the 2023 instructions
   describe periodic updates, not an immediate reflection of every change. [S6, S7]

If the exact project name is unknown, search Discover's **Group Project** selector with a
historical surname or a keyword from the project's description. Check the returned project's
scope before opening its tree [S6 @2026-12-12], [S201 @2026-12-12].

If you need every displayed subgroup in a small project, clear the subgroup search and
choose **Select all search results** if offered. For a large project, search or scroll the list and select
subgroups in batches. Record the selection for each view [S6 @2026-12-12], [S201 @2026-12-12].

If a subgroup is missing from the selector, check whether it contains any completed Big Y
results. A subgroup with only STR results can still appear in the project's marker tables
[S6 @2026-12-12], [S117 @2026-12-12].

After each subgroup change, record the displayed common ancestral haplogroup and the selected
subgroups together. The tree resets its scope to the shared branch and relevant descendants
of the selection [S6 @2026-12-12].

When comparing representation under a shared node, tally the visible project-member rows by
descendant haplogroup in the selected Group Time Tree view. Keep each branch count beside the
shared ancestral haplogroup and its displayed age estimate. Scope the tally to the displayed
members of the selected subgroups [S222 @2026-12-12], [S6 @2026-12-12].

Use the haplogroup icons to move the Group Time Tree to an earlier or later branch. If a dense
view obscures the rows, use the height or spacing control or open full screen where available
before transcribing the view [S6 @2026-12-12], [S94 @2026-12-12].

If a padlocked row still shows **Paternal Country**, record it as the reported origin for that
line and mark the surname and ancestor fields `details withheld` [S6 @2026-12-12].

When a new Big Y result or a confirmed subgroup, sharing or ancestor edit is missing, record
`update pending` and recheck after the next refresh, usually weekly. If the change is still missing,
check again after the following refresh before treating it as an unresolved display exception
[S6 @2026-12-12], [S39 @2026-12-12], [S201 @2026-12-12].

To interpret **Paternal Ancestor**, record a displayed ancestor as the tester's reported
earliest known direct paternal ancestor. The project can show the member's surname in
that column as well as, or in place of, the ancestor. If the ancestor is missing, check
the administrator's **Display Name** setting when authorized. Distinguish an omitted
field or a withheld profile from an unreported ancestor [S8 @2026-12-11],
[S6 @2026-12-11], [S110 @2026-12-11].

For a Group Time Tree branch date, hover over the SNP icon to read the estimated mean
TMRCA. Check **Display Options** for **Confidence Bars** and record the interval when
shown [S288 @2026-12-12], [S289 @2026-12-12].

When two documented paternal pedigrees meet below a Group Time Tree node, compare the
node's estimated TMRCA with the birth year of their documented common ancestor. Keep the
**Paternal Ancestor** labels separate, even when they name an older ancestor
[S288 @2026-12-12], [S6 @2026-12-12]. For an unresolved branch, if several downstream
testers name the same person and his birth year fits the estimate, prioritize him for pedigree checks.
Leave the SNP's attribution open until documented descent and informative SNP calls
support it [S288 @2026-12-12], [S289 @2026-12-12].

Before using a Group Time Tree ancestor's birth year to align the pedigree with the SNP
tree, compare the entered year with the supplied pedigree and dates of the adjoining
generations. Check for an entry error even when the displayed year falls inside the branch's
estimated range. Keep the entered year and any substantiated correction separately
[S276 @2026-12-12], [S103 @2026-12-12].

For project branch comparisons, read the colored dot on the location flag as the
administrator's subgroup color. Trace the Big Y branches even within a single subgroup.
Scope each cluster or shared-ancestor estimate to the displayed testers and leave other
surname bearers unplaced by this comparison [S8 @2026-12-11], [S6 @2026-12-11].

For an archaeological or notable-person question about a selected project branch, use
**Display Options** to turn on **Ancient Connections** or **Notable Connections** as
appropriate. Record which overlay was shown when you read the branch
[S8 @2026-12-11], [S6 @2026-12-11].

If a reported paternal-line tester is missing from the Group Time Tree, check the project's
separate public **Y-DNA Results Overview** for STR results when available. Record the STR test
level and any matching markers separately from Big Y branch placement. An STR-only row can be
present in those results without a Group Time Tree placement [S62 @2026-12-11],
[S63 @2026-12-11], [S6 @2026-12-11].

When you need marker detail for a selected Group Time Tree subgroup, open the same subgroup
in the project's **Y-DNA Results Overview** or its classic or colorized chart. Check each
row's test level before comparing values. The marker report can include members outside the
Group Time Tree's Big Y selection [S6 @2026-12-12], [S117 @2026-12-12], [S201 @2026-12-12].

On the public **Y-DNA Classic Chart**, compare an already known kit number locally with
**Kit Number** in the loaded rows. Use **Row Number**, when shown, to locate the entry in
that view [S239 @2026-12-12], [S240 @2026-12-12], [S110 @2026-12-12]. Read **Name**, when
shown, as the member's displayed surname [S239 @2026-12-12], [S110 @2026-12-12]. Read
**Paternal Ancestor Name** and **Country** as the member's reported earliest direct paternal
ancestor and that ancestor's reported country of origin [S117 @2026-12-12]. Keep the displayed
**Haplogroup** and any numeric STR values with their column labels [S240 @2026-12-12].

When starting from a documented paternal line without a known kit number, open **DNA
Results → Classic Chart** if offered [S247 @2026-12-12], [S248 @2026-12-12]. In the loaded
rows, compare **Paternal Ancestor Name** with the documented paternal line. Record the
candidate row's subgroup and read **Haplogroup** by its column heading [S247 @2026-12-12],
[S240 @2026-12-12]. Leave the row-to-line link unresolved if the name is the only evidence.

If the named subgroups omit a candidate paternal line, check **Ungrouped** in the public
**Y-DNA Results Overview**, if shown [S291 @2026-12-12], [S127 @2026-12-12]. Keep any row-to-line
assignment provisional until the tester's father-to-son path is documented.

If an expected kit is missing from the public Y-DNA results, record `not publicly listed`.
Check the report's visibility and the member's sharing choice through authorized access
[S110 @2026-12-12], [H8 @2026-12-12]. A member can withhold results from public display
[S239 @2026-12-12], [S241 @2026-12-12]. Leave project membership and match status unresolved
from this search.

If neither public project view shows the tester, check the authorized kit's Y-DNA match
lists without a project filter. A match can appear there without joining the project.
Record the report and matching level that show the tester [S29 @2026-12-11],
[S105 @2026-12-11], [S6 @2026-12-11].

On the public **Y-DNA Results Overview**, read the **Haplogroup** column's green labels
as SNP-confirmed and red labels as STR predictions. In a report with a **Test** column,
check which assay supplied the displayed label. A green label alone does not establish
Big Y testing [S29 @2026-12-11], [S127 @2026-12-11], [S117 @2026-12-11].

Read the project row's **Earliest Known Ancestor** as the tester's reported endpoint for
that line. If your target is absent or the endpoint is different, inspect the match's
shared tree for the target in an intermediate generation [S29 @2026-12-11],
[S105 @2026-12-11], [H7 @2026-12-11]. Record a name miss against the project and rows
searched. Continue in the relevant match lists because testers can match without joining
the project or supplying an ancestor name [S29 @2026-12-11], [S105 @2026-12-11].

For a French or Acadian paternal surname question, open the public **Y-DNA Results Overview**
for the French Heritage DNA Project or the Acadian and Amerindian Ancestry DNA Project. Compare
the relevant subgroup heading with the rows' **Paternal Ancestor Name** and **Name** fields
[S198 @2026-12-12], [S63 @2026-12-12]. Add historical French spellings, Anglicized forms and
unexpected surnames to the local record-search worklist as leads [S197 @2026-12-12]. Leave
surname equivalence and shared descent open when the subgroup is the only link.

For a French direct maternal line, look for tested descendants through documented emigrant
branches as well as branches that stayed in France. Check **France mtDNA**, which covers direct
maternal lines from France and French-descended communities such as those in Canada and Louisiana
[S243 @2026-12-12], [S244 @2026-12-12]. Open its public **mtDNA Test Results for Members**
while signed out before considering project membership. Use **Maternal Ancestor Name** to find
candidate lines and verify the mother-to-mother descent before using a row as a reference
[S245 @2026-12-12].

If Family Finder lists a dedicated Y-STR test beneath a match's name, check the relevant
surname project's visible Y-DNA results for that tester's reported earliest paternal
ancestor [S28 @2026-12-11], [H7 @2026-12-11], [S110 @2026-12-11]. For a Family Finder-only
assignment, check the project's **Y-DNA SNP** display where available. The autosomal
test supplies no STR values. In an authorized administrator view, check whether
**Show non-STR members** is available and record the assay that supplied the displayed
haplogroup. Keep a missing project row unresolved [S28 @2026-12-11], [S110 @2026-12-11],
[S117 @2026-12-11], [S121 @2026-12-11].

Record the administrator-assigned subgroup and the displayed Big Y branch separately. When the
grouping follows submitted pedigrees, record those paths as reported. Compare the Big Y placements
with the proposed lines and verify the pedigrees independently [S62 @2026-12-11],
[S6 @2026-12-11].

In a regional project, verify the documented father-to-son path to a named ancestor in the
region before using a member's line as a geographic reference. If project membership is the
only connection to the region, mark the paternal origin `unverified` [S25], [S105].

To build a Y-STR reference for a proposed ancestor, compare project results from documented
father-to-son lines through different sons. Check which marker values actually support the
reference, even when the contributing testers took Y-111 [S162], [S163], [S164], [S165].
Record the supporting lines and mark ambiguous ancestral values unresolved. Compare the focal
kit on the same supported markers. Use agreement as a lead to check the focal kit's
documented father-to-son path to the proposed ancestor.

When the public Y-DNA results group descendants by sons of the proposed ancestor, tally the
visible **Big Y-700** entries for the relevant subgroup using the reported assay. For a subgroup
with only STR results visible, flag potentially informative kits for the
[tester worklist](ydna-mtdna-interpretation.md#inventory-lineage-and-test-coverage-before-choosing-another-tester).
Keep the tally scoped to the displayed rows [S129 @2026-12-11], [S63 @2026-12-11].

After project members receive Big Y-700 results, compare dated Group Time Tree views with
the same parent branch and subgroup selection [S6 @2026-12-11], [S162 @2026-12-11],
[S166 @2026-12-11]. Tally distinct displayed descendant branches. Tally provisional splits
separately when shared SNP calls support a split that still lacks a published placement.
Leave isolated private variants out of the branch totals [S166 @2026-12-11], [S167 @2026-12-11].

When a newly posted Big Y result appears to share a private variant with an earlier kit,
leave the split provisional and recheck the published branch after FamilyTreeDNA's regular
analysis. The provider screens batches for variants that could justify a change. Skip
requesting a routine per-kit review and leave the timing and outcome open
[S182 @2026-12-11], [S166 @2026-12-11].

For a project with Big Y and STR-only results, put the testers in one local table grouped
by their documented father-to-son branches. Give an unplaced line its own group. Keep
each kit's test level and any available calls for the branch-defining SNP beside its
pedigree. Distinguish an untested or no-call site from a negative call. If the unplaced
line has the defining SNP, use the genetic placement to narrow the branch to investigate
and leave the missing pedigree links open [S183], [S166].

**Privacy gate:** <!-- privacy-gate: publish --> Public project results expose members' display
names, earliest known ancestors and Y results, and members may be living; answer the privacy gate
in `SKILL.md` before any publication change, and preserve member sharing choices. A public
subgroup assignment can also show how a member relates to the project's surname line.
The selected report can show members' STR marker values or SNP calls to public visitors.

**Optional administrator branch:** use authorized Group Administrator access to inspect the
project's public-results configuration. Save the previous settings before any change. The
Group Time Tree instructions require public Y-SNP or Y-STR results; use a public report only
within the project's agreed publication scope. Arrange the relevant Big Y kits into useful
subgroups and verify the entered display names and earliest known ancestors. Those ancestor
fields are maintained in the account; the administrator guide does not derive them from an
uploaded tree. Preserve member sharing choices. [S6, S7]

The 2023 S6 instructions locate report-publication options at GAP → **Public Website**,
per-member Y-DNA result display at **Public Results Display Settings**, and subgroup assignment
at **Member Subgrouping**. Start from these entries and record the screen names and controls
actually offered before any change. [S6]

In authorized GAP access, look under **Reports → Genetic Reports** for **Group Time Tree**.
Open it there if listed, or use the project's public link if available
[S6 @2026-12-12], [S117 @2026-12-12].

For a completed Big Y tester missing from the selected subgroup, inspect the member's Y-DNA
visibility in GAP under **Public Results Display Settings**. Record a hidden result separately
from a visible result with a padlocked profile [S6 @2026-12-12], [S7 @2026-12-12].

After the publication gate clears, set the approved report to **Public** in GAP under
**Public Website**. **Y-DNA SNP** exposes haplogroups and SNP calls. **Member DNA Test (YDNA)
Results** exposes haplogroups and available Y-STR values. Either public report enables the
public Group Time Tree. Keep both reports nonpublic to keep the tree off public display.
Use **Do Not Display** for each report that must also stay hidden from signed-in project
members [S6 @2026-12-12], [S110 @2026-12-12].

After the publication gate clears, assign separate subgroup colors to distinct paternal
lines in **Member Subgrouping**, even when they share a surname. Base the assignments on
the pedigrees and Y-DNA evidence. If members whose documented connection to the surname
line is autosomal already display their own Y-DNA results, label them as a separate
subgroup so that it can be deselected for a direct paternal comparison
[S8 @2026-12-11], [S7 @2026-12-11], [S6 @2026-12-11], [S186 @2026-12-11].

A member's **Account Settings → Project Preferences → Group Project Profile** sharing choice
controls permission to publish that project profile. Administrator access levels are a separate
setting. Having access to a kit does not by itself authorize its public display. Check the
public tree after an update and record unresolved display exceptions instead of changing a
member's opt-in to make a row appear. [H8]

When using a project Country Map beside the tree, inspect and record the map's own included
population and active filters. Do not carry the tree's subgroup selection over by assumption.
Label a broader project population separately from the selected paternal line; leave an unknown
population unresolved. The [tree preview](https://dna-explained.com/2023/01/13/sneak-preview-introducing-the-familytreedna-group-time-tree/)
and [administrator example](https://dna-explained.com/2023/01/17/project-administrators-how-to-prepare-your-project-for-familytreednas-new-group-time-tree/)
motivate this cross-view check.

If **Country Map** is unavailable, inspect **Display Project Statistics** in the
authorized **Public Website** settings and record its state. Leave the cause of the
missing map unresolved if the only observation is the checkbox state
[S8 @2026-12-11], [S7 @2026-12-11], [S110 @2026-12-11].

If the question needs broader tested-tree context, retain an available broader branch view
beside the selected project view, with its own branch, population and selection. Project
membership, map population and haplotree country counts do not carry over automatically.
The [project-to-broader-tree example](https://dna-explained.com/2023/10/18/y-dna-haplogroup-o-when-and-how-did-it-get-to-the-americas/)
supplies this handoff; modern earliest-ancestor places plus node ages do not establish a
historical ancestor's location, migration or identity.

For a regional origin question, open the same ancestral branch in the regional and broader
haplogroup projects. Compare which descendant branches appear in each before opening the
public Time Tree [S25], [S6].

Give each branch count its report name, branch level, stated population and retrieval date. A tester comparing the public Y tree with Discover found different country counts for the same branch. One view described FTDNA-tested users and the other included academic participants [S13]. In an mtDNA comparison, ancient samples on the H80 Classic Tree and Ancient Connections lists also differed without an established cause [S14]. Retain the separate counts and lists.

For counts of branches or variants across the whole Y-DNA haplotree, cite the fixed April 2025
snapshot for that month [S178 @2026-12-11]. For a month covered by FamilyTreeDNA's growth
tables, record the metric, the month on the table column and your retrieval date
[S179 @2026-12-11].

If a supplied chart comes from FamilyTreeDNA's 2020 Big Y review, identify the figure before
reading its scale. Read the ordinary SNP tree described in the review for branch order.
Use the dated preview for elapsed time because mutations occur at uneven intervals. The
preview measures branch lengths in thousands of years and labels major clades with their
descendant branch counts as of December 31, 2020. The proportions beside a branch average
continental autosomal ancestry for that branch. The preview collapses branches younger
than 5,000 years in the main view and younger than 2,000 years in the separate R view [S180].

Read the review's circular iTOL figure in years. Its selection excludes A00 and includes
only branches older than 5,000 years. Check both figures' display rules before treating
a missing branch as absent from the 2020 tree [S180].

#### Inspect personal Discover views

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A lookup based on a potentially living
tester's result sends that tester's haplogroup to public FamilyTreeDNA Discover. Answer the privacy
gate in `SKILL.md` before entering it. Omit names, kit numbers and variant data from the query.

For a haplogroup report without kit access, choose **Y-DNA** or **mtDNA** in public Discover
and search the reported haplogroup label after clearing the gate where it applies. Use the
reports offered at that branch. When you need kit-specific features, open **Discover Haplogroup
Reports** from the authorized kit's dashboard [S29 @2026-12-11], [S125 @2026-12-11],
[S93 @2026-12-11], [S124 @2026-12-11].

For a Classic Chart row you have tied to the documented paternal line, read a green
**Haplogroup** label as SNP-confirmed and keep the chart's row reference [S247 @2026-12-12],
[S240 @2026-12-12]. After clearing the lookup gate where it applies, search that branch
label in public **Y-DNA Discover** [S247 @2026-12-12], [S93 @2026-12-12]. Open **Haplogroup
Story** or **Ancient Connections** for branch context [S247 @2026-12-12], [S145 @2026-12-12].

For a newly assigned Y haplogroup, check the kit's **Block Tree** or **Haplotree & SNPs**
first and record the dated placement [S182 @2026-12-11], [S118 @2026-12-11]. If Discover
still shows the earlier branch or has no report for the new label, record
`Discover update pending` and recheck after its next refresh. A new haplogroup can take
about a week to appear there. Allow for a separate Discover refresh when checking recent
project membership or subgroup changes [S182 @2026-12-11], [S128 @2026-12-11].

When FamilyTreeDNA adds study samples to the paternal branch under investigation, reopen the
authorized kit's **Haplotree & SNPs**. Compare the current Big Y placement with any dated
earlier placement [S254 @2026-12-12], [S145 @2026-12-12]. Check whether the tester and a study
sample now share a more specific node. Keep the dated kit placements even if the terminal
label stayed the same [S254 @2026-12-12], [S145 @2026-12-12].

In the Y-DNA Discover report, open **Migration Map** and record the displayed branch and
estimated route. Check the dated specimens and find sites represented by nearby
**Ancient Connections** [S170 @2026-12-11], [S85 @2026-12-11]. Compare the sites with any
cluster shown in **Country Frequency** for the same branch, keeping the distribution's
sample scope [S145 @2026-12-11]. Use the map and locality clues to choose places and periods
to investigate. Leave the family's migration route unresolved until records support it.

If a Y-DNA migration route differs between the kit dashboard and Discover, compare
**Y-DNA Results & Tools → Migration Maps → Your Migration Map** with Discover's
**Migration Map**. Record the last haplogroup each view shows and the estimated period
if supplied. Use the actual endpoints to evaluate the difference in coverage
[S187 @2026-12-11], [S190 @2026-12-11], [S85 @2026-12-11].

In Y-DNA Discover, open **Ancestral Path** and follow successive branches back from the
assigned haplogroup. Record the estimate at each step as the date of that branch's most
recent common ancestor, including at the terminal branch. Leave the year when the terminal
SNP first arose unresolved [S170 @2026-12-11], [S171 @2026-12-11].

In Y-DNA Discover's **Haplogroup Story**, record the displayed branch formation estimate
and the estimate for the most recent common ancestor of that branch separately, with the
haplogroup label. Use the latter for the branch's shared-ancestor estimate
[S187 @2026-12-11], [S145 @2026-12-11].

For the uncertainty around a Y-DNA branch's age, open its **Scientific Details** report
where offered. Record the displayed TMRCA and the interval with its confidence level and
the report's branch label. Use the interval to guide the pedigree search and leave the
date of the first defining mutation unresolved [S276 @2026-12-12], [S280 @2026-12-12],
[S185 @2026-12-12].

When reassessing a dated Big Y estimate, use **Haplogroup Story** for the same branch and
compare the estimated birth year of its most recent common ancestor in both reports.
Compare the 95% intervals where both reports give them, and retain each report's date
and any displayed model version [S261 @2026-12-12], [S145 @2026-12-12].

Record whether each Discover report was read in the public view, through a shared page, or signed
in through the tester's own kit. Signed in with a Big Y kit, Discover shows up to 30 Ancient
Connections for the haplogroup, against up to 10 otherwise [S37 @2026-11-12]. Globetrekker and the
Y-DNA Match Time Tree open only for a Big Y tester signed in to that kit [S38 @2026-11-12],
[S39 @2026-11-12], [S36 @2026-11-12]. One publicly shared page displayed only two or three Ancient Connections while the same tester’s dashboard showed more than 20 [S40 @2026-11-12]. Record a report missing from the public or shared page as `not inspected in this view`.

For a Big Y comparison, open **Discover Haplogroup Reports → Match Time Tree** from
the signed-in kit. Record each displayed match with its branch and reported earliest
known ancestor. Read a country shown by the ancestor marker as the match's reported
**Country of Origin** for that line. Leave it unknown when the marker supplies no country
[S26 @2026-12-11], [S39 @2026-12-11], [S103 @2026-12-11].

In the Y-DNA Match Time Tree, select haplogroup icons to move along the branches covered
by the kit's Big Y-tested matches. Select a match to open its details and record the
displayed estimate for the shared paternal ancestor, with any interval shown
[S39 @2026-12-11], [S108 @2026-12-11].

For a Y-DNA match missing from the Match Time Tree, check for both a completed Big Y result
and a match to the focal kit at Y-37, Y-67, Y-111 or Big Y. A match at Y-12 alone does
not meet the display rule. Record an unverified condition as unknown
[S39 @2026-12-11], [S107 @2026-12-11], [S108 @2026-12-11].

If **Pending Matches** lists the match, its newly assigned branch is still awaiting
publication in Discover. Record the placement as pending and recheck after the next
Discover update, normally at the end of the week [S39 @2026-12-11], [S128 @2026-12-11].
When revisiting any saved comparison, compare the refreshed branches and estimates with
the dated earlier view before reusing them [S39 @2026-12-11].

Read a dotted branch connection in the Y-DNA Match Time Tree as a path across omitted
intermediate branches with no matches. Use the shared-node estimates to prioritize
recent paternal leads. If an STR match sits on a distant branch, check its matching
panel and consider STR convergence [S39 @2026-12-11].

The Y-DNA Match Time Tree starts with **Ancient Connections** hidden. For an archaeological
question, check for the notice offering closer connections and inspect the display setting
before recording what the tree shows [S39 @2026-12-11].

If the Match Time Tree offers **WikiTree Connections**, turn it on and inspect the dots
on an already connected match's line. Use the displayed intermediate ancestors and
parent-child links to identify the gap to research. Record the links as WikiTree
pedigree claims until documentation supports them [S26 @2026-12-11], [S119 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: export, publish --> A Match Time Tree image can reveal the
kit holder's and living matches' identities, ancestral details and genetic relationships
when saved from FamilyTreeDNA to the user's device or sent to recipients or the public.
Answer the privacy gate in `SKILL.md` for the capture and the intended sharing.

For authorized sharing, enable **Share Mode** on the Match Time Tree itself before
saving the image to the user's device. Inspect the saved image for remaining names and identifying
ancestor or lineage details. Share the Match Time Tree image only after the gate clears
for those details and that audience [S26 @2026-12-11], [S40 @2026-12-11].

When Big Y-700 reports place the testers on the same Y branch, open that branch's public
**Discover → Time Tree**. Turn on **Display Options → Confidence Bars** and record the node,
central TMRCA estimate and displayed interval. The Time Tree dates the node's estimated common
ancestor. Leave the branch's formation date open unless you have an estimate for that event
[S88 @2026-12-11], [S93 @2026-12-11], [S94 @2026-12-11]. Compare the interval with the candidate
ancestors' generations and documented migration dates to see whether a shared ancestor before
migration or after settlement fits the chronology. Keep both possibilities if the interval and
pedigrees allow both. The time estimate cannot locate or identify the ancestor [S92 @2026-12-11],
[S94 @2026-12-11].

Use the width of the SNP age range to judge the precision of the Time Tree's estimate [S94].
Check which ancient and modern samples are documented as supporting the estimate. Leave
sample support unresolved when the range is the only evidence for it. Uncertainty in the
mutation rate can also widen Y-DNA age ranges [S192]. For a sparsely sampled branch, keep the
full interval and leave the exact year unresolved [S191].

In an open public Y-DNA **Time Tree**, locate the branch by its SNP label on the CE/BCE
timeline. Hover over the SNP icon and record the displayed estimate as the branch's TMRCA.
Keep dates shown for individuals with their own entries
[S183 @2026-12-11], [S94 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: upload --> Saving a birth-date update sends the Big Y
tester's birth details to FamilyTreeDNA. Answer the privacy gate in `SKILL.md` before entering
the details. Check who can see the profile field and what the Discover timeline displays.

To contribute the tester's birth year for Big Y dating, open **Account Settings → Account
Information → Contact Information** in the authorized kit [S253 @2026-12-12],
[S252 @2026-12-12]. After the birth-date gate clears, enter the tester's verified birth
information in **Test Taker's Date of Birth** and save [S252 @2026-12-12]. Enter only known
date components the form accepts. FamilyTreeDNA recommends supplying the tester's birth year
to help validate and calibrate its Big Y age estimates [S185 @2026-12-12], [S251 @2026-12-12].

Read the public Y-DNA **Time Tree** as a haplogroup view. If the question concerns a named
paternal family, establish the surname and placement from a separate authorized result or
shared project row before attaching the family to a branch. Leave the attribution open when
you have only the public flags [S8 @2026-12-11], [S6 @2026-12-11], [S94 @2026-12-11].

If an expected tester has no flag in the public **Time Tree**, check for a completed Big Y
result and whether **Present-day Testers** is offered and selected for the branch. For an
STR-only tester, check the authorized Y-DNA match list at the relevant panel. The flag
layer's Big Y scope is a display rule. FamilyTreeDNA's published dating method uses STR
data in some branch estimates [S8 @2026-12-11], [S6 @2026-12-11], [S94 @2026-12-11],
[S185 @2026-12-11].

If the public Y-DNA **Time Tree** shows country flags for present-day testers, record the
reported paternal origins with the branch that displays them. Keep those entries separate
from the shared node's TMRCA and leave the common ancestor's country unresolved
[S160 @2026-12-11], [S94 @2026-12-11], [S103 @2026-12-11].

For a comparison that started in a Group Time Tree, use the same ancestral haplogroup in the
public **Time Tree** opened through the lookup step above. Follow the SNP icons into relevant
descendant branches and check **Present-day Testers** where offered. Record the branches
actually inspected before comparing reported locations [S25 @2026-12-12], [S94 @2026-12-12].

For a paternal migration comparison, check lower STR panels such as Y-12 for matches with
completed Big Y results.
Retain a verified Big Y placement even if the pair is absent from **Big Y → Matching**
[S111 @2026-12-12], [S97 @2026-12-12], [S287 @2026-12-12]. Compare the joining node's
estimated date and the reported earliest known ancestor localities on both descendant paths
to choose places and periods to investigate. Leave the common ancestor's location and the
direction of migration open [S287 @2026-12-12], [S94 @2026-12-12].

When tallying descendant branches represented by Big Y testers in the public **Time Tree**,
record the ancestral haplogroup, date and display options. Count only branches with a displayed
present-day tester in that tally. If the tester layer is unavailable, leave the tally unavailable.
Leave additional descendant lines possible [S209 @2026-12-12], [S94 @2026-12-12],
[S128 @2026-12-12].

If a feather marker is labelled **Native American** on the public **Time Tree**, record the
label as the tester's reported paternal ancestor origin [S25 @2026-12-12],
[S94 @2026-12-12], [S103 @2026-12-12].

Before using a reported Native American origin to place a paternal line, check the
documented father-to-son links. Record whether the statement concerns that direct line,
another paternal-side ancestor, or an unspecified line. Keep family tradition and an
inference from a match separate from documented descent. If its basis is unknown,
leave the direct-line origin unresolved [S25], [S118].

From the Y-DNA **Time Tree**, use **Display Options → Ancient Connections** to locate sample
markers. If **Notable Connections** is also visible, open the relevant report entry and confirm
it represents an archaeological specimen before recording a find site. The display also includes
notable connections based on pedigrees [S88 @2026-12-11], [S94 @2026-12-11].

For a pre-surname paternal-line question, open **Ancient Connections** in the authorized kit's
Y-DNA Discover report. Start with the first listed connection and check its shared paternal
node and the common ancestor's estimated date in the timeline [S83 @2026-12-11], [S84 @2026-12-11],
[S85 @2026-12-11]. Keep other displayed specimens that share that node. Record each specimen's
identifier, dated interval and reported burial or find site separately from the shared node and
its age estimate [S84 @2026-12-11], [S85 @2026-12-11]. Leave the shared ancestor's location and
the paternal line's route unresolved.

For a regional comparison starting from a specimen in **Ancient Connections**, open the
public Y-DNA **Time Tree** for the specimen's reported haplogroup [S290 @2026-12-12],
[S93 @2026-12-12]. With **Ancient Connections** enabled, compare the find sites and date ranges
of archaeological specimens across the displayed branches [S290 @2026-12-12], [S94 @2026-12-12].
Record the starting haplogroup and each specimen's displayed branch. Limit the comparison to
the specimens shown.

If an expected study specimen is missing from Y-DNA Discover, check FamilyTreeDNA's
published study or sample notes for the specimen ID and a placement on its tree. Record the
paper's assignment separately, and leave incorporation unresolved unless the provider
documents it. Date the result and limit the miss to the branch and view inspected
[S259 @2026-12-12], [S128 @2026-12-12].

When investigating a possible southwestern Angolan origin for a direct paternal line, use
McRae's **Angolan Y-DNA** list to open study branches in Discover. Compare those paths with
the tester's recorded path and use the most specific shared node to choose which study
samples to investigate [S254 @2026-12-12], [S255 @2026-12-12]. Use the study's sampling
locations as regional leads [S256 @2026-12-12]. Keep those locations separate from
present-day testers' reported paternal countries, and leave the shared ancestor's locality
open [S94 @2026-12-12].

For a Charleston paternal-line question, use Table 1 of the Anson Street African Burial
Ground study to identify specimens by CHS number and published Y-DNA assignment
[S257 @2026-12-12]. In the authorized kit's **Ancient Connections**, compare any Anson Street
entry with the paper by specimen number. Record the study's label and Discover's placement
separately [S254 @2026-12-12], [S145 @2026-12-12], [S257 @2026-12-12]. Record Charleston as
the specimen's burial place. Leave direct descent and the shared ancestor's homeland unresolved.

For a Family Finder-derived Y branch, use the public Discover **Ancient Connections** for
that label to identify samples for further reading [S28 @2026-12-11], [S93 @2026-12-11],
[S37 @2026-12-11]. If a previously saved specimen disappears, repeat the same branch
and access view. Preserve both observation dates. New entries can displace an older
entry in the limited display. A missing row leaves the status of its underlying
connection unresolved [S26 @2026-12-11], [S37 @2026-12-11].

In the authorized Big Y **Block Tree**, use **Your branch** to orient the view and the
branch card's **Matches** list to verify who is shown as a match to that kit. Keep branch
participants counted in **Countries** separate from the kit's named matches
[S183 @2026-12-11], [S167 @2026-12-11], [S78 @2026-12-11].

For a name missing from the **Block Tree**, verify the focal kit and open the relevant
branch's detailed **Matches** list [S272 @2026-12-12], [S78 @2026-12-12]. Cross-check the
kit's **Big Y → Matching** roster, which allows at most 30 mismatching SNPs between
the two testers [S97 @2026-12-12]. Limit the absence to the view you checked.

Read the first SNP in a Big Y branch block as the label for that branch. Follow the
connected blocks beneath it as descendants. The other public SNPs in the block are
currently equivalent to the first. Keep their order unresolved until new test results
distinguish them and the tree shows a split [S183 @2026-12-11], [S167 @2026-12-11],
[S182 @2026-12-11].

Read a stem's **SNP height** in the Big Y Block Tree as the number of SNPs accumulated
along that stem. Use a dated estimate from the Time Tree for its node's calendar age
[S261 @2026-12-12], [S167 @2026-12-12], [S94 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: export --> A Big Y Block Tree screenshot can save the
kit holder's and living matches' names, paternal ancestor details and genetic results from
FamilyTreeDNA to the user's device. Answer the privacy gate in `SKILL.md` before saving it
and keep the image on that device.

After the export gate clears, take a dated Block Tree screenshot when first recording a
branch and repeat the capture when you revisit it [S249 @2026-12-12]. Keep the branch and
display options with each image [S78 @2026-12-12]. Compare the same view across dates because
new Big Y results can refine the displayed branches [S167 @2026-12-12].

To date the shared node above a split between the focal kit and a Big Y match, use
**Matches** in the **Block Tree** and select the block icon beside the match. Trace
both paths to their last shared block and record its branch label [S78 @2026-12-12].
From **Big Y → Matching**, select **View Match Time Tree**. Check that the same node
joins the two paths before recording the estimate and any interval shown
[S108 @2026-12-12], [S39 @2026-12-12]. Keep the split's location unresolved.

For a surname question in the signed-in Big Y Block Tree, open the tester's branch
information card and select **Matches** for the detailed view. The card previews at most
three matches, ranked by fewest non-matching variants [S78 @2026-12-11]. Tally the surnames
of displayed matches assigned to the tester's haplogroup. Record the branch, date, and
**Non-Matching Variants** for each match in private notes. Use recurring surnames and low
variant counts to choose paternal pedigrees to verify. Keep the surname of the shared
ancestor unresolved [S77 @2026-12-11], [S78 @2026-12-11].

For a different-surname match on the tester's branch, read the detailed **Matches** view's
**Earliest Known Paternal Ancestors** field [S78 @2026-12-12]. Compare any locality reported
there with the focal tester's documented paternal-line locality. Use proximity to choose
places to search and leave the pedigree connection open [S249 @2026-12-12].

When a proposed paternal split depends on a specific SNP, inspect the match's
**Non-Matching Variants** in **Big Y → Matching** and record the displayed variant name
or position [S108 @2026-12-12]. Compare the available calls against the documented
paternal paths.
Keep omitted sites unresolved because the comparison excludes no-calls [S97 @2026-12-12].
Use the [SNP bracketing checks](ydna-mtdna-interpretation.md#choose-a-tester-who-can-split-the-unresolved-snp-block)
before attributing the variant to a named ancestor.

If the tester's branch gives too few surname leads, use the Big Y Block Tree's upper SNP
bar or up arrow to reach a shared parent. Expand any collapsed descendant blocks and
check their **Matches** lists for surnames that recur across nearby branches. Record the
branch for each occurrence and use the pattern to select paternal pedigrees to verify
[S183 @2026-12-11], [S78 @2026-12-11].

For a public haplotree surname report, note the displayed branch and surname spelling. Participants quoted a rule requiring at least two kits with the same spelling and public project-profile sharing, and reported surnames visible on the kits’ terminal branch only [S13]. Record an omission as `surname not displayed`. A displayed surname alone does not establish a shared recent ancestor.

When a Discover branch shows a tester who is not among the kit's matches, check whether the branch's suggested projects lead to a public project results page listing that tester. Record the project URL, retrieval date and the displayed surname, earliest known ancestor and haplotype exactly as published, labelled as project-display data. Record how the project row was tied to the branch entry; if the link rests only on inference, label it `unconfirmed link`. In one search, Suggested Projects led to a surname project displaying the surname, earliest known ancestor and STR haplotype [S15]. Those fields describe the published project row; the relationship remains unverified.

Use **Suggested Projects** in Discover for a locality or surname lead even if no match
row names the project. Open the project's stated scope and check what connects it to the
question. A suggestion can reflect member surnames, an administrator's surname interests,
a branch or a keyword. Keep the basis unresolved
if the report gives none [S26 @2026-12-11]. In **Haplotree & SNPs → Recommended Projects**,
also scan the branches upstream of the selected haplogroup for a broader relevant project
[S28 @2026-12-11], [S118 @2026-12-11]. Apply the
[project-membership gate](#find-and-join-relevant-projects) before joining.

If a tester in a Discover haplogroup report is missing from the kit's Coding Region match list,
record `not listed at Coding Region`. The Legacy rule requires mtFull Sequence, the same
PhyloTree haplogroup and at most three differences [S43 @2026-12-11]. Verify the shared test
level and any available distance before assigning a reason for the absence [S44 @2026-12-11].

Before searching a project's public results for a line, set the page size so every row is on one page; a browser search of the first page alone gives a false negative. A [2026 walkthrough](https://dna-explained.com/2026/10/23/focus-step-2-finding-the-y-dna-and-mitochondrial-dna-of-your-ancestors/) changed a default of 25 rows to 5000. If a very large page size fails to load, step through the pages instead. Search the earliest-known-ancestor column for each surname in the documented line, generation by generation, in every subgroup: results sit in subgroups the project administrator defines. A haplogroup's colour can mark it as predicted rather than SNP-confirmed. Record a surname hit as `candidate row` until the listed ancestor is shown to be a documented member of the line; for mtDNA, that means a woman in the direct maternal chain or her matrilineal relative, such as a sister. [S29, H11]

When a reported mtDNA haplogroup is the lead, open the relevant geographic project's public
mtDNA results. For an Australian settler line, check the **Australian Settlers** table
[S219 @2026-12-12], [S220 @2026-12-12]. Use the browser's Find on the loaded rows. Compare a
Legacy label in **Haplogroup** and a current Mitotree label in **Mitotree Haplogroup**
[S220 @2026-12-12], [S43 @2026-12-12]. Use a hit's reported **Maternal Ancestor Name**, where
shown, as a pedigree lead. Scope a miss to the public rows checked [S220 @2026-12-12],
[S110 @2026-12-12].

**Artifact:** one dated view record: project URL, selected subgroups, display options, branch
label, displayed estimate/interval, screenshot reference and participant-display exceptions.
If you administer the project, add a private configuration record: prior/current public-report
settings, subgroup assignment, member sharing state observed, change time and next public check.

**Stop when** the saved view can be reproduced from its recorded subgroup/display selection,
and each expected but unresolved display is labeled `selection mismatch`,
`no participating Big Y result verified`, `details withheld`, `update pending` or
`unresolved`. A publication change remains pending until checked in the public view.

**Synthetic example:** project `P1`, subgroup `Documented branch A`, retrieved
`2026-10-07T10:00:00Z`, branch `synthetic node N1`, displayed interval `copied from view V1`,
exception `K2: details withheld`. This record establishes what was visible in that selection,
not that a historical ancestor has been identified. Send lineage, SNP or date interpretation
with the saved view to `genealogy-research-recipes` → `ydna-mtdna-interpretation.md`.

### 6. Record a Family Finder Matrix comparison

Using authorized access, select the intended people on Family Finder Matches and open the
Matrix, or select them within the Matrix. Save the focal kit handle, retrieval time, exact
roster and displayed comparison label. The documented quantities are **Total Shared cM**,
**Number of Shared Segments**, and **Predicted Relationship Range**; current Help uses slightly
different labels for the same three choices. Record the label actually offered. [S9, H9]

From the authorized kit's dashboard, open **Autosomal DNA Results & Tools → See More →
Matrix**. Under **Select Matches**, choose the group before searching by first or last name.
Switch to **All Matches** if the person is missing from the filtered list [S75 @2026-12-11],
[H9 @2026-12-11]. Check the **Selected matches** list to verify who is in the comparison
[H9 @2026-12-11].

For a kit with Family Matching assignments, use the maternal or paternal group under **Select
Matches** to find candidates for that side. **Paternal and Maternal** selects the group assigned
to both sides. Use **All Matches** when unassigned matches are in scope [S75 @2026-12-11],
[H4 @2026-12-11]. For the assignment requirements, see [workflow 4](#4-anchor-family-matching-with-side-specific-relatives).

The Matrix compares at most ten selected matches at a time [S9 @2026-11-12], [S45 @2026-11-12].
Split a larger roster into separately saved comparisons, each with its own roster record. A pair
that never shared a saved comparison is `not compared`, not a blank cell.

When there are no known anchors, start one Matrix comparison with up to ten of the closest
matches in the unfiltered list's default relationship order [S271 @2026-12-12],
[S238 @2026-12-12], [H9 @2026-12-12]. Use the pairwise results and **In Common With** lists
to form preliminary groups. Leave their parental sides open [S271 @2026-12-12],
[S41 @2026-12-12].

Keep each metric separate: the cM and segment-count views exclude X; the relationship range is
a provider estimate, not a documented pedigree relationship. Preserve each selected pair's
displayed value, including any blank or unavailable state, rather than turning it into a
measured zero. [S9] Use `dna-comparison-controls.md` for the common observation-state rules.

Read an empty off-diagonal cell as `no match displayed` when both people were included in a
completed comparison and the view uses an empty cell for a non-match [S41 @2026-12-12],
[S9 @2026-12-12]. Keep both matches eligible for the same parental side. In Estes's example,
matches from two different lines of one parent had no reported match to one another [S271 @2026-12-12].

To screen an unplaced match for a parental side, add a tested parent to the Matrix roster.
If the parent is unavailable, add close relatives with documented connections through the
side under study. Use **Relationship Range** to check which candidates also match those
relatives [S75 @2026-12-11], [H9 @2026-12-11]. Record any candidate sides and verify the
interval before assigning its origin [S9 @2026-12-11].

When several matches overlap the same interval in the focal kit and both parents have tested,
include both parents in the Matrix roster and read each parent's pair results against each
overlapping match. Use the results to nominate candidate sides, then verify the overlap by direct
segment comparison before assigning a side to the interval [S271 @2026-12-12], [S9 @2026-12-12].

Use the **Number of Shared Segments** cells between an unplaced match and documented
relatives on a candidate branch to select pairs for interval and pedigree checks. Keep
the branch placement unresolved if all you have are the segment counts [S75 @2026-12-11],
[S9 @2026-12-11].

If two matches may be full siblings, read their intersection in **Total Shared cM** to
screen the hypothesis [S75 @2026-12-11], [S9 @2026-12-11]. Check whether other close
relationships fit using [the Shared cM workflow](dnapainter-practical-dna-workflows.md#10-inspect-shared-cm-histograms-and-a-two-value-range-screen).

When a target match has no accessible shared tree, open **In Common With** on the
target's row and look for shared matches with trees you can view [H7 @2026-12-12].
Compare those candidates to the target in the **Matrix** to screen for close relatives
[S9 @2026-12-12]. Use a close relative's tree as a lead to the target's pedigree
[S235 @2026-12-12]. Verify the path from the target before carrying over an ancestral
line from that tree.

To open the focal interval view from the Matrix, use **Compare Chromosome Browser**
below the selected list [S75 @2026-12-11], [H9 @2026-12-11].
Check the roster the Browser actually opens. The Matrix guide lists ten at the handoff
[H9 @2026-12-11], while the Browser guide and the dated walkthrough use seven
[S76 @2026-12-11], [S75 @2026-12-11]. If the full roster fails to carry over, run batches
of up to seven and record the people in each. Leave a parent out of a batch only when
you already have the parental evidence needed for that interval [S75 @2026-12-11].

In the Browser's **Chromosome View**, use the color-coded tracks to locate possible overlaps.
Open **Detailed Segment Data** and record each candidate segment's chromosome, start, end and
cM in the private comparison notes [S41 @2026-12-11], [S76 @2026-12-11].

When checking a known parent–child pair in **Chromosome View**, expect a shared
autosomal track across comparable regions. Read striped gray as SNP-poor and leave
sharing across the striped region unresolved. Treat the displayed segments on either
side as separate for identical-by-descent assessment [S184 @2026-12-11], [S76 @2026-12-11].
For an unstriped gap on that pair's track, record `no matching segment displayed` and
use separate coverage evidence to assess whether the pair was comparable there.

When mapping the child's autosomal copies from a documented parent–child comparison,
assign the displayed shared span to the tested parent's copy in the child. Keep the
other parent's copy across the same coordinates available for its own match assignments
[S233 @2026-12-12], [S76 @2026-12-12]. Leave any display gaps unresolved as above.

For an interval question, save the focal Chromosome Browser comparison for the same people,
including coordinates and build when available. A Matrix cell does not identify the segment
that the two matches in that cell share with each other. Before recording that pair as sharing the
focal overlap, obtain its direct pair segment comparison through an authorized data source
and check the interval. A count of one segment does not replace that check. Without it, record
`mutual interval unverified` and retain the group as a lead. [S9, H6]

When the third person is a relative whose kit you manage or are authorized to open, take the
missing pairing from that kit. In the focal kit's Chromosome Browser compare the focal kit with the
relative and with the match; then open the relative's kit and compare the relative with the focal
kit and with the match. Identify the interval shared in all three pairings. With a 6 cM display threshold, Kessler and his uncle triangulated with a match on three smaller segments; their respective 37 cM and 32 cM matches with that person did not triangulate [S47]. The focal browser alone shows whether other testers match you on a segment, not
whether they match each other (Estes, DNAeXplained, 2019-11-06 [S48]). Record each pairing's
coordinates with the kit it was read from. A triangulated interval still needs the segment and
ancestor checks in `xdna-phasing-judgment.md`.

When citing Table 2 of the 2021 Family Finder Matching 5.0 white paper for a short segment,
report its rate as the share of detected segments at that length classified as false
against the simulated pedigree. The false counts combine identical-by-state (IBS) and
identical-by-chance (IBC) segments [S233], [S234]. Leave the validity of the individual
segment open for interval and transmission checks.

**Artifact:** one row per selected pair and metric: focal kit handle, retrieval time, roster,
row/column handles, displayed metric label/value, focal-interval reference, direct-pair reference
and interval status. **Stop when** the selected roster and displayed values or unavailable states
are preserved, and every interval claim has direct-pair evidence or remains explicitly unverified.
Route segment trust and triangulation to `xdna-phasing-judgment.md`, and ancestral attribution to
`ai-for-dna-research.md`.

For a locality or surname question, check whether the authorized focal kit offers a
project-restricted Family Finder view, such as the Advanced Matches report demonstrated in
[this 2026 project example](https://www.youtube.com/watch?v=84MgafRdVg0). Save the focal kit,
selected project, test/filter state, retrieval date, returned identities and displayed
relationship labels. Record the project's stated admission scope, or `unknown` if unavailable.
This is a roster of matches to that focal kit within the selected project: membership or
concentration does not establish origin, an ancestral path or pairwise matching among members.
Use it as a scoped documentary research queue.

On the authorized kit's dashboard, open **Advanced Matches** from **Additional Tools & Tests**
[S74 @2026-12-11]. Select the intended test and choose the project under **Show Matches For**,
then run the report [H10 @2026-12-11], [S73 @2026-12-11]. For a Family Finder roster, sort by
the **Family Finder** column and verify that the closest displayed relationship ranges come
first. Use the name or haplogroup column when reviewing those fields. Record the sort you used
[H10 @2026-12-11], [S73 @2026-12-11].

For an X-DNA question within a joined project, apply the X-match filter in **Advanced
Matches** and keep the selected project under **Show Matches For**. Record both settings
with the roster. If the project is absent from the selector, leave the project comparison
unavailable [S277 @2026-12-12], [S74 @2026-12-12], [H10 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A surname taken from a potentially
living Y-DNA match goes to FamilyTreeDNA as an Advanced Matches query. Answer the privacy gate
in `SKILL.md` before submitting that term. Omit the match's first name, kit number and results.

To look for a surname from the Y-DNA roster among Family Finder matches, select **Family
Finder** in **Advanced Matches**. After the query gate clears where it applies, filter with
**Last Name Starts With** using the full surname or a shared prefix for spelling variants.
Check the full surname on each hit and verify its pedigree before attributing it to the
paternal line [S277 @2026-12-12], [H10 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: export --> A project roster download saves living matches'
identities and DNA match results from FamilyTreeDNA to the user's device. Answer the privacy gate
in `SKILL.md` before downloading and keep the file on that device.

Download the scoped Advanced Matches roster only if the authorized report offers a download
control and the privacy gate clears. If the control is absent, mark the export `unavailable`
and record the observations from the displayed roster [S73].

For a supplied Advanced Matches result using multiple tests, preserve each selected test and
the displayed combination setting. Establish whether the supplied setting requires a match on
all selected tests or includes matches on any selected test before using its roster; if that
scope cannot be verified, record it as unknown. Keep differently configured results separate.
The [2025 example](https://dna-explained.com/2025/09/02/mitochondrial-dna-a-z-a-step-by-step-guide-to-matches-mitotree-and-mtdna-discover/)
distinguishes these scopes for mtDNA and Family Finder. Matching the focal kit on both tests
does not establish that both matches come through the same ancestor or descent path; such a
match still needs
[separate ancestral-path analysis](ydna-mtdna-interpretation.md#combining-tests-establish-which-ancestral-path-each-supports). [S11]

When a Y-DNA test is among the selections, record the exact Y choice. A
[2026 example](https://dna-explained.com/2026/11/02/focus-step-3-breaking-through-brick-walls-using-y-dna-and-mitochondrial-dna/)
reports that **All Y-DNA** requires a match at every marker level from 12 through 111, not at
any one level. For a Y/Family Finder overlap, select one Y-DNA marker level both men have
tested and set **Show only people I match in all selected tests** to Yes; otherwise the roster
combines both tests' matches. Record a person absent from an **All Y-DNA** roster as
`not shown under All Y-DNA`, not as a non-match. [S26, H10]

For a full-sequence maternal and autosomal intersection, select **FMS** and **Family Finder**
in **Advanced Matches**. Set **Show only people I match in all selected tests** to Yes.
Verify both results are available under the focal kit before interpreting a blank roster
[S114 @2026-12-11], [H10 @2026-12-11].

If mtDNA coverage stops short of full sequence, check whether **Advanced Matches** offers
**HVR1** or **HVR2** alongside **Family Finder** for the focal kit. Run the available
level with **Show only people I match in all selected tests** set to Yes. Keep that roster
at its partial-test scope [S29 @2026-12-11], [H10 @2026-12-11].

In **Advanced Matches**, record the mtDNA genetic distance (GD) with its comparison column.
**HVR1** compares the first hypervariable region, **HVR2** compares both hypervariable regions,
and **FMS** (mtFull Sequence) covers both regions and the coding region
[S246 @2026-12-12], [H10 @2026-12-12].
Read zero as an exact match at the displayed comparison level. Read **mtDNA Haplogroup**
as the assignment for the match in that row. Keep it separate from the focal kit's assignment
and the pair's genetic distance [S246 @2026-12-12], [H10 @2026-12-12].

### 7. Inspect the node actually displayed in a supplied time map

For a dated Globetrekker view or recording, retain the requested terminal node and the node
actually displayed, including an upstream substitute. If a later co-located marker covers
an earlier node, use an actually available earlier time view, enlargement or linked tree to
inspect it; otherwise record that view as unavailable. The [2023 map-view example](https://dna-explained.com/2023/08/04/globetrekker-a-new-feature-for-big-y-customers-from-familytreedna/)
motivates this check.

When comparing the geography of two paternal branches already identified in **Time Tree**,
open **Globetrekker** in the authorized Big Y kit. Navigate to the branches' shared node
and use **Descendants** to inspect the two labelled paths. Record the modeled route up to
that node and where the displayed routes then diverge. Leave any unshown branch route
unresolved and use records to test the family's route [S187 @2026-12-11], [S38 @2026-12-11].

When assessing Globetrekker coverage, check the authorized kit's paternal **Earliest Known
Ancestor** entry for a documented village or other specific locality. Globetrekker uses
tester-entered ancestor locations as model inputs. For a large country, the model may
require a province or more specific place [S287 @2026-12-12], [S38 @2026-12-12].
Use the [gated ancestor update in workflow 10](#10-read-lineage-locality-reports) if the kit
holder wants to supply a documented location.

Globetrekker reconstructs only pre-Columbian migrations. For a European or African paternal line
whose descendants live in the Americas or Oceania, the path ends on the original continent
[S38 @2026-11-12]. A non-Native American haplogroup recorded with an earliest known ancestor in
the Americas is not mapped there [S23 @2026-11-12]. Read the endpoint as the branch's modelled
pre-Columbian location, not as where the line last lived or as evidence against a later
migration.

For an archaeological location lead in a signed-in Big Y kit, enable **Ancient Connections**
in **Globetrekker**, or in **Match Time Tree** when that option is offered. Inspect the specimen
behind the excavation marker and record the reported find site. Use it to select evidence to
investigate. Leave the shared ancestor's location unresolved [S26 @2026-12-11], [S38 @2026-12-11].

**Artifact:** node identifier, time/view and source reference, with the displayed location/date
labels and any substitution or inspection gap. An obscured marker is not absent data; a model
path is not a documented ancestral journey or evidence identifying a particular ancestor.

### 8. Preserve the inputs and reference in a two-label comparison

Keep both supplied Y-haplogroup labels verbatim with their stated assay/report basis and
retrieval date. In an actually available comparison, record which input or logged-in report
serves as the displayed reference. Preserve conflicting labels rather than silently resolving
them. Save the observed joining node and paths separately from shared study, celebrity or
geographical categories. An upstream label or upgrade prompt does not establish assay history.
The [2023 comparison example](https://dna-explained.com/2023/10/11/new-discover-tool-compare-haplogroups-more-at-familytreedna/)
motivates this input/reference crosswalk.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Discover comparison or branch lookup
sends each queried potentially living tester's Y-haplogroup label to FamilyTreeDNA. Answer the privacy gate
in `SKILL.md` for each label before entering it. Omit names, kit numbers and raw results.

After the gate clears where it applies, open **Compare Haplogroups** in public Y-DNA Discover
and enter the two branch labels from the match list, project or other report. If starting from
an authorized kit, use **Discover Haplogroup Reports** from **Y-DNA Results & Tools** and check
which label the comparison uses for that kit. Record the entry route and both displayed labels
[S24 @2026-12-11], [S144 @2026-12-11], [S93 @2026-12-11].

In the October 2023 layout, the orange profile represented the signed-in kit when opened from
its Y-DNA page, or the first label entered in a public comparison [S24]. Check the displayed
label against the recorded input before assigning the reference in the view you have.

Inspect intermediate nodes and the two-branch timeline when the controls are available. In
the October 2023 layout, hover over a node on the ancestral path for its description and age,
and scroll down to **Discover Compare Timeline** to see both branches [S24]. Record each
estimate with its node and the date label the inspected view uses.

When a shared category or study matters to the comparison, open each branch's individual
**Notable Connections** or **Ancient Connections** report after clearing the lookup gate where
it applies [S24 @2026-12-11], [S145 @2026-12-11]. Record the person or specimen identifier and
the study, where given, for each branch. A shared role or study leaves the identity of a shared
individual unresolved until the entries agree [S24 @2026-12-11].

For a comparison across test types, keep the STR prediction, the Family Finder SNP result
and any Big Y assignment with their own assays. Compare the labels in Discover against one
recorded reference. In **Time Tree**, trace the intervening branch nodes and record the
displayed TMRCA, preserving any separately reported formation age under its own label.
If you also compare country, descendant or branch counts, keep the view and branch with
each figure. Use the comparison to see where each assay's placement stops
[S28 @2026-12-11], [S94 @2026-12-11], [H12 @2026-12-11].

In the authorized kit's **Haplotree & SNPs**, use **Variants** to inspect a branch's
defining and equivalent SNP names. Switch to **Countries** or **Surnames** to inspect
the reports for that branch. Keep branch variants separate from the kit's individual
SNP calls [S28 @2026-12-11], [S118 @2026-12-11], [H12 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: export --> A Family Finder Y-SNP export saves the
kit holder's genetic results from FamilyTreeDNA to the user's device. Answer the privacy gate
in `SKILL.md` before downloading and keep the file on that device.

If an authorized Family Finder kit offers **Y-SNP Raw Data** under **Data Download**,
use that export to inspect its measured calls locally after the privacy gate clears.
Record the assay and retrieval date. The **Haplotree & SNPs** branch variants describe
the tree, while the exported file describes calls from the kit [S28 @2026-12-11],
[S116 @2026-12-11], [H12 @2026-12-11].

With each supplied Y label, also record the haplotree version shown in Discover's About section, if available, and the date the label last changed. Treat a label that changed recently or is under a pending analysis as `provisional`. Recheck it after a later published tree version, including the haplogroup's variants/equivalents details. A Big Y tester reported R-FT98683 for one day before the assignment returned to R-Y103496. The discussion also distinguishes a Discover snapshot date from its publication [S16]. Preserve the previous and new labels alongside their observation dates.

When resuming a paternal-line case that relies on an older Y-DNA result, reopen the
authorized kit's match list and check its current Discover assignment before reusing
the saved label [S120 @2026-12-11], [S93 @2026-12-11]. If a supplied update notice gives
both labels, record them with the notice date and verify the current label in the kit
[S28 @2026-12-11], [S93 @2026-12-11].

**Artifact:** two source-labelled inputs, the observed reference/view and displayed results,
with unresolved labels or unavailable views. These are attributed provider outputs, not
measured pairwise DNA sharing or documented descent from a named person. Send interpretation
to [Y-DNA and mtDNA judgment](ydna-mtdna-interpretation.md).

### 9. Inspect mtDNA test coverage and Match Time Tree

On the authorized kit's dashboard, check **Maternal Line Ancestry**. A highlighted **Full**
indicator identifies mtFull Sequence. Check whether results have posted before interpreting a
missing full-sequence report [S70 @2026-12-11], [S71 @2026-12-11].

For a missing personal **Match Time Tree**, verify that the authorized sign-in is to a kit with
posted mtFull Sequence results [S213 @2026-12-12], [S124 @2026-12-12], [S151 @2026-12-12].
With an HVR-only result or only an autosomal haplogroup estimate, record the personal report as
`unavailable at this test level`. Public **Time Tree** and **Ancient Connections** reports
can still describe the reported branch [S124 @2026-12-12], [S151 @2026-12-12].

For a completed mtFull Sequence test, record a Mitotree badge of **Analyzing** or a match's
**Pending Analysis** label as `assignment pending`. Keep any available Legacy assignment under
its own label and recheck the Mitotree assignment after a tree update [S70 @2026-12-11],
[S43 @2026-12-11], [S71 @2026-12-11].

In the authorized kit, read the updated assignment on the **Mitotree** badge when it appears.
From **mtDNA Results & Tools**, choose **Matches** for the roster or **Discover Haplogroup
Reports** for branch reports [S43 @2026-12-11], [S153 @2026-12-11], [S124 @2026-12-11]. If the
Legacy PhyloTree label is the only one available, open Discover from its badge and verify
the label in the report. Use the Legacy branch for that review whether Mitotree
placement is pending or the kit has only an older test [S43 @2026-12-11].

If an older full-sequence report assigns **L5**, check the same kit's current **Mitotree** badge
before carrying the label forward [S43 @2026-12-12]. The 2022 reassessment moved some sequences
previously assigned to L5 into L7 [S202 @2026-12-12], [S203 @2026-12-12]. Keep both dated labels
with their source reports.

To compare L5 and L7 branch labels, use **Go to Branch Name** in the public mtDNA Haplotree
to look up the published parent `L5'7`. Follow its L5 and L7 branches and expand L7 to check
the downstream label in question [S202 @2026-12-12], [S203 @2026-12-12], [S204 @2026-12-12],
[S96 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Mitotree branch lookup sends a potentially living
tester's mtDNA haplogroup to FamilyTreeDNA. Answer the privacy gate in `SKILL.md` before entering
the label. Omit names, kit numbers and raw results.

If a new Mitotree label lacks a Discover report, use **Classic Tree** from an available mtDNA
Discover report. After the gate clears where it applies, look up the exact label under
**Haplogroup Name** with **Filter Current Tree** off [S146 @2026-12-11]. Record whether the
branch is shown on the Mitotree and whether the report opens. If the branch is missing, recheck
after a tree update. If it is shown and the report still fails to open, record `branch shown,
report unavailable` [S71 @2026-12-11], [S146 @2026-12-11].

In mtDNA Discover's **Classic Tree**, turn on **Display Options → Confidence** and record
**Branch Confidence** for the selected haplogroup as a score for the tree's branch structure
[S215 @2026-12-12], [S146 @2026-12-12]. If a tree icon appears beside the confidence star,
hover over it to inspect mutations shared with nearby branches [S215 @2026-12-12],
[S146 @2026-12-12]. Use the **Age Estimate** interval for uncertainty about the ancestor's date
[S72 @2026-12-12].

In the mtDNA Discover **Time Tree**, use trowel markers where shown to locate ancient specimens
and hover over the sample name for details [S213 @2026-12-12], [S151 @2026-12-12]. Check
**Classic Tree** for the branch with **Ancient Connections** displayed [S213 @2026-12-12],
[S146 @2026-12-12]. In the **Ancient Connections** report, select the specimen to record its
reported site and timeframe, and record the shared maternal branch and estimated ancestor date
separately [S214 @2026-12-12].

If the search returns no ancient specimen, record the branch, reports inspected and Mitotree
release if shown. Date the result and recheck the same branch after a later release. Limit the
finding to the specimens available in the views searched [S213], [S71], [S216].

When checking a proposed historical family connection in an open mtDNA Discover haplogroup
report, select **Notable Connections** where offered [S221 @2026-12-12], [S151 @2026-12-12].
Record the listed person or family and the displayed maternal branch. Keep the proposed
descent open until the direct maternal pedigrees establish it.

On the mtDNA Discover **Time Tree**, read the F-number in an elongated oval, where shown,
as the **Haplotype Cluster** label. Record the cluster beside its haplogroup
[S221 @2026-12-12], [S44 @2026-12-12], [S146 @2026-12-12].

For an unidentified historical mother with a known spouse, use those cluster placements to
prioritize upstream maternal lines with available pedigrees. Trace documented daughters
forward from candidate maternal ancestors to look for a woman who married the known spouse
[S221]. Verify her link to the child in the records before assigning maternity.

Review **HVR1** and **HVR2** alongside the Coding Region list where offered. A tester
who took only HVR1 or mtDNAPlus can appear at the earlier levels with a Legacy label.
Mitotree placement requires mtFull Sequence. Record the level where the match appears
and use partial-region matches to find pedigrees to inspect [S26 @2026-12-11],
[S43 @2026-12-11], [S112 @2026-12-11].

When a match appears at **Coding Region** but is absent from an HVR list, check the rule
for each tab through its information icon where offered. **HVR1** requires exact agreement
in HVR1 and **HVR2** in both HVR regions.
**Coding Region** allows up to three differences across the full sequence. A match can
therefore appear at full sequence and be absent at an HVR level. Leave the differing
position unresolved from list membership alone [S274 @2026-12-12], [S112 @2026-12-12].

For a first pass through **mtDNA Matches** with an mtFull Sequence kit, start on
**Coding Region** with exact matches, then review genetic distances 1, 2 and 3.
Check **HVR1 + HVR2** next and **HVR1** last for additional leads
[S199 @2026-12-12], [S112 @2026-12-12]. Use this as a review order. Use the documented
pedigrees and shared branches to decide which leads to pursue.

To review the closest genetic matches first in **Coding Region** Detail View, set **Sort by →
Genetic Distance** and verify that the displayed distances run from lowest to highest.
Record the sort and use the measured distance, with the match level, as the screen
[S274 @2026-12-12], [S143 @2026-12-12].

Read **Genetic Distance** on a full-sequence match row as the count of mutation differences
included in the matching rules [S153 @2026-12-12], [S143 @2026-12-12]. Leave the identities of
the pair's shared and differing mutations unresolved from the row alone [S281 @2026-12-12],
[S44 @2026-12-12], [S143 @2026-12-12].

When an mtDNA match names a candidate maternal ancestor, check the same tester's unfiltered
**Family Finder Matches → All Matches** roster for that person [H7 @2026-12-12]. If the person
is absent, check participation and visibility as described in [Before starting](#before-starting)
and keep the mtDNA match on the pedigree worklist. Inspect any Ancestry tree already accessible
for that match and compare the surnames on its mother-to-mother path with the proposed line
[S217 @2026-12-12], [S218 @2026-12-12]. Record the tree lead separately from the autosomal result.

For an mtDNA match with no usable tree, check the focal kit's **Advanced Matches** mtDNA
and Family Finder intersection. If the match is on the focal tester's or a tested cousin's
Family Finder list, work from that authorized kit. Use **In Common With** on the match's
row to identify leads and the **Matrix** to compare the match with documented relatives
on that roster. Keep the path responsible for the autosomal match open
[S274 @2026-12-12], [H10 @2026-12-12], [H7 @2026-12-12], [H9 @2026-12-12].

On the authorized kit's **mtDNA Matches → Coding Region** page, check for an F-number under
**Mitotree Haplogroup**. Where shown, start pedigree checks with matches in the focal kit's own
**Haplotype Cluster** and keep other clusters in the worklist. Verify the cluster label before
grouping a zero-distance match with the focal kit [S215 @2026-12-12], [S44 @2026-12-12],
[S146 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: export --> The mtDNA match CSV saves living matches'
names, email addresses, reported maternal ancestors and DNA match data from FamilyTreeDNA to
the user's device [S275 @2026-12-12]. Answer the privacy gate in `SKILL.md` before exporting.
Keep the file and any spreadsheet work on that device.

To search for a reported maternal ancestor by name or group matches by haplotype cluster,
select the needed mtDNA match tab and clear filters that would hide relevant rows. After
the gate clears, use **Export CSV** and record the selected match level and export filters
[S274 @2026-12-12], [S143 @2026-12-12], [S275 @2026-12-12]. Search or sort the local **Earliest
Known Ancestor** (EKA) column. Where the CSV includes an F-number, group on that cluster identifier
and retain the separate **Mitotree Haplogroup** assignment. Use the Match Time Tree for the
placement of full-sequence clusters [S274 @2026-12-12], [S146 @2026-12-12], [S151 @2026-12-12].

If a **Coding Region** match disappears, check the authorized kit's notices and any notice
the match supplied for a correction to a Legacy PhyloTree assignment. Compare the earlier and
current **mtDNA Haplogroup** (Legacy) and **Mitotree Haplogroup** fields separately. During the
Mitotree rollout, Legacy corrections could change the match list [S43 @2026-12-11],
[S143 @2026-12-11]. Record any confirmed correction with its date. If only the Mitotree label
changed, leave the reason for the match's absence open.

To inspect the kit's personal variants, open **Discover Haplogroup Reports** from its signed-in
mtDNA dashboard. In **Scientific Details → Variants**, turn on **Show Private Variants** and
check for any private variants, listed after the F-number when shown. If the personalized view
or toggle is unavailable, record `private variants not inspected`. Keep the variant details in
the kit's private notes [S70 @2026-12-11], [S72 @2026-12-11], [S43 @2026-12-11].

Open mtDNA Discover's **Match Time Tree** to group the kit's Coding Region matches by their
displayed Mitotree branches [S43 @2026-12-11]. Keep a match in the roster when its Mitotree
branch differs from the focal kit's. Record the displayed exact-match **Haplotype
Cluster** labels as a separate field. Compare the reported earliest maternal ancestors and
countries across those groups, leaving entries the view omits unknown. Use the places to
prioritize pedigree work [S70 @2026-12-11].

For each displayed **Match Time Tree** comparison, record the node where the match's maternal
branch joins the focal kit's branch and the displayed estimate for their shared maternal
ancestor, with any interval shown. Use the estimate to choose which documented generations to
compare. Keep the ancestor's identity unresolved until the maternal pedigrees establish it
[S43 @2026-12-11], [S151 @2026-12-11], [S152 @2026-12-11].

After a Mitotree release, revisit **mtDNA Matches → Coding Region** and **Match Time Tree**
even when the focal kit's assignment stayed the same. Compare matches' Mitotree labels and
branch placements with the previous dated view when available. Revisit pedigree leads whose
placements changed [S161 @2026-12-11], [S43 @2026-12-11], [S151 @2026-12-11].

On that recheck, open **Scientific Details → Age Estimate** for the haplogroup. Compare the
displayed estimate and interval with the earlier dated report for the same branch even if its
label stayed the same. Keep both dated estimates [S213 @2026-12-12], [S72 @2026-12-12].

**Artifact:** private dated view notes with kit handle, test level, assignment status and source
view, displayed cluster labels, shared node and age estimate where shown, and reported ancestor
and country where available. Send
ancestral attribution to [the maternal pedigree and locality worklist](ydna-mtdna-interpretation.md#build-a-maternal-pedigree-and-locality-worklist).

### 10. Read lineage locality reports

In the authorized kit, open **Matches Map** for the relevant Y-DNA or mtDNA test level.
Record the level and the earliest known ancestor's locality as reported by the match.
Use the pins to pick pedigrees and places to check. If a match has no pin, inspect their
match row for an ancestor without a mappable place before setting it aside
[S88 @2026-12-11], [S97 @2026-12-11], [S98 @2026-12-11], [S103 @2026-12-11].

For **Matches Map**, look under **See More** on the Y-DNA dashboard widget or in
**mtDNA Results & Tools** for the maternal map. Verify the match level in the map's
dropdown before reading an empty display. If no level is set, select an available
level and rerun the view before recording pin coverage [S26 @2026-12-11],
[S97 @2026-12-11], [S98 @2026-12-11].

When you need both direct lines for a match, select the match's name to open the **Match
Profile Card**. Read the reported paternal and maternal ancestor entries together, recording
the name, years and country each entry supplies. Leave missing details unknown
[S103 @2026-12-11], [S59 @2026-12-11], [S158 @2026-12-11].

On **mtDNA Matches**, record **Maternal Country of Origin** as the country the match entered
for their earliest known direct maternal ancestor. Use a separate field for any documented
locality. Leave the match's own residence and the shared ancestor's location open
[S43 @2026-12-11], [S143 @2026-12-11], [S103 @2026-12-11].

For an mtDNA locality question, set the map to full sequence and use its legend to identify
the exact matches. Look at the target region, then zoom out to check the spread of those pins
[S132 @2026-12-11], [S98 @2026-12-11]. Count exact matches in the **Coding Region** list
and count how many of those matches the map represents. Record the mapped count as unknown
if you cannot reconcile it. Missing place entries can skew an apparent cluster or leave a
region empty. Keep the unmapped matches in the research queue
[S132 @2026-12-11], [S98 @2026-12-11], [S143 @2026-12-11].

Read pin colors against the genetic-distance legend for the selected mtDNA match level
[S98 @2026-12-12]. Verify the distance on the **mtDNA Matches** row before using the pin
to prioritize a pedigree [S143 @2026-12-12].

If an mtDNA match has no pin, read its reported maternal country on the match row and
check **Ancestral Origins** at the same match level for country-level leads. A country entry
can contribute to the report without a mappable place
[S199 @2026-12-12], [S98 @2026-12-12], [S102 @2026-12-12]. Keep the aggregate country
row separate from the individual match and leave the precise locality unresolved.

When a full-sequence match has a blank **Maternal Earliest Known Ancestor**, open its shared
tree if available and trace the mother-to-mother line. Record the earliest ancestor and place
that tree supplies as a separate lead. Follow surname changes along the line and compare
the names and localities with the historical records for the target community
[S132 @2026-12-11], [S133 @2026-12-11], [S98 @2026-12-11], [S143 @2026-12-11].

Open the shared **Family Tree** from the **mtDNA Matches** row [S143 @2026-12-12]. For an
archived FamilyTreeDNA tree, choose **Pedigree View** [S181 @2026-12-12]. Follow successive
mothers from the tester and compare names on that path with the documented maternal line
under study [S98 @2026-12-12].

If an unmapped mtDNA match names and dates a maternal ancestor but supplies no mappable
place, look for that same ancestor's locality in the match's shared tree
[S98 @2026-12-12], [S273 @2026-12-12]. Record any place from the tree alongside the
original match-row fields and identify its source.

**Privacy gate:** <!-- privacy-gate: contact --> A locality question shares the sender's identity and maternal-line inquiry with the match or kit manager through the messaging service. Answer the privacy gate in `SKILL.md` before sending.

If the locality is still missing, use [DNA match outreach staging](dna-match-outreach-staging.md).
After the gate clears, ask the match or kit manager privately where that ancestor lived
[S98]. Use a route already available to the tester. Record any reply as a reported place.

If an mtDNA match lists a man as their earliest maternal ancestor, keep the reported
entry and check the match's shared tree for the earliest documented woman on the unbroken
maternal line. Record that candidate separately. If the tree cannot establish her place
on that line, keep the direct maternal ancestor unresolved [S26], [S113].

For a Family Finder match who already shares origins, select the match under **myOrigins →
Compare Origins** and display any reported earliest known ancestor pins. The help instructions
also call the tab **Shared Origins**. Record the pins as leads for checking migration in the
pedigrees and leave missing localities unknown [S103 @2026-12-11], [S90 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: publish --> Enabling Origins Sharing makes the kit
holder's estimated origin percentages, shared regions and entered ancestor locations visible to
eligible Family Finder matches on FamilyTreeDNA. Answer the privacy gate in `SKILL.md` before enabling it.

When the kit holder asks to make their own origins visible, check which match levels the
kit shares with. After the gate clears, enable **Opt in to Sharing** under **Account
Settings → Privacy & Sharing → Origins Sharing** [S103 @2026-12-11], [S91 @2026-12-11],
[S158 @2026-12-11].

Choose the documented birth country for **Country of Origin**. For an earlier documented
origin, use the birth country of the ancestor's father for the paternal line or mother
for the maternal line. Keep the documented location of the named ancestor with their entry.
If an earlier origin rests on a family story alone, keep the proven birth country
[S103 @2026-12-11], [S113 @2026-12-11].

If the ancestor's birthplace and parentage are unproven, use **Unknown Origin**. If the
earliest place you can document for that ancestor is in the United States, **United States**
can record that limit. Keep the birthplace unresolved in your notes [S103 @2026-12-11].

If **Country of Origin** offers an Indigenous or other ethnic-group label, select it only
when the evidence supports that affiliation for the ancestor. Keep the exact label in your
notes [S103 @2026-12-11], [S101 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: publish --> Saving an ancestor entry sends the
kit holder's lineage information to FamilyTreeDNA, including the ancestor's identity,
dates and place or an unknown-parent status. Matches and public reports can show parts of
the ancestor entry. Answer the privacy gate in `SKILL.md` before entering or saving this information.

For an authorized EKA update, open **Account Settings → Genealogy → Earliest Known
Ancestors**. For the paternal field, follow the tester's father and each documented
father-to-father link to the earliest confirmed man. For the maternal field, use the earliest
documented woman on the unbroken mother-to-mother line. After the gate clears, enter the
name and any documented birth and death years for the relevant line. Set **Country of Origin**
and use **Update Location** to search for the documented place and select it on the map.
Then save the ancestor and location in the kit settings. Reopen the entry to verify the selected place
[S26 @2026-12-11], [S114 @2026-12-11], [S113 @2026-12-11], [S103 @2026-12-11],
[S157 @2026-12-11].

When a birth parent is unknown, mark **I don’t know this information** only for that line
and save after the ancestor-entry gate clears [S103 @2026-12-11], [S113 @2026-12-11].

If a saved ancestor edit is visible in Account Settings but a report still shows the old
value, record `report update pending`. Recheck the relevant match view or public haplotree,
and check Discover after its next refresh [S103 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: publish --> Saving ancestral surnames sends the kit
holder's reported family surnames and any entered locations to FamilyTreeDNA. Matches can
see profile entries [S59 @2026-12-12], [S206 @2026-12-12]. Answer the privacy gate in
`SKILL.md` before entering them, including permission from any living relative whose data
would be disclosed.

When the kit holder wants to give mtDNA matches surname leads, open **Account Settings →
Genealogy → Surnames** [S205 @2026-12-12], [S65 @2026-12-12]. After the gate clears, enter
the documented names under **Add Surname**, add a documented location where available, and
select **Save** [S206 @2026-12-12]. The mtDNA **Match Profile Card** uses this same list,
which can include surnames from either side of the family [S59 @2026-12-12], [S206 @2026-12-12].
Check where a shared surname occurs in each pedigree before using it as a direct maternal lead.

For branch context, open **Haplogroup Origins** under the corresponding test. Keep the
displayed haplogroup, match level, genetic distance where shown and reported country together.
Read the Y-DNA page's introductory region description at the parent-haplogroup level. Use
localities from match rows to prioritize pedigrees for the tested line [S88 @2026-12-11],
[S99 @2026-12-11], [S100 @2026-12-11].

In mtDNA **Haplogroup Origins**, compare reported maternal countries across the displayed
haplogroup groups within each match-level or genetic-distance section. Read **Match Total**
as the count for the displayed haplogroup and country together. The **Haplogroup** column
can include predicted assignments [S199 @2026-12-12], [S100 @2026-12-12]. Check the
match's test basis before using its label as a confirmed placement. Leave confirmation
open when the available results cannot establish it. Use country patterns to choose
pedigrees to check and leave branch origins unresolved.

Read **Ancestral Origins → Country** as a tester-reported origin for the earliest known
ancestor on the direct paternal line for Y-DNA and the direct maternal line for mtDNA.
An old entry can persist after the tester finds better evidence. Keep the dated reported
country alongside any conflicting, documented locality, and check both against the pedigree
[S88 @2026-12-11], [S101 @2026-12-11], [S102 @2026-12-11], [S103 @2026-12-11].

In **Ancestral Origins**, use **Match Total** for the number of the kit's matches reporting
that country at the displayed comparison level. Read **Country Total** as the count of testers
at that level in the wider database who reported that country. Keep the level, genetic distance
where shown, and column label with each count [S103 @2026-12-11], [S101 @2026-12-11],
[S102 @2026-12-11], [S159 @2026-12-11].

In mtDNA **Ancestral Origins**, read **Percentage** as **Match Total** divided by
**Country Total** for that row's country and comparison section, expressed as a percentage
[S199 @2026-12-12], [S102 @2026-12-12], [S200 @2026-12-12]. Keep both counts with
the percentage so the size of the reporting group stays visible.

Compare recurring countries across the mtDNA **Ancestral Origins** match-level and
Coding Region genetic-distance sections. Keep the counts with their sections
[S199 @2026-12-12], [S102 @2026-12-12]. Use changes in the reported distribution to choose
localities for maternal pedigree research. Leave the shared ancestor's origin open.

For a branch-level locality lead, use **Go to Branch Name** on the public Y-DNA or mtDNA
haplotree with the published branch label alone. In **Countries**, compare the highlighted
branch with its parent and nearby branches. Keep each row's self-reported origins with that
row's branch label and the retrieval date. The comparison can suggest places to check. Leave
the lineage's migration route unresolved [S88 @2026-12-11], [S95 @2026-12-11],
[S96 @2026-12-11].

From the kit dashboard, open **Additional Tools & Tests → Public Haplotrees → mtDNA Haplotree**
[S96 @2026-12-12]. In **View by → Countries**, hover over a country icon to read its name.
For the detailed **Country Report**, use the three-dot menu at the right of the branch row
[S242 @2026-12-12], [S96 @2026-12-12].

In the authorized Big Y kit's **Block Tree**, select the branch information card and
open **Countries** for the reported paternal origins. Use **Branch Participants** for
the selected branch and retain the column label if you also use a downstream count.
Use the countries as leads for paternal pedigrees and leave the branch's origin open
[S103 @2026-12-11], [S78 @2026-12-11].

In Discover's **Haplogroup Story**, read the country entries as testers' reported earliest
known origins for the direct line shown. Keep the report, branch and retrieval date with
those entries. Use them to prioritize locality leads and leave the branch's place of origin
open [S139 @2026-12-11], [S103 @2026-12-11], [S140 @2026-12-11].

In the relevant Y-DNA Discover report, open **Country Frequency** and check the country of
interest for the displayed haplogroup. Record the branch label and the reported value with
its metric and sample scope. Use the distribution as a locality lead. Leave prevalence in
the present-day national population unresolved [S160 @2026-12-11], [S103 @2026-12-11],
[S145 @2026-12-11].

For deeper maternal geography, open **mtDNA Discover → Migration Map** for the relevant
branch. Record the displayed branch path and the estimated locations and periods along it.
Preserve possible routes shown as dotted lines. Keep this modeled path separate from the
reported localities in Matches Map [S139 @2026-12-11], [S141 @2026-12-11].

**Artifact:** dated locality notes with kit or public branch, report name, comparison level,
and the reported place or country. Keep any independently documented locality with its own source.

## Hand off interpretation

Use `myheritage-dna-match-investigation.md` first for MyHeritage work. Verify MyHeritage export
availability and coverage for the kit; if an export is unavailable, preserve the selected
displayed evidence manually and mark that recipe's packet scope as `selected_matches`, never
`complete_match_list`. For FTDNA, use the export manifest and joined-table schema above.
Before adapting those schemas to another vendor, verify its available exports and fields.
For side/path conflicts and additional descent paths, use `genealogy-research-recipes` →
`ai-for-dna-research.md`. For segment validity, triangulation and X, use
`genealogy-research-recipes` → `xdna-phasing-judgment.md`. The joined table and bucket snapshots are
inputs to the relevant interpretation.

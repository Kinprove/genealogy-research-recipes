---
id: "23andme-match-research"
title: "Working with 23andMe DNA: matches, matrices, segments, and preservation"
summary: "Research 23andMe matches: the comparisons the site permits, numerical matrices, segment painting and preserving dated results."
kind: "platform"
scope: {"platforms": ["23andme", "dna-painter"], "tasks": ["match worksheets, connection permissions, selected-segment painting, parent-side information, ancestry confidence/history, legacy bucketing, reconstructed ancestors, extension exports/groups, manual shared-match charts, or floating research-tree branches."]}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "23ANDME-MATCH-RESEARCH-01", "text": "The expensive mistake is assuming that every visible DNA Relative can be compared in every position, every percentage is autosomal-only, and every Download button returns the same kind of evidence."}]
handoff: ["ai-for-dna-research", "evidence-proof-judgment", "unknown-parentage-wato", "xdna-phasing-judgment", "ydna-mtdna-interpretation"]
checked: "2026-11-12"
checked_basis: "Rechecked 2026-11-12"
capabilities: {"browse": ["23andme", "dna-painter"], "local_script": [], "extensions": ["Genea browser extension (optional)"], "data_transfer": ["export", "link", "publish", "third-party-tool", "upload"], "contact": ["contact"]}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 210}
---

# Working with 23andMe DNA: matches, matrices, segments, and preservation

## Contents

- Goal
- Start with the account you actually have
- Practical how-to index
- Recipe 1: find a usable anchor and build a match worksheet
- Recipe 2: use both rankings without mixing the quantities
- Recipe 3: turn a cluster into a numeric research matrix
- Recipe 4: get the segment comparison you can actually perform
- Recipe 5: distinguish DNA Relatives parent labels from ancestry-side inference
- Recipe 6: preserve the five different data products
- Recipe 7: preserve ancestry painting without turning it into matching evidence
- Recipe 8: bucket a legacy segment file with a known relative's list
- Recipe 9: improve a Reconstructed Ancestor through verified tree placements
- Recipe 10: export and group visible matches with Genealogy Assistant
- Recipe 11: build a manual Leeds worklist from Relatives in Common
- Recipe 12: carry a match into an unconnected research-tree branch
- Prompt patterns

## Goal

Turn a 23andMe account into a usable research packet: identified matches, a between-match
matrix, selected matching segments, and dated exports. Choose the next action from the
account's actual capabilities and each match's sharing permissions.

The expensive mistake is assuming that every visible DNA Relative can be compared in every
position, every percentage is autosomal-only, and every Download button returns the same
kind of evidence.

## Start with the account you actually have

Open the relevant profile and make a short capability sheet. Record the date, account/profile,
available tools, and any eligibility or sharing message shown on screen.

**Privacy gate:** <!-- privacy-gate: link --> A shared 23andMe account gives everyone who uses
the account access to each sibling's genetic data and full DNA Relatives list. [O36 @2026-12-11]
Answer the privacy gate in `SKILL.md` before registering a kit to the shared account.

Register siblings' kits in one family account only with each tester's permission for that access.
Under the shared sign-in, use the profile menu to select each sibling and check DNA Relatives
for that profile. A sharing connection can appear in **Your Connections** across profiles.
Verify that DNA Relatives lists the person as a match to the selected sibling before recording
the match. [S46 @2026-12-11] [O36 @2026-12-11]

| Capability | What to check | Useful output |
| --- | --- | --- |
| DNA Relatives | Participation, available list and filters | Match identities and displayed amounts |
| Relatives in Common | Target's shared-match list and separate Shared DNA status | Between-match relationships and reported overlap |
| DNA Relatives Clustering | Availability, target selection, adjustable thresholds, Download | Numeric between-match matrix |
| Advanced DNA Comparison | Available primary profiles and permitted comparisons | Selected matching-segment rows |
| Data downloads | Raw DNA, relatives export, ancestry coordinates, other offered files | Separate dated artifacts |
| Parent information | Tested connected parents and available phasing features | Explicitly scoped side information |
| Family Tree / Reconstructed Ancestors | Placed DNA relatives, contributing relatives, and available ancestor profiles | Dated partial ancestry reconstruction |
| Optional browser extension | Enabled features and available account pages | Match/shared-match CSVs and group labels |

Check the vendor's current help and the account's eligibility message before paying for an
upgrade or planning a tool-dependent workflow. Subscription names, chip requirements,
regional availability, and match-list limits change. A missing button deserves an access
check; a withheld comparison belongs in the worksheet as **unavailable**. Participation and
ancestry sharing disclose different fields; record both. [O1]

**Privacy gate:** <!-- privacy-gate: publish --> Opting in makes the tester's display name
visible to their 23andMe matches. Each match can see their predicted relationship to the
tester and the percentage they share.
[O1 @2026-12-12] Check which other profile details and ancestry results the settings
expose, and answer the privacy gate in `SKILL.md` before enabling matching.

If the tester wants to enable DNA Relatives, open **Manage Preferences** in **DNA Relatives**
or go to **Account Settings → Privacy/Sharing** for the selected profile. Opt in after
the privacy gate clears. [S19 @2026-12-12] [O1 @2026-12-12]

To check the chip requirement for the expanded DNA Relatives list, open the selected profile's
**Account Settings → Personal Information** and read its genotyping chip version. Premium
Ancestry requires V5, so a profile tested on an older chip needs a chip upgrade to qualify.
[S41 @2026-12-11] [O34 @2026-12-11]

For a side-by-side comparison, choose a separately purchased kit only if it can
have its own profile and the original will stay accessible.
[S60 @2026-12-12] A **Chip Upgrade** applies the new results to the existing profile
and combines raw data from both analyses in the same file. [O53 @2026-12-12]

Read DNA Relatives as a capped list of the closest matches, not a roster of everyone who tested.
23andMe's Premium Ancestry page advertises up to 5,000 DNA Relatives for members
[O28 @2026-11-12]; practitioners reported a 1,500-match list without a membership from 2021 to
2023 [S31 @2026-11-12], [S32 @2026-11-12], [S7 @2026-11-12]. Record the membership state and the
list size with each worksheet. Estes reports that matches the user has communicated with, or tried
to, are kept after they would otherwise roll off the list [S7 @2026-11-12], [S31 @2026-11-12]. A
distant cousin missing from a full list may sit below the cap: record `not in the capped list`,
not `not tested` or `not related`. One endogamous side can fill the list with distant matches.
In Perl’s 1,500-match list, just 88 matched his mother even though both parents had tested [S32 @2026-11-12]. Count that as the maternal representation in the retained list, not a count of maternal relatives who tested.

When two DNA Relatives rows are confirmed as separate kits from the same tester, count
both toward the displayed list size and count that person once in the distinct-person
total. Keep unconfirmed duplicates unresolved. [S60, O28]

When an expected relative is missing, keep their opt-in status open even if their 23andMe
test is confirmed. DNA Relatives compares only profiles that opt in.
[S43 @2026-12-11] [O33 @2026-12-11]

Record the other provider’s missing match as a coverage gap if authorized information confirms that the sought relative has no eligible profile in the other provider’s matching pool. Check 23andMe DNA Relatives participation independently to establish whether a comparison there is possible. Check any already authorized 23andMe list, keep the tester’s details private, and leave the proposed relationship open. [S77]

For a managed profile with matching off, check **Family Tree** separately. After opt-out,
the tree can retain directly connected or manually entered relatives. Record those
placements independently of the DNA Relatives list.
[S56 @2026-12-11] [O48 @2026-12-11]

When a branch has ties to Russia or Ukraine and few matches appear, check who can enter
the pool. DNA Relatives excludes tests from other labs. [S50 @2026-12-11] [O45 @2026-12-11]
The direct-shipping list omits both countries, and international kits must be used and
returned from the country they were shipped to. [O46 @2026-12-11] Limit the finding to the
visible matches and leave the branch connection open.

For an adoptee's birth-family search or another search for an unknown close relative, check
any already authorized 23andMe DNA Relatives list even if another database yielded only
distant matches. A person who tested for 23andMe's health reports can also opt in to DNA
Relatives. [S49 @2026-12-11] [O39 @2026-12-11]

For a search for a particular person, Turi King suggests considering a 23andMe test if Ancestry yielded no useful matches, the tester has no 23andMe results and the cost is affordable. A useful match may still be absent. Recommend that the tester consider this choice. Testing requires the tester’s permission, and any DNA Relatives opt-in requires the privacy gate above. If the tester declines, stop there and keep working with the evidence already held. [S77]

Treat a missing autosomal match as **no match reported** and keep the relationship open.
Use the 7 cM figure cited by Family Locket [S40 @2026-12-11] to check individual segments.
23andMe's published detection criterion calls for at least one continuous matching segment
longer than 7 cM with at least 700 matching SNPs [O33 @2026-12-11]. A sum of shorter
segments can exceed 7 cM while leaving that criterion unmet.

For participating testers, 23andMe’s detection table, read on 21 December 2026, gives about 90% for third cousins, 45% for fourth cousins, 15% for fifth cousins and under 5% for sixth cousins and beyond. Check participation, list coverage and whether the table applies to the comparison before weighing an absence. Under these estimates, a missing third-cousin match carries more weight than a missing fifth-cousin match. Use the rates as group estimates and leave the individual pedigree open. [O33 @2026-12-21]

For a requested visibility pause, check matching participation, existing Connections and the
actual ancestry/health sharing scope for each managed profile separately. Record the states
actually offered; do not assume a matching opt-out stops established sharing or deletes data.
The [2023 Connections correction](https://dna-explained.com/2023/10/29/23andme-dna-relatives-connections-event-history-report-and-other-security-tools/)
motivates this check without guaranteeing current controls or invisibility.

For an authorized matching pause, select the tester's profile and opt out through
**DNA Relatives → Manage Preferences** or **Account Settings → Privacy/Sharing**.
Reopen the participation setting on that profile and verify it is off. Expect the profile
to lose access to its DNA Relatives list during the pause. [S68 @2026-12-12] [O1 @2026-12-12]

If the tester also wants to end established sharing, open **Your Connections** for that
profile. Use the gear beside each connection the tester wants to end and choose **Remove
Connection**. Recheck the list and record which connections remain.
[S68 @2026-12-12] [O68 @2026-12-12]

Practitioners described a returned chromosome browser and newly introduced clustering in
2026; current official help describes both tools. Check access for this profile; help pages can retain
outage banners alongside feature documentation. A returned browser does not establish that
an all-match segment export also returned. [S1, S3, O2, O3]

When **Historical Matches** is available, open the individual match profile. Use the
period, burial site and grave goods, where given, to place the person in historical
context even if the profile has no name. [S59 @2026-12-12] [O51 @2026-12-12]
Leave the exact relationship open even when **Your Genetic Relationship**
shows **Significantly related**. [O52 @2026-12-12]

Choose the output before choosing a tool: use recipes 1–3 for family leads and pairwise
amounts, recipe 4 for matching segments, recipe 5 for parent-side information, and recipes
6–7 for preservation and ancestry-coordinate handling, recipe 8 for filtering legacy segment
files with a known relative's list, recipe 9 for improving an ancestor reconstruction, and
recipe 10 for developer-documented extension exports and grouping, recipe 11 for a manual
shared-match chart, and recipe 12 for unconnected research-tree branches.

## Practical how-to index

These are individual tasks within the twelve broader workflows. Pick the task first, then read
the numbered recipe for its inputs, source support and limits. The index includes useful
everyday procedures alongside the less obvious permission and data-format distinctions.

| Task | Concrete action | Recipe |
| --- | --- | --- |
| Build an anchor worksheet | Record each match's amount with you and with an identified anchor | 1 |
| Recover family clues | Capture profile surnames, locations and an external tree link | 1 |
| Share the tester's tree link | Verify the hosted tree's audience before saving its URL in the profile | 1 |
| Shortlist by geography | Filter by reported grandparent birthplaces or open profiles from the DNA Relatives Map | 1 |
| Search archived notes | Filter the actual notes field in a dated relatives CSV | 1 |
| Find a willing contact | Work newest/activity information and another member of the target cluster | 1 |
| Maintain a connection queue | Record requests and find accepted partners with Connections filtering | 1 |
| Investigate a changed match rank | Compare percentage and relationship sorts while keeping X scope explicit | 2 |
| Prepare close-match calculator input | Preserve original amounts and half/full IBD labels before conversion | 2 |
| Recover between-match amounts | Hover cluster cells and retain the numerical CSV | 3 |
| Reuse a cluster matrix | Load the supported CSV in DNA Painter and verify sample pair values | 3 |
| Focus on one target family | Generate a target-centered cohort alongside a chart centered on you | 3 |
| Split a broad endogamous chart | Vary between-match thresholds separately and check known anchors | 3 |
| Recover omitted cluster members | Check the selected cohort and vary match count where offered | 3 |
| Arrange a third-person comparison | Make the intended primary profile selectable through the required connection | 4 |
| Preserve selected matching segments | Copy the numerical browser table with both profiles and supplied units/build | 4 |
| Paint one selected match | Paste the supported table into DNA Painter's Paint a new match | 4 |
| Place a new match against family data | Add tested-family sharing columns to an anchor segment worksheet | 4 |
| Orient the generated tree | Use an identified cousin to establish which placed branch is which | 5 |
| Investigate a missing grandparent line | Keep four branch columns plus unassigned/multiple-lines leads | 5 |
| Estimate an ancestor's haplogroup | Document matches' direct lines through two different children | 5 |
| Request genotype data | Start the separate raw-data request and retain confirmation | 6 |
| Preserve an account snapshot | Keep five distinct products and retain older exports as dated originals | 6 |
| Compare ancestry confidence | Save two supported confidence views and their coordinate exports | 7 |
| Paint population assignments | Use the dedicated ancestry importer and check copy/category handling | 7 |
| Compare ancestry model updates | Compare available Version History results and read the Change Log | 7 |
| Turn a country/group into a records lead | Save its confidence label and inspect the appropriate geographic detail | 7 |
| Filter archived segments by a cousin | Bucket the main segment CSV with compatible same-platform identifiers | 8 |
| Bucket without a full companion export | Supply exact IDs in a first column headed BucketMatchID | 8 |
| Add useful reconstruction input | Verify descent and attach the actual DNA Relative in the correct tree position | 9 |
| Audit an ancestor reconstruction | Compare displayed amount/completeness and contributing relatives over time | 9 |
| Export match-list pages with an extension | Choose a page count, save the CSV and check GUIDs against visible rows | 10 |
| Export an anchor's shared-match list | Retain both your amount and each relative's amount with the anchor | 10 |
| Label a whole shared-match cohort | Use the extension's cross-page group selection and record its scope | 10 |
| Keep labels usable across tools | Apply a consistent color/name scheme and export Groups with match IDs | 10 |
| Make a manual shared-match chart | Start an eligible uncolored seed and color its RIC cohort in a spreadsheet | 11 |
| Preserve overlapping groups | Keep every seed-list membership rather than forcing one color per person | 11 |
| Check a broad group with another seed | Save a separate run from a documented alternative anchor | 11 |
| Build a floating research branch | Add the match as an unconnected person in a private research tree | 12 |
| Keep DNA observations with the branch | Tag provider/tester and retain dated amounts, IDs and available clues | 12 |

## Recipe 1: find a usable anchor and build a match worksheet

1. Start with a relative whose genealogical identity you already know. Open their profile and
   preserve the match identifier or stable profile link, displayed name, shared amount and
   unit, segment count if available, and provider-predicted relationship.
2. Add Family Background's ancestral surnames, locations, and external tree link. Record
   these as the match's reported information. Search the named branch with those clues;
   verify the person and descent in the tree before assigning your match to it. [S6]
3. Open Relatives in Common and record how much each useful match shares with the anchor as
   well as with you. Add an **identified relationship** column alongside the provider's
   prediction. The extra pairwise amounts often reveal a parent, child, sibling, or close
   cousin inside a group of otherwise distant matches. [S1, S5]
4. **Privacy gate:** <!-- privacy-gate: contact --> A message to a match reaches a living person
   and may ask for their family details; answer the privacy gate in `SKILL.md` first.
   Use the available newest-relative or activity information to choose a contact who is
   likely to respond. Ask for a specific connection or a specific ancestry question.
   Record the request date and the permission still needed. [S1]

When building out the tester's tree, first work matches you can place through the tester's
parents to second-great-grandparents. [S71] Keep a proposed line through a fifth-great-grandparent
open when a distant cousin is missing. The two testers can inherit too little DNA in common
to be detected as a match. [O33]

When checking for new matches, open **DNA Relatives** and choose **Sort by → Newest
Relatives**. [S65 @2026-12-12] The order surfaces relatives who opted in recently.
[O4 @2026-12-12] Keep their test dates open unless established separately.

On the selected match's profile, scroll to **Relatives in Common** and choose
**View Relatives in Common** if shown. [S55 @2026-12-11] [O5 @2026-12-11] [S2 @2026-12-11]

Check the headings before reading the percentages. In the layout with the shared relative's
name first, the second column gives the percentage shared between you and that relative.
The third gives the percentage shared between the selected match and that same relative.
[S55 @2026-12-11] [S1 @2026-12-11] Treat the provider's predicted relationships as estimates.
[O5 @2026-12-11] If the table offers no sort by sharing with the selected match, scan that
match's column for the highest percentages throughout the list. [S55 @2026-12-11]

When your anchor is a tested full sibling, use the current sharing settings to check the
percentage they share with each mutual match in **Relatives in Common**. [S42 @2026-12-11]
Family Locket describes pairwise percentages appearing without Open Sharing. [S1 @2026-12-11]
Check sharing permissions separately for the **Shared DNA** overlap field. [O5 @2026-12-11]

To find an external tree link, open each shortlisted match and inspect that person's side
of **Family Background**, on the right in the two-column view. The link is optional. Check
the individual profile before marking its link field empty.
[S35 @2026-12-11] [O31 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: link --> Saving an external tree URL gives the tester's
DNA Relatives the link through 23andMe and can expose any living relatives visible at
the destination. Answer the privacy gate in `SKILL.md` before saving.

Copy the URL of the intended hosted tree and check what a match would see at that address.
For MyHeritage, check guest and member access separately. For a collaborative tree,
review the linked branch's current entries before sharing it. Save the verified URL in
**DNA Relatives → Edit Profile**.
[S57 @2026-12-11] [O31 @2026-12-11] [O49 @2026-12-11] [O50 @2026-12-11]

In **Family Background**, use any labeled grandparent birthplace to choose which side of
the match's family to investigate. Leave the **Family surnames** entries unassigned to a
grandparent until other evidence places a name on that branch.
[S50 @2026-12-11] [S51 @2026-12-11] [O47 @2026-12-11]

Search DNA Relatives for the target surname. Check each promising profile's displayed name and
reported family surnames to see where the name appears. Try the **Family Names** filter separately
when it offers the surname. Keep leads from either field when looking for a tester on the target
line, including matches who display a different surname.
[S44 @2026-12-11] [O4 @2026-12-11] [O31 @2026-12-11]

When you have no target surname yet, scan **Family Names** for recurring names reported by
matches. Select one that could help trace the branch and inspect the resulting profiles.
Frequency alone gives no branch assignment. [S50 @2026-12-11] [S51 @2026-12-11] [O4 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: publish --> Adding a family surname to the tester's profile
makes that family information visible to their DNA Relatives on 23andMe and can disclose a living
relative's surname. Answer the privacy gate in `SKILL.md` before saving it.

Use the DNA Relatives **Search** box for a surname missing from the **Family Names** choices.
If the tester wants a documented family surname visible on their profile, add it with
**Edit** in **Family Background**, where offered, and check whether it appears in **Family Names**.
Treat the resulting matches as leads for the named branch.
[S35 @2026-12-11] [O4 @2026-12-11] [O31 @2026-12-11]

To shortlist by grandparent birthplace, select the country under **Ancestor Birthplaces**.
The country selection includes matches who report at least one grandparent born there.
Use the secondary choices for two, three or four grandparents when the question calls for
that narrower group. [S50 @2026-12-11] [O4 @2026-12-11]

If a known match drops out under a surname or birthplace filter, clear that filter and check
the match's **Family Background**. These filters depend on information that matches can
leave blank. [S50 @2026-12-11] [O4 @2026-12-11] [O31 @2026-12-11] Treat an empty field as
unknown and keep the match under consideration if other evidence supports the branch.

When investigating a named ancestor, record the match's descent as **unassessed** if your
review is limited to **DNA Relatives** surname or place searches [O4 @2026-12-11] and
automatic **Family Tree** placements [O29 @2026-12-11]. Keep that status when the search
returns no hits. [S58 @2026-12-11] Check an accessible pedigree for the specific line and use the
permitted comparisons in recipe 4 to assess segment sharing while descent remains open.
[O2 @2026-12-11]

If the authorized account offers the **DNA Relatives Map**, zoom to the region of interest.
Select an individual marker and open the match's profile from its summary. The map shows
locations the matches chose to report. Use **Ancestor Birthplaces** to check where their
grandparents were born. [S50 @2026-12-11] [S52 @2026-12-11] [O4 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: link, contact --> Connection requests open further DNA
comparisons between the tester and living matches, and the questions below ask those matches for
family details; answer the privacy gate in `SKILL.md` before sending either.

Make this a repeatable connection queue: inspect recently added matches, request the explicit
connection needed for the planned comparison, then use the Connections filter when available
to find accepted partners. For a genealogy question, ask for the relevant grandparents'
names, dates and places, their tree link, and whether they tested elsewhere. An active
person in the target's cluster can be a useful starting contact. [S1, S8]

Keep a searchable notes index outside the account. A 2023 practitioner account reports that
notes accompanied the relatives export. Inspect an existing CSV for that field; search it
locally by surname, place, branch or haplogroup. Where the field or export is absent, put
these clues directly in the worksheet, keyed to the match ID. A compact note such as
`branch=unknown; place=Tulchin; tree=URL; question=grandparents; evidence=reported` makes
later filtering practical without upgrading a reported clue into an identified ancestor.
The note format is synthesis; the historical export is not a current availability promise. [S7]

To recover an existing match note, open the individual profile and scroll to the bottom.
Check there before marking the worksheet's note field empty.
[S35 @2026-12-11] [S36 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: export --> Copying match notes and tree links takes living
matches' tree URLs and any family information in the notes into the user's local worksheet.
Answer the privacy gate in `SKILL.md` before copying.

Copy useful notes and any external tree URL into the local worksheet under the match ID. Keep the
worksheet on the user's own device so later review can start there.

For a review queue, use the star for completed reviews if it is free for that purpose. Open
**Profile features → Favorites** to retrieve starred matches. Keep branch and relationship
assignments in the worksheet. [S35 @2026-12-11] [O4 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: contact --> Approaching another cluster member contacts a
living DNA match about the family question; answer the privacy gate in `SKILL.md` first.

When one target does not respond, try an identified or active member of the same cluster.
Their cooperation can provide another route into the family. Their segment data establish
their own comparison; they do not supply the unavailable target's coordinates. [S1]

Suggested worksheet columns:

`profile | match ID/link | name | own amount/unit | anchor amount/unit | predicted relation |
identified relation | reported surnames/places | tree URL | sharing state | next question |
retrieval date`

## Recipe 2: use both rankings without mixing the quantities

Compare percentage ordering with strength-of-relationship ordering when they disagree.
The latter follows the provider's relationship prediction, which can incorporate segment
structure. These are different orderings, not interchangeable measurements. The dated 2022 practitioner example highlights
this particularly for endogamous match lists. [S4]

Read the shared amount in **DNA Relatives** in its displayed unit, usually a percentage.
[S72 @2026-12-12] [O31 @2026-12-12] If you need cM and only the percentage is shown, use
recipe 4 to check whether the selected profile has **Advanced DNA Comparison** and whether
the pair has the required segment-sharing access. [O34 @2026-12-12] [O32 @2026-12-12]
If the comparison is unavailable, keep the reported cM field blank.

Before selecting a match by an autosomal cutoff or entering an amount into an autosomal
relationship calculator:

- Inspect whether the displayed amount includes X sharing. The 2022 account describes
  X-inclusive percentages and X-only matches with a different predicted relationship.
- Obtain the autosomal amount from available DNA details or segment rows when possible.
  Keep the X amount in a separate column.
- Preserve the original percentage and its scope. If the autosomal contribution is
  unavailable, mark it unavailable and choose a match with usable information.

Do not infer that strength-of-relationship sorting excludes X; neither the practitioner
account nor the checked official sorting help establishes that. Avoid transferring a historical universal percentage-to-cM cutoff into a current
analysis. Use the provider's labeled amounts and a calculator suited to the quantity you
actually have. [S4]

For a relationship estimate that calls for cM, prefer the pair's reported cM total when its
chromosome scope and half/full IBD convention fit the input. Preserve the original percentage
and the reported cM with their units. [S72, O2]

If only the 23andMe percentage is available and the chromosome scope fits the intended
comparison, multiply the displayed percentage points by 74.5 for a rough local estimate
(2% gives about 149 cM). Keep it labeled **estimated cM** alongside the original percentage.
Use the estimate to shortlist relationships. If X sharing is present or unresolved, leave
autosomal cM unavailable. [S72, O71]

For close sibling comparisons, also retain the browser's half/full IBD distinction. Before
using a percentage or total in another calculator, check how both tools count fully identical
regions. The 2022 sibling article describes a historical 23andMe counting difference; do not
apply its conversion automatically to a current output. Preserve the original amount and
tracks instead of silently treating unlike totals as equivalent. [S9, O2]

When a supplied DNA Painter Shared cM Tool result for a close 23andMe match favors
parent–child or omits full sibling, keep full sibling in play. Counting fully identical
regions twice can put a sibling total in the parent–child range. [S73, O71]
Check the same pair's available autosomal comparison for fully identical regions as in
recipe 4, and use the pedigree to test both candidates. [O72]

The practical question is why this match changed rank, and whether its available evidence
helps the named branch. A provider prediction remains a prediction even when its ordering
is convenient. The current help defines the available sorts; check that definition rather
than reverse-engineering a biological relationship from the order. [O4]

Open the match entry and record the specific prediction and any displayed relationship
range. Use 23andMe's *Relationship Ranges* and *Detecting Relatives and Predicting
Relationships* help to explain discrepancies. At the same shared percentage, 23andMe
generally predicts a closer relationship for longer segments than for more short segments.
[S47 @2026-12-11] [O37 @2026-12-11] [O33 @2026-12-11]

When DNA Relatives predicts **2nd Cousin**, keep half-cousin and removed-cousin relationships
that fit the observed sharing in play. Trace both lines of descent to test where each
candidate relationship would place the common ancestor. [S19, O33, O48]

For the original Relative Finder method, read Henn et al.'s 2012 study of how shared segment
lengths and counts vary with cousin degree. [S47, S48, O38]

For a close match near 25% shared DNA, keep half-sibling, aunt or uncle to niece or nephew,
and grandparent to grandchild among the candidates. These relationships overlap in the
amount of DNA they share. [S64, O33]

Use the testers' self-reported age gap to rank those candidates. Keep the aunt or uncle
hypothesis open even when the niece or nephew is older. Check the pedigree through the
connecting parent before discarding a candidate on age. [S64, O65]

For a close match, take the segment count shown in **DNA Relatives** for the same pair
and report as the shared amount. If **Segments Shared** gives only the sort order, leave
the count unknown. [S62 @2026-12-12] [O4 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The shared DNA amount and segment
count describe the tester and match and go to DNA Science's SegcM calculator. Answer the
privacy gate in `SKILL.md` before entering them. Include any required tester sex fields in
the gate and keep names, kit IDs and segment coordinates local.

After the gate clears, enter the compatible shared amount and segment count in **SegcM**
if its 23andMe inputs accept both. Check the input rules for X sharing and half/full IBD.
If the percentage is the only amount reported, use a 23andMe percentage input that also
accepts the count, or leave the count-based estimate unavailable. Save the inputs and use
the model's probabilities to prioritize candidate relationships for pedigree checks. [S62, O57]

## Recipe 3: turn a cluster into a numeric research matrix

Where clustering is available, begin with a known anchor or a target's Relatives in Common.
Record the selected target and all thresholds before generating the chart. [S1, S2]

On the target match's profile, choose **Cluster Relatives in Common** if it appears beside
**View Relatives in Common**. [S54 @2026-12-11] [S2 @2026-12-11]
If the shortcut is absent but clustering is available, open **DNA Relatives Clustering**,
select the match in the **Relatives in Common** controls, and choose **Update clustering**.
Check that the chart is focused on the intended match's shared relatives. [O3 @2026-12-11]

**Privacy gate before steps 2 and 4:** <!-- privacy-gate: export, third-party-tool --> The cluster
CSV holds the listed matches' names and pairwise shared amounts, and loading it into DNA Painter
puts them into an outside tool. Before downloading it, answer the privacy gate in `SKILL.md` and
keep the file on the user's own device. Before loading, record whose rows the file holds, check
who can see the matrix in that account, and require explicit permission covering this action, this destination and each
person's data in the file. Replace match names with local handles before loading, as
[AI for DNA research](ai-for-dna-research.md#verification--privacy-discipline) requires. If
permission is unclear, or the matrix cannot be used with handles, keep it in the local spreadsheet.

1. Hover useful intersections to inspect the between-match amounts.
2. Download the cluster CSV and retain the original. Its cells describe pairwise sharing;
   they are not chromosome start/end coordinates.
3. Open the file in a spreadsheet. Check the row and column identities and a few displayed
   pair values against the account before using it to infer close relationships.
4. Only after the privacy gate above: the February 2026 DNA Painter account describes pasting this
   CSV into a matrix through its **Load** menu. Verify that route in the current tool, then check imported labels and
   pair values. [S2]
5. Treat the controls separately: minimum/maximum sharing with you, minimum sharing between
   matches, and connection strength. Current official help gives an exploratory Leeds-style
   example of 50–70 cM minimum and 300–500 cM maximum with you. It describes connection strength
   1 as favoring mutually interconnected groups and 0 as maximally merging groups. Save the
   actual settings; these examples are not relationship or segment-validity thresholds. [O3]
6. If endogamy merges the chart into one broad group, raise the between-match minimum and
   keep your own match minimum at least as high. Official examples start at 30–50 cM and
   can exceed 100 cM in strongly endogamous cases. Compare changed membership against known
   anchors, including useful matches the filter removed; do not call the stricter chart
   the true family structure. [O3]
7. Save a second run with one deliberate setting change. Keep blanks, zeroes and omitted
   people as exported; do not relabel them as measured biological non-matches. A matrix
generated under different filters needs its own date and settings.

For step 2, export the current chart's cluster CSV. [S54 @2026-12-12] Look for **Download**
at the bottom of **DNA Relatives Clustering**. [S2 @2026-12-12] If the control is absent,
record the cluster export as unavailable for this run.

For step 4, once the privacy gate clears, open **Load → Import CSV** in DNA Painter's
Matrix tool and select the cluster CSV copy with local handles. [O55 @2026-12-12]

Use two runs for two different questions. A chart centered on you surveys the available
groups; a chart focused on one relative explores that target's shared-match cohort. Keep
the target selection with each matrix. If useful known cousins are absent, check the selected
cohort before assuming the branch disappeared. A February 2026 demonstration also varies
the number of included matches. Where that control is offered, vary it separately from DNA
thresholds and compare identities, not just colors. [S1, S2, S14]

Use the matrix to select the next identifiable person or willing comparison partner. A
cluster can guide branch research without naming the common ancestor or establishing a
same-segment group. Keep that attribution open until the required comparisons and family
identities are available.

**Privacy gate:** <!-- privacy-gate: export --> A manual matrix copies the tester's and living
matches' identifiers and shared DNA amounts from 23andMe to the user's local spreadsheet.
Answer the privacy gate in `SKILL.md` before copying.

Build a manual numeric matrix if the cluster CSV is unavailable or omits useful pairs. Put
the same match IDs on both axes and add a left-hand column for each match's sharing with
the tester. Start with a known relative and open their **Relatives in Common**. Copy each
displayed between-match amount and its unit into the intersection for that pair. Repeat
with other matches as needed, leave unobserved pairs blank, and use color for identified
family lines. Update the grid with dated observations as new matches appear.
[S5 @2026-12-12] [S55 @2026-12-12] [O5 @2026-12-12]

If one anchor is labeled a second cousin to both you and another match, test shared
great-grandparents as a candidate. Trace each pair through the anchor's pedigree
independently. The two paths can lead to different great-grandparents of the anchor.
[S5, O5, O61]

## Recipe 4: get the segment comparison you can actually perform

Record three separate facts for each candidate:

- Is this person present in the shared-match list?
- What does the separate Shared DNA indicator report: Yes, No, or a withheld/unavailable state?
- Which numerical browser comparisons are permitted?

A Relatives in Common row records the shared-match connection. The separate **Yes** indicator
reports three-way overlapping DNA under the provider's definition. **No** does not rule out
a shared genealogical ancestor. A permission-limited result remains unavailable. The indicator
supports a segment hypothesis without identifying the ancestor; inspect the permitted pairwise
comparisons before assigning an interval. [O5]

On a saved **Relatives in Common** view, keep the date, exact column heading and displayed
value together. Treat an archived **DNA Overlap: Yes** as a lead. In a 2021 example from
Estes, both matches overlapped the tester on the same interval and showed no match to each
other there. Confirm the interval with the three permitted pairwise comparisons below.
[S68, S69]

On the individual match profile, check the chromosome graphic under **Your genetic relationship**. In Roberta Estes's December 2026 example, the **X** track follows **22**. Check it for sharing between the two profiles and keep any reported X sharing separate from the autosomal amount. Distinguish **Not enough information** from **Not identical**. If the graphic or X track is unavailable, leave X sharing unresolved from that view [S35 @2026-12-19].

For a saved 2019 individual match graphic, look for **X** after **22** even if there is no separate X-Match flag. Cofré describes this layout [S74]. Dyer's walkthrough identifies the graphic as a comparison with that one match [S75], and the Family Locket lesson illustrates marked sharing on its rightmost X track [S76].

If **Advanced DNA Comparison** is missing, check whether the selected profile has a Premium
membership that includes it. [S67 @2026-12-12] [O34 @2026-12-12] When the match
profile shows only a chromosome graphic, use the permitted **Advanced DNA Comparison** for
that pair to obtain numerical start and end positions. [O32 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: link, export --> A connection request asks a living match to
share more DNA data, and copying the comparison table takes living people's segment data out of
the account; answer the privacy gate in `SKILL.md` before either.

The 2026 practitioner workflow distinguishes mutual Open Sharing from an explicit
connection. Open Sharing can expose a match's comparison with yourself. To make another
person the primary profile for a comparison with a third person, that primary profile must
be selectable as a managed or connected profile. Open Sharing to yourself alone does not
grant this selection. Check the primary-profile selector and record the missing permission
before requesting a connection. [S1, O2]

Where allowed, use the overlap's comparison link or **Compare with more relatives** to reach
Advanced DNA Comparison. Scroll to the numerical table and copy the selected rows into a
local spreadsheet. This route is described in the 2026 practitioner accounts. [S1, S3]

If the profile shortcut stalls, open **Ancestry → DNA Relatives** without selecting a match,
then use **Family & Friends → Advanced DNA Comparison**. Confirm the focal profile, select
the match as the comparison partner and click **Compare**.
[S35 @2026-12-11] [O32 @2026-12-11]

If the menu route stalls, open the individual match from **DNA Relatives** and look under
**Your genetic relationship** for **Compare with more relatives**. Confirm that both profiles
are selected before clicking **Compare**. If a name fails to load, reopen **DNA Relatives**
and retry the shortcut. Record unavailable comparisons if access remains blocked.
[S35 @2026-12-11]

If the current comparison leaves the pair's coordinates unavailable, check the tester's
saved pre-October 2023 relatives CSV locally. Use chromosome and start/end positions actually
present for the same pair as dated segment evidence. Keep the current result marked
**unavailable**. [S67, O59]

If DNA Relatives offers no longest-segment sort, open each shortlisted match in
**Advanced DNA Comparison** where sharing permits. [S53 @2026-12-11] [O32 @2026-12-11]
Use the largest reported segment length in cM for that pair. [O2 @2026-12-11]
The **Segments Shared** sort orders matches by segment count. [O4 @2026-12-11]
Leave the length unknown for unavailable comparisons.

Read each colored track as sharing with the selected primary profile. Two autosomal
tracks can overlap on different parental copies. Return to **Compare**, choose one match
as the primary profile if eligible and compare it directly with the other match. Record
triangulation only for the interval reported in all three pairwise comparisons.
[S35 @2026-12-11] [O2 @2026-12-11]

When the direct comparison runs but shows no match at the overlap, record **no segment
reported** for that pair and interval. If the anchor's segment is phased, investigate the
other parental copy as a candidate. Check the comparison's reporting limits and seek
positive transmission evidence before assigning a side. [S35, S37]

To test an aunt or uncle placement with a tested full sibling, use the three permitted
pairwise comparisons. Look for substantial autosomal sharing across intervals where both
siblings match the candidate and the siblings share neither copy with each other. This
IBD011 pattern supports fully identical sharing between the candidate and the siblings'
parent. Check the comparison's reporting limits and whether the candidate could be related
through both parents before using the pattern to favor an aunt or uncle. [S64, O64]

Preserve the focal profile, comparison partner, chromosome, start/end positions, cM, SNP count
if supplied, units, genome build if supplied, and retrieval date. Preserve half/full IBD
labels when supplied. Keep provider columns verbatim. If a field is absent, record that absence; do not manufacture it for an importer.
Retain the original copied table alongside any reshaped import file.

**Privacy gate before painting:** <!-- privacy-gate: third-party-tool --> The copied table holds
the comparison partner's segment data, and a comparison between two other profiles holds both of
theirs. Before pasting it into DNA Painter, answer the privacy gate in `SKILL.md` for each person
in the table:
record the destination map and who can see it, and require explicit permission covering this
action and destination. Label each person with a local handle in the map, as
[AI for DNA research](ai-for-dna-research.md#verification--privacy-discipline) requires. Being
permitted to view a comparison does not establish that permission. If it is unclear, keep the
rows in the local worksheet.

For a single match, DNA Painter's current help describes pasting the numerical comparison
table into **Paint a new match**. Preview it before saving: confirm the intended partner,
chromosome, endpoints and cM, and inspect which rows the importer accepts or filters. Keep
the original table so a failed or partial import can be retried without another account
visit. This gives a selected-match painting route when a bulk export is absent. [O10]

Add these rows to a known anchor-relative worksheet, with columns for which tested family
members share each match. Kitty Cooper describes this as a practical way to place new
matches against an existing family segment map. [S3]

For segment attribution and endogamous cluster interpretation, use
[ai-for-dna-research](ai-for-dna-research.md). For segment trust, X inheritance and phasing,
use [xdna-phasing-judgment](xdna-phasing-judgment.md). Relationship placement belongs to
[unknown-parentage-wato](unknown-parentage-wato.md); ancestor and identity rulings belong to
[evidence-proof-judgment](evidence-proof-judgment.md). Supply identified, permitted
comparisons to those methods.

## Recipe 5: distinguish DNA Relatives parent labels from ancestry-side inference

Classic DNA Relatives maternal/paternal filters depend on a tested, connected parent. Check
which parent is connected and what the label actually covers. A surname, ethnic similarity,
or shared haplogroup does not create that parent connection. This requirement is documented
for those DNA Relatives filters, not for every feature using a parent-side label. [O4]

For a "which side?" question, name the exact tool and output before interpreting its label.
Family Phasing / Parental Inheritance estimates ancestry-composition inheritance using
database relatives and can operate without a tested, connected parent. That is a different
output from the classic DNA Relatives Mom/Dad filters. Record whether a side assignment comes
from a connected parent, an inferred group, or an ancestry-composition model. Preserve unnamed
Parent 1 / Parent 2 labels until their identities are established; an inferred side does not
name the common ancestor. The current Premium Parental Inheritance page explicitly describes
Family Phasing without a connected parent; do not carry the older classic parent-based
phasing requirement into that different product. Record the feature name and inference
basis with the result. [O6]

Treat an inferred side assignment as suspect where the database relatives it relies on are
related through more than one path, such as in endogamous families or with double cousins and
other double relationships. A relative known on one side may also carry DNA from the other,
which can pull segments to the wrong parent. Check the affected matches against documented
pedigrees and an identified anchor before sorting matches by this label. The
[GeneaVlogger update discussion](https://www.youtube.com/watch?v=gpq-ePNCr9E) explains this
mechanism for automated side-assignment tools; it does not test 23andMe's feature
specifically and gives no error rate. [S20]

To orient the generated Family Tree, start with an identified cousin or other documented
relative and check their placed branch. Do not assume that the left/right order names your
mother's and father's sides. The 2023 unknown-grandparent workflow combines these anchors,
tree placements and Relatives in Common. [S8]

Open **Family & Friends → Family Tree** and treat an automatic placement as a hypothesis.
23andMe estimates placements from shared DNA and ages, considering the predicted
relationships among matches when it chooses which tree to show.
[S57 @2026-12-11] [O29 @2026-12-11]

When a DNA Relative is missing from the generated tree, check whether they fell outside its
initial selection of up to 20 opted-in matches predicted to be third cousins or closer.
[S19 @2026-12-12] [O29 @2026-12-12] [O30 @2026-12-12] Close relatives with an existing sharing
connection can also appear. [O29 @2026-12-12] If a second cousin or closer opted in after the
tree was generated, look for them in the unplaced list under **Add a relative**. [O30 @2026-12-12]

Check the match's placement against your researched tree and look for new historical records
outside 23andMe. [S66 @2026-12-12] The U.S. Family Tree's **Records & Archives** search was
retired in July 2025. Check any relevant records already saved to the tree, which remain
accessible in the account. [O29 @2026-12-12]

If your account shows who placed you in their **Family Tree**, record the placement as that
person's proposed relationship. 23andMe documents both predicted placements and manual edits
and describes edited relationships appearing in **Relatives in Common**. Check separately for
access to the full tree. [S35 @2026-12-11] [O30 @2026-12-11]

Look for the match's placement in your own tree first. Inspect a match's full tree only
if the owner has granted viewer access. For a tree you manage, review the audience in
**Invite viewers** if the control is available.
[S56 @2026-12-11] [O29 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before selecting either circle, verify the exact authorized 23andMe account, family tree profile and circle identifier, all details that selection sends, and the precise return scope of the highlighted path and preview, including every person whose data may appear. Clear all identifying details for that account and scope and obtain any required permission from the tester and other living people. Keep the inspection local if the destination, exact return scope or permission remains unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before selection.

After clearing the separate circle-view checkpoint, select the approved ancestor circle. If the view shows a highlighted path and relative preview, verify each displayed link against the documented pedigree before entering a name. Leave the identity open if left or right position is the only clue. Continue to the separate tree-edit checkpoint before entering or saving any name. [S78 @2026-12-21]

**Privacy gate:** <!-- privacy-gate: upload --> Entering relatives' names sends those names
and their Family Tree positions to 23andMe. Check visibility to DNA Relatives, connections
and authorized tree viewers, and answer the privacy gate in `SKILL.md` before entering or saving a name.

Label documented ancestors from the parents upward. For an already inspected, verified non-genotyped
ancestor's circle, choose **Add basic info** and enter the cleared verified name. Leave
unidentified circles unnamed. [S57 @2026-12-11] [O30 @2026-12-11]

A large age gap can occur within one generation, according to the podcast excerpt. [S33†]
When one branch repeatedly had children at younger ages than the other, keep a
same-generation relationship in play. Count the parent-child links from each match to
the candidate common ancestor to test the predicted generation. [S34]

**Privacy gate:** <!-- privacy-gate: export --> The local backup copies relationship labels and
tree edits about the tester and living relatives from 23andMe to the user's own device.
Answer the privacy gate in `SKILL.md` before copying.

If the signed-in profile offers a tree recalculation request for a disputed close match,
copy the earlier prediction, tree placement and manual edits to a dated local worksheet.
[S64 @2026-12-12] [O30 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: contact --> The recalculation request identifies the tester's
profile to 23andMe. Answer the privacy gate in `SKILL.md` before submitting it.

Have the account holder submit the recalculation request only if they accept having to
review the placements again. Afterward, compare the same match's DNA Relatives prediction
and tree placement with the earlier record. Check **Add a relative** for manually added
relatives moved to the unplaced list. [S64 @2026-12-12] [O30 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: contact --> Asking a candidate family for a tree and
grandparents' details approaches living people about a possible grandparent line; answer the
privacy gate in `SKILL.md` first.

Build a worklist with four grandparent columns plus **unassigned / multiple lines**. Record
the documentary anchor, provider placement and RIC links separately for each match. When
three grandparent lines are known, investigate a residual group as a candidate fourth-line
lead; lack of links to those anchors does not assign it automatically. Ask the candidate
family for a tree and grandparents' details, then test that lead with the relationship and
evidence recipes. This worklist is synthesis of the source's method.

Use the haplogroup shown in a profile as a bounded search clue. For incompatible calls,
direct-line exclusions, and choosing a more informative test, use
[ydna-mtdna-interpretation](ydna-mtdna-interpretation.md).

Treat a haplogroup search as a lead list, not a count. Test a DNA Relatives keyword search with
a relative whose profile visibly shows that haplogroup. If that known positive is missing,
record the search as unreliable for this profile, not as zero matches. Check that a short label
does not also return longer labels it prefixes. When searching dated relatives exports, use
23andMe's own label string and record each file's tester, download date and approximate match
count. 23andMe's haplogroup tree can skip levels another vendor names, so also count broader upstream labels; a
match may carry only a less specific call. A hit is a contact lead, not a measured Y-DNA match
or proof of your direct line; check its side against a parent's list. No hit covers only the
files searched. The [keyword-search discussion](https://genarchivist.net/showthread.php?tid=1392)
and [a saved-download search thread](https://genarchivist.net/showthread.php?tid=275) report
these failures without establishing their cause. [S24]

If the haplogroup search gives no usable shortlist, open the individual profiles of
matches who may descend from the target line. Compare the maternal or paternal haplogroups
if the match shows ancestry results or shares reports with the tester. Leave unavailable
results unresolved.
[S50 @2026-12-11] [O47 @2026-12-11]

To investigate the tester's direct maternal line, start with an autosomal shared-match group
already narrowed to the target branch. If you are starting from an autosomal match who shares
the tester's fine mtDNA subclade, open that match's **Relatives in Common** to build a candidate group.
[S61 @2026-12-12] [O5 @2026-12-12] Check each candidate's **Maternal Haplogroup** on their
profile where sharing allows. [O47 @2026-12-12]

Prioritize candidates who share the tester's fine mtDNA subclade for direct maternal pedigree
follow-up. Leave unavailable and broader calls unresolved. Even a shared subclade can follow a
different path from the autosomal match. Keep the common ancestor and the source of the autosomal
sharing open until the pedigrees and DNA evidence establish those connections. [S61, O56]

To estimate a target ancestor's haplogroup, search DNA Relatives for that family's rare
surnames and places. For each hit, document the match's direct female line (for mtDNA) or
male line (for Y) back to the ancestor. Use profile fields such as grandparents' birthplaces
and surnames as leads; confirm each generation in records. An autosomal match through the
ancestor does not by itself carry the ancestor's haplogroup. Accept a partial haplogroup only
when at least two documented lines through different children of the ancestor show compatible
calls, and record it at the shared upstream level. One line, or two lines through the same
child, remains a hypothesis. A match's haplogroups show only where that person has chosen to
show ancestry results. 23andMe assigns a paternal haplogroup only to males; one shown for a
woman comes from a linked male relative's result, such as her father's or brother's, so record
it as his call. 23andMe offers no Y or mtDNA matching: DNA Relatives compares shared chromosome
segments, so this is not a measured haplogroup match. For a deeper call or the next test, use
[ydna-mtdna-interpretation](ydna-mtdna-interpretation.md). [S30, O1, O21, O22]

If the DNA Relatives profiles you searched yield no usable haplogroup, limit that finding
to those profiles and leave the ancestor's assignment open. Build a candidate list by
tracing the required inheritance path forward from the ancestor's documented children in
records and trees you already have. [O35] Use the
[lineage and test coverage workflow](ydna-mtdna-interpretation.md#inventory-lineage-and-test-coverage-before-choosing-another-tester)
to check those lines for existing results before choosing a tester. [S30]

## Recipe 6: preserve the five different data products

| Artifact | What it preserves | Practical handling |
| --- | --- | --- |
| Raw genotype file | Tested marker calls | Request separately; allow for processing and email delivery |
| Relatives/match CSV, when offered | The exported match fields at that date | Save the original and inspect its actual columns |
| Cluster matrix CSV | Between-match amounts for selected settings | Save target, thresholds, labels, and date |
| Selected segment table | Coordinates for permitted comparisons | Save focal person, partners, units, and supplied build |
| Ancestry Composition coordinates | Population assignments along chromosomes | Save confidence setting and date |

A raw genotype download does not preserve your match identities or private conversations.
A matrix CSV does not preserve matching-segment coordinates. Ancestry Composition coordinates
describe ancestry assignments; they do not establish a match's shared segment. [S1, S3, S5]

Before a raw-data or account-closure request, have the account holder verify access to the
inbox on file. 23andMe sends the raw-data ready notice and the closure confirmation request
to that address. [S49 @2026-12-11] [O41 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: link --> Changing the sign-in email gives 23andMe the
account holder's replacement address and directs account notices to that inbox. Answer the
privacy gate in `SKILL.md` before the change.

If the address is stale, have the account holder update it in **Account Settings** and confirm
the replacement address from the new inbox. For a Google- or Apple-linked sign-in, follow
23andMe's instructions for that sign-in method before changing the address.
[S49 @2026-12-11] [O42 @2026-12-11] [O43 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: export --> The raw data download is a copy of the tester's
genome; answer the privacy gate in `SKILL.md` before requesting it, and keep the file on the
user's own device. Other preservation exports may include living relatives' match or tree
details. Apply the same gate to those files and keep them on the user's own device.

Request raw data early if preservation matters. According to the Q&A excerpt, Jenny Rappaport
suggests starting in Settings [S45† @2026-12-11]. Open **Account Settings**, choose **View**
under **23andMe Data**, and submit the raw-data request after confirming the profile's date of
birth. Follow the instructions in the ready email and verify the birthdate again to download.
23andMe says the email usually arrives in about a week and can take up to thirty days.
[O8 @2026-12-11] Confirm the email address and retain the request confirmation. Read the current
delivery instructions before promising a download time. Keep this genotype file separate from
DNA Relatives exports.

From the profile menu, choose **Resources → Browse Raw Genotyping Data → Download** as an
alternate entry to the same raw genotype request. After confirming the profile's birth date,
read the warnings, check the acknowledgment at the bottom, and choose **Submit request**.
Retrieve the file using the ready email as above. [S5 @2026-12-12] [O8 @2026-12-12]

Before submitting a closure request, download the files each affected tester wants to keep
and open the local copies to check that they are readable. For a pending genotype request,
wait for the ready email and retrieve the file before submitting the closure request.
[S49 @2026-12-11] [O8 @2026-12-11] [O40 @2026-12-11]

For an authorized closure involving a deceased tester, check the preservation inventory for
the raw genotype file, dated match records and ancestry-coordinate CSV before confirmation.
Record each as saved, unavailable or declined. Confirmation ends access permanently, and
the deceased tester cannot provide a new sample. [S5 @2026-12-12] [O40 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: export --> A PDF or screenshot copies the tester's report,
including any visible ancestry or health results, from 23andMe to the user's own device.
Answer the privacy gate in `SKILL.md` before saving and include anyone else shown in the report.

Save the displayed report as a dated local copy if its charts or labels matter to the research.
Use the report's **Print** control if offered. [O69 @2026-12-12] Choose the local **Save as PDF**
destination where available and open the saved copy to check the relevant panels. Save local
screenshots of results the PDF omits or when PDF saving is unavailable.
[S70 @2026-12-12] [O70 @2026-12-12] Keep the report copy separate from the ancestry-coordinate CSV.

Preserve profile clues, external tree links, useful communications, and the match worksheet
alongside exported files. Start with the closest identified matches and the branch relevant
to the research question. [S5]

Keep pre-breach relatives exports and older cluster outputs as dated originals. Add a new
snapshot instead of overwriting them. A missing person in today's displayed list may reflect
participation, access, or list limits; inspect those conditions before using the absence in
an analysis. The 2024 preservation article describes an outage-era workflow and historical
exports, not the current feature set. [S5, S6]

For snapshots across the October 2024 rollout, distinguish a changed relationship label
from a change in which matches are listed. 23andMe announced improved predictions for all
customers and a separate match detector, HybridIBD, for new ancestry customers and existing
Premium and Total Health members. Existing Ancestry and Health + Ancestry customers needed a
qualifying upgrade at launch. Check when the tester became a customer and which service the
profile had before attributing a change in distant matches to HybridIBD. [S64, O66]

Check **Account Settings → 23andMe Data** for **DNA Relatives Data** on the selected profile.
If the CSV is offered, save it locally and inspect which match and segment fields it contains.
[O41 @2026-12-12] [O58 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Pasting match JSON gives the Genealogy
Explained browser tool the tester's and living matches' identifiers and shared DNA fields present
in the file. Answer the privacy gate in `SKILL.md` and verify local-only processing before pasting.
If either check is unresolved, keep the file on the user's own device.

If the needed match records survive only in an authorized 23andMe JSON file, paste the approved
fields into the Genealogy Explained converter after the gate clears. Choose **Convert to CSV**
and save the CSV locally beside the original JSON. Compare identifiers and amounts against the
original and carry over its date and scope. Leave fields absent from the source file unavailable.
[S27 @2026-12-12] [O67 @2026-12-12]

If the native CSV is unavailable, transcribe the visible **DNA Relatives** rows into a dated
local worksheet and save a local screenshot when it helps preserve the context. Start with
the closest matches. Use recipe 1's fields and add a displayed birth year or shared ancestry
report detail only if it helps the research question. Label any generated tree placement
as a prediction. [S5 @2026-12-12] [O31 @2026-12-12]

Use a working copy of the same tester's archived `*_relatives_download.csv` as the starting
worksheet if one exists. Append newly observed rows from the dated worksheet and keep the
original CSV intact. Leave segment fields blank until you have a segment comparison for
that pair. [S5, O59]

Check saved Genetic Affairs **AutoCluster** results for the same tester. Use the local
workbook for match rows and the chart for recorded shared-match pairs. Carry the report date
and any run thresholds into the worksheet. Leave pairs absent from the archived chart
unassessed. [S5, O60]

If a match is missing from an archived relatives CSV, record `not found in this export`.
Allow for a restricted download count [S38] and check the candidate separately in any saved
DNA Relatives list for the same tester and date. One historical download contained fewer
matches than the on-screen list [S39], so keep the displayed-list status open without that check.

If a previously logged match disappears, retain the last date seen and the saved notes.
Check for confirmed DNA Relatives opt-out or test deletion, either of which can remove a match
from the list. Record the cause as unknown when all you have is the missing row.
[S35 @2026-12-11] [S36 @2026-12-11] [O31 @2026-12-11]

When a useful match is missing from the current list, search the same tester's earlier relatives
exports locally. Keep any recovered row with its export date and use it as a lead for clustering
or family research. [S41]

**Privacy gate before any transfer:** <!-- privacy-gate: upload --> Uploading the genotype file
gives another service the tester's genome and, under its settings, can show the tester in other
users' match lists. Before any upload, answer the privacy gate in `SKILL.md`: record the tester, the
destination and the matching and visibility settings it offers, and require the tester's explicit
permission for that destination and those settings. Permission to test with 23andMe or to analyze
the results does not cover another service. If permission is unclear, keep the file local.

Keep the untouched 23andMe genotype file before any transfer or format conversion, and
preserve transformed copies separately. Check the destination's current acceptance page
for the original chip/file version and live upload availability. A destination's usable
marker set and downloadable output need not reproduce the source file. Transfer advice in
an old tutorial is a lead to verify, not a standing list of working destinations.
For example, MyHeritage's current official help says it no longer accepts DNA uploads;
an older instruction to upload 23andMe there is obsolete. [O13]

If the user requests a privacy or account change, clarify the requested object before
acting: destruction of a stored physical sample, deletion of stored digital genetic/account
data, or withdrawal of research consent. A March 2025 article treats these as separate
actions. Keep one entry for each requested object, with the request date, available provider
response and unresolved questions; do not infer one action from confirmation of another.
Make the user's preservation choices before any separately authorized irreversible action.
A confirmation records what the provider reported; it is not independent verification of
destruction, deletion or an effect on completed research. Where the current request route
or effect is unavailable, leave it unresolved. [S27]

Inventory every profile before account closure. The **Permanently Delete Data** control
covers all profiles still in that account, subject to the provider's stated retention rules.
[S49 @2026-12-11] [O41 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: link --> A profile transfer gives the authorized
destination account holder access to the tester's genetic data and reports in 23andMe.
Answer the privacy gate in `SKILL.md` before initiating the transfer.

Transfer any tester profile marked for preservation to an authorized 23andMe account before
closing the original account. Establish the destination account first. Use the transfer
portal to select the profile, confirm from the original inbox, and have the destination
holder accept from another device. Verify that the profile opens in the destination account
before proceeding with closure. A transfer drops existing and pending Sharing Connections and
cancels pending data requests. Finish wanted downloads first or request them again from the
destination account.
[S49 @2026-12-11] [O44 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: contact --> A support message gives 23andMe Customer
Care the sender's details and may identify a living tester whose profile is in question.
Answer the privacy gate in `SKILL.md` before sending it.

For one-profile removal, leave the account-wide deletion control untouched. Ask 23andMe
Customer Care which option removes the selected profile while keeping the others accessible.
Confirm the scope before authorizing a deletion. [S49 @2026-12-11] [O41 @2026-12-11]

23andMe's owner changed in 2025. On 30 June 2025 23andMe announced that the U.S.
Bankruptcy Court for the Eastern District of Missouri had approved the sale to TTAM Research
Institute, a nonprofit. TTAM completed the acquisition of the Personal Genome Service and
Research Services business lines on 14 July 2025. [O24 @2026-11-12], [O25 @2026-11-12] TTAM
committed to honour 23andMe's existing policies that let individuals delete their account and
genetic data and opt out of research. [O23 @2026-11-12] Before the sale, the attorneys general
of New York and 27 other jurisdictions, including the District of Columbia, sued 23andMe. They
argued that it could not sell customers' genetic data without their consent. [O26 @2026-11-12]
The service now runs as 23andMe Research Institute. Its privacy statement, read on 12 November
2026 (last updated 17 October 2025), says an account can be deleted in Account Settings at any
time, that deletion opts the account out of research and discards the sample, that deletion
cannot be reversed and that it is subject to retention requirements. It also says that 23andMe
and/or its contracted genotyping laboratory will retain genetic information, date of birth and
sex as legal obligations such as the federal CLIA laboratory rules require, even after the
account is deleted. [O27 @2026-11-12] Before advising whether to delete, preserve or transfer
the data, read the current privacy statement and terms; do not rely on guidance written before
the sale.

## Recipe 7: preserve ancestry painting without turning it into matching evidence

When the question concerns an ancestry assignment, use Ancestry Composition's chromosome
painting and confidence controls rather than a match-segment table.

**Privacy gate before saving or importing ancestry coordinates:** <!-- privacy-gate: export, third-party-tool --> Saving
the ancestry-coordinate CSV or a Computed Data file copies the tester's chromosome-level
ancestry assignments, and pasting either into DNA Painter or another painter gives that tool those
assignments. Before saving either file, answer the privacy gate in `SKILL.md` and keep it on the
user's own device; before importing it, record whose results they are, the destination map and who can see
it, and require explicit permission covering this action, this destination and each person's data.
If permission is unclear, keep the coordinates in a local spreadsheet.

1. Record the selected confidence threshold and save the ancestry-coordinate export.
   Current official help specifies NCBI Build 37 for this CSV; keep that build with these
   rows without assuming it establishes the build of a different export. [O7]
2. Compare a second supported confidence setting and retain both outputs. Record which
   assignments persist, broaden or disappear; a changing assignment does not document a
   particular ancestor.
3. Keep these rows labeled as population assignments when painting or importing them.
   They are not pairwise IBD coordinates and cannot substitute for a missing match table.
4. If two matching intervals show different ancestry labels, do not reject the DNA match
   from the colors alone. Official help explains that Ancestry Composition and DNA Relatives
   use different phasing treatments. Check the actual matching evidence separately. [O7]

For steps 1–2, open **Ancestry → Ancestry Composition → Scientific Details** if shown.
At the bottom, select the confidence level in the download panel and choose **Download Raw
Data**. Repeat for each confidence level you want to keep. This button saves ancestry
coordinates for the selected level. Use recipe 6 for the genotype file.
[S5 @2026-12-12] [S13 @2026-12-12] [O7 @2026-12-12]

Inspect population categories before summarizing imported rows. One 23andMe export included both Northwestern European and the narrower British & Irish label [S11].
Keep the original rows and choose a consistent category level for a summary; do not add
nested labels as if they were independent tracts. Record that filtering choice. [S11]

Where a parent has a 23andMe ancestry result, compare the population painted at the same
chromosome interval in both kits. Treat different labels on an interval believed inherited from
that parent as a discrepancy to investigate, not as proof that either label is wrong. The
parent's painted label may be on the copy that was not passed on. Unless phasing or matching
establishes which parent passed on the child's segment, it may come from the other parent. A
[version-update discussion comparing parent and child paintings](https://genarchivist.net/showthread.php?tid=1972)
motivates this check without validating any category. [S26]

If the geographic map omits a population you are checking, read the profile's **Ancestry
Composition** percentages and inspect **Chromosome Painting** for the assigned intervals.
A blank area on the map alone cannot establish that the report has no trace assignment.
[S60 @2026-12-12] [O54 @2026-12-12]

Before relying on a small or trace assignment, open 23andMe's Ancestry Composition white
paper, matching the result's version where identifiable (our precaution; the video does not
address versions). Record that population's published precision and recall. These figures
vary by population, so judge each trace against its own population's figures; do not treat
every trace as noise or every trace as real. They are aggregate performance figures; they do
not prove that this tester's trace is correct. The
[GeneaVlogger white-paper walkthrough](https://www.youtube.com/watch?v=19axV2xDZSU)
motivates this check without establishing current values. [S21]

Keep ancestry overlays in a clearly labeled map or layer, separate from a map of identified
matching relatives. Painting both can help explore an interval, but a matching color is not
an ancestor identification. Check the imported intervals and the original confidence
setting before drawing conclusions from an imported overlay.

The 2022 population-painting tutorial uses the chromosome map's settings menu and
**Import 23andme ancestry composition** to paste its CSV. Use the dedicated population
importer in a separate map and check the imported rows. The same tutorial warns
that Copy 1 / Copy 2 can change parental meaning across chromosomes without identified-parent
phasing. Save those labels verbatim and check the present export's phasing basis; do not
rename Copy 1 globally as Mom from one chromosome. This is a dated export lesson, not a
requirement that every current phasing feature have a tested parent. [S13]

Do not read a population painted on both copies as ancestry from both parents unless both
copies carry it over the same interval. Without identified-parent phasing, one painted copy can
combine maternal and paternal DNA along a single chromosome. A population on Copy 1 of some
chromosomes and Copy 2 of others, or on both copies at different places on one chromosome, may
still come from one parent. Keep its side unknown until a tested parent or other phasing
evidence settles it. Large overlapping regions painted with that population on both copies of
several chromosomes are different: at any one position one copy comes from each parent, so they
can indicate that both parents carry some of that ancestry. [S28]

For a changed ancestry result, open the available **Version History**, compare the new and
previous outputs, and read its **Change Log**. Record both version labels and confidence
settings. The September 2025 version-7 announcement limits that release to V5 customers
with ancestry-service access and gives Premium members a broader previous-version/confidence
history. Compare what this account offers; an algorithm update changes the estimate rather
than documenting a newly inherited ancestor. [S18, O18]

Where the profile-data settings offer a Computed Data download, request it as a further dated
artifact and inspect whether it holds earlier Ancestry Composition versions. A
[computed-data discussion](https://genarchivist.net/showthread.php?tid=730) reports past-version
coordinates in this file, including for recent-chip testers. Keep each row's version or revision
label and confidence level, and compare versions at the same confidence level. Retain the
original before importing it into a third-party painter, whose colors need not match 23andMe's.
The thread does not establish which version is more accurate, nor that the file or menu path is
still offered. [S25]

Where an Ancestry Timeline is offered, record each population's displayed birth range. The cited
presenter interprets it as an estimate of when the most recent ancestor fully of that population
was likely born, assuming the whole share came from one ancestor; keep that reading unresolved
until current help for the feature and the result version establish its definition, and verify it
there before using the range to select generations. It does not mean the population appears in
every generation since that date, and several ancestors may have contributed. Use the range only
to choose which generation of the documented tree to search first, not to identify a particular
ancestor. The [presenter's explanation](https://www.youtube.com/watch?v=bGT_9CcA674)
motivates this reading without vendor documentation. [S22]

For a recent geographic lead, open the Country Match or Genetic Group and save its displayed
confidence label. Inspect a Country Match's available shaded subregions: darker shading
reflects more DNA-sharing participants reporting ancestors there, not a percentage of your
ancestry. Genetic Groups have no subregions; their outlines summarize reference individuals'
recent-ancestor birth locations and can cross national borders. Use the named places to
choose records and compare documented family locations, without assigning a particular
ancestor or parental side from this display alone. Current help gives inconsistent numeric
confidence bands, so retain the actual qualitative label. [S19, O19, O20]

Where a ranked list of match-reported locations is shown for a population (the 2021 videos
show one; check whether the current Country Match display offers it), read it as places that
matches report in their own family information. The presenter says most of those places usually
come from the matches' lines unrelated to their connection with you; treat that as his
observation, not a provider fact, and keep each place's relevance unresolved.
Large metropolitan areas rank high because many people in that population report them. An
unexpectedly small locality is the more useful lead. Hold it as a hypothesis to test against
documented lines, not as an origin. The
[presenter's ranked-list example](https://www.youtube.com/watch?v=bv9KiUV4Os8) and
[a second review](https://www.youtube.com/watch?v=dCLTYFFRPVk) motivate this from his own
understanding, without vendor documentation. [S23]

## Recipe 8: bucket a legacy segment file with a known relative's list

An older all-match segment export can still support a new branch-focused worklist. DNA
Painter's Bucketing tool filters the main segment file by identifiers found in other files;
it does not require a tested parent. [S10]

**Privacy gate before bucketing:** <!-- privacy-gate: third-party-tool, export --> Both files list
third parties' match data, and the companion file belongs to another tester. Before loading either
file, or a filtered result, into DNA Painter, answer the privacy gate in `SKILL.md`: require explicit permission
covering this action, this destination and each person's data in both files, including the
relative's permission for their file, and strip identifiers the tool does not need, as
[AI for DNA research](ai-for-dna-research.md#verification--privacy-discipline) requires. Access to
a relative's file is not that permission. If it is unclear, filter the files locally in a
spreadsheet instead. Keep a downloaded filtered result on the user's device and delete it when the
question is answered.

1. Select your original segment CSV as the main file. Use the correct tester's file; a raw
   genotype download or clustering matrix is a different input.
2. Add an authorized match or segment file from an identified relative on the branch of
   interest. Use the same testing platform so identifiers correspond. Inspect a few known
   matches before filtering. Keep the source tester and file date with each input. [O9]
   If a full companion export is unavailable but the relative's matching IDs are available,
   the tool also accepts a minimal CSV whose first column is headed `BucketMatchID`. Use
   exact IDs from the same platform, not names or IDs copied from another vendor. [O9]
3. Choose inclusion or exclusion deliberately and record all size filters. Inclusion makes
   a branch candidate list. If using a parent's list for exclusion, label the remainder
   **not found in this parent's supplied list**; gaps in that list can remain.
4. Download the filtered CSV, retaining the originals. Inspect it in a spreadsheet or import
   it into a separate DNA Painter map/group for follow-up. [S10, O9]

These buckets use match-list membership, which can include different relationship paths.
They do not establish pairwise matching on the same interval or assign every segment to the
known relative's branch. Inspect useful matches with recipe 4 and the existing DNA judgment
recipes, especially in endogamous families.

Check unexpected bucketed matches individually before assigning a branch. In Perl’s test, his father-in-law and a second cousin had 17 bucketed matches in common across lists of more than 10,000, although he knew of no relationship between the two testers [S10]. Return to the individual shared-match evidence for the proposed branch.

## Recipe 9: improve a Reconstructed Ancestor through verified tree placements

Where the feature is available, use it to explore an ancestor's partial ancestry profile.
It depends on DNA relatives placed in the Family Tree. The October 2025 tutorial demonstrated
an early beta; the March 2026 official launch describes parents and grandparents. Check
current eligibility rather than copying the tutorial's beta-enrollment requirement. [S12, O11]

Read the ancestor profile's estimated population percentages alongside its reconstruction
completeness. [O63 @2026-12-12] For match research, use the tester's **DNA Relatives** list and
the worksheet in recipe 1. [O62 @2026-12-12] According to the October 2026 livestream excerpt,
the reconstructed profile itself offers no database match search. [S63† @2026-12-12]

1. Save the ancestor label, displayed reconstructed amount/completeness, available ancestry
   view and listed contributing relatives before changing the tree.
2. **Privacy gate:** <!-- privacy-gate: link --> Placing a DNA Relative attaches a living
   person's tested profile to the Family Tree; check who can see the Family Tree and its
   placements under the current settings and answer the privacy gate in `SKILL.md` before
   placing the relative.
   Verify the identity and descent of a useful DNA Relative. Check their current placement
   and relevant alternate paths before adding or correcting their position.
   Attach the actual DNA Relative to the right tree person; merely typing an ancestor's name supplies
   no additional tested DNA. [S12]
3. Revisit the profile after the tool updates. Save the date, placed relative and changed
   output. The vendor says additional placed relatives can make a profile more complete;
   a change is not guaranteed for every added person. [O11]
4. Inspect contributing relatives where that view is offered. Resolve misplaced donors
   before using the ancestor's population breakdown in further research. [S12]

Apply the privacy gate in step 2 to both placement procedures below. When checking
who can see the placement, include edited relationship labels in **Relatives in Common**.
[O30 @2026-12-11]

For a verified correction in step 2, first create the empty circle for the correct
relationship if needed. Select the relative's circle, choose **Edit** beside the
relationship label, select **Move person**, then select that empty circle.
[S57 @2026-12-11] [O30 @2026-12-11]

For a verified match missing from the tree, open **Add a relative** at the bottom right
and check the unplaced list. Select the actual DNA Relative and then the correct empty
circle. If the match is absent from the list, open their DNA Relatives profile and use
**Manually add to tree** below the relationship information.
[S57 @2026-12-11] [O30 @2026-12-11] [O48 @2026-12-11]

Tree placement is an input. Do not move an uncertain relative between candidate brothers
and treat a fuller reconstruction as proof of which brother was the ancestor. Endogamy and
multiple paths can also impair attribution. Preserve the result as a partial model, separate
from your documentary tree and independently tested relationship hypothesis. [S12, O12]

## Recipe 10: export and group visible matches with Genealogy Assistant

The April 2026 visual-tagging article points to Genealogy Assistant for 23andMe shared-match
groups. Its developer separately documents match-list and shared-match CSV downloads.
These are extension operations, distinct from a native 23andMe export. Check the extension's
current installation, license and feature settings before relying on them. No extension was
installed or used on a private account for this recipe. [S15, O14, O15]

**Privacy gate before using the extension:** <!-- privacy-gate: third-party-tool, export --> These
features run a third-party extension inside the signed-in DNA Relatives pages and save matches'
names, amounts, relationships and links, up to the whole accessible list. Before enabling any of
them, answer the privacy gate in `SKILL.md`: record the tester and the fields each export collects, inspect the extension's
current permissions and where it sends or stores data, including its saved groups, and require
explicit permission covering the extension, each export and the people's data it collects. Keep
the CSVs private and local. If permission or the extension's data handling is unclear, do not
install or run it; use the manual worklist in recipe 11.

1. Enable **23andMe Download Matches Pages as CSV File** in the extension panel and open
   DNA Relatives. Type a page count, or click **select all** for every page from the one you
   are on; the download follows the list's on-screen filters and sort order. Download the CSV
   and retain tester, retrieval date, filters and chosen scope. Developer-documented
   columns include shared amounts, segment count, predicted relationship, star status,
   Groups, Match GUID and Match URL. Check several IDs and amounts against visible rows.
   [O14 @2026-11-12]
2. For a particular anchor, enable **23andMe Download Shared Matches as CSV File** and open
   that match's Relatives in Common. Choose the page scope and download. The documented CSV
   separates your shared amounts from **Shared cM with Match** and **Shared Percentage with
   Match**, retaining URLs and GUIDs. Use those labeled quantities to populate the anchor
   worksheet rather than transcribing each between-match value. Record the focal tester
   and anchor with the file. [O15 @2026-11-12]
3. To label that cohort, enable **23andMe Add Groups to Shared Matches**, open **Add/Manage
   Groups**, and create the intended group. Select individual matches or use **Select all**
   for every page from the one you are on, then assign the selection to that group. The
   developer says groups belong to the DNA test being viewed and are kept in the browser.
   Save the cohort scope and export its Groups field for your local index. [O16 @2026-11-12]
4. Use a consistent color/name scheme across platforms, as the practitioner article proposes.
   Keep a candidate-branch label distinct from a documented relationship. A structured name
   such as `branch=Tulchin | status=candidate` is our synthesis. Join 23andMe snapshots using
   sample-checked 23andMe IDs; use an explicit verified mapping for another provider's IDs.
   A group label alone does not assign every member to an ancestor. [S15 @2026-11-12]

For quick relationship-range exploration, the extension also offers a **DNA Painter Shared
cM Tool** button on a match profile. Its developer explicitly says it converts the displayed
percentage to cM before opening the calculator. Keep that conversion separate from directly
reported amounts. The CSV help pages say their cM fields are likewise worked out from
23andMe's shared percentage: preserve the percentages and label the cM fields as
extension-produced rather than assuming measured autosomal-only totals. Use recipe 2 when
selecting calculator inputs. [O14 @2026-11-12], [O15 @2026-11-12], [O17 @2026-11-12]

These exports collect the accessible match pages described by the developer. They do not
establish matching-segment endpoints or restore a native bulk segment download. Keep each
export as a dated snapshot and preserve the original column names. Current documentation
was checked; actual account/browser behavior remains untested.

## Recipe 11: build a manual Leeds worklist from Relatives in Common

When native Clustering is unavailable but Relatives in Common is accessible, organize the
visible matches in a manual color chart. The March 2022 tutorial demonstrates spreadsheet
seed iteration; its former bulk-download route and fixed percentage conversions are dated
examples. Start with the quantities and access checks in recipes 1–2. [S16]

Before shortlisting Leeds seeds by shared amount, sort DNA Relatives by **Percent Related**
and inspect the displayed amount for candidates ranked low by **Strength of Relationship**.
Use the autosomal scope check in recipe 2 before applying a cutoff.
[S47 @2026-12-11] [O4 @2026-12-11]

1. Make one row per selected match with its stable ID/link, displayed amount/unit, predicted
   and identified relationships, and retrieval date. Choose the cohort for your branch
   question. Known second cousins can help seed a grandparent-line exploration; keep
   descendants and closer family as separate anchors because they can span several lines.
2. Give the first eligible uncolored seed a column/color and record which person started it.
   Open that seed's Relatives in Common. Color people present in both that list and your
   selected cohort. Keep the source list or retrieval date with the run.
3. Repeat with the next eligible uncolored person until the cohort has been examined. If a
   person appears in several seed lists, preserve every membership. Mark a withheld or
   unexamined list as unavailable rather than recording an empty group.
4. Research the groups using documentary anchors. If a seed joins a broad set, save a
   separate run from a documented alternative seed and compare the additional people. The
   tutorial suggests trying a known second cousin and then a stronger match in that group. Preserve
   both seed identities and runs. [S16]

Overlapping colors record shared-list membership. They do not identify a matching interval
or establish segment triangulation. Four colors alone do not identify four grandparents.
Use the chart to select family research or a permitted comparison with recipe 4. Extension
groups can store labels where available, alongside the local chart and seed record.

## Recipe 12: carry a match into an unconnected research-tree branch

An external research tree can hold an identified match's family while their relationship to
the tester remains unresolved. A 2021 Family Locket tutorial demonstrates private Ancestry
trees, floating branches, custom tags and person notes. Use a tree tool that supports
unconnected people and check its present controls. [S17]

**Privacy gate before adding a match:** <!-- privacy-gate: third-party-tool --> An external research
tree stores the match's identity, amounts, haplogroups and notes with that service, even when the
tree is private and unsearchable. Before adding a match (steps 2 and 4), answer the privacy gate in
`SKILL.md`: record the match and the fields to be stored, inspect the tree's current privacy and
searchability settings, and require explicit permission covering this action, this destination
and each person's data. If permission is unclear, keep this branch work in local software or files
instead.

1. Create a research tree and choose its privacy/searchability settings. The tutorial's
   unknown-parentage project uses a private, unsearchable tree. Record the focal tester and
   research purpose.
2. Add a useful 23andMe match as an unconnected person or floating branch. Use the tool's
   supported creation route and verify that no unsupported parent/child connection remains.
   The dated demonstration adds a new person from a record or temporarily connects a person
   and then removes only that connecting relationship.
3. Tag the person with provider and focal tester. Retain their match ID/link, amount/unit,
   predicted relationship, available X status and haplogroups, reported surnames/places,
   and useful Relatives in Common in dated notes beside the source observations. [S17]
4. Research their parents and grandparents from records and tree leads. Add other useful
   matches as separate branches and compare documented ancestors. Join a branch when the
   identity and relationship have support; keep competing placements separate.

Keep haplogroups in labeled notes or research fields rather than using them as parent names.
A shared haplogroup or X match alone does not identify a mother. This external tree remains
separate from generated 23andMe placements and reconstruction inputs in recipes 5 and 9.

## Prompt patterns

These are original workflow prompts; supply the worksheet and files they request.

### Choose the next workable comparison

> Given this 23andMe capability sheet, target profile, and sharing states, list the
> comparisons I can perform now. For each blocked comparison, identify the missing
> permission or data field and a concrete next action. Keep unavailable results explicit.

### Read a numeric matrix

> Validate these cluster CSV identities and sample pair values against the supplied checks.
> Rank three useful follow-up matches for researching [named branch]. Explain the choice
> using between-match amounts, verified identities, activity, and available permissions.
> Keep cluster membership separate from segment coordinates and ancestor attribution.

### Prepare a segment import

> Reshape these copied segment rows for [tool]. Preserve the original columns and retain
> focal profile, partner, chromosome, endpoints, units, supplied build, and retrieval date.
> Report any missing required field before creating an import-ready table.

### Audit the preservation packet

> Inventory these files by artifact type: raw genotypes, relatives export, cluster matrix,
> selected matching segments, and ancestry assignments. Identify which match identities,
> settings, permissions, dates, and communications still need a local record.

### Make a branch worklist from archived files

> Given these dated 23andMe segment and match files, identify compatible inputs for a
> known-relative bucket. Preserve the source IDs, tester and date. State the inclusion or
> exclusion rule, validate sample IDs, and label what the resulting membership can establish.

### Audit reconstruction inputs

> Given this Family Tree placement list and the ancestor profile's contributing relatives,
> identify which placements are documented and which depend on a hypothesis. Propose a
> useful verified addition and the before/after fields to save. Keep the reconstruction
> output separate from evidence used to establish the relationship.

---
id: "myheritage-dna-match-investigation"
title: "MyHeritage DNA match investigation playbook"
summary: "Investigate MyHeritage DNA matches: the right kit, filtered shortlists, shared-match values, triangulation and Theory of Family Relativity."
kind: "platform"
scope: {"platforms": ["myheritage"], "tasks": ["MyHeritage DNA match investigation, kit relinking, largest-segment sorting, labels/favorites, Shared DNA Matches, Theory of Family Relativity or an investigation follow-up."]}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "MYHERITAGE-DNA-MATCH-INVESTIGATION-01", "text": "Save empty results with their actual query, kit, filters and date. Do not fill an unshown DNA measurement with zero or infer that a person outside the list has no shared DNA."}]
handoff: ["ai-for-dna-research"]
checked: "2026-11-12"
checked_basis: "Rechecked 2026-11-12"
capabilities: {"browse": ["myheritage", "FamilyTreeDNA Discover", "FamilyTreeDNA Chromosome Browser", "dna-painter"], "local_script": [], "extensions": [], "data_transfer": ["export", "link", "publish", "third-party-tool", "upload"], "contact": ["contact"]}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 250}
---

# Recipe: MyHeritage DNA match investigation playbook

## Contents

- Goal
- 1\. Start with the right kit and preserve theories before relinking
- 2\. Build a shortlist without losing matches behind an old filter
- 3\. Use labels for branches, notes for evidence, and favorites for follow-up
- 4\. Turn shared matches into specific comparison candidates
- 5\. Use the triangulation shortcut, then compare smaller subsets
- 6\. Audit a Theory of Family Relativity one connection at a time
- 7\. Recover genealogical leads when the match's tree is missing or private
- 8\. Send a message the match or manager can answer
- 9\. Resume with comparable snapshots and a preserved evidence packet
- Artifact schemas

## Goal

Produce a small, reproducible investigation packet: a match shortlist, dated notes and labels,
specific shared-match or segment observations, checked theory paths, and a follow-up queue.
Choose the workflow that answers the current question; running all nine is unnecessary.

**Privacy gate:** <!-- privacy-gate: export --> Exports of match and segment data hold living
matches' DNA data; answer the privacy gate in `SKILL.md` before delegating or running an export.

Use the companion **DNA data export** procedure for export schemas and **DNA match clustering**
for Leeds, AutoClusters and network mechanics. These separate procedures are outside this
playbook; check their availability in your research workspace before delegating those tasks.
Use [DNA research judgment](../../genealogy-research-recipes/recipes/ai-for-dna-research.md) for
relationship inference, endogamy and evidence weighting. This playbook supplies the MyHeritage
working loop and records, rather than another clustering or cM interpretation method.

## 1. Start with the right kit and preserve theories before relinking

**Use when:** managing several relatives' kits, or a kit appears disconnected from its tree.

1. Select the tested person's kit. Record the tested person, kit identifier as displayed, manager,
   linked tree/profile URL, and research question. Keep manager and tested person separate.
2. Inspect the linked profile before interpreting surnames or theories. Compare its identity,
   parents and tree context with the intended tested person; a matching display name is insufficient.
3. Record which tools this kit can open. An inaccessible tree, Shared DNA Matches panel or theory
   is an access limitation, not an empty result. Advanced-tool access depends on the current
   subscription or the kit's existing unlock status; check the current entitlement page.
4. Before correcting a wrong assignment, save every theory you need: match URL, proposed
   relationship, each path and its component links, displayed confidence, review status and date.
   **MyHeritage says reassignment permanently deletes existing Theory of Family Relativity data.**
5. **Privacy gate:** <!-- privacy-gate: link --> Reassignment links a living relative's DNA kit
   to a tree profile; answer the privacy gate in `SKILL.md` first. For a genealogy kit, use Manage DNA kits → kit menu → Re-assign kit to a different person,
   selecting the correct existing profile where available. Before the final Save, verify that
   you have that person's permission to manage their DNA data and check the permission box.
   Stop if permission is missing. Record the permission reference and attestation date in the
   session header, then save and recheck the association.
   The documented reassignment procedure does not apply to DNA Health kits.

On desktop, open the **DNA** tab if it appears on your own tree profile or on a relative's
profile for a kit you manage. Select the tested person's available results [S61 @2026-11-21].
If the tab is missing, open **DNA → Overview** and check which tester is selected
[S62 @2026-11-21].

To switch testers, use the selector beside the name at the top of the DNA results page. It
may appear as an arrow next to **This is you**. Verify the name after selecting the other
tester. Switching between results tabs keeps that tester selected [B3 @2026-12-11],
[S62 @2026-12-11].

When you are checking a kit by its identifier, use **DNA → Manage DNA kits**. Open the
three-dot menu on that kit's row and choose **View DNA Matches** or **View Ethnicity Estimate**
when offered [S112 @2026-12-11], [S113 @2026-12-11]. Recheck the tester on the results page.

**Privacy gate:** <!-- privacy-gate: link --> Assigning an unlinked kit connects a living tester's
DNA kit to their tree profile on MyHeritage. Answer the privacy gate in `SKILL.md` first.

If a managed genealogy kit has no linked profile, open **DNA → Manage DNA kits** and check
the kit's three-dot menu for the assignment option [S131 @2026-12-11], [S62 @2026-12-11],
[S113 @2026-12-11]. With the gate cleared, link the kit to the verified tester's profile in
the intended tree and reopen the kit to confirm the link. Check that association before waiting
for a later Theory of Family Relativity run [S131 @2026-12-11], [S11 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: publish --> Sharing a kit's results gives another person a
living tester's DNA matches, ethnicity estimate, Genetic Groups and family-site access
[S2 @2026-11-21]. That can expose living people in the matches and tree. The invitation sends
the collaborator's email address to MyHeritage [S2 @2026-11-21]. Answer the privacy gate in
`SKILL.md` first.

Before inviting a collaborator, review the linked family site's tree permissions. Acceptance
gives the collaborator family-site membership [S1 @2026-11-21], [S2 @2026-11-21]. For view-only
tree access, open **Family Tree → Manage trees → Edit tree settings → Permissions**. Restrict
editing to the webmaster, or allow the webmaster and site managers if the collaborator is a
regular site member [S1 @2026-11-21], [S63 @2026-11-21].

Keep your account password private when a helper such as a DNA coach works a kit
[S1 @2026-11-21], [S3 @2026-11-21]. Use **DNA → Manage DNA kits** → the kit's three-dot menu →
Share DNA results with a collaborator; only someone allowed to
invite members to the kit's family site can send the invitation [S2 @2026-11-21],
[S3 @2026-11-21]. Use this workflow for an adult tester and adult collaborator. Verify that
the collaborator has two-factor authentication on their own account before they open the
results [S1 @2026-11-21]. With the gate cleared, enter the collaborator's email address and
click **Share**. MyHeritage prompts invitees without an account to create one upon acceptance
[S2 @2026-11-21].

Check the arrow beside the kit number in **Manage DNA kits** before assigning any kit work.
Yellow means the invitation is pending, and green means the collaborator accepted
[S2 @2026-11-21]. Hover over the arrow to verify the collaborator's name if shown
[S1 @2026-11-21].

After accepting an invitation, choose the tester's entry with the shared-kit label in the DNA
kit selector. Verify the selected tester before reviewing **DNA Matches**, **Ethnicity Estimate**
or **Genetic Groups** [S1 @2026-11-21], [S2 @2026-11-21]. The collaborator can contact matches
and view or edit the tree as its settings allow. The collaborator cannot download raw data,
delete, reassign or reshare the kit, or change its DNA privacy preferences, and does not see
the notes and labels already on the matches [S2 @2026-11-21], [S1 @2026-11-21].

To change collaborators, check who already has access in **Manage DNA kits**. MyHeritage's
sharing announcement describes one collaborator per kit [S1 @2026-11-21]. In the kit's
three-dot menu choose **Remove results sharing** and confirm. Check that sharing has ended,
then send the replacement invitation through the privacy gate above for the new recipient
[S1 @2026-11-21], [S2 @2026-11-21], [S3 @2026-11-21].

If the former collaborator should also lose tree access, check their membership separately in
**Home → Site members** [S64 @2026-11-21].

To end your own access as a collaborator, find the kit at the bottom of **Manage DNA kits** and
choose **Remove shared kit** from its three-dot menu. This removes the kit from your access list
[S1 @2026-11-21], [S3 @2026-11-21].

**Privacy gate:** <!-- privacy-gate: export --> Downloading a raw DNA file exports the tested
person's genetic data; answer the privacy gate in `SKILL.md` before downloading it.

If one tested person has several MyHeritage kits (for example an upload and a lab-processed test),
record each kit's identifier and processing type before comparing their match lists or cM values.
MyHeritage's FAQ, as read in [GeneaVlogger's review](https://www.youtube.com/watch?v=arP83dD_7a0),
says the downloaded raw-file header states the processing used and that array-processed kits are
not reprocessed. Take the type from the header, otherwise record `not_observed`; do not infer it
from purchase date. This source does not measure how results differ between kit types.

An uploaded kit can only be an earlier one: MyHeritage's help (page dated 21 July 2026) says
DNA uploads are no longer supported. It says nothing about kits uploaded before the change, so record
what such a kit currently shows in the account rather than assuming its matches are gone or
complete.

Keep checking an earlier array kit or a previously uploaded kit for new matches
[S42 @2026-11-18]. MyHeritage's whole-genome sequencing FAQ says both can match testers whose
samples were sequenced [S31 @2026-11-18]. A new test is unnecessary just to keep looking for matches.

**Privacy gate:** <!-- privacy-gate: publish --> Expanding DNA match visibility on MyHeritage
reveals living testers' ethnicity estimates or shared segment positions and lengths to their DNA
matches. Answer the privacy gate in `SKILL.md` first.

For a previously uploaded kit, check what the tester wants their matches to see [S133 @2026-12-11].
Open **My Privacy → My DNA preferences** on the family site. Review the separate preferences
for ethnicity estimate visibility and for viewing and downloading shared segment details
[S70 @2026-12-11], [S134 @2026-12-11]. Check them separately from **Enable DNA Matching**.
Record any missing control as `not_observed`. Check which managed kits each preference affects.
With the gate cleared, save the authorized sharing choices.

**Privacy gate:** <!-- privacy-gate: upload --> Retesting sends a living tester's activation
code, consent and any required birth date to MyHeritage [S122 @2026-12-11]. Their cheek swab
and kit code go to its testing lab [S123 @2026-12-11]. Answer the privacy gate in `SKILL.md` first.

If the tester chooses a WGS retest for a comparison, keep the earlier array kit. With the gate
cleared, have the tester activate and return a separate MyHeritage kit for sequencing
[S120 @2026-12-11], [S121 @2026-12-11].

When both results are ready for the same tester, open the array and WGS results from their
separate rows in **Manage DNA kits** [S120 @2026-12-11], [S121 @2026-12-11], [S113 @2026-12-11].
Compare **DNA Matches** under the same filters. For other features the question calls for,
such as **Ethnicity Estimate**, compare the equivalent view on each kit [S121 @2026-12-11].
Record each observation and any differences under the kit identifiers they describe.

### Before replacing the whole linked tree

**Privacy gate:** <!-- privacy-gate: link --> Relinking kits to a replacement tree moves living
testers' DNA kits onto new profiles; answer the privacy gate in `SKILL.md` before each change.

While both trees remain accessible, list the affected kit identifiers and map each old
tree/person reference to its intended replacement. Confirm that the tested person's
profile exists inside the replacement tree using the identity checks above; resolve
absent, ambiguous or inaccessible profiles before removing their old mapping.
Reuse steps 4–5 for theory preservation, permission and reassignment. After an authorized
change, reopen each affected kit and compare its actual linked tree/person with the
crosswalk; record the check date and leave unobserved associations unverified.

This preflight addresses the tree-replacement question in [MyHeritage's 2022 Q&A](https://www.youtube.com/watch?v=0TUlka43n2I).
It supplies no guarantee that replacing a tree preserves links or deleted theories.

**Output:** one session header plus a saved theory packet before any reassignment;
for a whole-tree replacement, also the old/new kit-profile crosswalk and observed links.

## 2. Build a shortlist without losing matches behind an old filter

**Use when:** too many matches, a new branch question, or a surname search seems unexpectedly empty.

1. Start from the selected kit's DNA Matches list. Clear the text search and explicitly inspect
   and remove every unrelated active filter, including labels. Clearing a search is not evidence
   that all filters reset.
2. Write one research question: for example, “Which matches could help identify this grandparent's
   parental village?” Choose a documented relative as an anchor when one is available.
3. Make separate passes for relevant surnames and useful tree information using available
   search/filter controls; inspect ancestral places within match review. Try recorded spelling
   variants. Combined filters use AND: adding a tree or label condition narrows the search.
   The Location filter describes the match's country of residence, not ancestral origin.
   Log the exact query and active filters for each pass; one pass is not whole-list coverage.
4. Use Relationship → Extended Family, then Sort by → Largest segments, where available, as an
   optional pass for closer potential anchors. MyHeritage's Extended Family category covers first
   cousins once removed through second cousins twice removed; third cousins and more distant
   matches are in Distant Relatives. Before interpreting coverage or an empty result for a
   distant-branch question, also run a Distant Relatives pass or remove the Relationship filter.
   Log the remaining query and filters for that pass. Inspect tree-bearing candidates and record
   the chosen sort.
   Save a manageable shortlist with match links, total shared cM, largest segment and segment count
   where displayed, tree availability, reason selected, and next action. A tree or relevant place
   can make a moderate match more useful for this question than an uninformative higher-cM match.
5. Save empty results with their actual query, kit, filters and date. Do not fill an unshown DNA
   measurement with zero or infer that a person outside the list has no shared DNA.

From **DNA → Overview**, choose **View DNA Matches** to enter the list without applying an
Overview filter. Select a relationship category or its ring to enter with that category applied
[B3 @2026-12-11]. Use **Close Family** for an immediate-family-through-first-cousin pass
[S52 @2026-12-11]. On arrival, use **Filters** if the toolbar is hidden and verify the active
filters before logging coverage [B3 @2026-12-11], [B8 @2026-12-11].

Open the **DNA Matches** search with the magnifying glass for the deceased ancestor's surname.
If the search offers field choices, select ancestral surname to look inside match trees. Use
the all-fields search to include match names. For each useful hit, check which person carries
the surname before using it as a lead [B3 @2026-12-11], [B8 @2026-12-11].

When current residence matters to a surname pass, combine the search with **Locations** and
sort that subset by name or shared DNA [B3 @2026-12-11], [S52 @2026-12-11]. Log the result as
the intersection of the name query and the residence filter. For an ancestral-place question,
repeat the surname pass with **Locations** cleared before closing the search.

Use **Sort by** on the full or filtered **DNA Matches** list. The default **Shared DNA** ranks
by total shared DNA. Choose **Shared segments** to rank by count, **Full name** for alphabetical
review, or **Most recent** for a new-match pass when offered [B3 @2026-12-11], [B8 @2026-12-11].
Record the sort with the pass.

On the match card, use **DNA Match quality** to find the **Shared segments** count and the
**Largest segment** length in cM for the shortlist [S143 @2026-12-12], [S144 @2026-12-12].

When tracing a branch from a historically endogamous Jewish community, run a shortlist pass
with **Sort by → Largest segments** [B8 @2026-12-12]. If two matches share similar totals, check
the one with a longer shared segment first [S141 @2026-12-12], [S142 @2026-12-12]. Keep both
measurements in the shortlist and leave the relationship provisional.

Use **Filters → Tree details → Has family tree** when the shortlist needs pedigrees, including
trees with no flagged shared surname or Smart Match [B3 @2026-12-11], [S52 @2026-12-11]. Check
whether you can open each tree you need.

Use **Tree details → Has shared surnames** for a pass looking for any ancestral surname the two
trees share [S51 @2026-11-20], [S52 @2026-11-20]. To look for a particular surname, run a separate
ancestral-surname search with that filter cleared, especially if the name is still missing from
the tester's tree.

Run a separate **Tree details → Has shared place** pass when geography could identify useful
pedigrees [S52 @2026-12-12], [S149 @2026-12-12]. Open the shared ancestral places in match
review [S129 @2026-12-12] and check them against the target place and period. Run the
match-residence pass separately.

To find leads for a target branch, search **DNA Matches** for the deceased ancestor's surname,
then choose **Filters → Tree details → Has Theory of Family Relativity**. Keep the same query
and switch **Tree details** to **Has Smart Matches** for a separate pass
[S86 @2026-12-11], [S87 @2026-12-11], [S52 @2026-12-11]. Open the surviving theories and tree
matches and check which people and branches they actually connect.

For a recent immigration question, open **DNA → Overview** and select the country of departure
in the match-location chart or list to open **DNA Matches** filtered by country of residence
[S52 @2026-12-11], [S91 @2026-12-11]. Use the displayed count to plan a pass through accessible
pedigrees for ancestors in the target place and period [S90 @2026-12-11].

When a match card shows a name in brackets after the original, use the Global Name Translation
rendering as a spelling lead. Save both forms with the match's identifier and verify the person's
identity before joining records across scripts [S47 @2026-11-20], [S49 @2026-11-20].

If a name has no transliteration in **Shared DNA Matches**, check **Review DNA Match** for the
bracketed form. If a new-match email shows a transliteration, flag it as a spelling lead and
check it against the match card. Respect a private name and leave its translation unobserved
[S49 @2026-11-22].

For an unknown branch, keep documented matches as anchors and make a separate shortlist of
unplaced matches. Start with a strong unplaced match whose tree or shared matches can move
the question forward. Leave its side open while you test whether it connects to a branch already
documented [S68].

If the first company's list stalls and relatives on the target branch are reported to use
MyHeritage, review an existing authorized MyHeritage kit for the same tester. If a parent helped
sort the first list, include that parent's authorized kit when available. Compare the tester's
results across services for new leads. Log each match under the kit and service that returned it
[S53], [S54].

If the first service gives no usable lead, review any other authorized kit already available for
the same tester, even before you know whether the target branch uses that database. Record the
kit and service that yielded each lead [S68].

When two full siblings' authorized kits are available, run the same shortlist pass for both.
Keep useful matches seen on either list, recording which kit returned each one. Siblings can
inherit different segments and have different matches [S69], [S81].

For a client project, repeat the **DNA Matches** shortlist pass on kits already shared with
you for the project by other documented descendants of the research subject
[S178 @2026-12-12], [S2 @2026-12-12]. In the private packet, record the tester and kit that
returned each lead.

**Privacy gate:** <!-- privacy-gate: upload --> A new DNA test sends the living tester's kit
activation data to MyHeritage and their cheek sample to its testing lab. Answer the privacy gate
in `SKILL.md` first.

If there is no existing kit and the tester chooses this search, use a new MyHeritage DNA test
for the tester who needs matches [S55 @2026-11-20]. Treat the reported use of the site as a
reason to check that database. Leave relatives' testing status open until you have evidence.

Return to the kit’s DNA Matches list when AutoClusters leaves a lead out of the chart. Its thresholds select only a subset of the kit’s matches [S33 @2026-11-18]. One researcher’s only promising match shared 2.3% and did not appear in the chart [S32 @2026-11-18]. Keep that match on the shortlist.

Before working through a saved AutoClusters chart, review relevant close matches in **DNA Matches**
that share more than the run's maximum cM with the tester [S152 @2026-12-12]. Use the upper cutoff
reported for that kit in the run's ReadMe [S99 @2026-12-12], [S102 @2026-12-12].

Read each colored block in AutoClusters as one shared-match group. To check a specific pair, read the
cell where the two different matches' names intersect. A colored cell shows that they match
each other and the tester. Some pairs within a block have no displayed link
[S102 @2026-12-11], [S33 @2026-12-11].

Before interpreting a missing match or a blank cell, read the cutoffs for that run in the HTML
report or ReadMe PDF. For an omitted match, compare its cM with the tester against the report's
minimum and maximum. For a blank cell between two listed matches, compare their cM with each
other against the separate shared-match minimum if that measurement is available. Leave the
reason for an omission open if the cutoffs do not explain it [S102 @2026-12-11], [S103 @2026-12-11].

When a documented branch has no AutoClusters block, find its known matches in **DNA Matches**
and compare them with that run's chart and ReadMe [S179 @2026-12-12], [S99 @2026-12-12]. Check
whether the ReadMe lists any of those matches as excluded for lack of shared matches or cluster
partners [S180 @2026-12-12]. Record how many documented branch matches you found in the list and
how many appear in the chart. Keep the unclustered matches on the branch worklist.

Read the first block in the original MyHeritage AutoClusters chart as the group with the most
members. Treat its position as a rank by member count alone [S105 @2026-12-11], [S106 @2026-12-11].
If you already have a chart reclustered by Genetic Affairs, inspect nearby blocks for cross-cluster
links [S105 @2026-12-11], [S106 @2026-12-11]. Use workflow 6 to test what connects those groups.

For a branch-specific AutoClusters review, start with a block containing a match already
documented on that branch. Use that match's pedigree to choose which surnames and ancestral
places to compare across the block [S129].

To extend that worklist, check the anchor's shared matches for weaker candidates outside the
chart. Compare their available trees for the group's surnames and ancestral places [S149],
[S129]. Record a candidate's link to the anchor and any pedigree overlap in the private
worklist. Keep the report's original roster intact and leave the candidate's branch provisional.

When prioritizing clusters by shared DNA, find the tester's highest-total-cM match in
**DNA Matches** first. If that match is in the AutoClusters chart, start with its cluster
and compare the members' pedigrees for a candidate common ancestor [S98].

A failure-to-pay maintenance warrant gave Fuller a possible father’s surname to search in DNA Matches. She reports that his First World War personnel file held court papers in which he admitted paternity and agreed to maintenance [S37]. Compare identifying details such as occupation and next of kin in the personnel file with the warrant and other records [S38]. Record the documentary admission separately from the surname hit.

Do not read few or no Russia-resident matches, or Russian matches missing from an older list,
as evidence about relatives living in Russia. MyHeritage stopped selling DNA kits in Russia at
the end of February 2020 [S4 @2026-11-12]. In emails reported on 31 December 2024, it told Russian users
that their accounts and associated data would be permanently deleted by 1 February 2025
[S5 @2026-11-12], [S6 @2026-11-12]. According to the published exchange, the company said that earlier messages would remain with the sender identified as a deleted member [S6 @2026-11-12]. Log the change in account or message status separately from any inference about the family.

**Privacy gate:** <!-- privacy-gate: contact --> Asking a Cousin Finder relative about DNA testing
contacts a living person; answer the privacy gate in `SKILL.md` first.

Outside the DNA Matches list, MyHeritage's tree-based Cousin Finder lists relatives found through
family trees, including people who may never have tested. Record each entry as a tree assertion
that is only as good as the trees behind it. Do not treat it as a DNA match or a DNA-supported
relationship, and do not give it shortlist cM fields. In one Cousin Finder comparison, relatives who had tested only elsewhere appeared without the “DNA Match” marker. Relatives with a MyHeritage test or upload could carry it [B18]. For an unmarked person, check other companies, or ask the relative when contact is authorized, before planning a test.

**Output:** shortlist rows and a search log, including filtered negative searches.

## 3. Use labels for branches, notes for evidence, and favorites for follow-up

**Use when:** revisiting the same matches or sorting observations into several possible branches.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Saving a note sends text about the living tester and match to MyHeritage.
Answer the privacy gate in `SKILL.md` first. Keep uncleared details in the private packet.

1. Define a small label key before assigning colors: e.g. `maternal`, `paternal`,
   `candidate:grandparent-A`, `documented:grandparent-A`, and `needs-tree`. Use names to express
   meaning; colors alone do not explain whether an assignment is tentative.
2. Apply multiple labels when a match belongs in several working groups. MyHeritage supports
   bulk label edits; inspect the selected matches and intended label before applying a batch.
   Only the first seven label dots are displayed, so hidden dots do not establish missing labels.
3. Put the reason and next action in the match note; use this compact template:
   `DATE | question | observation + source URL | branch: candidate/documented | next action`.
   Read and preserve an existing note before updating it. Notes have a documented 2,000-character
   limit; keep the longer evidence record in the investigation packet.
4. Favorite the matches requiring a near-term action. A favorite is a queue marker, not a
   relationship conclusion. Filter by the relevant branch label when resuming work.
5. When evidence changes, update the label and note together, recording why. Keep the dated old
   assessment in the packet so a tentative label cannot later masquerade as original evidence.

After clearing the note-saving gate, open the speech bubble at the bottom of the match card's
label strip to save the next action for a deferred match [S127 @2026-12-11], [S88 @2026-12-11].
Use the private packet if the note control is unavailable.

When resuming from a match review, look for its labels at the top of **Review DNA Match** and
for each shared match's labels on its row. Open the label manager to read the full names and any
labels hidden from the row's display [S43 @2026-11-20], [S46 @2026-11-20], [S60 @2026-11-20].

When investigating one spouse's origins, include the couple's descendants in the branch worklist,
even when you share a more recent ancestor. Give documented collateral relatives of the
identified spouse a distinct label in the key. Use those relatives as anchors for the known
branch in workflow 5 [S86].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Saving a branch label against a DNA match
sends the living tester's and match's inferred or documented family connection to MyHeritage.
Answer the privacy gate in `SKILL.md` first.

With the gate cleared, create the branch label under **Filters → Labels** or open the label
manager from the checkbox at the top left of a DNA Match card. Apply the label to the intended
matches and use **Filters → Labels** to reopen the group
[S86 @2026-12-11], [S52 @2026-12-11], [S88 @2026-12-11].

In the private label key, use both surnames for an ancestral couple shared with a documented anchor
[S148]. Keep the evidence status in the label name, for example `documented:SurnameA+SurnameB`.

With the branch-label gate cleared, use the documented anchor's **Review DNA Match → Shared
DNA Matches**. Tick the checkbox for each intended shared-match row before selecting the
candidate branch label. Verify the selected rows, then click **Apply** once for the batch
[S148 @2026-12-12], [S46 @2026-12-12]. Repeat for each documented branch under investigation.

On the **DNA Matches** list, open the dark purple speech bubble to read an existing match note
[S86 @2026-12-11], [S88 @2026-12-11].

In the private packet, record the relationship and its evidence status alongside whether the
match's segments have already been painted in DNA Painter [S86].

### Record a relationship you have established

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Saving a confirmed DNA relationship sends the
living tester's and match's kinship and any selected family side to MyHeritage. Answer the
privacy gate in `SKILL.md` first.

Keep the evidence for the established relationship in the private packet. Once the gate is
cleared, verify the kit. On the match card, open the relationship label and choose **Select
relationship**, or use the pencil beside the relationship on desktop or on
**Review DNA Match** [S66 @2026-11-22], [S67 @2026-11-22]. Choose the documented relationship
from the list and select the family side if established, then click **Save relationship**.
If the supported relationship is absent from the list, retain it in the packet. If MyHeritage
instead asks a direct parent, child or full-sibling question, choose **Yes** only when you
have established that relationship [S67 @2026-11-22].

Read the blue checkmark on the match card, **Review DNA Match** or in **Shared DNA Matches**
as a relationship entered by the user for their own view. Record it as a user assertion and
keep its supporting evidence separately. If only a family side was entered, the underlying
relationship label remains an estimate. Review any Theory of Family Relativity separately
[S66 @2026-11-22], [S67 @2026-11-22].

**Output:** label key, dated match notes, and a follow-up queue.

## 4. Turn shared matches into specific comparison candidates

**Use when:** an interesting match has too little tree information on its own.

From a MyHeritage new-match notification, open **Review DNA Match** if the link for that
match is offered [S147 @2026-12-12]. Otherwise, open the review from its card in the selected
kit's **DNA Matches** list [S42 @2026-12-12], [S65 @2026-12-12]. Verify the tester and match
on arrival.

In **Review DNA Match**, read **Largest segment** alongside the total **Shared DNA** for that
pair [S174 @2026-12-12], [S144 @2026-12-12]. When distant candidates have similar totals, review
the match with the longer segment first [S144 @2026-12-12]. Use the
pairwise browser in workflow 5 to check how the total is distributed across segments.

1. Open Review DNA Match for match A and inspect Shared DNA Matches. Record focal kit, A and each
   candidate B as three distinct people; the manager's name is not a substitute for a tested person.
2. For each useful B, copy the displayed relationships and DNA values with the pair they describe:
   focal–A, focal–B or A–B. If a pair's measurement is not displayed, record `not_observed`.
3. Prefer a B who can answer the question: a documented relative, a useful pedigree, or a relevant
   surname/place. Record why B is an anchor or lead before assigning a branch label.
4. Inspect A's and B's trees for specific people and relationships to investigate. Save the
   relevant profile links and the next record or question required.
5. If the next question is about a shared segment, use workflow 5. Being shared matches does not
   establish that all three share the same segment, nor name the ancestor who supplied it.

When a full sibling appears in the focal kit's match list, open **Review DNA Match** for that
sibling and read the **Shared DNA Matches** rows, even without access to the sibling's full list
[S97 @2026-12-11], [S65 @2026-12-11]. For each useful row, record the cM with the sibling and
the cM with the focal tester as separate measurements. Limit coverage to the shared rows you
observed.

In **Shared DNA Matches**, hover over the tree icon on B's row and choose **View tree** if offered.
Hover over the note icon to read your existing note before repeating research
[S43 @2026-11-20], [S44 @2026-11-20]. If the tree cannot be opened, record the access state.

Use the **Shared DNA Matches** sort menu to rank B by DNA shared with A when looking for A's
strongest matches. Choose DNA shared with the focal kit when looking for the tester's strongest
matches. The default ranks by the sum of both amounts. Record which pair drove each pass
[S47 @2026-11-20], [S48 @2026-11-20].

When reviewing weaker matches shared with a documented anchor, use each candidate's
**Largest segment** with the focal kit to order the worklist, longest first [S149 @2026-12-12],
[S144 @2026-12-12]. Take the value from the candidate's match card as in workflow 2. Record
the segment length alongside the pair's total cM.

Compare focal–B and A–B for the same shared match [S65 @2026-11-22]. When A–B is much stronger,
start by tracing the connection between A and B, then look for where the tester might join
their pedigree. Keep the three pair measurements distinct and test the proposed branch with
workflow 5 [S68 @2026-11-22].

On an unplaced match's shared-match rows, look for recurring documented branch labels.
Use a recurring label to choose a pedigree to inspect. If labels point to more than one
branch, record each as a candidate and test the connections separately [S71].

Place documented shared matches in the tester’s tree. In the published case, their lines converged on the tester’s great-grandparents, giving the family a couple whose descendants they could trace [S34], [S35]. Record how the unplaced match might descend from the couple, and leave that connection provisional until documents support it. Use workflow 5 to investigate the segment.

When the connection remains unresolved, assemble the available pedigrees of selected shared
matches in one research tree on the user's own device [S181], [S182]. Keep the branches separate
until records support a connection. Test possible links to the tree for the tester and for match A.

If the tester and anchor share a documented ancestral couple, check whether a candidate
descends from that couple or from an earlier ancestor of either spouse [S148]. Keep the
shared-match connection as a lead while checking the candidate's descent and other paths.

**Sort by side in one direction only when your anchor is on one side.** If a known relative on one
side, such as a maternal aunt, is your only anchor there, a match or cluster she shares is a lead to
that side; one she does not share stays unassigned, not paternal. You can carry DNA from your mother
that the aunt did not inherit, so some maternal matches are not shared with her (Price
Genealogy, 2023-07-28 [S20]; Legacy Tree, 2019-06-04 [S21]), and two sisters can carry different grandparents' DNA at the
same position (Perl, DNA Painter blog, 2021-07-28 [S22]). Move an unassigned cluster to the other
side only through an anchor from that side. Workflow 5's provisional other-side group is narrower:
it holds matches that overlap the anchor's own shared segment.

When a match appears in the focal MyHeritage kit but on neither tested biological parent's
authorized match list after clearing filters, record the absence for each parent. Leave open
whether the focal kit has a false match or a parent's kit missed a real match [S167], [S168].
Leave the side unresolved and compare the same interval in workflow 5 if segment data are available.

Test both parental sides when a new close match appears during a search for one parent. In one
paternity search, a half-sibling match belonged to the maternal line [S73].

When a second-cousin estimate leads to the two grandfathers, trace both men to their parents.
Check whether they shared one parent or two before assigning a side or a full-cousin
relationship. In one case the match's grandfather was a half-brother of the tester's maternal
grandfather, despite the initial paternal placement [S74].

### Record cM Explainer predictions in their direction and full range

Keep full sibling in play for a MyHeritage match near 37.5% shared DNA [S175 @2026-12-12].
MyHeritage counts fully identical regions once [S174 @2026-12-12]. A service that counts them
twice can report about 50% for the same pair [S176 @2026-12-12]. Record each result as displayed
and check the counting method before interpreting a difference between services. Use MyHeritage's
2,300–2,900 cM as a typical full-sibling range [S177 @2026-12-12]. Keep a plausible full-sibling
path open outside that range.

Copy a predicted relationship in the direction MyHeritage gives it: the label says what the match
is to the tested person, so "Aunt" means the match is the tester's aunt, not the reverse
[S26 @2026-11-16]. Keep a directional label as written, such as "parent's first cousin" or "first
cousin's child", rather than collapsing it to "first cousin once removed" (MyHeritage blog,
2023-03-02 [S27 @2026-11-16]). The top label is one estimate among several. Clicking it on the
match card opens every estimated relationship with its probability, while Review DNA Match →
Possible relationships lists only the top four until you click Show more relationships plus
diagram, which adds the less likely ones and their paths [S26 @2026-11-16], [S28 @2026-11-16].
Open the full list before recording that a relationship is not among the predictions.

For a niece or half-niece lead, check which of the match's parents connects to the tester and
whether that parent and the tester share one parent or two. Keep an unidentified half-sibling
among the possibilities [S76]. In one account the match labeled **Niece** was the daughter
of a half-brother [S75].

Before adding or comparing probabilities in the diagram, set its top-right drop-down to all
relationships: only then do the probabilities total 100%, and a full-only or half-only view hides
the rest [S26 @2026-11-16]. The MRCA-probabilities checkbox gives the overall probability that the
pair shares each possible most recent common ancestor. That ancestor's generation is named relative
to the tested person; the same couple can sit further back in the match's tree, for example as
great-great-grandparents where the tester's label says great-grandparents, so do not assume the
same generation on the match's side [S26 @2026-11-16].

Use the full or half label on a collateral path to decide which ancestors to document.
Trace a full path to an ancestral pair and a half path to one shared ancestor. For a full first
cousin, check both shared grandparents. For a half sibling, check the single shared parent
[S27 @2026-12-11], [S26 @2026-12-11].

Read the explanation below the list before trusting its order: it says whether both ages, one or
neither informed the prediction, and predictions are most accurate with both [S26 @2026-11-16].
The ages come from the dates of birth on file for the kits. MyHeritage says a missing, year-only or
wrong date of birth, a kit assigned to the wrong profile, or a wrong gender on a profile can give
the wrong label, show both "Father" and "Son", or swap aunt and uncle or mother and father labels
[S28 @2026-11-16]. Record which ages were used. When one is missing or doubtful, record the whole
list rather than the top label, and check the tester's own profile as in workflow 1.

When shared cM fits both a half-sibling and a grandparent–grandchild path, give the half-sibling
path more weight for testers close in age. A gap of about 60 years gives the grandparent–grandchild
path more weight [S27], [S28]. Use the age gap to choose which pedigree to check first and keep
the other paths open.

When shared cM fits both half siblings and an aunt or uncle paired with a niece or nephew,
compare the testers' known ages. A gap of about 30 years can move the aunt or uncle path up
the worklist [S125]. Keep the half-sibling path open because the age ranges overlap [S126].
Check the documented parent links and birth years for both paths.

Allow more variation in the age gap for an aunt or uncle than for a parent, and more still for
a parent's cousin. MyHeritage's published age model gives these paths similar average gaps
[S27]. Check birth years along the proposed paths before ruling one out on age.

When comparing saved low-cM predictions across April 2023, check the dates against the model
revision. MyHeritage reported that its revision moved some predictions toward more distant
relationships and introduced **Estimated relationship** for matches at 100 cM or less.
Compare the recorded DNA amounts independently of the labels [S29].

Read the probabilities as estimates for a single line of descent. MyHeritage's 2023 introduction
says cM Explainer assumes neither endogamy nor pedigree collapse, though DNA shared through several
common ancestors raises the cM above what one relationship gives (MyHeritage blog, 2023-03-02
[S27 @2026-11-16]). Its April 2023 update adjusts only for Ashkenazi Jewish ethnicity, only for
matches under 200 cM, and not in the standalone tool, which has no ethnicity data (MyHeritage
blog, 2023-04-24 [S29 @2026-11-16]). For other endogamous communities, pedigree collapse or a
known double relationship, expect the top predictions to be too close, read the more distant
entries too, and take the analysis to DNA research judgment.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Entering another company's match
measurement or rerunning a MyHeritage match in the standalone tool sends the living tester's
and match's shared cM and any ages entered to MyHeritage. Answer the privacy gate in
`SKILL.md` first.

When a date of birth is doubtful, get a DNA-only reading with the shared cM and both age fields
blank [S28 @2026-12-11]. Open the [standalone cM Explainer](https://www.myheritage.com/cm) for
pairs from MyHeritage or other testing services. When already in **DNA Tools**, choose **Explore**
on the cM Explainer card [S27 @2026-12-11], [S116 @2026-12-11].
With the gate cleared, enter shared cM and any reliable ages for an age-informed reading.
Leave an unknown age blank and use the known age alone if you have only one [S27 @2026-12-11],
[S30 @2026-12-11]. Enter numbers only. Keep names and kit identifiers local.

With the gate cleared, run the same shared cM twice in the standalone cM Explainer when age
could change which pedigree you investigate, such as when both a grandparent–grandchild and a
half-sibling relationship fit. Enter both reliable ages in one run and leave both age fields
blank in the other [S100 @2026-12-11], [S27 @2026-12-11], [S28 @2026-12-11]. Record each
plausible relationship's rank and probability in both runs, including any omission. If you
already have an independently documented relationship, check where each run ranks it.

For a high-cM 23andMe match labeled parent in the run without ages, use the age-informed
result above to check for full sibling [S169]. In the June 2023 comparison, one 23andMe sibling
pair changed from parent to sibling when both ages were supplied [S169]. Check the original
segment pattern for the chromosome-spanning sharing expected of a parent and child [S170].

If fourth cousin or fourth cousin once removed is plausible, check its rank in the run without
ages before setting the path aside. Siblings born far apart in earlier generations can leave
cousins of the same generation far apart in age, or cousins a generation apart close in age.
Check the documented birth years along the two paths before discarding a candidate on age
alone [S100].

Even when both ages are reliable, keep low-ranked paths that fit the shared cM when generation
spacing could explain the age gap. For a near-same-age pair, keep a plausible aunt–niece path
open. When a second-cousin relationship fits the cM despite a wide age gap, check whether widely
spaced siblings in an earlier generation explain the gap. Check the parent links and birth years
along the proposed paths before ruling them out [S101], [S28].

Keep a plausible half relationship on the worklist even if the full prediction list omits it.
Check the shared cM [S28] and trace the parent links and birth years, especially when siblings
were born many years apart. In her March 2023 comparison, Estes found documented half
relationships missing from the list in pedigrees with widely spaced births [S153].

Keep a plausible aunt or uncle paired with a niece or nephew on the worklist if the run
without ages omits that relationship. The June 2023 comparison included a known niece or nephew
whose relationship was missing from the run without ages [S169].

Keep plausible distant and generationally removed relationships on the worklist even if
the full age-informed prediction list omits them [S169]. If the omission was the reason a placement
was dropped from a What Are the Odds (WATO) review, restore it to the private hypothesis worklist.

Interpret WATO scores against the tree placements actually evaluated and the shared cM
used for scoring [S171 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: contact --> Asking a match for their age contacts a living
person; answer the privacy gate in `SKILL.md` first.

If a match's age is missing or marked private and the question needs it, ask the match in
workflow 8's approved message, as the 2023 introduction suggests for a match you are in touch with
[S27]. Record the answer as the age the match reported, with its date. Do not look up a match's
age or date of birth anywhere else.

**Output:** a triplet record with pair-labeled measurements and one concrete next comparison.

## 5. Use the triangulation shortcut, then compare smaller subsets

**Use when:** checking an individual match's segments or testing whether a candidate shares a
particular segment with a documented relative.

For a pairwise comparison on desktop, scroll to the **Chromosome Browser** near the bottom of
**Review DNA Match** [S143 @2026-12-12], [S145 @2026-12-12]. Hover over a shared segment to read
its start, end and length [S145 @2026-12-12]. If the graph is absent, record its segment
measurements as `not_observed`.

In a parent–child comparison, expect the autosomal bars to be colored almost end to end
[B4 @2026-12-12]. MyHeritage draws one bar per autosomal chromosome pair [S183 @2026-12-12].
The child shares one copy of each autosome with that parent, about 50% of the child's autosomal
DNA [B4 @2026-12-12], [S174 @2026-12-12]. Read the shared percentage from the match card
[S174 @2026-12-12].

If the pairwise browser is missing below **Shared DNA Matches** [S159 @2026-12-12], check the
selected kit's access to enhanced match-review features [S65 @2026-12-12]. The match's privacy
setting for shared segments can also hide the browser while DNA Matching remains enabled
[S70 @2026-12-12]. Leave the reason open unless you can verify it.

To open the **One-to-Many Chromosome Browser** directly, use **DNA → DNA Tools** and choose
**Explore** on the Chromosome Browser card [S143 @2026-12-12], [S130 @2026-12-12]. For a
target-ancestor question, use an already tested, documented descendant as the anchor
[S143 @2026-12-12].

1. In Shared DNA Matches, look for the triangulation indicator. On desktop, hover to see the
   reported number of triangulated segments; click it to load the focal kit, A and B directly
   into the chromosome browser. This avoids manually reconstructing that three-person selection.
2. If using the browser directly, start with the focal kit, one documented relative and one
   candidate. Verify the selected people before reading the display.
3. Record the focal kit, browser's triangulated interval and its exact comparison set. Copy chromosome,
   start/end, cM, SNP count and coordinate build only where shown; otherwise use `not_observed`.
   Do not substitute the endpoints of one person's larger pairwise segment for the group's
   common interval or silently guess a coordinate build.
4. The browser supports up to seven matches plus the focal kit. Adding another match changes
   the group being tested. If the larger group shows no common triangulated interval, return to
   the informative three-person set and test additions separately. Keep each result tied to its
   exact members; a failed larger set does not erase a previously observed smaller set.
5. Record `triangulation_observed` or `no_triangulation_displayed` for that comparison. Overlapping
   bars alone do not establish triangulation. Use the documented relative as a lead to a branch;
   identifying a particular ancestor still requires the pedigree and record investigation.

Look for the frame around overlapping bars in the **One-to-Many Chromosome Browser**. It marks
the interval reported to triangulate for the selected comparison [S152 @2026-12-12],
[S130 @2026-12-12].

For an unframed colored span, use the match card's color to identify which selected match
shares the span with the focal tester [B4 @2026-12-12], [S130 @2026-12-12]. Record that span as
pairwise sharing.

When several framed intervals could inform the same branch question, start with the longer ones
[S152 @2026-12-12]. A framed interval can be as short as 2 cM at the browser's low triangulation
threshold [S152 @2026-12-12], [S150 @2026-12-12]. Check the displayed threshold and seek corroboration
before using a short highlight to place a match.

If two comparisons with the same focal kit share one match and seem to triangulate at the same
location, select the two remaining matches with that focal kit and check the same interval
[S151 @2026-12-12], [S130 @2026-12-12]. Record the third comparison separately. Two positive
frames can coexist with no triangulation displayed for the remaining pair [S151 @2026-12-12].

When both tested biological parents are available for comparison, run the **One-to-Many
Chromosome Browser** with the tester as the focal kit. Select the unplaced match and one parent
per run [S128 @2026-12-11], [S130 @2026-12-11]. Prioritize the side supported by a triangulated
interval. Record each interval and its comparison set, and leave the side unresolved for intervals
with no triangulation displayed.

When distinguishing the tester's two grandparents on one side, use a documented half-first cousin
who shares only one of those grandparents as the anchor [S92]. Record that grandparent's branch as
a candidate only for intervals that triangulate with the cousin and the unplaced match [S93]. Check
the pedigrees for other shared paths before assigning each interval.

When testing a proposed ancestor for a triangulated interval, look among existing matches for
documented cousins whose common ancestors with the tester lie at successive generations on that
line [B4], [S184]. For a third great-grandparent, try first through fourth cousins from that
line [B4]. Check that each addition triangulates with the group at the same interval. Keep the
hypothesis open if a generation has no supporting comparison [S184].

If the browser does not show the expected segment, keep the proposed ancestor under consideration.
Cousins can inherit different segments from that ancestor and share DNA through another common
ancestor [S143], [S146]. In the focal kit's AutoClusters report from workflow 9, look for a
shared-match cell between the candidate and a documented descendant of the target ancestor
[S143], [S33]. Use a displayed link to choose a pedigree to trace and leave the source of the
shared DNA unresolved.

When a cluster already has a mapped interval, look for additional matches to the same tester
in existing, authorized MyHeritage and FamilyTreeDNA results [S155 @2026-12-12]. Use the MyHeritage browser's
segment positions [S130 @2026-12-12] and FamilyTreeDNA's **Detailed Segment Data**
[S156 @2026-12-12]. Compare positions only on a verified common coordinate build.

For matches overlapping the mapped interval, check their available trees for descent from a
documented ancestor of a subgroup or for ancestry in the target locality [S155]. Record them
as candidates alongside the original cluster. Require triangulation and pedigree evidence
before assigning the interval to a shared line [S130].

**Privacy gate:** <!-- privacy-gate: export --> A segment export lists living matches' DNA data;
the shared segment CSV moves from MyHeritage to the user's own device. Answer the privacy gate
in `SKILL.md` before exporting or analysing it.

With the export gate cleared, download a single pair's segment CSV from **Review DNA Match**.
In its **Chromosome Browser**, choose **Advanced options → Download shared DNA info**
[S159 @2026-12-12], [S160 @2026-12-12]. Record the selected tester, match and scope
`selected_matches` with the local file.

MyHeritage removed its export of segment data for all DNA matches in October 2023
[S7 @2026-11-12]. To get a segment file, select the matches in the One-to-Many Chromosome
Browser, scroll below the chromosomes and use Advanced options → Download shared DNA info. The
CSV lists any triangulated segments first, then the segments each selected match shares with
the focal kit, and it covers only the selected matches [S8 @2026-11-12]. Record its scope as
`selected_matches` (workflow 9). If DNA pages are refused, check that two-factor
authentication is on: MyHeritage made it mandatory for viewing DNA results by March 2024
[S1 @2026-11-12].

When working from an exported segment file rather than the browser, keep the unfiltered export and
analyse a copy sorted by chromosome, then start position. Matches overlapping a documented
relative's long segment are only candidates. Overlap at one position fits either parent's copy of
that chromosome. Check each candidate against that relative's shared-match list. Put overlapping
non-shared matches in a provisional other-side group to test against an anchor from that side.
Shared-match status is not triangulation, and a missing shared match may reflect a display
threshold. If a cM cutoff removes a candidate from the working copy, repeat the comparison in the unfiltered export. In Baker’s chromosome 13 example, sorting overlapping segments helped select candidates; the sort alone could not assign them to a branch [B16].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Pasting shared segment rows sends the
living tester's and match's genetic data to DNA Painter. Answer the privacy gate in `SKILL.md`
for that destination before pasting. Keep names and kit identifiers out of the pasted rows.

Check the coordinate build as in the
[measured-match workflow](dnapainter-practical-dna-workflows.md#1-paint-a-measured-match-and-inspect-the-saved-result).
With the DNA Painter gate cleared, open the CSV locally and paste the authorized pair's segment
rows into **Paint a new match** [S159 @2026-12-12], [S161 @2026-12-12]. Preview the parsed
intervals before saving.

**Output:** one segment observation per exact comparison set, with display evidence and date.

## 6. Audit a Theory of Family Relativity one connection at a time

**Use when:** MyHeritage proposes a common ancestor or relationship path.

If the purple banner on DNA Matches offers **View theories**, use it to show all matches with a
theory [S36 @2026-11-18], [S10 @2026-11-18]. Use the Tree details filter below when the banner
is absent. On an individual match card, choose **View theory** and open each path tab in the
diagram [S36 @2026-11-18], [S12 @2026-11-18].

If the match has several theories, use the drop-down in the **Review DNA Match** theory summary
to select each proposed relationship and record its proposed common ancestor. Use the numbered
path tabs within each theory to inspect the different routes for that proposal
[S89 @2026-12-11]. Click a confidence icon at a
Smart Match or Record Match connection to compare what the two sources say about that person
side by side [S86 @2026-12-11], [S89 @2026-12-11].

From the theory summary in **Review DNA Match**, hover over a person for more detail and
select **View full theory** to see the trees and records in the path [B5 @2026-12-12],
[S89 @2026-12-12]. At the top, compare the proposed relationship with the shared-DNA
estimate [B5 @2026-12-12], [S89 @2026-12-12]. If the labels differ, check the full range in
workflow 4 before ruling out the path.

Trace the full theory from the tester's tree through ancestors to the match's tree
[B5 @2026-12-12], [S89 @2026-12-12], [S154 @2026-12-12]. If a path links the two trees
directly, MyHeritage puts it first. Open the other numbered paths before deciding which
sources support the proposed relationship [B5 @2026-12-12], [S89 @2026-12-12].

Read a horizontal link as a proposed match between sources. A green icon joins two MyHeritage
tree profiles. For a brown **Record Match**, check the underlying source type before weighing
it. MyHeritage also uses that label for Geni and FamilySearch trees [B5 @2026-12-12],
[S89 @2026-12-12].

1. Save the proposed relationship, common ancestor, complete path and alternative paths before
   changing its review state. Overall displayed confidence is the lowest confidence of the
   component Smart/Record Match links, not a probability that the relationship is true.
   Record confidence at the connection it describes. Alternative path tabs are different
   evidence routes for the summarized theory; they are not automatically independent proof.
2. Follow every connection into its underlying tree or record. Distinguish a tree-to-tree identity
   match from a parent–child relationship: inspect identity evidence and the parentage asserted
   on either side of the join. Smart Matches and Record Matches can be wrong.
3. Create one row per connection with person/profile links, claim, underlying source, disposition
   (`supported`, `unresolved`, `contradicted`) and the exact next check. A copied claim in two
   trees is one assertion repeated, not two independent records.
4. Compare the proposed relationship with the observed DNA using the judgment recipe; do not
   replace a missing record with the theory's displayed confidence. An unresolved connection
   leaves that path provisional; inspect alternative paths separately.
   A path with every connection `supported` still does not show that the shared DNA came through
   it; the DNA may come from another line, as a
   [Legacy Tree review of these theories](https://www.legacytree.com/blog/myheritage-dna-theories-of-family-relativity)
   notes. Test the line against the match's shared matches and its AutoClusters cluster (run
   through the companion clustering procedure), looking for relatives documented to the proposed
   couple. Without that support, record the DNA source as unresolved.
5. Confirm or reject only after review. Save the reason in the packet. Confirmation tracks your
   assessment; it neither supplies documentary proof nor automatically updates the family tree.
   No theory means no generated suggestion currently visible, not no biological relationship.

If an expected link is absent from the path, check its underlying **Smart Match** or **Record
Match** status if visible. MyHeritage excludes rejected matches and requires high confidence
at each join [B5 @2026-12-12], [S89 @2026-12-12]. Keep the genealogical connection open while
checking the underlying evidence.

In the full path, hover over the tree owner's name for the tree link. For a deceased ancestor's
record, hover over the collection or record name to locate its search control
[B5 @2026-12-12], [S89 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: contact --> A theory-path inquiry sends the sender's MyHeritage
identity and the pedigree question to the tree owner through MyHeritage. Answer the privacy gate
in `SKILL.md` first. Keep other living people's details, match identities and shared DNA out of
the first message.

With the theory-path contact gate cleared, use the tree owner's contact button in the tooltip
if they can answer a specific question about a missing link [B5 @2026-12-12], [S89 @2026-12-12].
Use workflow 8's draft approval and correspondence log.

Record the cM Explainer estimate [S28] and the Theory of Family Relativity path [S12] separately
in the private packet. If they disagree, keep a path supported by records under consideration
and compare it with the observed DNA. In her March 2023 comparison, Estes found that the top
estimate could differ from the relationship in a theory she judged accurate [S153].

AutoClusters builds its groups from DNA results alone. Use a group to select a branch to
investigate. Trace the most recent common ancestor separately for each tester–match or
match–match pair you rely on. The ancestor can vary among pairs within a cluster, and different
clusters can point to branches at different generations [S102 @2026-12-11], [S33 @2026-12-11].

If an AutoClusters chart is already available, read a gray cell between colored blocks as a
shared-match link between the two matches on its row and column [S33 @2026-12-11]. Check the
linked matches against documented relatives on both sides before assigning the blocks to separate
parental sides. Keep endogamy in consideration when small blocks are connected by gray cells,
even if the chart lacks a single large block [S90 @2026-12-11], [S33 @2026-12-11].

If the AutoClusters chart puts all its plotted matches in one large block, investigate endogamy,
multiple relationships, or both [S132], [S129]. Check the pedigrees against documented relatives
on the candidate branches before assigning any unplaced match in the block.

If the same match has gray links into several blocks, check whether a close relationship to the
tester could account for those links [S102 @2026-12-11], [S33 @2026-12-11].

When many gray links connect two clusters, identify the matches with ties to both groups.
Trace their pedigrees to the most recent ancestors they share with the tester. Test whether
the matches connect to the tester through distinct lines or whether one cluster traces to an
earlier ancestral couple on the same line as the other [S96]. Leave the explanation open
until the pedigrees support it.

When gray links connect several AutoClusters blocks, use workflow 5 to compare the focal
tester with the two matches at each selected gray cell [S33 @2026-12-12], [S130 @2026-12-12].
Compare the chromosome and start and end positions of the triangulated segments across the
comparison sets to check whether the links recur at one interval [S163 @2026-12-12],
[S130 @2026-12-12].

If many of those comparisons triangulate only at the same interval, flag a possible pile-up
and leave the segment's ancestry unresolved [S163], [S164]. Build local pedigrees first for
matches that triangulate with the tester and other members of their cluster on multiple longer
segments [S163]. Give clusters dominated by a known or suspected pile-up lower priority, and
keep unusually long segments in those regions on the follow-up list [S163].

**Privacy gate:** <!-- privacy-gate: link --> Before any theory decision or undo, verify the exact authorized MyHeritage account, kit, match, theory, decision and audience, including what identifying and genetic details and status changes will be sent or become visible. Obtain the user’s specific authorization for the exact decision, separately obtain any required permission from living people, and clear the whole transfer under the privacy gate. The researcher performs the account edit and inspection manually. External AI assistance uses only permitted independent records and notes free of MyHeritage content. Keep the decision local while any condition remains unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before saving or undoing.

Have the researcher manually use **Confirm** or **Reject** above the full theory path and check the resulting status on the
DNA Match card. If new evidence reopens the question, select **View theory** and undo the decision
to return that theory to pending. When a card has several theories, record status in each theory's
own view. A card can show confirmed when only one theory is confirmed
[S11 @2026-11-20], [S50 @2026-11-20].

After a rejection made manually by the researcher under the theory-decision checkpoint and cleared for the exact account, kit, match and theory, the next existing theory moves into view by default. The researcher manually opens its full paths and compares their joins with the private ledger. Carry evidence of a contradiction forward only for the same join. Preserve the remaining theories and review each one separately. A conflicting source calls for further review unless the evidence establishes the contradiction. Check alternative paths before reaching a decision on the theory. [S185 @2026-12-21]

**Check the family group behind each connection, not only the join.** Test the family the
underlying tree shows against your records and against plausibility. Kessler found two near-namesakes born in 1796 and 1848 recorded as brothers in a theory. The 52-year gap suggested that the younger man might instead be a grandson [S23 @2026-11-14]. Mark the unsupported link `contradicted` or `unresolved`, consider where a generation may have been missed,
and keep the connections your records support. Two siblings with
one given name are only a warning sign: in many families the later child was named after one who
had died (Hoitink, Dutch Genealogy, 2014-07-16 [S25 @2026-11-14]). MyHeritage lets you confirm or
reject a theory as a whole, and its wiki says to confirm one that is accurate through any path
[S24 @2026-11-14], so keep the per-connection results in the connection ledger and decide on the
paths that survive.

MyHeritage adds theories in periodic runs, not as trees or matches change [S9 @2026-11-12],
[S10 @2026-11-12]. Its 2022 conditions are a tree that includes at least the tester, the
parents and the grandparents, and a plan with the advanced DNA features or the one-time unlock
of an uploaded kit; its 2025 update names Premium, PremiumPlus, Complete and Omni as the plans
that show a full theory [S11 @2026-11-12], [S12 @2026-11-12]. Check every authorized kit separately. One tester’s older kit already had theories while her new whole-genome kit had none [S14 @2026-11-12]. Record “no theory” with the kit and the
date checked, and look again after a later run. Theories from
the last 30 days carry a NEW badge, and the Has Theory of Family Relativity option under the
Tree details filter (All tree details in some views) lists the matches that have one
[S10 @2026-11-12], [S13 @2026-11-12], [S12 @2026-11-12], [S19 @2026-11-12].

If a theory omits details of a living person outside the tester's tree, record them as
`not_observed`. MyHeritage masks those details while showing the tester and DNA match
[B5 @2026-12-12], [S154 @2026-12-12]. Keep the connection unresolved if it depends on the
masked details.

If theories are absent, or a tree you manage is missing from an expected path, inspect the
site's privacy settings. MyHeritage documents an opt-out that disables Smart Matching,
excludes the tree from its historical-record search, and hides the site from guests
[B5 @2026-12-12], [S154 @2026-12-12]. Record the settings you observe and leave the cause of the
omission open if you cannot inspect them.

When a target ancestor is beyond the six generations described by the MyHeritage Wiki and the
match has no theory, keep the relationship open [S24 @2026-12-11], [S135 @2026-12-11]. Run the
workflow 2 surname pass with **Has Theory of Family Relativity** cleared [S52 @2026-12-11].
Trace the candidate matches' possible descent paths in their trees and check each link against records
[S135 @2026-12-11], [S129 @2026-12-11].

Use a new-theory email as a cue to recheck the relevant kit and reopen unresolved matches.
Theory emails depend on notification preferences, so use the in-account theory list after a
later run even if no email arrived [S12 @2026-11-22], [S79 @2026-11-22].

Compare a visible theory with the saved path before recording it as revised. The June 2022 run
added theories without revising earlier ones [S11].

To give later runs more people to join on, extend the tree: MyHeritage says the number of
theories depends on the size and detail of the tree [S15 @2026-11-12]. Estes extends each ancestor's line
through the grandchildren where she can [S16 @2026-11-12]; do this with deceased people only.

Before the next run, check for documented deceased great-grandparents and great-great-grandparents
missing from the linked tree. List them for the deceased-only extension above [S11].

**Output:** theory packet, connection ledger and recorded review decision.

## 7. Recover genealogical leads when the match's tree is missing or private

**Use when:** a useful match has no accessible pedigree or its pedigree leaves the connection open.

When either linked pedigree is too sparse to trace the connection, check for a visible Theory of Family Relativity within the exact account, kit and match you are authorized to review. A theory can suggest a candidate common ancestor through other family trees and historical records. Audit the visible paths in workflow 6 and verify the underlying sources and both lines of descent. If no theory is visible, log that for the selected kit and continue with accessible pedigrees and shared matches. [S186]

1. Record whether the tree is absent, private, or inaccessible with the present account. Keep
   those states separate; do not invent ancestors from a surname or ethnicity display.
2. Use the match-review features available to the kit: ancestral surnames/places and useful
   shared matches. Save the actual observation and its source, even if it is only a research lead.
3. Look for a shared match with an accessible relevant pedigree and investigate that person's
   branch. Pedigree View shows direct ancestors and leaves out siblings and spouses; open the
   fuller tree when the question needs collateral relatives. Record which kit the accessible
   tree belongs to; it is not automatically A's tree.
4. Form one bounded question for A or the manager, such as a grandparent's birth surname and
   birthplace, or whether a specified documented ancestor appears in their tree.

When a DNA match is visible but its **Ethnicity Estimate** is missing, allow for the match's
ethnicity visibility setting [S165 @2026-12-12], [S134 @2026-12-12]. For a tester whose kit someone
else manages, the profile visibility setting can hide the given name while leaving the surname
visible [S166 @2026-12-12], [S134 @2026-12-12]. If you manage the kit with the missing details, open
**My Privacy → My DNA preferences** and inspect the relevant visibility control if offered
[S165 @2026-12-12], [S166 @2026-12-12]. Verify which kit the control covers. Record missing details
as `not_observed` and leave the reason open unless you can verify it.

On the focal match's card in **DNA Matches**, use **View tree** when offered to open the
tree that contains the match [S147 @2026-12-12], [B8 @2026-12-12]. Start from the match's
profile and trace the path to any familiar names before treating them as branch leads.

When a match's tree omits people, check the access state before you record a gap in the
pedigree [S117 @2026-12-11]. Guest views can hide details of living people [S119 @2026-12-11].
A family site that shows only a sign-in page can still accept membership requests. If the site
disables requests, access requires an invitation from a site manager or webmaster [S118 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: contact --> A family-site membership request shares the
requester's MyHeritage identity with the site's webmaster. Answer the privacy gate in `SKILL.md`
first. Keep DNA measurements and other living people's details out of the request.

With the gate cleared, use **Request membership** on the linked family site if offered and
the account is eligible. MyHeritage's help names Premium and PremiumPlus for membership
requests [S118 @2026-12-11]. If approved, reopen the tree and record which needed profiles
are now visible.

For a birthplace question, record `not_observed` when the match has no accessible tree and
birthplace is unshown. Keep the **Locations** country as a residence observation
[B3 @2026-12-11], [S52 @2026-12-11].

When a match lives in an unexpected region, compare the accessible pedigrees for ancestors there. Use dated records for deceased ancestors to test older migration. For a living or possibly living match or parent, use only relevant material the user supplied and leave their move unresolved if that material is insufficient. Consider adoption or a wartime relationship where the place and period fit. Keep the explanation provisional until records support the event and the connecting relationships. [S187]

In **Pedigree View**, look for a woman under her birth surname. If the question turns on a
married surname, inspect the accessible profile or fuller tree and leave the name unresolved
if the pedigree is all you have [B3 @2026-12-11], [S114 @2026-12-11].

When a match card flags a rare shared ancestral surname, hover over it for the shortest path
to a bearer on each side. Compare the people carrying the name in both trees, including birth
surnames, and use the overlap to choose a candidate line [B3 @2026-12-11], [S115 @2026-12-11].
Leave the shared ancestor provisional until the paths converge on the same documented person.

In **Review DNA Match**, use **Shared ancestral surnames** to identify the people with the
shared name in each tree [S65 @2026-12-12]. Compare where and when those people lived.
Give the surname lead more weight when both pedigrees place them in the same locality and
period [S129 @2026-12-12].

If **Shared ancestral surnames** shows no overlap, check the separate surname lists when
available. They come from the two family trees [S162 @2026-12-12], [S65 @2026-12-12]. If either
side lacks usable surname data, record the comparison as `not_observed`. When both lists are
visible, limit the negative result to the displayed surnames.

Apply the [Living people rule](../SKILL.md#living-people) and skip **Site memberships** on a
living match's member profile [S61 @2026-11-21]. Use the match's accessible tree or a relevant
shared match's pedigree for the family-history lead [S65 @2026-11-21].

For a geography question, compare the tester's and match's **Genetic Groups** on **Review DNA
Match** if that panel is visible. Use a shared group to choose a place to investigate and check it
against the pedigrees. Keep the branch unassigned until you have evidence for it
[S43 @2026-11-20], [S45 @2026-11-20].

If a Genetic Group lead brings you to two communities that the pedigrees place near each other in the same period, look for a marriage connecting them on a plausible shared line. Verify the communities’ proximity at the time and the spouses’ identities from historical evidence. Trace both lines of descent to the proposed common ancestor before assigning the branch. [S187]

When **Review DNA Match** shows **Shared Ancestral Places**, compare the localities with the
documented ancestral places on each side of the tester's tree [S128 @2026-12-11],
[S129 @2026-12-11]. If only one side fits the place and period, investigate it first. Keep the
branch provisional while you trace the pedigrees.

When none of the surnames in the match's tree are familiar, make a pass for ancestors who
lived in the target locality at the relevant time. Keep candidates from that pass even if the
match lives abroad. In one case the productive locality lead was in an overseas match's tree
under an unfamiliar surname [S72].

When the branch's ancestral locality is unknown, compare the accessible pedigrees of matches
from the surname pass in workflow 2 [S65]. If several place ancestors with that surname in
the same village, prioritize its records for the target generation [S107]. Keep the village
as a candidate settlement and leave the branch's earlier origin open.

When matches placed on a side give no usable lead to an expected great-grandparent's family,
compare their accessible trees for a recurring ancestor, including unfamiliar names. Verify
that the repeated profiles describe the same person and trace how each match descends from
that person. Keep the genetic connection to the expected line open while testing the new
candidate [S80].

For a selected AutoClusters group, use the tree links in the cluster list below the HTML chart
to open the available pedigrees for comparison [S102 @2026-12-11], [S104 @2026-12-11].

When comparing pedigrees across an AutoClusters group, keep one row per match in the private
packet. Record the cluster number, match reference and any displayed age you use. Keep the
estimated relationship and shared cM labeled by the tester they describe. Record surnames
at the generation where they occur in each match's tree, starting with parents and
grandparents [S98]. Follow recurring surnames to the specific people and descent paths.

If the target surname is missing from the match names, search the match's accessible tree and
any relevant tree already available from the kit manager. Include the target ancestor's birth
surname. Record where it occurs and which connecting people remain to be found [S56], [S57].

In **Review DNA Match**, read a **Smart Match** as a proposed identification of the same person
in the tester's tree and the DNA match's tree [S172 @2026-12-12], [S129 @2026-12-12]. Check both
profiles before using that person as a lead to the connection [S173 @2026-12-12]. Use
**Shared DNA Matches** for the genetic comparisons in workflow 4 [S129 @2026-12-12].

When the connection remains open and a **Smart Match** places a known relative in another tree,
use **Discoveries → Matches by people → Review Match** to inspect the overlap [S58 @2026-11-20].
Compare that branch with the DNA match's tree for the missing person. Check whether a candidate's
child in one tree appears as the match's grandparent in the other, and verify each link before
recording the relationship [S57 @2026-11-20].

**Privacy gate:** <!-- privacy-gate: contact --> A message to a Smart Match tree manager can
disclose living relatives' identities or a tentative relationship to that manager. Answer the
privacy gate in `SKILL.md` first.

If a specific link is still missing, use workflow 8's approved first-message procedure to ask
the Smart Match tree manager where that match offers **Contact**. Ask only for the missing
relationship or its source [S57 @2026-11-20], [S59 @2026-11-20].

When a match at another company has no tree there or only a small one, look for the same
person in this kit's DNA Matches and in Cousin Finder, which finds relatives through matches
between family trees and labels those who are DNA matches [S17 @2026-11-12]. Estes found Cousin Finder trees for people whose match profiles at other companies had no tree [S18 @2026-11-12]. Compare the tree’s people and the shared matches before linking the profiles. A name match alone leaves their identity open.

**Output:** an access-state record, a linked lead, and one answerable question.

## 8. Send a message the match or manager can answer

**Use when:** a particular pedigree detail could resolve the next investigation step.

When an unsolicited message claims a DNA relationship, sign in to MyHeritage directly and look
in the correct kit's DNA Matches and the account's Inbox for the claimed match and any earlier
thread. Compare the displayed pair with the claim and record what you can corroborate before
replying [S77 @2026-11-22], [S78 @2026-11-22], [S82 @2026-11-22].

Before the first approved message to a close match, preserve its minimal visible basis in the
private `selected_matches` packet: kit/match identifiers, observation date, and the relevant
profile/tree or shared-match observations and links. This fixes the basis of the question if
access later changes; it neither establishes why a row disappeared nor turns it into a measured
zero. The [2024 Q&A](https://www.youtube.com/watch?v=Nsir-VBEhWg) motivates this timing;
the limited packet reuses workflow 9's preservation controls.

1. **Privacy gate:** <!-- privacy-gate: contact --> The message discloses tested people and shared
   DNA to a match or manager through MyHeritage. It can also disclose a proposed family
   connection. Answer the privacy gate in `SKILL.md` first.
   Use Contact on the DNA-match card. Identify whether the recipient manages another person's
   kit; address the tested person's relationship in the question.
2. Draft a short message naming the tested people, displayed shared DNA, research question, one
   relevant surname/place or profile link, and the one requested detail. Offer the equivalent
   detail from your own research. Contact from DNA-match cards is documented as free; access
   rules for other contact routes or private trees can differ.
3. Save the draft and obtain the researcher's approval before an assistant sends it. Record the
   sent date, recipient and question; keep reply/no reply separate from an evidence conclusion.
4. On a reply, attach its source and date, then update the next action. A reported family story
   starts a record search; an unanswered message does not contradict a relationship.

When a triangulated match's tree gives a surname shared by several families in the ancestral town
[S158], use the approved first message to ask for the full surname the match's deceased ancestors
used there. Treat the full local name as a branch lead, as in Levy-Toledano's account
from the available excerpt [S157]. Record the name as given and attribute it to the person who
supplied it. Keep the placement provisional until the pedigrees support the connection.

When the estimates include a parent's second cousin and the tester's third cousin, check the
tester's great-great-grandparent generation for both [S139], [S140]. From the match, count
three parent-child links to the candidate ancestors for the parent's second cousin and four
for the tester's third cousin [S140]. If the match's descent is unclear, use the approved
first message to ask for the missing link on their line [S139]. Keep each estimate provisional
until records support the links in both pedigrees.

Use the approved first-message procedure for an unclustered match when you have one question they can answer. A 2.3% match outside the chart provided the researcher’s only promising lead [S32].

For a direct paternal-line question, if the selected kit's match list offers no Y-haplogroup
display or filter, shortlist male matches with the target surname using workflow 2
[S108 @2026-12-11], [S52 @2026-12-11]. Check whether the pedigree could connect the match to
the target line through father-to-son descent.

**Privacy gate:** <!-- privacy-gate: contact --> A Y-DNA follow-up sends the tester's match
connection and paternal-line question through MyHeritage to the living match. A reply can
disclose the match's haplogroup to the sender. Answer the privacy gate in `SKILL.md` first.

In an approved follow-up, ask the match whether their own **DNA → Y-DNA** page shows a
haplogroup they are willing to share [S108 @2026-12-11], [S109 @2026-12-11]. Use
[DNA match outreach staging](dna-match-outreach-staging.md#after-a-match-replies) and ask for
the label alone. Record it as the match's reported result. If no label is supplied, leave it unknown.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Discover search sends the living
match's Y-DNA haplogroup code to FamilyTreeDNA. Clear the gate for this destination before
searching and keep names, kit identifiers and raw DNA out of the query.

With the tool gate cleared, enter only the reported haplogroup code in public FamilyTreeDNA
**Y-DNA Discover** [S108 @2026-12-11], [S111 @2026-12-11]. Use the report to place the broad
MyHeritage label on the paternal tree [S110 @2026-12-11]. Require separate evidence for a
recent paternal connection [S108 @2026-12-11], [S110 @2026-12-11].

**Output:** approved message and correspondence row.

## 9. Resume with comparable snapshots and a preserved evidence packet

**Use when:** returning after weeks, a theory update, or a change in access/tool availability.

1. Reopen the same kit and research question. Record today's access state, queries and filters;
   compare with the saved session header before comparing lists.
2. Review the branch label and favorite queue, read the notes, and perform the recorded next
   actions. Check unresolved theory connections rather than accepting a new badge as validation.
3. **Privacy gate:** <!-- privacy-gate: export --> Match, shared-match and segment exports name
   living matches; answer the privacy gate in `SKILL.md` before exporting.
   Save the shortlist, comparison sets, theory paths and correspondence with dates and source
   links. Use available exports only after verifying their presence and actual coverage for this
   kit. If an export is unavailable, preserve the selected displayed evidence manually and mark
   the packet's scope as `selected_matches`, never `complete_match_list`.
4. Match observations across sessions using stable match links/identifiers where available.
   Record additions, changes and unavailable observations. A disappeared row under changed
   filters or access is not evidence that shared DNA became zero.

When the question requires a custom cM range, choose a clustering method with editable
thresholds [S124 @2026-12-11]. MyHeritage AutoClusters selects the cutoffs automatically for
the chosen kit [S99 @2026-12-11], [S102 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: export --> Generating AutoClusters sends match names and
the living tester's and matches' shared-DNA measurements to the account's email inbox and
its provider. Answer the privacy gate in `SKILL.md` before generating the report.

With the gate cleared, open **DNA → DNA Tools → AutoClusters → Explore**. Verify the selected
kit and choose **Generate**. Save the emailed ZIP to the user's own device and extract the
HTML chart, CSV table and ReadMe PDF there [S98 @2026-12-11], [S99 @2026-12-11]. Record the
kit, report date and selection thresholds from the ReadMe with the private packet.

From **DNA Matches**, use the adjacent **Tools** tab to reach the same AutoClusters card.
If the kit already ran AutoClusters today, use the saved report for the current review.
MyHeritage documents a limit of one run per day for each managed kit
[S102 @2026-12-11], [S99 @2026-12-11].

If a match arrived after the saved report and its cluster would help answer the question,
clear the AutoClusters export gate above and generate a fresh report when the daily limit
allows [S147 @2026-12-12], [S99 @2026-12-12]. Look for the match in the new HTML chart. If it
is absent, check the run cutoffs and return to the match list as in workflow 2.

If an expected tester is missing after clearing the filters, check whether you have evidence
their kit is in the MyHeritage database [S42 @2026-11-22], [S83 @2026-11-22]. Check whether
DNA Matching is enabled for the kit you manage. Leave the other person's participation unknown unless established. Opting out can
keep an eligible kit off the match list [S69 @2026-11-22], [S70 @2026-11-22].

If an expected match is still missing from a direct MyHeritage test, repeat the query and
filters on the same tester's earlier FamilyTreeDNA upload at MyHeritage, if you already have
authorized access [S42 @2026-12-12], [S136 @2026-12-12]. Log the result for each kit. If the
match appears only on the upload, keep it on the shortlist and leave the reason for the
direct kit's omission unresolved.

If the upload shows the match, use that kit as the focal kit in workflow 5. Where segment
access permits, check whether the reported segment triangulates with cousins documented to
descend from the candidate ancestor [S136 @2026-12-12], [S130 @2026-12-12]. In the private
packet, check any already available results for the same tester from FamilyTreeDNA's
**Family Finder Matches** [S137 @2026-12-12] and 23andMe's **DNA Relatives** [S138 @2026-12-12]
for the same person. Record each corroborating match under its service and kit.

If the pedigrees point to third cousins and both kits are eligible for matching, keep the
documented relationship under consideration when the match is missing. Even tested cousins
can share too little DNA to be reported. Keep the pedigree evidence and the negative list
result together in the packet [S84], [S85].

When weighing a missing match in a saved 2024 match list, allow for the reported 8 cM minimum
[S94], [S95]. Keep that floor tied to the dated list when comparing it with later results.

If a retained MyHeritage match-list export contains labels, use those values to reconstruct
the groupings as of the export date. Check the match's live labels before treating the old
grouping as current [S43], [S46].

Recheck the same kit when new matches arrive after an unproductive review [S39 @2026-11-18]. In one case a strong-match email followed a list of distant cousins. The tester opened the account and found a first-cousin match [S40 @2026-11-18], [S41 @2026-11-18]. Read the card and log its relationship estimate before adding it to the shortlist.

**Output:** dated packet and a next-session queue with its actual coverage.

## Artifact schemas

These are investigator-created schemas, not claims about native MyHeritage CSV headers.
Use ISO dates and `not_observed` for unshown values. Keep personal match data in the researcher's
private workspace; the recipe and its examples contain no real match records.

| Artifact | Required fields, in order |
| --- | --- |
| Session | `observed_at, focal_kit_ref, tested_person, manager_ref, linked_profile_url, question, access_state, query, active_filters, sort_by, coverage` |
| Search log | `observed_at, focal_kit_ref, question, query, active_filters, sort_by, coverage, result_state, shortlist_refs, next_action` |
| Match shortlist | `focal_kit_ref, match_ref, match_url, observed_at, shared_cm, largest_segment_cm, segment_count, tree_state, labels, selection_reason, evidence_ref, next_action` |
| Label key/history | `observed_at, focal_kit_ref, match_ref, label_name, color, meaning, prior_label, new_label, reason, evidence_ref` |
| Triplet | `observed_at, focal_kit_ref, match_a_ref, match_b_ref, focal_a_cm, focal_a_relationship, focal_b_cm, focal_b_relationship, a_b_cm, a_b_relationship, anchor_basis_ref, source_url, next_action` |
| Segment observation | `observed_at, focal_kit_ref, comparison_set_refs, chromosome, start_bp, end_bp, segment_cm, snp_count, coordinate_build, triangulation_state, evidence_ref, branch_hypothesis, next_action` |
| Theory packet | `observed_at, focal_kit_ref, match_ref, match_url, theory_ref, proposed_relationship, common_ancestor_ref, path_refs, saved_evidence_refs, displayed_confidence, review_state, decision_reason` |
| Theory connection | `observed_at, match_ref, theory_ref, path_ref, connection_ref, claim, profile_urls, underlying_source_ref, displayed_confidence, disposition, next_check` |
| Correspondence | `match_ref, recipient_ref, draft_ref, approved_at, sent_at, question, reply_state, reply_source_ref, next_action` |

For kit reassignment, extend the Session with `permission_ref` and `permission_attested_at`:
a private reference to the assignee's permission and the date you attested to it in the form.
These fields do not apply to sessions without reassignment.

Completion means the selected workflow has its output record, source links, observation date and
next action. An inaccessible tool stays recorded as inaccessible; it is never a completed check.

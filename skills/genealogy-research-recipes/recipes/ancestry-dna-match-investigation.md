---
id: "ancestry-dna-match-investigation"
title: "AncestryDNA: eight practical ways to investigate matches"
summary: "Investigate AncestryDNA matches: closest relatives, shared-match groups, collateral names, notes, tester links and missing match rows."
kind: "platform"
scope: {"platforms": ["ancestrydna"], "tasks": ["AncestryDNA match investigation, Pro Tools Enhanced Shared Matches, colored dots, linked trees, ThruLines, access-dependent gaps or connecting a match to another testing site."]}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "ANCESTRY-DNA-MATCH-INVESTIGATION-01", "text": "Keep three columns: observed cM, dated label with its origin, and sourced pedigree path."}]
handoff: ["ai-for-dna-research", "ai-for-documentary-records", "dna-match-outreach-staging", "evidence-proof-judgment", "unknown-parentage-wato"]
checked: "2026-11-12"
checked_basis: "Rechecked 2026-11-12"
capabilities: {"browse": ["ancestrydna", "gedmatch"], "local_script": [], "extensions": ["browser extension view comparison (optional)"], "data_transfer": ["link", "publish", "third-party-tool", "upload"], "contact": ["contact"]}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 220}
---

# AncestryDNA: eight practical ways to investigate matches

## Contents

- Goal
- Access and inputs
- 1\. Find the target through its closest relatives
- 2\. Work a branch with a small anchor table
- 3\. Search collateral names, not just the ancestral surname
- 4\. Put the branch code first; make the dots readable
- 5\. Fix the tester link; search hypotheses with a separate tree
- 6\. Detect a label that already uses your shared-match evidence
- 7\. Recover a missing row through another view
- 8\. Match the person across sites before using segments
- Worked example
- Never delegate
- Reusable prompt

## Goal

Find a target's family even when its own tree is missing, then pursue the connection to your family. The key shortcut is to work the target's relatives in order of **cM to the target**, rather than cM to you.

Read [ai-for-dna-research.md](ai-for-dna-research.md) for cM ranges, endogamy and segment interpretation, and [unknown-parentage-wato.md](unknown-parentage-wato.md) for placement, competing hypotheses and choosing a tester. Use [ai-for-documentary-records.md](ai-for-documentary-records.md) for record retrieval and [evidence-proof-judgment.md](evidence-proof-judgment.md) for the final proof argument.

## Access and inputs

If the kit selector is missing from the current page, go to **DNA → Your Results Summary**.
Open the arrow beside the displayed tester's name and select a kit you already have access to
[S47 @2026-12-11] [S48 @2026-12-11]. If a tester's name appears twice, identify the kit from
the available registration details before reviewing its matches. A person can have separate
kits from repeat tests [S47 @2026-12-11] [S49 @2026-12-11].

For a privacy-sensitive first review, open **Profile → Account Settings → DNA** and select
the intended kit. Check **Visibility → DNA Matches**, **DNA test sharing** and **DNA link**
separately [S96 @2026-12-12] [S97 @2026-12-12] [S94 @2026-12-12] [S89 @2026-12-12].
An unshared, unlinked kit can appear in its matches’ lists. With matching off, the kit
disappears from those lists and its own match list is unavailable [S97 @2026-12-12].
Check whether the profile displays the tester's name or account username to matches
[S98 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: publish --> Enabling matching shows the living tester's
displayed name or username and amount of shared DNA to each of their matches on Ancestry
[S97 @2026-12-12] [S98 @2026-12-12] [S32 @2026-12-12]. Answer the privacy gate in `SKILL.md`
before enabling matching.

To enable reciprocal matching after clearing the privacy gate, select **On → Save** in
**Visibility → DNA Matches** for the intended kit [S97 @2026-12-12]. To view the list, use
two-step verification or sign in with Apple or Google [S32 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: publish --> Adding a birth surname to the living tester's display name gives it to Ancestry and can expose it to their DNA matches and to members who can see their public profile [S98 @2026-12-12] [S140 @2026-12-12]. Answer the privacy gate in `SKILL.md` before changing the display name.

After clearing the display-name privacy gate, include the tester's birth surname in
the name or username shown to matches if the tester wants to be found by that name,
following the advice reported in Bardige's talk [S139† @2026-12-12] [S98 @2026-12-12].
Check the spelling in the public profile view [S140 @2026-12-12]. The **Match name**
search uses the displayed name or username [S59 @2026-12-12].

If Shared Matches is locked or shows only a few rows, check the account's membership before
using the list to judge a branch. Without membership the preview shows up to three shared
matches. Family-history membership opens the full ordinary list [S39 @2026-12-11]
[S40 @2026-12-11]. AncestryDNA Plus is closed to new sign-ups [S41 @2026-12-11]. If the
account still has Plus, check which Shared Matches view it can open [S42 @2026-12-11].
Enhanced Shared Matches adds match-to-match cM with Pro Tools and is available on the website
in the US, Canada, Australia and UK [S40 @2026-12-11].

If the match list or Regions report opens but the breakdown by parent is missing, check
the account's membership. According to a 2023 post by Judy Russell, a kit can show basic
results while withholding the parental breakdown [S64† @2026-12-11]. Ancestry's US
membership table lists DNA matches and Regions without membership and the by-parent views
with family-history membership [S39 @2026-12-11]. Record a locked breakdown as unavailable
and leave the parental assignment unresolved.

To see how matches connect to one another, as Andrew Koch suggests [S15 @2026-11-18], open
**DNA → Matches → By cluster** on the Ancestry website for a kit you can already access.
This view is unavailable in the mobile app [S16 @2026-11-18]. An active Pro Tools add-on
and family-history membership are required [S17 @2026-11-18].

Before recruiting a documented descendant to test, look for that person in the full match
list of another descendant's kit you already have permission to review
[S123 @2026-12-12] [S32 @2026-12-12]. If they do not appear in that list, leave their testing
status unresolved.

**Privacy gate:** <!-- privacy-gate: contact --> Asking a kit manager for a comparison involves living testers' DNA; answer the privacy gate in `SKILL.md` and stage the request through [DNA match outreach staging](dna-match-outreach-staging.md). A match-list access request shares the sender's identity and the living descendant's kit label with the manager through the cleared channel. Before accepting an invitation, clear what the requester would see of the descendant's results and living matches' shared DNA. Obtain a missing comparison from an authorized kit manager when your own access cannot show it.

If the descendant is a confirmed match and someone else manages their kit, clear the
contact privacy gate above, then ask the authorized kit manager for permission to view
the match list [S123 @2026-12-12]. Ancestry's Viewer role gives access to the full DNA
results, including matches [S124 @2026-12-12]. If the question needs only one comparison,
keep the request to that comparison.

For an authorized helper, check DNA-result access and access to the needed tree independently,
including whether each intended invitation is accepted and usable. Keep both separate from
the correct tester-to-tree-person link; that link does not grant the helper either permission.
Leave missing access unresolved instead of recommending a higher role. The [2024 sharing example](https://dna-explained.com/2024/02/05/ancestrys-thrulines-and-shared-matches-now-require-a-subscription/)
motivates these separate checks.

When an authorized helper opens a shared kit, check the helper's own membership and the
role accepted for that kit. Estes describes using her membership on another tester's
shared results [S161 @2026-12-12]. Use the features available to the helper's plan and DNA
role even when the tester has no membership [S162 @2026-12-12]. Verify that the needed
view opens from the helper's account before relying on it.

**Privacy gate:** <!-- privacy-gate: contact --> A DNA invitation sends the recipient's
email or username to Ancestry and can let the named recipient see the living tester's
results and living matches' identities and shared DNA [S124 @2026-12-12]
[S32 @2026-12-12]. Stage the invitation through
[DNA match outreach staging](dna-match-outreach-staging.md) and answer the privacy gate
in `SKILL.md` before sending or accepting it.

If the helper needs DNA access and the privacy gate is cleared, have the owner or
authorized manager open the browser's **Profile → Account Settings → DNA**, select the
kit and open **DNA test sharing → Invite**. Enter the recipient's known email address
or Ancestry username. Choose the least role the task needs and send the DNA invitation
[S161 @2026-12-12] [S124 @2026-12-12]. Use **Viewer** for review. Reserve **Manager** for
explicitly authorized management, including the power to download raw data or delete results
[S124 @2026-12-12]. Have the recipient accept the email invitation while signed in to
the intended account [S162 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: contact --> A separate tree invitation gives Ancestry
the invitee's email or display name and can expose family relationships and any living
profiles permitted by the tree role to that recipient [S163 @2026-12-12]. Answer the privacy gate in
`SKILL.md` for the tree audience and living-person visibility before the invitation.

When the same helper also needs access to the tester's tree, have the tree owner send a
separate tree invitation after clearing its privacy gate [S161 @2026-12-12]. In the
browser, open the tree and choose **More → Invite**. Use the helper's known email address
or Ancestry display name and the least tree role needed. Check that the tree opens from
the helper's **Trees** tab after acceptance [S163 @2026-12-12].

Before treating a target's tree as missing, record its DNA-link state and your access
separately. A match can have unlinked trees, each public or private; no DNA-linked tree
does not establish that no tree exists. Inspect an accessible unlinked tree as a lead,
retaining its URL and the person it actually describes. If no relevant tree can be opened,
keep that access gap and continue through the target's relatives. [Ancestry's comparison guidance](https://help.ancestry.com/hc/en-us/articles/53933331053331-Comparing-AncestryDNA-Matches)
documents these categories.

When a free account shows only a match's tree status, size and visibility, record those
details. Open the tree itself if you have access through an existing invitation. Until you
can inspect its contents, leave the person's presence in the tree unresolved
[S42 @2026-12-11] [S39 @2026-12-11] [S43 @2026-12-11].

If an Ancestry tree uploaded from your local file shows descendants as **Private** or
**Living** in the view you can access [S68 @2026-12-12], reopen the original file. Check
the family groups entered from relatives' letters or family group sheets for links that
could place the match [S109 @2026-12-12]. Keep the living descendants' details local.

Open an accessible tree itself rather than relying on the match-page view, which can show
only direct ancestors. Open even a one-person tree, and search its full people list for
deceased or non-private collateral relatives and for the tester's birth date, year or
place. If the match's or manager's profile shows other trees, check those too and read any
visible tree name as a surname lead. If the available search reaches a linked private
tree, search it for the surnames your shared matches and hypothesis predict, and record
each surname, result and date. A hit is a lead to document. A miss does not disprove the
line; the tree may simply not reach it. A [2024 Legacy Tree guide](https://www.legacytree.com/blog/genetic-genealogy-proceed-if-a-dna-match-never-responds)
describes these steps.

## 1. Find the target through its closest relatives

**Use when:** the target has no useful tree.

With Pro Tools, open the target's match page and select **Shared Matches** [S40 @2026-12-12].
In the three-column view, read the shared match's name on the left, its cM with the active
tester in the middle and its cM with the target on the right [S85 @2026-12-12]. Keep each
relationship label with the cM for its own pair [S185 @2026-12-12]. Open the corresponding
relationship link to check the estimate and cM for that pair [S40 @2026-12-12]. Use the
target's relationship in **Sort** if offered [S86 @2026-12-12]. Otherwise, scan the target's
column. Start with the highest cM **to the target**, including relatives far down your own
match list.

The standard shared-match list still omits a shared match who shares less than 20 cM with you (Estes, 2022-05-12; Ancestry's current help states no figure). Enhanced Shared Matches lists relatives below that floor: Bartlett (2024-07-07) found a relative sharing just **9 cM with him but 1773 cM with his 25 cM target**.

Open those relatives' trees and use obituaries, births and census households to place the target and its parents in the family. Identify a living target only as far as the family question needs: name, parents and place in the family, never its current address, contacts, workplace or online accounts (Living people, in `SKILL.md`). At 1773 cM, the [chart-supported candidates](https://dnapainter.com/tools/sharedcmv4) are full/half sibling, aunt/uncle–niece/nephew and grandparent–grandchild paths. If their trees are also missing, use recipe 3.

Before tracing the target's parents' families, use its documented relatives to choose which side
to search first. Record each close relative's side of the target's family, as its tree and records
show it, and its cM with you. A relative on one side who also shares substantially with you points
the search to that side, as in a [JewishGen endogamy talk](https://www.youtube.com/watch?v=xaa5FcbZYb8).
One who shares little with you, like Ruth in the worked example, identifies the target but not the
side of your connection. Treat the choice as work order, not exclusion: under endogamy a relative
can share with you through another line.

When the target's **Shared Matches** lists a documented parent, keep the same kit
selected and open that parent's match page [S40 @2026-12-12]. Review the parent's
**Shared Matches** for additional relatives or closer matches to the parent
[S185 @2026-12-12]. Use their pedigrees to test the target's placement on that side.

When a close relative's documented path points to an ancestral line for a target without a
tree, list the ancestor's children and check which ones left descendants [S142] [S160].
Keep a branch open when the tree leaves the child list blank or the evidence covers only
one of several unions. If only one child is documented to have left descendants and the
other lines are ruled out, trace that child's branch first. Keep the target's placement
provisional until its descent is documented.

In a pre-1850 U.S. parentage search, keep a possible father in play if the only marriage shown for him in a close match's tree came after the child's birth. Look for an earlier marriage. If you find one, look for records that connect the child to that family. [S186]

**Privacy gate:** <!-- privacy-gate: contact --> A message to the target's living cousin carries the sender's identity and a family-history question about the cousin's own deceased grandparents. Answer the privacy gate in `SKILL.md` and stage it through [DNA match outreach staging](dna-match-outreach-staging.md) before sending. Keep the target's DNA results and tentative relationships out of the message.

If the target's sparse tree leaves a branch unnamed and you already have an authorized
contact route to a cousin on that branch, ask the cousin for their deceased grandparents'
names, birth years and birthplaces. Use those details to search for records and verify the
cousin's connection to the target separately [S21].

**Output:** the target's identity and sourced parents or grandparents, obtained through a relative whose tree is informative.

## 2. Work a branch with a small anchor table

**Use when:** several matches appear connected to one ancestral branch.

Start with 2–4 anchors whose most recent common ancestor and descent path are documented. Record cM to you, the dated Ancestry label, cM to each anchor, and the proposed ancestral path.

Read a **Shared Matches** row as three pairwise matches among the active tester, the
selected match and the person listed [S40 @2026-12-12] [S169 @2026-12-12]. Trace the
two matches' connection to each other as well as each connection to the active tester.
The two matches could share an ancestor outside the tester's pedigree [S169 @2026-12-12].
Keep a weak pairwise link provisional when chance sharing could account for it
[S169 @2026-12-12] [S170 @2026-12-12].

To place a selected match and a person on its shared list, take the active tester's comparison
with the selected match from its match page and the other two from the Enhanced Shared Matches row
[S40 @2026-12-12]. Sketch local pedigrees that fit all three pairs' cM and relationship
alternatives, even when trees are missing [S185 @2026-12-12]. Where both matches' trees
are already accessible, check each proposed placement against both trees and the active
tester's documented parental side [S185 @2026-12-12] [S32 @2026-12-12]. Keep each
common-ancestor hypothesis provisional until the descent paths are documented.

Keep a DNA match under consideration when the only apparent conflict is a perceived racial
difference or different racial labels in the branches' records [S154]. Test the connection
through the two pedigrees. In Mohler's case study, the matches traced their lines to brothers
recorded under different racial labels [S153].

Use Bartlett's (2024-07-19) pass order: very close target relatives first, then relatives above **90 cM to the target**, then those above **about 50 cM**. Repeat from newly identified anchors. Add an anchor when it separates two open hypotheses.

If Enhanced Shared Matches leaves the branch unresolved, follow up with the standard
**Matches by Cluster** view for the same kit, as reported in Bardige's talk [S139† @2026-12-12].
Review cluster member lists for candidates you have yet to investigate [S81 @2026-12-12].
Use the grouped view to choose the next pedigree to check. Cluster membership leaves the
family connection open.

When a match shares with anchors on two related branches, compare its count for each branch with the number of matches you have already identified on that branch, rather than taking the larger raw count. A branch with many identified matches can outvote a smaller one, even for matches that belong to the smaller branch. Treat the proportion as a lead toward the branch to test first, then confirm it with the match's tree and records. The [presenter's example](https://www.youtube.com/watch?v=lH2vBiPOeg0) motivates this weighting.

If a retained custom-cluster run seeded from a documented branch mainly returns branches already
resolved for the question, select one unresolved shared match with an inspectable tree as an
alternate primary. Treat that match as a research target, not a documented branch anchor. Retain
both runs with their seed, supplied cohort/settings and sidekicks actually used, then inspect
returned members' documentary paths. A lower-sharing seed does not establish an older ancestor.

Dyer tried a different match of interest on a line she had already documented. Keep the primary match, chosen range and any sidekick matches with each run so you can tell what the change produced [B49].

In the standard cluster chart, read a gray cell as a connection across clusters
[S78 @2026-12-11] [S81 @2026-12-11]. A dark diagonal cell shows the active tester's
comparison with that match [S79 @2026-12-11]. For a comparison between two matches,
select their off-diagonal intersection even if the cell is uncolored. Verify the row name
and column initials in the pop-up and record the cM if shown [S78 @2026-12-11]
[S79 @2026-12-11]. Follow either name link when offered to open that person's match
page [S78 @2026-12-11].

To compare a chosen set of matches, make a local table with the same matches on both axes.
Group the rows and columns by proposed cousin relationship to the tester and shade each group
[S101 @2026-12-12]. Mark an X where the dated **Shared Matches** view shows the pair
[S101 @2026-12-12] [S40 @2026-12-12]. Mark a reviewed pair without a visible link “not shown”
and an unreviewed pair “unchecked.”

Set a custom cluster's range for the generation of the ancestor you are testing. Family
Locket's summary of Ancestry's suggestions gives 90–340 cM for great-grandparents (second
cousins), 40–120 cM for second-great-grandparents (third cousins) and 20–60 cM for
third-great-grandparents (fourth cousins), with 20 cM as the lowest setting [S1 @2026-11-12].
Ancestry's own custom-cluster help gives the same ranges and the 20 cM low end [B4 @2026-11-12].
Choose sidekicks who descend from the same ancestor as the match of interest and share more
DNA than the top of the range [S2 @2026-11-12].

Read a cluster's matrix member by member before assigning members to the cluster's line.
Count each member's filled cells with the cluster's documented members. Treat a member tied
by only one or two cells as weakly attached, and check its tree and records before using it
for the line. When one member is the only link to a subgroup whose own cells are sparse,
treat the subgroup as a likely shared-match chain and work it last. When unexplained members
share mainly with a subgroup already documented to one spouse's family, label them
provisionally with that spouse's family and stop extending their trees for the other
spouse's line. Record each call and its basis as a matrix observation. A blank cell is
“not shown,” never a measured zero (see [section 7](#7-recover-a-missing-row-through-another-view)),
so these calls set work order only. A
[2026 FamilySearch cluster walk-through](https://www.youtube.com/watch?v=D9rSab4b9EI)
motivates these checks.

When many matches link two clusters in a supplied network graph or cluster chart, keep
the candidate ancestral groups separate in the anchor table. Trace the pedigrees of the
matches that link both clusters and check for multiple relationships among those testers.
Flag documented multiple relationships in the local table, recording which testers and
paths are involved. Work matches with one documented path and no known second path first
to distinguish the groups [S46].

When testing a proposed mother, open **Shared Matches** for matches already traced to her
family [S40 @2026-12-11]. Check the returned pedigrees for more descendants, including
descendants of her parents [S61 @2026-12-11]. Record where each path meets the family and
keep the proposed mother's identity open when the paths establish only a wider family link.

When testing an ancestor's proposed parentage, draw a local descendancy chart of the
shared matches through that ancestor's children and through proposed full siblings and
half siblings [S99]. Mark the unproved links and show which parent each proposed half
sibling would share. Trace the collateral path that could distinguish the parental lines.
Keep the parentage open when shared-match membership is the only support [S100].

When the proposed father appears in the 1850 U.S. free-population schedule, use household
members of plausible ages as candidate siblings or half siblings of the focal ancestor.
Trace those lines and look for their descendants in the focal kit's existing matches [S176].
Use the census roster as a lead and establish the proposed parent–child links from other
records [S177].

When several match groups point to different candidate families, use ThruLines to find
proposed descent paths [S33 @2026-12-12] and Shared Matches to identify more testers
[S40 @2026-12-12]. On one local chart, start each branch with its most recent common
ancestor at the left and give each generation its own column. Mark unknown generations
with `?` and leave the branches unjoined where their connections are unresolved. Label
the last column with the focal kit and enter each match's cM with that same kit
[S136 @2026-12-12].

When testing a proposed sibling link, compare one documented descendant of the proposed
sibling with matches through different children of the target ancestor, following the
comparison reported by Elder [S134† @2026-12-12] [S135 @2026-12-12]. Open that descendant's
**Shared Matches** from the focal kit and record the visible pairs in the local table
[S40 @2026-12-12]. When the documented paths converge on the target ancestor and bypass
the competing branches of the focal tester's pedigree, prioritize the sibling hypothesis
and keep other shared paths open.

When one spouse's parents are unknown, open **Shared Matches** for the documented
descendants of the couple [S40 @2026-12-12]. As Bartlett proposes, open the unplaced
matches' own lists and look for candidates who appear on one another's lists
[S125 @2026-12-12]. Compare those candidates' accessible trees to find whom they might
descend from in common [S125 @2026-12-12]. Keep the link to the unresolved spouse open
until records support it [S100 @2026-12-12].

If the pairs sharing the most cM with each other lead only to documented branches,
check lower-ranked rows in those same lists for ThruLines paths through an earlier
generation [S40 @2026-12-12] [S125 @2026-12-12] [S33 @2026-12-12]. Verify any suggested
descent before assigning the match [S33 @2026-12-12].

Orient SideView's initially anonymous Parent 1/Parent 2 split with known relatives. When a tested biological parent matches you, Ancestry labels the split maternal/paternal automatically.

To orient an unplaced group, open **Shared Matches** for each documented half sibling
already visible from the focal kit [S179 @2026-12-12]. Record the biological parent each
sibling shares with the tester. Use each overlap to prioritize that parent's branch
[S184 @2026-12-12] [S179 @2026-12-12]. A full sibling's list can supply matches through
either parent [S66 @2026-12-12]. Full-sibling overlap alone leaves the side unresolved.

If known matches leave the side unresolved, look for a region that appears under just one parent
number in **Regions by parent** and fits documented ancestral places on only one side. Use it as
a provisional clue to which parent is which [S47 @2026-12-11] [S50 @2026-12-11]. Use the same
provisional mapping to read that kit's **Matches → By parent** view [S50 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: publish --> A saved parental mapping gives Ancestry the living tester's maternal and paternal labels for their DNA match groups [S66 @2026-12-12]. Check which kit invitees can see those labels on living matches [S94 @2026-12-12] and answer the privacy gate in `SKILL.md` before saving. Keep provisional mappings local.

After clearing the privacy gate, save a documented parental mapping from
**Matches → By parent**. Under the corresponding parent number choose **Edit parent**,
select **Maternal** or **Paternal**, and choose **Confirm** [S66 @2026-12-12].
Record the mapping as user-assigned and treat individual match placements as provisional
until the pedigrees support them [S92 @2026-12-12].

Read a **Maternal** or **Paternal** label relative to the tester whose match list is open
[S65 @2026-12-11] [S66 @2026-12-11]. Leave the other tester's side unresolved until their
own authorized results or documented descent establish it. Either side or both may fit.

Read an automated single-parent label as a lead to the predominant side [S103 @2026-12-12].
Ancestry's **Matches by Parent** help describes a cutoff of at least 90% of the shared DNA
pointing to that parent [S66 @2026-12-12]. Keep an independently supported path through the
other parent open.

If both parents' families descend from the same endogamous population, check documented
relatives on each side for a match labeled **Both sides** or **Unassigned**
[S103 @2026-12-12] [S66 @2026-12-12]. Keep shared population ancestry and separately
traceable connections through both parents in play. Require pedigree evidence before
assigning either connection [S104 @2026-12-12].

Check automated SideView assignments against documented relatives when parental lines
share an endogamous population or the kit has few genetic matches to support the split.
Russell flags both limitations [S167]. Ancestry's phasing description explains how limited
shared DNA can leave the split incomplete and how relatives through both parents can
complicate the grouping [S168]. Leave unsupported side assignments provisional.

To screen for endogamy on one parental side, apply one **Shared DNA → Custom centimorgan
range** to the kit's match list. In that dated view, tally the maternal-only and
paternal-only matches at the same cutoff. Keep **Both sides** and **Unassigned** in their
own counts [S28 @2026-10-22]. Use a marked imbalance to choose which side's pedigree to
check first for endogamy or a founder effect [S75 @2026-10-22]. If either tally is
incomplete, leave the comparison open.

When comparing match counts across ancestral communities at the same cM cutoff, allow
for differences in testing participation [S148] [S32] and for endogamy [S148] [S149].
Leave the cause of an imbalance open when you have only the counts. If few or no matches
point to an ancestral homeland, keep that line open and revisit the same kit as new
matches arrive [S147] [S32].

Orient each kit separately. A sibling's or other relative's Parent 1 can be the opposite side from yours, so record the maternal/paternal mapping for every kit you compare, along with the known relatives that established it. Treat a 'Both sides' assignment as a hypothesis, not evidence of double relatedness, until known relatives, shared matches or mapped segments support it. Leave Unassigned matches unplaced. Check cluster sides against documented relatives as well. A cluster review put matches from one documented parental line on both sides [B43]. A 2023 sibling comparison also illustrates why each kit needs its own Parent 1/Parent 2 mapping [B32].
When compiling one parent's match list, also review the Both and Unassigned sets. In one family, the maternal and paternal filters each left out matches labelled Both. The child also had an Unassigned match whom the tested parent recognized as a first cousin’s son [B35]. Record the displayed side label and its origin (provider prediction, user-assigned or unknown; see the label-origin check in [section 6](#6-detect-a-label-that-already-uses-your-shared-match-evidence)) separately from your own side assignment and the evidence for it.
**Output:** a compact comparison table and the next match that distinguishes the competing paths.

## 3. Search collateral names, not just the ancestral surname

**Use when:** the main surname search finds nothing.

Search Ancestry matches for surnames along the descent paths, including spouses who married in, and for birthplaces along those paths (Bartlett, 2024-07-19). A match's married surname can hide the connection that its parent's or grandparent's surname reveals.

Surname and birthplace searches require no membership; viewing tree details does.

For a historical unknown-father search, list which matches in the working remainder from
[section 4](#4-put-the-branch-code-first-make-the-dots-readable) have usable trees. Give a
tree with ancestors in the mother's documented locality priority over one whose only
overlap is at state or regional level. Among equally relevant trees, start with the
match sharing the most cM with the kit [S76].

In that tree, compare ancestors' surnames with those of men recorded near the mother in
historical census returns around the child's birth [S76] [S80]. Record the place and
census year behind each overlap. Use it to choose families to trace and keep the father's
identity open.

In **DNA → Matches → Search**, distinguish **Match name**, which searches the displayed name
or username, from **Surname in matches’ trees**, which searches surnames in the trees
[S59 @2026-12-11]. If a displayed username joins the surname to a given name, check
whether the surname alone retrieves it in the current kit and compare both search results
[S58 @2026-12-11]. For an mtDNA line, search the trees for the deceased ancestor's surname
even if candidates use different surnames. Inspect accessible trees for the specific
ancestor and trace the proposed descent [S58 @2026-12-11].

When an ancestral surname may have variant spellings, choose **Include similar surnames** in
**Surname in matches’ trees**. Use **Birth location in matches’ trees** for a birthplace
on the line [S59 @2026-12-12]. For the separate **Match name** search, run each documented
ancestral spelling as its own query, following the approach reported in Bardige's talk
[S139† @2026-12-12] [S59 @2026-12-12]. Review returned low-cM matches whose trees could
test the line.

When testing a disputed surname, open the accessible trees returned by **Surname in matches’ trees**
[S59 @2026-12-12] and identify which deceased people bear the name in each. Tally trees
that only repeat the disputed surname on the target ancestor separately from trees that name
a different bearer [S91 @2026-12-12]. Trace a different bearer’s line before using it
to test the proposed surname.

Distinguish those match-list searches from a match's **Trees** comparison. Matching surnames,
matching ancestor birthplaces and common-ancestor details in that comparison require a
family-history membership and a linked tree [S32 @2026-12-11] [S39 @2026-12-11]. Record a
locked comparison as unavailable [S42 @2026-12-11]. The surname comparison reaches up to
seven generations [S39 @2026-12-11]. Use **Ancestor Birth Locations** in the **Trees** tab
to compare the displayed places with the documented pedigree [S32 @2026-12-11].

In a match's **Trees → Surnames** comparison [S172 @2026-12-12], open a shared surname
if it is linked. Check the match tree's count where shown and compare deceased people
who bear that surname in the two trees [S171 @2026-12-12] [S173 @2026-12-12]. Use
**Ancestor Birth Locations** to narrow the branch to check, then verify descent through
the specific person whose name and locality fit [S172 @2026-12-12] [S171 @2026-12-12].

If **Ancestor Birth Locations** omits an expected place, inspect the birthplace entries
for the deceased ancestor in each linked tree you can open [S32 @2026-12-12]. Check the
public trees covered in Estes's description [S161 @2026-12-12] and linked trees shared
with you by invitation [S39 @2026-12-12]. Leave the birthplace comparison unresolved if
you cannot open the relevant tree or confirm its birthplace entry.

If an area has no pins in **DNA Matches → By location**, leave its match coverage unresolved
and use the full match list for branch research. The map shows fourth cousins or closer who
have added a location [S116 @2026-12-12]. According to Judy Russell's 2023 example, the
location view can omit much of the kit's match list [S115† @2026-12-12].

When a match's tree names an immigrant ancestor, use records for that person to verify
the birth village and parents. Compare the village's parish at the time of the event
with the documented parishes in your pedigree. Search the nearby branches first and
keep the others open. Carry any unresolved parent link as a hypothesis [S22].

On the branch you are testing, build a generation-by-generation list from parish
marriage and baptism records, including birth surnames. If a generation has no surname
in common with your pedigree, extend the search one generation where records permit
[S22]. Use dates, places and documented parent links to test any surname overlap [S24].

If the match's tree shows a deceased couple without showing how the tester descends
from them, trace both spouses' ancestry and leave the tester's generation open. Keep
parents, grandparents and great-grandparents in play where the evidence allows [S23].

When a shared parish points to a possible connecting family, look for the marriage
act of the couple whose parentage would test that connection [S23]. Record any parents
the act names for each spouse and check those lines against the candidate family [S24].
Keep the connection open if the act is missing or names no parents.

When a shared match's surname is unfamiliar, try the descent check reported in Bardige's
talk [S139†]. Start with a deceased woman in the accessible tree who bears the ancestral
surname. Follow her marriage and her descendants' changes of surname down the proposed
path. Check marriage and parent–child links against the available records [S142]. Keep
the connection open wherever the descent breaks.

For an ancestral-homeland question, make a local Leeds chart [S138] and list
the birthplaces of deceased ancestors from the accessible trees in each group [S137].
Leave missing branches and birthplace fields unresolved. Use the resulting places to
choose which pedigrees and records to check. Let the evidence determine how many groups
you have and which, if any, represent a grandparent line [S138].

When a cluster's locality lead rests on one match's great-grandparent line, check the
match's other pedigree branches for connections to either spouse in the couple that
anchors the cluster [S133]. Keep the proposed great-grandparent connection provisional
even if this review finds no other path [S133] [S100].

When a parish register is hard to access, check the deceased profiles on the candidate
branch of the match's accessible tree for attached copies of church records
[S73 @2026-12-11] [S74 @2026-12-11]. Use the records to check the match's proposed
parent–child links before extending your pedigree.

**Privacy gate:** <!-- privacy-gate: contact --> Confirming a tester with a kit manager is contact with a living person about their DNA; answer the privacy gate in `SKILL.md` and stage it through [DNA match outreach staging](dna-match-outreach-staging.md).

Check whom the tree uses as its home person before looking for the tester’s ancestral line. In a reported search it appeared only after the researcher switched from the wife, the tree’s home person, to her husband [B38]. Before adopting the line, confirm the tester with the manager and the descent with records. The home-person setting alone cannot identify the tester.

If broad ancestry regions give little direction in an endogamy investigation, use the
places and periods in an Ancestral Journey to focus the match search. Journeys use networks of
DNA matches to suggest where their relatives lived or moved during the past 300 years
[S37 @2026-12-11]. Compare surnames in the Journey's match trees with the documented pedigree
to decide which lines to trace [S36 @2026-12-11].

To see how a known line may be represented in the estimate, open a close match with a
documented connection to the maternal or paternal line you are checking. Use
**Shared Matches** to look for other documented relatives on that line. Then open the selected
match's **Origins** tab to compare the regions shown [S108 @2026-12-12]
[S32 @2026-12-12]. Check whether a shared region also fits the match's other ancestral
lines before using it as a lead [S108 @2026-12-12].

For an unplaced match, compare its **Origins** with the tester's already assigned
**Regions by parent** [S32 @2026-12-12] [S50 @2026-12-12]. Following Russell's suggestion,
use a shared region displayed on only one of the tester's sides to choose which pedigree
to check first [S167 @2026-12-12]. Leave the side unresolved when the shared regions fit
both parents or point in different directions. Confirm the connection with documented
relatives and descent paths.

On the Ancestry website, open **DNA → Compare** and switch between **Regions** and **Journeys**
[S51 @2026-12-11]. Verify the reference kit and compare the same available kits in both views.
Review both parental sides if the Regions comparison shows that split [S47 @2026-12-11].

According to the supplied excerpt, Russell runs branch-specific **Regions** comparisons
in batches [S166† @2026-12-12]. Compare the displayed percentages for the region under
study among matches already available from the same documented branch. Use
**Add someone** for up to ten matches at a time and replace those matches for the next
batch, keeping the reference kit fixed [S51 @2026-12-12]. Use patterns to guide the
locality search and check the proposed origins against the pedigrees.

When a Region or Journey panel shows matches, use the displayed names as a shortlist. Leave a
missing match's assignment unresolved [S47 @2026-12-11] [S37 @2026-12-11]. In DNA Compare, a
missing label can reflect a match's choice to show only the Regions and Journeys you have in
common [S51 @2026-12-11].

When checking a particular family line against an Ancestral Journey, compare the matches
shown in that Journey [S37 @2026-12-12] with the branch assignments you have already
documented, as Elder did [S145 @2026-12-12]. Use the overlap to choose which documented
paths to compare with the Journey's places and periods.

Use a shared Region or Journey as a locality lead. Establish the common ancestor from the
pedigrees and match evidence. Keep alternative paths open, including one through an ancestor
from a place absent from both reports [S47] [S37].

If an expected Journey is missing from a cousin's results, compare the tester's and cousin's
documented descents, then check for shared matches with documented ties to the line. Start with
a cousin whose only known connection to the tester runs through that line. Keep the proposed
connection open when the missing Journey is the only conflict [S47] [S37].

When ancestors on both sides of the tester's pedigree lived in the Journey's places at the
relevant time, keep maternal, paternal and both-side explanations open [S36 @2026-12-11].
Check matches with documented descents on each side. Ancestry's **Both sides** Journey label
reflects matches assigned to each parent [S38 @2026-12-11]. Require pedigree evidence before
recording a relationship between the parents.

Treat a settler or diaspora Journey as a lead for a match search, not as evidence that a direct ancestor lived there. One researcher attributed a Tasmania Journey to descendants of an ancestor’s emigrant sibling [B36]. Trace the emigrant’s branch before assigning a residence to the direct ancestor. Where the view is available, filter matches by that Journey and trace their trees to the collateral line that connects. Record the Journey's paternal/maternal label with its date, and separately the side of each tree person it lists. One Journey’s displayed tree people came from both parents’ sides [B33]. Those people come from your own tree, so they do not independently confirm it.
**Output:** specific matches and people to trace back to the candidate couple.

## 4. Put the branch code first; make the dots readable

**Use when:** you repeatedly inspect the same matches.

**Privacy gate:** <!-- privacy-gate: publish --> A match note can name living matches and state a tentative relationship, and people with whom the test is shared can read it. [S72 @2026-12-20] Before writing or revising a note about a person who may be living, list who can read the test's notes and answer the privacy gate in `SKILL.md`. Access to the matches, or a tester's permission to analyze them, is not permission to show a hypothesis to those readers. Without that permission, keep the hypothesis in a local file and leave the note unchanged.

Begin each note with the ancestral branch, followed by review date, basis and next question (Bartlett, 2024-07-19; 2025-01-01).

Notes hold 500 characters. The owner and invitees can see them. Collaborators and managers can edit them. [S72 @2026-12-20]

```text
M16 hypothesis | reviewed 2026-10-03 | basis: Ruth's tree and census
| next: obtain J.K.'s parent birth record
```

**Privacy gate:** <!-- privacy-gate: publish --> Before saving group tags, check who can see the living matches' provisional branch labels in the Ancestry account, including anyone with shared access to the kit. Answer the [privacy gate](../SKILL.md#privacy-gate) for those labels and keep them local if the audience or permission is unresolved.

When reviewing a branch, read the notes displayed below match rows in the match list
[S72 @2026-12-12]. Use the documented common ancestors in those notes to find matches
you have already placed, including matches without Ancestry's own common-ancestor hint
[S169 @2026-12-12].

Leeds (2023-03-27) documents group dots following palette order rather than the order of assignment. Leeds's eight-group scheme uses the middle row from right to left, **green through yellow**: paternal cool colors appear ahead of maternal warm colors. A reader's comment on that post, dated 2024-12-06, reports that the dots appeared in the order the groups were created, whatever their color [B46 @2026-11-12]. Check the order in your own list. Write a legend linking each color to its ancestral branch.

When a match has several group icons, hover over each icon to read its group name
[S28 @2026-12-11]. Use the legend to identify the branches. If the tags point to separate
branches, check why each tag was assigned and trace both paths before recording a second
relationship [B46 @2026-12-11].

Put a match in each relevant group. Revisit its note when a tree, record, relative or available view changes.

**Privacy gate:** <!-- privacy-gate: publish --> A tree tag sends a living person's DNA match status to Ancestry. Check the person's living status and which tree invitees can see the profile and tag [S119 @2026-12-12] [S121 @2026-12-12]. Answer the privacy gate in `SKILL.md` before applying the tag. Keep the label local if the audience or permission is unresolved.

After clearing the tree-tag privacy gate, label a confirmed DNA match on the corresponding
tree profile, as Southard suggests [S118 @2026-12-12]. Open the person's card, choose
**More options → Add tag** and select **DNA Match** [S119 @2026-12-12] [S120 @2026-12-12].
Reserve the suffix field for documented name suffixes.

The **Common DNA Ancestor** tag identifies an ancestor shared with at least one of the tester's DNA matches. The tag may refer to a different match. Trace the descent of the tester and the match under review to the tagged ancestor, and leave unsupported links open. [S187 @2026-12-21]

**Privacy gate:** <!-- privacy-gate: link --> A tree URL and common-ancestor names in an AncestryDNA match note can reveal the living match's family connection to Ancestry and the kit's invitees. Clear the match-note gate above for those fields and check what the URL exposes to each reader. If that disclosure is outside the cleared scope, keep the locator and connection in the local match note.

When records establish the connection, put the most recent common ancestor or couple and
the scratch-tree locator in the local match note [S65 @2026-12-11]. After clearing the
checkpoint, include the scratch-tree URL and documented ancestor in the AncestryDNA match
note. Keep the tree's access settings separate from who can read the note [S72 @2026-12-11].

When evidence changes a group's ancestral interpretation, record the revised claim and basis,
then review the assigned matches against it. Renaming or recoloring alone does not audit
membership. Preserve the matches and independent observations; distinguish reviewed,
unresolved and unsupported assignments. The [group-renaming example](https://whoareyoumadeof.com/blog/create-a-custom-group-of-dna-matches-on-ancestry/)
motivates this check.

After clearing the group-tag privacy gate, use **+ Add All**, if shown in the open cluster,
to apply a working group label to its listed members [S78 @2026-12-11] [S79 @2026-12-11].
Check the saved roster against the member list. Keep the label provisional until the
pedigrees support an ancestral assignment.

To remove an obsolete custom group and all its tags, choose **+ Add → Add/Edit Groups**
beside any match in the match list. In the side panel, select the pencil beside the group,
click **Delete**, and confirm with **Delete** [S28 @2026-12-11]. This permanently clears
the group's assignments. The matches stay in the match list [S28 @2026-12-11]
[S57 @2026-12-11].

When both great-grandparent lines above one grandparent are unresolved, use ThruLines to
shortlist strong matches for each documented great-grandparent [S82 @2026-12-11]
[S33 @2026-12-11]. Check the proposed descent in records and check the shared cM against
that relationship before using the match as an anchor [S83 @2026-12-11] [S33 @2026-12-11].

Review the anchors' available shared-match lists and record which matches the evidence
places on the documented lines [S83]. Give the remaining matches a separate working label
and leave their placements open. A gap in a shared-match list can leave a match from a
documented line in the remainder [S83]. Choose a match whose tree or shared matches point
to the unresolved branch and compare its possible relationships in
[section 6](#6-detect-a-label-that-already-uses-your-shared-match-evidence) [S82] [S83].

After clearing the match-note and group-tag privacy gate, save the great-grandparent and
remainder groups with distinct colors [S82 @2026-12-11] [S28 @2026-12-11]. Record the basis
for each label in the corresponding match note [S82 @2026-12-11] [S84 @2026-12-11]. Keep
the labels and notes local until the gate is cleared.

To start a roster for the tester's great-grandparent couple, use documented second cousins
through that couple and the shared matches shown for those cousins. Work out cousin degree
from the kit's actual tester. Keep each shared match's path provisional [S44].

To choose anchors for the second roster, open ThruLines for a documented parent of the
spouse whose family you want to set aside. Look for matches under that spouse's siblings
and verify their descent before using their shared-match lists [S44 @2026-12-11]
[S33 @2026-12-11].

For a working group labelled with an ancestral couple, preserve its roster. Record observed
membership in a second group anchored by a documented path through one spouse's line. The
members observed in the first group but outside the second can form a research queue; keep
unreviewed or unavailable membership separate. This is the remainder, not the intersection,
and supplies no proof that the remaining matches descend from the other spouse.
The [couple-group example](https://www.yourdnaguide.com/ydgblog/finding-3xgg-with-dna)
motivates this selection. A documented descendant through an ancestor's other partner can
help focus the anchor question, as in the [half-sibling example](https://www.yourdnaguide.com/ydgblog/half-siblings).

Give the remainder its own working label so you can return to it. To split it again at
the next ancestral couple, find a documented cousin who connects through one spouse's
family without descending from the couple. Check that cousin's shared matches within the
remainder, and use the reviewed rows outside the new overlap as the next research queue.
Keep unavailable comparisons unresolved at each split [S44].

If the clusters from a couple's collateral descendants all trace to the spouse whose
family you already know, move down to the couple's child in the tester's direct line
[S133 @2026-12-12]. Open **Shared Matches** for documented descendants through that
child's children outside the tester's own descent [S133 @2026-12-12] [S40 @2026-12-12].
In each new cluster, check members' shared-match lists for confirmed relatives of the
child's spouse. Keep unresolved placements in the local worklist [S133 @2026-12-12]
[S100 @2026-12-12].

Use the split even if a child's marriage record gives both parents' names and you have
yet to identify them in other records. Keep the names as leads while you use the match
group to look for collateral lines that can establish the couple's identity [S44].

After clearing the group-tag privacy gate, save the working labels as separate colored
Ancestry groups. Give the remainder its own color and retain the original group memberships
[S44 @2026-12-11] [S28 @2026-12-11].

When you have edit access and both the group-tag and match-note gates are cleared, work manually in the browser. Choose **Create group** above the DNA match list, enter a label for the documented ancestral couple, select its color and save with **Create group**. For each match with a documented path through the couple, open the match by name, choose **Add to group**, and select that group. Use **Add note** and **Save** for a new, cleared common-ancestor entry. Return to the match list and clear unrelated filters. Select that group under **Filter** and choose **Apply filters** to retrieve and check its saved roster. [S28 @2026-12-20] [S32 @2026-12-20] [S72 @2026-12-20]

**To isolate one man's line, pair the tester with a match through his other wife.** When the
tester descends from one wife of an ancestor and a documented match descends from another, their
shared matches are the network to search for the husband's line (My Family Pattern, 2026-01-01
[S12]); a half-sibling's descendants carry none of the other spouse's DNA [B57]. Membership alone
does not place a shared match on his line, since it can connect to each tester through a different
family; place it from its tree.

**Output:** a branch you can recognize while scanning a shared list, plus an explicit next task.

## 5. Fix the tester link; search hypotheses with a separate tree

**Use when:** generation counts disagree, or you need to find or verify a ThruLines path.

Confirm who actually tested and which tree person the DNA is linked to. A link to the tester's parent or grandparent shifts every generation count (Bartlett, 2026-03-27). The manager can be a different person. Cooper (2023-04-23) explains how linking the correct tree person lets Ancestry propose paths through other members' trees.

The tree's home person is a separate setting and can be anyone in that tree. Do not use
the displayed home person as the tester without checking the actual DNA-to-person link.

Read a DNA label such as “Daughter” as a choice of gender representation [S96 @2026-12-12]
[S94 @2026-12-12]. The test name, birth date and sex assigned at birth are editable kit
settings too [S98 @2026-12-12]. Confirm who provided the sample from registration records
or an already authorized confirmation before placing the tester in the pedigree.

Editing a tree leaves DNA matches and cM unchanged; it changes tree-derived paths.

For ThruLines, matching must be enabled, with family-history membership, two-step verification or Apple/Google sign-in, and a linked public or private searchable tree containing identifying details across at least four generations. ThruLines reaches fifth-great-grandparents. A match appears in ThruLines only when that match also has a linked public or private searchable tree in which a common ancestor can be identified. A missing ThruLine can therefore reflect the match's tree, link or searchability, or an unidentified common ancestor; on its own it does not disprove a relationship. Its parent filter uses biological-parent labels in the tree, rather than DNA By Parent.

In the tree already linked to the kit you're investigating, open an ancestor's ThruLines
using the link shown for that person [S29 @2026-12-11]. If the link is missing, check
**More → Tree viewing options → DNA → ThruLines icons** to see whether the tree is set to
display it [S30 @2026-12-11].

If the linked tree shows **Possible DNA matches**, treat each suggested profile as a candidate identity. Compare the profile with the match evidence you already have permission to review. Leave the identity open if that evidence cannot establish who tested. [S188 @2026-12-21]

If the ancestor's card offers **Add DNA matches descending from**, choose the match and
open **View connection** [S180 @2026-12-12] [S182 @2026-12-12]. Start with the first
missing person below the ancestor and open **Review Person** [S182 @2026-12-12]. Use the
contributing trees to locate records for each parent–child link. Keep unsupported links
in the local worklist [S33 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: publish --> Saving a suggested descendant gives
Ancestry the person's profile details and family links, including any details about a
living match or relative [S182 @2026-12-12]. Check tree visibility and which invitees can
see living profiles [S68 @2026-12-12] [S121 @2026-12-12]. Check any DNA match association
and its audience too [S30 @2026-12-12]. Answer the privacy gate in `SKILL.md` before saving.

After clearing the descendant privacy gate, use **Add to Tree** for one verified person
at a time, working down the line toward the match [S182 @2026-12-12]. Check the living
status and fields to be saved for each person. Stop at the first unverified link or
profile outside the cleared scope and keep the remaining path local [S33 @2026-12-12]
[S121 @2026-12-12].

From **DNA → Matches → By ancestor**, open the ancestor's ThruLines entry. If the ancestor
is unnamed, choose the known child on the tester's line [S31 @2026-12-11] [S32 @2026-12-11].
In **Relationships**, open the match count where shown and expand collapsed descendant branches
before scanning their cM [S31 @2026-12-11]. Use **List** to scan the matches by family line
[S33 @2026-12-11].

In one December 2026 ThruLines chart with 29 matches, expanding two crowded branches moved previously visible matches off screen. If branches shift during your review, bring them back into view and rank the matches by their displayed cM within the authorized view, without copying names or amounts into a worksheet. [S31]

For a kit with matching on, a linked public tree and family-history membership, choose
**DNA → Matches → Filter → Common ancestors → Apply filters** to shortlist matches with
a suggested common ancestor [S32 @2026-12-12] [S28 @2026-12-12] [S60 @2026-12-12]
[S97 @2026-12-12] [S96 @2026-12-12]. If an expected match is absent, check whether the
tester's linked tree documents the branch across the relevant generations [S60 @2026-12-12]
[S96 @2026-12-12]. Clear the filter to continue searching the full match list [S28 @2026-12-12].

If a match shows **Common ancestor**, open the match's profile and select
**View Relationship** in **Common Ancestors** to trace the proposed path. Then select
**View ThruLines** to look for other matches through that ancestor [S60 @2026-12-11]
[S58 @2026-12-11].

When looking for possible lineage testers, open **DNA → ThruLines** and check the ancestor
entry at every available generation on the target line [S33 @2026-12-11]. Compare the
candidate lists across generations and with the surname-search results for that kit. A
candidate absent from the older ancestor's list can still appear under a later descendant
[S58 @2026-12-11].

When testing two successive proposed ancestors on the tester's direct maternal line, open
the nearer ancestor's ThruLines **Relationships** view [S33 @2026-12-12]. In a local worksheet,
give each match one column and record its suggested descent. Open the next proposed mother's
entry and add its paths to the same worksheet, keeping both paths in the same column when
a match appears under both ancestors [S110 @2026-12-12]. Flag which paths could supply an
unbroken maternal descent for an mtDNA comparison and verify each proposed link in records
[S110 @2026-12-12].

If ThruLines and the closest matches leave a line unresolved, search the full DNA match
list for descendants, including low-cM matches [S73 @2026-12-11]. Search by surnames or
birthplaces of deceased relatives on the line [S59 @2026-12-11]. ThruLines can omit a
match when linked trees have too little overlap to identify a common ancestor
[S33 @2026-12-11]. In an accessible match tree, check for descent through a sibling of
your ancestor even when the tree leaves your ancestor's own descendants unrecorded
[S73 @2026-12-11].

If a known match is missing from an expected ThruLines path, compare the parent–child links
along the proposed line in the match's linked tree, if already accessible, with the documented
pedigree [S33 @2026-12-12]. According to Judy Russell, a wrong parent at a connecting generation
can account for a missing path [S117† @2026-12-12] [S33 @2026-12-12].

When screening ThruLines candidates for anchors, review the matches with the most cM to the
kit first and keep the smaller matches in the local worklist. Use cM to set the review order
and document the proposed descent before using any match as an anchor [S31].

For a first comparison spanning several of a proposed couple's children, use the
ThruLines family-line view [S33 @2026-12-12]. Start with the highest-cM match to the kit
within each represented child line [S101 @2026-12-12]. Keep the other candidates in the
worklist and verify each selected path before using it as an anchor.

When an existing ThruLines roster already includes matches through the proposed child
and sibling lines relevant to the parentage question [S33 @2026-12-12], use it as the
first worklist, as Elder did in planning her test [S145 @2026-12-12]. Defer building
another match group until you identify a gap that requires more candidates.

For a comparison spanning several proposed common ancestral couples, label and shade
rows by couple in the local table. Draw the tester's and each selected match's path to
the couple [S101]. Put the reference cM range for the relationship shown beside the measured
amount [S102]. If they disagree, recheck the two paths and the resulting cousin degree.

When looking for the ancestor's parents, use the ThruLines family-line view to shortlist
matches through the ancestor's children outside the tester's descent [S33 @2026-12-11].
Give priority to a child the ancestor had with a different partner from the one in the
tester's line. After documenting the descents, use several matches from that branch as
shared-match anchors where available [B57 @2026-12-11]. Check for additional shared paths
before assigning matches from their lists to the ancestor's family.

If the proposed person offers **Evaluate**, expand its source entries to identify the
contributing trees [S31 @2026-12-11]. Check whether an unexpected surname is a married name
and whether different dates or places distinguish same-named people. Record the disputed
parent-child link, the discrepancy and whether the link relies only on other trees
[S31 @2026-12-11].

If **Trees Linked to DNA Matches** appears in that panel, use it to identify which DNA matches
have the person under review in their linked trees [S31 @2026-12-11] [S34 @2026-12-11]. Check
whether those trees repeat the same unsupported link before treating them as corroboration.

If the match has also claimed the proposed descent, use the material already available to
trace the claim to its source. A claim that came from the hint or the same unsupported
trees is derivative. Seek independent records for the disputed link [S87].

When a ThruLines path looks wrong, open that candidate's **Shared Matches** and check for
documented relatives on the target branch and on other plausible branches [S40 @2026-12-11]
[S87 @2026-12-11]. Use those relatives to choose which branch to investigate. Leave branch
placement open from this view when it shows no matches you can place [S87 @2026-12-11].

If other evidence still points to the target branch after you reject the suggested path,
keep the match in the worklist. Trace the missing generations locally if the match's tree
stops short. If the match has identified an ancestor you are seeking, check the records
behind that lead [S87].

When a ThruLines parent suggestion could belong to a namesake, check the child's birthplace
alongside the siblings' birthplaces in the proposed family. Compare the suggested child's
death date and place with your documented ancestor's before accepting the link [S77].

**When ThruLines misses a match whose linked tree stops at their parents or grandparents, build the
sibling's line down to them.** No tree it searches then joins those people to your ancestor, and
your own tree can supply that link. Do descendancy research on the collateral line you expect, such as your ancestor's sibling, and add
it to your own tree, sourced, down to the match's grandparents; once your tree includes them,
Ancestry can make the connection (My Family Pattern, 2023-09-05 [S13 @2026-11-14]). Southard
likewise advises adding siblings, aunts, uncles and cousins, not only direct ancestors, because
they can become the missing links [S14 @2026-11-14]. Add only people known to be deceased, never
the match or a parent who may be living, and mark a path that appears this way tree-generated
until its descent is documented. It does nothing for a match with no linked tree.

For an unplaced DNA match, open available member-tree hints with **Review** on the Ancestry
website [S20 @2026-11-20]. Follow the hints to sketch a path to a possible common ancestor
in a separate local working tree [S19 @2026-11-20]. According to Rachel Christian, this
use of hints calls for follow-up research [S18† @2026-11-20]. Keep each link provisional
until independent records support it.

When a match's tree ends short of a plausible common ancestor, translate the relationship
alternatives in [section 6](#6-detect-a-label-that-already-uses-your-shared-match-evidence)
into generations back from each tester [S26 @2026-12-11]. Extend the branches that could
meet at the more likely depths first. Keep less likely depths in the worklist for a later
pass [S65 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A scratch tree or profile search can send the living match's and relatives' names, life details and proposed relationships to Ancestry. Answer the privacy gate in `SKILL.md` before entering those details. Keep identifying details, DNA amounts and any key to placeholders local. If permission or the scope of disclosure is unresolved, use the local working tree. A tree for a relative's kit can send the living tester's and relatives' names and family relationships to Ancestry. Apply the same gate before entering those details.

To use Ancestry's tree hints on the match's side, start a separate scratch tree through
**Trees → Create & Manage Trees → Create a new tree**. Start with a placeholder for the
match as home person and a placeholder parent to reach the naming prompt. Clear public
viewing when saving [S65 @2026-12-11] [S67 @2026-12-11]. Before adding family details,
set the tree to **Private Tree** and prevent it from appearing in searches under
**Tree Settings → Privacy Settings** [S68 @2026-12-11]. Keep the tree unshared and unlinked
from any DNA kit.

Within the cleared scope, seed the scratch tree with the visible deceased relatives and
relevant links from the match's tree. Mark anyone who may be living as living and use
placeholders for them. Treat each copied link as a lead [S65 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: link --> Verify that the temporary relationship can be removed while retaining the profile. Confirm authorization for creating and subsequently removing this temporary link. Before saving, clear all identifying data the two placeholder labels and the temporary spouse or child relationship would disclose to Ancestry. Obtain explicit permission for any disclosure involving a living person as an additional condition. Use the local working tree if removal, access, disclosure scope or permission is unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

**Privacy gate:** <!-- privacy-gate: publish --> Before saving profiles to the Ancestry scratch tree, clear all identifying data in the deceased relatives' names, life details and family links, including what those links could reveal about living relatives. Obtain explicit permission from any living person whose information would be disclosed as an additional condition. Keep the branch local if access, disclosure scope or permission is unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

**Privacy gate:** <!-- privacy-gate: link --> Before saving the connection in the Ancestry scratch tree, clear all identifying data disclosed by joining the detached profile and documented profile, including the connecting relationship and any identities the combined branch could reveal. Obtain explicit permission from any living person whose information would be disclosed as an additional condition. Keep the connection local if access, disclosure scope or permission is unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

To start a disconnected branch for an unplaced match, use the same private, unsearchable, unshared Ancestry scratch tree and keep it unlinked from DNA. Keep living identities, DNA amounts and the placeholder key local. Add a placeholder as a temporary spouse or child of an existing placeholder. Remove only the explicitly authorized temporary relationship and confirm that the new profile remains with no temporary links. Add the deceased relatives and their family links to the detached branch within the cleared scope. Join the detached branch to the documented profile only when records establish the connecting relationship. If the user declines a save or removal, make no change to the Ancestry tree for that step and keep it in the local working tree. [S187]

For each generation, open **Review Details → Records** on a potential-parent hint and
check which records support the parent–child link [S69 @2026-12-11]. Add the supported
parent to the scratch tree, then check the new profile's hints for the next generation
[S65 @2026-12-11].

If a deceased person's profile has no useful hints and its surname field combines names
from successive marriages, edit the scratch profile to use the documented birth surname
and reopen the hints [S65 @2026-12-11] [S67 @2026-12-11]. Preserve the other names in the
local notes and check any new records for the parents they actually name.

If a deceased person's sparse profile has no useful hints, open **Search** from the scratch
profile and check the prefilled details [S70 @2026-12-11]. For a marriage search, try the
known given name of the spouse if the collection offers a spouse field [S65 @2026-12-11]
[S71 @2026-12-11]. If the record identifies the couple, use it to correct the spelling or
fill the missing surname in the scratch tree, then check both profiles' hints again
[S65 @2026-12-11].

If your own tree omits branches of a relative's ancestry, clear the tree-entry privacy
gate before you create a separate Ancestry tree for the relative's kit
[S109 @2026-12-12]. Use the private, unsearchable setup above [S67 @2026-12-12]
[S68 @2026-12-12]. Within the cleared scope, build the pedigree from the relative's
profile through their documented ancestors, including branches you do not share
[S109 @2026-12-12].

**Privacy gate before relinking:** <!-- privacy-gate: link --> A separate, labeled tree is not by itself a
privacy safeguard. Identify the kit-to-profile link and relationships involving living people
that the change would disclose to Ancestry, kit invitees and anyone who can see the linked tree.
Before setting or changing the DNA link or searchability, inspect the candidate people, notes
and tentative relationships against the actual visibility/searchability controls, and answer
the privacy gate in `SKILL.md`. Do not make a sensitive hypothesis searchable just to obtain
suggestions. If that disclosure is not explicitly approved or its scope cannot be checked,
leave the current link unchanged and keep the hypothesis local and unlinked.

Before changing an existing link, record the current ThruLines for the question in the local
worklist, with the kit, date, linked tree and profile, matches, cM and displayed paths
[S88 @2026-12-11]. After the update, compare the same ancestor views for paths that appeared,
changed or disappeared [S88 @2026-12-11] [S33 @2026-12-11]. Recalculation can reflect changes
to other linked trees too [S33 @2026-12-11].

After clearing the link privacy gate, open **Profile → Account Settings → DNA** and select
the intended kit, then **DNA and family tree linking → DNA link**. Choose the tree and the
profile of the person who supplied the DNA, then select **Link DNA results**. Apply the same
tester check to each kit you manage. Each test can have one linked tree at a time
[S89 @2026-12-11] [S88 @2026-12-11].

For a shared kit, check that the person making the link is the test owner or an authorized
**Collaborator** or **Manager** [S89 @2026-12-12]. To link the shared kit after clearing
the link privacy gate, select the actual tester's profile in the intended tree, as Estes
advises [S161 @2026-12-12]. When the tree belongs to another account, make the link from
the tree owner's account if it has an eligible DNA role, or use an eligible DNA account
with **Editor** access to that tree [S89 @2026-12-12].

Only after that privacy decision, for an unresolved ancestral path:

1. Preserve the evidenced tree and record the original DNA-to-tree link.
2. Put one candidate lineage in a separate, labeled research tree and link your test to **yourself as the actual tester** there.
3. Allow up to 48 hours after each change. Save newly surfaced candidates, their cM, proposed descents and the hypothesis that generated them.
4. Repeat for another hypothesis, then restore the original link.

If you already have permission to link a second AncestryDNA kit from the same tester, keep
the first kit on the established tree. After clearing the link privacy gate for the second
kit, link it to that tester's profile in the research tree [S88 @2026-12-11] [S89 @2026-12-11]
[S49 @2026-12-11]. Record which kit returned each path. Use the same kit for a before-and-after
comparison of a tree change.

Bartlett’s speculative tree change produced 31 new ThruLines candidates sharing 6–30 cM [B22]. Keep the tree change and the resulting candidates together so none is counted as independent evidence for the change. Independently document candidates' descents, check the recorded cM against the relationship-range reference, and compare those sourced placements under the competing hypotheses. Mark paths supplied only by the research tree “tree-generated.”

**Privacy gate:** <!-- privacy-gate: contact --> Writing to a match for records, photos and stories is contact with a living person; answer the privacy gate in `SKILL.md` and stage it through [DNA match outreach staging](dna-match-outreach-staging.md).

Do not drop a match whose descent from the common couple is documented just because it shares under 15 or 20 cM. True distant cousins often share one small segment (Bartlett, 2026-11-04). Make two separate decisions: whether to contact the match for records, photos and stories, and whether its segment counts as evidence. A small match can be a records lead even when its DNA cannot support the placement. Sort your documented matches by cM to see how many a proposed cutoff would discard.

When a suggested path runs through a match's parent who has also tested, compare both kits' amounts with you. First mark whether each figure is Ancestry's weighted headline or the unweighted amount, and compare the unweighted amounts. A small figure reported for a single match needs the same check. If the child still shares more than the parent, mark the path doubtful and keep three explanations open: a reporting or measurement difference, an incorrect path, or DNA from another source such as the other parent or another relationship. Check segments and shared matches before building out descendants on the strength of a green leaf. The [Gordon-line example](https://www.youtube.com/watch?v=nffEfpOI_k8), [parent/child example](https://www.youtube.com/watch?v=xv62kjXVi3g) and [small-match example](https://www.youtube.com/watch?v=EHUmd1Sfmn8) motivate this check.

Before treating a suggested ancestor's displayed match count as support for an older link,
inspect the available paths by child. Keep a row for each identified match and proposed
descent, distinguishing paths through your already-known ancestor from paths that might
independently check that ancestor's parentage. Preserve unknown paths, dependent testers
and possible additional relationships; a different child label alone does not establish
independent evidence. If the available view reaches one generation higher, compare those
paths too: support for the wider family does not select the particular child through whom
you descend. Southard's [2020 worked example](https://www.youtube.com/watch?v=em_dMWtbJ-s)
shows why the headline count can be misleading. Document each proposed link before
promoting it.

If ThruLines suggests the same parent to several tested descendants, repeat the path
check in each already authorized kit [S33 @2026-12-12]. In Elder's comparison, the same
parent suggestion appeared across kits that included matches whose paths reached only
the child whose parentage was in question [S183 @2026-12-12].

When tallying matches through the proposed parents' other children, apply the exclusion
reported by Russell [S129†]. Set aside any match who also descends from the ancestor
whose parentage is in question [S130]. Keep those matches and all their paths in the
local worklist.

When an ancestor had children with two partners, compare that ancestor's ThruLines entry
with the entry for the partner on the tester's line, if both appear [S33 @2026-12-12].
In the comparison reported by Russell [S152† @2026-12-12], the common parent's count
included matches through children of both marriages. Use the displayed child paths to
identify matches through the other partner's children [B57 @2026-12-12]. Count each match
toward the partner on the tester's line only if a displayed path reaches that partner
[S33 @2026-12-12].

To see which ThruLines branches supply additional testers, compare lines at the same
generational depth where no pedigree collapse is known. Omit the same documented close
relatives from every tally. Read each count as the matches displayed for that line
[S33] [S77]. Keep sparse testing and gaps in linked trees open as explanations for a short
list on a documented line [S32] [S33] [S77].

When two testers with already authorized kits descend from the research ancestor at
different depths, hover over that ancestor's ThruLines entry in each kit to compare the
match counts and shared cM ranges. Open each entry to compare individual sharing amounts
[S33 @2026-12-12]. If the closer tester's list has more matches and stronger sharing,
start there, as Elder did in her comparison [S122 @2026-12-12]. Keep candidates unique to
the other kit in the local worklist.

When a low-cM ThruLines match matters to the hypothesis, follow Elder's plan to check the
same person against other already authorized kits with documented descent from the proposed
ancestor [S122 @2026-12-12]. Search each kit's full match list by the person's match name
or username [S59 @2026-12-12]. Record the displayed cM for each observed pair
[S32 @2026-12-12]. Leave missing comparisons unresolved. Require documented paths before
attributing the observed sharing to the proposed ancestor.

Even after documenting the displayed ThruLines path, check other branches of both pedigrees
for a second connection through a different surname or locality. Keep the source of the
shared DNA provisional while a second path could explain it [S77] [S33].

If the highest-cM ThruLines matches fall under one child of the target couple, verify their displayed descents in records. Check whether those matches also descend from that child's spouse and whether the tester has a documented connection to the spouse's family. Keep uneven inheritance and a second family connection open as explanations for the concentration. [S31]

Treat a ThruLines “half” relationship as a reading of the trees. A JewishGen presentation traced such labels to a contributing tree that recorded only one parent [B52]. Before
recording a half relationship or a second partner, check whether your tree and the trees on the
path record both spouses of the common couple. Resolve the couple from records and keep the half
and full alternatives open.

For a proposed ancestor, compare the ThruLines child list with the children named in records. In a 2022 comparison it displayed five children of a third-great-grandfather although the researcher had documented eleven. The display followed paths in participating testers’ linked trees [S3 @2026-11-12], [S4 @2026-11-12]. Build the
sibling set from records, and treat the missing children's lines as places to look for
untested descendants when choosing a tester (see
[unknown-parentage-wato.md](unknown-parentage-wato.md)).

If the ThruLines child list repeats a given name years apart and both profiles show adult
events, trace each person separately before accepting the suggested parentage. For a
daughter, compare her documented spouse or married surname with the name used in the
proposed parents' wills [S45].

When two suspected sisters married documented brothers, repeat the ThruLines comparison
from an already authorized kit whose tester has a documented descent through another child
of the proposed parent. Check that tester's matches through both marriages and through other
children of the proposed parent [S52 @2026-12-11] [S33 @2026-12-11]. Check whether that tester
also connects through the brothers' family before assigning the sharing to the sisters' side.

Before choosing matches for a Leeds chart, open the tester's grandparents in their existing
ThruLines and look for suggested paths to unfamiliar matches in the chart's cM range
[S53 @2026-12-11] [S33 @2026-12-11]. Exclude a match once the pedigree confirms it is the
tester's first cousin or descends from one.

**Output:** a verified tester/link statement and a candidate comparison for each hypothesis.

## 6. Detect a label that already uses your shared-match evidence

**Use when:** an Ancestry relationship label is being used to support a placement.

**Never count a shared-match-informed prediction as independent support for a placement derived from the same graph.** Larkin's 2026-07-24 account identifies the affected range as **~650–2200 cM**, including half-siblings, aunt/uncle/niece/nephew, grandparent/grandchild, first cousins and great-aunt/uncle or great-grandparent relationships.

Before treating a displayed relationship as Ancestry's prediction, check its origin.
A user-assigned relationship replaces the general prediction in the owner's match
list; manually assigned or changed parental-side labels carry a user-made indication.
Record the kit, view, date and label origin (provider prediction, user-assigned or
unknown), preserving any visible indicator. Treat a manual entry as a user's
assertion and retain its evidential basis where known; if the capture omits its
origin, leave it unknown. See [Assigning Relationships](https://help.ancestry.com/hc/en-us/articles/53933287432211-Assigning-Relationships-to-AncestryDNA-Matches)
and [Matches by Parent](https://help.ancestry.com/hc/en-us/articles/53933348047251-Matches-by-Parent).

In the match list, open the relationship link to see the other possible relationships
and their estimated likelihoods [S26 @2026-11-22]. Compare those alternatives with
the documented generations before assigning a cousin degree [S25 @2026-11-22].

When the cM fits both first cousin once removed and half first cousin, draw both paths
[S185] [S102]. Check for a one-generation offset in either direction under the first path
and for descent at the same depth through one shared grandparent under the second [S141].

If the DNA-based prediction and ThruLines differ, record the dated prediction and the
tree-derived path separately, even for a one-generation difference [S185 @2026-12-12]
[S33 @2026-12-12]. Mark any shared-match-informed prediction accordingly [S107 @2026-12-12].
Keep both hypotheses open while checking the cM alternatives and the disputed descent links.

Before relying on a ThruLines parental-side label, compare it with the label for the same match in the same kit's DNA match list. If they differ, compare them within the authorized views without copying the labels out, and treat the side as unconfirmed. Check the documented descent and leave the side unresolved if the records cannot settle it. [S31 @2026-12-20]

If the shared cM leaves second cousin and first cousin twice removed in play, check the
match's own Ancestry member profile for a self-reported **Age Group** [S140 @2026-12-12].
Compare it with the dated generations in the specific paths [S141 @2026-12-12]. If the
younger placement would make the match a known first cousin's grandchild, check whether
that cousin's documented dates fit the age band, as in the comparison reported in
Bardige's talk [S139† @2026-12-12]. Use the age band to order the record checks. Similar
ages alone leave both cousin degrees open.

Treat a **Parent/Child** match's cM as compatible with either generational direction
[S108 @2026-12-12] [S49 @2026-12-12]. Record any displayed mother or
father label separately [S49 @2026-12-12]. Use the testers' documented generations
to establish which person is the parent.

When comparing the same kit, match and view over time, keep each dated set of
likelihoods in the local worklist, even if the leading label is unchanged
[S106 @2026-12-12]. If likelihoods differ at the same reported cM, check Ancestry's
update notices for a model change [S107 @2026-12-12]. Leave the cause unresolved
until the evidence identifies it.

**Privacy gate:** <!-- privacy-gate: publish --> A saved relationship label discloses the
living tester's and match's family relationship and side to Ancestry and to the kit's
invitees [S90 @2026-12-11]. Answer the privacy gate in `SKILL.md` before saving, and keep
the label in the local worklist if permission or audience is unresolved.

To save a documented relationship after clearing the privacy gate, use **+ Add → Add/Edit
Relationship** beside the match. Select the family side and relationship from the kit
tester's perspective, then choose **Confirm**. Choose **I'm not sure** for an unresolved field.
Record the saved value as user-assigned [S90 @2026-12-11] [S88 @2026-12-11].

If the same person matches you and an older relative whose kit you can already inspect,
open the relationship alternatives in each kit [S26 @2026-12-11]. When the match shares
more DNA with the older tester and that comparison narrows the alternatives, work out the
match's placement relative to that tester first [S54 @2026-12-11]. Use the documented
connection between the two testers to carry the remaining possibilities back to your kit.

When several relatives' authorized kits match the same person, compare each total with
the relationship predicted from that tester's documented position in the pedigree.
Allow for different totals at the same pedigree distance [S151]. Keep a placement in
play when the only discrepancy is that a younger tester shares more than an older
collateral relative, as in Russell's comparison [S150].

If your cM leaves it unclear whether one match is another's child or grandchild, open
the older match's **Shared Matches** tab. In Enhanced Shared Matches, open the younger
match's relationship link to the older match and record the cM for that pair in the
local comparison table [S40 @2026-12-11].

Compare the pair's cM with both relationship ranges. The reported 1,994 cM [S55] fits
the grandparent–grandchild range and falls below the parent–child range [S56]. Use the
range check to prioritize a path and document its parent–child links before assigning it.

When a match around 1,800 cM could be your niece or nephew, look for a documented full
sibling in that match's **Shared Matches** [S174 @2026-12-12]. If Enhanced Shared Matches
shows their pairwise cM [S40 @2026-12-12], compare it with the parent–child range
[S175 @2026-12-12]. Verify the sibling's parent link to the match in the pedigree before
assigning the niece or nephew relationship [S174 @2026-12-12].

For a match already in the list, open the relationship link [S26 @2026-12-12] and read
**Unweighted shared DNA** in the window if shown [S92 @2026-12-12] [S95 @2026-12-12].

Open the comparison profile by selecting the match's name in the match list [S32 @2026-12-11]
or the match in ThruLines [S33 @2026-12-11]. Open the shared-DNA details for the unweighted
total and segment count [S36 @2026-12-11] [S31 @2026-12-11]. Compare the unweighted total,
which precedes Timber filtering, with the displayed shared cM [S35 @2026-12-11].

Allow for Timber weighting when inspecting an endogamous match [S105 @2026-12-12]. Timber
reduces the contribution of shared segments where they overlap regions with unusually frequent
matches for each tester [S63 @2026-12-12]. Keep possible additional descent paths in play
even when Ancestry has weighted the reported amount.

Before mapping an Ancestry amount to a relationship, record the weighted headline, unweighted amount, segment count, longest segment, kit and view date. If the longest segment alone exceeds the headline, mark it possibly reduced by weighting. If a figure still looks low for a documented path, use the match-to-match view to find the match's close relatives and compare your and your tested relatives' sharing with them through the same line; consistently larger amounts make the low figure doubtful, not the path. Keep the low figure recorded as observed and check the relationship range against each figure separately. The [Timber-weighting discussion](https://genarchivist.net/showthread.php?tid=576) and a [match-to-match comparison discussion](https://genarchivist.net/showthread.php?tid=137) motivate these flags. Close relatives inherit different segments; the sourced pedigree decides the relationship.

Pair the longest segment only with the unweighted amount, because Ancestry reports it before
Timber weighting. A [JewishGen talk](https://www.youtube.com/watch?v=0hGonlNLinM), citing
Ancestry's white paper, says the segment count is unweighted too. Compute an average segment
length as unweighted amount ÷ segment count, and label it so. Dividing the weighted headline by the count understates the average and mixes two
measurements.

When shared cM leaves a grandparent, half sibling, aunt or uncle in play, compare the
AncestryDNA segment count locally with Cody Ely's 2022 Library of Matches observations
[S131]. The sample had 19–27 autosomal segments for paternal grandparents, 22–43 for
maternal grandparents or paternal half siblings, and 35–56 for maternal half siblings
or aunts and uncles on either side [S131]. Keep all plausible relationships whose ranges
include the count. Use the ranges to prioritize pedigree checks and keep a plausible
relationship open if its only conflict is a count outside the sample range [S132].

For an endogamy shortlist, fill missing longest-segment values from the Ancestry match
details where shown [S35 @2026-10-22] [S75 @2026-10-22]. In the local comparison table,
sort by longest segment from largest to smallest, breaking ties by unweighted total cM
from the same comparison [S75 @2026-10-22]. Leave unreported lengths unknown. Use the
order to choose which pedigrees to check first.

At 90 cM or more, do not flag a match as possibly reduced by weighting or adjust its total.
Kessler found the weighted and unweighted figures always equal from 90 cM, and the unweighted
figure usually larger below it; Estes likewise reads Timber as removing segments only from
matches under 90 cM [S5 @2026-11-12], [S6 @2026-11-12]. Ancestry's help page on unweighted
DNA gives no threshold [B12 @2026-11-12].

If a transcribed AncestryDNA parent–child total is unexpectedly low, verify it in the
tested parent's match list or a supplied capture of that list. Check the same parent's
available comparisons with other documented children for a repeated pattern of low totals
and high segment counts [S62].

Use 22 autosomal segments, one per autosome, as the inheritance expectation [S63]. Flag
possible genotyping error if an unexpectedly low total comes with a much higher segment
count [S62]. Keep a documented parent–child path in play when the total falls below a
reference range. In one reported family, a predictor using only cM mistook low-sharing
parent–child pairs for full siblings [S62].

Keep three columns: observed cM, dated label with its origin, and sourced pedigree path. Include half and full alternatives when considering a relationship (Bartlett, 2026-03-27). A changed label belongs in the label/date column; inspect changed measurements, records or tester identity before revising the documented pedigree.

**Output:** a comparison table distinguishing user assignments from vendor predictions, with affected predictions marked “shared-graph-informed.”

## 7. Recover a missing row through another view

**Use when:** a relative is absent from a shared list or cluster.

When a deceased relative's only documented test is in another database, record the
missing Ancestry comparison as a database coverage gap. The DNA Geek raises this problem
for legacy kits [S164 @2026-12-12]. AncestryDNA does not accept DNA uploads from other
testing companies [S165 @2026-12-12]. Check the original database if you already have
an authorized comparison kit there. Keep the relationship unresolved if that pair
cannot be compared.

If a tester reports a failed sample, check any processing notice they already supplied. If it confirms the lab could not process the sample, record the comparison as unavailable and keep the relationship open. Leave the reported failure unconfirmed if the notice is missing or unclear. Keep the notice and kit details private. If results later become available and both kits participate in matching, review the already available, authorized focal kit's full match list. [S189]

If the initial match list yields only distant candidates, date the observation and
revisit the same kit later [S22 @2026-11-22] [S27 @2026-11-22]. Use **Filter → New →
Apply filters** to inspect recently added matches, then clear the filter to review the
full list [S28 @2026-11-22]. Treat a newly displayed closer label as a lead and check
the relationship as in [section 6](#6-detect-a-label-that-already-uses-your-shared-match-evidence).

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A new-relative alert can disclose a living tester's DNA matching activity and any match details in the email to the inbox provider and people who can see the inbox or its previews [S143 @2026-12-12] [S144 @2026-12-12]. Answer the privacy gate in `SKILL.md` before enabling delivery.

While waiting for DNA matches, check **Account Settings → Communications** for a
DNA-relative email topic [S143 @2026-12-12] [S144 @2026-12-12]. After clearing the
notification privacy gate, enable DNA-relative emails if offered, following the advice
reported in Bardige's talk [S139† @2026-12-12]. Use **New** in the match list to check
which matches actually appeared [S28 @2026-12-12].

If DNA-relative emails are enabled and none appear in the inbox, have the tester search
their spam or junk folder for Ancestry alerts [S156 @2026-12-12]. Include older messages
still in the folder, as the delayed alert reported in Hanchar's interview excerpt illustrates
[S155† @2026-12-12]. Verify any match in the same kit's full match list [S32 @2026-12-12].

To find matches you have yet to open, follow Southard's suggestion and choose
**Filter → Unviewed → Apply filters** [S128 @2026-12-12] [S28 @2026-12-12]. Use
**New** when the question is which matches Ancestry added recently [S28 @2026-12-12].

Treat an **Unassigned** match's parental side as unresolved, even if a tree proposes a common
ancestor [S66 @2026-12-12]. For a newly listed match, date the initial label and recheck it
after the kit's next SideView update [S103 @2026-12-12] [S66 @2026-12-12]. The match may have
tested after the previous update, or there may be too little shared DNA to place it
[S66 @2026-12-12].

When only one biological parent has tested, compare the tester's match list with that
parent's authorized list. Clear filters and check **Hidden matches** in the parent's kit
before recording an absence [S28 @2026-12-12]. If the match is still absent, investigate
the untested parent's side first [S178 @2026-12-12] [S179 @2026-12-12]. Keep both sides
open until a documented relative or descent supports placement. A small contribution
from the tested parent can fall below that parent's reporting floor [S104 @2026-12-12].

If a match labeled **Both sides** [S103 @2026-12-12] is absent from both tested parents' lists,
keep a split across short segments in play. SideView 2.0 can show a match from one segment
inherited from each parent when each parent's own total is below the reporting floor
[S104 @2026-12-12]. Keep the source of each segment unresolved until corroborated.

Standard Matches by Cluster uses **65–1300 cM** to the tester as its window and excludes closest relatives, inter-match links below 20 cM and SideView-unassigned matches.

If the standard chart represents only one parental side, confirm the parental filter and
check the other side's cluster list and ordinary match list [S78 @2026-12-11]
[S79 @2026-12-11]. When a documented family is missing from the clusters, check its
matches against the standard cM window and compare with an already authorized relative's
view if available. A match inside the window can still be left out [S78 @2026-12-11]
[S79 @2026-12-11].

If Ancestry says it could not cluster the kit's matches, check whether few matches fall
within the standard cM window [S78 @2026-12-11] [S79 @2026-12-11]. Use available shared-match
views to check for links among those matches [S40 @2026-12-11] [S81 @2026-12-11]. Keep the
cause unresolved when the message is the only evidence.

For a 25 cM target below the standard window, set a **custom cluster's search range to 20–60 cM**, select the target as primary, and add up to four sidekicks shared with it. Save the selections and returned rows. Sidekicks already within the chosen range need not be added separately.

If one match shares less than 20 cM with the active kit and the other shares at least
20 cM, open ordinary **Shared Matches** from the smaller match's page and look for the
larger match [S40 @2026-12-12]. Keep the same kit selected if you check the reverse view.
In Estes's 2022 comparison, the smaller match could be selected even when it was omitted
as a shared-match row [S169 @2026-12-12]. Record which view shows the pair. If both views
omit it, leave the pair unresolved.

Inspect a missing pair from another authorized kit's perspective (Estes, 2022-05-12).

If a documented first cousin also matches the person you are investigating, switch to
the cousin's kit if you already have permission to review it [S48 @2026-12-12]. Open
that person's **Shared Matches** from the cousin's kit [S40 @2026-12-12]. As in Mohler's
case study [S146 @2026-12-12], review rows missing from your own shared list and check
accessible match trees for deceased relatives on the unresolved line [S32 @2026-12-12].

If a match could be your full or half first cousin, follow Larkin's test. For each of the
two grandparent lines predicted by the full first-cousin path, choose one already tested,
documented first cousin once removed in the older generation [S126 @2026-12-12]. Confirm
that both anchors appear in your match list, then look for them in the candidate's
**Shared Matches** [S40 @2026-12-12]. Under the full path, the candidate would be a first
cousin once removed to each anchor [S126 @2026-12-12] [S127 @2026-12-12]. If just one
anchor appears, check the unfiltered match list and **Hidden matches** for an already
authorized kit in the missing pair [S28 @2026-12-12]. A match on one line and a verified
absence on the other favors half first cousin [S126 @2026-12-12]. Keep both paths open
when a shared-list omission is the only negative evidence.

Keep a proposed second-cousin-once-removed or more distant path open after a single
absence in a thresholded shared-match list [S126]. The reported range for second
cousins once removed extends below 20 cM [S127].

Once both kits are eligible to match, check the full match list for the expected distant cousin. An absence leaves open whether the pair inherited any of the same DNA from the proposed common ancestors and whether the service could have displayed the pair. Keep the proposed descent open and check it in records. [S190]

If an apparent close relative of a promising match is missing from a documented cousin's
shared-match list, keep leads about deceased ancestors from their shared tree in the local
worklist. Leave the apparent relationship and the missing DNA comparison unresolved [S76].

A match seen before September 2020 that shared under 8 cM after Timber can be missing now for
that reason alone. AncestryDNA's 2020 update reported only matches of 8 cM or more after Timber
and removed the smaller ones at the end of August 2020, apart from matches the user had
messaged, given a note, starred or put in a group [S7 @2026-11-12], [S8 @2026-11-12]. Its absence neither confirms nor
disproves the relationship.

Before attributing a match-count gap to different chips, check each kit's history for small
matches retained through the 2020 removal [S92 @2026-12-12] [S93 @2026-12-12]. With comparable
filters, compare **All matches** with each kit's parental counts, including **Both sides**
and **Unassigned** [S28 @2026-12-12]. Check which unassigned rows have a documented history
of retention. Leave the cause of the gap open when the counts are all you have [S92 @2026-12-12].

Do not read a documented relative's blank cluster cell or missing shared-list row as sharing below the displayed floor. Forum participants observed known relatives absent from thresholded displays and reported cases in which Timber reduced the sharing used for a threshold [B37], [B40]. In one pair, 51 cM before adjustment became 19 cM afterward, below a 20 cM shared-list floor [B40]. Where you manage one kit of the pair, open the direct comparison and record weighted and unweighted totals, segments, longest segment, kit and date; a longest segment larger than the weighted total signals reduction. A shared-view 'unweighted' line can repeat the weighted figure, as reported in one comparison [B39], and two kits of one person can differ, so record each kit separately.
If an extension-modified browser view hides a known row or saved group, compare the same
authorized account, kit and filters in an available unmodified view. Retain the observed
row/group differences before concluding removal or a failed save; reappearance does not
identify the cause. The [2020 rendering example](https://genealem-geneticgenealogy.blogspot.com/2020/07/greetings-this-email-is-only-for-those.html)
motivates this comparison.

When a supplied cluster grid and its dropdown lists differ, preserve both with the kit,
retrieval date and selected parental view. Record each person's listed groups separately
from the cross-group cells actually visible in the grid; retain discrepancies and multiple
observed associations rather than forcing one group per person. If the grid is unavailable,
mark those associations unverified. The [2025 example](https://dna-explained.com/2025/07/10/how-to-use-ancestrys-new-match-clusters-and-what-they-mean/)
motivates this comparison. Check saved manual tags against the recorded observations; neither
tags nor cross-group cells establish an ancestral path.

If the clusters show only as dropdown lists with no grid, count their members before marking
associations unverified. Ancestry's July 2025 announcement, as Seaver quotes it, says the grid
is not shown above 100 clustered matches [S9 @2026-11-12]. Estes saw the message "Chart view is
available for clusters of 100 matches or fewer" and got a grid by selecting Maternal or
Paternal, where that side's clusters had 100 members or fewer [S10 @2026-11-12]. Record which
view the grid came from.

For the roster, open the individual cluster in the list and review its member rows,
including any tree or match details shown there [S78 @2026-12-11] [S79 @2026-12-11].
Use the roster for who is listed. Use the chart or an available pair comparison to
check connections among them.

In the expanded cluster roster, read existing match notes and custom group dots where
shown [S180 @2026-12-12] [S181 @2026-12-12]. If the roster omits them, open the match
in the ordinary list [S72 @2026-12-12] [S28 @2026-12-12]. Use the documented branch in
a saved note to identify matches you have already placed before choosing an unplaced
member to investigate.

A match in the clusters of both grandparents on one parent's side most likely descends from
both of them: a first cousin through that parent's sibling, or that cousin's descendant.
Pedigree collapse can also put a match in several clusters [S10], [S11]. Read it as a
closer relative or a doubled line, not as a clustering error, and do not use it to tie either
cluster to one grandparent: Leeds notes that a match who shares two grandparents with you
merges their clusters [S11].

**Output:** a recovered observation with its kit, view, filters and date, or a request naming the missing tester pair. An absent row is “not shown,” never a measured zero.

## 8. Match the person across sites before using segments

**Use when:** you need segment data for an Ancestry match or have a result from another site.

**Privacy gate:** <!-- privacy-gate: contact --> Asking the tester or kit manager to confirm identity is contact with a living person; answer the privacy gate in `SKILL.md` first.

Compare the tested person's name or initials, manager, tree people and overlapping matches (Bartlett, 2022-07-06). Confirm identity through documented test-registration/upload provenance or the tester/kit manager. Compare Ancestry's **unweighted cM**, the amount before Timber, with the other provider's total, rather than using Ancestry's weighted headline (Larkin, 2021-06-05; updated 2022-03-29).

Keep the attachment record with the provider, private kit reference, date and who confirmed identity. Attach segment data only after that confirmation.

Ancestry has no chromosome browser: its Painter shows ancestry regions rather than match segments. Its download is a genotype text ZIP, not a match-list export, and it accepts no outside DNA uploads.

For a segment comparison that requires a new transfer from AncestryDNA, use the gated
GEDmatch workflow below [S157 @2026-12-12] [S112 @2026-12-12]. MyHeritage has closed DNA
uploads [S158 @2026-12-12]. FamilyTreeDNA accepts files from AncestryDNA tests processed
from May 2012 through September 2025 [S159 @2026-12-12]. A new eligible transfer gives
access to matches and the Matrix. Opening the Chromosome Browser for a new transfer
requires the Family Finder upgrade and a new sample [S159 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: contact --> A GEDmatch inquiry shares the sender's
identity and the proposed DNA or tree comparison with the living match through the cleared
messaging channel. Answer the privacy gate in `SKILL.md` before sending.

When a needed segment comparison is unavailable and you have the focal tester's
permission to use their GEDmatch kit, stage the request through
[DNA match outreach staging](dna-match-outreach-staging.md). After clearing contact, ask the
match privately whether they have a GEDmatch kit they would permit you to compare. If the kit
is missing, offer an optional transfer, as Estes suggests [S111].

**Privacy gate:** <!-- privacy-gate: upload --> A raw DNA upload sends the living tester's
AncestryDNA file to GEDmatch. Before transfer, check the chosen kit visibility and law-enforcement
matching rules [S114 @2026-12-12] and answer the privacy gate in `SKILL.md`.

After clearing the upload gate, have a willing tester upload their own AncestryDNA raw file
directly to GEDmatch [S112 @2026-12-12]. Keep the request to the raw file when the goal is
a segment comparison. One-to-One Autosomal uses two DNA kit numbers [S113 @2026-12-12].
For comparison permissions and report selection, see the
[GEDmatch workflow](gedmatch-practical-dna-workflows.md).

**Privacy gate:** <!-- privacy-gate: upload --> A GEDCOM upload sends the tester's family
links and any included living relatives' details to GEDmatch. Clear that disclosure separately
in `SKILL.md` before the file leaves the tester's device.

If the question calls for a GEDmatch tree comparison [S114 @2026-12-12], have the match
upload a GEDCOM after clearing the tree's privacy gate. Limit the file to the deceased
relatives needed for the comparison.

**Output:** segment evidence tied to a verified tested person on the other platform.

## Worked example

**Invented people and records; the 25, 9 and 1773 cM observations are reported by Bartlett (2024-07-07).**

Ada's 25 cM target J.K. has no tree. Ruth shares 9 cM with Ada but 1773 cM with J.K. Use Ruth's pedigree to construct J.K.'s family.

In this fictional case, Ruth and J.K.'s mother are full siblings. Ruth's tree, birth and household records provide the parents' names, allowing Ada to construct both sides of J.K.'s missing pedigree. Searching paternal collateral surnames finds another descendant with a usable tree. Records establish that Ada and J.K. are both great-great-grandchildren of the same ancestral couple, descending through different children; J.K.'s path runs through his father.

**Result:** Ruth is J.K.'s full maternal aunt, consistent with 1773 cM. Ada and J.K. have a documented third-cousin path through J.K.'s father, consistent with 25 cM in the [Shared cM Project chart](https://dnapainter.com/tools/sharedcmv4). The pedigrees identify their common ancestral couple. Use the close relative to identify the target, then trace both parental families for your own connection.

## Never delegate

- Inventing cM probabilities or relationship ranges: use the linked DNA-range/WATO recipes.
- Calling an Ancestry shared-match group or ThruLine segment triangulation.
- Attaching another site's segments to an unconfirmed profile identity.

The human views membership-gated trees, requests comparisons and confirms who tested.

## Reusable prompt

```text
Investigate this AncestryDNA target using my captured rows, notes and records.
Sort relatives by cM to the TARGET. Find its informative relatives and build
its family from records. Make a small anchor table, search collateral names,
and give the next identifying query. Check the tested person and linked
tree person. Mark labels that reuse shared-match evidence. For a missing
row, name the exact pair and another authorized observation route.
Keep observed cM, dated labels and sourced pedigree paths separate.
Do not invent probabilities or claim Ancestry segment triangulation.
```

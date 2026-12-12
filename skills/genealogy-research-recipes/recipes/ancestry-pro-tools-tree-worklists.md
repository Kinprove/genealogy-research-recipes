---
id: "ancestry-pro-tools-tree-worklists"
title: "Build and verify an Ancestry Pro Tools tree worklist"
summary: "Build place or tag worklists, audit Tree Checker flags, and review the scope of Ancestry Pro Tools maps and charts."
kind: "platform"
scope: {"platforms": ["Ancestry"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "ANCESTRY-PRO-TOOLS-TREE-WORKLISTS-01", "text": "Read each Tree Checker flag against the underlying profile and its sources before editing."}]
handoff: ["research-documentation", "evidence-proof-judgment"]
checked: "2026-11-22"
checked_basis: "Read 2026-11-22"
capabilities: {"browse": ["public catalogues, documentation and historical records"], "local_script": [], "extensions": [], "data_transfer": ["export", "third-party-tool"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Ancestry", "order": 360}
---

# Build and verify an Ancestry Pro Tools tree worklist

Use this recipe in an Ancestry tree you can edit, when you need a place or census worklist, a chart for a branch, or a way to triage possible tree errors. Read each Tree Checker flag against the underlying profile and its sources before editing.

## Create a locality or census worklist

According to the interviewee’s advice, use a locality-filtered list as a starting group for a one-place study, or use a common census tag to bring a set of profiles together. [S1†]

According to the interviewee, review the map’s numbered circles for a birth or marriage in an outlying place. [S1†]

In the intended tree, open **Find in tree** → **List of all people** → **Filters**. For a one-place worklist, select **Any Event** and the locality under **Events & places**. For a narrower search, choose an event such as birth and add a year or range, or use **Family line** to select paternal, maternal or end-of-line profiles. Record the active filters and work through the matches in Ancestry. A place match reflects an event recorded in the tree. [S7 @2026-11-22] [S2 @2026-11-22]

To retrieve a profile by event date alone, choose the event under **Events & places** and use **Exact year** or **Add range**. Leave the location field blank. [S2 @2026-12-12] [S16 @2026-12-12]

To group profiles in an unshared tree, open a person's card and choose **More options** → **Add tag** or **Edit tags**. Apply a standard label such as **Military Service** or a custom label for the census worklist. To retrieve tagged profiles, open **All People** → **Filters**, select the corresponding category under **MyTreeTags** and choose the tag. These tag filters are available without Pro Tools. [S6 @2026-11-22] [S2 @2026-11-22]

In the tree, open **View** → **Tree Mapper**. The map starts with direct ancestors. Set **Map Filters** to the family line, event, time or place you want to investigate. Check the active filters before comparing locations. Each numbered circle counts people with a matching event or fact in that area. Open the circle and check the underlying place entry before using it as a locality lead. [S3 @2026-11-22]

To look for migration across generations, keep the family-line filter fixed and compare mapped events across date ranges. Use changes in location as leads. Open the relevant circles and check the people and dates behind the events before attributing a move to a particular person. [S3 @2026-12-12] [S16 @2026-12-12]

## Generate a branch chart with known scope

According to the interviewee, use a branch chart as a visual reference and return to the underlying tree for the sources of its facts. [S1†]

**Privacy gate:** <!-- privacy-gate: export --> The selected branch’s names, events and relationships would leave Ancestry for the user’s device. Apply the [privacy gate](../SKILL.md#privacy-gate), including the retention rule. A printout of the visible branch would send those profiles’ details to the user’s local printer.

Open the intended tree first, then choose **Charts and Reports** from **View**. Under **Document type**, use **Descendancy** for a line of descendants, **Register** to group descendants by family, **Ahnentafel** to trace ancestors, or **Family group sheet** for parents and their children. Set **Focus person** to the person the report should start from and choose the generation count when offered (2–7). Check the preview for the chosen branch and preferred parents. Download the branch chart to the user’s own device when a local copy is needed. [S4 @2026-11-22]

For a DNA question, set the ancestor under study as the **Focus person** in **Descendancy**. [S4 @2026-12-12] Follow the ancestor’s children forward to identify collateral branches that could connect an existing DNA match or supply a candidate for Y-DNA, mtDNA or autosomal testing. [S16 @2026-12-12] Verify the parent–child links before using a path to explain a match or select a tester. For anyone who may be living, apply the [Living people rule](../SKILL.md#living-people).

For a copy of the tree view, choose **Fan**, **Horizontal** or **Vertical** from **View** and bring the part you need into view. Use **More** → **Print** to print the visible part on the user's local printer or save it to the user's device if the print dialog offers a PDF option. Check the preview for the intended scope. [S8 @2026-11-22] [S4 @2026-11-22]

## Verify a flagged problem

According to the interviewee, check Tree Checker flags before changing the profile. [S1†]

Open the intended tree that you own or can edit and select its **Tree rating** or circled exclamation mark. The checker requires at least 50 people in the tree. If you use **Tree Checker** from **Pro Tools shortcuts** on the homepage, confirm the tree before reviewing the queue. The shortcut opens the last tree you viewed that you own or can edit. [S5 @2026-11-22]

Read a **Tree rating** of 10 as the top score for Ancestry’s checks for source coverage and possible errors. [S5 @2026-12-11] Check the evidence for each relationship you rely on, even if the Year in Review labels the tree **Elite**. [S11 @2026-12-11]

In **All People** → **Filters**, use **Tree checker** to select a category such as possible duplicates or people with only tree sources. Combine it with **Family line** or **Events & places** to narrow the review. Work through the on-screen list. If it is empty, clear or broaden the filters before drawing a conclusion. [S2 @2026-11-22] [S5 @2026-11-22]

To review profiles with no recorded relationships, clear the **Tree checker** filters and select **Family line** → **People without relationships** in **All People**. [S2 @2026-12-12] Check each profile for evidence of a connection before treating the missing link as an error. [S16 @2026-12-12]

After clearing **Possible duplicates**, treat the empty list as the result of that pass. Reopen it on a later visit to check the current suggestions. Flags appearing after an earlier pass were reported in 2024 and 2025. [S12†] [S13]

Open the flagged person's profile and use the circled exclamation mark or **Tools** → **Check for errors**. Review the profile and its sources to decide whether the flag points to a duplicate, an incorrect value or missing documentation. Leave unresolved gaps open. [S5 @2026-11-22]

For a possible duplicate involving an unnamed child, compare the dates, parents and records of both children. Check pairs with another unnamed child and pairs with a named child, both reported in early Tree Checker use. [S12†] [S14] Keep the flag open if the evidence is inconclusive.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Dismissing a duplicate flag sends the decision about the two flagged profiles to Ancestry. If either child may be living, apply the [privacy gate](../SKILL.md#privacy-gate) before submitting the decision.

When the records establish two distinct children, keep both profiles and choose **Not a duplicate** for that pair if the panel offers the control. [S15 @2026-12-11]

Even with an empty **Possible Errors** list, check the record’s dates, places and relatives if it may have been attached to the wrong person with a similar name. [S5 @2026-11-22] [S9 @2026-11-22]

## Check which tree Tree Insights summarizes

Open the tree you intend to review, then go to the homepage and choose **More Pro Tools** → **Tree insights** → **Explore your insights**. Confirm the tree before using the rankings. Insights uses the last tree you viewed that you own or can edit, so open the next tree before returning to Insights. Use an outlier such as an unusually young marriage age as a lead to check the birth and marriage dates in the underlying profile. [S10 @2026-11-22]

Before drawing conclusions about marriage ages or longevity, review possible date errors in **Tree Checker** for the same tree if the checker is available. [S5 @2026-12-12] If Tree Insights lists someone as unusually old, check the recorded birth date and look for a missing death date. Keep the lifespan unresolved until sources establish both dates. [S16 @2026-12-12]

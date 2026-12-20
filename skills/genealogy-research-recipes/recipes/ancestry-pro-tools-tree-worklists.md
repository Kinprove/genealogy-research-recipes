---
id: "ancestry-pro-tools-tree-worklists"
title: "Build and verify an Ancestry Pro Tools tree worklist"
summary: "Build place or tag worklists, organize census neighbors and sources in Networks, audit Tree Checker flags, and verify Ancestry Pro Tools maps and charts."
kind: "platform"
scope: {"platforms": ["Ancestry"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "ANCESTRY-PRO-TOOLS-TREE-WORKLISTS-01", "text": "Read each Tree Checker flag against the underlying profile and its sources before editing."}]
handoff: ["research-documentation", "evidence-proof-judgment"]
checked: "2026-11-22"
checked_basis: "Read 2026-11-22"
capabilities: {"browse": ["public catalogues, documentation and historical records", "the authorized private Network and linked tree"], "local_script": [], "extensions": [], "data_transfer": ["export", "link", "publish", "third-party-tool"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Ancestry", "order": 360}
---

# Build and verify an Ancestry Pro Tools tree worklist

Use this recipe in an Ancestry tree you can edit, when you need a place or census worklist, a chart for a branch, or a way to triage possible tree errors. Read each Tree Checker flag against the underlying profile and its sources before editing.

## Contents

- Create a locality or census worklist
- Document a census community in Networks
- Generate a branch chart with known scope
- Verify a flagged problem
- Check which tree Tree Insights summarizes

## Create a locality or census worklist

According to the interviewee’s advice, use a locality-filtered list as a starting group for a one-place study, or use a common census tag to bring a set of profiles together. [S1†]

According to the interviewee, review the map’s numbered circles for a birth or marriage in an outlying place. [S1†]

In the intended tree, open **Find in tree** → **List of all people** → **Filters**. For a one-place worklist, select **Any Event** and the locality under **Events & places**. For a narrower search, choose an event such as birth and add a year or range, or use **Family line** to select paternal, maternal or end-of-line profiles. Record the active filters and work through the matches in Ancestry. A place match reflects an event recorded in the tree. [S7 @2026-11-22] [S2 @2026-11-22]

To retrieve a profile by event date alone, choose the event under **Events & places** and use **Exact year** or **Add range**. Leave the location field blank. [S2 @2026-12-12] [S16 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A custom tree tag is saved against the selected profile in that Ancestry tree. Before saving it for anyone who may be living, confirm the tree is unshared, check who can view the profile and answer the [privacy gate](../SKILL.md#privacy-gate). Keep the return point in your local worklist if audience or permission is unresolved. [S6 @2026-12-20]

After clearing the gate where required, open a person's card in an unshared tree and choose **More options** → **Add tag** or **Edit tags**. Apply a standard label such as **Military Service** or a custom label for the census worklist. To retrieve tagged profiles, open **All People** → **Filters**, select the corresponding category under **MyTreeTags** and choose the tag. These tag filters are available without Pro Tools. [S6 @2026-11-22] [S2 @2026-11-22]

To find an existing detached branch again, choose one starting profile in an unshared tree you can edit. After clearing the gate where required, use the tag controls above to create or apply a custom **Floating** tag to that profile. Return through the same tree’s tag filter and open the tagged profile to reach the branch. [S6 @2026-12-20] [S24 @2026-12-20]

In the tree, open **View** → **Tree Mapper**. The map starts with direct ancestors. Set **Map Filters** to the family line, event, time or place you want to investigate. Check the active filters before comparing locations. Each numbered circle counts people with a matching event or fact in that area. Open the circle and check the underlying place entry before using it as a locality lead. [S3 @2026-11-22]

To look for migration across generations, keep the family-line filter fixed and compare mapped events across date ranges. Use changes in location as leads. Open the relevant circles and check the people and dates behind the events before attributing a move to a particular person. [S3 @2026-12-12] [S16 @2026-12-12]

## Document a census community in Networks

Use the relevant census guide to read the original schedule and support each candidate’s identity. Use the [U.S. census workflow](us-census-practical-workflows.md) for U.S. returns, the [England and Wales census guide](uk-census-and-1939-register-interpretation.md) for those returns, and the [Irish census guide](irish-1901-1911-census-returns.md) for the applicable 1901–1911 returns. For other jurisdictions, use their local guide. Check the rules for the jurisdiction and year before carrying a census age or birthplace into the profile. Keep adjacency, household members and documented family relationships as separate observations. Use the Network to group people with a supported reason to follow them.

Use the Ancestry website with an active Pro Tools membership and a tree you own. From the homepage’s Pro Tools shortcuts, open **Networks** if shown, or use **More Pro Tools** to open the Network tool. [S17 @2026-12-20] [S18 @2026-12-20]

If you are returning to an existing Network, use the tree menu on the Networks page to select its linked tree if the Network is not listed. Choose **View network** for the intended group and confirm its linked tree. Stop if you cannot identify the Network or confirm its tree. In **People**, check the roster for the verified neighbor. If already listed, open and verify the linked-tree profile against the census row, then go directly to [Add the census source for a participant](#add-the-census-source-for-a-participant). If absent, use [Add a verified neighbor](#add-a-verified-neighbor). [S18 @2026-12-20] [S19 @2026-12-20]

### Start a new Network

**Privacy gate:** <!-- privacy-gate: link --> The Network creation form asks for a name and optional description, and the saved Network is tied to one tree. Confirm the owning account and intended tree. Clear the name, description and any proposed starting profile association in the [privacy gate](../SKILL.md#privacy-gate) before creating the Network. [S18 @2026-12-20]

From a verified profile in that tree, open the Networks area in the **Relationships** column and choose **Create Network**. Choose an offered type that fits the project and name the group by locality and census year. Open the saved Network, confirm its linked tree and check its roster for the starting person. Ancestry’s help says the tree link cannot be switched, so stop if you cannot establish the target tree before creation. [S18 @2026-12-20]

### Add a verified neighbor

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The linked tree’s person finder asks for a name. Treat the typed name as a disclosure to Ancestry. Use only approved identifying details and answer the [privacy gate](../SKILL.md#privacy-gate) before querying. [S19 @2026-12-20]

Search the linked tree by the verified census name before creating a profile. From **People**, the **Add person** route offers an option to choose someone from the linked tree. Compare the candidate’s dates, place and sources with the census row before selecting them. [S19 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: link --> Selecting and saving an existing linked-tree profile adds that person to the Ancestry Network. Clear the person, Network and audience in the [privacy gate](../SKILL.md#privacy-gate) before saving that link. [S19 @2026-12-20]

For an identified existing profile, save the person to the Network and reopen the roster entry to verify that it opens the intended linked-tree profile. [S19 @2026-12-20]

The account holder alone can view or edit the Network. People and sources stored in its linked tree follow that tree’s visibility settings and invited access. [S19 @2026-12-20] [S20 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: publish --> Creating a new participant stores their details in both the Network and its linked tree. Inspect the linked tree’s audience and answer the [privacy gate](../SKILL.md#privacy-gate) before entering or saving the person. Keep identifying details local if permission is unresolved for anyone who may be living. [S19 @2026-12-20]

For an identified neighbor with no matching profile, choose **Add new person** in the **People** tab’s add-person form. Keep the profile unattached until evidence establishes a family relationship. After saving, check the Network roster and open the person’s profile in the linked tree to verify the identity and relationship fields. The [tree worklist filter](#verify-a-flagged-problem) can help retrieve profiles saved without relationships. [S19 @2026-12-20]

### Add the census source for a participant

Before opening the Network source selector, open the participant’s **Sources** in the linked tree. Confirm that the exact census citation is attached to that profile and identifies the verified row. A participant can appear in the selector because of a different saved source. If the verified citation is already attached to the profile, check the Network’s **Sources** for that participant and the exact census citation. If it is already listed there, open it and use the readback below. If the Network lacks it, continue at the privacy gate immediately before **Add from saved sources**. If the citation is missing, use the initial attachment below when you can verify the row and clear the destination. If that missing citation cannot be verified or authorized, keep it local and stop. [S20 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: link --> Saving the census to a profile attaches the record and may add facts to that profile in Ancestry. Check the selected person, record contents, linked tree and its audience. Answer the [privacy gate](../SKILL.md#privacy-gate) before saving the attachment. [S22 @2026-12-20]

For an initial census attachment, use the index or a saved citation to locate the schedule. In a multi-person entry, select the verified neighbor’s own row before choosing the destination profile. Check every proposed fact, including age, birthplace and any parents, against that row and the profile’s other evidence. Leave unsupported facts and relationships unchecked. If you cannot select the neighbor’s row or inspect the facts before saving, keep the citation local. When the evidence and destination are cleared, use the record’s **Save** control for that profile. Reopen the linked-tree profile and verify the citation and saved facts. [S21 @2026-12-20] [S22 @2026-12-20] [S23 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: link --> The Network adds a source already saved to a participant, and that source in the linked tree follows the tree’s privacy settings. Check the evidence and the linked tree’s audience. Clear the participant and source association in the [privacy gate](../SKILL.md#privacy-gate) before adding the citation. [S20 @2026-12-20]

Under the Network’s **Sources** tab, choose **Add from saved sources**, select the participant, then choose the checked census entry. For either an existing Network citation or a new one, reopen it in the Network and confirm the person, census year and image locator. Verify that the Network remains visible only under the account holder’s access, then check separately who can see the profile and source in the linked tree. Record either audience as unverified if the available view cannot establish it. [S20 @2026-12-20]

If a person is missing from the source selector, verify the linked tree, their Network membership and that profile’s saved sources. If the person appears without the required census, return to that profile and verify the exact citation. The selector draws from the linked tree. A census citation saved only in another tree still needs an independently approved attachment to the verified row in the linked tree before it is eligible. [S20 @2026-12-20]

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

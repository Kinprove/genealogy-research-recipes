---
id: "myheritage-tree-view-scope"
title: "Find MyHeritage relatives and photos hidden by tree views"
summary: "Check collapsed branches, omitted relatives and hidden photos across the four MyHeritage tree views before recording a gap."
kind: "platform"
scope: {"platforms": ["MyHeritage"], "tasks": ["profile thumbnails", "collapsed family branches", "fan chart display"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "MYHERITAGE-TREE-VIEW-SCOPE-01", "text": "Check the profile before recording a missing person or photo."}]
handoff: ["myheritage-online-parent-relationships", "myheritage-tree-event-and-place-audit"]
checked: "2026-12-12"
checked_basis: "read 2026-12-12"
capabilities: {"browse": ["MyHeritage"], "local_script": [], "extensions": [], "data_transfer": ["export"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "MyHeritage", "order": 503}
---

# Find MyHeritage relatives and photos hidden by tree views

Use this on the desktop family site when someone, a relationship or a photo seems to be missing. Check the profile before recording a missing person or photo.

## Check display settings in the mobile tree

Have the researcher carry out these MyHeritage steps manually, as described in the [provider rules](../SKILL.md#how-to-use).

In the MyHeritage mobile tree you’re authorized to view, tap the upper-right **Settings** gear described in the March 2025 app update. Enable **Show icons for confirmed matches** to retain each match-type icon after all matches of that type are confirmed. Enable **Show black ribbons for deceased people** to see who the tree records as deceased. If an add-parent card is missing, enable **Show cards for adding parents** and check the profile before treating the parent link as absent. [S4 @2026-12-20]

Turn on **Use color coding in Family view** to trace direct ancestors by branch. Branch colors are also available in mobile **Pedigree view**. Verify relationships from profiles and their sources. [S4 @2026-12-20]

If a generation or cousin seems missing and the broader display is within the authorized tree scope, tap the number to the left of the **Settings** gear. Select **5+** for the widest documented generation display, or enable **Show cousins of main person** when looking for that person’s cousins. Check the branch again and verify any remaining gap from the profile. [S4 @2026-12-20]

## Expand the family branch

Use **Family view** for aunts, uncles, cousins and other collateral relatives. If the branch symbol is visible, select it to expand that branch before recording a missing profile. [S1 @2026-12-12] [S2 @2026-12-12]

If the connections are hard to follow, use the generation control when offered to narrow the display around the selected person. Open **Settings** and choose vertical cards when that option is available and the chart is too wide. [S1 @2026-12-12]

## Inspect direct ancestors and their profile details

Use **Pedigree view** to trace the direct line. For siblings, spouses outside that line or descendants, go back to **Family view**. When a distant ancestor has no thumbnail in Pedigree view, open the profile and check for the photo there. [S1 @2026-12-12] [S2 @2026-12-12]

In **Fan view**, select an ancestor to see the details panel for close relatives omitted from the chart. Open the ancestor’s profile to check for a photo. When the schematic **Color mode** hides a name or date, switch to the regular display. Hover over the person and use the fan icon, when offered, to make that person the root. [S1 @2026-12-12] [S2 @2026-12-12] [S3 @2026-12-12]

Set the Fan view generation count for the direct line under review. The selector offers four to ten generations. [S1 @2026-12-12]

## Check the full roster

Use **List view** to check whether the tree contains the profile. Sort by a relevant event date or place, or use the last-name filter to screen for duplicate candidates. Verify suspected duplicates from the profile and relationships before drawing a conclusion. [S1 @2026-12-12] [S2 @2026-12-12]

## Save a schematic fan chart

**Privacy gate:** <!-- privacy-gate: export --> The fan chart can carry the root person’s identity, ancestral surnames, branch information and any displayed country flags from MyHeritage to the user’s device. Clear the [privacy gate](../SKILL.md#privacy-gate) before proceeding.

Download the Color mode fan chart with the arrow menu if offered after the privacy gate clears. Record the chosen root and generation range alongside the local copy. [S1 @2026-12-12] [S3 @2026-12-12]

## Sources

[Source bibliography and credits](../sources/myheritage-tree-view-scope.md).

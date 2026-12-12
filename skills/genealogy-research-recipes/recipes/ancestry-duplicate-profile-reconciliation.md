---
id: "ancestry-duplicate-profile-reconciliation"
title: "Reconcile duplicate profiles in an Ancestry tree"
summary: "Confirm that two Ancestry profiles represent the same person, then reconcile their relationships and cited alternate facts through the web merge."
kind: "platform"
scope: {"platforms": ["Ancestry"], "tasks": ["Merge with duplicate", "same-name generations", "alternate names"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "ANCESTRY-DUPLICATE-PROFILE-RECONCILIATION-01", "text": "Require documentary evidence that the two profiles represent the same individual"}]
handoff: ["ancestry-tree-navigation-and-scope", "ancestry-accepted-hint-cleanup"]
checked: "2026-12-11"
checked_basis: "Read 2026-12-11"
capabilities: {"browse": ["Ancestry help and the authorized tree"], "local_script": [], "extensions": [], "data_transfer": ["link"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Ancestry", "order": 371}
---

# Reconcile duplicate profiles in an Ancestry tree

## Prove that the tree has two profiles for one person

Compare the profile numbers in the two browser addresses. A repeated display with one profile number is the same tree entry. Distinct numbers establish two entries. Require documentary evidence that the two profiles represent the same individual [S2 @2026-12-11].

From the available excerpt, the presenter suggests comparing dates already on same-named profiles before choosing a merge target [S1 @2026-12-11]. Use the dates, relatives and supported relationships to check which generation each profile represents. Verify the candidate against the two profiles’ facts in the comparison screen [S2 @2026-12-11].

## Merge the confirmed pair and check the resulting links

**Privacy gate:** <!-- privacy-gate: link --> Identify the living people whose names, facts or family links could become visible in the Ancestry tree. Verify the audience and permission for the change before merging.

After authorization, open **Tools → Merge with duplicate** for the confirmed pair. From the available excerpt, the presenter suggests reopening the tree after the merge to see whether the duplicated child is represented once [S1 @2026-12-11]. Select primary facts by their evidence in the browser comparison. Confirm the pair and the facts before submitting the irreversible merge. After merging, check the retained profile and its parent and child links for omissions or misplaced people [S2 @2026-12-11].

From the available excerpt, the presenter suggests checking the citations attached to an alternate name before deleting it [S1 @2026-12-11]. Preserve an attested alternate. For a redundant entry, check its fact-level attachments and carry relevant citations to the corresponding retained fact before removing it [S3 @2026-12-11].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/ancestry-duplicate-profile-reconciliation.md).

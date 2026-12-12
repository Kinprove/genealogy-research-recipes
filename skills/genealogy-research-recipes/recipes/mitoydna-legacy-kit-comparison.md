---
id: "mitoydna-legacy-kit-comparison"
title: "Recreate a legacy kit and compare Y-STR results in mitoYDNA"
summary: "Use a saved lineage test to recreate a mitoYDNA kit and compare the markers shared with a named reference kit."
kind: "platform"
scope: {"platforms": ["mitoydna"], "tasks": []}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "MITOYDNA-LEGACY-KIT-COMPARISON-01", "text": "A recreated kit represents the original assay."}]
handoff: ["ydna-mtdna-interpretation", "dnapainter-practical-dna-workflows"]
checked: "2026-12-12"
checked_basis: "Rechecked 2026-12-12"
capabilities: {"browse": ["mitoYDNA documentation and authorized kit comparison"], "local_script": [], "extensions": [], "data_transfer": ["link", "third-party-tool", "upload"], "contact": []}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 299}
---

# Recreate a legacy kit and compare Y-STR results in mitoYDNA

Use this for a retained laboratory file or report that belongs to a known tester. A recreated kit represents the original assay.

## Recover the original result

Elder suggests checking for saved results after the Sorenson database closed in 2015. Look for the report or file for the specific tester and verify which lineage test it contains. The old database’s closure establishes an access gap. Keep the comparison unresolved if you cannot recover the values [S1] [S7].

## Create a kit from the saved result

**Privacy gate:** <!-- privacy-gate: upload --> The result file or manually entered marker values, tester or alias, test metadata and any ancestor details go to mitoYDNA and may be visible to other users. Answer the privacy gate before sending any of it.

Inspect the site’s kit classification and verify its law-enforcement matching setting for this kit before proceeding. Check the service’s terms and current visibility in the account. Its terms describe registered-user access and limit what the opt-out can guarantee [S2 @2026-12-12] [S4 @2026-12-12].

Open **Kits** and **Create New Kit** after clearing the gate. Use the actual testing company and test type. Fill the earliest known ancestor from the documented direct paternal line for Y-DNA or the direct maternal line for mtDNA. Leave unsupported details blank. Use a supported original file or select manual entry for a paper result [S1 @2026-12-12] [S2 @2026-12-12] [S3 @2026-12-12].

Before saving manually entered Y-STR values, compare each marker label and allele against the original. The entry fields are sorted by label and the laboratory report can use a different order. Leave untested fields at the documented default and preserve them as untested in the research log. Check the saved kit view against the report before comparing it [S1 @2026-12-12] [S2 @2026-12-12] [S3 @2026-12-12].

## Associate an optional tree

**Privacy gate:** <!-- privacy-gate: link --> An ancestor’s tree URL and its association with the tester’s kit go to mitoYDNA. Check what tree information and identities the link exposes to viewers before you attach it.

Add the tree URL only when the separate link gate covers the association and visibility. Use the **URL to EKA Tree** field for the documented line. The terms describe how a linked tree can reveal a tester’s identity even when a kit uses an alias [S1 @2026-12-12] [S2 @2026-12-12] [S4 @2026-12-12].

## Compare kits and read the reference row

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The compared testers’ kit IDs go into the mitoYDNA comparison tool. Clear the gate for those IDs and their association before submitting them.

Enter authorized kit IDs in **Y-DNA Compare** with the intended reference kit first. Use the same covered marker range for each pair and keep the provider recorded for each kit. mitoYDNA documents conversion for some provider-specific marker conventions. Check the compared markers before interpreting the genetic distance [S1 @2026-12-12] [S3 @2026-12-12] [S5 @2026-12-12] [S6 @2026-12-12].

Read yellow cells as marker differences from the top kit. For multivalue markers, check which value differs. The marker header colors denote panel ranges. Preserve the reference kit, compared range and differing values with the result [S1 @2026-12-12] [S5 @2026-12-12] [S6 @2026-12-12].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/mitoydna-legacy-kit-comparison.md).

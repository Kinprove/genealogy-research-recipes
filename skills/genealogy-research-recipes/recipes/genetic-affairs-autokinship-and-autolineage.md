---
id: "genetic-affairs-autokinship-and-autolineage"
title: "Test a Genetic Affairs AutoKinship tree in AutoLineage"
summary: "Open a FamilyTreeDNA AutoKinship report, rebuild its shared-match cluster in AutoLineage and test the proposed placements against documented relationships."
kind: "platform"
scope: {"platforms":["Genetic Affairs","FamilyTreeDNA"],"tasks":["known relationships","generational offsets"]}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id":"GENETIC-AFFAIRS-AUTOKINSHIP-AND-AUTOLINEAGE-01","text":"Each inferred placement is a research hypothesis."}]
handoff: ["ftdna-practical-dna-workflows","evidence-proof-judgment"]
checked: "2026-12-12"
checked_basis: "Read 2026-12-12"
capabilities: {"browse":["Genetic Affairs documentation"],"local_script":[],"extensions":[],"data_transfer":["third-party-tool","export","link"],"contact":[]}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 294}
---

# Test a Genetic Affairs AutoKinship tree in AutoLineage

Use this when an automated FamilyTreeDNA relationship tree leaves a match unplaced or when a cluster needs to be tested against known relatives or additional trees. Each inferred placement is a research hypothesis.

## Run a focused FamilyTreeDNA analysis

If needed, have the user sign in directly to FamilyTreeDNA to resolve any pending account prompts before starting, as Roberta Estes suggests [S1 @2026-12-12]. If a report is already available, start by inspecting its inputs.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The authorized tester’s kit and eligible matches’ identifiers, shared DNA and attached trees go to Genetic Affairs. The account holder handles any password and verification code in the service’s own wizard. Clear the gate for all affected people before registering the kit or starting the run.

Register the authorized FamilyTreeDNA profile in Genetic Affairs if needed. Under that profile, choose **Start analysis > AutoKinship**. Record the total shared cM range and the largest-segment and minimum cluster-size settings where offered [S1 @2026-12-12] [S2 @2026-12-12] [S3 @2026-12-12].

Start with the top matches in the selected range. For a targeted rerun, use the selection for shared matches of a person or group if offered. Compare which matches each run includes before interpreting a change in the results [S1 @2026-12-12] [S2 @2026-12-12].

Have the account holder follow the current wizard’s sign-in prompts and enter any verification code themselves. Review the selected kit, settings and displayed credit cost before confirming **Perform analysis** [S1 @2026-12-12] [S2 @2026-12-12].

## Open and read the automated report

**Privacy gate:** <!-- privacy-gate: export --> The ZIP contains the selected tester’s and matches’ identifiers, shared DNA and any included tree data. It leaves Genetic Affairs for the approved local research device. Clear the gate before downloading the ZIP.

Download the report ZIP from the completion email or the site’s notifications. Extract the whole archive and open its main HTML locally with the accompanying folders in place. Retry a broken internal link from the extracted copy before treating the component as missing [S1 @2026-12-12] [S2 @2026-12-12].

Open the target cluster in the AutoKinship section. Compare the alternative trees using both tester-to-match and match-to-match shared cM. Check ages and documented relationships before accepting a generation. If a clustered match is missing from a proposed tree, consider incompatible placements and leave the match’s relationship open [S1 @2026-12-12] [S2 @2026-12-12] [S3 @2026-12-12].

## Import matches and recluster

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The selected tester’s and matches’ identifiers and shared-DNA amounts go into Genetic Affairs’ AutoLineage browser workspace. Clear the gate for the files or pasted fields and the device using that workspace before importing.

Create the AutoLineage profile for the person who tested, then register the managed test under that profile. For an extracted FamilyTreeDNA report, import `gephi/nodes.csv` as matches and `gephi/edges.csv` from the same run as shared-match links. For a supported GEDmatch report, use its corresponding Gephi pair. For Ancestry, use supported saved HTML or the Copy-Paste Wizard. Check the imported counts. Read **ICW** as the count of shared matches represented in the import for that row [S1 @2026-12-12] [S2 @2026-12-12] [S4 @2026-12-12].

Recluster with recorded settings for tester-to-match cM, match-to-match cM, weighting and density. Compare cluster membership with the automated report. Estes’s rerun put most of one cluster in a group with a different color and number [S1 @2026-12-12] [S2 @2026-12-12] [S4 @2026-12-12].

Inspect the cM values shared between matches before choosing the cluster to model. Favor clusters with close links for a first reconstruction. When the target is a distant ancestor, keep a weakly connected cluster as a lead and expect less resolution. Check the imported links and thresholds for a white cell before treating it as evidence that the pair shares no DNA [S1 @2026-12-12] [S2 @2026-12-12].

## Link trees and find candidate ancestors

**Privacy gate:** <!-- privacy-gate: third-party-tool, link --> Approved tree files, any names and shared cM in filenames, and any manually entered ancestors go into the AutoLineage browser workspace. Linking a tree there associates its people with the selected tester’s profile or a match’s genetic data. Clear the gate for the people in the files and the affected tester and matches before importing, entering or linking their information.

Import the FamilyTreeDNA tree HTML from the report’s `matches` folder via **Tree Management > Import Trees**. Check the automatic associations in the tree overview. Import a separately researched match tree using the GEDCOM option. Where approved, put the match’s name and shared cM in the working filename to help the wizard propose a match. Confirm the association before linking. Change the wizard’s search criteria or select the match directly if needed [S1 @2026-12-12] [S2 @2026-12-12].

On the tester’s profile, add ancestors in the tree pane or use **Link to Existing Tree** with the approved GEDCOM. Select the tester as root. Then run **Find Common Ancestors** in the profile overview. Adjust the matching strictness and inspect results by ancestor, tree or linked match. Verify each candidate’s identity and descent path before using it as a constraint [S1 @2026-12-12] [S2 @2026-12-12] [S4 @2026-12-12].

## Test the hybrid reconstruction

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Known relationships, proposed generational offsets and verified ancestor links associate named testers and matches with their genetic data in AutoLineage. Clear the gate for the people and fields before entering them in the wizard.

Open the target cluster from the clustering results, then open its **Matches** pane and launch **AutoKinship**. Record the maximum generation separation, trees analyzed per iteration and number of final trees retained [S1 @2026-12-12] [S2 @2026-12-12].

Enter and enable **Include known relationships** for supported tester-to-match or match-to-match relationships. If the exact relationship is open but the generation is supported, use a generational offset. Treat a tentative offset as an assumption and compare with a run without it. Enable **Include MRCA relationships** only for checked common-ancestor paths identified in **Find Common Ancestors** [S1 @2026-12-12] [S2 @2026-12-12].

In the hybrid tree, trace the structure supplied by the common-ancestor paths. Then mark which matches the tool placed from shared DNA. Take each unfamiliar placement to the corresponding descendant line and test the proposed links in records [S1] [S2].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/genetic-affairs-autokinship-and-autolineage.md).

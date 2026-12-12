---
id: "genetic-affairs-autotree-report-reading"
title: "Read a Genetic Affairs AutoTree report for shared-ancestor leads"
summary: "Use AutoTree cluster icons and reconstructed trees to select ancestor hypotheses and trace them back to the DNA matches’ attached trees."
kind: "platform"
scope: {"platforms": ["Genetic Affairs", "FamilyTreeDNA"], "tasks": []}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "GENETIC-AFFAIRS-AUTOTREE-REPORT-READING-01", "text": "Treat each proposed shared ancestor as a hypothesis derived from attached trees."}]
handoff: ["ftdna-practical-dna-workflows", "evidence-proof-judgment"]
checked: "2026-12-11"
checked_basis: "read 2026-12-11"
capabilities: {"browse": ["Genetic Affairs AutoTree documentation"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 295}
---

# Read a Genetic Affairs AutoTree report for shared-ancestor leads

Use this for AutoTree results from a FamilyTreeDNA kit. Treat each proposed shared ancestor as a hypothesis derived from attached trees.

## Set the run’s scope

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The tester’s kit selection and eligible matches’ identifiers, shared DNA and attached tree data go to Genetic Affairs. Clear the gate in `SKILL.md` for the tester and affected matches before starting a run. Keep an existing report local when the transfer cannot be cleared.

Start a FamilyTreeDNA AutoTree analysis for the authorized kit only after clearing the gate. Use the controls for total shared cM, and record the displayed bounds and match selection with the run. Use the bounds to describe which matches could appear in the report [S1 @2026-12-11] [S2 @2026-12-11] [S3 @2026-12-11].

## Read the cluster and its tree leads

Open the supplied AutoCluster HTML report locally. When a cell carries a tree icon, inspect its popup for the two matches compared and the candidate ancestor drawn from tree data. Record the pair with the candidate name before using the reconstructed tree [S1 @2026-12-11] [S2 @2026-12-11].

When the report shows FamilyTreeDNA’s P or M annotations, carry them as the provider’s paternal or maternal Family Matching assignments from phased DNA. Keep a side assignment separate from AutoTree’s candidate common ancestor [S1] [S4].

Use the attached trees to test each proposed ancestor in the reconstruction. Audit possible conflations in the order described in the community example, starting with surname similarity, then given names, then birth and death years. If a branch is blank, check the selected match set and how many matches in it supplied trees [S1] [S2].

Use the candidate surnames, places and connections to pick incomplete match trees to research. Trace each match back through the proposed child line in records before assigning the relationship [S1] [S2].

## Use the report summaries

When a supplied report includes the Excel workbook, look for the match list and shared ancestor tabs. Read the location clusters as groups of matches paired with places associated with a proposed ancestor. Search the workbook locally for a surname or place and retain the match and tree link as a locator for the lead [S1].

If the workbook is absent, use the common ancestors, shared locations and common surnames in the HTML cluster summary to choose candidate branches [S2 @2026-12-11].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/genetic-affairs-autotree-report-reading.md).

---
id: "dna-cluster-surname-candidate-testing"
title: "Test surname leads against DNA match clusters"
summary: "Use saved match-tree surname occurrences and shared-match clusters to compare candidate ancestral couples and identify alternative paths that explain the matches."
kind: "records"
scope: {"platforms": [], "tasks": ["GWorks surname occurrences", "alternative most recent common ancestors"]}
privacy: "none"
gates: []
guardrails: [{"id": "DNA-CLUSTER-SURNAME-CANDIDATE-TESTING-01", "text": "A shared surname in the expected cluster leaves the ancestral couple open."}]
handoff: ["ancestry-dna-match-investigation", "dna-comparison-controls"]
checked: null
checked_basis: null
capabilities: {"browse": [], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "DNA", "group": "DNA reasoning", "order": 203}
---

# Test surname leads against DNA match clusters

Use this with existing surname results and cluster assignments for the same focal kit. Keep the working tables on the user’s device. Record the Gephi filters used to produce the partition. Use the [DNA consent and redaction rules](ai-for-dna-research.md#verification--privacy-discipline) before any transfer.

## Build a surname worklist per candidate

DNAGedcom retired GWorks and lists its replacement surname tools in the Client’s People section. Use GWorks results already on the user’s device as historical inputs. [S3 @2026-12-12]

Start from the known surname. For competing parentage candidates, make separate worklists for the surnames that could distinguish them, including the spouses’ birth surnames. From each existing hit, record the occurrence’s tree, person, birth or death place and date. Use compatible localities and periods to prioritize work, retaining unknown or conflicting values for review. [S1]

In a saved GWorks surname summary, keep the count of files distinct from the count of people with the surname. Several occurrences in one match’s tree can come from the same file. Use the individual occurrences for the comparison. [S1] [S2]

## Match each hit to a cluster and a descent path

Cross-reference the surname results against the existing Gephi node table for the same kit and partition. Where a stable match identifier exists, use it to identify the node. Use the Modularity Class for that partition to prioritize matches for tree review. Keep hits in other clusters and hits with no graph row available for independent follow-up. [S1]

Trace the recorded connection from each match to the person with the surname. Set aside collateral-only occurrences for this particular direct-descent question. For hits on direct lines, document each intervening link and check whether the matches descend from the same people. A shared surname in the expected cluster leaves the ancestral couple open. [S1]

## Compare competing explanations

For each candidate, compare all plausible shared ancestral couples. If the target surname is on a direct line but another documented couple could explain the DNA, keep both paths in the analysis. Carry forward only the paths that distinguish a candidate, and record which matches, links and alternative couples still need evidence. [S1]

If shared cM is high for a documented relationship and pedigree collapse or endogamy is plausible, use only authorized DNA results and pedigrees kept on your device. Trace additional paths to the same ancestral couple and to other shared couples as possible joint contributors. Record each path and flag parent–child links that still need evidence. Keep documented distant paths in the comparison even if the total fits a closer relationship. Verify any proposed closer path independently and require evidence assigning shared segments to a path before crediting it with any of the total. [S4] [S5] [S6]

Use the Shared cM Project 4.0 ranges as reference values in the local comparison. Its statistics make no allowance for pedigree collapse or endogamy. Keep documented paths under consideration whether the total falls inside or outside the range. [S7]

In one reported case, a pair shared 225 cM and had two paths to the same ancestral couple. They were second cousins once removed on one line and second cousins twice removed on the other. [S4]

## Sources

[Source bibliography and credits](../sources/dna-cluster-surname-candidate-testing.md).

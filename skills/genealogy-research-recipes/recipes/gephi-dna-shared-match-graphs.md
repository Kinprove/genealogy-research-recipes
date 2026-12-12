---
id: "gephi-dna-shared-match-graphs"
title: "Compare DNA shared-match networks in Gephi Desktop"
summary: "Use Gephi to test whether shared-match clusters persist when you change the included DNA matches, filters or community detection settings."
kind: "platform"
scope: {"platforms": ["Gephi Desktop"], "tasks": ["shared-match degree and modularity", "filter DNA network by shared cM"]}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "GEPHI-DNA-SHARED-MATCH-GRAPHS-01", "text": "A node with no edges has no recorded connections in this graph."}]
handoff: ["ancestry-dna-match-investigation", "ai-for-dna-research"]
checked: "2026-12-11"
checked_basis: "Read 2026-12-11"
capabilities: {"browse": ["Gephi Desktop documentation"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 296}
---

# Compare DNA shared-match networks in Gephi Desktop

## Define the network before filtering

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The tester’s and matches’ coded identifiers, shared-cM values and shared-match links go into Gephi Desktop on the user’s device. Use coded labels and keep the key and identifiable notes local.

Import the authorized node and edge tables into Gephi Desktop on the user’s device. Use one node per match and the recorded shared-match pairs for edges. Keep each match’s total shared cM with the focal tester in a numeric node column. Write down the focal kit, provider, dates, match range and observed edge coverage. Already gathered local DNAGedcom match and ICW tables can supply the two inputs. [S1 @2026-12-11] [S2 @2026-12-11] [S6 @2026-12-11]

A node with no edges has no recorded connections in this graph. Use Topology → Degree Range to isolate degree zero, then check whether the other matches or connections were outside the gather or the graph’s filters. Degree counts the edges attached to a node in the graph being inspected. [S1 @2026-12-11] [S2 @2026-12-11]

## Compare filtered copies of the same network

Keep the original graph and use the numeric shared-cM Range filter to compare copies or views. Try excluding the closest matches that bridge existing groups. Run a separate comparison with a higher lower cutoff when low-cM nodes make the graph hard to separate. Record the ranges used and which groups survive each change. In an endogamous pedigree, widespread links may keep groups connected across cutoffs. [S1 @2026-12-11] [S3 @2026-12-11] [S5 @2026-12-11]

## Turn communities into a documentary worklist

Run Modularity at the default resolution, then compare any alternative setting against the same node and edge set. Record resolution and resulting membership for each run. Read the score as a property of the graph and its partition. Even a high score leaves the ancestral explanation open. [S1 @2026-12-11] [S2 @2026-12-11] [S4 @2026-12-11]

Sort the node table by Modularity Class and use that class for node colors. Inspect notes for already documented descents. Use several documented paths to assign a tentative ancestral line, and keep bridge matches available for testing other paths. [S1 @2026-12-11] [S2 @2026-12-11] [S5 @2026-12-11]

Scale node size by the numeric shared-cM column when it helps compare the focal tester’s matches. Reduce edge opacity if crossings obscure nodes. Keep the display settings separate from the inclusion rules and community results. [S1 @2026-12-11] [S2 @2026-12-11]

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/gephi-dna-shared-match-graphs.md).

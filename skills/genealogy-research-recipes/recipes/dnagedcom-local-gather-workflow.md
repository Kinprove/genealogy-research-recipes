---
id: "dnagedcom-local-gather-workflow"
title: "Gather and preserve DNA matches in DNAGedcom Client"
summary: "Stage match and shared-match gathers, check provider coverage and keep a recoverable local database for each authorized kit."
kind: "platform"
scope: {"platforms": ["DNAGedcom Client"], "tasks": ["SQLite match database", "ICW gather coverage"]}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "DNAGEDCOM-LOCAL-GATHER-WORKFLOW-01", "text": "Check the active database and kit before each gather."}]
handoff: ["ai-for-dna-research", "ancestry-dna-match-investigation"]
checked: "2026-12-11"
checked_basis: "Read 2026-12-11"
capabilities: {"browse": ["DNAGedcom documentation and provider availability"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 292}
---

# Gather and preserve DNA matches in DNAGedcom Client

## Confirm the database and provider

Check the active database and kit before each gather. In Settings, check the SQLite database path. Use the ellipsis to select the intended existing database or the plus control to create an empty one for a new collection. Check the kit and provider before writing to it. Inspect the database copy with a local SQLite reader when you need to distinguish gathered matches from gathered In-Common-With (ICW) rows. [S1 @2026-12-11] [S2 @2026-12-11] [S6 @2026-12-11]

Check the operator’s service status before gathering. MyHeritage and GEDmatch gathering are listed as unavailable. Previously gathered records can still be analyzed. Track match and ICW coverage separately by provider and kit. An empty ICW table for an ungathered provider leaves the shared-match question open. [S1 @2026-12-11] [S2 @2026-12-11] [S4 @2026-12-11]

## Gather in stages on the user’s device

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The tester’s kit and the matches’ names, identifiers, shared-DNA amounts and any selected shared-match links go from the testing account to DNAGedcom Client on the user’s device. Clear the gate before enabling any additional data types.

Gather matches for the authorized kit before an ICW-only run. Start at 30 cM or higher on a new kit, review the first dataset and widen toward 20 cM or lower only if the question needs it. Label each gather with its kit, provider, date, data types and thresholds. Allow more time as the range widens and record the coverage actually completed. [S1 @2026-12-11] [S3 @2026-12-11] [S5 @2026-12-11]

Schedule successive gathers from the same testing account one kit at a time, as the author advises. For kit comparisons, use the same threshold where the provider allows it and keep each kit’s coverage in its own row. [S1] [S3]

## Refresh and back up the active database

For a primary kit under active research, revisit the gather about monthly. Keep dated backup copies of the active database on the user’s device. After restoring one, confirm the database path and the last completed kit and range before gathering again. [S1] [S2] [S3]

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/dnagedcom-local-gather-workflow.md).

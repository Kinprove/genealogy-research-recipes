---
id: "bochum-mining-workforce-record-recovery"
title: "Recover mining personnel cards in the Bochum Mining Archive"
summary: "Match a historical mining employer to workforce lists or personnel cards at montan.dok, then bound any miss to the surviving records."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "BOCHUM-MINING-WORKFORCE-RECORD-RECOVERY-01", "text": "Establish the employer and dates before interpreting a missing employee entry."}]
handoff: ["german-local-census-registration-recovery"]
checked: null
checked_basis: null
capabilities: {"browse": ["Bochum Mining Archive collection descriptions and project guidance"], "local_script": [], "extensions": [], "data_transfer": ["request"], "contact": []}
router: {"section": "Western Europe", "group": "Germany", "order": 1313}
---

# Recover mining personnel cards in the Bochum Mining Archive

Use this for a historical mining employee whose colliery or mining company is known or suspected. Establish the employer and dates before interpreting a missing employee entry.

## Identify the employer’s records

Look for the colliery or its owning company in the Bergbau-Archiv Bochum at montan.dok. Check whether its described holdings include *Personalkarteien* or *Belegschaftslisten* for the years at issue. For the Ewald mine in Herten, start with the Ewald-Kohle AG collection `montan.dok/BBA 4` [S1 @2026-12-11] [S2 @2026-12-11] [S3 @2026-12-11].

Check the source coverage behind an index hit or miss. The Ewald project started from a selected card group. Record the colliery, years and source set covered before using the index to assess employment [S1] [S2] [S4].

## Verify an employee entry

**Privacy gate:** <!-- privacy-gate: request --> The worker’s name, known birth details and employment clues go to the Bergbau-Archiv Bochum, with any required requester details. Clear the gate in `SKILL.md` if the request names anyone who may be living.

Request a check of the named employer’s staff records after confirming their collection and access scope. Use birth year and place, type of work and dated employment to distinguish people sharing a name. Save the original card or list reference with the matching entry and record any gap in employer coverage [S1] [S2] [S3].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/bochum-mining-workforce-record-recovery.md).

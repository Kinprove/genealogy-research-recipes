---
id: "italian-nominative-census-household-recovery"
title: "Recover an Italian household in nominative census sheets"
summary: "Find named Italian census households by census year and municipal inventory, then distinguish a missing sheet from a missing family."
kind: "records"
scope: {"platforms": [], "tasks": ["fogli di famiglia", "schede di famiglia", "population census schedules"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "ITALIAN-NOMINATIVE-CENSUS-HOUSEHOLD-RECOVERY-01", "text": "A census inventory can contain population summaries and omit the named household sheets."}]
handoff: ["italian-stato-civile-parish-record-recovery"]
checked: null
checked_basis: null
capabilities: {"browse": ["census chronology and municipal archival inventories"], "local_script": [], "extensions": [], "data_transfer": ["request"], "contact": []}
router: {"section": "Western Europe", "group": "Italy", "order": 1473}
---

# Recover an Italian household in nominative census sheets

## Start with an enumeration that took place

For a census of the Kingdom of Italy, start with 1861 or a later enumeration for the municipality as constituted in that year. Skip 1891 and 1941 because the national population census did not take place in those years. For an 1890s household, look at the 1881 and 1901 enumerations and use the civil or parish series to fill the gap. [S1] [S2]

## Find named schedules in the municipal inventory

A census inventory can contain population summaries and omit the named household sheets. Look under *Censimento* in the comune’s historical archive inventory and identify boxes described as *fogli di famiglia* or *schede di famiglia*. Record the census year, the relevant frazione or surname range and the reference. For Signa in 1881, boxes 1141–1144 contain sheets arranged by surname range. Open the range for the household before using a summary or index miss. [S1 @2026-12-12] [S3 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: request --> The request sends the researcher’s contact information and the named household’s historical identifying details to the municipal archive. Keep the request local until the archive’s access rule is known and clear the privacy gate first for anyone who may be living.

Request the identified family sheet using the bundle reference, the census year and only the identifying details the custodian requires. Copy names, recorded ages, relationships and occupations where the form includes them. If a sheet is unavailable, record whether the archive says it is missing, unprocessed or restricted. If the inventory offers only totals, leave the household-level search unresolved. [S1] [S3]

For household lists before national enumeration, use the *stati delle anime* route in [Italian civil and parish registers](italian-stato-civile-parish-record-recovery.md). Confirm the parish, year and coverage of the specific volume.

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/italian-nominative-census-household-recovery.md).

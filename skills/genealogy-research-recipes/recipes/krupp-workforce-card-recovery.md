---
id: "krupp-workforce-card-recovery"
title: "Recover a Krupp employee’s personnel card"
summary: "Search CompGen’s Krupp index, then use the Werkstammrolle at Historisches Archiv Krupp to check identity and employment dates."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "KRUPP-WORKFORCE-CARD-RECOVERY-01", "text": "A missing index entry leaves employment open."}]
handoff: ["german-local-census-registration-recovery"]
checked: null
checked_basis: null
capabilities: {"browse": ["CompGen DES Krupp search", "Historisches Archiv Krupp holdings"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "request"], "contact": []}
router: {"section": "Western Europe", "group": "Germany", "order": 1344}
---

# Recover a Krupp employee’s personnel card

## Search the CompGen index

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The worker’s name and any birth or employment filters go to CompGen’s DES. Clear the privacy gate before entering details about anyone who may be living.

Search CompGen’s Krupp-Werkstammrollen for the historical employee. Use a known birth date, post or department to distinguish candidates. The search form has distinct fields for successive entry and exit dates. Keep each employment interval with its own start and end [S3 @2026-12-11].

## Check the underlying series

**Privacy gate:** <!-- privacy-gate: request --> The worker’s name, likely plant and approximate employment dates go to Historisches Archiv Krupp. Check the archive’s access rule and clear the privacy gate before sending a request about anyone who may be living.

According to the CompGen article, search the cards behind a miss in the entered data [S1† @2026-12-11]. A missing index entry leaves employment open. Request a check of the underlying card series at Historisches Archiv Krupp when the online entry is absent or leaves the identity unresolved. Check which plant or subsidiary employed the person before choosing the series. The foundation describes the index as a transcription of basic data from cards eligible for public release [S2 @2026-12-11], [S4 @2026-12-11].

## Read the personnel card

According to the CompGen article, look for names, birth year and place, work and employment dates [S1†]. Read the card under the employee’s recorded name. Compare the birth details with another record and attach each recorded job or department to the employment interval the card gives [S2], [S3].

Return the plant, identity fields checked, index and card locators, the dated employment intervals, and the reason any identity or coverage question remains open.

## Handoffs

- [German local census registration recovery](german-local-census-registration-recovery.md)

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/krupp-workforce-card-recovery.md).

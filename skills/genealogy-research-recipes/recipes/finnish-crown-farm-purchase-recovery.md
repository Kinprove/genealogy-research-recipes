---
id: "finnish-crown-farm-purchase-recovery"
title: "Trace a Finnish Crown farm’s conversion to hereditary ownership"
summary: "Use Finnish land-register annotations to find a Crown farm’s hereditary purchase in Swedish or Finnish records."
kind: "records"
scope: {"platforms":[],"tasks":["perinnöksiosto","skattehemman","perintökirja"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id":"FINNISH-CROWN-FARM-PURCHASE-RECOVERY-01","text":"An occupant’s name in a land register establishes neither a purchase nor its date."}]
handoff: ["historical-place-name-resolution","tax-roll-observation-workflow","deed-content-relationship-clues"]
checked: null
checked_basis: null
capabilities: {"browse":["public catalogues, reference works and historical records"],"local_script":[],"extensions":[],"data_transfer":["request"],"contact":[]}
router: {"section": "Nordic countries", "group": "Finland: farms, property and trades", "order": 2350}
---

# Trace a Finnish Crown farm’s conversion to hereditary ownership

Use this recipe when a Finnish farm was held from the Crown and you need to identify the transaction that converted it to hereditary ownership. An occupant’s name in a land register establishes neither a purchase nor its date.

## Identify the farm and date the purchase

Identify the farm by historical province, parish, village and farm number. In the supplemented 1875 and 1905 *maakirjat*, check *muistiinpanoja* or *anteckningar* for the purchase date. If those books do not give the date, bracket the change in the *henkikirjat* or browse the province’s lists of issued grants [S1], [S2].

Use the purchase date to pick the granting authority. Under Swedish rule, the Kammarkollegium confirmed the purchase. Under Finnish autonomy, follow the Finnish Senate’s records [S2].

## Follow the Swedish grant or its draft

For a Swedish-period purchase, search by farm and purchase date. Trace the governor’s referral to the third provincial office of the Kammarkollegium in Stockholm [S1], [S4], [S5]. The 1802 fire destroyed many Finland-related purchase papers [S2], [S5]. If the papers are missing, look for the separately filed first provincial office draft (*konsepti*) and identify it as a draft in your notes [S1].

Look up the farm in the Kammarkollegium’s draft card index [S1 @2026-12-12]. At the Finnish National Archives, consult the microfilmed index and record the result as an index entry [S4 @2026-12-12]. Copy any draft reference and the indexed purchase date. If the card gives only a date, carry it forward with the farm identifiers [S6 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: request --> The draft reference or the historical farm identifiers, purchase date and any named historical buyer go to Sweden’s Riksarkivet. The requester’s required contact details also go to the archive. Clear the privacy gate in `SKILL.md` before sharing those details.

Request a copy of the draft from Sweden’s Riksarkivet using the archive’s copy-order service [S1 @2026-12-12], [S4 @2026-12-12], [S7 @2026-12-12]. Give the draft reference if available. Otherwise, give the historical province, parish, village and farm name with the purchase date and the buyer’s name if known [S8 @2026-12-12]. Record which form you actually inspected.

## Follow the Senate grant into the case papers

In the Finnish National Archives’ Senate hereditary-purchase collection, use the province and year in series Ba, the lists of issued grants. For 1809–1859 dossiers, get the general correspondence diary number from the Bc dispatch lists where they cover the date, or look in the registrar’s correspondence diaries or the Finance Department’s diaries. Follow that number to the Senate registrar’s correspondence files. For 1860–1862, use the province and grant date to browse a covering grant-copy volume in series D. From 1863, use the grant number in Ba to find the grant copy in D. For 1860–1928 dossiers, take the case diary number from the end of the grant copy and use the province, year and number to find the unit in series Ea of archive list 417. If the copy or number remains unavailable, record the dossier locator as unresolved [S2 @2026-11-23].

When a newspaper fraud report describes money collected for a service involving a Crown holding, record the reported payment to the intermediary and the service promised. Label any purported Senate application fee as the intermediary’s claim, as reported in Kyläkoski’s newspaper excerpts [S3†]. Leave the filing unresolved until an official record documents it and the hereditary conversion unresolved until you find the grant [S2].

Extract the applicant, farm, payment date, decision and grant date from the documents that state each one. The application, receipt and grant can describe different stages of the same purchase [S2]. Use [place-name resolution](historical-place-name-resolution.md) for a disputed farm, [tax-roll observations](tax-roll-observation-workflow.md) for the occupancy sequence and [deed interpretation](deed-content-relationship-clues.md) for later transfers.

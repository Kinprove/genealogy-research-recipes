---
id: "merida-badajoz-parish-household-lists"
title: "Reconstruct a household from Mérida-Badajoz parish lists"
summary: "Use ecclesiastical padrones, censuses and Easter observance lists to reconstruct Mérida-Badajoz households and interpret age labels and absences."
kind: "records"
scope: {"platforms":[],"tasks":["censo eclesiástico","estadísticas de cumplimientos pascuales","párvulo and adulto by series"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id":"MERIDA-BADAJOZ-PARISH-HOUSEHOLD-LISTS-01","text":"Treat a missing person in an Easter observance list as an unresolved residence question."}]
handoff: ["spanish-civil-parish-record-routing","hispanic-catholic-register-recovery","evidence-proof-judgment"]
checked: null
checked_basis: null
capabilities: {"browse":["record catalogues and original images"],"local_script":[],"extensions":[],"data_transfer":["request"],"contact":[]}
router: {"section": "Western Europe", "group": "Spain, Portugal and Andorra", "order": 1510}
---

# Reconstruct a household from Mérida-Badajoz parish lists

Use this when a household in the historical archdiocese of Mérida-Badajoz needs a dated roster between baptisms, marriages or deaths. Use [Spanish record routing](spanish-civil-parish-record-routing.md) to identify the historical parish and municipal padrón. Use [Hispanic Catholic registers](hispanic-catholic-register-recovery.md) to read the sacramental entries.

## 1. Find household lists by parish and year

At the Archivos Eclesiásticos de Mérida-Badajoz, check the diocesan and parish fonds separately for censuses and *estadísticas de cumplimientos pascuales*. Use the parish and year to identify which list covers the household. The archive study points to diocesan Comp.19.A, caja 9, exp.54 for a worked example of the Easter series and to parish fonds for other examples [S1 @2026-11-22], [S2 @2026-11-22].

For a *padrón parroquial*, start in the diocesan fonds and check the deposited parish fonds separately [S1 @2026-12-11], [S5 @2026-12-11]. Figure 1 of the archive study gives diocesan Comp.19.A, caja 11, exp.5 as a worked example [S1 @2026-12-11].

Use the spans in the published surveys to choose the diocesan series. They describe *registros de censos* from 1880–1969 and *estadísticas de cumplimientos pascuales* from 1696–1957 [S1 @2026-12-11], [S4 @2026-12-11]. Check the individual file for the parish and year you need.

For Easter lists in the parish fonds, use the survey's leads for La Zarza (1906), Llera (1856–1885), Hornachos (1700–1905) and Segura de León (undated) [S1 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: request --> A request for a census or Easter list sends the parish, dates and any named household members to the archive. A padrón request sends the same data. The request can identify living relatives and, for an Easter list, reveal religious observance. Answer the privacy gate in `SKILL.md` before sending it.

If the list is unavailable for inspection, request the household-list file by fonds and reference. Give the parish and year and keep the request at series or file level when names are unnecessary.

## 2. Extract each series separately

Browse a *padrón parroquial* by street. Copy each listed person's name, age and stated relationship in the household [S1].

For a population comparison across parishes, tally the people listed in each *padrón parroquial* by parish and year [S1], [S6]. Before comparing the tallies with one another or with civil census totals, check the dates, the areas covered and who each list counted [S6], [S7].

In a *registro de censos*, browse by street or avenue and start a row per named person. Record the date of the list, street or household grouping, relationship, recorded age band, marital status and occupation as the entry gives them. Assign an occupation to the person it qualifies. When only the parent’s occupation is entered, leave the other occupations unrecorded [S1].

Match the age bands to the series and period before estimating a birth window. The Mérida-Badajoz ecclesiastical census examples distinguish *párvulos* aged 1–7, *infante* aged 8–14 and *adultos* aged 15 or more [S1]. In the study of Alburquerque parish deaths for 1833–1855, *párvulo* runs from birth through age seven and *adulto* begins at eight [S3]. Carry the original label into the worksheet and use a baptism or birth act when the exact age matters.

For each named person in the Easter list, copy the age band, stated relationship and any explicit confession or Communion entry. Treat a missing person in an Easter observance list as an unresolved residence question. Check the list’s stated purpose, year and parish coverage before interpreting who appears there [S1].

## 3. Resolve a household change with another series

If someone drops out between two lists, compare the corresponding municipal padrón and parish burial book, especially during a period of high mortality. Start with the last dated appearance. Keep the loss of a person from the roster open until a named death, a move or other evidence accounts for it [S1], [S3].

To reconstruct the household's circumstances, compare the street, the head’s stated occupation and any named domestic staff across the padrón and census. When a lead points to a child's stay in a *hospicio*, check the institution's admission and discharge registers. Compare the child's name, age and any named parents with the household roster [S1], [S4].

For a lead to Badajoz's Asilo de Nuestra Señora del Rosario, use the admission applications and certificates described for 1909–1921 to look for the parents’ stated financial circumstances [S4 @2026-12-11]. Keep an application and a documented admission as separate events.

Return the fonds and reference for each list, a row per person and date, the literal age and observance labels, any separately documented event and the unresolved gaps.

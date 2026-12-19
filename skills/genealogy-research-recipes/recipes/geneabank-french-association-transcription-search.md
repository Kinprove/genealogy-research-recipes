---
id: "geneabank-french-association-transcription-search"
title: "Find a French civil-register lead through GénéaBank"
summary: "Find which associations submitted GénéaBank transcriptions for a French commune, search the relevant contributions and carry a lead into the civil register."
kind: "platform"
scope: {"platforms": ["GénéaBank"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "GENEABANK-FRENCH-ASSOCIATION-TRANSCRIPTION-SEARCH-01", "text": "If a contribution omits the commune, act type or year, log it as outside that contribution and keep the register search open."}]
handoff: ["french-departmental-record-routing", "french-belgian-civil-act-extraction"]
checked: "2026-12-19"
checked_basis: "Read 2026-12-19"
capabilities: {"browse": ["association directories, transcription inventories and historical registers"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "request"], "contact": []}
router: {"section": "Western Europe", "group": "France, Belgium, the Netherlands and Switzerland", "order": 1392}
---

# Find a French civil-register lead through GénéaBank

Use this route when a French civil act is hard to locate or a citation names an association's transcription. Start with the department, commune, act type and approximate year.

## Find the contributing databases

Use GénéaBank's departmental association directory to identify candidates [S1 @2026-12-19]. In *Liste des communes dépouillées*, find the commune and act type, then read the year bounds and the contributor in the same row [S2 @2026-12-19]. Record the contributing association or code, commune, act type, listed years and inventory reference for each relevant row.

If a contributor offers year-by-year detail, check it for the target year before treating that year as covered. For the Cercle Généalogique d'Ille-et-Vilaine (CGIV35), use the commune or parish detail linked from its search form and select the act type [S3 @2026-12-19], [S4 @2026-12-19]. Treat the first and last years in the GénéaBank list as bounds on the transcriptions [S2 @2026-12-19].

## Search with a participating association account

Use the researcher's authorized, points-bearing account from a participating association. The account gives access to other participating associations' contributions [S1 @2026-12-19], [S5 @2026-12-19].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The entered names and event details go to the service that runs the contributor's search form. Identify that recipient and clear the [privacy gate](../SKILL.md#privacy-gate) before any identifying query. Obtain permission for identifying details about someone who may be living.

Submit the query in the contributor's form using the act type, commune, year range and minimum identifying details needed. Search each relevant contributor's database separately [S5 @2026-12-19]. Keep the database name with the search result.

**Privacy gate:** <!-- privacy-gate: request --> The selected transcription request goes to the service that displays the contributor's results. Confirm the recipient of the request and of any account or points authorization before proceeding. Clear the [privacy gate](../SKILL.md#privacy-gate) before requesting identifying details. Use points only when the researcher has authorised the charge.

Opening a selected transcription can debit the account's points [S5 @2026-12-19]. Use the account's points to open a selected transcription only after confirming the charge. Credit the association whose database supplied the hit and keep the association that issued the account separate in the search log.

## Follow a hit into the register

Take the act date and registering commune or parish from the detailed transcription when given. The CGIV guide distinguishes the registering place from the places of birth or origin that can also appear in a transcription [S6]. Use the place of registration for the register lookup.

Browse the archive's civil or parish register inventory by place of registration, act type and year [S7]. If the lead gives only a year, use the corresponding table when available to narrow it to an act. Match the names and event details in the register and record the archive, register reference, and act number or image locator. Use [French departmental record routing](french-departmental-record-routing.md) to choose the register and [French and Belgian civil-act extraction](french-belgian-civil-act-extraction.md) to read the act.

## Continue after a coverage gap

If a contribution omits the commune, act type or year, log it as outside that contribution and keep the register search open. Check any other contributor's row for the same commune and act type, then pursue the original register independently [S2], [S7].

For Chauvigné (Ille-et-Vilaine), GénéaBank lists marriage transcriptions for 1669–1875 under CGIV35 and for 1899–1918 under the Cercle Généalogique du Pays de Fougères (CGPF35) [S8 @2026-12-19]. For a marriage sought in 1880, record the gap between those listings and look up Chauvigné, marriages, 1880 in the departmental archives' parish and civil register inventory [S7 @2026-12-19].

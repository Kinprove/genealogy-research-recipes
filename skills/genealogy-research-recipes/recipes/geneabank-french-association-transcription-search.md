---
id: "geneabank-french-association-transcription-search"
title: "Find a French civil-register lead through GénéaBank"
summary: "Find which associations submitted GénéaBank transcriptions for a French commune, search the relevant contributions and carry a lead into the civil register."
kind: "platform"
scope: {"platforms": ["GénéaBank"], "tasks": ["Check annual transcription coverage in the CGIV35 detail form.", "Find the departmental register for a gap in transcription coverage."]}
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

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The commune or parish and act type go to CGIV35 for its annual coverage lookup. Clear the [privacy gate](../SKILL.md#privacy-gate) before submitting these fields. For another contributor's form, check the actual recipient and fields before submitting. Use only the fields needed to check coverage.

If a contributor offers year-by-year detail, check it for the target year before treating that year as covered. For the Cercle Généalogique d'Ille-et-Vilaine (CGIV35), use the commune or parish detail linked from its search form and select the act type [S3 @2026-12-19], [S4 @2026-12-19]. Treat the first and last years in the GénéaBank list as bounds on the transcriptions [S2 @2026-12-19].

## Search with a participating association account

A points-bearing account from a participating association gives its holder access to other participating associations' contributions [S1 @2026-12-19], [S5 @2026-12-19].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The entered names and event details go to the service that runs the contributor's search form. Identify that recipient and clear the [privacy gate](../SKILL.md#privacy-gate) before any identifying query. Obtain permission for identifying details about someone who may be living.

Submit the query in the contributor's public form using the act type, commune, year range and minimum identifying details needed. Ask the account holder to submit any query that requires their account. Search each relevant contributor's database separately [S5 @2026-12-19]. Keep the database name with the search result.

**Privacy gate:** <!-- privacy-gate: request --> The selected transcription request goes to the service that displays the contributor's results. Confirm the recipient of the request and of any account or points authorization before proceeding. Clear the [privacy gate](../SKILL.md#privacy-gate) before requesting identifying details. Use points only when the researcher has authorised the charge.

Opening a selected transcription can debit the account's points [S5 @2026-12-19]. Ask the account holder to open the selected transcription themselves after checking the charge, including when they are already signed in. Credit the association whose database supplied the transcription and keep the association that issued the account separate in the search log.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The account holder's username and password go to the service handling the GénéaBank sign-in. Before sign-in, identify the service receiving the credentials and clear the [privacy gate](../SKILL.md#privacy-gate). Keep credentials and session access with the account holder.

If credentials are required, have the researcher sign in directly in the verified service's form. The GénéaBank guide describes a login prompt when opening the selected results after the point cost is displayed [S5 @2026-12-19]. Continue with only the transcription details the researcher chooses to share.

## Follow a hit into the register

Take the act date and registering commune or parish from the detailed transcription when given. The CGIV guide distinguishes the registering place from the places of birth or origin that can also appear in a transcription [S6]. Use the place of registration for the register lookup.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The place of registration, act type and year go to the departmental archive that runs the register inventory. For Chauvigné, the recipient is the Archives départementales d'Ille-et-Vilaine. Clear the [privacy gate](../SKILL.md#privacy-gate) before submitting the inventory lookup with only those fields.

Browse the archive's civil or parish register inventory by place of registration, act type and year [S7]. If the lead gives only a year, use the corresponding table when available to narrow it to an act. Match the names and event details in the register and record the archive, register reference, and act number or image locator. Use [French departmental record routing](french-departmental-record-routing.md) to choose the register and [French and Belgian civil-act extraction](french-belgian-civil-act-extraction.md) to read the act.

## Continue after a coverage gap

If a contribution omits the commune, act type or year, log it as outside that contribution and keep the register search open. Check any other contributor's row for the same commune and act type, then pursue the original register independently [S2], [S7].

For Chauvigné (Ille-et-Vilaine), GénéaBank lists marriage transcriptions for 1669–1875 under CGIV35 and for 1899–1918 under the Cercle Généalogique du Pays de Fougères (CGPF35) [S8 @2026-12-19]. For a marriage sought in 1880, record the gap between those listings. Use the [register lookup and its privacy checkpoint](#follow-a-hit-into-the-register) with Chauvigné, marriages and 1880 [S7 @2026-12-19].

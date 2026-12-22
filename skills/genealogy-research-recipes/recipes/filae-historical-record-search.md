---
id: "filae-historical-record-search"
title: "Find and verify a French historical record in Filae"
summary: "Choose the Filae collection that covers a French event, narrow by relatives and carry the result to the underlying record."
kind: "platform"
scope: {"platforms": ["Filae"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "FILAE-HISTORICAL-RECORD-SEARCH-01", "text": "Check the collection’s place and year before interpreting a Filae miss."}]
handoff: ["french-departmental-record-routing", "french-belgian-civil-act-extraction", "french-succession-and-absence-tables"]
checked: "2026-11-22"
checked_basis: "read 2026-11-22"
capabilities: {"browse": ["Filae search forms, source descriptions and historical images"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Western Europe", "group": "France, Belgium, the Netherlands and Switzerland", "order": 1365}
---

# Find and verify a French historical record in Filae

Use this recipe to recover a specific French birth, marriage, death, census or other historical entry when Filae's broad person search yields several candidates or no useful record. Check the collection’s place and year before interpreting a Filae miss.

## Choose a source before narrowing the name

According to the presenter, start with Search for a Source when you know the type of event [S1† @2026-11-22]. Use Filae’s source list to check the collection scope and choose the likely series before submitting a name [S2 @2026-11-22].

If the departmental portal yields no name entry for a digitized civil register, check whether its search covers people’s names or only locates registers by commune, record type and year [S8 @2026-12-11] [S9 @2026-12-11]. In Filae’s *État civil et archives historiques* inventory, select the département and commune to check for a separate name index, then confirm that the collection covers the event type and year [S10 @2026-12-11] [S11 @2026-12-11]. If Filae has no usable index for the event, browse the departmental register by commune, record type and year [S9 @2026-12-11].

For a birth, marriage or death around the change to civil registration, check both the eighteenth-century parish collections and the civil-registration collections beginning in 1792. For a census, check the commune and the year, including the indexed 1872 and 1906 collections where applicable. [S3 @2026-11-22] [S4 @2026-11-22]

For an early baptism, marriage or burial that Filae’s digitized parish collections miss, check its *relevés associatifs* for coverage of the parish, event type and year [S15 @2026-12-11] [S16 @2026-12-11]. In the source filter, leave *Résultats avec images uniquement* off so transcriptions without scans can surface [S14 @2026-12-11] [S17 @2026-12-11]. For Vienne, look for contributions from the Cercle Généalogique Poitevin [S18 @2026-12-11]. For Deux-Sèvres, look for the Cercle généalogique des Deux-Sèvres [S19 @2026-12-11]. Use the transcription’s event date and place to find the parish register entry and verify the reading there [S20 @2026-12-11].

When Filae returns no baptism for the expected parish and date, open the departmental baptism register and read the images around that date in sequence [S21] [S22] [S23]. If an entry begins at the foot of a page, check the next image for its continuation [S21].

For a military or service clue, check the specific conscription, prisoner-of-war or decoration collection. For a civil pension or naturalization lead, look for the relevant entry in the Bulletin des lois holdings. Record the series searched before reading a miss. [S3 @2026-11-22] [S4 @2026-11-22]

For a marriage contract or will in Lasalle, Le Vigan, Ganges or Lodève, check Filae’s *Notarial Acts of Bas-Languedoc (1300–1790)* under *Civil records → Notarial Acts* [S31 @2026-12-12] [S32 @2026-12-12] [S33 @2026-12-12]. Check which notarial holdings cover the town and year before interpreting a miss. Use the notary, act date and archival reference from an index hit to locate the original minute through [departmental record routing](french-departmental-record-routing.md#8-find-property-transfers-and-notarial-minutes) [S33 @2026-12-12].

For a departure lead, check Embarquements, Passeports, Passagers for a collection matching the port and year. Bordeaux passports and passenger lists are listed separately. Check naturalizations under their own series when the clue is acquisition of citizenship. [S2 @2026-11-22] [S4 @2026-11-22]

For a birth less than 120 years ago, check Filae’s stated birth-indexing boundary before treating an empty result as evidence. Check a death collection against its own coverage and use [departmental record routing](french-departmental-record-routing.md) to identify the correct register keeper. [S6 @2026-11-22]

## Run a person search and test the role

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Target and relative names and any date or place filters go to Filae. Complete the gate in `SKILL.md` first if the query could identify a living person.

Run a Filae person search with the target’s name and approximate place and year. If several matches remain, add one known spouse or parent and rerun. If that removes the expected hit, retry without the relative filter and inspect the indexed names and roles. Use the source filter to distinguish a civil act or census from a tree lead. [S3 @2026-11-22] [S5 @2026-11-22]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify Filae’s return scope for the surname-only query, including the active collections and the records that can name the couple in secondary roles. Clear both exact surnames and any other identifying terms or filters for submission to Filae. Also obtain explicit permission from anyone living or possibly living whom the query identifies. Keep the query local if scope, access or permissions remain unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before each variant, verify Filae’s revised return scope and clear both exact surnames, the added given name or place and all other identifying terms and filters for submission to Filae. Also obtain explicit permission from anyone living or possibly living whom that variant identifies. Keep an uncleared or unverified variant local. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the return scope of the filtered query. Before applying the filter, clear the exact couple names, any given name, date or place, and every other identifying term sent with the event filter to Filae. Also obtain explicit permission from anyone living or possibly living whom the revised query identifies. Keep the filtering plan local if scope, access or permissions remain unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

For a couple search, submit one Filae query with both surnames and the given names blank. If the results are too broad, rerun with one given name or a place. Sort the results by date. Leave *Sujet principal uniquement* off to include children’s acts that name the couple as parents. To focus on the couple’s own acts, select *Sujet principal uniquement* in the event filter and click *Appliquer ma sélection*. Check the couple’s roles in each original act before assigning the event to them. [S34 @2026-12-20]

When looking for the target’s own baptism, turn on *Sujet principal uniquement* in the event filter to exclude hits where the target is indexed only as a parent [S14 @2026-12-11].

Before tallying baptism candidates, confirm that each hit names the target as the baptized child and count rows for the same register entry only once [S24].

To test a proposed marriage, search Filae with the proposed spouse as the main person, try each plausible form of that spouse’s given name in turn, and leave the relative filter blank [S12 @2026-12-11] [S13 @2026-12-11]. Filter for marriages in the estimated date range and widen the place filter from the starting commune to a 20 km or 200 km radius as the evidence warrants [S13 @2026-12-11] [S14 @2026-12-11]. Inspect the spouse named in each marriage hit for the target surname and close variants [S12 @2026-12-11] [S13 @2026-12-11].

If the husband’s surname and its variants leave the couple unidentified, search Filae under the wife’s own surname [S15 @2026-12-11]. In the event filter, leave *Sujet principal uniquement* off to find births and baptisms that cite her as the mother [S14 @2026-12-11] [S17 @2026-12-11]. Take the father’s indexed spellings and the children’s event parishes as leads for the next register search [S15 @2026-12-11] [S17 @2026-12-11].

In the surname field, use `?` for one uncertain character and `*` for several. Keep the exact form as a separate run so the wildcard does not obscure which spelling produced a hit. [S7 @2026-11-22]

If the place is uncertain, inspect the map distribution and compare candidate places with the written event place in each result. Keep event and residence separate when the same indexed source shows both. [S4 @2026-11-22] [S5 @2026-11-22]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before removing the locality restriction, verify the broader geographic return scope and the collections the query can search. Clear the exact target and relative names, date and event filters, and all other identifying terms that will go to Filae. Also obtain explicit permission from anyone living or possibly living whom the query identifies. Keep the search local if the destination, return scope, access or permissions remain unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

If the commune is unknown or a place-filtered search misses a family that may have moved, check the active source filters and collection coverage. Rerun the Filae person search with the place field blank. Compare the map with the written event places in the hits. A miss can still reflect spelling differences, gaps in the archives, or records awaiting digitization or indexing. [S35 @2026-12-20] [S34 @2026-12-20]

Report a Filae same-name tally as hits for the query and record its date range [S27 @2026-12-12]. Use the *Sources* and *Carte* views to identify the collections and places represented in the results [S28 @2026-12-12]. Check for gaps in the collections’ geographic and date coverage before comparing regional totals [S10 @2026-12-12]. Leave historical name frequency unresolved when the tally is the only evidence.

If Paris is in scope before 1860, account for the original parish and civil registers lost in the May 1871 fires [S29 @2026-12-12]. Check whether the search included Filae’s index of the partially reconstructed Paris acts, most of which date to the nineteenth century [S29 @2026-12-12] [S30 @2026-12-12]. Keep Paris in scope even when the tally has no Paris hits.

Filae lets you search and see some results without Premium, with full result access reserved for subscribers [S26 @2026-12-12]. If the subscription requirement blocks further inspection and you see no match for the surname, log the spelling, the access limit and “no match in the results inspected” [S25 @2026-12-12] [S26 @2026-12-12]. Leave open whether the surname appears elsewhere in the index.

## Carry the result to the cited record

Copy Filae’s source label, person’s role, commune, event date and reference. Open the linked image when available. If the result stops at an abstract or a member tree, use the commune, series and date to locate the record through [departmental routing](french-departmental-record-routing.md). Use [civil-act extraction](french-belgian-civil-act-extraction.md) to read the act. [S3 @2026-11-22] [S5 @2026-11-22] [S6 @2026-11-22]

## Sources

[Source bibliography and credits](../sources/filae-historical-record-search.md).

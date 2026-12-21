---
id: "canadian-second-world-war-casualty-recovery"
title: "Recover a Canadian Second World War casualty’s service file"
summary: "Find a Canadian Second World War casualty’s service file and read dated rank and unit movements."
kind: "records"
scope: {"platforms": ["Veterans Affairs Canada", "Library and Archives Canada", "Commonwealth War Graves Commission"], "tasks": ["locate a memorial-book page by death date", "interpret strength entries"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "CANADIAN-SECOND-WORLD-WAR-CASUALTY-RECOVERY-01", "text": "Treat the memorial entry as a lead to the service file."}]
handoff: ["canadian-provincial-record-routing", "burial-evidence-packet"]
checked: "2026-12-19"
checked_basis: "read 2026-12-19"
capabilities: {"browse": ["memorial pages, casualty profiles and service-file images"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "export"], "contact": []}
router: {"section": "Canada, Latin America, the Caribbean, Asia, Africa and Oceania", "group": "Canada", "order": 3415}
---

# Recover a Canadian Second World War casualty’s service file

Treat the memorial entry as a lead to the service file. Use the deceased person’s own identifiers in the public searches.

## Find the memorial entry

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Veterans Affairs Canada receives the memorial search name and book filter. Clear the [privacy gate](../SKILL.md#privacy-gate) before submitting identifying terms. Use only the casualty’s published identifiers.

In [Search the Books of Remembrance](https://veterans.gc.ca/en/remembrance/memorials/books-remembrance/search-books-remembrance), search with the deceased person’s name and **Second World War** under **Book Name**. If the book is uncertain, repeat without that filter. Open **Page** in the result to see the book image. Use the separate **Canadian Virtual War Memorial** link to read the casualty profile [S1 @2026-12-19] [S5 @2026-12-19].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Veterans Affairs Canada receives the death date and any name or service filters entered in the memorial profile search. Clear the [privacy gate](../SKILL.md#privacy-gate) before submitting identifying terms. Use only the casualty’s published identifiers.

If the death date is known but the name is incomplete, use **Date of death** in the [Canadian Virtual War Memorial’s advanced search](https://veterans.gc.ca/en/remembrance/memorials/canadian-virtual-war-memorial). The field accepts a full date in `YYYY-MM-DD` format. Compare the candidates’ names, dates and service details, then carry the matching profile’s book and page back to the Books of Remembrance [S4 @2026-12-19] [S5 @2026-12-19].

View the book page in the browser and zoom there to read the entry. **Download High-Res Copy** links to the full-page JPEG. Use it for viewing if the browser can open the image in a tab. Record the book title, page number from the heading, page URL and wording from the image. Keep the site’s names table as a separate index transcription. For example, the URL ending in `/page/3561` opens page 133 of *Second World War* [S2 @2026-12-20].

**Privacy gate:** <!-- privacy-gate: export --> A saved memorial image includes other entries on the page. Complete the full [privacy gate](../SKILL.md#privacy-gate) for the page and its storage destination before saving. Keep the image on the user’s own device outside shared or synced folders. Delete the copy when the research question is answered unless the user asks to keep it.

If you need to save the memorial page image, use **Download High-Res Copy** only after clearing the checkpoint above.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Commonwealth War Graves Commission receives the name or service number and any service and commemoration filters entered. Clear the [privacy gate](../SKILL.md#privacy-gate) before submitting identifying terms. Use only the casualty’s published identifiers.

For a grave or memorial lead, search [CWGC Find War Dead](https://admin.cwgc.org/find-records/find-war-dead/) with **Second World War** and the known name or service number. Use **Served with (country)** to narrow the force. **Country (commemorated in)** and **Cemetery or Memorial** filter commemoration. Record the grave or memorial separately from the place of death and use the [burial evidence packet](burial-evidence-packet.md) to check the location [S3 @2026-12-19].

## Find the War Dead service file

Identify the serving force before choosing a service-file custodian. The LAC guide points Canadians who served in the British forces to the British service-file route, including those who joined the RAF directly or transferred to it from the RCAF [S6 @2026-12-19]. For a file held by LAC, check the War Dead eligibility criteria, including the service-related injury requirement in 1946 and 1947 [S6 @2026-12-19]. For a LAC-held file whose evidence places it outside the public collection, use the [LAC ATIP assistant](https://aiprp-atip.bac-lac.gc.ca/eng/Home/Wizard) to identify the request type [S7 @2026-12-19]. Follow the privacy checkpoint in [Canadian provincial record routing](canadian-provincial-record-routing.md#3-route-a-military-personnel-file-by-war-and-access-category) before sending any identifying details or supporting documents.

Open *Second World War Service Files – War Dead, 1939 to 1947* from [Library and Archives Canada’s personnel guide](https://www.canada.ca/en/library-archives/collection/research-help/military-history/second-world-war/personnel-records-second-world-war.html). It covers casualties killed in action or who died while serving from an accident, illness or injury. For a death in 1946 or 1947, the guide also includes deaths from injuries related to service. Keep that cause requirement when using the later years [S6 @2026-12-19].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Library and Archives Canada receives the search name and any service number or branch entered in Collection Search. Clear the [privacy gate](../SKILL.md#privacy-gate) before submitting identifying terms. Use only the casualty’s published identifiers.

Check the death date and known service circumstances against the War Dead criteria before searching. A death outside 1939–1947 is outside the collection. Search cases that meet the criteria. For a death in 1946 or 1947, search provisionally only when the link between the death and a service-related injury is the remaining eligibility question. A provisional search miss leaves eligibility unresolved. Confirm the service-related cause before reporting an eligible later death. Use the restricted-file route only when independent evidence places the file outside the public collection. Start the War Dead search with the deceased person’s name. Narrow the results with **Branch** when known. In **Service number**, omit the separator after the letter prefix, as in `R88087`. For a Canadian Army officer in this collection, search by name and compare rank because the Army identified officers of this period by name and rank [S6 @2026-12-19].

Carry the selected memorial profile and any CWGC reference into the service-file comparison. Match the available identifiers, service branch, unit and death date against the file. Keep conflicting candidates separate. Attribute the chronology only after the combined evidence identifies the same person. Record the Collection Search item ID or URL, the archival reference and volume. Read the genealogy package as a selection of service documents. Check any second attachment for more pages and establish whether it supplies the full file. Separate a selected or partial file from an inspected full file in the research log [S6 @2026-12-19].

## Read rank and unit movements

Start with the Air Force, Navy or Army table for the record’s branch in the [Second World War information package](https://www.canada.ca/en/library-archives/collection/research-help/military-history/lest-we-forget/supporting-documents/sww.html). Check unresolved terms against [Military abbreviations used in service files](https://www.canada.ca/en/library-archives/collection/research-help/military-history/military-abbreviations.html). Before using the LAC guide to reading a casualty form, check the form and war. That guide describes First World War Canadian Expeditionary Force records [S8 @2026-12-19] [S9 @2026-12-19] [S10 @2026-12-19].

Keep an abbreviated or apparently clipped memorial rank as displayed. On a Canadian Army *Statement of the Service*, read **Rank Shown** on the relevant dated row. On *Service and Casualty Form*, Part II, read rank in column (f) at the event date in column (e). Preserve acting or temporary qualifiers. The RCAF table expands `LAC` to Leading Aircraftman. Hogan’s Army Part II records `A/Capt` on 1 April 1943 and reversion to lieutenant on 6 September [S8] [S11] [S12]. Seek a separate commission or appointment entry to establish the date of his first commission.

In a Canadian wartime personnel movement entry, read `TOS` or `T.O.S.` as taken on strength and `SOS` or `S.O.S.` as struck off strength when the context supports those expansions. Use the named unit and the action to read the entry as joining or leaving its strength. Compare the old unit’s SOS with the receiving unit’s TOS and keep each event’s date. Hogan’s Part II records SOS to 5 DD on 6 September 1943 and TOS there from AITC A-13 on 7 September [S9] [S11] [S12].

Build the chronology from **Effective Date** on the *Statement of the Service* or the event date in column (e) of the Army *Service and Casualty Form*, Part II. Keep **Report** and authority dates separate when present. Hogan’s posting to the Royal 22nd Regiment on completion of a course was effective 4 June 1942, reported 22 July, with the authority dated 23 July [S11] [S12].

When an SOS has no matching TOS in the pages examined, record the evidenced event and leave the receiving unit or its TOS date open as applicable. An SOS can also reflect an injury or death. Hogan’s SOS to 1 Transit Camp on 7 September 1943 is followed by an attachment on 8 September, which leaves his TOS date there open. In a separate sequence, distinguish Canadian Army overseas strength on 14 September, disembarkation in the U.K. on 19 September and 1 CGRU strength on 20 September [S9] [S12].

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1032dead0161990dfe4d9f177f2296873efda44e/skills/genealogy-research-recipes/sources/canadian-second-world-war-casualty-recovery.md).

---
id: "famgen-cross-portal-person-search"
title: "Compare historical person searches across portals with FamGEN"
summary: "Run the same deceased-person query through selected FamGEN portal buttons and compare the resulting collections and filters."
kind: "platform"
scope: {"platforms": ["FamGEN"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "FAMGEN-CROSS-PORTAL-PERSON-SEARCH-01", "text": "Compare the queries that the individual portals actually executed."}]
handoff: ["compgen-genealogienetz-source-search", "familysearch-practical-record-workflows"]
checked: "2026-12-19"
checked_basis: "Read on 2026-12-19"
capabilities: {"browse": ["historical finding aids and records"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 645}
---

# Compare historical person searches across portals with FamGEN

## Search selected historical collections

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The selected portal receives supported search fields in its URL. FamGEN also keeps recent surname, given-name and general-place combinations in its **Protokoll** in the browser profile [S2 @2026-12-19]. Use only publicly available historical details about a deceased person. Check who can open the browser profile before entering terms. Before each portal search, verify which fields the action will send and who will receive them. Keep the query in your local research log if either is unclear. Treat filters shown after the redirect as evidence about the destination's search scope only [S3 @2026-12-19]. Complete the [privacy gate](../SKILL.md#privacy-gate) before sending the query.

Enter the deceased person's name once in [Personensuche](https://famgen.eu/pers_ge.html). Add a publicly documented place or relevant event year. Choose one portal and the relevant historical collection option. Review the results in the destination tab or window, then return to the same form and repeat the privacy check before sending the query to the next portal [S1 @2026-12-19] [S2 @2026-12-19].

Choose the relevant CompGen resource from **GEDBAS**, **Verlustlisten** (casualty lists) or **Grabsteine** (gravestones) [S1 @2026-12-19] [S2 @2026-12-19]. Check index and tree leads against the underlying records [S2 @2026-12-19].

## Check what each portal searched

Compare the queries that the individual portals actually executed. FamGEN passes fields supported by each destination, including **exakt** only where supported [S2 @2026-12-19]. In each destination, record the displayed name, place, event year or range, collection and active filters. At FamilySearch, check the **Search** panel and the filters above the historical-record results [S3 @2026-12-19]. If a redirect stops before the results or the destination hides a setting, record that part of the scope as unknown. Limit any negative finding to the verified search scope [S2 @2026-12-19].

## Restore a search from Favorites

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Restore only publicly available historical details in an authorized browser profile. Check the fields and recipient for each renewed portal query before adding event details or selecting a different portal. Keep the query local while the destination or fields remain unclear.

For a recurring deceased-person search, use **Zu Favoriten** only if you know who can open that browser profile. On a shared desktop, consider who can switch profiles in Chrome [S4 @2026-12-19]. Keep the recurring query in your local research log if access is unclear. **Übernehmen** restores the surname, given name and general place saved in the selected favorite. Re-enter any event place or year still needed before the next portal search [S1 @2026-12-19] [S2 @2026-12-19].

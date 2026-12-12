---
id: "finland-astia-creator-and-material-search"
title: "Find Finnish archival material in Astia by creator and record type"
summary: "Find a Finnish National Archives holding by separating the record creator from the material description and checking the resulting archive hierarchy."
kind: "platform"
scope: {"platforms": ["Astia"], "tasks": []}
privacy: "none"
gates: []
guardrails: [{"id": "FINLAND-ASTIA-CREATOR-AND-MATERIAL-SEARCH-01", "text": "After a material-search miss, search for the creator separately."}]
handoff: ["scandinavian-parish-record-recovery", "tax-roll-observation-workflow", "archival-image-coverage-verification"]
checked: "2026-11-22"
checked_basis: "Read 2026-11-22"
capabilities: {"browse": ["public catalogues and historical record images"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Nordic countries", "group": "Finland: archives, parishes and population", "order": 2037}
---

# Find Finnish archival material in Astia by creator and record type

Open this recipe when a Finnish record citation names a creator and document type, but an Astia search fails to find the holding. For parish or tax records already identified by locality, start with [parish registers](scandinavian-parish-record-recovery.md) or [annual tax rolls](tax-roll-observation-workflow.md).

## Separate creator from material

Search Astia for the document or series term. Once the creator is identified, try narrowing the material results by creator and date [S14 @2026-12-12]. After a material-search miss, search for the creator separately. Run the institution’s name by itself in the shared search box and open **Toimijat** (Creators) in the results [S13 @2026-12-12] [S4 @2026-12-12].

If the expected institution is missing from the material results’ creator filter, run a new search with a distinctive stem of its name followed by `*` and check **Toimijat** [S13 @2026-12-12] [S4 @2026-12-12] [S14 @2026-12-12]. For the Finnish Meteorological Institute lookup described by Kyläkoski, try `Ilmatiet*` [S1 @2026-12-12].

If a variant of the document or series term misses in Astia’s material search, keep the holding unresolved and retry with the exact spelling from the public catalogue description [S7 @2026-12-11] [S2 @2026-12-11].

For a direct search, use the catalogue title of the series or unit you want [S8 @2026-12-11] [S2 @2026-12-11]. If a query combining a collection name and a locality misses, keep the unit unresolved. Search by collection name alone, open its card and check the unit descriptions in the relevant series for the locality [S8 @2026-12-11] [S9 @2026-12-11].

Open each plausible same-name actor card and inspect the linked material, including results farther down the list. Match the record group by creator, title and dates before following the hierarchy to series and unit [S4 @2026-11-22].

If the creator card’s related materials don’t show the unit, keep it unresolved and open the linked archive card [S10 @2026-12-12]. In *Puunäkymä* (Tree view), expand the relevant series and subseries to look for the unit [S11 @2026-12-12] [S12 @2026-12-12].

In Kaisa Kyläkoski’s January 2023 lookup, two cards headed *Ilmatieteen laitos* led to maps, while *Ilmatieteen laitos (1918)* led to the target archive. Recheck the linked material in your own Astia session [S1].

According to the author’s Turku example, compare the exact chapter name with every plausible result [S5†].

Use the official *Turun tuomiokapituli* guide to cross-check the fonds title and follow its Astia link [S6 @2026-11-22].

## Bring a catalogue lead back to Astia

When the combined search misses, search Finna or the web for the institution plus its archive name. Use the host archive, fonds title and dates from the result to resume the Astia search. For the Finnish Meteorological Institute case, match Finna’s *Ilmatieteen laitoksen arkisto (1880–1938)* to the target title and years in Astia [S1 @2026-11-22], [S3 @2026-11-22].

If the online hierarchy lacks the cited record series, check for a separately described archival catalogue and keep the target unresolved until its coverage has been checked [S1], [S4].

## Return packet

Return both queries, the candidate creator cards, the fonds and series locators, and which units or images you actually inspected. Record any separate catalogue to check and its stated scope.

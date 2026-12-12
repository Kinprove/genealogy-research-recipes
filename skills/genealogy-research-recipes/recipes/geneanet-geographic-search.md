---
id: "geneanet-geographic-search"
title: "Search Geneanet by commune, radius or department"
summary: "Choose Geneanet’s geographic filters for a French ancestor and interpret what area an empty search covers."
kind: "platform"
scope: {"platforms": ["Geneanet"], "tasks": ["Recherche à proximité", "Ajouter un autre lieu"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "GENEANET-GEOGRAPHIC-SEARCH-01", "text": "A department-only miss leaves nearby communes across the boundary unsearched."}]
handoff: []
checked: "2026-12-11"
checked_basis: "Read 2026-12-11"
capabilities: {"browse": ["Geneanet search and help"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 665}
---

# Search Geneanet by commune, radius or department

Use this when the commune is uncertain, several places are plausible, or the only search so far stopped at a French department boundary.

## Choose the geographic filter

In **Rechercher > Toutes les données**, open the three-bar menu beside the commune for Premium proximity search. Choose 5, 10, 15, 30, 100 or 200 km. Start with a radius supported by the locality evidence and widen it when the area is uncertain, up to 100 or 200 km [S1 @2026-12-11] [S2 @2026-12-11].

A department-only miss leaves nearby communes across the boundary unsearched. When the evidence places the family near that boundary, centre a proximity search on a commune near the suspected locality [S1].

Use **Département** for a whole department. Where several places are plausible, choose **Ajouter un autre lieu** below the geographic fields and enter up to five places. To approximate a region, use up to five department-only entries. A French region entered in a tree is descriptive and does not filter the search [S1 @2026-12-11] [S2 @2026-12-11].

## Check the default radius and run the search

For a recurring Premium search, open the gear in **Vos critères**, set the proximity radius in search preferences, and confirm at the bottom of the page. Check the effective radius before treating a run as a commune-only search [S1 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The subject’s name, associated localities and any other identifying search terms go to Geneanet. Clear the gate in `SKILL.md` before submitting details about anyone who may be living. Keep the query local until then.

Submit the geographic search with the approved terms. Record the selected communes or departments, the effective radius and which search produced each lead or miss.

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/geneanet-geographic-search.md).

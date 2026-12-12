---
id: "notable-people-map-and-dataset-lookup"
title: "Trace a historical biographical lead beyond a notable-people map"
summary: "Use a notable-person map to find a locality lead, then check the multilingual dataset and the sources behind an individual identification."
kind: "platform"
scope: {"platforms": ["Notable people globe", "A People Map of the US"], "tasks": ["Wikipedia biography coverage", "Wikidata notability rank", "birthplace map miss"]}
privacy: "none"
gates: []
guardrails: [{"id": "NOTABLE-PEOPLE-MAP-AND-DATASET-LOOKUP-01", "text": "A map miss leaves the dataset search open."}]
handoff: ["evidence-proof-judgment"]
checked: "2026-12-12"
checked_basis: "read 2026-12-12"
capabilities: {"browse": ["public notable-person maps and published dataset documentation"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 673}
---

# Trace a historical biographical lead beyond a notable-people map

Use this when a deceased person may have a published biography and a locality or occupational clue is your starting point.

## Read the map’s selection rule

Use Topi Tjukanov’s **Notable people** globe for a birthplace lead. Start with **All**. Narrow the view with **Culture**, **Discovery & Science**, **Leadership** or **Sports & Games** when the occupation is known. The map’s stated rule shows a single person at each unique geographic location based on the highest notability rank. A map miss leaves the dataset search open. [S1 @2026-12-12] [S2 @2026-12-12]

For a U.S. locality, **A People Map of the US** is a separate lead. Its associations come from English Wikipedia locality lists and its top names are chosen by page traffic. Read the underlying biography to establish whether the association is birth, residence or another connection. [S1 @2026-12-12] [S4 @2026-12-12]

## Search the multilingual dataset

After a map or English Wikipedia miss, use the cross-verified release named in Laouenan and coauthors’ **Data Records**. Check the German-language Wikipedia entry when it fits the person. Compare the candidate’s name, field of work, dates and places, and use the database’s Wikipedia and Wikidata origins to find documentary references. Compare birth and death dates with the form in which the data reports them, including estimates. Read citizenship as the dataset’s coded affiliation and verify the historical jurisdiction separately. [S1] [S3]

Read *ranking_visib_5criteria* as visibility and documentation: language editions, completeness of selected fields, article length, page views and external links. Use the underlying biographical fields for namesake comparison. [S1] [S3]

Keep birth and death locations as separately sourced endpoints if plotting a life. The paper cautions that the accuracy of those location fields was not verified. Check each locality independently and use dated intermediate records to establish any route between them. [S1] [S3]

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/notable-people-map-and-dataset-lookup.md).

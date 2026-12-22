---
id: "compgen-genealogienetz-source-search"
title: "Search CompGen Genealogienetz across historical record projects"
summary: "Choose a CompGen project or cross-project search, then trace each hit to its source set and bound what a miss covers."
kind: "platform"
scope: {"platforms": ["CompGen Genealogienetz"], "tasks": ["CompGen MetaSuche", "DES transcription projects"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "COMPGEN-GENEALOGIENETZ-SOURCE-SEARCH-01", "text": "A cross-project miss covers only the databases selected and searched."}]
handoff: ["german-register-image-recovery"]
checked: "2026-12-11"
checked_basis: "Read 2026-12-11"
capabilities: {"browse": ["CompGen project and search documentation"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 655}
---

# Search CompGen Genealogienetz across historical record projects

Use this recipe when you have a historical name or locality and need to decide which CompGen project to search. A cross-project miss covers only the databases selected and searched.

## Choose a source set

According to the CompGen post, individual transcription projects target defined source sets [S1†]. Choose the project for the actual cemetery, newspaper, directory, register or casualty list. In DES, open that project's search and use its description to establish coverage before interpreting a miss [S4].

## Find locality leads in GeoVis

For a FamGEN locality lookup, start with a blank **Personenerfassung** form and note only the public historical locality and the radius you need. Keep those details in your local notes and leave the form blank until you can verify separately what **Ortsregister anlegen** and **GeoVis-Karte** send and where each sends it. [S5 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the FamGEN destination, exact fields, local storage and return scope for register creation. Authorize only the public historical locality and radius; the form must contain no person details. Keep it blank if any field, destination, access or return scope is unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before opening GeoVis, verify the exact external destination, what location, radius and other fields would be transferred and what view it returns. Clear only the public historical place/radius and exclude every person field. Keep the map handoff local if its access, data or return scope is unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

With the blank FamGEN form and its current controls verified, enter only the cleared public historical locality and radius, then select **Ortsregister anlegen**. Check **5) Ortschaften in der Nähe** for the register. If it says **Noch kein Ortsregister angelegt.**, verify the input and keep the result unresolved. After clearing the separate map checkpoint, select **GeoVis-Karte** and check the map’s opening locality. [S5 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify that the public historical locality name is the only query term sent to standalone CompGen GeoVis and that the response is the expected public map view. Clear all identifying data before submission and obtain permission from each living person whose information would be disclosed. Keep all person data and private research details local. If the destination, response scope or clearance is uncertain, keep the lookup local. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Open the standalone CompGen GeoVis map. Search for the public historical locality using **Suche**. Inspect the map around the intended place. [S6 @2026-12-20]

Use the legend to distinguish address books (**AB**), GenWiki local family book listings (**OFB**), online local family books (**OOFB**) and gravestones or cemeteries (**CEM**). For a yellow-centered **AB** marker, record that GeoVis shows no online location for the address book. Check for duplicate leads because one book can appear under several places. [S6 @2026-12-20]

If **OOFB** or **CEM** has no marker at the locality, use the layer’s **Web** link under **Karten-Ebenen** to identify the project and check its public listings directly. Record the map and project results separately. GeoVis explains that entries may still be in preparation, lack georeferencing or be restricted. [S6 @2026-12-20]

## Search across projects

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The name, locality and any other query terms for the person under study go to CompGen Genealogienetz. Clear the gate in `SKILL.md` before submitting living-person information.

Enter the historical name or locality in the homepage search. According to the CompGen post, the original person search used surname and place [S1† @2026-12-11]. The live search accepts a name, place or term and offers a filter. Check the portal FAQ for which projects the homepage searches [S2 @2026-12-11] [S3 @2026-12-11].

Open each plausible hit in its originating project. Record that project's source, place, event type and coverage before using the hit to identify a person.

## Sources

[Source bibliography and credits](../sources/compgen-genealogienetz-source-search.md).

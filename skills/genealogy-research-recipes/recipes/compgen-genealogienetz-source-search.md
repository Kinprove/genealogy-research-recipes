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

## Search across projects

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The name, locality and any other query terms for the person under study go to CompGen Genealogienetz. Clear the gate in `SKILL.md` before submitting living-person information.

Enter the historical name or locality in the homepage search. According to the CompGen post, the original person search used surname and place [S1† @2026-12-11]. The live search accepts a name, place or term and offers a filter. Check the portal FAQ for which projects the homepage searches [S2 @2026-12-11] [S3 @2026-12-11].

Open each plausible hit in its originating project. Record that project's source, place, event type and coverage before using the hit to identify a person.

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/compgen-genealogienetz-source-search.md).

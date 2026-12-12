---
id: "human-lineage-profile-and-relationship-search"
title: "Trace a historical profile and relationship lead in Human Lineage"
summary: "Use Human Lineage to find historical profiles, identify the recorded relationship path and carry public source identifiers back to their origins."
kind: "platform"
scope: {"platforms": ["Human Lineage"], "tasks": ["Human Lineage identifiers", "public genealogy graph", "historical relationship path"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "HUMAN-LINEAGE-PROFILE-AND-RELATIONSHIP-SEARCH-01", "text": "A missing path leaves the historical relationship unresolved."}]
handoff: ["evidence-proof-judgment"]
checked: "2026-12-12"
checked_basis: "Read 2026-12-12"
capabilities: {"browse": ["public platform documentation"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 672}
---

# Trace a historical profile and relationship lead in Human Lineage

Use this to follow a candidate historical person or kinship path in the public Human Lineage graph.

## Find the historical profile

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The historical names, date bounds, places or public identifiers used in the query go to Human Lineage. Keep details about anyone who may be living local and apply the Living people rule.

Search Human Lineage by historical name or birth place. According to CompGen, the public search can be used without signing in [S1† @2026-12-12]. If the query returns candidates after relaxing a birth year or birth-place filter, capture the relaxation notice and recheck those fields on the profile. A hit can arrive after the search has dropped the place and date. The platform documentation says living profiles are hidden, so a miss leaves their identity or relationship open [S2 @2026-12-12] [S3 @2026-12-12].

## Follow the relationship and its sources

A missing path leaves the historical relationship unresolved. According to CompGen, the public graph contains disconnected groups [S1† @2026-12-12]. When a path does appear, open each linked profile and keep each recorded relationship as a compiled lead until the underlying evidence supports it [S2 @2026-12-12].

According to CompGen, profile links can point to Wikidata, VIAF or GND [S1† @2026-12-12]. Open the entries listed under **Sources**. Match the identifier and life details before carrying the entry into the search for original evidence. A link to an authority record is a lead to an identity and its sources [S3 @2026-12-12] [S4 @2026-12-12].

## Return packet

Return the historical profile identifier, the actual query scope, any recorded relationship path and the external references followed. Log unresolved links individually.

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/human-lineage-profile-and-relationship-search.md).

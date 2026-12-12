---
id: "findmypast-us-catholic-baptism-search"
title: "Find U.S. Catholic baptisms on Findmypast"
summary: "Choose the Catholic Heritage Archive’s local baptism collection and interpret a search miss against diocesan dates and register coverage."
kind: "platform"
scope: {"platforms":["Findmypast"],"tasks":["Cincinnati Roman Catholic parish baptisms"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id":"FINDMYPAST-US-CATHOLIC-BAPTISM-SEARCH-01","text":"A Cincinnati collection search covers the archdiocesan collection."}]
handoff: ["catholic-parish-diocesan-record-recovery"]
checked: "2026-12-12"
checked_basis: "Read 2026-12-12"
capabilities: {"browse":["Findmypast Catholic Heritage Archive and participating diocesan archives"],"local_script":[],"extensions":[],"data_transfer":["third-party-tool"],"contact":[]}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 662}
---

# Find U.S. Catholic baptisms on Findmypast

Use this when a U.S. birth is missing or predates civil registration and the evidence points to a Roman Catholic parish.

## Choose the parish collection

According to the walkthrough, filter the record-set catalogue to the United States and search for Catholic baptism collections [S1† @2026-12-12]. Open **All Record Sets**, as the current catalogue labels it. Select the local baptism collection whose named coverage fits the parish [S6 @2026-12-12].

According to the presenter, start with the local Findmypast Catholic baptism collection when a U.S. birth record is missing [S1† @2026-12-12] [S5 @2026-12-12]. Use the Catholic Heritage Archive list to choose a participating diocese [S3 @2026-12-12]. A Cincinnati collection search covers the archdiocesan collection. Use the archdiocese’s coverage statement and the parish’s locality before interpreting a miss from an Ohio search [S2 @2026-12-12].

According to the walkthrough, check the privacy cutoff before interpreting a recent miss [S1† @2026-12-12]. For Cincinnati, the archive states a rolling closure of 100 years from creation for baptism and marriage records and gives 1924 as the online end year for those registers. Check both boundaries. For another diocese, use its own rule and the collection’s coverage. [S2 @2026-12-12]

## Search and read the baptism

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Findmypast receives the baptism subject’s name, parish or dates and any other identifying terms in the query. Remove details of anyone who may be living or clear the privacy gate in the skill before searching.

Submit the approved baptism search. To test a single uncertain letter, use `?`. To expand a known surname stem to variant endings, append `*`. Keep each pass within the chosen record set when testing a collection miss. According to the presenter, use wildcard passes for name variants in the collection [S1† @2026-12-12] [S5 @2026-12-12]. Findmypast documents the two wildcard meanings [S4 @2026-12-12].

According to the presenter, read the register for the baptism date, church, parents, officiant and sponsors or witnesses where present [S1†] [S5]. Keep any separate birth date in its own field.

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/findmypast-us-catholic-baptism-search.md).

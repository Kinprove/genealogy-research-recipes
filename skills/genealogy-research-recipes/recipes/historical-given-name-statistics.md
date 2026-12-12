---
id: "historical-given-name-statistics"
title: "Check historical given-name counts and rankings"
summary: "Compare given-name frequency across years and places while accounting for publication cutoffs, spelling and the population counted."
kind: "judgment"
scope: {"platforms":[],"tasks":["newborn name frequency","dated naming trends","baby-name rank cutoff"]}
privacy: "none"
gates: []
guardrails: [{"id":"HISTORICAL-GIVEN-NAME-STATISTICS-01","text":"Treat the first year on a ranked list as the first year in that list."}]
handoff: ["surname-distribution-locality-leads"]
checked: null
checked_basis: null
capabilities: {"browse":["public official statistics and published name tables"],"local_script":[],"extensions":[],"data_transfer":[],"contact":[]}
router: {"section": "Research method", "group": "Search coverage and name searches", "order": 111}
---

# Check historical given-name counts and rankings

Use published aggregate figures to assess whether a given name fits a period or to test a proposed naming trend. Leave an individual family’s reason for choosing a name open.

## Choose a comparable series and read its cutoff

For a comparison of annual girls’ given-name counts, use the published series for the birth jurisdiction and the year. MyHeritage’s comparison drew on several national statistical publishers [S1 @2026-12-11]. Use the Social Security Administration for U.S. data [S2 @2026-12-11], the Office for National Statistics for England and Wales [S3 @2026-12-11], Statistics Canada for Canada [S5 @2026-12-11], and the Federal Statistical Office for Swiss data [S4 @2026-12-11]. For Sweden, check the year basis before joining historical Statistics Sweden figures tabulated by naming year [S6 @2026-12-11] with the Swedish Tax Agency’s newborn series tabulated by birth year [S7 @2026-12-11].

Treat the first year on a ranked list as the first year in that list. When a name is missing from the U.S. Social Security Administration’s top-1,000 form, check the agency’s broader files. Keep earlier use unresolved if those files also omit it under their small-count rules [S1 @2026-12-11] [S2 @2026-12-11].

## Test the timing of a proposed influence

When a name first reaches number one, look back for its earlier annual ranks to determine whether it was already common. Keep the date of the first number-one rank separate from the start of the increase [S1].

If a name appears in a book and its later adaptation, put both publication and release on the timeline. Compare each date with the rise and peak in the relevant annual series. A peak that predates the adaptation belongs to the earlier trend [S1].

Compare annual counts for the year before the local release, the release year and the following year. Continue into subsequent years when the figures are available to distinguish a short spike from a sustained change [S1].

## Match the spelling and geography before comparing counts

Record the name as used in each local release before selecting the series. Keep renamed forms and spellings with and without accents in separate rows unless the publisher explicitly combined them [S1].

For the share of a national count that came from a language region, divide the regional count by the national count for the same spelling, birth year and population. Use the Swiss language-region breakdown for a Swiss comparison, and leave the share unresolved if either count is missing [S1 @2026-12-11] [S4 @2026-12-11].

## Handoffs

- [Use dated surname distributions for locality leads](surname-distribution-locality-leads.md)

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/historical-given-name-statistics.md).

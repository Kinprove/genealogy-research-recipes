---
id: "kostroma-settlement-trades"
title: "Recover a village’s trades from the 1907 Kostroma settlement list"
summary: "Use the 1907 Kostroma settlement list and its derived trade map to identify a village’s recorded trades and test a seasonal work lead."
kind: "records"
scope: {"platforms":[],"tasks":["Kostroma zemstvo settlement list","промыслы","village-level trade evidence"]}
privacy: "none"
gates: []
guardrails: [{"id":"KOSTROMA-SETTLEMENT-TRADES-01","text":"Use the historical settlement row as the evidence for its listed trades."}]
handoff: ["historical-place-name-resolution","russian-volost-town-administration-records"]
checked: null
checked_basis: null
capabilities: {"browse":["public source guides and the relevant material"],"local_script":[],"extensions":[],"data_transfer":[],"contact":[]}
router: {"section": "Central and Eastern Europe", "group": "Muscovy, Russian Empire and Soviet Union", "order": 1074}
---

# Recover a village’s trades from the 1907 Kostroma settlement list

Use this for a rural occupation clue tied to a settlement in historical Kostroma Governorate. Use the historical settlement row as the evidence for its listed trades.

## Identify the settlement and transcribe its trades

Use the digitized *Список населенных мест Костромской губернии* compiled from 1907 information. Choose the village by its period volost and uezd. Retain the edition, page, locality wording and original trade cell together [S1 @2026-12-11] [S2 @2026-12-11].

When making a comparison table, keep one observation per attested trade tied back to the same village row. Check space-only boundaries against the entry, since a space can fall inside a multiword trade. Preserve the recorded order and spellings separately from any normalized trade keys [S1].

The map author expanded «пл.», «плот.» and «плотн.» to «плотники» in the trade table. Treat that expansion as a lookup candidate and test it against the settlement column and neighboring spellings. Keep the written abbreviation with the resulting trade label [S1].

## Read a trade map back to the list

The map author used each village's first-listed trade to give it one color. Follow the village point back to the full settlement entry for additional trades. Keep the first-listed value as the map's selection rule and leave exact occupation frequencies open. Treat colored areas between points as interpolations from village labels. Use point locations to bound a cluster and compare the underlying entries before inferring how widespread a trade was [S1].

A point on the trade map places the settlement associated with the work. Test where its workers earned their living with separate records. Use the settlement entry to choose trade and locality terms for that search, and keep an individual occupation open until a record names the worker [S1].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/kostroma-settlement-trades.md).

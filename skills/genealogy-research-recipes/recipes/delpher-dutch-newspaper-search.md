---
id: "delpher-dutch-newspaper-search"
title: "Recover a historical newspaper notice in Delpher"
summary: "Search Delpher by phrase, word proximity, date and circulation area, then verify issue coverage before interpreting a miss."
kind: "platform"
scope: {"platforms": ["Delpher"], "tasks": ["Kranten proximity search", "Dutch newspaper circulation area"]}
privacy: "none"
gates: []
guardrails: [{"id": "DELPHER-DUTCH-NEWSPAPER-SEARCH-01", "text": "Inspect the full notice for whether the nearby words refer to the same person."}]
handoff: ["newspaper-finder-title-coverage"]
checked: "2026-12-09"
checked_basis: "Checked 2026-12-09"
capabilities: {"browse": ["public collections and documentation"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Western Europe", "group": "France, Belgium, the Netherlands and Switzerland", "order": 1363}
---

# Recover a historical newspaper notice in Delpher

## Choose phrase or proximity

From the available excerpt of the Dutch ancestry demonstration, an exact phrase reduced a noisy search to zero results and the presenter used word proximity to allow for a different order or an intervening name [S1 @2026-12-09]. In Delpher’s Kranten search, use double quotation marks for a fixed phrase or type `voornaam PROX achternaam` for two nearby words [S2 @2026-12-09]. For people, keep the query to a confirmed deceased subject. Inspect the full notice for whether the nearby words refer to the same person.

## Narrow the period and circulation area

From the available excerpt, the presenter narrowed the results by period and then by decade, and used a geographic filter to compare national and regional papers [S1 @2026-12-09]. Use Periode for the date window and Verspreidingsgebied for circulation area. Use Plaats van uitgave for the place where the paper was published [S2 @2026-12-09]. Compare a narrow regional search with broader coverage. Delpher documents different filtering for external newspaper collections; inspect the contributing archive’s own coverage when the Delpher filters leave gaps [S3 @2026-12-09].

## Verify the printed title and issue date

For a Delpher Kranten text-search hit, read the newspaper title and issue date as printed on the issue scan and compare both with the hit metadata [S6] [S7] [S8]. If either differs, use the printed details in your notes and citation [S6].

## Check the title’s issues before reading a miss

From the available excerpt, the presenter’s search for a possible 2008 death showed only nineteenth- and twentieth-century results [S1 @2026-12-09]. Check the particular title and issue. The KB reopened additional digitized issues for home access in 2025, including some post-1995 runs. The released years vary by title [S4 @2026-12-09]. If the issue is missing online, check the KB newspaper catalogue for its title and paper or other holdings [S5 @2026-12-09].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/delpher-dutch-newspaper-search.md).

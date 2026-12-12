---
id: "finnish-literature-atlas-place-search"
title: "Trace a Finnish place through the Atlas of Finnish Literature"
summary: "Find references to a historical Finnish locality in the Atlas of Finnish Literature and test a proposed map location against the passage."
kind: "platform"
scope: {"platforms": ["Suomalaisen kirjallisuuden atlas"], "tasks": ["Place names, literary geography, historical locality names and Finnish-language literary texts"]}
privacy: "none"
gates: []
guardrails: [{"id": "FINNISH-LITERATURE-ATLAS-PLACE-SEARCH-01", "text": "Treat an atlas pin as a candidate location until the passage and historical place evidence agree."}]
handoff: ["historical-place-name-resolution", "published-book-catalogue-and-full-text-discovery"]
checked: "2026-12-11"
checked_basis: "Read 2026-12-11"
capabilities: {"browse": ["Suomalaisen kirjallisuuden atlas"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Nordic countries", "group": "Finland: newspapers, letters and folklore", "order": 2522}
---

# Trace a Finnish place through the Atlas of Finnish Literature

Treat an atlas pin as a candidate location until the passage and historical place evidence agree. Use literary references as leads to a locality’s names and descriptions.

## Bound the search by the works included

Search Suomalaisen kirjallisuuden atlas for works, authors and places associated with its selection of Finnish-language literature published in 1870–1940. The collection draws on Projekti Lönnrot and Project Gutenberg. If a title is absent, check the language and whether a Finnish-language edition exists. Record the miss for the atlas’s selection alone [S1 @2026-12-11], [S2 @2026-12-11], [S3 @2026-12-11].

## Follow a place search into the work

Use the map to collect candidate place names around the locality, then search each name separately in the place list. Open the returned work and read the full phrase in the text. Compare its other place references when they can help locate the scene [S1 @2026-12-11], [S2 @2026-12-11], [S3 @2026-12-11].

Look up the work by title and record the edition listed for its text. For an unexpected place spelling in a Projekti Lönnrot transcription, compare the printed edition before attributing the spelling to the author [S1 @2026-12-11], [S3 @2026-12-11], [S5 @2026-12-11].

## Recover mentions the place list missed

If the municipality or joined name gives no hit, run a separate text search for the full printed place phrase. Try a spaced form and an inflected or suffixed form. Search the work itself when you have its title. The name recognizer can omit a mention or list two forms separately [S1 @2026-12-11], [S3 @2026-12-11].

For a separate check, search the place wording with `site:gutenberg.org`. Look up the resulting title in the atlas. Record separately whether the work is present, whether the text contains the place, and whether the place list returns the work. Kyläkoski found the Wilkuna title by this route even though her municipality search missed it [S1], [S6].

## Check an unplaced or misplaced name

Read FAC as the category for a built feature. A recognized place can have no geographic link. Open the passage before deciding which historical feature the label describes [S1], [S5].

Search the historical form in NameSampo (Nimisampo) when the atlas leaves the name unplaced or assigns it to a plausible namesake. Compare every plausible location with the feature type, the region and any locality qualifier in the full phrase. Reject a pin that conflicts with an explicit qualifier, and leave the identification open when several candidates still fit [S1], [S4].

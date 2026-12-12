---
id: "depeve-person-search-and-identity-review"
title: "Search depeve person mentions and review proposed identities"
summary: "Search historical German civil-register mentions in depeve and check whether linked profiles or duplicate suggestions represent the same person."
kind: "platform"
scope: {"platforms": ["depeve"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "DEPEVE-PERSON-SEARCH-AND-IDENTITY-REVIEW-01", "text": "A profile link does not establish that the acts name the same person."}]
handoff: ["german-register-image-recovery", "historical-place-name-resolution", "evidence-proof-judgment"]
checked: "2026-12-11"
checked_basis: "Read 2026-12-11"
capabilities: {"browse": ["depeve search and historical register images"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Western Europe", "group": "Germany", "order": 1319}
---

# Search depeve person mentions and review proposed identities

Use this when an indexed German civil-register mention leads to a depeve profile or a plausible person is missing from depeve search. For the right archive, office boundaries and unindexed register images, use [German register image recovery](german-register-image-recovery.md).

## Check what the office map covers

According to the presenter, use *Nur Standesämter mit Daten anzeigen* under *Karte anzeigen* to identify offices with material [S1† @2026-12-11] [S2 @2026-12-11]. Treat the office map as a directory and an empty office page as a gap in depeve coverage. Use [historical place-name resolution](historical-place-name-resolution.md) if the historical office is uncertain.

## Run a person search and a full-text search separately

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The query sends the historical subject’s entered name, locality, event range or other search terms to depeve. Clear the gate in `SKILL.md` before submitting and omit information about anyone living or possibly living.

Submit a historical person query with a name and locality first. According to the presenter, add *Beruf* or a birth, marriage or death range in *Erweiterte Suche* only when it can separate candidates [S1† @2026-12-11] [S2 @2026-12-11]. Select only the needed categories under *Geschlecht* when sex is evidence for choosing among candidates. Clear timing, occupation and sex filters before testing a miss. A surviving act can mention the person in someone else’s event, with no death date for the person you searched.

According to the presenter, after an exact-surname miss, try *Ähnliche Namen (Nachname)* for letter differences or *Phonetische Namenssuche (Kölner Phonetik)* for sound-alike spellings [S1† @2026-12-11] [S2 @2026-12-11]. Run them separately and compare the underlying readings. The similar-name field applies to the surname.

According to the presenter, use *Volltextsuche in Urkunden* for wording inside an act, such as a named role [S1† @2026-12-11]. Enter at least three characters. The form searches text in transcribed acts and comments [S2 @2026-12-11]. Establish which of those supplied the hit and check the office’s images when the wording search is silent.

## Compare the roles behind a profile

A profile link does not establish that the acts name the same person. According to the presenter, follow each linked mention to the act and record the role from the image, such as spouse of the deceased [S1†] [S3]. Keep the event date with the person whose event it was.

According to the presenter, treat a proposed duplicate as a candidate and compare spouses, parents, dated addresses and occupations in the underlying acts [S1†]. Search independently under any longer *genannt* surname that the duplicate suggestion omits. If a parent and child share a name, occupation and property, use their distinct spouses or named parents to test both placements. Leave an ambiguous witness mention unmerged.

## Return the search and identity evidence

Record the office and coverage checked, each query with its active filters, the profile and act locators, the recorded role and the evidence for or against each candidate identity.

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/depeve-person-search-and-identity-review.md).

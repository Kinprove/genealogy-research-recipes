---
id: "german-historical-newspaper-portal-recovery"
title: "Recover a historical German newspaper issue"
summary: "Find a German newspaper issue by title, distribution place or date and check library holdings when the digitized run leaves a gap."
kind: "platform"
scope: {"platforms": ["Deutsches Zeitungsportal", "Zeitschriftendatenbank (ZDB)"], "tasks": []}
privacy: "none"
gates: []
guardrails: [{"id": "GERMAN-HISTORICAL-NEWSPAPER-PORTAL-RECOVERY-01", "text": "Verify the exact issue before reporting it available."}]
handoff: ["historical-newspaper-section-search", "local-repository-uncatalogued-holdings", "newspaper-finder-title-coverage"]
checked: "2026-12-22"
checked_basis: "Retrieved 2026-12-22"
capabilities: {"browse": ["public source guides and historical records"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Western Europe", "group": "Germany", "order": 1307}
---

# Recover a historical German newspaper issue

Use this recipe when you need a specific issue of a historical German newspaper. Start with the Deutsches Zeitungsportal and use the Zeitschriftendatenbank (ZDB) to trace related titles and locate library holdings.

## Find and verify an issue in the portal

The Deutsches Zeitungsportal FAQ, checked on 22 December 2026, gives three entry points: newspaper title, distribution place and publication date. After a full-text miss, browse by whichever clue you have and check the issue list for the target date. For a place lookup, use the newspaper’s distribution place. [S1 @2026-12-22]

Open a candidate issue in the portal’s viewer and check its printed title, date and any edition designation. Record the page for a found item and save the persistent issue reference if the portal supplies one. If the printed date cannot be checked, keep the match provisional. [S2]

## Trace titles and library holdings in ZDB

If the issue remains unfound, log what you checked and locate the newspaper’s title record in the public ZDB catalogue. Check the publication history and distribution place. Follow each recorded predecessor, successor, supplement or parallel edition that fits the target date and place, and check its issue coverage separately. [S3]

Use a known ISSN or ZDB identifier to distinguish similar title records where the public catalogue displays it. Compare the printed year and volume number with the title’s publication history. If the record lists a print or online counterpart, check its dates separately. Record the identifier for the matching title. [S6]

The ZDB WebCat guide pairs a title record for *Allgemeine theologische Bibliothek* ending at volume 14 in 1780 with a library copy numbered volume 15 in 1781. If you find a discrepancy like this, verify the copy’s identity and check the related title records before assigning it to a run. [S6]

If the brief ZDB record includes a Deutsches Zeitungsportal link, follow it and check the digitized run for the target date. If the link or issue is missing, continue to the ZDB library holdings. [S4 @2026-12-20]

Open **Bestand** (Holdings) for the candidate title. The Württembergische Landesbibliothek guide checked on 22 December 2026 places this tab below the bibliographic details. [S5 @2026-12-22]

Compare each library’s reported volumes or electronic holdings with the target date. Record the format and any stated gaps. If one holding leaves the date unclear or uncovered, check another. Log the title match, reported holdings and issue access separately. Verify the exact issue before reporting it available. [S6]

## Sources

[Source bibliography and credits](../sources/german-historical-newspaper-portal-recovery.md).

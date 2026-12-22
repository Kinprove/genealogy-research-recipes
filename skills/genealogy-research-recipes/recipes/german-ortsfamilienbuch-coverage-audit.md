---
id: "german-ortsfamilienbuch-coverage-audit"
title: "Audit a German Ortsfamilienbuch before relying on a missing event"
summary: "Check which parish registers a German local family book extracts and reconcile its event counts with the underlying entries."
kind: "records"
scope: {"platforms":[],"tasks":[]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id":"GERMAN-ORTSFAMILIENBUCH-COVERAGE-AUDIT-01","text":"Bound the absence to the specified register even when the extraction is complete."}]
handoff: ["german-register-image-recovery"]
checked: null
checked_basis: null
capabilities: {"browse": ["public catalogues, guides and historical records"], "local_script": [], "extensions": [], "data_transfer": ["request"], "contact": ["contact"]}
router: {"section": "Western Europe", "group": "Germany", "order": 1332}
---

# Audit a German Ortsfamilienbuch before relying on a missing event

Use this recipe when a German local family book (*Ortsfamilienbuch*, or OFB) has a family grouping, an apparent gap or a different count from a church-book index.

## Bound the book's coverage

Find the locality in CompGen's Online-Ortsfamilienbücher project. Treat a family grouping there as a compiled lead. Check the book's introduction and associated documentation for the parish or congregation, record type, dates and extraction method before interpreting a missing event. [S1 @2026-12-11] [S2 @2026-12-11]

If CompGen misses the locality, check library catalogue listings for the public place name with each of *Ortssippenbuch*, *Familienbücher* and *Ortsfamilienbücher*. For a print lead, match the village, district, state and country in St. Louis County Library’s place list and record the title and call number. Its row for Aach, Freudenstadt, Baden-Württemberg, Germany, points to the Grüntal parish book, R 943.464 F893O. Aach appears among the places named in the title. [S3] [S4]

**Privacy gate:** <!-- privacy-gate: contact --> Clear the exact title, receiving St. Louis County Library History & Genealogy department, and any required sender name and reply address through the [privacy gate](../SKILL.md#privacy-gate) before a holdings inquiry. Verify its current route and any living-person permission. Keep uncleared inquiries local. If the user declines, do not send the inquiry.

Use the current catalogue to check the book’s location and access. If the holding remains unclear, the department's guide asks researchers to let an existing lookup finish before submitting another. After clearing the checkpoint, ask History & Genealogy whether the library holds the exact title. [S5 @2026-12-22]

**Privacy gate:** <!-- privacy-gate: request --> Clear the exact title, index entry or citation, selected passage, destination St. Louis County Library History & Genealogy department, and any requester details through the [privacy gate](../SKILL.md#privacy-gate) and [record request rules](../SKILL.md#record-requests) before sending. Verify copying terms and any living-person permission. Keep uncleared requests local. If the user declines, do not send the request.

For a passage lookup, prepare the exact title and indexed entry or an exact edition, volume and page citation. An exact citation allows a request for an unindexed book. The library's published guidance limits book lookups to three searches per mailing. Check its copying limits and rights for the exact passage. After clearing the request, ask History & Genealogy for a copy of the specified passage. Use it for private study, scholarship or research and check separate permission before redistribution. [S5 @2026-12-22]

Distinguish families reconstructed by following individuals across places from books compiled by extracting specific registers. For each register, record whether the compiler read the handwriting or reused an index, and whether extraction was full, partial or undocumented. Bound the absence to the specified register even when the extraction is complete. Keep an unrecorded move or residence open. [S1]

For an ongoing book, check how the compiler releases updates. If they publish a family only after documenting all its linked events, allow for a documented individual or partial family to be absent from the public book. [S1]

For a North Rhine-Westphalia marriage search, use the CompGen study's coverage table as a lead. Match the exact congregation and its pre- or post-1800 column. Verify the implicated book and years before applying a general completeness rating to a particular search. [S1]

## Reconcile the records behind the counts

Classify what each index hit actually records. A baptism extraction can carry a birth, baptism and parent–child relationship along with the godparents' participation and any explicitly stated relationship between them. Banns, releases, godparents and the bride's parents may all be searchable without being subjects of the apparent event. [S1]

When the OFB and an index yield different marriage totals, match their entries by parish and year. Open the unmatched register entries and separate local weddings from banns or releases. Fertig, Stelter and Boose found that Altenberge index hits included releases as well as local weddings. Count an OFB omission only after confirming a local wedding absent from the compilation. [S1]

For a coverage comparison, divide the OFB count for a parish, year and event class by the reference count for the same scope. If the denominator includes unclassified hits or its coverage is uncertain, report the ratio as a comparison of the two lists. Use documented register-by-year coverage for local event totals. [S1]

## Return packet

Return the book, its stated scope and a coverage table with parish, register, event type, first and last year, and the original register locator. Flag each gap as outside scope, partial coverage, a different event class or unresolved.

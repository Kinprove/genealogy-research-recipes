---
id: "reichsbahn-personnel-notice-recovery"
title: "Recover Reichsbahn career notices for workers in the former German eastern territories"
summary: "Trace a Reichsbahn employee from the VFFOW compilation to the dated personnel notices and identify each posting by its period station name."
kind: "records"
scope: {"platforms": [], "tasks": ["Ewald Wilck railway personnel index"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "REICHSBAHN-PERSONNEL-NOTICE-RECOVERY-01", "text": "A VFFOW profile is a compilation of career events."}]
handoff: ["historical-place-name-resolution", "german-official-gazette-notice-search"]
checked: null
checked_basis: null
capabilities: {"browse": ["VFFOW public railway finding aids and Reichsbahn gazettes"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Western Europe", "group": "Germany", "order": 1355}
---

# Recover Reichsbahn career notices for workers in the former German eastern territories

## Identify the directorate and check the coverage

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A named railway search sends the worker’s given name, surname and any search qualifiers to VFFOW. Apply the [privacy gate](../SKILL.md#privacy-gate) before submitting identifying details about anyone who may be living.

Search VFFOW’s railway personnel database by name. Check the directorate’s specific year range before interpreting a miss. The source gazettes span different intervals within 1926–1945, including those for Königsberg, Danzig, Stettin and the Generaldirektion Krakau (Ostbahn). [S1 @2026-12-12] [S2 @2026-12-12]

## Reconstruct the career from the notices

A VFFOW profile is a compilation of career events. Make a row for each reported event with its date, service title, duty station, directorate and cited *Amtsblatt* year and page. Use that citation to locate the original personnel notice and check what event it records. [S1] [S2]

If two profiles could describe one employee, compare overlapping posts, ranks and dates before counting two workers. Family details vary across the gazettes. An empty spouse or child link leaves the relationship open. [S1] [S2]

## Resolve altered surnames and station names

When a name changes between postings, check the surname-change lists and carry both forms into the personnel search. For a station or office, look for its period name in the renaming lists. Use the Polish and German station-name comparison for 1939 when a record and a reference map use different languages. Keep the date of the name list with the match. [S1 @2026-12-12] [S2 @2026-12-12] [S3 @2026-12-12]

Use the VFFOW route maps and directorate histories to identify the likely gazette series for a posting. Check the jurisdiction against the date of the event before assigning a station to an office. [S1 @2026-12-12] [S2 @2026-12-12] [S3 @2026-12-12]

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/reichsbahn-personnel-notice-recovery.md).

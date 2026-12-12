---
id: "finnish-railway-appointment-recovery"
title: "Trace a Finnish State Railways worker through appointment notices and staff records"
summary: "Use Finnish railway trade notices and the official gazette to find a worker’s station and post, then select the district and central staff series."
kind: "records"
scope: {"platforms": [], "tasks": ["Jernvägsmannabladet", "Rautatiehallitus II and III"]}
privacy: "none"
gates: []
guardrails: [{"id": "FINNISH-RAILWAY-APPOINTMENT-RECOVERY-01", "text": "Keep the notice date and any stated effective date in separate fields."}]
handoff: ["finnish-historical-newspaper-issue-recovery", "finland-astia-creator-and-material-search"]
checked: null
checked_basis: null
capabilities: {"browse": ["public source guides and historical records"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Nordic countries", "group": "Finland: farms, property and trades", "order": 2415}
---

# Trace a Finnish State Railways worker through appointment notices and staff records

Use for a deceased Finnish State Railways worker whose occupation, station or appointment is known. Begin with the historical station name and working years.

## Chain the dated appointment notices

In the National Library’s Digi service, look for the railway periodical *Jernvägsmannabladet* and the official *Finlands allmänna tidning*. Use the periodical’s title identifier `fk20090756` to distinguish it from similarly named titles, then verify issue coverage for the target year. Search the deceased worker’s name, or browse by the station name and appointment window when the worker is absent from the text search. [S1 @2026-12-12] [S2 @2026-12-12] [S3 @2026-12-12] [S6 @2026-12-12]

For each notice, copy the station, position and wording of the change, such as an appointment or transfer. Keep the notice date and any stated effective date in separate fields. Check both titles before inferring that a gap in one title marks a break in service. [S1]

## Follow the station into staff records

Use the dated station to identify the railway traffic district. In Astia’s record-creator search, try `Rautatiehallitu* liikenne*`, then select the district. Inspect staff lists and name cards in that archive and check whether the station has a separate archive. Compare the district material with personnel registers in Rautatiehallitus II and the personnel card index in Rautatiehallitus III. [S4 @2026-12-12] [S5 @2026-12-12]

Check the district inventory for surviving years before interpreting an empty search. The archives vary in extent, including gaps caused by wartime destruction. Date a staffing gap only as far as the surviving notices and staff entries support it. [S4 @2026-12-12]

## Sources

[Bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/finnish-railway-appointment-recovery.md).

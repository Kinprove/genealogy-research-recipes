---
id: "treealive-migration-and-place-audit"
title: "Audit migration and place leads in TreeAlive"
summary: "Check TreeAlive’s place assignments, then use its film, period maps and historic crossings to frame research on migration and possible encounters."
kind: "platform"
scope: {"platforms": ["TreeAlive"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "TREEALIVE-MIGRATION-AND-PLACE-AUDIT-01", "text": "A line between plotted events leaves the route and date of the move open."}]
handoff: ["historical-map-record-recovery", "historical-place-name-resolution"]
checked: "2026-12-12"
checked_basis: "Checked on 2026-12-12"
capabilities: {"browse": ["TreeAlive documentation and public interface"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "link"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 674}
---

# Audit migration and place leads in TreeAlive

A line between plotted events leaves the route and date of the move open.

## Choose the input and clear the data gate

**Privacy gate:** <!-- privacy-gate: third-party-tool --> TreeAlive reads the GEDCOM in the browser. Its geocoding can send the tree’s place text and, for some lookups, event years and a nearby relative’s place to TreeAlive and the outside services identified in its policy. Clear the gate for those fields and the people they describe, or keep the analysis local. [S2 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: link --> An authorized FamilySearch sign-in gives TreeAlive read-only access to the display name, the tree list and imported ancestor and place data. Inspect the consent screen and clear the gate for the selected tree and people before linking. [S2 @2026-12-12]

Open a minimized GEDCOM in TreeAlive after clearing the geocoding gate. Authorize a FamilySearch read-only connection only after clearing both gates. [S1 @2026-12-12] [S2 @2026-12-12]

## Check places before reading the animation

Use the documented locality, adding its verified jurisdiction to ambiguous place text in the working copy. Review the placements in Location Quality and check questionable coordinates against a dated place source. Treat a precision grade as a geocoder result. Keep corrections local. [S2 @2026-12-12]

In Film, use a jump between two verified locations to set the earliest and latest dated observations for a migration search. Use Time Machine to inspect the available period map for a plotted event and record the map’s own date. [S2 @2026-12-12]

## Test a historic crossing

Use Historic Crossings to identify a candidate overlap in time and place. Confirm the historical figure’s event in a separate record. Compare the date and locality against the ancestor’s own record, then seek an account that documents any interaction. Keep a verified overlap as a time-and-place lead. [S2 @2026-12-12]

## Handoffs

- [historical map record recovery](historical-map-record-recovery.md)
- [historical place name resolution](historical-place-name-resolution.md)

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/treealive-migration-and-place-audit.md).

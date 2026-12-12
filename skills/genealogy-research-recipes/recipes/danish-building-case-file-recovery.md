---
id: "danish-building-case-file-recovery"
title: "Recover a historical Danish building case through the municipal archive"
summary: "Use DinGeo’s historical building-case lead to find the parcel’s municipal file and verify the plans, case dates and access status."
kind: "records"
scope: {"platforms": [], "tasks": ["Weblager", "FilArkiv", "byggesag"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "DANISH-BUILDING-CASE-FILE-RECOVERY-01", "text": "Use a building case to establish what the file says about the property at the time."}]
handoff: ["historical-map-record-recovery", "danish-census-household-recovery"]
checked: null
checked_basis: null
capabilities: {"browse": ["public source guides and historical records"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Nordic countries", "group": "Denmark, Norway, Sweden and Iceland", "order": 2025}
---

# Recover a historical Danish building case through the municipal archive

Use a building case to establish what the file says about the property at the time. Start from the historical address or parcel and municipality. Follow the [Living people rule](../SKILL.md#living-people) for any question about present residents.

## Find the municipal case from the property lead

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A property query sends the historical property address or parcel identifier to DinGeo or the municipality’s building archive. Clear the [privacy gate](../SKILL.md#privacy-gate) if the query would disclose identifying details about someone who may be living.

Use DinGeo’s building-case lead for the historical property to identify the appropriate municipal archive. Follow the municipality’s Weblager, FilArkiv or local portal route. For Holstebro’s Weblager, submit the historical street and house number and open the case PDF beside the matching entry. Check the municipality’s own archive guide if DinGeo has no result. [S1 @2026-12-12] [S2 @2026-12-12] [S3 @2026-12-12] [S4 @2026-12-12]

## Interpret the file and any access gap

In Holstebro, log a padlock as an access restriction on the file. The online list provides access to public, closed cases. Preserve the case locator and leave existence open on an empty search. [S4 @2026-12-12]

Match the parcel, address and case number on the document itself. Record the application, approval and any documented completion as separate events. Use census or other dated sources to establish who lived at the property.

## Sources

[Bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/danish-building-case-file-recovery.md).

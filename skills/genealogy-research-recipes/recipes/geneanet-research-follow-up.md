---
id: "geneanet-research-follow-up"
title: "Audit missing ancestor events in Geneanet’s Suivi de recherches"
summary: "Use Geneanet’s research follow-up to find incomplete ancestor events and correct the tree where you maintain it."
kind: "platform"
scope: {"platforms": ["geneanet"], "tasks": ["Suivi de recherches", "Baptêmes et inhumations"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "GENEANET-RESEARCH-FOLLOW-UP-01", "text": "Use the worklist to check completeness within its scope. Check evidence quality separately."}]
handoff: []
checked: "2026-12-12"
checked_basis: "read 2026-12-12"
capabilities: {"browse": ["geneanet"], "local_script": [], "extensions": [], "data_transfer": ["publish"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 669}
---

# Audit missing ancestor events in Geneanet’s Suivi de recherches

## Open the worklist

In the title bar of the user's existing Geneanet tree, open **Menu → Outils de travail → Suivi de recherches**. Use the table to pick ancestors with a missing place, a missing or incomplete date, or a missing source [S1 @2026-12-12] [S2 @2026-12-12].

## Check what the table covers

Check the designated root person and the 15-generation limit of this menu route. The table shows an ancestor in scope when at least one of the checked events is incomplete. Use the worklist to check completeness within its scope. Check evidence quality separately. [S1 @2026-12-12] [S3 @2026-12-12]

Turn on **Baptêmes et inhumations** above the table when checking baptism and burial. Reread the worklist with those event types included [S1 @2026-12-12] [S3 @2026-12-12].

## Correct the maintained tree

**Privacy gate:** <!-- privacy-gate: publish --> Saving a correction sends event dates, places or source details to Geneanet and may disclose information about living people to anyone who can view the profile. Check the tree's audience and clear the privacy gate in `SKILL.md` before saving a correction that may identify a living person.

Use the pencil in the grey cell to correct the supported date, place or source in a tree maintained online. When another tree supplies a lead, record its identifier as the source of the lead and verify the underlying event separately. For a tree maintained in desktop software and synced by GEDCOM, make the correction in that software [S1 @2026-12-12].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/geneanet-research-follow-up.md).

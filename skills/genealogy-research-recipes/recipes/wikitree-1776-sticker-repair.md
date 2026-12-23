---
id: "wikitree-1776-sticker-repair"
title: "Repair a WikiTree 1776 Sticker"
summary: "Match documented Revolutionary War service to a WikiTree unit category and prepare the sticker in a local draft."
kind: "platform"
scope: {"platforms": ["WikiTree"], "tasks": []}
privacy: "none"
gates: []
guardrails: [{"id": "WIKITREE-1776-STICKER-REPAIR-01", "text": "Use only an existing WikiTree unit category supported by the person’s service evidence."}]
handoff: ["evidence-proof-judgment", "wikitree-profile-revision-audit"]
checked: "2026-12-22"
checked_basis: "Retrieved 2026-12-22"
capabilities: {"browse": ["public source guides and historical records"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "WikiTree and Geni", "order": 602}
---

# Repair a WikiTree 1776 Sticker

Start with the records that establish the person’s service, unit and rank.

## Identify the service unit

The 1776 Sticker requires `unit`. Use only an existing WikiTree unit category supported by the person’s service evidence. Start with the documented regiment or brigade. If it is unknown, use the next higher unit that the evidence links to the person. Leave the unit unresolved if no matching category is supported. Copy the full title after `Category:` into the local draft and compare the `unit` value with the title character for character. [S1 @2026-12-22] [S2 @2026-12-22]

Based on the available excerpt of the U.S. Army’s 3d New Hampshire Regiment lineage, the history dates its redesignation to the 2d Continental Regiment to 1 January 1776. When a record and a candidate category use different designations, compare the recorded designation and service date with the complete dated lineage. Leave the category unresolved if the lineage fails to connect the designations. This guidance is based on the available excerpt. [S3]

If the evidence suggests Continental Army service, keep looking after a miss in the compiled military service records. The War Department reconstructed those files from surviving records, and some soldiers’ service records could not be reconstructed. [S4]

The National Archives holds records for Continental troops and state troops that served as Continental troops. For state militia service, its guide directs researchers to the archives of the state where the soldier served. Keep both searches open while the service type is unclear. [S4 @2026-12-20]

## Draft the sticker

If the matching category offers **Profile Sticker Code**, as the First Canadian Regiment category does, check its `unit` against the full category title before copying it into your local draft. Otherwise, use `{{1776 Sticker|unit=…}}` and replace the ellipsis with the verified title. When both headings are present, place the markup below **Biography** and above **Sources** in the draft. [S5 @2026-12-22] [S6 @2026-12-22] [S2 @2026-12-22]

Spell out any documented rank you enter in `rank`. Omit the entire parameter when the profile’s **Prefix** already contains the documented rank you want displayed. If Prefix is blank or contains a different title, return to the service evidence before drafting an explicit rank. If no rank is established and Prefix is blank, draft the sticker with the unit alone. If no rank is established and Prefix holds an unrelated title, keep the draft pending unless you have verified a documented way to suppress the fallback, because the template would show that title as the rank. This recipe ends at the local draft. Saving it is a separate public edit: it needs the user’s approval for the exact markup, profile and audience and the [privacy gate](../SKILL.md#privacy-gate). If the user declines, keep the draft local. After an approved and completed save, reopen the profile and compare the displayed unit and rank. If either differs or cannot be checked, tell the user and leave the repair pending; a further save needs a new approval. [S1 @2026-12-22] [S2 @2026-12-22]

## Sources

[Source bibliography and credits](../sources/wikitree-1776-sticker-repair.md).

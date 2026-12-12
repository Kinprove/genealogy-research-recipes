---
id: "webtrees-shared-note-tagging"
title: "Tag a research group in webtrees"
summary: "Mark selected webtrees records with a structured shared note and verify membership in the tree or compatible extensions."
kind: "platform"
scope: {"platforms": ["webtrees"], "tasks": ["TAG: shared notes", "Tagging Service Manager and Clippings Cart"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "WEBTREES-SHARED-NOTE-TAGGING-01", "text": "Verify group membership from the shared note linked to the record."}]
handoff: []
checked: "2026-12-12"
checked_basis: "read 2026-12-12"
capabilities: {"browse": ["webtrees"], "local_script": [], "extensions": [], "data_transfer": ["publish"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 675}
---

# Tag a research group in webtrees

Use this when grouping records for a research question in an authorized webtrees installation. Verify group membership from the shared note linked to the record.

## Apply the shared note to selected records

**Privacy gate:** <!-- privacy-gate: publish --> Saving the tag associates each tagged person or family with a research group on the webtrees server and exposes the note to users who can see it under the tree settings. Clear the [privacy gate](../SKILL.md#privacy-gate) before proceeding.

Create one shared note for the research group using the `TAG:` prefix, or the prefix configured in that installation. Link the same note to each selected record and remove the link from any record outside the group. With Tagging Service Manager already available in the extended Clippings Cart, verify the cart selection before applying or removing a tag in bulk. [S1 @2026-12-12] [S2 @2026-12-12]

## Verify the group in a chart

In a LIN chart, hover over the person’s node and inspect the shared notes in the tooltip. Use the same check in TAM when the person tooltip is available. Check the installation’s module settings when the chart and record disagree. [S1 @2026-12-12] [S3 @2026-12-12]

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/webtrees-shared-note-tagging.md).

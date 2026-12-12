---
id: "geneanet-ancestry-and-descendancy-charts"
title: "Build and save Geneanet ancestry and descendancy tables"
summary: "Choose the starting person and generations for a Geneanet ancestry or descendancy table and save the ancestry PDF."
kind: "platform"
scope: {"platforms": ["Geneanet"], "tasks": ["Listes, tableau et états", "print Geneanet genealogy"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "GENEANET-ANCESTRY-AND-DESCENDANCY-CHARTS-01", "text": "Choose the starting person before opening the table menu."}]
handoff: []
checked: "2026-12-11"
checked_basis: "Read 2026-12-11"
capabilities: {"browse": ["Geneanet chart documentation"], "local_script": [], "extensions": [], "data_transfer": ["export"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 664}
---

# Build and save Geneanet ancestry and descendancy tables

Use this recipe when you need a table of ancestors or descendants from a Geneanet tree. Choose the starting person before opening the table menu.

## Create the table

From the starting person's profile, open **Impressions**, choose **Ascendance** or **Descendance**, then open **Listes, tableau et états**. Select **Tableau**, pick the display options and generation count, and confirm [S1 @2026-12-11].

## Save an ancestry PDF

**Privacy gate:** <!-- privacy-gate: export --> Geneanet copies the displayed tree entries, which may include names, relationships and events of living people, into a PDF on the user's device. Clear the gate in `SKILL.md` before exporting and keep the PDF local.

Download the ancestry table using **Télécharger le PDF** at the upper right. Geneanet offers that button for ancestry tables. If the task requires a Geneanet-generated PDF of descendants, choose a written descendant list through the same menu [S1 @2026-12-11] [S2 @2026-12-11].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/geneanet-ancestry-and-descendancy-charts.md).

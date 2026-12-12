---
id: "agelong-tree-filtered-branch-save"
title: "Save a selected family branch from Древо Жизни"
summary: "Build the desired branch in Древо Жизни and verify the filtered people and attached objects before saving a separate local data file."
kind: "platform"
scope: {"platforms": ["Древо Жизни"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "AGELONG-TREE-FILTERED-BRANCH-SAVE-01", "text": "The filtered people table defines who goes into the saved file."}]
handoff: []
checked: "2026-12-11"
checked_basis: "read 2026-12-11"
capabilities: {"browse": ["Древо Жизни 6 desktop program documentation"], "local_script": [], "extensions": [], "data_transfer": ["export"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 651}
---

# Save a selected family branch from Древо Жизни

Use this in Древо Жизни 6 when you need a separate native data file for a branch. The filtered people table defines who goes into the saved file.

## Select the branch

According to the author’s workflow, build the tree from the person anchoring the desired branch before filtering the people table [S1†] [S2].

In version 6, collapse unneeded branches, then enable **Присутствуют в древе** in the people table. Inspect the resulting people list and check for other active filters before saving [S2 @2026-12-11] [S3 @2026-12-11].

According to the community author, build the branch you want to exclude, then use the inverse filter if the people table offers **Отсутствуют в дереве** for the displayed tree [S1†] [S3] [S4].

Check that the filtered list contains the intended people before saving the copy.

## Save and inspect the filtered copy

**Privacy gate:** <!-- privacy-gate: export --> The filtered people and their attached records go from the user’s main file into a separate file on the same device. Clear the gate in `SKILL.md` if the selection includes anyone who may be living. Identify the data and keep the new file local.

Save the filtered people as a separate local file with **Файл → Сохранить с учётом фильтров как…**. Use a distinct filename. Reopen the copy and check the intended people and associated events, documents, places and sources before relying on it [S2 @2026-12-11].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/agelong-tree-filtered-branch-save.md).

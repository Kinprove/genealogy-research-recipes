---
id: "svenska-herrgardar-estate-and-owner-search"
title: "Identify a manor or owner in Svenska herrgårdar"
summary: "Find a manor by estate or owner in Svenska herrgårdar and use its source labels and scope to verify Swedish and Finnish leads."
kind: "platform"
scope: {"platforms": ["Svenska herrgårdar"], "tasks": ["Svenska herrgårdar estate database", "Sveriges Herrgårdar owners and occupiers"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "SVENSKA-HERRGARDAR-ESTATE-AND-OWNER-SEARCH-01", "text": "A blank leaves that part of the estate’s history open."}]
handoff: ["finnish-heraldica-estate-ownership", "swedish-land-title-record-recovery", "swedish-noble-pedigree-record-recovery"]
checked: "2026-12-12"
checked_basis: "Read 2026-12-12"
capabilities: {"browse": ["Svenska herrgårdar and historical property references"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Nordic countries", "group": "Denmark, Norway, Sweden and Iceland", "order": 2030}
---

# Identify a manor or owner in Svenska herrgårdar

## Search by holding or person

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The estate name or the deceased owner’s or occupier’s surname goes to Svenska herrgårdar. Answer the privacy gate in `SKILL.md` before proceeding.

In *Ägare och brukare*, search for an estate or enter the surname of a confirmed deceased owner or occupier. Compare the period and role in each result. The project focuses on Swedish estates. Use any Finnish entries as leads and bound a Finnish miss to the sources searched [S1 @2026-12-12] [S2 @2026-12-12] [S3 @2026-12-12].

If inclusion as a *herrgård* matters, open the project’s *Definition av herrgård*. Apply its criteria to the question about this database and verify the actual holding and tenure from period records [S1] [S4].

## Read the source label before assigning an owner

A blank leaves that part of the estate’s history open. Preserve the source label with the date and role. Check the cited reference before carrying an owner or date into the evidence table. Kyläkoski reads E as Elgenstierna and identifies *Suomen kartanot ja suurtilat* as one source for Finnish holdings [S1]. Verify an E entry in the corresponding Elgenstierna pedigree and compare any Finnish lead with contemporary land or parish records [S2] [S3].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/svenska-herrgardar-estate-and-owner-search.md).

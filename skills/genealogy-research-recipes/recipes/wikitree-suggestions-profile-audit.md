---
id: "wikitree-suggestions-profile-audit"
title: "Audit WikiTree profile suggestions as a worklist"
summary: "Compare WikiTree+ suggestions within their report scope, verify the competing evidence and diagnose a stale or merged memorial link."
kind: "platform"
scope: {"platforms": ["WikiTree", "WikiTree+", "Find a Grave"], "tasks": ["Data Doctors", "suggestion status"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "WIKITREE-SUGGESTIONS-PROFILE-AUDIT-01", "text": "Resolve the specific discrepancy in your research notes before acting on the suggestion."}]
handoff: ["burial-evidence-packet", "evidence-proof-judgment"]
checked: "2026-12-09"
checked_basis: "read 2026-12-09"
capabilities: {"browse": ["public suggestions reports, public historical profiles and original records"], "local_script": [], "extensions": [], "data_transfer": ["publish"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "WikiTree and Geni", "order": 600}
---

# Audit WikiTree profile suggestions as a worklist

## Identify the report and its population

Copy the named population, the issue number and your observation date from the WikiTree+ report. Its headings distinguish reports for all profiles, an orphans challenge and a geographic population such as Ireland [S2] [S3] [S4]. According to the September 2023 explanation, grouped suggestion counts were prepared for particular reports [S1†]. Compare counts only after matching the population, issue and report generation.

## Check the profile and report on separate dates

If a recent change seems to be missing, compare the affected field on the available historical profile with the corresponding report row. According to the December 2022 and September 2023 explanations, the report lists and search data followed a database import, with the creation time varying by report [S5†] [S1†]. The public report describes removal of processed rows with a database update [S2]. Record when each view was observed and recheck after a fresh generation before judging a mismatch.

## Verify the field the report flags

Resolve the specific discrepancy in your research notes before acting on the suggestion. Read the issue description and difficulty. Open the issue-specific Help or worked example where the report provides one [S2] [S7]. According to the walkthrough, investigate each flag before changing a profile [S6†]. For a birth-date discrepancy, preserve the two values and identify the original record that can discriminate between them. The 575 report is a flag for different birth dates [S7]. Use [the proof workflow](evidence-proof-judgment.md) to judge the competing evidence.

**Privacy gate:** <!-- privacy-gate: publish --> Saving the sticker sends the deceased person's age at death and resulting category to WikiTree and makes them visible according to the profile settings. Apply the [privacy gate](../SKILL.md#privacy-gate) before saving.

For suggestion 104, **Too old** [S12 @2026-12-11], verify the birth and death dates and retain the dates the records support. According to the presenters, add the Centenarian sticker if the person reached 100 and the profile lacks the appropriate age category [S10† @2026-12-11]. Enter the verified age at death in the sticker's `age` field. The sticker assigns Centenarians at ages 100–109 and Supercentenarians at age 110 or older [S11 @2026-12-11]. Check whether issue 104 still appears after the next generation of the same report [S12 @2026-12-11].

## Trace a merged memorial link as a lead

For a report flag about a merged Find a Grave memorial, record the cited Memorial ID and follow the available public link. If you can identify a surviving ID, compare the destination memorial’s person, dates and cemetery with the profile and [burial evidence](burial-evidence-packet.md). Preserve both IDs in your research notes when available [S3] [S9]. According to the December 2025 demonstration, an unresolved memorial reference turned out to involve a merge [S8†]. Leave the link’s destination unresolved if the original or replacement memorial cannot be identified.

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/wikitree-suggestions-profile-audit.md).

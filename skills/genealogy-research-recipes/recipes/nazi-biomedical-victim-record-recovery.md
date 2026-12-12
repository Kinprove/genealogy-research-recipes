---
id: "nazi-biomedical-victim-record-recovery"
title: "Trace a victim in the Nazi-era biomedical research database"
summary: "Recover a victim profile or institution lead from the Leopoldina’s biomedical research database and use the relative-specific request if public details are insufficient."
kind: "records"
scope: {"platforms": [], "tasks": ["Nazi medical persecution", "restricted memorial profiles"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "NAZI-BIOMEDICAL-VICTIM-RECORD-RECOVERY-01", "text": "An institution pin alone leaves the person’s presence and fate open."}]
handoff: ["holocaust-register-and-survivor-list-recovery", "holocaust-testimony-source-interpretation"]
checked: null
checked_basis: null
capabilities: {"browse": ["Leopoldina historical database and institution map"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "request"], "contact": []}
router: {"section": "Records by type", "group": "Wars, persecution and displacement", "order": 4022}
---

# Trace a victim in the Nazi-era biomedical research database

## Find the person in the public database

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A name search sends the historical subject’s name and any identifying search details to the Leopoldina’s database. Apply the [privacy gate](../SKILL.md#privacy-gate) before submitting details about anyone who may be living.

Search the public victims database by name and compare the life dates before assigning a hit. Open the associated biography if available and record its cited evidence. A public miss leaves coverage open. The public set is limited to people whom the project classified as certain or highly probable victims, and the restricted set also includes unresolved cases. [S1 @2026-12-12] [S2 @2026-12-12] [S3 @2026-12-12] [S4 @2026-12-12]

## Read the institution map

Use the map legend before assigning a role to a site. Green marks institutions directly involved in medical crimes, including administrative and postmortem research sites. Blue marks institutions associated through hospitalization, detention or killing, where the database documents no medical crime. Open the institution profile and follow the person’s own record to establish any dated connection. An institution pin alone leaves the person’s presence and fate open. [S1 @2026-12-12] [S5 @2026-12-12]

## Request the data for a relative

**Privacy gate:** <!-- privacy-gate: request --> The relative’s identifiers, the requester’s identifying and contact details, and any kinship information supplied go to the Leopoldina through its relatives’ form. Apply the [privacy gate](../SKILL.md#privacy-gate) and keep the draft local until cleared.

Use the Information for Relatives form for a family member’s full available data when the public profile lacks the needed detail or when other evidence points to an unlisted relative. Keep details of the family’s sensitive research question to the minimum the form needs. Distinguish the relative’s inquiry from an application for general privileged research access. [S1 @2026-12-12] [S3 @2026-12-12] [S6 @2026-12-12]

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/nazi-biomedical-victim-record-recovery.md).

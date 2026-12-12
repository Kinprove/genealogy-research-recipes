---
id: "bordeaux-foreign-resident-register-recovery"
title: "Recover a Bordeaux-area foreign resident’s declaration"
summary: "Find a historical foreign resident’s declaration by commune and date and separate a register’s arrival details from its registration date."
kind: "records"
scope: {"platforms": [], "tasks": ["immatriculation des étrangers", "Bordeaux foreign residence"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "BORDEAUX-FOREIGN-RESIDENT-REGISTER-RECOVERY-01", "text": "The declaration date and the stated arrival date belong in separate fields."}]
handoff: ["french-departmental-record-routing"]
checked: null
checked_basis: null
capabilities: {"browse": ["Geneanet collection catalogue and historical residence register images"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Western Europe", "group": "France, Belgium, the Netherlands and Switzerland", "order": 1413}
---

# Recover a Bordeaux-area foreign resident’s declaration

Use this for a deceased foreign resident of the Bordeaux area within the historical register coverage. The declaration date and the stated arrival date belong in separate fields.

## Choose the municipality and year

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The deceased resident’s name, commune and year range go to Geneanet. Apply the [privacy gate](../SKILL.md#privacy-gate) before proceeding.

Open Geneanet’s **Catalogue des collections** and choose **Migrations** and *Registres de déclaration de résidence des étrangers à Bordeaux*. Use the collection’s own search fields. Its listed coverage is Bordeaux (1888–1934), Blanquefort (1893–1932), Pessac (1914–1937) and Le Bouscat (1893). Check the target commune before interpreting a miss under the collection’s Bordeaux title. For the city of Bordeaux, include both series in the overlap: residence declarations (1888–1913) and registration and occupation declarations (1893–1934) [S1 @2026-12-12] [S2 @2026-12-12] [S3 @2026-12-12].

## Read the dated declaration

Open the register image behind the name hit. Geneanet identifies the images as Bordeaux archives material and labels the index as AI-generated. Read the identity, nationality, occupation and stated arrival place and date. Where the form gives birth details or names parents, spouses or children, copy their stated roles and wording. Record the declaration date and the register and image locator separately [S1 @2026-12-12] [S2 @2026-12-12].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/bordeaux-foreign-resident-register-recovery.md).

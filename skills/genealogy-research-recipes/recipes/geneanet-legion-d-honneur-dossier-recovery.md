---
id: "geneanet-legion-d-honneur-dossier-recovery"
title: "Recover a Légion d’honneur dossier through Geneanet"
summary: "Use Geneanet’s Légion d’honneur collection to recover a recipient’s dossier, identify the recorded grade or dignity and route an unsuccessful search."
kind: "platform"
scope: {"platforms": ["Geneanet", "Léonore"], "tasks": ["Ordre de la Légion d’honneur", "Décorations et nominations", "Léonore dossier"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "GENEANET-LEGION-D-HONNEUR-DOSSIER-RECOVERY-01", "text": "Read officier as a grade of the order and verify any military rank separately."}]
handoff: ["french-departmental-record-routing"]
checked: "2026-12-12"
checked_basis: "Read 2026-12-12"
capabilities: {"browse": ["public platform documentation"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Western Europe", "group": "France, Belgium, the Netherlands and Switzerland", "order": 1429}
---

# Recover a Légion d’honneur dossier through Geneanet

Use this when a source names a deceased recipient of the Légion d’honneur or gives a candidate nomination, promotion or award date.

## Choose the Geneanet collection

In **Rechercher > Catalogue des collections**, choose France, then **Décorations et nominations**. Select **Ordre de la Légion d’honneur** for the Léonore-derived collection alone. Selecting the category title instead searches across its collections [S1 @2026-12-12] [S2 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The recipient's historical names and any date or place terms go to Geneanet. Keep details about anyone who may be living local and follow the Living people rule.

Search the collection using the name and supported dates or places. For a missed spelling, use the documented Premium variants option if available in the user's account. Use the documented Premium proximity option when a place is uncertain, and record the actual search radius. A search run under wider filters covers a different set of candidates [S1 @2026-12-12] [S2 @2026-12-12].

## Read the dossier and record the award level

Open the indexed dossier images. Look for civil acts, information sheets, career summaries, diplomas, letters and attestations. Keep the dossier locator with each file image and distinguish the date and source of a biographical statement from the award date [S1 @2026-12-12] [S2 @2026-12-12].

Read officier as a grade of the order and verify any military rank separately. The grades are *chevalier*, *officier* and *commandeur*. Record *grand officier* and *grand-croix* as dignities [S1] [S4].

## Route a missing dossier

Check the recipient's death date. Geneanet's dossier collection targets people who died before 1977, with gaps. Some earlier dossiers remained with the Grande Chancellerie and some material was lost. Keep the award question open after a dossier miss [S1 @2026-12-12] [S3 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The deceased candidate's historical name and any award terms go to the Grande Chancellerie archives search. Apply the Living people rule if the research concerns anyone who may be living.

For a known deceased recipient, use the Grande Chancellerie's *Liste unique des décorés* as a separate award lead. Match the authority, date and rank wording, and preserve the distinction between a list hit and a dossier. Use the [French record routing recipe](french-departmental-record-routing.md) for early published award notices when the dossier is missing [S5 @2026-12-12].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/geneanet-legion-d-honneur-dossier-recovery.md).

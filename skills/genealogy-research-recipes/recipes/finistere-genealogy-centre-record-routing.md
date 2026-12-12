---
id: "finistere-genealogy-centre-record-routing"
title: "Choose a Finistère genealogy database and recover the underlying record"
summary: "Use the Centre Généalogique du Finistère’s indexes, submitted pedigrees and specialist collections to find the appropriate historical record."
kind: "platform"
scope: {"platforms": ["Centre Généalogique du Finistère"], "tasks": ["RECIF", "BAGAD", "HORSEC", "Geneabank", "Breton paper mills"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "FINISTERE-GENEALOGY-CENTRE-RECORD-ROUTING-01", "text": "A submitted pedigree supplies a candidate family. Carry each claimed link into a dated record."}]
handoff: ["french-departmental-record-routing", "french-belgian-civil-act-extraction"]
checked: "2026-12-12"
checked_basis: "Rechecked 2026-12-12"
capabilities: {"browse": ["Centre Généalogique du Finistère", "Archives départementales du Finistère"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Western Europe", "group": "France, Belgium, the Netherlands and Switzerland", "order": 1423}
---

# Choose a Finistère genealogy database and recover the underlying record

## Choose the base by the evidence needed

A submitted pedigree supplies a candidate family. Carry each claimed link into a dated record.

According to the CompGen article, the society offers civil and parish indexes, member pedigrees and specialist starting points [S1†].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The deceased subject’s name and historical event details enter the CGF database being queried. Keep living people’s details and private family notes local.

Search the CGF’s RECIF for a deceased subject’s parish or civil act. Check the commune’s year-by-year index coverage before interpreting a miss. CGF members and members of participating Geneabank associations can use the full index. A visitor can check for leads with limited access. Carry the commune, event and date into the departmental archive’s register inventory and follow its municipal route when it directs you to a separate municipal collection [S3 @2026-12-12] [S4 @2026-12-12].

Use BAGAD for member-submitted family trees. Use HORSEC when the lead concerns a Brest convict, a Finistère military or civilian war casualty, or an early nineteenth-century conscript in the Châteaulin sector. Follow a result to the corresponding institution or original series. Treat the named HORSEC subsets as the search boundary. The CGF describes BAGAD and HORSEC as member resources [S2 @2026-12-12].

For a named Breton papermaker follow the CGF’s paper-worker genealogy resource, using each identified mill and locality to select the next parish or civil register. Verify each move before assigning an entry from another mill to the same worker [S2 @2026-12-12].

## Resolve an omitted relationship

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The deceased subject’s recorded name and locality enter the CGF court-record index. Keep living people’s details and private notes local.

If a marriage entry omits parentage or a burial leaves a child’s household uncertain, check the CGF’s separate marriage-decree and guardianship resources for series B. Read the listed spelling in the society’s index and take the court and citation to the archival record [S2 @2026-12-12].

Return the database and subset, the index coverage you checked, each documentary lead and the archival record that supports any relationship you report.

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/finistere-genealogy-centre-record-routing.md).

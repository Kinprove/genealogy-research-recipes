---
id: "florentine-catasto-household-recovery"
title: "Recover a Florentine household from the Catasto"
summary: "Find a Florence household in the 1427–29 Catasto and check the archival account for names, roles and later changes."
kind: "records"
scope: {"platforms": ["Brown’s Online Catasto"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "FLORENTINE-CATASTO-HOUSEHOLD-RECOVERY-01", "text": "Keep the coded household count separate from the roster you read in the Campione."}]
handoff: ["evidence-proof-judgment", "source-citation"]
checked: null
checked_basis: null
capabilities: {"browse": ["public source guides and historical records"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Western Europe", "group": "Italy", "order": 1477}
---

# Recover a Florentine household from the Catasto

Use Brown’s Online Catasto to locate a Florence tax household and follow its volume and page to the account in the Campioni.

## Choose the coverage and search name

Before you submit a name search or a variant query, select both Volume and Page as output fields. You need them to find the account in the Campioni.

Brown’s Online Catasto covers Florence city assessments for 1427–29 and adds family variables to the city printout data described by Brown. For a place outside the city, use Brown’s reference to the University of Wisconsin’s Florentine Domains data file as a lead. Verify the file’s availability and coverage of the specific locality before counting it as searched. [S1 @2026-12-20]

If the person you seek is missing from the index, prepare the household head’s name as a search lead. Brown codes only the first of several heads or declarers. For a household registered under “heir,” prepare the oldest heir’s first name. For a widow, the deceased husband’s given name may appear in Patronymic. Relation_to_head code 1 means the declarer was the head. Code 0 usually points to the oldest heir, so check the manuscript before assigning that role. [S2] [S3]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> For each query, review the exact first name, patronymic or family name Brown’s Online Catasto will receive, including the first declarer’s, oldest heir’s or deceased husband’s name when used. Verify search access and the scope of the returned fields. Clear every identifying value, including names of deceased people, before that submission and obtain separate permission from any living person identified. Keep the query local while destination, response scope, access or permission is unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Search Brown’s Online Catasto by the selected first name, patronymic or family name. For each hit, record the name and field as displayed and retain its Volume and Page. [S2 @2026-12-20] [S3 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> For each variant search, review the exact field and capitalized value Brown’s Online Catasto will receive, including each value in an OR query. Verify search access and the scope of the returned fields. Clear each identifying variant, including variants for deceased people, before submission and obtain separate permission from any living person identified. Keep the query local while destination, response scope, access or permission is unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

After a name miss, check Brown’s family-name list and search Brown’s Online Catasto with the exact coded variant in capitals. The search documentation available in December 2026 describes a ten-letter limit for first names, patronymics and family names. Variants can also be combined in one query, as in `Family_name = ACCIAIOLI OR Family_name = ACCIAUOLI`. Record the field and coded form for each hit. [S3 @2026-12-20]

## Read the account and cite each observation

For a household as of 1427, start with Series 1. Keep the coded household count separate from the roster you read in the Campione. Bocche totals the people listed, including the head. Compare it with the named tally in the account and record any difference. Check separately for newborns added to the original declaration in 1428–29 and people assessed while absent. Record fiscal status separately. Comment code 1 marks a person the officials did not recognize as a legitimate *bocca*. If the account is unread, report the coded total and leave the roster unresolved. [S2] [S3]

For a Brown observation, retain the coded value, Series and Stg-ID where shown. The last five digits of Stg-ID identify the household within its series. Use Volume and Page, including recto or verso, to find the Campione. The fuller coded file can give sex, age, marital status and relationship clues for unnamed subordinate members. Check the account for their names and roles and for the original wording behind Family_name values, which can record occupations or comments. Cite names and other details you read there to the Archivio di Stato di Firenze, Archivio del Catasto, Campioni, with volume and page side. Label an unread manuscript reference as a lookup lead. [S2] [S3]

## Sources

[Source bibliography and credits](../sources/florentine-catasto-household-recovery.md).

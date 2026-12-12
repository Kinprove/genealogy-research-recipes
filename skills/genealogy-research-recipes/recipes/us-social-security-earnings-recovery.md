---
id: "us-social-security-earnings-recovery"
title: "Reconstruct employment from U.S. Social Security earnings records"
summary: "Request itemized Social Security earnings and use reporting periods, coverage and employer addresses to test an employment timeline."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "US-SOCIAL-SECURITY-EARNINGS-RECOVERY-01", "text": "Treat the first earnings entry as the first reported earnings in the record you have."}]
handoff: ["us-social-security-application-recovery", "city-directory-observation-workflow"]
checked: null
checked_basis: null
capabilities: {"browse": ["public catalogues, guides and historical records"], "local_script": [], "extensions": [], "data_transfer": ["request"], "contact": []}
router: {"section": "United States", "group": "People, vital and church records", "order": 2759}
---

# Reconstruct employment from U.S. Social Security earnings records

Treat the first earnings entry as the first reported earnings in the record you have.

## Request the itemized statement

**Privacy gate:** <!-- privacy-gate: request --> The request sends the earner’s identifiers, the requester’s contact information and any applicable proof of death, relationship or authority to the Social Security Administration. Clear the gate before sending and keep identifiers and the response in private local files.

Use Form SSA-7050-F4 to request an itemized statement. Enter the years needed for the employment question and choose the itemized product for employer names and addresses. Use the record to investigate jobs during a documented census gap. [S1 @2026-12-12] [S2 @2026-12-12]

For a deceased earner, check which eligibility category applies under the form. It lists estate representatives, eligible survivors and qualifying people with a material interest. Include proof of death and the relationship or authority required for the selected route. [S2 @2026-12-12]

## Date reported earnings and missing periods

Put the first paid period in the chronology and retain earlier work supported by separate evidence. Use the reporting unit shown in the record. SSA collected employer reports quarterly through 1977, subject to reporting limits. [S1] [S3]

For a gap involving self-employment, check whether that kind of work was covered in the year at issue. SSA first collected earnings for covered nonfarm self-employment in 1951, with exceptions for professional groups. Coverage expanded to self-employed farmers and certain professionals in 1955. [S1] [S3]

Put separate employer entries and any separately reported self-employment on the same timeline. Two employers' wages in the same quarter can reflect concurrent jobs or a change within the quarter. Use dated records outside the statement to test the overlap and establish the purpose of any direct payments. [S1] [S3]

## Resolve the employer and worksite

Compare the reported employer’s name and address with period directories or other records for the candidate workplaces. In Estes’s account, the company’s listed address and the known plant where the employee worked were in different cities. Record the address listed by SSA and leave the actual worksite open until dated evidence places it. [S1] [S2]

## Handoffs

- [us social security application recovery](us-social-security-application-recovery.md)
- [city directory observation workflow](city-directory-observation-workflow.md)

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/us-social-security-earnings-recovery.md).

---
id: "us-social-security-application-recovery"
title: "Recover a U.S. Social Security application for a birthplace or parent clue"
summary: "Choose between a Social Security death index, Numident extract and original SS-5 when researching a deceased person’s birth or parents."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "US-SOCIAL-SECURITY-APPLICATION-RECOVERY-01", "text": "A miss in a Social Security death index leaves the person's death and application history open."}]
handoff: ["usa-immigration-search-recovery", "historical-place-name-resolution", "maiden-name-recovery"]
checked: null
checked_basis: null
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["request", "third-party-tool"], "contact": []}
router: {"section": "United States", "group": "People, vital and church records", "order": 2730}
---

# Recover a U.S. Social Security application for a birthplace or parent clue

A miss in a Social Security death index leaves the person's death and application history open.

## Contents

- Identify which record you found
- Search the National Archives’ NUMIDENT files
- Interpret the first three digits
- Recover a missing birthplace
- Read the original application
- Interpret an OA-C790 response
- Request the document
- Appeal a withholding
- Handoffs

## Identify which record you found

Distinguish a death extract from an application or claim entry. The National Archives' 1936–2007 NUMIDENT series describes a selection based on verified death or the age the applicant would have reached at the cutoff. SSA death information depends on reports reaching the agency. Record which series you searched and pursue other death evidence after a miss [S3 @2026-11-20] [S4 @2026-11-20].

If SSA cannot supply the original SS-5, use the Numident application entry as a fallback, following Russell’s advice from the available excerpt [S30 @2026-12-12]. Cite it as an electronic extract of application data [S34 @2026-12-12]. Use the original photocopy when the handwritten signature matters [S31 @2026-12-12]. SSA says many extracts for people born in 1910 or earlier are abbreviated and can omit parent names or birthplace [S2 @2026-12-12] [S22 @2026-12-12]. Leave the corresponding fields on the original SS-5 open when the extract omits them.

Use an existing MyHeritage U.S. Public Records Index hit to prepare a name query for the same person in the separate SSDI collection [S26 @2026-12-11] [S27 @2026-12-11]. Confirm the person's death from other evidence before submitting the query.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Identify the name and dates that would go to MyHeritage. Answer the privacy gate in `SKILL.md` before submitting the search. Confirm the subject is deceased and send only the terms needed for the lookup.

For a confirmed deceased person, search the [U.S. Social Security Death Index (SSDI) on MyHeritage](https://www.myheritage.com/research/collection/us-social-security-death-index-ssdi/colid-10002) and open any candidate entry in the free collection before considering a paid subscription [S5 @2026-11-21] [S6 @2026-11-21].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Identify the deceased subject’s name and any dates that would go to FamilySearch. Answer the privacy gate in `SKILL.md` before submitting only the terms needed for the lookup.

If MyHeritage yields no usable entry, try the [FamilySearch United States Social Security Death Index](https://www.familysearch.org/en/search/collection/1202535) with a free sign-in. Count matching entries derived from the same SSA Death Master File record once [S6 @2026-11-22] [S7 @2026-11-22] [S8 @2026-11-22] [S9 @2026-11-22].

When a state death-index entry gives a county but no town, compare its death date with the date in the candidate’s SSDI entry [S48]. Keep any county of death and county of residence under their own labels, as in Kentucky’s Deaths Database [S49]. If the dates agree and the other identifiers fit, record any more specific SSDI locality with its field label [S8]. Treat a last-residence locality as a residence lead and a lump-sum death payment locality as the recorded payment destination [S50]. Leave the town of death open until a death record establishes it.

When a later death is missing from the SSDI, compare the death date with the collection’s last update. FamilySearch labels its SSDI current as of February 28, 2014 [S8 @2026-12-12]. The gap in access to later deaths reported in the available excerpt from Russell’s post [S46† @2026-12-12] can persist after the three-calendar-year restriction. That restriction limits Department of Commerce disclosure of Death Master File entries to certified recipients during the period beginning on the date of death [S47 @2026-12-12].

If you know a DNA match’s parents by name, search the [FamilySearch NUMIDENT index](https://www.familysearch.org/en/search/collection/5000016) separately for each confirmed deceased parent [S44 @2026-12-12]. Following the example reported in the supplied excerpt from Russell’s post [S43† @2026-12-12], review every entry that fits each parent’s identity. Record the father’s name and mother’s maiden name as fully as the entries give them [S44 @2026-12-12]. Use those names as grandparent leads and leave any gaps open.

Compare the SSDI birth date with independently recorded dates [S19]. The SSDI draws on the Death Master File [S8]. SSA extracted that file from Numident, which recorded birth dates from SS-5 applications [S20] [S21]. Check the original application for who supplied the date before attributing it to the applicant. Count a date carried from the application into the index only once.

When an early file is missing, check the person’s occupation and work dates, following advice from the available excerpt [S16]. Number assignment began for workers in covered employment in November 1936 [S13]. The 1950 amendments extended coverage to qualifying farm and domestic workers. If the person’s work was initially excluded, look for a later covered job and keep the application date open [S14].

## Search the National Archives’ NUMIDENT files

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Identify the deceased applicant’s name and dates or the deceased parent’s name that would go to Access to Archival Databases (AAD). Answer the privacy gate in `SKILL.md` and use only confirmed deceased people’s details. Keep full Social Security numbers in the user’s private research files.

If AAD’s fielded search is accessible and the deceased applicant’s name is uncertain, use the parent-name search from the available excerpt [S17 @2026-11-22]. In the NUMIDENT Application Files, enter a confirmed deceased parent’s name in the field for the father’s name or mother’s maiden name. Start with the file for the applicant’s likely surname, or search across the surname files if it is unknown. Compare the applicant’s birth date and birthplace with known details before using the extract as a lead to the original SS-5 [S18 @2026-11-22].

If AAD is accessible, search the NUMIDENT Death Files for the confirmed deceased subject. Compare the birth and death dates with known details and retain any Social Security number privately [S18 @2026-11-22]. Use the Residence ZIP Code to find a candidate locality for the last residence, following the example from the available excerpt [S17 @2026-11-22]. Match it against a ZIP reference for the record’s period. The Death Payment ZIP Code tracks where SSA sent the death payment. Keep the place of death open until other evidence establishes it [S18 @2026-11-22].

## Interpret the first three digits

Establish when the deceased person’s Social Security number was first assigned before reading its area number. Before centralized issuance in 1972, the first three digits generally reflected the state of issuance. From centralized issuance in 1972 through June 24, 2011, they generally reflected the state associated with the ZIP code of the application’s mailing address. Skip geographic inference for numbers assigned on or after June 25, 2011, when SSA began randomizing assignments [S10] [S11] [S12]. Treat an earlier state as a search lead and verify residence from a separate record. During initial registration, some employees received area numbers tied to their employer’s headquarters even when they worked elsewhere [S11].

## Recover a missing birthplace

Use the original SS-5 for a deceased immigrant if the extract gives no birthplace or only a broad label. Read the exact locality wording and the application's date and compare it with passenger, naturalization or civil records before assigning a village. An application can identify a place to test, including when there is no death-index hit [S1] [S2] [S3].

Read the birthplace fields and instructions on the edition in hand. The historical SS-5 reproduced in a 1977 congressional hearing directs applicants born abroad to enter their country [S23]. The December 2024 edition provides separate fields for city and state or foreign country [S24].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Identify the census provider and the deceased parents’ names and any dates or places you would send to it. Answer the privacy gate in `SKILL.md` before submitting the minimum search terms. Keep the SS-5 and Social Security number in the user’s private research files.

If the SS-5 gives only the country and names the parents, search a census from that country for the household before emigration. Use the confirmed deceased parents’ names and check the applicant’s age and family in candidate households before using a census locality as a birthplace lead [S19] [S25].

## Read the original application

Read the field labels on the SS-5 edition in hand. Record the application date, stated age, race or color as recorded, and signature where the edition provides them. Keep a separate birth-name entry distinct from the name used when applying and from the mother’s maiden name [S31] [S33].

On an early SS-5, look for the employer’s name and address when you need a workplace clue. Tie those fields to the application date and transcribe the applicant’s address separately [S13] [S15].

When a married surname or nickname could explain conflicting names, compare the original SS-5’s recorded name, birth date, parents’ names and address with the candidate records. Compare addresses as of their dates. Keep the identities open when the name difference is plausible but the other fields give insufficient or conflicting evidence [S13] [S15].

Check who supplied the birth and parent details. If the employer prepared the SS-5 from employee records, account for that intermediate source even if the applicant signed the form [S31].

Treat the named parents as reported relationships and verify them with independent evidence when parentage is the question. Russell describes a self-reported SS-5 that named grandparents as parents [S31].

When the mother’s own vital records are missing, read a deceased child’s SS-5 for the mother’s recorded name and the child’s birth date and birthplace [S13]. Use that date and place as a lead to the mother’s residence around the birth [S45]. Keep her residence open until other evidence places her there.

When an SS-5 and a family account name different men as the father, carry the SS-5 candidate into the autosomal DNA analysis and keep the family account’s candidate in play if plausible [S41]. Compare the relationships each plausible candidate predicts with existing autosomal matches you have permission to analyze locally. Leave biological paternity open if the matches cannot distinguish the candidates [S42].

When a parent’s name is missing from an SS-5 returned under FOIA, check for redaction, following the warning from the available excerpt [S28 @2026-12-11]. SSA can withhold a parent’s name even when the applicant is deceased [S2 @2026-12-11]. Look for an exemption notation on the copy [S29 @2026-12-11]. Record a confirmed redaction as withheld. If the reason is unclear, record the name as unavailable in the released copy and leave open what was entered on the application.

## Interpret an OA-C790 response

If SSA returns OA-C790 in response to an SS-5 request, identify the record as a Request for E/R Action [S33]. Note whether SSA supplied a copy of that form or an extract of its contents. When the notation says the SS-5 went to “PC” with a claim, record it as a transfer to the Payment Center and preserve any date given, following the example from the available excerpt of Russell’s post [S30].

If the transfer is documented and the original is unavailable, allow for routine claim-file disposal. SSA says it ordinarily destroys claim files several years after the final decision and can sometimes recall a file from storage [S35 @2026-12-12]. Leave the original’s survival unresolved when the only evidence is a transfer notation.

Check the returned OA-C790 for the name, birth date and place, application date and parents’ names, following the example from the available excerpt [S30]. Read each date in context. The archived OA-C790 has a claim type beside its application date [S33]. Keep a date for the claim separate from the SS-5 filing date. Leave open what the original application recorded when the OA-C790 omits a parent.

## Request the document

**Privacy gate:** <!-- privacy-gate: request --> Identify the subject’s name, dates, any Social Security number and proof of death that would go to SSA, along with the requester’s contact and any mailed payment details. Identify any parents’ proof and minimize living relatives’ details. Clear the gate in `SKILL.md` before sending. Keep identifiers and returned copies in the user’s private research files.

Request the original SS-5 from SSA for the confirmed deceased applicant through its deceased-person FOIA route. Select the original application rather than the Numident extract when the original fields are needed. Check SSA’s current requirements for proof of death and release of parent names before submitting the minimum identifiers [S2 @2026-12-11]. Use the Social Security number from an SSDI entry you have matched to the applicant [S19 @2026-12-11] [S22 @2026-12-11]. Form SSA-711 also has a no-number option [S22 @2026-12-11].

Check the applicant’s release eligibility under SSA’s current policy. SSA ordinarily needs acceptable proof of death for a deceased applicant and accepts extreme age of more than 120 years as a separate basis [S31 @2026-12-12] [S2 @2026-12-12]. For a recent death, distinguish the request for an SS-5 from a request for death information. SSA’s three-calendar-year rule under FOIA Exemption 3 concerns death information [S36 @2026-12-12].

Include acceptable proof of the applicant’s death when SSA needs it. Use a public death record, an obituary that identifies the applicant, or another proof allowed by SSA, such as a funeral director’s statement or a coroner’s report [S31 @2026-12-12] [S2 @2026-12-12] [S38 @2026-12-12].

Support a request for the parents’ names with acceptable proof of each parent’s death or written consent if neither applicant-age exception applies [S31 @2026-12-12] [S2 @2026-12-12]. Under SSA’s published policy, those exceptions apply when the applicant is at least 100 years old and SSA has acceptable proof of the applicant’s death, or when the applicant is more than 120 years old [S2 @2026-12-12].

For a mailed request, complete the current SSA-711 and use the mailing directions on the form. Make a check or money order payable to the Social Security Administration, or use SSA-714 for credit card payment [S31 @2026-12-12] [S22 @2026-12-12]. Check the fee before paying. SSA lists $23 for the SS-5, $22 for a Numident extract, and $10 per record for optional certification [S2 @2026-12-12] [S22 @2026-12-12] [S37 @2026-12-12].

For an online request, follow the deceased-person link on SSA’s FOIA request page to PAL [S2 @2026-12-12]. Sign in there and enter the requester’s own contact details. If PAL shows **Decedent SS-5** as a request type, choose it and put the deceased applicant’s identifiers in the record request [S31 @2026-12-12] [S39 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Identify the requester’s billing and payment details that would go to the U.S. Treasury’s payment service. Clear the privacy gate in `SKILL.md` before entering them.

If PAL redirects the request to Pay.gov, confirm the record type and amount before entering payment details [S31 @2026-12-12] [S39 @2026-12-12]. Pay.gov processes payments on behalf of federal agencies [S40 @2026-12-12].

## Appeal a withholding

Privacy can be grounds for denying an SS-5 request, according to Russell’s warning in the supplied excerpt [S51† @2026-12-12] and SSA’s disclosure policy [S2 @2026-12-12]. For such a denial, record the stated reason as a disclosure decision and leave the application’s existence and contents open unless the reply establishes them. Record a no-records determination only when SSA says its search did not locate the application [S29 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: request --> Identify the request tracking number, requester details and any supporting evidence on the applicant or parents that would go to SSA with the appeal. Clear the gate in `SKILL.md` before sending the minimum needed.

If there is a basis to challenge a confirmed SS-5 redaction, follow Russell’s advice from the available excerpt and submit a written FOIA appeal [S30 @2026-12-12]. Identify the determination, tracking number and disputed withholding, and include relevant supporting evidence. SSA must receive the appeal within 90 calendar days of the determination, or the requester must transmit it within that period if filing electronically [S32 @2026-12-12].

## Handoffs

- [usa immigration search recovery](usa-immigration-search-recovery.md)
- [historical place name resolution](historical-place-name-resolution.md)
- [maiden name recovery](maiden-name-recovery.md)

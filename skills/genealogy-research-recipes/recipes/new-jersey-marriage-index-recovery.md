---
id: "new-jersey-marriage-index-recovery"
title: "Follow a New Jersey marriage index entry to the underlying record"
summary: "Decode New Jersey marriage index numbers and place fields, then route the underlying certificate by marriage year."
kind: "records"
scope: {"platforms": ["myheritage"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "NEW-JERSEY-MARRIAGE-INDEX-RECOVERY-01", "text": "Keep the application date separate from the date of the marriage."}]
handoff: ["missing-marriage-jurisdiction-search", "us-vital-registration-coverage", "myheritage-historical-record-search"]
checked: null
checked_basis: null
capabilities: {"browse": ["public finding aids and record catalogues"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "request"], "contact": []}
router: {"section": "United States", "group": "People, vital and church records", "order": 2640}
---

# Follow a New Jersey marriage index entry to the underlying record

Use this recipe when a New Jersey marriage from 1915 onward has an index hit or a probable year. Keep the application date separate from the date of the marriage. For a search that still lacks a candidate jurisdiction, use [missing marriage jurisdiction search](missing-marriage-jurisdiction-search.md). For collection filters and failed searches in MyHeritage, use [MyHeritage historical record search](myheritage-historical-record-search.md).

For a 1904–1909 bride index hit, start at [Decode the image by period](#decode-the-image-by-period).

For a colonial-era marriage, start at [Recover a colonial bond](#recover-a-colonial-bond).

## Recover a colonial bond

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The historical spouses’ names and any dates or counties entered go to the New Jersey Department of State’s archive search portal.

Search the State Archives’ Colonial Marriage Bonds database from its genealogical collections guide. It covers the Marriage Bonds and Licenses series (SSTSE036, cataloged as 1711–1795) and includes some early deed-book marriages [S6 @2026-12-11], [S14 @2026-12-11]. Copy the names, any indexed residence counties and the record locator. Follow a deed-book hit to the deed book. For a bond or license, use any listed liber and page with the SSTSE036 reel list [S13 @2026-12-11], [S14 @2026-12-11].

Keep the marriage search open after a miss. Only a minority of colonial New Jersey marriages used the bond procedure. Search church marriage registers for the couple [S13], [S15].

Record an indexed bond date as a filing-date lead. Include dates before the filing when you search church registers for the ceremony [S13], [S15].

If either party was under 21 and the license was governed by the 1719 marriage act, read the underlying bond for references to consent. Look for the separate written consent certificate in the provincial Secretary’s Office records. Record whether the signer acted as a parent, guardian or other caregiver [S13], [S16].

**Privacy gate:** <!-- privacy-gate: request --> The colonial record locator, the spouses’ identifying details and the applicant’s order details go to the New Jersey Department of State’s archival reproduction service.

To order a copy of a colonial bond, start from Search the Collections on the State Archives’ Reproduction Services page. Keep the bond locator with the order [S13 @2026-12-11], [S17 @2026-12-11], [S18 @2026-12-11].

## Check both spouse indexes

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Names and approximate marriage years of the spouses go to MyHeritage.

Search the New Jersey Marriage Licenses index in MyHeritage for each spouse separately if a combined search fails or only one person is shown. Compare the underlying bride and groom index images where they survive. Keep variant-spelling rows together as possible duplicates until the year, file number and original record settle whether they describe one marriage [S1], [S2].

Transcribe each date under its own field label. If MyHeritage shows a license application date, use it as an application date. Establish the ceremony date from the underlying record [S1], [S2].

## Decode the image by period

For a 1904–1909 bride index hit, copy both spouses’ indexed names and the year. Keep the State File Number in its two printed parts [S10], [S11]. Read the first two digits as the volume and the remaining two or three as the certificate number [S11].

For 1915–1919, retain the whole State File Number with the marriage year. Read its first two digits as the volume and the last three as the certificate number. Keep the year because the certificate number resets. Those index images omit the place code. Confirm the place in the underlying record [S1], [S3], [S4].

For 1920–1929, read the two-digit place code as a county code. For 1930–1964, keep the original code and take its first four digits for the place key. For 1965–1984, use the four digits as printed. MyHeritage’s collection announcement identifies a key for some codes. If the code is unresolved, leave the place provisional until you read the original. From 1985, read the field as an abbreviated place name [S1].

## Route the underlying record

For 1904–1909, select the reel in the New Jersey State Archives’ 1901–1909 guide by marriage year and groom’s surname, even when the hit is in the bride index [S6 @2026-12-11], [S11 @2026-12-11], [S12 @2026-12-11]. Keep the State File Number with the reel locator and compare its two parts with any volume and certificate numbers shown on the record [S10 @2026-12-11], [S11 @2026-12-11].

For 1915–1929, start with the marriage year and groom’s surname in the State Archives reel guides. For marriages through 1950 use the New Jersey State Archives holdings route. From 1951, use the Department of Health as custodian. For 1951–1957 also check the State Archives’ in-person microfilm and available bride indexes [S1 @2026-11-22], [S3 @2026-11-22], [S4 @2026-11-22], [S5 @2026-11-22], [S6 @2026-11-22], [S7 @2026-11-22].

**Privacy gate:** <!-- privacy-gate: request --> The spouses’ identifying details and any required proof from the applicant go to the New Jersey office selected in the preceding step.

Prepare a copy request for the underlying marriage record using the receiving office’s instructions. For a recent state record check the exact ceremony date, city and both names before submitting, and check identity and eligibility requirements for the kind of copy sought [S6 @2026-11-22], [S7 @2026-11-22], [S8 @2026-11-22], [S9 @2026-11-22].

Read the marriage record for the marriage date and place, spouses’ full names, residences, birth details, occupations, prior marital status and any recorded details of their parents [S1], [S10], [S11]. Record any stated age in its own field [S10]. Mark any missing fields individually.

## Return packet

Return the index and image locator, each spouse search you ran, literal and interpreted codes, dates by event, receiving office, any certificate reel identified, and the original or outstanding access step.

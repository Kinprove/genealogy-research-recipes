---
id: "us-invention-patent-recovery"
title: "Recover a U.S. invention patent or published application"
summary: "Follow a name, keyword, patent number or Gazette entry to the U.S. document and verify the names and roles it records."
kind: "platform"
scope: {"platforms": ["USPTO Patent Public Search"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "US-INVENTION-PATENT-RECOVERY-01", "text": "A name or keyword miss leaves an early grant lead open."}]
handoff: ["evidence-proof-judgment", "source-citation"]
checked: "2026-12-20"
checked_basis: "Retrieved 2026-12-20"
capabilities: {"browse": ["public source guides and historical records"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "United States", "group": "Land, courts, law and government", "order": 3339}
---

# Recover a U.S. invention patent or published application

Start with the exact spelling or number in your lead. Use the patent or published application to check the document type, identifier and names as printed.

## Search Patent Public Search Basic

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the official MyUSPTO registration page and the exact identifying fields and account response scope. The account holder must authorize the account creation and clear every identifying field before entering it. Keep the registration pending if the destination, exact return scope, access or permissions remain unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the official USPTO sign-in destination, account permission and exact return scope. The account holder signs in through their own session after approving that specific access. Keep the research local if access, data scope or permissions remain unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

The USPTO FAQ dates the Patent Public Search account requirement to December 4, 2026. If the account holder needs an account, have them create their own USPTO.gov account after reviewing the verified registration scope and granting specific approval. Once the separate sign-in checkpoint is clear, have the account holder sign in to Patent Public Search through the verified provider. [S1 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Clear the exact formatted grant or published application number and all identifying data in the lookup for submission to USPTO Patent Public Search Basic. Also obtain permission from each living person the submitted data identify. Verify the destination, access and exact return scope for the document type sought. Keep the lookup local if any check remains unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

In Basic Search, pad a short utility grant number to seven digits with leading zeros, as in `123456` → `0123456`. Utility grant numbers greater than 10 million use eight digits. For design and plant grants, the guide counts the `D` or `PP` prefix in place of one digit. For a published application, use 11 digits and insert any needed zeros after the four-digit publication year. Enter the formatted number in **Quick Lookup** and select **Search**. Check the returned identifier and document type. [S2 @2026-12-20] [S3 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> For each query, clear both inventor-name words and all other identifying data for submission to USPTO Patent Public Search Basic in the Inventor Name fields. Also obtain permission from each living person the submitted data identify. Verify the destination, access and exact return scope, including the records the selected field can return. Keep the query local if any check remains unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> For each query, clear the exact spelling or keyword in each box and all other identifying data for submission to USPTO Patent Public Search Basic in the Everything fields. Also obtain permission from each living person the submitted data identify. Verify the destination, access and exact return scope across the searched databases. Keep the query local if any check remains unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

For a two-word inventor name, choose **Inventor Name** in both field menus and select **AND**. Enter one name word in each box and select **Search**. Check that both words belong to the same inventor on the document. For a spelling or keyword lead without a number, choose **Everything** to search the indexed fields across the three databases. Set **AND** if two words must occur in the same record. Enter one search word per box and select **Search**. [S2 @2026-12-20] [S3 @2026-12-20]

USPAT has full text for most grants from 1971 onward and limited data back to 1790. USOCR supports limited field-specific searching for 1836–2000 and has sparse earlier data back to 1790. US-PGPUB has searchable full text for published applications from March 2001 onward. A name or keyword miss leaves an early grant lead open. Log the query, field and database, then check the USPTO searchable indexes for that field. Verify whether the particular grant’s inventor name is indexed before drawing a conclusion from the miss. If you find the grant number, move the lead to the Quick Lookup step. [S1 @2026-12-20]

Use **Preview** to screen the front page, **PDF** to inspect all pages and **Text** to read the HTML view. Check the identifier and document type across the views you use. If the front page leaves a role unstated, check the same document’s PDF. Leave full-document inspection pending if the PDF is unavailable. [S3 @2026-12-20] [S1 @2026-12-20]

Transcribe each name under its printed role. Keep inventor, applicant and assignee in separate fields. Record the document number, the view and the pages you actually read. Keep the lead’s spelling and source type in separate fields from your transcription. Leave the spelling open if it is illegible and the lead’s source type open if its citation or entry fails to identify it. [S3] [S1]

## Recover a grant number from the Official Gazette for Patents

Choose the Gazette issue by date. The issue-date links cover the latest 52 weeks, and the download collection begins on July 2, 2002. Verify online availability issue by issue for January 1995 through July 1, 2002. In a weekly issue, browse the patent listings by type or classification and look for the patentee’s name where the issue provides that route. Record the issue and the listings you actually inspected. [S4 @2026-12-20]

For a pre-1995 issue, check the exact date against the USPTO Public Search Facility’s nearly complete physical run in Alexandria, Virginia, from January 1872 through September 2002. Confirm that the target issue is present before interpreting a miss. [S4 @2026-12-20]

The December 1, 2026 Gazette entry headed `US 12,817,861 B1` supplies `12817861` as the grant-number lookup candidate and lists `19/565,399` separately as the filing application number. It lists the individuals separately from Anthropic, PBC, which appears under both `Assigned to` and `Filed by`. Preserve the Gazette’s labels. Quick Lookup retrieval remains unverified for this example. If you recover the grant, compare its number, title and issue date with the Gazette entry. [S5] [S3]

## Sources

[Source bibliography and credits](../sources/us-invention-patent-recovery.md).

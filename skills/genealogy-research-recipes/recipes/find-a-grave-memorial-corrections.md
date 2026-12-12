---
id: "find-a-grave-memorial-corrections"
title: "Correct a Find a Grave memorial or request its management"
summary: "Send evidence-backed Find a Grave corrections and route management requests to the right recipient."
kind: "platform"
scope: {"platforms": ["Find a Grave"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "FIND-A-GRAVE-MEMORIAL-CORRECTIONS-01", "text": "Select the correction or management action from the memorial itself."}]
handoff: ["burial-evidence-packet"]
checked: "2026-11-18"
checked_basis: "Read 2026-11-18"
capabilities: {"browse": ["public catalogues, documentation and historical records"], "local_script": [], "extensions": [], "data_transfer": ["publish", "request", "link", "upload"], "contact": ["contact"]}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 610}
---

# Correct a Find a Grave memorial or request its management

Select the correction or management action from the memorial itself. Capture its ID and the evidence behind the proposed change before using the site workflow.

## Contents

- Suggest a correction to the manager
- Check a sent suggestion
- Find suggestions for memorials you manage
- Link existing family memorials
- Add a document image to a memorial
- Add grave GPS from a headstone photo
- Read a contributor’s relationship
- Request management of a relative’s memorial
- Receive transfer requests as a manager
- Transfer a memorial you manage
- Report a duplicate memorial

## Suggest a correction to the manager

Identify the current manager in the credits at the bottom of the memorial. A transfer can put a different member in charge of edits. Record the creator credit as authorship of the initial entry. [S7 @2026-12-11], [S16 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: contact --> A message about the original entry shares the requester’s account, the memorial ID and the research question with Find a Grave and the original contributor. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending.

For a question about what the original entry was based on, contact the credited creator only through a Find a Grave messaging route the requester already has under the [Living people rule](../SKILL.md#living-people).

**Privacy gate:** <!-- privacy-gate: publish --> The proposed memorial changes and any evidence included go to Find a Grave and the manager and may become public if accepted. Screen living-person details through the [privacy gate](../SKILL.md#privacy-gate) before sending.

Open **Suggest Edits** on the memorial. Fill in the affected fields and use **Save Suggestions** to send the proposed changes to the manager. Keep the proposed fact, evidence and submission status distinct from the memorial’s displayed content. [S1 @2026-11-18], [S2 @2026-11-18]

For a GPS correction, enter the grave marker’s latitude and longitude as signed decimal degrees, following Nicole Dyer’s example from the available excerpt. [S20† @2026-12-12] Verify that the coordinates point to the marker before selecting **Save Suggestions**. [S7 @2026-12-12], [S21 @2026-12-12]

Use the optional note to tell the manager what evidence supports the proposed change. [S2 @2026-12-11]

## Check a sent suggestion

Before resubmitting, open **Suggested Edits** from **Contribute** or from the pencil icon. Choose **Suggestions I’ve Sent** and locate the edit by memorial ID under **More options**. Check its status there. [S7 @2026-11-22], [S8 @2026-11-22]

The tutorial example from the available excerpt starts at **Contribute**. [S6]

## Find suggestions for memorials you manage

In **Suggested Edits**, choose **Suggestions for Me** for proposed changes awaiting your review. Use **More options** to narrow that queue by memorial, cemetery, suggester or submission date. [S17 @2026-12-11]

The demonstration from the available excerpt shows the sent and received queues under **Suggested Edits**. [S15†]

## Link existing family memorials

**Privacy gate:** <!-- privacy-gate: link --> The relatives’ memorial IDs and the asserted relationship go to Find a Grave and, for suggested edits, to the memorial manager. A supplied marriage year goes to the same recipients. Saved or accepted links can be visible on both memorials. Apply the [privacy gate](../SKILL.md#privacy-gate) before saving or submitting.

For a supported parent or spouse relationship, copy the destination **Memorial ID** from its burial details. On the memorial to update, open **Edit** if you manage it or **Suggest Edits** if someone else manages it. Enter that ID in the appropriate parent or spouse field under **Family Members**. Use **Save Changes** on a memorial you manage or **Save Suggestions** to send the link to the manager. [S4 @2026-11-22], [S5 @2026-11-22], [S7 @2026-11-22]

When linking a spouse, enter the documented marriage year with that spouse’s link in **Family Members**. Find a Grave uses those years to order multiple spouse links. [S5 @2026-12-11]

To show children on a parent’s memorial, enter the parent’s ID on each child’s memorial. Find a Grave displays the link on the parent’s memorial once the child’s memorial links to it. A single spouse link appears on both spouses’ memorials. [S5 @2026-11-22]

## Add a document image to a memorial

**Privacy gate:** <!-- privacy-gate: upload --> The document image, any caption and the contributor’s profile name go to Find a Grave and can be visible to memorial viewers. Review the image and caption for living people’s details under the [privacy gate](../SKILL.md#privacy-gate) before uploading.

For a relevant document image you have permission to publish, open **Add Photos** on the memorial. Select the image, choose **Other** as the photo type and select **Add**. [S9 @2026-11-22], [S10 @2026-11-22]

If the image supports a correction to a field on someone else’s memorial, follow the [suggestion workflow](#suggest-a-correction-to-the-manager) for that change.

## Add grave GPS from a headstone photo

**Privacy gate:** <!-- privacy-gate: upload --> The headstone photo, its embedded grave coordinates and the contributor’s profile name go to Find a Grave. Memorial viewers can see the photo and grave location, which can reveal where the photographer stood. Screen the photo for living people’s details and apply the [privacy gate](../SKILL.md#privacy-gate) before uploading.

For a memorial missing GPS, take a headstone photo at the marker with camera location tagging enabled, following Nicole Dyer’s advice from the available excerpt. [S20† @2026-12-12] Use **Add Photos** on the memorial’s web page and select the image with its GPS tag intact. Choose **Grave**, check any displayed pin against the marker’s location and select **Add**. Find a Grave displays a pin during upload when the coordinates fall within the cemetery and uses the photo’s GPS to add the grave location to the memorial. [S9 @2026-12-12], [S21 @2026-12-12]

## Read a contributor’s relationship

For transfer eligibility, Find a Grave’s guidelines list first cousins, including adoptive, step and in-law equivalents. Record a displayed cousin relationship as the contributor’s claim and leave the degree unspecified if the label gives none. [S3 @2026-12-11], [S13 @2026-12-11]

Find a Grave shows a privacy note to the contributor and hides a private relationship from other members. When extracting a memorial that withholds the relationship, leave the exact kinship unspecified. [S13 @2026-12-11], [S14 @2026-12-11]

## Request management of a relative’s memorial

### Check the recent-death route first

Count the window from the date of death. For non-famous memorials added after January 11, 2022, Find a Grave treats deaths within the past year as recent. If the creator is outside the site’s transfer guidelines, other viewers see a limited memorial for the first three months after death. [S13 @2026-12-11], [S14 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: request --> The requester’s account, the deceased person’s memorial ID and the requester’s relationship go to Find a Grave. Review who can see the new manager and the relationship under the [privacy gate](../SKILL.md#privacy-gate) before submitting.

If **Manage** is available and the requester qualifies under the site’s transfer guidelines, select **Manage** on the memorial and enter the requester’s relationship to take on management. The option can remain available for up to a year after death, including after the limited view ends. Keep the relationship display private. [S13 @2026-12-11], [S14 @2026-12-11]

### Choose the standard route by manager

**Privacy gate:** <!-- privacy-gate: contact --> The requester’s relationship and reason go through Find a Grave to the memorial manager. Apply the [privacy gate](../SKILL.md#privacy-gate), including the Living people rules.

For a member-managed memorial, open **Suggest Edits** and use **Contact Manager** to request transfer, after checking the site’s transfer guidelines for the relationship. Give the relationship and reason through that route. [S1 @2026-11-18], [S3 @2026-11-18]

**Privacy gate:** <!-- privacy-gate: request --> The account and selected memorial ID go to Find a Grave. Apply the [privacy gate](../SKILL.md#privacy-gate) before submitting.

For a non-famous memorial managed by Find a Grave itself, use **Request to Manage** from **Suggest Edits**. Keep the two routes distinct when deciding where to make the request. [S3 @2026-11-18]

### Follow up on a transfer request

For an unanswered correction, [check the sent suggestion](#check-a-sent-suggestion). For a transfer you qualify for, keep a copy of the request you sent through **Contact Manager**. [S3 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: request --> The requester’s email address and the original transfer message, including the memorial ID and the relationship to the deceased, go to Find a Grave support. Apply the [privacy gate](../SKILL.md#privacy-gate) before forwarding.

If the manager refuses the transfer request or leaves it unanswered for a reasonable time, forward the original transfer request to Find a Grave support for review. [S3 @2026-12-11]

## Receive transfer requests as a manager

Members can use **Contact Manager** from the memorial even when your profile has neither messaging nor a displayed email address. [S12 @2026-11-22]

**Privacy gate:** <!-- privacy-gate: publish --> Profile messaging exposes a contact button to other Find a Grave members. The optional email route sends the account holder’s chosen address to Find a Grave and displays it to profile visitors. Apply the [privacy gate](../SKILL.md#privacy-gate) before changing visibility.

To offer an additional route for transfer requests, enable **Messages** under **Account Settings → Notifications** and keep **Display my Email** off in **Edit Profile** if you want to keep the address private. If you choose to list a dedicated email address, update it under **Account Settings → Email** and turn on **Display my Email** in **Edit Profile**. [S4 @2026-11-22], [S11 @2026-11-22], [S12 @2026-11-22]

## Transfer a memorial you manage

**Privacy gate:** <!-- privacy-gate: publish --> The memorial ID and the recipient’s Find a Grave member ID go to Find a Grave. The recipient becomes the listed manager. Apply the [privacy gate](../SKILL.md#privacy-gate) before confirming.

Open the arrow next to **Edit** and select **Transfer Management**. Enter and double-check the recipient’s Find a Grave member ID. Verify the recipient on the confirmation screen before selecting **Yes, transfer this memorial**. The transfer is permanent. [S18 @2026-12-11]

## Report a duplicate memorial

**Privacy gate:** <!-- privacy-gate: request --> A duplicate report sends both memorial IDs, the proposed merge direction and any supporting note to Find a Grave for review. Screen the note for living people’s details under the [privacy gate](../SKILL.md#privacy-gate) before submitting.

Resolve any uncertainty about the burial or a possible cenotaph before reporting. For confirmed duplicate non-famous memorials of the same person and burial, choose **Report Duplicate** from **Edit** or **Suggest Edits**. Enter the other memorial ID. Verify both records and the direction of the merge before selecting **Suggest this merge**. Track it as a request until Find a Grave processes it. [S19 @2026-12-11]

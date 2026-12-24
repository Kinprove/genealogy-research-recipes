---
id: "zotero-genealogy-source-file-recovery"
title: "Recover genealogy source files in Zotero"
summary: "Find a citation or passage, recover its attachment, and verify the copy on the device where you need it."
kind: "platform"
scope: {"platforms": ["Zotero"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "ZOTERO-GENEALOGY-SOURCE-FILE-RECOVERY-01", "text": "Keep the work local until you can verify the destination, exactly what will be sent and returned, who can access it, and all required permissions."}]
handoff: ["research-documentation", "source-citation"]
checked: "2026-12-22"
checked_basis: "Retrieved 2026-12-22"
capabilities: {"browse": ["public source guides and historical records"], "local_script": [], "extensions": ["Zotero Connector"], "data_transfer": ["upload", "request", "third-party-tool", "export"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 643}
---

# Recover genealogy source files in Zotero

Start with what you remember about the source, then check whether the cited file opens. A citation, note, or full-text hit can be visible on a device before the attachment is available there.

## Find the item or passage

Disconnect from the network before you open Zotero on your computer, since it may sync as it starts. Open it, turn automatic sync off and check that it stays off before you search. If Zotero is already open and syncing, disconnect first, then turn sync off. Reconnect only for a step below that you have cleared.

If Quick Search misses in a collection, repeat the same search from **My Library** for a personal item or from the named group library for a group item. Check which library and view you searched before recording the miss. If you remember words from a note, use **All Fields & Tags** or **Everything**, then open the matching note and verify the wording. [S1 @2026-12-20] [S2 @2026-12-20]

If Quick Search returns too many items, open Advanced Search with the magnifying glass at the top of the center pane. Select the library, enter a condition for the field you know, and use the plus button to add an item-type condition. Set **Match** to **all** to require both. If a **Collection** condition should include nested collections, select **Search subcollections**. After a miss, review the selected library and conditions. [S2 @2026-12-20]

For words inside an attachment, use **Everything** in Quick Search or **Attachment Content** in Advanced Search. If an expected PDF, EPUB, or HTML match is missing, select the attachment and check **Indexed** in the right pane. For a PDF, first turn automatic sync off, work offline, and verify that the exact authorized file is stored locally. If it is missing, follow the gated download procedure below. Only after verifying the local file, open it and copy a few words from the passage to see whether they come out legibly. Check the character and page limits in **Search** preferences and allow Zotero time to index while idle. [S2 @2026-12-20]

## Find a usable local copy

Converting, downloading, saving a snapshot and dragging in a file all write copies into the Zotero data directory. Before any of these steps, find that folder with **Show Data Directory** in the **Advanced** settings. [S12 @2026-12-23] Turning Zotero sync off does not stop another service from copying it. Verify that it is private and outside every synced or shared location. A cloud backup is separate from sync and can copy an ordinary private folder. So every folder where this recipe puts a copy that must stay on the device, including a restored location, a download folder and an export folder, also has to be excluded from cloud backup. If you cannot verify this, keep the file in its verified private location and do not add a copy to Zotero.

Record separately whether the citation is visible and whether the file opens. Turn automatic sync off and work offline for local inspection. Start on the computer where the stored copy was added or downloaded. Verify the attachment file is present on that device before opening the local copy. Check other devices that may already have the file if needed. If none can open it, leave the file’s whereabouts unresolved. [S3] [S4] [S5]

In a personal library, a chain on the attachment icon marks a link to a file at its existing location. A stored attachment is a managed copy in the Zotero data directory. Deleting the stored attachment item removes that managed copy. On a computer with the file, right-click the attachment and choose **Show File** to reveal the linked target or the stored copy’s own subfolder. Open the local file and check that it is the cited copy. [S3 @2026-12-20] [S4 @2026-12-20]

## Repair a linked attachment

With sync off, if Zotero reports **File Not Found**, compare its expected path with the file’s actual location. Check whether a missing target was moved or deleted. If you find the intended copy and choose to restore its original location, move it back only if that folder is verified private and outside every synced, shared or watched location. Otherwise, and for any downloaded record copy, keep the file in its private location. If you are keeping it where it is, confirm you may use that copy on the device, then choose **Locate** in the dialog and select the file. Reopen the attachment and check the passage or edition against the citation. [S6 @2026-12-20]

Before you change the base directory, check whether other linked attachments already use one. Zotero turns their relative paths back into full paths when it cannot find the files under the new folder, and those links can then fail on your other computer. Change the setting only if all those files stay at the same relative paths under the new folder. Otherwise leave the setting unchanged and repair only the missing attachment with **Locate**. [S13 @2026-12-23]

With sync off on both computers, if that condition holds and both already have authorized local copies, open **Advanced → Files and Folders** and set **Linked Attachment Base Directory** to the containing folder on each computer. Check that the file has the same relative path under both roots. If the receiving computer still shows an absolute path from the other computer, correct the root on the computer named by that path. Zotero can convert references for targets under the corrected root to relative paths. The setting leaves the files in place. Once the corrected reference is available there, check that both computers open the same file, comparing its content or a checksum computed on each. [S7 @2026-12-20] [S6 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: upload --> Verify the exact whole file, including its filename and embedded metadata, the file-sync account and shared-folder access, and the receiving computer and folder. Confirm the transfer scope in both directions and your right to copy the file. Clear all identifying data for those destinations and obtain any required living-person permission before transfer. Downloaded record copies required to stay on the user’s device and other local-only files are excluded from the entire sync scope. Keep their recovery local. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

If the expected path is correct and the linked target is absent on the second computer, check whether it reached that computer through your separate file-sync service. If it still needs to be sent and is eligible for transfer outside the user’s device, transfer the linked source file through the approved file-sync service to the expected folder on the second computer. Reopen the attachment there and compare the file’s content or checksum with the source copy. [S3] [S6] [S4]

Before converting, expand the citation and select only the approved linked attachment rows. Selecting the parent item can include its other linked attachments.

To make a linked file eligible for Zotero file sync, first preserve the original and confirm which attachments you may copy into the local library. With sync off, use **Tools → Manage Attachments → Convert Linked Files to Stored Files** on the desktop that can open the source. Check that each stored copy opens and matches its original before proceeding to the sync checks. [S3 @2026-12-20]

## Check sync and file access

In **Sync** settings, check the signed-in Zotero account, the group libraries selected under **Choose Libraries…**, and the full-text and attachment settings. Data sync carries item metadata and notes. **Sync full-text content** can make extracted text searchable across devices and in the web library before the file downloads. Clearing a group in **Choose Libraries…** excludes it from automatic sync. A group already on the device remains eligible for manual **Sync Library**. Keep the work local until you can verify the destination, exactly what will be sent and returned, who can access it, and all required permissions. [S8 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: request --> Confirm the exact WebDAV endpoint and account, which credentials and identifying data the test will send, and exactly what the server will return or change. Verify authorized access, clear all identifying data for that endpoint, and obtain any required living-person permission before testing. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

With automatic sync off, check file syncing for the library you intend to use. **My Library** can use Zotero File Storage or WebDAV for attachments. Group libraries use Zotero File Storage and require **File Editing**, which is unavailable for Public, Open Membership groups. For WebDAV, verify the configured server address, including the `/zotero` path Zotero appends. Choose **Verify Server** to test the WebDAV connection. [S8 @2026-12-20] [S3 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: upload --> Before each attempt, verify every library the command can sync and the exact Zotero account, group audience, and Zotero File Storage or WebDAV destination. Confirm the full send and return scope for metadata, linked paths, notes, annotations, enabled full-text content, and whole attachments. Verify access and copying rights, clear all identifying data for every recipient, and obtain any required living-person permission before syncing. Downloaded record copies required to stay on the user’s device and other local-only files are excluded from the entire sync scope. Keep their recovery local. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Start on the device with the item or the usable stored copy. With automatic sync off, include attachment syncing for the approved library only if the file itself is eligible for transfer and the library contains no local-only record copies within the sync scope. Run a manual sync on the source device and check for errors. If a Zotero Storage quota error blocks the upload, repeat the same gated check once capacity is available. [S8 @2026-12-20] [S3 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: request --> Verify the exact Zotero web account, personal or group library, attachment record, and authorized receiving device. Confirm which sign-in and item data the request sends and the exact page and whole file it can return. Check where the browser would save a downloaded file: that folder must be private, outside synced or shared locations and excluded from cloud backup. Clear all identifying data in that exchange and obtain any required living-person permission before opening. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

**Privacy gate:** <!-- privacy-gate: request --> Verify the exact WebDAV endpoint, account, and server folder. Confirm which credentials and folder identifiers the request sends and exactly which directory entries it returns to the authorized device. Clear all identifying data in that exchange and obtain any required living-person permission before accessing the server. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

A visible attachment entry leaves the upload unverified. For Zotero File Storage, open the attachment in the Zotero web library to verify the upload. Opening it there can save a copy through your browser, so first check that the browser’s download folder is private, outside synced or shared locations and excluded from cloud backup. If you cannot, leave it unopened and the upload unverified. For WebDAV, use **Show File** on the source computer to get the parent-folder name. Check the WebDAV server folder for matching `.prop` and `.zip` files. [S3 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: upload --> Verify the receiving device, every library this command can sync, the exact Zotero account and group audience, and the file-storage endpoint. Confirm everything this device may send or receive, including metadata, linked paths, notes, annotations, enabled extracted text, and whole attachments. Clear all identifying data for every destination, verify access and copying rights, and obtain any required living-person permission before syncing. Downloaded record copies required to stay on the user’s device and other local-only files are excluded from the entire sync scope. Keep their recovery local. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

For a stored file, confirm the upload before troubleshooting the receiving device. Compare the accounts and file-sync settings on both devices, including the WebDAV address if used. Run a manual sync on the receiving device and check for errors. Check whether the item and notes appear or whether the corrected link now points to the intended local file. [S6 @2026-12-20] [S3 @2026-12-20] [S8 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: request --> Verify the exact attachment, Zotero account and library, Zotero File Storage or WebDAV endpoint, and receiving device. Confirm the account and attachment identifiers sent and the exact whole file returned. Verify access and download rights, clear all identifying data in the exchange, and obtain any required living-person permission before opening. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

With **Download files** set to **As needed**, opening a stored attachment can fetch the file. To test access on the authorized receiving device, double-click the stored attachment itself. Record whether it opens on that device at the time of the check. [S8 @2026-12-20] [S4 @2026-12-20] [S3 @2026-12-20]

Then compare the received file with the approved source copy by content or by a checksum computed on each device. A matching filename or a successful open can also come from an older copy, so mark recovery complete only when they match.

**Privacy gate:** <!-- privacy-gate: upload --> Verify the affected library, desktop, account, storage endpoint, and group access. Confirm the full recheck and follow-up sync scope, including every attachment that could be uploaded or downloaded and any other data exchanged. Verify rights, clear all identifying data for each destination, and obtain any required living-person permission before resetting. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

If upload still fails on the source desktop, or download still fails on the receiving desktop after upload is confirmed, Zotero’s troubleshooting procedure can recheck every attachment in the affected library. On the desktop where the failure remains, choose **Reset File Sync History** under **Sync → Reset** for that library. [S3 @2026-12-20]

A reset does not confirm the transfer. Repeat the applicable manual sync above with its permission checks, check for errors, and verify that the file opens on the receiving device and matches the approved source copy. [S3 @2026-12-20]

## Save and check a source copy

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify Zotero Connector’s access to the exact page, the page address and metadata it handles, and the full contents it will capture and return. Confirm the exact local Zotero library and collection with sync off and verify that the capture stays local. Confirm copying rights, clear all identifying data in the capture, and obtain any required living-person permission before saving. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

A Zotero snapshot preserves a local copy of a webpage as captured. Right-click the browser’s Zotero save button, or click and hold in Safari, and choose **Save to Zotero (Web Page with Snapshot)**. Zotero preferences control automatic snapshot capture. [S4 @2026-12-20]

With sharing and sync off and the data directory check above passed, confirm that you may keep the specific file and verify its destination in the local Zotero library. Drag the file from your file manager, or an existing standalone attachment from Zotero, onto the matching bibliographic item in the center pane. Confirm that the child attachment opens to the intended edition. Dropping a file onto a collection, between items, or in empty space creates a standalone attachment. [S4 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: request --> Verify the exact original site and page address, including any query parameters and redirects. Confirm what identifying data the address or browser session will send and the exact page or files that may return. Verify access, clear all identifying data in the request, and obtain any required living-person permission before visiting. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Open the specific local snapshot or file beneath the source item and check the cited wording or edition. Double-clicking a Web Page item without a snapshot opens the original site. If you need the original page, clear the following request checkpoint before you click the **URL** label beside the address. [S4 @2026-12-20] [S9 @2026-12-20]

## Recover PDF annotations

If highlights are missing in another reader, open the local attachment in Zotero’s built-in PDF reader. Zotero keeps annotations made there in its database. If annotations appear on the wrong page or in the wrong position in Zotero, check whether pages were added, deleted, reordered, or rotated in another reader. [S10]

**Privacy gate:** <!-- privacy-gate: export --> Verify the exact source PDF, the full contents and annotations to be exported, and the approved local destination folder and filename, excluded from sync and cloud backup. Confirm copying rights, preserve the original, clear all identifying data in the copy for that destination, and obtain any required living-person permission before exporting. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

If the PDF opens locally and Zotero shows the annotations you need, select only that PDF attachment row, not its parent item, and choose **File → Export PDF…** in the library view or **Save As…** in the PDF reader to save a separate copy with embedded annotations. Open the exported copy in a local PDF reader and check that the annotations appear on the intended pages. [S11 @2026-12-21]

## Sources

[Source bibliography and credits](../sources/zotero-genealogy-source-file-recovery.md).

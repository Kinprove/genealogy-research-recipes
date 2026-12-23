---
id: "everything-local-genealogy-file-recovery"
title: "Find local genealogy files with Everything"
summary: "Locate misplaced scans, photos and documents using filename clues or searchable text."
kind: "platform"
scope: {"platforms": ["Everything"], "tasks": []}
privacy: "none"
gates: []
guardrails: [{"id": "EVERYTHING-LOCAL-GENEALOGY-FILE-RECOVERY-01", "text": "Keep file indexing and search within verified local storage. A filename or text-search miss leaves the file’s existence unresolved."}]
handoff: ["research-documentation", "evidence-proof-judgment"]
checked: "2026-12-20"
checked_basis: "Retrieved 2026-12-20"
capabilities: {"browse": ["public source guides and historical records"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Research method", "group": "Evidence and proof", "order": 44}
---

# Find local genealogy files with Everything

Use Everything on Windows to search your local index. Start with the drive or folder where the record may be and a clue you remember from its filename or a page. Keep file indexing and search within verified local storage. A filename or text-search miss leaves the file’s existence unresolved.

## Check where Everything saves and shares its data

Before adding a folder or typing an identifying term, check where Everything writes. It saves its index database to disk, by default under `%LOCALAPPDATA%\Everything`. If **Store settings and data in %APPDATA%\Everything** is disabled, the database is stored beside `Everything.exe`, and 1.5 also allows a custom **Database location**. [S1 @2026-12-22]

Search history is disabled by default. When enabled, it is saved to `%APPDATA%\Everything\Search History.csv`, or beside `Everything.exe` if that setting is disabled. [S6 @2026-12-22]

Opening a file from the results records it in a separate Run History, saved to `%APPDATA%\Everything\Run History.csv`, or beside `Everything.exe` if that setting is disabled. You can turn it off under **Tools → Options → History** by clearing **Enable run history**. [S7 @2026-12-22]

Everything can also serve its index to other devices through its HTTP server, its ETP/FTP server or, in 1.5, the Everything Server. The HTTP and ETP/FTP servers are disabled by default. Check all three under **Tools → Options**, including the plug-in pages in 1.5. [S8 @2026-12-22] [S9 @2026-12-22] [S10 @2026-12-22]

Before adding genealogy folders, confirm that this instance is not served to any other device. If you cannot confirm it, stop or use a verified local-only instance.

Confirm that the actual database, search history and run history destinations are local-only and outside synced folders, or that the history is disabled. Stop if you cannot confirm it.

Also check which index the open search window uses. A window connected through **Tools → Connect to ETP server** sends your search text to that server. Before typing an identifying term, confirm that the window searches the local index. If you cannot, stop or switch to a verified local window. [S9 @2026-12-22]

The preview pane and thumbnail view can read a result before you open it. Keep the default detailed list and keep **View → Preview** off for every search and retry, since a new file can enter the results at any time. Open verified candidates one at a time in a verified local viewer. [S5 @2026-12-22]

## Check which folders are indexed

Everything 1.5 can index file content or properties in the background, which reads files in folders it already includes and in folders you add. Before you use an existing index or add a folder, check every file this indexing can read. Both its folder and the filter that reads it must pass the local-only checks under **Search inside files**. A verified folder alone is not enough. For any file that fails either check, turn this indexing off or exclude the file. If you cannot confirm either, stop or switch to a verified local-only instance.

In Everything 1.5, open **Tools → Options** and inspect the relevant verified local drive under the applicable filesystem index settings. If the intended local volume is absent, use Folder indexing to add the verified local folder. Check **Include in database** where offered and inspect any index exclusions. Keep network, synced and unverified locations outside this route. [S1 @2026-12-20]

To search within a specific indexed folder, enter its full path with a trailing backslash. If the path contains spaces, put double quotes around the full path, including the final backslash, as in `"C:\Program Files\"`. Without the trailing backslash, `C:\Windows\Media` can also match `C:\Windows\Media2`. On a mixed index, include the full verified local folder path in every filename and content query and every retry. Verify the actual path of selected results, including expected filenames, before opening them. [S2 @2026-12-20]

## Search by filename

For a literal search within filenames, turn off **Match Path**, **Match Whole Words** and **Regular Expressions** in the **Search** menu. If the active filter excludes files you need, double-click it on the right side of the status bar to disable it. If capitalization is uncertain and **Match Case** is on, clear it in the **Search** menu or double-click its active status-bar indicator, then rerun the same query. [S2 @2026-12-20]

Everything treats a leading `!` as exclusion, so `!Smith` hides the files you want. Put quotes around a literal fragment, as in `"!Smith"`. Keep separate unquoted terms when you mean to search for several. [S3 @2026-12-20]

Search for a remembered filename fragment and scan the matches. If you remember a date from the filename, enter it in the same form to search it as text. Treat a filename miss as limited to the query, indexed locations and active settings. Keep plausible documents and scans in play when the clue may appear only on a page. [S2]

With ordinary substring matching, try the remembered surname and given name joined as one term, then separate them with an unquoted space. Keep the index, filter and search options fixed as you compare results. For example, `abc123` looks for one continuous string. `abc 123` requires both fragments in any order and can match `123-abc`. To narrow a broad name search, add a term you expect in the filename, such as `school`. Remove it if the filename may omit it. [S3 @2026-12-20]

A plain `jpg` query can match folder names and filenames with other extensions, and can miss `.jpeg` files. Check which hits are files and inspect their extensions. Use `ext:jpg` to require the whole `.jpg` extension or `ext:jpg;jpeg` to include both extensions. To require both an extension match and a filename fragment, add the fragment after an unquoted space. [S2 @2026-12-20] [S4 @2026-12-20]

Before opening any candidate, verify its full path is inside the approved local-only folder and that the file is stored locally. Skip shortcuts, symbolic links and other entries that could redirect to an unverified target. If the location or storage status is uncertain, keep it unopened. Also check the program that opens this file type. It must not load external content or sync the document, since an HTML report can request a remote image. If you cannot confirm that, keep it unopened. Double-click a verified local document in the result list or select it and press **Enter**. Inspect it locally and compare its contents with the record you sought before deciding whether it matches. [S5 @2026-12-20]

## Search inside files

Before any `content:` query, verify that the entire candidate scope, including every matching descendant of the selected folder, is local and excludes synced folders, shortcuts and redirected entries. Use filename searches alone if that scope cannot be verified. Repeat this check before each content query, since new files can appear. Also verify that the installed filter for each file type extracts text on this device. A third-party filter reads document content during the search, so it must not send that content elsewhere. Apply the same check before turning on content indexing. If you cannot confirm local extraction, search by filename only. Unless the entire index is verified as local-only, keep the full verified local folder path with its trailing backslash in every query, including retries. Broaden the extension or choose another independently verified local folder if the first restriction may have excluded the file. [S2]

After that check, use `content:` to look for text inside files. For example, `"C:\LocalArchive\Downloads\" ext:pdf content:invoice` looks for invoice inside PDFs in that exact verified folder and its subfolders. Everything searches standard text files directly. For formats such as Word and PDF, it uses an installed IFilter to extract searchable text and falls back to reading the file as text if the filter is unavailable. [S2 @2026-12-20]

Before relying on a miss, locate a representative file of the same type by filename or folder to confirm it is in scope. Open it only under the same file and program checks, and search for a word you can see in it. If you cannot retrieve visible text from a representative scan, keep the plausible scans and inspect their pages locally under the same checks.

## Sources

[Source bibliography and credits](../sources/everything-local-genealogy-file-recovery.md).

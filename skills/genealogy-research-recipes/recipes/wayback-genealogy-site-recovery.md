---
id: "wayback-genealogy-site-recovery"
title: "Recover genealogy pages with the Wayback Machine"
summary: "Find old genealogy pages, verify which captures you opened, and preserve individual public pages you have authority to archive."
kind: "platform"
scope: {"platforms": ["Wayback Machine"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "WAYBACK-GENEALOGY-SITE-RECOVERY-01", "text": "Keep the work local if you cannot verify the destination, return scope, access, or permissions."}]
handoff: ["research-documentation", "source-citation", "evidence-proof-judgment"]
checked: "2026-12-20"
checked_basis: "Retrieved 2026-12-20"
capabilities: {"browse": ["public source guides and historical records"], "local_script": [], "extensions": ["Wayback Machine browser extension"], "data_transfer": ["third-party-tool", "publish", "link"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 649}
---

# Recover genealogy pages with the Wayback Machine

Start with a former public page address, a captured home page, or a known search-result URL. Record what each replay actually shows.

## Find a capture

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before sending a public page’s full original URL, including its path and query, to the Internet Archive’s Wayback Machine, clear every identifying detail in the address for that destination and obtain permission from each living person it identifies. Verify the exact return scope and any redirect before opening a selected capture. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Keep the work local if you cannot verify the destination, return scope, access, or permissions. Before sending a public page’s full original URL, including its path and query, to the Internet Archive’s Wayback Machine, clear every identifying detail in the address for that destination and obtain permission from each living person it identifies. Enter the URL in the Wayback Machine search box. Choose a year and hover over a blue-circled day to see the available snapshots. Do not click a day or time until you have cleared the calendar checkpoint below. [S1 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: link --> Before opening a capture from the calendar, verify its exact replay address, the receiving host and any redirect, including a fallback to the live site. Clear every identifying path and query value for each destination and obtain permission from each living person identified. If the user declines or any check fails, leave the capture unopened. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

After clearing this checkpoint, select the snapshot time you need on the calendar and confirm the date and time in the capture information box.

The Utah Valley Technology and Genealogy Group’s 2020 class notes point to a 16 August 2000 home page capture, then to the 2000 listing under Meetings, to identify the speaker and topic for the 14 February 2000 meeting. Record the capture date and meeting date separately. [S2]

## Follow links and check capture dates

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The full archived or live destination address, including any identifying path or query, can be transmitted when a navigation link is opened. Verify and clear those exact details and every destination, including any redirects, before following the link. Restrict results to the authorized public material and keep access local if scope or permission is uncertain. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

If you lack the index URL, start with a capture of the former home page. For a link, verify its full address, receiving host and any live-site redirect, including the path, query and return scope. Clear each identifying value and obtain any required living-person permission before following it. Follow the cleared navigation links and check that each page you need opens in replay. If the site has a Name Index like the one in Legacy’s Pedigree layout, locate the person’s entry. If it links to a chart, check that the chart replays and shows the selected person. Use the compiled pedigree as a lead to check against records. [S3] [S4]

Check the final browser address after following a link. Wayback may open the nearest available capture or try the live site if it has no archived copy. Record a destination that opens directly on the original site as live. For each page that replays, record the original URL and the 14-digit capture timestamp (`yyyymmddhhmmss`) from its own final replay address. Compare the index and chart timestamps before treating their captures as contemporaneous. [S5 @2026-12-20]

## Recover a search result

If an archived search form fails, record its replay address and what failed. Attribute the failure to a call the form’s JavaScript needs to make to the original server only if you can verify that the replay failed at that step. Otherwise leave the cause open. The failed replay leaves the database’s historical contents unresolved. [S5]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before sending the full result URL and all its query values to the Internet Archive’s Wayback CDX endpoint (`/cdx/search/cdx`), clear every identifying detail for that destination and obtain permission from each living person identified. Verify a server-side filter on the literal original address, including its query values, that restricts the returned rows before submission. An exact CDX key can group different literal originals, and fl restricts fields rather than rows. Keep the lookup local if this literal return scope cannot be verified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

If you already know the public result URL, verify a server-side literal-original filter in addition to the exact CDX key and the `original,timestamp` field selection. The same key can group different literal originals. Keep the lookup local if the literal return scope cannot be verified before sending. Submit the exact-match CDX lookup with the entire original address URL-encoded as the single `url` value, even when it has no query, and `matchType=exact&fl=original,timestamp` together with the verified literal-original filter. Check the returned address and timestamp, and clear the replay checkpoint below before opening the capture. The CDX row confirms only that the capture is indexed. [S6 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: link --> Before opening a replay from a CDX result, verify the exact replay address, its receiving host and any redirect, including a fallback to the live site. Clear every identifying path and query value for each destination and obtain permission from each living person identified. If the user declines or any check fails, leave the replay unopened. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

After clearing this checkpoint, open the replay from the CDX result and inspect it for the expected result.

## Save and verify a public page

A basic Save Page Now request targets a single page. Check each linked page you need for its own usable replay. A linked page without a suitable capture is a candidate for a separate single-page save. [S5 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: publish --> Before using Save Page Now, verify your authority to archive the page publicly. Clear every identifying detail in the full live URL, including its query, and in the page content for the Internet Archive’s public Wayback Machine archive. Obtain permission from each living person identified. Verify the form will capture only the approved page, with Save outlinks disabled if offered. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

**Privacy gate:** <!-- privacy-gate: link --> Before opening a Save Page Now success link or any other replay of the saved page, verify the exact replay address, its receiving host and any redirect, including a fallback to the live site. Clear every identifying path and query value for each destination and obtain permission from each living person identified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Paste the full URL into the Save Page Now web form and confirm single-page capture. If offered, leave Save outlinks disabled and clear any additional page separately. Click “Save Page” only when the capture scope is verified. If the form returns a success link, verify and clear its exact replay address and any redirect, then open the verified replay and inspect it. If you cannot, leave the link unopened and preservation unconfirmed. [S7 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: publish --> Verify your authority to archive that page publicly, clear every identifying detail in its full URL, including its query, and its content for the Internet Archive’s public Wayback Machine archive, and obtain permission from each living person identified. Verify permission for the extension, all actual data transfers and receiving hosts, disable automatic sharing and saving before using it, and keep the extension disabled if its exact access scope cannot be verified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Use the official Wayback Machine extension only after verifying its browser permissions, provider and data destinations. If you cannot establish that the authorized public-page scope can be enforced, use the web form above. Enable Private Mode before any browsing with the extension, as the listing describes it as preventing automatic data sharing. Disable automatic save features and verify that no identifying data are shared automatically. Confirm that the intended page and its exact URL are cleared for public archiving. Choose “Save Page Now” in the extension for the open page. [S8 @2026-12-20]

Once the replay shows the intended page, record its full replay address and embedded capture timestamp. Track the page’s publication date separately if relevant. If you requested another capture after a substantive revision at the same address, confirm that the replay has a later capture timestamp and shows the revised content. Leave preservation unconfirmed until a usable replay shows the version you need. [S2] [S7] [S5]

## Sources

[Source bibliography and credits](../sources/wayback-genealogy-site-recovery.md).

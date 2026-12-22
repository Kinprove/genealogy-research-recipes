---
id: "google-my-maps-genealogy-events"
title: "Map genealogy events in Google My Maps"
summary: "Plot genealogy events from a spreadsheet, group them by event type and check the mapped rows."
kind: "platform"
scope: {"platforms": ["Google My Maps"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "GOOGLE-MY-MAPS-GENEALOGY-EVENTS-01", "text": "Clear the entire import file for the exact My Maps map, account and audience before uploading."}]
handoff: ["genealogical-map-layering-in-qgis"]
checked: "2026-12-22"
checked_basis: "Retrieved 2026-12-22"
capabilities: {"browse": ["public source guides and historical records"], "local_script": [], "extensions": [], "data_transfer": ["publish", "upload", "link"], "contact": []}
router: {"section": "Records by type", "group": "Places and maps", "order": 3934}
---

# Map genealogy events in Google My Maps

Use this recipe when a worksheet already lists genealogy events and their locations.

## Prepare the worksheet and layers

Prepare a local worksheet with event type, location and intended placemark title. If readers need to show or hide event types independently, make one named Excel import copy for each type, keeping the header row and location column in each. If colors alone are enough, prepare one file with the event-type column. [S1] [S2] [S3] [S4]

**Privacy gate:** <!-- privacy-gate: publish --> Verify the exact map, account, layer title, audience, edit rights and effective recipients. Clear every identifying detail in the title for that audience and obtain any required living-person permission. Require specific approval for the new layer. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Before adding layers or importing, count the places, lines and shapes already on the map and the planned placemarks. A layer holds up to 2,000 and a map up to 10,000 in total. Include what an existing layer already holds. A map also holds up to 20,000 data-table cells, so count the rows times columns already there and planned. Add layers for event types that need their own visibility control, or when one layer would exceed its 2,000 limit. Use separate maps when one map would exceed 10,000 places, lines and shapes, 20,000 cells or its ten-layer limit. [S6 @2026-12-22] [S7 @2026-12-22]

On a computer, open the verified map within the authorized account. After clearing the checkpoint and obtaining the user’s specific approval, choose **Add layer** and name the layer. For independent visibility, add a layer for each type that needs its own control. Count existing layers toward the ten-layer limit and keep each import file to 2,000 rows or fewer. [S4 @2026-12-20] [S2 @2026-12-20]

## Import and check placemarks

**Privacy gate:** <!-- privacy-gate: upload --> Before each upload to Google My Maps, verify the exact map, layer, Google account, access settings, audience and effective recipients. Review and clear the entire file and effective dataset, including filename, headers, every row and column, names, titles, dates, addresses, place names, coordinates and other identifying details. Confirm authorization for the whole upload and obtain any required living-person permission separately. Keep the file local if any content, destination, access or recipient remains unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Clear the entire import file for the exact My Maps map, account and audience before uploading. For each cleared file, click **Import** in its intended layer, choose the spreadsheet and click **Select**. [S1 @2026-12-20] [S2 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: link --> Before assigning the columns, verify the exact location and title fields and the row-by-row associations they will display in the intended Google My Maps layer and account. Clear all identifying data that the association exposes, including names, event details, addresses and any derived map positions, for everyone with access to that map. Obtain any required living-person permission separately. Keep the associations local if the fields, resulting display, destination or access cannot be verified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Use a person’s name as a placemark title only when it is cleared for everyone with map access. Choose the location column to position the placemarks and the title column to label them. Check sample positions and titles separately against their worksheet rows. [S3 @2026-12-20]

Check that the imported events appear in the intended layer. Uncheck and recheck each event layer to verify which events its visibility control affects. [S4 @2026-12-20] [S2 @2026-12-20]

## Style events and check overlapping pins

**Privacy gate:** <!-- privacy-gate: publish --> Verify the exact map, layer, account and audience. Clear the complete resulting display, including names, event types, labels and location associations, for all recipients, and obtain any required living-person permission. Require approval for the exact style edit. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

After clearing the checkpoint and obtaining approval for the exact styling change, open **Style** on the populated layer. Under **Group places by**, choose **Uniform style** for one color and icon across the layer. In a mixed layer, choose **Style by data column** and select the event-type column. Use **Color** to set each group’s color and check a sample of markers. [S4 @2026-12-20]

If fewer pins appear than expected, choose **More → Open data table** in each relevant layer. Compare the rows with the worksheet. [S5 @2026-12-22]

The spreadsheet mapping guide shows that items plotted at exactly the same location can overlap. Compare the rows and their locations before concluding that an event failed to import. [S1]

## Sources

[Source bibliography and credits](../sources/google-my-maps-genealogy-events.md).

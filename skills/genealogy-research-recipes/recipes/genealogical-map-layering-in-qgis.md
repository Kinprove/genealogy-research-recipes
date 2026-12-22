---
id: "genealogical-map-layering-in-qgis"
title: "Map historical places and addresses in QGIS"
summary: "Plot coordinate-tagged genealogical observations against a georeferenced historical map and export a figure that shows which layers support the comparison."
kind: "platform"
scope: {"platforms": ["QGIS"], "tasks": ["QGIS georeferencing", "geocoded addresses", "historical map layers"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "GENEALOGICAL-MAP-LAYERING-IN-QGIS-01", "text": "Keep the historical features and the research locations on separate layers."}]
handoff: ["historical-map-record-recovery", "historical-place-name-resolution"]
checked: "2026-12-11"
checked_basis: "Read 2026-12-11"
capabilities: {"browse": ["public finding aids and historical records"], "local_script": [], "extensions": [], "data_transfer": ["export"], "contact": []}
router: {"section": "Records by type", "group": "Places and maps", "order": 3932}
---

# Map historical places and addresses in QGIS

Use this recipe when an address or locality table already contains coordinates and you need to compare it with another map. Keep the work on the user's own device.

## Import the places and align the map

According to the CompGen meeting description, use QGIS to plot geocoded historic addresses and to align historical maps with modern map layers. [S1†]

Add the address or locality table as a delimited-text layer. Assign its X and Y fields and use the coordinate reference system of the input coordinates. Spot-check a known location before interpreting any point. [S2 @2026-12-11]

Open the historical map in Georeferencer and pair reference points on the scan with the corresponding points on the base map. Check alignment across the area where you will compare places. Digitize the historical features from the aligned scan if the comparison needs them. [S3 @2026-12-11]

## Compare layers

Keep the historical features and the research locations on separate layers. Select and overlay the layers for a visual comparison. Use Intersection where you need to create a vector layer of the overlapping features for further comparison. Preserve the layer dates with the result. [S2 @2026-12-11] [S4 @2026-12-11]

On the historical layer, transcribe a verified census road name as written and label it with the source date. Present offensive wording as a quotation from the record. Pair a dated historical name with a modern name only after evidence ties them to the same feature. If the census margin places households along a road, show that extent and leave individual dwelling locations and any unverified match to a modern road open. [S6]

## Export the map

**Privacy gate:** <!-- privacy-gate: export --> A map can contain the plotted addresses and labels of people in the research table. The image or PDF goes to a file on the user's own device. Apply the privacy gate in the skill before exporting and keep the figure local.

Export the map from Print Layout as a PDF or image. Include a title and legend identifying the visible layers. Check the figure for layer dates and for labels that would disclose people or places outside the intended scope. [S5 @2026-12-11]

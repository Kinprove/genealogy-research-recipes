---
id: "historical-photo-photoshop-repair-check"
title: "Compare local Photoshop repairs with the source photograph"
summary: "Inspect a layered historic photo repair with visibility toggles and aligned Difference previews before accepting repaired regions."
kind: "platform"
scope: {"platforms": ["photoshop"], "tasks": []}
privacy: "none"
gates: []
guardrails: [{"id": "HISTORICAL-PHOTO-PHOTOSHOP-REPAIR-CHECK-01", "text": "Keep an untouched source image and treat the restoration as a derivative."}]
handoff: ["family-photograph-attribution-and-dating"]
checked: "2026-12-21"
checked_basis: "read 2026-12-21"
capabilities: {"browse": ["Adobe Photoshop Help"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Records by type", "group": "Family papers, photographs, oral history and heraldry", "order": 4132}
---

# Compare local Photoshop repairs with the source photograph

Work on a local copy with the repair in a separate layer or group. Keep an untouched source image and treat the restoration as a derivative.

## Prepare the working copy

Make a local repair log with one row per visible mark. Record the location, what you see and the likely damage type if supported. A tear may be structural damage, a tideline may indicate surface deterioration and interference rings may be a capture artifact. If the cause is unclear, check the same spot on the print or another capture when available. Leave the treatment pending if the cause remains unclear. For each trial, log the tool, settings, layer placement, blend mode and detail to preserve, then check that detail against the unretouched scan. The source description is based on the available excerpt. [S3]

Keep the RAW or TIFF capture untouched. In a local 16-bit-per-channel working document, keep a locked copy of the capture below an editable duplicate. Place crop and straightening guides in the working document and keep any diagnostic layer separate and hidden when it is out of use. Before repairing pixels, check that the reference is locked and the duplicate is active. The source description is based on the available excerpt. [S3]

## Review the repair

In the Layers panel, toggle the repair group’s eye icon off and back on while viewing the same region at the same scale. At high zoom, inspect changes just outside the damaged region and compare grain across repaired seams. Flag any unexpected alteration before saving a derivative. [S1 @2026-12-21]

For a Difference preview, use two aligned before-and-after composites of the same view. Apply Difference to the upper composite temporarily so visible departures draw attention to changed pixels. Compare suspect areas in the normal view; the preview alone does not establish that the restored grain or historical content is correct. [S2 @2026-12-21]

## Test local repairs

If the working scan is an RGB capture, inspect the same intact detail and stained area in each red, green and blue channel. The channel that shows foxing most clearly may preserve less fine detail. For a monochrome test, start with the channel that best preserves detail and compare the result with the scan. A grayscale scan has a single channel, so compare the affected area and nearby intact detail directly against the untouched scan. The source description is based on the available excerpt. [S3]

For a small repair, sample from the visible scan below a blank repair layer and make a short trial stroke on that layer. For a forehead crack crossing visible pores, try sampling nearby intact skin with matching pore texture. Compare the stroke with the unretouched area and keep it only if the visible detail stays sharp. If the scan resolves no pores, leave their preservation unassessed. The source description is based on the available excerpt. [S3]

For a large damaged area of plain background, test a patch of matching intact texture on an isolated duplicate. Compare it with the unretouched scan and keep an acceptable patch as a display repair. Leave a missing facial feature or inscription unresolved unless a surviving image shows it. The source description is based on the available excerpt. [S3]

Test dust and scratch reduction on a duplicate and mask it to the damaged non-facial background. Check the mask along facial boundaries and compare intact edges and texture with the unretouched scan. Narrow the mask or leave the defect visible if the treatment removes surviving detail. The source description is based on the available excerpt. [S3]

If brightness helps isolate a stain or contrast problem, test a tonal curve through a mask based on brightness. Inspect intact areas of similar brightness. Refine the mask or discard the correction if it still changes intact detail. The source description is based on the available excerpt. [S3]

For localized lightening or darkening where detail survives, test the correction on a separate 50% gray layer with a blend that leaves unedited gray neutral. Compare surrounding tones with the unretouched scan before keeping the correction. The source description is based on the available excerpt. [S3]

## Sources

[Source bibliography and credits](../sources/historical-photo-photoshop-repair-check.md).

---
id: "historical-photo-xmp-portability"
title: "Audit historical photo metadata when changing desktop photo managers"
summary: "Test embedded face regions and XMP sidecars on local photo copies before migrating genealogy tags between desktop photo managers."
kind: "platform"
scope: {"platforms": ["Tag That Photo", "digiKam", "Mylio Photos"], "tasks": []}
privacy: "none"
gates: []
guardrails: [{"id": "HISTORICAL-PHOTO-XMP-PORTABILITY-01", "text": "A face label can preserve someone’s identification claim. Resemblance supplies no identity evidence."}]
handoff: ["family-collection-intake-and-capture", "family-photograph-attribution-and-dating"]
checked: "2026-12-11"
checked_basis: "read 2026-12-11"
capabilities: {"browse": ["public documentation, catalogues and historical sources"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Records by type", "group": "Family papers, photographs, oral history and heraldry", "order": 4131}
---

# Audit historical photo metadata when changing desktop photo managers

Use a small set of working copies on the user’s own device. Keep the master files and their sidecars together. A face label can preserve someone’s identification claim. Resemblance supplies no identity evidence.

## Recover legacy tags

For a Windows Live Photo Gallery migration, scan sample copies in Tag That Photo and check whether it reads the existing Microsoft face regions and other tags. Test the write mode on a copy before processing the collection. Embedding depends on image format and metadata settings. Keep the sidecar where the format or mode uses it [S1 @2026-12-11] [S2 @2026-12-11].

## Test embedded regions and sidecars separately

On a supported local copy in digiKam, enable writing **Face Tags (including face areas)** and set the write mode to include the image file. Open that copy in a local Mylio library with external sync disabled and check that both the person label and rectangle survived. Kessler reported a successful embedded-region read. Repeat the test for the format and versions actually in use [S1 @2026-12-11] [S3 @2026-12-11].

If faces or edits appear in Mylio and vanish in another viewer, compare the image and its matching XMP sidecar with the Mylio view before changing any tags. Check whether digiKam is set to read the sidecar or the embedded metadata, and test whether it understands the fields in question. Log differences separately for person labels, region rectangles and rendered edits [S1 @2026-12-11] [S3 @2026-12-11] [S4 @2026-12-11] [S5 @2026-12-11].

## Screen generated images

Check the source folder and original locator for unexpected small copies. Mylio documents generated thumbnails and optimized images in **Generated Images** on Windows or **GeneratedImages.bundle** on macOS. Exclude that generated folder from a new import. Treat dimensions alone as a clue to check, including the 256 × 256 copies Kessler suspected were thumbnails [S1 @2026-12-11] [S5 @2026-12-11].

Return the file format, metadata location, versions, and the fields that survived the test. Record any person’s recognition as an attributed claim, with the identification evidence in the photo notes.

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/historical-photo-xmp-portability.md).

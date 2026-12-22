---
id: "digi-vatlib-holdings-and-image-recovery"
title: "Find Vatican Library holdings and verify folio access"
summary: "Locate Vatican Library material by shelfmark, verify the required images, and check terms for comparison or reuse."
kind: "platform"
scope: {"platforms": ["DigiVatLib", "BAV Online Catalogue"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "DIGI-VATLIB-HOLDINGS-AND-IMAGE-RECOVERY-01", "text": "Record image access only after the required folio or page opens."}]
handoff: ["research-documentation", "source-citation"]
checked: "2026-12-20"
checked_basis: "Retrieved 2026-12-20"
capabilities: {"browse": ["public source guides and historical records"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "link", "request"], "contact": []}
router: {"section": "Western Europe", "group": "Italy", "order": 1476}
---

# Find Vatican Library holdings and verify folio access

Use this recipe to locate a Vatican Library manuscript, incunabulum, archival unit or inventory and establish which pages you can examine.

## Find the item and verify the image

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Review the exact keyword or shelfmark DigiVatLib will receive. Verify access to its search and the scope of the catalogue results and linked objects. Clear all identifying data in the query before submission and obtain separate permission from any living person it identifies. Keep the query local while any of these checks is unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Search DigiVatLib with the known keyword or shelfmark, or browse Manuscripts, Incunabula, Archives or Inventories under Digital Collections. For an archival unit, use the fonds and unit reference to match the exact entry. Follow the description to the digital object and check its heading. If the object is an inventory, record the inventory locator and look separately for images of the unit it describes. [S1 @2026-12-20]

After an image miss, establish the material type from the shelfmark and holding description. For a manuscript, continue to the Manuscripts catalogue checkpoint below. For an incunabulum, archival unit or inventory, use the relevant verified catalogue category for that material, applying the corresponding search checkpoint. Leave the holding open if its catalogue route cannot be verified.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Review the exact shelfmark the BAV Online Catalogue’s Manuscripts search will receive. Verify access and the scope of the returned holdings descriptions. Clear all identifying data before submission and obtain separate permission from any living person identified. Keep the query local if the destination, response scope, access or permissions are unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

For an established manuscript after a DigiVatLib image miss, search the Manuscripts section of the BAV Online Catalogue with the exact shelfmark. Record any matching holdings description and the date of the image check. Distinguish an empty result, a description without an image and a page that failed to open. If the catalogue also yields no match, leave the physical holding unresolved. Record image access only after the required folio or page opens. [S1 @2026-12-20]

If an Archives lookup for an Arch.Cap.S.Pietro. shelfmark yields no usable image, also browse Manuscripts under that fonds. The viewer identifies Arch.Cap.S.Pietro.I.1 as a manuscript. Use that entry as a Manuscripts lead and check the exact folio you need. [S2 @2026-12-20]

The Vatican Library’s digitization announcement set a target of 80,000 manuscript codices, excluding archival units. Its October 2021 newsletter described Ott. lat. 287 as awaiting digitization at that time. [S3] [S4]

## Compare pages from two repositories

**Privacy gate:** <!-- privacy-gate: link --> Verify the external IIIF provider, the exact manifest and item identifiers to give the DigiVatLib viewer, what data the viewer and provider receive, which pages or other data are returned, and who can see the comparison. Clear all identifying data in the manifest and inputs for those destinations before submission and obtain separate permission from any living person identified. Keep the comparison local if the input, destination, response scope, access or permissions are unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Load the external IIIF object alongside the Vatican item in DigiVatLib once you have verified the viewer’s accepted input and viewing scope. Confirm both item identities, turn to the required pages and zoom in on the details you need. If a page fails to render, record the item and page that remain unchecked. [S1 @2026-12-20]

## Check the rendition and reuse terms

For a manuscript or incunabulum, check the Library’s free online list and inspect the exact folio rendition. Some items on those lists are available as watermarked color JPEGs. [S5 @2026-12-20]

Read the selected item’s use notice. The notice for Arch.Cap.S.Pietro.I.1 limits free use to personal use or study and requires rights for printed or online publication. [S2 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the Vatican Library Professional Use sign-in destination, account access and exact returned content. The account holder signs in through their own session after approving that specific access. Keep the work local if the destination, exact return scope, access or permissions are unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

If a professional reproduction is needed, have the account holder sign in to the verified Vatican Library Professional Use form after clearing the checkpoint. The form requires a login. [S5 @2026-12-20]

Review the form’s fees for the format and any publication rights. The Library issues a quote after submission and processes an order after the requester confirms and pays in advance. The requester decides whether to accept the quote and pay. [S5 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: request --> Verify the Vatican Library’s Professional Use form, its coverage for the intended use, and what the Library will return. The requester must approve the exact shelfmark, folio, reproduction format, intended use, contact details and any project information the form will receive. Clear all identifying data before submission and obtain separate permission from any living person identified. Keep the request local if its destination, response scope, access or permissions are unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Submit a reproduction request through the Vatican Library’s Professional Use form once you have verified that the form covers your selected format and any publication rights you need. [S5 @2026-12-20]

## Sources

[Source bibliography and credits](../sources/digi-vatlib-holdings-and-image-recovery.md).

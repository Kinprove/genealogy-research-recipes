---
id: "arkivdigital-archive-and-index-search"
title: "Choose an ArkivDigital search and recover the underlying volume"
summary: "Switch between ArkivDigital’s person indexes and archive volumes, check the selected coverage and identify undigitized Swedish court books."
kind: "platform"
scope: {"platforms": ["ArkivDigital"], "tasks": ["Arkivsökning", "Registersökning", "Beställningsfotografering"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "ARKIVDIGITAL-ARCHIVE-AND-INDEX-SEARCH-01", "text": "An archive-volume search leaves the person indexes unsearched."}]
handoff: ["scandinavian-parish-record-recovery", "archival-image-coverage-verification"]
checked: "2026-12-12"
checked_basis: "Read 2026-12-12"
capabilities: {"browse": ["public platform documentation"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "request"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 653}
---

# Choose an ArkivDigital search and recover the underlying volume

Use this when an ArkivDigital name search and a browse of the historical volumes could give different results.

## Find the archive that created the volume

An archive-volume search leaves the person indexes unsearched. In *Arkivsökning*, select the archive holder and the volume covering the date. According to the ArkivDigital Q&A, use the country filter for Swedish records created outside Sweden [S1† @2026-12-12]. Check **Country** before assuming a Swedish-language congregation is filed under Sweden [S2 @2026-12-12] [S3 @2026-12-12].

## Run the separate person-index search

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The subject’s name, birth details and parish terms go to ArkivDigital. Clear the gate before submitting details about anyone who may be living and follow the Living people rule.

Search for the family in *Registersökning* even if an image is already open from *Arkivsökning*. According to the ArkivDigital Q&A, check the selected index description and use *Söktips* in simple search for the supported search syntax [S1† @2026-12-12]. Confirm the index under *Registerkälla* and note its coverage. Keep the index hit and the read image as separate locators [S3 @2026-12-12] [S4 @2026-12-12].

According to the ArkivDigital Q&A, check its separate death index for early Swedish deaths [S1† @2026-12-12]. Start with the index for a death from 1750 through 1799 [S5 @2026-12-12]. Use the provider's coverage description for the target parish and year, especially outside that range. Take a hit to the death book [S5 @2026-12-12].

## Read the employer in the 1940 source image

For a deceased person's workplace, according to the ArkivDigital Q&A, follow the *Sveriges befolkning 1940* index hit into its source image [S1† @2026-12-12]. Read the employer field in the census material and record any occupation separately. Leave the employer open when the field is empty [S6 @2026-12-12] [S7 @2026-12-12].

## Identify a court volume that needs photography

If an historical court book is missing from ArkivDigital, compare the court's archive inventory with the portal's volumes. Match court, series, volume and year.

**Privacy gate:** <!-- privacy-gate: request --> The archive and volume locator go to ArkivDigital and the resulting images are made available through the service. Check whether the volume contains data about anyone who may be living and clear the gate before sending such a request.

For an eligible undigitized court book, ask for the volume through *Beställningsfotografering* if the user approves the order. According to the ArkivDigital Q&A, choose the physical volume for the target court and year [S1† @2026-12-12]. Confirm eligibility and use the exact volume reference. Record the request separately from the image citation, and verify the image when it becomes available [S8 @2026-12-12] [S9 @2026-12-12].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/arkivdigital-archive-and-index-search.md).

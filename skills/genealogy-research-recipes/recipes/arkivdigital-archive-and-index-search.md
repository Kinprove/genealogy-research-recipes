---
id: "arkivdigital-archive-and-index-search"
title: "Choose an ArkivDigital search and recover the underlying volume"
summary: "Choose ArkivDigital person, archive, map and photo searches, recover printed and digitized records, and check court-volume text coverage before browsing images or requesting undigitized material."
kind: "platform"
scope: {"platforms": ["ArkivDigital"], "tasks": ["Arkivsökning", "Registersökning", "Beställningsfotografering"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "ARKIVDIGITAL-ARCHIVE-AND-INDEX-SEARCH-01", "text": "An archive-volume search leaves the person indexes unsearched."}]
handoff: ["scandinavian-parish-record-recovery", "archival-image-coverage-verification"]
checked: "2026-12-12"
checked_basis: "Read 2026-12-12"
capabilities: {"browse": ["public platform documentation", "historical map, aerial-photo series and proof images", "printed-volume pages", "population-index entries and underlying record images", "court-book images"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "request"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 653}
---

# Choose an ArkivDigital search and recover the underlying volume

Use this when an ArkivDigital name search and a browse of the historical volumes could give different results.

## Find the archive that created the volume

An archive-volume search leaves the person indexes unsearched. In *Arkivsökning*, select the archive holder and the volume covering the date. According to the ArkivDigital Q&A, use the country filter for Swedish records created outside Sweden [S1† @2026-12-12]. Check **Country** before assuming a Swedish-language congregation is filed under Sweden [S2 @2026-12-12] [S3 @2026-12-12].

## Find printed farm books and portrait volumes

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Opening a printed-volume page by AID sends its published historical image code to ArkivDigital. Use public bibliographic terms or the cited AID and keep identifying family details local. Answer the [privacy gate](../SKILL.md#privacy-gate) before the lookup.

Kathy Meade’s ArkivDigital handout routes *Svenska Gods och Gårdar* through **Arkivsökning > Arkivtyp > Tryckt litteratur**. Choose the volume for the locality and edition. The Österlen society’s Onslunda literature list gives AIDs `v951579.b3740.s374` for 1937 and `v948974.b4920.s492` for 1944. Use the AIDs to find the respective pages and verify each page heading and volume title before citing them. [S10 @2026-12-20] [S11 @2026-12-20]

For a regional portrait volume, start from its full title, county and year. For Onslunda, the local literature list gives AID `v1033612.b3540.s352` for *Porträttgalleri* (1931). The public transcription of *Porträttgalleri från Kristianstads län* includes Onslunda on printed p. 352. Open the portrait page by its AID and check the volume title and printed page against the citation. [S11] [S12]

If the volume has a *Personregister*, look up the surname there and open the printed page number. For example, the 1937 *Porträttgalleri från Östergötland* has its *Personregister* on pp. 1337–1371. Cite the portrait or biographical entry from the destination page. [S13]

## Run the separate person-index search

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The subject’s name, birth details and parish terms go to ArkivDigital. Clear the gate before submitting details about anyone who may be living and follow the Living people rule.

Search for the family in *Registersökning* even if an image is already open from *Arkivsökning*. According to the ArkivDigital Q&A, check the selected index description and use *Söktips* in simple search for the supported search syntax [S1† @2026-12-12]. Confirm the index under *Registerkälla* and note its coverage. Keep the index hit and the read image as separate locators [S3 @2026-12-12] [S4 @2026-12-12].

According to the ArkivDigital Q&A, check its separate death index for early Swedish deaths [S1† @2026-12-12]. Start with the index for a death from 1750 through 1799 [S5 @2026-12-12]. Use the provider's coverage description for the target parish and year, especially outside that range. Take a hit to the death book [S5 @2026-12-12].

## Read the employer in the 1940 source image

For a deceased person's workplace, according to the ArkivDigital Q&A, follow the *Sveriges befolkning 1940* index hit into its source image [S1† @2026-12-12]. Read the employer field in the census material and record any occupation separately. Leave the employer open when the field is empty [S6 @2026-12-12] [S7 @2026-12-12].

## Compare residences in the population indexes

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Population index searches send the historical locality and any entered identifying terms about a deceased resident to ArkivDigital. Use historical locality terms and deceased subjects. Answer the [privacy gate](../SKILL.md#privacy-gate) before submitting the query.

For a historical home locality, choose the separate *Sveriges befolkning 1940* index and start with the period village or parish. ArkivDigital’s published guide lists home locality among the search options. The catalogue lists property, village or urban block as details displayed under *Bostadsort* and gives a source-image link for each entry. Use the village or parish for the query and compare the full historical designation with the returned entry and image. Searching by the full designation remains unverified. If the locality search does not yield a match, leave the household unresolved until another source identifies the residence. [S6 @2026-12-20] [S14 @2026-12-20]

Compare confirmed deceased residents in the separate *Sveriges befolkning 1950* and *1960* editions when you need the residential property designation. The combined index may omit search fields offered by the individual editions. Record each edition’s designation and residents separately. If the same residents appear under a different designation, treat the parcel link as a lead and follow the [Swedish property-book designation history](land-index-book-series-recovery.md#swedish-property-books-follow-rooms-and-changed-parcel-identifiers). [S15 @2026-12-20] [S16 @2026-12-20]

## Check the court volume’s text coverage

Open the matching court, series and volume in *Arkivsökning*. The guide describes **Texttolk** as clickable on a text-interpreted volume [S17 @2026-12-20]. If no text view is available, browse the images by date. A broad release range can have gaps. ArkivDigital’s June 2026 release lists *Fryksdals övre tingslags häradsrätt*, *Domböcker m.m.*, 1610–1875, with gaps [S18 @2026-12-20]. After a text-search miss, check the exact volume and record which dates and pages you browse.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before submitting a query to ArkivDigital’s machine-text search, verify the exact appellate archive, series and volume, your access and the exact scope of records the query can return. Clear the full query, including all identifying names, places, dates and record references it sends. Also obtain any required permission for anyone who is or may be living. Keep the query local if any check is unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

ArkivDigital’s coverage announcement, read on 22 December 2026, lists machine-interpreted text for *Renoverade småprotokoll* dated 1701–1799 under *Advokatfiskalen* in both Göta Hovrätt and Svea Hovrätt. Identify the relevant appellate archive and verify text availability for the exact volume. If the volume offers text search and the checkpoint is clear, submit the cleared terms to search its text. If the text view is unavailable or the search misses, browse the images by date and log the dates and pages examined. [S20 @2026-12-22]

For a result from *renoverade småprotokoll*, cite the appellate archive and copy actually opened. Record the originating court separately when the heading or volume identifies it, so you can retrieve the local series [S17]. The [Swedish land-title workflow](swedish-land-title-record-recovery.md#trace-the-transfer) carries a registration date and act reference into the local protocol.

## Identify a court volume that needs photography

If an historical court book is missing from ArkivDigital, compare the court's archive inventory with the portal's volumes. Match court, series, volume and year.

**Privacy gate:** <!-- privacy-gate: request --> The archive and volume locator go to ArkivDigital and the resulting images are made available through the service. Check whether the volume contains data about anyone who may be living and clear the gate before sending such a request.

For an eligible undigitized court book, ask for the volume through *Beställningsfotografering* if the user approves the order. According to the ArkivDigital Q&A, choose the physical volume for the target court and year [S1† @2026-12-12]. Confirm eligibility and use the exact volume reference. Record the request separately from the image citation, and verify the image when it becomes available [S8 @2026-12-12] [S9 @2026-12-12].

## Find a historical aerial photograph

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The selected map area goes to ArkivDigital. Use a historical locality and leave current addresses or coordinates tied to a living or possibly living person out of the search. Answer the [privacy gate](../SKILL.md#privacy-gate) before using the map.

Open **Kartsökning > Flygfoton** for a historical Swedish locality and use an aircraft symbol to open the photographed series. If the view or proof is missing from that series, [check nearby flights and matching paper-print series](repository-photograph-collection-search.md#browse-neighboring-aerial-image-series-and-paper-copies) before recording a miss. When a *Råkopia* proof is available, inspect its front and reverse. The reverse may give a farm name or a resident. Attribute the note to the image and compare it with dated records before identifying the property or a resident. [S19 @2026-12-20]

## Sources

[Source bibliography and credits](../sources/arkivdigital-archive-and-index-search.md).

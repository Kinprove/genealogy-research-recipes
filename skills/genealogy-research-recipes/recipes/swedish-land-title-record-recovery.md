---
id: "swedish-land-title-record-recovery"
title: "Trace a Swedish property's title through the court books"
summary: "Follow a Swedish parcel through land-title books, court protocols and earlier records when a name search fails."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "SWEDISH-LAND-TITLE-RECORD-RECOVERY-01", "text": "A miss in the land-title book index leaves the earlier court search open."}]
handoff: ["land-index-book-series-recovery", "scandinavian-parish-record-recovery", "tax-roll-observation-workflow", "probate-case-document-inventory"]
checked: null
checked_basis: null
capabilities: {"browse": ["historical record catalogues and original images", "Lantmäteriet's Min karta", "Lantmäteriet's Historiska kartor", "Regionarkivet's Ritningsregistret"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "request"], "contact": []}
router: {"section": "Nordic countries", "group": "Denmark, Norway, Sweden and Iceland", "order": 1990}
---

# Trace a Swedish property's title through the court books

Use this recipe when a Swedish deed, parish entry or farm name is the starting point and the question is who held title to the parcel. Use [parish record recovery](scandinavian-parish-record-recovery.md) to trace its occupants and [tax-roll observations](tax-roll-observation-workflow.md) to read the annual roll.

## Contents

- Identify the parcel
- Choose the book for the place and date
- Trace the transfer
- Request the title act
- Return

## Identify the parcel

For a title-book search starting from the site alone, navigate to it on Lantmäteriet's *Min karta*. Turn on *Fastighetsgränser* and right-click the parcel for the current *fastighetsbeteckning* [S15 @2026-12-12]. Use the current-parcel history below to identify the period designation before selecting a volume.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Historiska kartor search sends the historical locality, survey action and any public parcel identifier entered to Lantmäteriet. Follow the [privacy gate](../SKILL.md#privacy-gate) and keep names and current residential addresses local.

For an obsolete mid-twentieth-century designation, find a local sheet of *Ekonomiska kartan* (1935–1978) in *Historiska kartor*. Use the county sheet index if you need the sheet number. Check the sheet date and compare the full parcel label, including its number. [S21 @2026-12-19] [S22 @2026-12-19]

For a village holding number from a *husförhörslängd*, use the survey year to choose a route. For a survey through 1875, look for the local survey in *Historiska kartor*. Choose *Sök detaljerade kartor* and select the county and municipality with locality or the parish. Set *Åtgärd* to the action documented on a [register card](land-index-book-series-recovery.md#swedish-property-books-follow-rooms-and-changed-parcel-identifiers) or another reliable locator. Leave *Åtgärd* blank when the action is unknown. Use *Laga skifte* only for that action. Match the numbered holding against the map and its description. Check whether the map depicts the building before using it as a locator in the title books. [S22 @2026-12-20] [S23 @2026-12-20] [S37 @2026-12-20]

Lantmäteriet’s service guide gives 1875 as the upper display limit for files from *Lantmäterimyndigheternas arkiv*. Check the years present for each locality. The *Ekonomiska kartan* sheets belong to *Rikets allmänna kartverks arkiv* and follow that map series’ own dates. [S37 @2026-12-20] [S38 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: request --> A cadastral-file request sends the historical locality and survey locators, plus any required reply details, to Lantmäteriet’s customer centre. Before sharing reply details, apply the [privacy gate](../SKILL.md#privacy-gate) and obtain explicit permission from the requester to send those details to Lantmäteriet’s customer centre. If the file may concern a living person, keep the request local until the [Record requests](../SKILL.md#record-requests) gate is satisfied.

For a survey after 1875, or an earlier survey file you cannot locate in the portal, request the cadastral file through Lantmäteriet’s customer centre. Use the historical parcel designation, locality, survey year and any act reference to identify it. Compare the map with the accompanying description when the file is available. [S37 @2026-12-20] [S23 @2026-12-20]

A village survey may omit the farm. Riksarkivet’s Ollarsgården example reports that the 1843 *laga skifte* did not include it. The 1857–1865 Karbenning household examination book supplies Olsbenning No. 1. The 1950 tax roll points to Olsbenning 1:6 before its incorporation into 5:1. Keep the 1:6 match as a lead to test against the parcel records. [S20]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Ritningsregistret search sends the historic public site or building name entered to Regionarkivet. Follow the [privacy gate](../SKILL.md#privacy-gate) and keep personal information local.

For a historic Göteborg site with an uncertain building location, search Regionarkivet’s *Ritningsregistret* by site or building name. Open the detailed entry for its date and reference. The catalogue lists a 1928–1929 map of Slottsskogen under series C, no. 9251. Check the map or drawing itself against the period parcel designation before choosing a title series. [S24 @2026-12-19] [S25 @2026-12-19]

**Privacy gate:** <!-- privacy-gate: request --> A parcel-history request sends the parcel locators, the fields needed and the requester’s reply email to Lantmäteriet. Before sharing reply details, apply the [privacy gate](../SKILL.md#privacy-gate) and obtain explicit permission from the requester to send those details to Lantmäteriet. Keep names and living people’s addresses local. If anyone concerned may be living, follow [Record requests](../SKILL.md#record-requests) and keep the request local until the gate is satisfied.

If you can supply the full designation the form requires, request parcel history through Lantmäteriet’s *Ta del av allmän handling* under *Uppgifter ur fastighetsregistret*. The standard extract gives selected fields, so specify the historical fields you need. If you have only an incomplete designation, continue identifying the parcel before ordering. [S26 @2026-12-20] [S27 @2026-12-20]

From a current designation, request *Tidigare fastighetsbeteckning* with the recorded dates and act references, and *Ursprung* for any parent properties. Follow the cited cadastral acts to verify which earlier units contributed to the present parcel and how. Keep distinct parents separate and leave the period designation open if the necessary link is missing. [S40 @2026-12-20] [S23 @2026-12-20] [S28 @2026-12-20]

From an obsolete designation, ask for the re-registration reference, any split-off parcels, the unit that received the remaining land on deregistration, and the reference for each act. Keep those candidate successors separate. Match the farmstead’s location against the dated cadastral acts and maps before choosing a successor parcel. [S26 @2026-12-20] [S28 @2026-12-20]

## Choose the book for the place and date

Identify the dated parish and its court, *häradsrätt* for a rural district or *rådhusrätt* where the town used one. Search the FamilySearch Catalog under that jurisdiction for Land and Property, and compare the series descriptions in Riksarkivet. Use *jordeböcker* to trace the property's tax listing [S1 @2026-11-22], [S2 @2026-11-22], [S5 @2026-11-22].

On a household examination page (*husförhörslängd*), use an explicit *ägare* or *äg.* beside a name as a lead to the title records, following the cue from the available excerpt [S7], [S8]. Record residence separately and leave ownership open until you check the land records.

If the *jordebok* names an owner, use the name to find the court record. Allow for a delay in recording a change, following the advice from the available excerpt [S7]. Date the transfer from the court record. Many nineteenth-century *jordeböcker* omit owners and occupiers by name [S9].

In ArkivDigital's *Arkivsökning*, look for *Jordeböcker* under *Arkivbildare*, following the route from the available excerpt [S7 @2026-12-12], [S10 @2026-12-12]. Check the county and volume year before relying on the result [S11 @2026-12-12]. For a gap, compare Riksarkivet's *Jordeböcker* collection with the county *landskontor* and district *häradsskrivare* holdings [S9 @2026-12-12].

For a Danish-period holding in Skåne, Halland or Blekinge dated 1524–1559, start with Rigsarkivet’s *Jordebøger fra Skåne, Halland og Blekinge* in Arkivalieronline, collection 20118569. Use the catalogue as a lead to the volume. The viewer’s page was unreadable at the time checked. Record an inaccessible volume as uninspected. Use a readable page to verify the year, district, village and tenure before citing a particular farm. [S16 @2026-12-19]

For a Skåne holding in the 1670s without a usable farm number, look for the *jordrevning* tax survey by the dated district, parish and village. Bengt Olsson’s account of Tullstorp points to Borrby parish and the 1670–1671 survey. Check the person’s recorded role and any farm number against the underlying entry, and verify any link to a later parcel separately. [S17] [S18]

For a historical *fäbod*, establish whether the transfer covered the land or only the building, following the distinction from the available excerpt [S7]. Require separate evidence of ownership for a building held apart from the land [S14].

For a farm leased from a manor, search its *godsarkiv* for *arrendekontrakt* or an *arrendebok*. Lund University Library’s *Skottorps godsarkiv* inventory lists twentieth-century lease bundles in volume 79 and a lease book for 1892–1906 in volume 80. Check the actual lease for the tenant, lessor, holding and terms. [S30]

If the estate archive has no online copy, check the collection’s custodian. Uppenberg’s source list places the Dufeke leases in a private estate archive and the Knutstorp leases at Riksarkivet in Lund. Verify present custody and access for the collection you need. [S31]

For a rural parcel around 1875–1933, use the *lagfartsböcker* database and follow the [Swedish property-book route](land-index-book-series-recovery.md#swedish-property-books-follow-rooms-and-changed-parcel-identifiers). For a town parcel, search the town court archive for the relevant year, starting with the title protocols or an older town lot book if the inventory lists one [S6 @2026-11-25].

For *fastighetsböcker* kept from 1933, check the jurisdiction and date coverage at a Riksarkivet reading room. The archive guide places these books in the *inskrivningsmyndighet* archives. If an obsolete parcel is missing from the active book, look for *avställda blad*. Check for a page reference on an active leaf or in a separate card register. Some withdrawn leaves are arranged by parish and parcel designation. [S19 @2026-12-19]

If the court listing lacks the older *lagfartsbok*, check the *inskrivningsdomare* holdings for the dated *domsaga*. Riksarkivet’s guide identifies that creator. Check the period in both creators’ listings. [S19]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> An ArkivDigital archive search sends the creator, county and district entered to ArkivDigital. Follow the [privacy gate](../SKILL.md#privacy-gate) and use only public historical archive details.

To check ArkivDigital’s archive catalogue, use its documented *Arkivsökning* and look for the creator’s historical name, with the *Län* filter where available. ArkivDigital’s public guide describes the *Arkivtyp* and *Län* filters. [S39 @2026-12-20]

The indexed text of Eva Johansson’s 2018 walkthrough describes using *Inskrivningsdomare* as the archive type and narrowing by county and court district. Confirm that the current viewer offers those controls before applying that example. [S29]

A miss in the land-title book index leaves the earlier court search open. The orders for *lagfartsböcker* and *inteckningsböcker* date to 1875 and took effect on 1 January 1876. For an earlier transfer, browse the court's *lagfartsprotokoll*, *inteckningsprotokoll* or *småprotokoll*, and check the *dombok* when the separate series is absent [S1], [S2], [S3].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Send ArkivDigital only the period farm name, court and years for the historical property. Keep living people's names and addresses out of the query.

For a transfer in 1701–1799, search by the farm's period name for *uppbud* and *lagfart* in ArkivDigital's *Maskinell texttolkning*, following the method from the available excerpt [S7 @2026-12-12]. Start with the 1701–1799 *renoverade småprotokoll* of Svea and Göta hovrätter, the copies sent by the local courts [S12 @2026-12-12], [S13 @2026-12-12]. Check whether the volumes cover the court and year you need. If the machine transcription yields no hit, browse the relevant local court series.

## Trace the transfer

When the online index misses a rural holding, check the opening leaves of the period *lagfartsbok* for an alphabetical property register. The indexed text of Johansson’s account points from Buskabygd No. 1 in Gällared parish to p. 87 of Faurås *häradsrätt*, CIb:15 (1875–1930). Verify the entry against the original register image before citing it. [S29]

Copy any fractional *mantal* with the holding named in the entry. Keep the fiscal assessment separate from any separately stated ownership share. Use the deed or survey to establish acreage, boundaries and buildings. [S19] [S34]

In the older procedure, follow each *uppbud* (announcement) through the later sessions and look for the final *fasta*. Carry forward the property name, applicants, acquisition type, deed date and court date. For earlier volumes without a usable name index, scan the margins for the farm or village and verify it in the entry [S2], [S4].

If the date of a nineteenth-century transfer is unknown, start from the earliest later title entry you can verify for the same parcel, following the backward route from the available excerpt [S7]. Take the registration date and act number into the corresponding *lagfartsprotokoll*. Use any reference to an earlier acquisition to choose the next volume in the relevant *häradsrätt* archive [S2].

Look for the prior-title document referenced in a registration from 1806 onward. Where an earlier inheritance has no registration, compare the probate inventory and parish entries and keep the transfer open until its basis is supported [S4].

If the *fångesman* column cites a *fastebrev*, use the date to find the transferor’s earlier title certificate. Check the *dombok* on the issue date and the *lagfartsprotokoll* for the third *uppbud* or the following sitting. If the record gives a different date, follow that reference. [S19] [S20]

When a title entry names a *stärbhus* as the transferor, record the estate of the deceased person in that role. Read the names of individual representatives separately where the entry gives them. [S33]

For a pre-1875 sale, look for the *köpebrev* in the protocol, its attachments or the court’s *Inneliggande handlingar*. Record the purchase price and read any accompanying *köpekontrakt* for separate terms. The Riksarkivet guide points to the Byholma mortgage protocol of 25 January 1839, § 15, where it reports both a deed and the accompanying contract reserving a room to the sellers. [S32] [S20]

When a title entry cites auction minutes as the acquisition document, use that reference to locate the minutes. The indexed text of Johansson’s Hallen account and image caption point to 30 April 1883 from Hallens *tingslags häradsrätt*, SE/ÖLA/10819/C III b/1, image 90001806_00045, room 7. Check the date and document type against the original title entry, then verify the matching minutes before citing that record. [S29]

Keep the last registered title dated when there is a gap after a death. Lantmäteriet’s handbook describes cases where an undivided estate remains under the deceased’s registered title across generations. Compare the probate inventory and any *arvskifte* for the parcel and share actually distributed. An heir’s interest in an undivided estate leaves acquisition of that parcel open. [S35] [S20]

## Request the title act

Before requesting an act registered before 1 June 2008, identify the historical municipality, registration date and act or paragraph number. Lantmäteriet refers older records to Riksarkivet [S26 @2026-12-20]. Stockholm City Archives lists its regional holdings into the 1930s and places later records at Riksarkivet Härnösand. Its site points to the shared Riksarkivet order form. Confirm the office that holds the series and which archive will receive the request before sharing reply details [S36 @2026-12-20].

**Privacy gate:** <!-- privacy-gate: request --> A title-act request to Riksarkivet sends parcel and act locators and the reply details the archive requires. Before sharing reply details, apply the [privacy gate](../SKILL.md#privacy-gate) and obtain explicit permission from the requester to send those details to Riksarkivet. If the record may concern a living person, keep the request local until the [Record requests](../SKILL.md#record-requests) gate is satisfied.

If Riksarkivet is the confirmed recipient, request the title act from Riksarkivet. Include the period designation, registration date and act or paragraph number.

**Privacy gate:** <!-- privacy-gate: request --> A city-archive title request sends the parcel, act locators and any required reply details to the confirmed city archive. Answer the [privacy gate](../SKILL.md#privacy-gate) and obtain explicit permission to share those details with that archive. Use the [Record requests](../SKILL.md#record-requests) gate if the record may concern a living person.

If a city archive is the confirmed recipient, ask the researcher to submit the title request to that archive through its specified channel. If the recipient of a shared form remains unclear, keep the request local.

**Privacy gate:** <!-- privacy-gate: request --> A title-act request to Lantmäteriet sends parcel and act locators and the requester’s reply email. Before sharing reply details, apply the [privacy gate](../SKILL.md#privacy-gate) and obtain explicit permission from the requester to send those details to Lantmäteriet. If the record may concern a living person, keep the request local until the [Record requests](../SKILL.md#record-requests) gate is satisfied.

For an act registered on or after 1 June 2008, request the title act from Lantmäteriet under *Akt/akter* in *Ta del av allmän handling*. Use the act designation in *Aktbeteckning* and describe the title document you seek. [S32 @2026-12-19] [S26 @2026-12-19]

## Return

List the period parcel designation, court, series, volume, folio and registration date for each step. Keep a tax listing, a dated occupant and a documented title transfer in separate fields.

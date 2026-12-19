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
capabilities: {"browse": ["historical record catalogues and original images", "Lantmäteriet's Min karta"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Nordic countries", "group": "Denmark, Norway, Sweden and Iceland", "order": 1990}
---

# Trace a Swedish property's title through the court books

Use this recipe when a Swedish deed, parish entry or farm name is the starting point and the question is who held title to the parcel. Use [parish record recovery](scandinavian-parish-record-recovery.md) to trace its occupants and [tax-roll observations](tax-roll-observation-workflow.md) to read the annual roll.

## Choose the book for the place and date

Identify the dated parish and its court, *häradsrätt* for a rural district or *rådhusrätt* where the town used one. Search the FamilySearch Catalog under that jurisdiction for Land and Property, and compare the series descriptions in Riksarkivet. Use *jordeböcker* to trace the property's tax listing [S1 @2026-11-22], [S2 @2026-11-22], [S5 @2026-11-22].

On a household examination page (*husförhörslängd*), use an explicit *ägare* or *äg.* beside a name as a lead to the title records, following the cue from the available excerpt [S7], [S8]. Record residence separately and leave ownership open until you check the land records.

If the *jordebok* names an owner, use the name to find the court record. Allow for a delay in recording a change, following the advice from the available excerpt [S7]. Date the transfer from the court record. Many nineteenth-century *jordeböcker* omit owners and occupiers by name [S9].

In ArkivDigital's *Arkivsökning*, look for *Jordeböcker* under *Arkivbildare*, following the route from the available excerpt [S7 @2026-12-12], [S10 @2026-12-12]. Check the county and volume year before relying on the result [S11 @2026-12-12]. For a gap, compare Riksarkivet's *Jordeböcker* collection with the county *landskontor* and district *häradsskrivare* holdings [S9 @2026-12-12].

For a Danish-period holding in Skåne, Halland or Blekinge dated 1524–1559, start with Rigsarkivet’s *Jordebøger fra Skåne, Halland og Blekinge* in Arkivalieronline, collection 20118569. Use the catalogue as a lead to the volume. The viewer’s page was unreadable at the time checked. Record an inaccessible volume as uninspected. Use a readable page to verify the year, district, village and tenure before citing a particular farm. [S16 @2026-12-19]

For a Skåne holding in the 1670s without a usable farm number, look for the *jordrevning* tax survey by the dated district, parish and village. Bengt Olsson’s account of Tullstorp points to Borrby parish and the 1670–1671 survey. Check the person’s recorded role and any farm number against the underlying entry, and verify any link to a later parcel separately. [S17] [S18]

For a historical *fäbod*, establish whether the transfer covered the land or only the building, following the distinction from the available excerpt [S7]. Require separate evidence of ownership for a building held apart from the land [S14].

For a title-book search starting from the site alone, navigate to it on Lantmäteriet's *Min karta*. Turn on *Fastighetsgränser* and right-click the parcel for the current *fastighetsbeteckning* [S15 @2026-12-12]. Match it to the period designation through the Swedish property-book route below before selecting a volume.

For a rural parcel around 1875–1933, use the *lagfartsböcker* database and follow the [Swedish property-book route](land-index-book-series-recovery.md#swedish-property-books-follow-rooms-and-changed-parcel-identifiers). For a town parcel, search the town court archive for the relevant year, starting with the title protocols or an older town lot book if the inventory lists one [S6 @2026-11-25].

A miss in the land-title book index leaves the earlier court search open. The orders for *lagfartsböcker* and *inteckningsböcker* date to 1875 and took effect on 1 January 1876. For an earlier transfer, browse the court's *lagfartsprotokoll*, *inteckningsprotokoll* or *småprotokoll*, and check the *dombok* when the separate series is absent [S1], [S2], [S3].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Send ArkivDigital only the period farm name, court and years for the historical property. Keep living people's names and addresses out of the query.

For a transfer in 1701–1799, search by the farm's period name for *uppbud* and *lagfart* in ArkivDigital's *Maskinell texttolkning*, following the method from the available excerpt [S7 @2026-12-12]. Start with the 1701–1799 *renoverade småprotokoll* of Svea and Göta hovrätter, the copies sent by the local courts [S12 @2026-12-12], [S13 @2026-12-12]. Check whether the volumes cover the court and year you need. If the machine transcription yields no hit, browse the relevant local court series.

## Trace the transfer

In the older procedure, follow each *uppbud* (announcement) through the later sessions and look for the final *fasta*. Carry forward the property name, applicants, acquisition type, deed date and court date. For earlier volumes without a usable name index, scan the margins for the farm or village and verify it in the entry [S2], [S4].

If the date of a nineteenth-century transfer is unknown, start from the earliest later title entry you can verify for the same parcel, following the backward route from the available excerpt [S7]. Take the registration date and act number into the corresponding *lagfartsprotokoll*. Use any reference to an earlier acquisition to choose the next volume in the relevant *häradsrätt* archive [S2].

Look for the prior-title document referenced in a registration from 1806 onward. Where an earlier inheritance has no registration, compare the probate inventory and parish entries and keep the transfer open until its basis is supported [S4].

## Return

List the period parcel designation, court, series, volume, folio and registration date for each step. Keep a tax listing, a dated occupant and a documented title transfer in separate fields.

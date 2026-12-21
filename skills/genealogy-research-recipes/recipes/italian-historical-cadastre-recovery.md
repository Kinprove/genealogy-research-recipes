---
id: "italian-historical-cadastre-recovery"
title: "Trace a historical Italian property through the cadastre and notarial acts"
summary: "Trace an Italian house or parcel from a named cadastral account to its map, successive holders and notarial transfers."
kind: "records"
scope: {"platforms": [], "tasks": ["catasto", "matricole dei possessori", "volture and trasporti"]}
privacy: "none"
gates: []
guardrails: [{"id": "ITALIAN-HISTORICAL-CADASTRE-RECOVERY-01", "text": "Keep the recorded holder, owner established by a deed and actual occupant as separate fields."}]
handoff: ["historical-place-name-resolution", "land-index-book-series-recovery", "historical-map-record-recovery", "italian-stato-civile-parish-record-recovery"]
checked: null
checked_basis: null
capabilities: {"browse": ["historical record catalogues and images"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Western Europe", "group": "Italy", "order": 1450}
---

# Trace a historical Italian property through the cadastre and notarial acts

## Choose the cadastre by place and period

Start with a historical comune or cadastral municipality, an approximate year and either a named person or a property clue. Keep the recorded holder, owner established by a deed and actual occupant as separate fields.

Use the relevant State Archive’s guide to identify the cadastre and the dates it covers for that comune. Check the Teresian series in Austrian Lombardy, the Napoleonic or other predecessor cadastres where they applied, the Gregorian series in former Papal territory and the later Italian cadastre. Check which series has maps and which has only descriptions. In Latina, earlier Gregorian maps could be reused by the Italian cadastre, so match the date and series on the register and the map before joining them. [S1 @2026-11-22] [S2 @2026-11-22] [S3 @2026-11-22] [S4 @2026-11-22]

For a locality in the eighteenth-century Kingdom of Naples, look for the *catasto onciario* compiled from the 1740s onward. Read this descriptive tax register by household for recorded property and assessed income. Use the written descriptions to identify candidate holdings and require separate evidence to place them on a map. [S1] [S6] [S7]

For the Kingdom of Italy’s *Nuovo Catasto Terreni*, look for original survey sheets under *catasto d’impianto*. The 1886 law authorized the land survey. Choose the comune’s sheet by its survey and revision dates. [S1] [S8]

**Florence, Catasto of 1427.** For property declared by a Florence city household, start with the Online Catasto form. Search the recorded head or declarer, using given name and patronymic when a surname is absent. Request the volume and page in the results. Brown’s data cover city assessments from 1427–1429 and may give only the first of several household heads or declarers. [S9 @2026-12-19] [S10 @2026-12-19] [S11 @2026-12-19]

When Brown gives a Florence `Location` code, compare the quarter and *gonfalone* together. Drago is code `14` in Santo Spirito and code `42` in San Giovanni [S10]. Keep both localities possible if the evidence names only Drago.

For a widow in Brown’s data, the `Patronymic` field gives preference to her deceased husband's name over her father's [S10]. Read the relationship wording in the *Campioni* before assigning either relationship.

Use the volume and page to read the corresponding entry in the *Campioni*, the official summaries. A test search for Strozzi returned volume 65, page 80, within the range on microfilm reel 122 for Santo Spirito, Nicchio. Match the name and place in the entry itself. For the household’s original declaration, look in the corresponding *Portate* and keep its reference separate. [S9] [S10] [S11] [S12]

Carry any recto or verso designation in Brown’s `Page` with the volume and check the household on the cited side [S10]. If the result supplies only a number, leave the side unspecified until you inspect the register.

For a place outside the city, identify its historical jurisdiction and search the appropriate *contado* or *distretto* series in the Florence archive. For example, the archive lists Fiesole in *contado* 165–166. A miss in the city search leaves the outlying locality open. [S9] [S13]

## Link a named holder or parcel to the map

From a name, use the holder’s index or matricola for that series, then follow the account or partita to the listed properties. From a known location, use the correct cadastral map and its parcel number in the corresponding parcel book. Record map sheet, parcel number, place, type of property, assessed yield where given, and the literal holder name. Match the number on the map and in the book before locating the house or field. [S1] [S2] [S3] [S4] [S5]

## Follow the parcel across transfers

Trace the parcel through the volture, trasporti or successor account. Follow changes in map sheet, parcel, ownership shares or parcel subdivisions. Preserve the cadastral change date and any separately recorded instrument date. Use the notary and act reference where stated to retrieve the instrument and determine whether the transfer was by sale, inheritance or another mechanism. [S1] [S3] [S5]

To decide whether a documented occupier owned or rented, compare separately dated evidence of occupation with the recorded holder, the underlying deed or a lease. A missing holder entry leaves tenure open. Use verified tenure and the recorded assessment as separate clues when describing economic circumstances. [S1] [S3]

Return a dated property chain with the cadastral series and folio for each entry, the parcel number and map sheet where available, and the notarial instrument or other basis for each transfer and tenure claim.

---
id: "estonian-municipal-and-civil-status-records"
title: "Find Estonian households in municipal and civil-status records"
summary: "Choose the Estonian archive search and the appropriate parish, municipal or civil-status register for a household and date."
kind: "records"
scope: {"platforms":[],"tasks":["vallaliikmete nimekirjad","perekonnaseisudokumendid","AIS","Saaga","vkj and ukj"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id":"ESTONIAN-MUNICIPAL-AND-CIVIL-STATUS-RECORDS-01","text":"A miss in an image portal or a text index covers only that search layer."}]
handoff: ["estonian-surname-and-household-recovery","estonian-byname-and-surname-recovery"]
checked: null
checked_basis: null
capabilities: {"browse":["Estonian archives catalogues, historical public records and finding aids"],"local_script":[],"extensions":[],"data_transfer":["third-party-tool"],"contact":[]}
router: {"section": "Central and Eastern Europe", "group": "Estonia and Latvia", "order": 892}
---

# Find Estonian households in municipal and civil-status records

Use this when a household passes from parish or revision records into Estonian local-government or civil registration records. For the earlier household's surname assignment, use [Estonian surname and household recovery](estonian-surname-and-household-recovery.md).

## Choose the search layer

Start at the English Virtual Reading Room (VAU). Use AIS to find archival descriptions and Saaga to browse digitised records. A miss in an image portal or a text index covers only that search layer. In AIS, search by historical commune, creator and record type. When a description offers *Vaata dokumenti*, follow it to the image. When there is no image link, retain the AIS reference and record the image access as unresolved [S1 @2026-12-12] [S3 @2026-12-12] [S10 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Read&Search query sends a subject's or parents' names and any birth details you enter to the National Archives of Estonia's Transkribus-hosted site [S4 @2026-12-12]. Before entering private data or details about anyone who may be living, apply the privacy gate in `SKILL.md`.

Search the Orthodox birth collection in Read&Search and open the digitised source from a hit. It covers birth metrics held by the National Archives from the 1838 reform to 1926. Estonian-language metrics from after independence lack text recognition, and Tallinn City Archives' congregational metrics are outside the collection. After a miss, vary the permitted recognition errors or browse the relevant register. Use Saaga or AIS to check material outside this search [S1 @2026-12-12] [S4 @2026-12-12].

## Follow a household into municipal records

In Saaga, use *Vallavalitsuste dokumendid* for *vallaliikmete nimekirjad*, the commune lists arranged by family and household from 1866 to 1918. Use the farm and family numbers to test continuity from the last soul revision. Compare the household members before accepting the link [S2 @2026-12-12] [S5 @2026-12-12].

For interwar *elanike nimekirjad* (resident lists), check whether Saaga includes the relevant municipal or tax-office fond and the specific year. Its portal heading is 1918–1940. Some listed fonds extend to 1944, but the collection description primarily covers municipal lists from 1918 to 1936. A fond's date range gives the span of its holdings. Verify the list's own dates and check AIS before using an absence as evidence of a move [S2 @2026-12-12] [S6 @2026-12-12].

If the nominal lists miss the household, inspect the commune administration files digitised in the first heritage project. Try welfare, tax and military-service lists and correspondence on schools or censuses. Check the document type before using a name as evidence that the person lived in the commune [S1 @2026-12-12] [S7 @2026-12-12].

For historical Tallinn residence in 1909–1929, check Saaga's listing for *Tallinna Aadressbüroo aadresslehed*. These address cards are a distinct residence source from the civil family lists [S1 @2026-12-12] [S3 @2026-12-12] [S11 @2026-12-12].

## Reconcile old and new dates

Preserve *vkj* as old style (Julian) and *ukj* as new style (Gregorian). In most of Estonia, 31 January 1918 Julian was followed by 14 February Gregorian. Check the record's own usage, especially on the western islands, where the National Archives documents earlier changes under German occupation [S2] [S8].

For a confirmed Julian date from 1801 through 28 February 1900, add 12 days. From 1 March 1900 Julian, add 13 days. Use a calendar converter for a Julian leap day that the Gregorian calendar omits. Carry the day count across month and year boundaries and keep the written date alongside the converted date [S2] [S8].

## Move from parish to civil registration

For events from 1 July 1926, look for civil-status records (*perekonnaseisudokumendid*) under the relevant county government or the Ministry of the Interior collection ERA.5201. Search the event register for the birth, marriage or death, and keep it separate from a family register that consolidates events. Check the Tallinn City Archives guide route for Tallinn family lists. Record a restricted entry as access pending [S2 @2026-12-12] [S3 @2026-12-12] [S8 @2026-12-12] [S9 @2026-12-12].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/estonian-municipal-and-civil-status-records.md).

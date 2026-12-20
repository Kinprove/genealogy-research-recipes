---
id: "burial-evidence-packet"
title: "Build a burial evidence packet from cemetery records"
summary: "Recover a cemetery entry, its photo or inscription, and the plot and register locators needed to check a burial."
kind: "records"
scope: {"platforms": [], "tasks": ["cemetery coverage, surname variants, Hebrew and civil inscriptions, death/burial discrepancies or a database hit that needs a cemetery-record follow-up", "names on a Soviet mass-grave plate"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "BURIAL-EVIDENCE-PACKET-01", "text": "Keep death, burial, inscription and database statements distinguishable. The result is a packet another researcher can inspect, with missing fields and unresolved discrepancies visible."}, {"id": "BUR-01", "text": "Keep death, burial, inscription and database statements distinguishable."}, {"id": "BUR-02", "text": "identity or conflicting-date conclusions belong to evidence-proof-judgment."}]
handoff: ["german-military-record-period-routing", "immigrant-congregation-origin-records", "soviet-personal-file-recovery", "us-20th-century-military-service-reconstruction"]
checked: "2026-10-07"
checked_basis: "checked 2026-10-07"
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["export", "link", "publish", "request", "third-party-tool", "upload"], "contact": ["contact"]}
router: {"section": "Records by type", "group": "Deaths, burials and memorials", "order": 3690}
---

# Build a burial evidence packet from cemetery records

## Contents

- Goal
- Before starting
- 1\. Check coverage before changing the name
- 2\. Search the recorded name fields separately
- 3\. Preserve the photograph and both inscriptions
- 4\. Carry the hit to the plot and cemetery records
- 5\. Keep a discrepancy open and choose the next record
- Prompt pattern

## Goal

Recover a cemetery entry, its available photograph or inscription, and the information needed
to locate the burial in the cemetery's own records. Keep death, burial, inscription and database
statements distinguishable. The result is a packet another researcher can inspect, with missing
fields and unresolved discrepancies visible.

## Before starting

Record the candidate's supported name forms and approximate place/date. Treat the candidate as
unresolved until the collected records establish identity. Use the research-documentation recipe
for the ordinary log and source-citation for citation construction; this packet adds cemetery
identifiers. Transcription and translation belong to ai-for-documentary-records, and identity or
conflicting-date conclusions belong to evidence-proof-judgment.

For MyHeritage lookups, have the researcher work manually in their own account. Use
permitted independent records and notes free of MyHeritage content for assistant analysis.
See the [manual workflow](../SKILL.md#how-to-use).

## 1. Check coverage before changing the name

Choose a database that covers the plausible cemetery or locality. In JOWBR, check the cemetery
inventory, including the cemetery section, before treating a name search as a coverage test.
JOWBR can contain inscriptions, cemetery-register information or published material, and a
photograph is present only when one was submitted. [O1]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A JOWBR person search sends the deceased’s name and any entered locality or other search terms to JewishGen. Answer the privacy gate in `SKILL.md` before submitting them.

According to the supplied GeneaVlogger excerpt, the presenters distinguish the cemetery search
from the burial search. [S239† @2026-12-12] In the [Cemetery Inventory](https://www.jewishgen.org/databases/cemetery/tree/cemlist.htm),
open the relevant cemetery or section and record any named contributor and underlying source
from its description. [S240 @2026-12-12] [S241 @2026-12-12] To find a person, use **Search Burial
Records** on the [JOWBR search page](https://jewishgen.org/databases/Cemetery/).
[S132 @2026-12-12]

According to the supplied GeneaVlogger excerpt, Hollander Waas reports adding a Baghdad burial
register to JewishGen. [S239† @2026-12-12] For a Jewish burial in Baghdad dated 1949–2001, search
JOWBR by name and look for the [**Burial Register 1949–2001** entry (`IRAQ-12554`)](https://www.jewishgen.org/databases/cemetery/jowbrshow.php?ID=IRAQ-12554).
[S132 @2026-12-12] [S241 @2026-12-12] Keep the civil death date and grave number as recorded in
the ledger. Verify the current plot before using that number on site. JewishGen leaves open
which grave numbers were preserved after the 1970s transfer. [S243 @2026-12-12]

Save each candidate's URL and the displayed cemetery/section. Open the full burial record when
available; in JOWBR the headstone icon identifies a supplied photograph, and **View Full Burial
Record** exposes the available fields and image. Leave missing fields empty. A result without a
photograph remains a useful locator, but the inscription has not been examined. [O1]

For a Jewish burial, search JewishGen's JOWBR or its copies on MyHeritage and BillionGraves.
Record the cemetery, reported birth and death details, age at death and any names supplied for
parents or spouse. Treat matching copies of the same JOWBR entry as one record for those details.
[P177 @2026-11-18], [P178 @2026-11-18], [P179 @2026-11-18]

When birth or marriage records are lost, check the Jewish cemetery’s own burial register.
[S193] According to the supplied Dzen excerpt, the author suggests using a documented Jewish
burial as indirect evidence of origin. [S192†] Carry the entry as evidence of burial and a clue
to the ancestor’s Jewish affiliation. Establish the links between generations from their own
records. [S194]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Tarnów burial lookup sends the deceased’s name and any entered date or locality details to JewishGen. Answer the privacy gate in `SKILL.md` before entering them.

According to the supplied Oren excerpt, check JewishGen for documented Tarnów markers.
[P468† @2026-12-11] Use cemetery inventory entry [POL-04989](https://www.jewishgen.org/databases/cemetery/jowbrshow.php?ID=POL-04989)
for Szpitalna Street and run a name search in JOWBR. [P469 @2026-12-11] A miss leaves the burial
open. Check the Tarnów cemetery committee’s separate grave survey as another source of
inscriptions and positions. [P470 @2026-12-11]

For a Jewish gravestone at Dzierżoniów (Reichenbach im Eulengebirge), browse the Polish
National Heritage Institute’s [cemetery gallery](https://zabytek.pl/pl/obiekty/cmentarz-zydowski-679021).
Use the Wratislaviae Amici gallery linked by Junkers as another image lead. Leave the burial
open after a gallery miss. [S66 @2026-12-12] [S67 @2026-12-12] [S68 @2026-12-12]

According to the supplied Velkovich excerpt, cemetery records can help trace Polish refugees
who died in Tehran after leaving the Soviet Union during World War II. [S61†] Keep the Polish
section at Doulab Catholic Cemetery and the Polish section at Tehran’s Jewish cemetery as
separate leads. For the Jewish cemetery, browse the Kresy-Siberia transcription’s Polish grave
list and record any row and grave number. [S62] [S64]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Doulab grave query can disclose the deceased refugee’s name and any entered grave number or cemetery filter to the Polish War Cemeteries in Iran site. Answer the privacy gate in `SKILL.md` before entering those details.

For Doulab, search the Polish War Cemeteries in Iran register by name with the cemetery set to
Doulab. Keep the grave number and the dates as listed and verify a candidate against other
evidence of the person’s identity. Leave the burial open after a miss. [S63 @2026-12-12]

For a Jewish burial in Bavaria, open the relevant cemetery in the Haus der Bayerischen
Geschichte’s **Friedhöfe A–Z** and inspect any photographs. Check **Namenslisten** separately
for a list for that ground. The lists are incomplete and chiefly transcribe German-language
inscriptions from photographs. A miss leaves burials with Hebrew inscriptions and unlisted
markers open. [P525 @2026-12-11] [P526 @2026-12-11] [P527 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A BLF cemetery search sends the deceased’s name and any entered dates or cemetery filters to the Bayerischer Landesverein für Familienkunde. Answer the privacy gate in `SKILL.md` before submitting those details.

In the [BLF cemetery database](https://www.blf-friedhofsprojekt.de/), choose **Gast** to search
the indexed gravestone and war memorial inscriptions. Check the project's cemetery overview
by locality, including the list of grounds outside Bavaria described by CompGen.
[S183 @2026-12-12] [S184 @2026-12-12] [S185 @2026-12-12]

If the guest entry shows no image, check BLF’s member photo-access guidance before ruling out
a photograph in its archive. BLF says its members can request grave photos for personal use.
Keep the image unexamined until you have seen it. [S183 @2026-12-12] [S186 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A paired BLF search sends the deceased’s name and any entered locality to CompGen’s Metasuche and the BLF projects. Answer the privacy gate in `SKILL.md` before submitting those details.

To look for both a marker and a memorial card, select only the BLF’s **Grabsteine** and **Sterbebilder**
in [CompGen’s Metasuche](https://meta.genealogy.net/) and search the deceased’s name. Distinguish
the BLF **Grabsteine** option by the society name in parentheses. Follow each hit to its own
collection and record type. [S183 @2026-12-12] [S187 @2026-12-12]

For a Jewish burial from Bamberg, check Walsdorf for the period from about 1650 to the
opening of the Siechenstraße cemetery in 1851. Check Zeckendorf for the earlier period
after resettlement. [P542] Walsdorf also served Bischberg, Burgebrach, Trunstadt and
Viereth. Look for its cemetery about one kilometre from the centre of Walsdorf on the
road toward Steinsdorf. Record the ground as a candidate until burial evidence places
the person there. [P525] [P528]

According to the supplied talk excerpt, Roger Lustig suggests checking the Königstraße cemetery in
Hamburg-Altona for either community. [S29†] The ground has Ashkenazi and Sephardic sections.
[S30] Use the Steinheim Institute’s *epidat* edition for Ashkenazi inscriptions and Michael
Studemund-Halévy’s *Biographisches Lexikon der Hamburger Sefarden* for Sephardic inscriptions.
[S31] [S32] If the affiliation is uncertain, check both sets of inscriptions before moving on.

For a Moroccan or Sephardic family in Praia, use the [Cape Verde Jewish Heritage Project’s Várzea signage photos](https://capeverdejewishheritage.org/march-6-2024-commorative-plaque-unveiling-ceremony-in-praia/)
to identify the Jewish plot within the municipal cemetery. [S173 @2026-12-12] On an authorized
visit, inspect the rest of the cemetery as well. According to the supplied Levy-Toledano excerpt,
she saw Sephardic surnames on markers outside the Jewish plot. [S172† @2026-12-12] Treat a surname
match as a lead and establish the person’s identity and burial from their own evidence.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Het Stenen Archief lookup sends the deceased’s name and any entered dates or cemetery filters to Stichting Het Stenen Archief. Answer the privacy gate in `SKILL.md` before submitting those details.

For gravestone photographs and data from Jewish cemeteries in the Netherlands, use the
cemetery selector in [Het Stenen Archief’s **Alle Data**](https://stenenarchief.nl/HSA_all/hsa_list.php?language=Dutch)
before entering a name. For Beth Haim, select **Ouderkerk aan de Amstel**. For a London burial,
check for the specific ground among the entries beginning **Londen**. [S44 @2026-12-12] [S45 @2026-12-12]
Open the marker image when supplied and leave the burial open after an archive miss. [S46 @2026-12-12]

For an early Ashkenazi burial at Muiderberg, check the Het Stenen Archief results for Field A
and inspect published photographs of individual markers. The survey has recovered stones
that sank below the surface, and some wooden markers decayed. Leave the burial open after
a miss in the published marker records. [S44 @2026-12-12] [S46 @2026-12-12] [S47 @2026-12-12]

According to the supplied Oren excerpt, a town associated with several relatives in a tree can
suggest where to look for an unlocated grave. [P468†] For Żarki, Myszków County, use the heritage
inventory to distinguish the former Jewish cemetery on Górki Street from the second ground on
Polna Street, opened in 1821. Compare the candidate’s burial date with the site history and use
the dated site photographs to check which ground is shown. [P477]

For historical Orthodox markers at Fasty, check the burial ground across the highway
from the parish church, as Paczkowski describes. [P290 @2026-12-12] Use inventory
entry `GEZ 12`, parcel `164`, for the cemetery around St Michael the Archangel
cemetery church. Browse the survey’s photographed markers for early inscriptions
and leave the burial open after a miss. [P290 @2026-12-12] [S264 @2026-12-12]

For Giegużyn (Gegužinė), check both village cemeteries even if the first map shows only one.
Paczkowski describes a second ground west of the village. [P543 @2026-12-11] Open Cemety
entry [1200](https://cemety.lt/public/cemeteries/1200) for the western ground and
[1297](https://cemety.lt/public/cemeteries/1297) for the eastern ground. Both pages show
the same office address in Palomenė. [P544 @2026-12-11] [P545 @2026-12-11] Use the
municipal cemetery list for a visit. It places the western ground by Senosios Gegužinės Street
and the eastern ground by Jonavos Street. [P546 @2026-12-11]

Check the municipal cemetery list for a Lithuanian village even if it had no parish church.
For Szyłany (Šilonys), use entry 45, **Šilonių kaimo kapinės**, by Liepabrasčio Street in
Palomenė eldership. [S20 @2026-12-12] Use Paczkowski’s selected Polish inscription readings
as leads to markers at that ground. [S209 @2026-12-12]

For Kowale (Kalviai) in Kaišiadorys district, check the old ground for the Polish inscriptions
in Paczkowski’s survey. The survey selected Polish inscriptions and did not visit the active
ground. [S19 @2026-12-12] Check the active ground separately after a miss. The municipal list
puts both grounds by Tyliosios Street in Kruonis eldership. Use entry `100` for the inactive
ground and entry `12` for the active **Kalvių kaimo naujosios kapinės**. [S20 @2026-12-12]

After a miss in Paczkowski’s [Niemoniuny (Nemajūnai) survey](https://danielpaczkowski.blogspot.com/2025/05/cmentarze-na-litwie-niemoniuny-nemajunai.html),
keep the wooded-hill cemetery in the search. His photographs selected markers with visible
Polish inscriptions. [S174 @2026-12-12] For a death in 1865–1936, check the parish death register
for any stated burial place. The Lithuanian State Historical Archives’ index of separate parish
fonds lists these registers under Nemajūnai (Nemaniūnai), fond `1044`. [S175 @2026-12-12]

For Żośle (Žasliai), browse Paczkowski’s [October 2023 photo series](https://danielpaczkowski.blogspot.com/2023/10/)
for selected Polish inscriptions at the parish ground away from the town centre. [S88] For
a site visit, use the Žasliai plan to distinguish the town cemetery at Petkaučizna from
the churchyard on Vytauto Street. Keep a caption’s reading with its photograph and leave
the burial open after a miss in the photo series. [S89]

For Dusmiany (Dusmenys), check the old parish churchyard around the wooden church on
the hill. Use Paczkowski’s [May 2025 survey](https://danielpaczkowski.blogspot.com/2025/05/)
for Polish inscription readings, including partial ones. [S97] Use Rupeika’s churchyard
description to locate the main gate above the steps from Dusmenų Street. [S98] Carry a
captioned name, death date or age as a reading of that marker.

For Polish inscriptions in Dusmiany (Dusmenys), check the active **Dusmenų kaimo kapinės**
on the eastern edge of the village as well as the old churchyard. Use Paczkowski’s June 2025
photo selection for readings from the newer ground. Keep its captions with that cemetery and
leave unphotographed burials open. [S207 @2026-12-12] [S208 @2026-12-12] [S217 @2026-12-12]

For Kozakiszki (Kazokiškės), browse the Polish-inscription photographs in Paczkowski’s
[November 2023 survey](https://danielpaczkowski.blogspot.com/2023/11/). The selection omits
photographs of unreadable churchyard inscriptions and leaves the newer cemetery on the
next hill unsurveyed. After a miss, check the churchyard directly and keep the newer
ground in the search. [S137]

Use the [Elektrėnai cemetery directory](https://bustora.lt/kapai/elektrenu) to keep the
two Kazokiškės grounds distinct. It lists **Kazokiškių kaimo I-osios kapinės** and
**Kazokiškių kaimo II-osios kapinės** separately. [S138 @2026-12-12]

For a burial at Strabla’s old Roman Catholic parish cemetery, use the heritage inventory
to locate the churchyard around the Church of the Ascension. [S110] Browse Paczkowski’s
[Strabla photographs](https://danielpaczkowski.blogspot.com/2023/12/stary-cmentarz-rzymskokatolicki-w.html)
for names and dates on the selected markers. Keep caption details separate from what the
stone shows and leave the burial open after a miss in the selection. [S109]

For a Jewish gravestone or memorial in Kleszczele, use the wooded site near the historic station
on the road toward Czeremcha, on the right when leaving Kleszczele. Paczkowski’s 2023 visit
and the International Jewish Cemetery Project’s earlier survey place the ground along that
road. [S203] [S204] Check these locators against the site before using the heritage designation.
The National Heritage Institute identifies an error in the location entered in a designation
decision. [S205]

For a Christian burial in Kleszczele, distinguish the two northern grounds. The Orthodox
cemetery lies east of the road toward Bielsk Podlaski and the Catholic parish cemetery west
of it. Check St. Sigismund’s churchyard on Kościelna Street separately. It is entry 7 in the
heritage inventory. Use Paczkowski’s churchyard account for the shrine-shaped priest’s marker
and the pharmacist’s marker. [S203] [S206]

For a Jewish burial at Jabłonka Kościelna, check the two former grounds separately.
Use Głębocki’s account to place the older ground on the hill near the Wysokie
Mazowieckie–Zambrów road and the newer ground on Strażacka Street. [S90] Keep both
grounds in the burial search after a field miss. Paczkowski and Głębocki describe
the loss of visible cemetery evidence. [P285] [S90]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Detroit Jewish burial lookup sends the deceased’s name and any identifying search terms to the Jewish Federation of Detroit’s Cohn index. Answer the privacy gate in `SKILL.md` before entering them.

For a reported Jewish death in metro Detroit, use **Find a Burial** in the [Irwin I. Cohn
Michigan Jewish Cemetery Index](https://cemetery.jewishdetroit.org/). Most entries concern deaths
from the mid-1800s through 1999, and the index has gaps. [P428 @2026-12-11] Keep the cemetery and
any supplied grave locator with the hit. Carry them to the Find a Grave marker photo request in
section 4 if a photograph is needed, as Diamond did after locating a Detroit burial. [P427 @2026-12-11]

A miss in Find a Grave, BillionGraves or another crowd-sourced site is not a coverage test,
especially for small, inactive or private-land burial grounds. Also check county-society
inventories, state cemetery surveys or commission databases, and state-archive or archaeological
survey files, which may not be digitized. Record each survey's title, date, holding place and any
registered cemetery number as a separate locator. A listing locates a burial ground, not who lies
in it. For older compiled transcriptions, check the local-history collection of the library or
historical society near the cemetery. Some hold 1930s WPA tombstone transcripts [P4], [P61], [P65].

For a U.S. cemetery, use [USGenWeb’s state menu](https://www.usgenweb.org/index.html) to reach the
county project. Browse its cemetery listings for a transcription filed under the ground’s name.
[S218 @2026-12-12] [S219 @2026-12-12] [S220 @2026-12-12] Use the county listings even when
the national Tombstone Transcription & Photo Project is unavailable. [S219 @2026-12-12]
Check the sections and survey date before using the absence of a name.

After a BillionGraves name search misses, open the cemetery’s own page. A photograph can be
present before its inscription is indexed. [P562 @2026-12-11] [P565 @2026-12-11]
Under **Volunteer**, open **View Images** and choose **Untranscribed images** to inspect the
photographs awaiting a reading. [P563 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A BillionGraves record’s outbound lookup can send the deceased’s name and any search fields carried by the link to MyHeritage. Answer the privacy gate in `SKILL.md` before following a person-specific lookup.

On a BillionGraves hit, read transcribed birth, marriage and death dates against the marker
photo. The birth, marriage and death record links under **Find More About** open MyHeritage.
[S12 @2026-12-12] [S13 @2026-12-12] Before following a **Find More About** record link, clear the
privacy gate. Check the source of the resulting entry before counting it as evidence independent
of the marker.

According to The Family History Guide, AccessGenealogy’s state listings are a route to U.S.
cemetery records. [P328† @2026-12-11] Open **United States Cemetery Records** and choose the state.
AccessGenealogy’s name search covers its own transcriptions. Check the state listing for other
cemetery sources even when the name search misses. [P329 @2026-12-11]

For Point of Graves Cemetery in Portsmouth, New Hampshire, read the gravestone inscriptions
across volumes 1 and 2 of *The New Hampshire Genealogical Record*. Follow the continuation in
volume 2 after page 20 of volume 1. [P312] According to the supplied Heritage Books excerpt, the
reprint pairs both volumes, so check both when using that edition. [P311†] [P313]

For a missing or illegible marker at the Old Burying Ground in Groton, Massachusetts, consult
Samuel Abbott Green’s 1878 *Epitaphs from the Old Burying Ground in Groton, Massachusetts* in
the [Library of Congress digitization](https://www.loc.gov/item/01011415/).
[S26 @2026-12-12] [S27 @2026-12-12] According to the supplied Just Genealogy excerpt, the
Heritage Books reprint provides the same route to an earlier inscription. [S24† @2026-12-12]
The Chelmsford Historical Society records the reprint as a facsimile. [S25 @2026-12-12]
Cite the page as a historical reading and leave present marker survival open.

According to the supplied Just Genealogy excerpt, Sue Baker compiled Hancock County, Indiana,
tombstone inscriptions. [P314† @2026-12-11] For a burial in the 1833–1933 span, consult her
*Hancock County, Indiana Tombstone Inscriptions: One Hundred Years, 1833–1933* in the Hancock County
Public Library’s Local History Room, `HANCOCK 929.5 B`. [P315 @2026-12-11] [P316 @2026-12-11] Treat
a match as an inscription reading. A miss leaves burials with missing or illegible markers open.

For a burial in the Mountain Valley area of Rockingham County, Virginia, consult Mary Marie
Koontz Arrington’s two-volume *Mountain Valley People*. According to the supplied Just Genealogy
excerpt and Rocktown History’s catalogue, it lists gravestones from 21 family graveyards and
Mountain Valley Church Cemetery. [P340†] [P341] At the church cemetery, keep the 2003 survey’s
section and row with any marker it locates. Where the survey credits Arrington for a burial or
an inscription detail, count that detail once across the book and survey. [P342]

For a historical burial in Washington County, Virginia, use the surname index to Catherine
McConnell’s *High on a Windy Hill* to recover the cemetery name. The Library of Virginia lists
the book at `MAIN F232 W3 M3`. [S33 @2026-12-12] [S34 @2026-12-12] [S35 @2026-12-12]
Carry that name to the cemetery’s own entry in the book. Use a confirmed family grave as a
lead for other burials on the same property and leave those burials open pending their own evidence.

For a Finnish archaeological register entry, save the site ID and read **Kuvaus** (description)
alongside **Tutkimukset** (investigations). Record the date and scope of fieldwork separately from
each reported feature or find and its source. The 2002 inventory did not visit
Sahrajärvi-Kuoliosaari (1000030045), even though it recorded the witness account behind the grave-like
depressions and skull finds reported in Kyläkoski’s excerpt. [P296† @2026-11-23], [P297 @2026-11-23],
[P298 @2026-11-23]

FamilySearch lists Full-Text under its Search menu. Sign in and try `cemetery` with the place name to locate digitized transcriptions [P64 @2026-11-19].

Keep each survey’s date with its reading of a stone that later broke or disappeared. Record whether the compiler read the inscription, relied on a local account or located the grave by dowsing. The Berks County preservation group reported that its compilation included dowsing-based locations and that it still found errors [P192].

At a plantation cemetery for enslaved people, log visible ground depressions as possible grave
locations even where there are no markers. On an authorized visit, note the depressions from the
surface without probing or disturbing the ground. Look for an existing cemetery delineation
survey to check their position. Leave the occupants unidentified from these features alone.
[P158], [P159]

In Interment.net, open the cemetery’s individual transcriptions and record the compiler, fieldwork
date and underlying source where given. Keep a register-based entry separate from a reading of a
stone. Before using any survey’s silence, compare the candidate’s burial date with the fieldwork
cutoff for that section. Carry a later or undated burial to the cemetery register. [P226 @2026-11-21], [P227 @2026-11-21]

For gravestone photographs in France, Belgium, Germany, the Netherlands or Spain, browse
Geneanet’s [cemetery directory](https://www.geneanet.org/cimetieres/geo) by country and town.
[S163 @2026-12-12] [S164 @2026-12-12] After a name-search miss, open the cemetery and read the
photographs. Volunteers can upload a photo before its names are indexed. Keep the burial
open if the gallery has no photograph of the marker. [S163 @2026-12-12] [S165 @2026-12-12]

When Geneanet lists several cemetery galleries for one town, match the cemetery name or
qualifier to the burial record. Browse each plausible gallery when the record gives only
the town. [S236 @2026-12-12] For Billy in Allier, check **D430** (collection `17917`)
and **Église** (collection `12711`) separately when both fit. [S237 @2026-12-12] [S238 @2026-12-12]

If the cemetery has cleared a grave, check Geneanet for an earlier photograph of the
inscription. Keep the photographed marker’s date and location separate from the grave’s
present status. [S163] [S165]

For a burial in Spain, start with a directory that lists the country. Interment.net’s country
browser omits Spain, so a miss there leaves the burial open. [S12 @2026-12-12] [S18 @2026-12-12]

To look for Spanish grave inscriptions in Geneanet’s **Salvemos nuestras tumbas** project, open
its [España cemetery directory](https://es.geneanet.org/cementerio/geo/ESP/espana) and browse by
province and town. [S12 @2026-12-12] [S14 @2026-12-12] [S15 @2026-12-12] Open the target cemetery’s
**Tumbas/Monumentos** gallery and read the available photographs when the name index misses.
[S16 @2026-12-12] [S28 @2026-12-12]

For the British cemeteries at Águilas and Bilbao identified by Alfaro de Prado, open the
[Gravestone Photographic Resource’s Spain directory](https://www.gravestonephotos.com/public/country.php?country=Sp).
[S12 @2026-12-12] Choose **Murcia** for Águilas or **Vizcaya** for Bilbao. The directory lists one
ground in each of those regions. [S17 @2026-12-12] For another Spanish cemetery, confirm it is
listed before interpreting a name search.

On a Find a Grave cemetery page, read **Photographed** as the share of that cemetery’s listed
memorials with photos. In the cemetery’s memorial map, a pin requires memorial GPS. Use the
memorial list as well as the map when looking for a name, and use the interment register to
check which burials the site omits. [P258 @2026-11-22] [P259 @2026-11-22] According to the supplied Morton tutorial excerpt,
check the cemetery-level photo counts. [P264† @2026-11-22]

According to the supplied Family Locket excerpt, check the GPS percentage before interpreting
a missing map pin. [S128† @2026-12-12] Read the percentage as the share of the cemetery’s
listed memorials with coordinates. The total number of burials is outside that measure.
[P259 @2026-12-12]

For marker photographs at Paris’s Montmartre Cemetery, open Geneanet’s cemetery collection
`7`. [P514 @2026-12-11] [P515 @2026-12-11] Browse the division given in the interment entry,
using **Division 027** for Division 27. [P516 @2026-12-11] Also browse **photos sans section
identifiée** for images filed without a division. Use the interment register to check burial
coverage. [P515 @2026-12-11]

For an Ulster burial, use the Ulster Historical Foundation’s **Graveyards in Ulster** to identify
candidate grounds and their records. Then check the separate gravestone inscription collections.
The **North Ulster Gravestone Collection** lists its burial grounds in the search form and contains
a partial upload. Leave the burial open after a miss.
[P269 @2026-11-22], [P270 @2026-11-22], [P271 @2026-11-22]

For a burial ground with no surviving markers, use deeds and local histories to locate the ground.
Build the burial list from named burials in church records, newspapers or histories that identify
the person’s burial. Retain the source for each name and leave individual plots unresolved unless a
record supplies them. [P226], [P228]

At an older churchyard, include uninscribed fieldstones and apparently open ground when you
check which areas a marker inventory could have missed. Compare the inventory with any dated
burial plan or survey. [P417] The National Register nomination for Jersey Baptist Church
Cemetery in Davidson County, North Carolina, describes widely scattered stones and infers
graves without monuments. [P419] Estes reports that ground set aside for expansion already
held older unmarked graves. [P418]

At a former burial ground, use recollections of uninscribed fieldstones or displaced markers
as site leads. [S252] Where later construction blocks inspection, compare its footprint with
the earlier cemetery locator and mark the overlap as unexamined. Leave individual burials
open after a search limited to exposed ground. [S254]

According to the supplied Oren excerpt, fragments may be recovered even when a Jewish cemetery
has no standing markers. [P468†] For Tuszyn, check the cemetery guardians’ 2021 recovery report
for partial readings and the preservation project’s photographs for documented fragments.
Record the fragment’s reading, where it was found and where it was displayed or returned,
when known. Leave the grave location open without burial evidence. [P471] [P484]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Brest inscription lookup sends the deceased’s name and any entered locality to JewishGen or the Foundation for Documentation of Jewish Cemeteries in Poland. Answer the privacy gate in `SKILL.md` before submitting those details.

**Privacy gate:** <!-- privacy-gate: contact --> A request for the Brest catalogue link sends the cemetery name and the sender’s reply details to The Together Plan. Answer the privacy gate in `SKILL.md` before sending. Keep names and family records out of the request.

For Brest-Litovsk (Brisk), follow the [project’s link to its reclaimed headstone catalogue](https://www.thetogetherplan.com/the-brest-litovsk-cemetery-memorial-the-exciting-next-steps/).
[S130 @2026-12-12] Search for the deceased’s inscription among whole stones and fragments.
If the catalogue link fails, search JOWBR for the deceased’s name with Belarus as the region.
[S132 @2026-12-12] Check whether the hit belongs to the Brest entry derived from the
reclaimed stones, [cemetery ID `BEL-04814`](https://jewishgen.org/databases/cemetery/jowbrshow.php?ID=BEL-04814).
[S131 @2026-12-12] Record the entry and any stone or fragment identifier it supplies.
Leave the burial open after a miss and use separate evidence to place the original grave.

According to the supplied Center for Jewish History excerpt, ask The Together Plan for the
catalogue link if the published link fails. [S129†]

According to the supplied Oren excerpt, an earlier catalogue can identify a marker detached
from its base in Lublin’s old Jewish cemetery. [P468†] Consult Andrzej Trzciński’s
*Świadkiem jest ta stela: stary cmentarz żydowski w Lublinie* for the catalogue entry.
Check the source of each reading, including any earlier photograph or transcription, and
keep the detached marker’s location separate from the grave. [P473] [P474]

Compare dated cemetery transcriptions word by word, including older editions: a stone legible to a 1940s compiler may have worn away by the 1990s [P118]. Record the compiler and date for each reading and check disputed words against an image or the surviving stone [P146].

For eighteenth-century Jewish burials in Charleston, check the Coming Street Cemetery section of
Barnett A. Elzas’s 1903 transcription [S286], as the presenter did according to the supplied
lecture excerpt. [S285†] For Moses Cohen’s 1762 marker, read Elzas’s entry on page 81 and compare
the Hebrew text and prose translation in Jacob Kabakoff’s separate 1965 study. [S286] [S287]

After a marker miss at Meeting House Cemetery in Pittsford, Vermont, check Margaret R. Jenks’s
*Pittsford and Proctor Cemetery Inscriptions, Rutland County, Vermont* (1992). Dwyer dates the
field inventory to 1991. [S149] [S150] Look under Pittsford in the Vermont Historical Society’s
cemetery-listings index for Jenks’s compilation under `929.3/VT/P687sj`. [S151]

For Friedens Cemetery in St. Louis, check *StLGS Quarterly* 24(4), winter 1991, indexed for
1876–77, and Mabel Faatz’s cemetery account in 9(4), December 1976. [P405 @2026-12-11] The
St. Louis County Library lists the quarterly for both years. [P407 @2026-12-11] For the 1982
lead, use volume 2 of *Old Cemeteries, St. Louis County, MO*. [P405 @2026-12-11] The library’s
cemetery listing gives CD reference `F14`. [P406 @2026-12-11] Elder suggests checking the articles
for an earlier marker reading, according to the supplied video excerpt. [P403† @2026-12-11] Verify
that the entry actually transcribes the target marker before comparing the dates.

A marker search can miss early Acadian burials at Fort Anne in Annapolis Royal because the
wooden crosses used during the French period deteriorated.
Search the Nova Scotia Archives' St. Jean-Baptiste parish registers for 1702–1755 when the
date fits. Retain the parish entry and leave the plot unresolved unless another record locates it.
[P194 @2026-11-20], [P195 @2026-11-20], [P196 @2026-11-20]

For the location of a pre-Expulsion burial at Fort Anne, open Mapannapolis’s Garrison Graveyard
map. [P446 @2026-12-11] [P447 @2026-12-11] Distinguish the unmarked French and Acadian burial
ground from the British cemetery at the same site. Record a radar anomaly the project
identifies as a possible grave under that classification. Leave the occupant unidentified
unless a separate source links the person to the plot. [P448 @2026-12-11]

For a Port Royal burial after the Saint-Jean-Baptiste church burned in 1690, keep the old
cemetery beside the fort in the search. [P517] [P518] Track its footprint using the 1686 plan
and the description of the 1706 plan. Keep the later places of worship as separate locators.
[P519] Use the burial act’s wording to distinguish the fort cemetery, Saint-Laurent upriver
and the Croix du Cap. Leave the cemetery open if the act names only the parish. [P518]

For a possible seventeenth-century burial upriver from Port Royal, include the
Saint-Laurent chapel cemetery at Beaulieu, near present-day Belleisle. [S271] Kerr
documents use before 1710. Keep an individual 1670s burial open until evidence
places it there. [S274]

For a Melanson Settlement burial, keep the Port Royal parish cemetery in the search when the
family’s denomination is uncertain, as Estes suggests. [P580] For 1754, check the parish acts
for Sainte-Anne. LeBlanc tentatively locates that ground at present-day Stoney Beach. Leave its
use for a seventeenth-century burial unresolved. [P581]

At Grand-Pré, check the St-Charles-des-Mines burial compilation from the three surviving
1707–1748 parish registers. Count only entries that actually place the burial at this cemetery.
Keep an unrecorded burial possible after a missing entry or marker. Use the mapped grave shafts
and Herbin Cross to locate the burial ground and leave individual graves unassigned.
[S53] [S54] [S55] [S56]

For a pre-Expulsion Pisiquid burial, check Sainte-Famille on Gabriel Road in Falmouth
for the parish established in 1698. From the 1722 division onward, include
Notre-Dame-de-l’Assomption when the household might have belonged to either parish.
[S271 @2026-12-12] [S272 @2026-12-12] [S273 @2026-12-12] Use Fort Edward Hill to locate
the latter parish church. Keep its cemetery location unresolved. Fowler's assessment
discusses both Burying Island and a possible site nearer the church. [S272 @2026-12-12]

For a mid-eighteenth-century burial in Duxbury, Massachusetts, check the Old Burying
Ground on Chestnut Street, also called the Myles Standish Burying Ground, by the first
meeting-house site. Estes proposes it for an Acadian exile buried in 1767. [S166] [S169]
Keep Dingley Cemetery on West Street in the search as well. The town lists both grounds
for that period. Assign the burial to a ground only when a record places it there. [S170]

At Rochefort Point, use Burgess’s cemetery map and account of storm damage to bound the
area represented by a present-day marker search. Account for shoreline erosion that exposed
or destroyed burials. Keep a burial open after a search of the surviving ground. [P517] [P520]

According to Donald Lines Jacobus, the WPA index is a route to Connecticut gravestone
inscriptions [P213† @2026-11-20]. If a town's death entry is missing or its stone is unreadable,
search the Charles R. Hale Collection's statewide index. Check the town's circa-1934
cemetery transcriptions for the inscription and its reported death date. In FamilySearch's Hale index,
check whether the hit points to a cemetery transcription or a newspaper notice.
[P214 @2026-11-20], [P215 @2026-11-20]

For an Iowa burial, search the 1930s WPA Graves Registration Project transcription that IAGenWeb
hosts at iowawpagraves.org. A Wayback Machine capture of 17 January 2026 lists 656,621 records from
82 counties and names the 17 counties the project never indexed: Appanoose, Benton, Cherokee,
Clinton, Dallas, Des Moines, Dubuque, Hardin, Humboldt, Ida, Iowa, Jasper, Lyon, Monona, Osceola,
Pottawattamie and Warren [P151 @2026-11-16]. In those counties a miss is a coverage gap; elsewhere
a miss leaves the individual burial unresolved. A presenter thought the WPA might have skipped Henry County [P150 @2026-11-16]; the captured county list gives 3,379 records there [P151 @2026-11-16]. Check the lists for the people they actually include: the Tama County transcription for Day Cemetery names Mary A. Blazer [P152 @2026-11-16]. Its contributor could not tell whether the workers read the stones or used courthouse death records or obituaries. Cite the WPA transcription and verify the entry against a stone, photograph or cemetery record.

Include county cemetery books based on the WPA survey, as discussed in the supplied Just
Genealogy excerpt. [P150] For Wapello County, use Diana Crisman Smith’s *Wapello County, Iowa
Cemetery Records*. Use its surname finding aid to identify the cemetery and look up the entry
in that cemetery’s list. When the book and an online entry both derive from the same WPA
record, count them as one evidence chain. [S65]

German graves are reassigned after a rest period (Ruhezeit), and small children rarely received
permanent stones. A gravestone survey such as the CompGen Grabstein-Projekt
(grabsteine.genealogy.net) therefore under-represents older burials, above all infants and young
children from around 1900 and earlier. A missing child there is an expected gap, not a negative.
Do not rebuild a sibship from the stones. Take child deaths from the civil (Standesamt) or church
death and burial registers. [P53, P54]

Before a CompGen name search, browse the locality in [GeoVis](https://geovis.genealogy.net/)
with the **Grabsteine/Friedhöfe** layer (CEM) selected. Use pins to identify candidate cemetery
surveys. Leave coverage open if a ground has no pin. A survey can be missing from the map
while data entry is in progress or when coordinates are missing. [S79 @2026-12-12] [S80 @2026-12-12]

If a cemetery is missing from the public Grabstein-Projekt list, log it as unlisted.
Keep any dated report of photography separately. A photographed ground can still
be awaiting processing and publication. Check for the cemetery’s release before
repeating the name search. [S259 @2026-12-12] [S263 @2026-12-12]

For Meißen, use CompGen’s 2023 survey report to look for the specific cemetery and check the
cathedral and Frauenkirche epitaphs separately. [S245] For earlier copies of church inscriptions,
check Gotha’s `Chart. B 212`, folios `183v–185r` for the cathedral and `190v–191v` for the
Frauenkirche and cathedral. [S246]

For a Soviet burial at Meißen or Tetschen-Falkendorf, check the military cemetery survey leads
in the same CompGen report. [S245] At Tetschen-Falkendorf, compare the inscription with the
[Red Army memorial survey for Děčín-Folknáře](https://www.vets.cz/vpm/11812-hroby-vojaku-rude-armady/).
[S247]

For a nonresident reported to have died in Germany, keep the death open after a
Grabstein-Projekt miss. A death can be recorded in Germany even when there is no German
marker. [P529 @2026-12-11] Where civil registration applies, use the reported place of death
to identify the relevant death register. [P530 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A repeat gravestone query sends the deceased’s name and any cemetery filter to CompGen’s Grabstein-Projekt. Answer the privacy gate in `SKILL.md` before entering them.

Record the survey date with a miss in CompGen’s Grabstein-Projekt. Once the project adds
or revises coverage for the cemetery, repeat the named gravestone search. A new survey
can add markers for deaths in years you already searched. [P529] [P531]

If the stone was erected after the first survey, look for a later round of photography of the
same cemetery. CompGen’s March 2025 report describes captioned photographs of newly erected
stones added even decades after the initial survey. [P582]

For a burial in the historical Vogtland, check CompGen’s coverage on both sides of the
German–Czech border. The 2024 survey report describes photographed grounds in the
Vogtlandkreis and selected places in the Erzgebirge, the Zwickau area and the Czech border
region. [P570]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A CompGen inscription query sends the deceased’s surname and any cemetery filter to the Grabstein-Projekt. Answer the privacy gate in `SKILL.md` before entering them.

For a covered cemetery, search the transcribed names for the deceased and open the
linked marker photograph if available. [P570 @2026-12-11] [P571 @2026-12-11]

For a missing marker at a German cemetery, read the cemetery’s own *Friedhofssatzung*
and identify the grave's class before estimating when the plot could be reused.
[S259 @2026-12-12] In Bonn, a *Reihengrab* returns to the city at the end of the
applicable *Ruhefrist*, a *Wahlgrab* can have its usage rights renewed, and honorary or
historic graves have separate rules. Use the applicable period for the specific ground.
[S260 @2026-12-12]

If a missing stone may have been cleared after the grave’s rest period, check any earlier
CompGen survey photograph for its inscription. Compare the survey date with any documented
removal date and keep the image’s locator with the reading. [P570] [P572]

For a recent death, keep a CompGen photograph miss open through the project’s publication delay.
Its documented rule hides photos of stones naming someone who died in the current or previous
calendar year. [S1 @2026-12-12] [S3 @2026-12-12] [S4 @2026-12-12] Repeat the CompGen photo lookup
from 1 January of the second calendar year after the recorded death year.

For a historical German burial in the Schluckenauer Zipfel (Šluknovský výběžek), use the
[survey guide](https://www.sudeten.de/api/assets/f647c5da-bc79-4669-995a-47ff5f1c18e2#page=2)
to choose the ground by its Czech or German name. Browse its name list and marker photographs
in CompGen’s Grabstein-Projekt. [S190] [S191] According to the CompGen account republished on
genealogy.net, Weise catalogued surviving, legible German markers and omitted individual graves
without a surviving inscription or stone. [S188†] [S189] Leave the burial open after a miss.

For Monheim am Rhein, use CompGen cemetery ID `8801` as the locator for the Baumberg survey
announced in 2023. [S1 @2026-12-12] Match it to **Kommunalfriedhof Baumberg** in the city’s list,
which gives **Kommunaler Waldfriedhof** its own entry. [S2 @2026-12-12]

For a historical burial around Weseritz or Plan, leave the burial open after a marker miss.
According to the supplied CompGen excerpt, Müller reports postwar removal or destruction of
stones and relocation of some survivors. [P552†] The survey records surviving markers across
cemeteries with very different levels of preservation. [P554] [P555]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Czech gravestone lookup sends the deceased’s name and any cemetery filter to CompGen’s Grabstein-Projekt. Answer the privacy gate in `SKILL.md` before submitting those details.

For a marker around Weseritz or Plan, find the cemetery under its Czech or German name in
Sven Müller’s **Friedhöfe** galleries. [P553 @2026-12-11]
According to the supplied CompGen excerpt, Müller contributed his survey to the
Grabstein-Projekt. [P552† @2026-12-11] If a name lookup is needed, search the CompGen inscription
entries for the deceased. For close reading, use the full-resolution photos in Müller’s own
gallery. An index hit and Müller’s photograph can derive from the same survey. [P554 @2026-12-11]

For the site history and survey context around Weseritz and Plan, look up Müller’s German–Czech
*Historische Friedhöfe in Weseritz, Plan und Umgebung*, paperback ISBN 9783754346419.
According to the supplied CompGen excerpt, the booklet grew out of the marker survey. [P552†]
Use the booklet to interpret the cemetery and keep any individual inscription under its own
photograph or transcription locator. [P554] [P556]

For Sanok’s new Jewish cemetery on Kiczury Street, leave a burial open after a marker search
misses. According to the supplied Center for Jewish History excerpt, stones were reused as
building materials. [P560†] POLIN dates the ground to the nineteenth century and documents the
use of headstones as paving in 1942–1943. Treat surviving stones displayed in the southwest
corner as inscription evidence and keep their original plots open. [P561]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Ludwigshafen gravestone lookup sends the deceased’s name and any cemetery selection to CompGen’s Grabstein-Projekt. Answer the privacy gate in `SKILL.md` before entering those details.

For a burial in Ludwigshafen am Rhein, choose the ground from CompGen’s
[Ludwigshafen cemetery list](https://www.compgen.de/2022/05/dokumentation-der-ludwigshafener-friedhoefe-abgeschlossen/).
[P421 @2026-12-11] Search its gravestone index for the deceased’s name and open the marker
photograph when available. [P421 @2026-12-11] [P422 @2026-12-11] Check the separately listed Jewish, urn and
military sections of the Hauptfriedhof when they fit the burial. [P421 @2026-12-11]

The Ludwigshafen survey photographed and indexed markers from October 2020 through April
2022. Few pre-1900 graves survived in the surveyed grounds. [P421] After a miss for a pre-1900
burial, keep it open and check the civil death or church burial registers.

For Dresden’s Eliasfriedhof, browse the [Förderverein’s surname directory](https://eliasfriedhof.de/persoenlichkeiten/namensverzeichnis/)
for leads from Eck’s inventory of grave locations. [S162 @2026-12-12] Look for accompanying
marker photographs in the Grabstein-Projekt. CompGen records the association’s contribution
of a name list and photographs in its 2024 survey announcement. [S161 @2026-12-12]

For Melaten in Köln-Lindenthal, use cemetery ID `9860` to locate the [main CompGen name
list](https://grabsteine.genealogy.net/namelist.php?cem=9860) documented in 2026. [S71]
From the available excerpt of CompGen’s December 2025 announcement, identify the separate
war-grave survey and check it when a war grave fits. [S69] [S70] [S71]

For a Second World War or Nazi persecution victim at Melaten, also browse **Köln-Melaten**
in the [NS-Dokumentationszentrum’s cemetery index](https://nsdok.de/Friedhoefe). Its database
starts from official grave lists and excludes First World War deaths. Keep a hit with its own
grave locator. [S72 @2026-12-12] [S73 @2026-12-12]

Keep the burial open after a Melaten name-list miss. From the available excerpt of CompGen’s
survey report, account for inscriptions that could not be assigned confidently, were overgrown
or no longer visible, and details withheld by relatives. [S69] [S70] Take a known grave
locator to the interment record and leave the reason for an individual missing name open.

For a sixteenth- or seventeenth-century burial at Saint-Pierre de Laleu in La Rochelle,
check which years the surviving inscriptions actually represent. Estes describes much later
markers. [P488 @2026-12-11] The city dates a transfer of burials from inside the church to
1850–1860. [P489 @2026-12-11] For a burial dated within 1593–1663, browse Laleu’s parish register
`G G 2 bis` at the Archives départementales de la Charente-Maritime. [P490 @2026-12-11] A missing
marker leaves the earlier burial open. Use the register for the burial and record a later
transfer only if evidence identifies the person moved.

Swedish and Danish graves are leased, so expect missing stones there too. A Swedish grave right
(gravrätt) now runs 25 years; older rights ran 50 years or in perpetuity. An unrenewed grave returns
to the cemetery administration, which takes the stone into its care, and the plot can be reused 25
years after the last burial. A Danish grave is cleared (sløjfet) once its protection period
(fredningstid) has ended and the lease is not renewed: the family may take the stone, the cemetery
may store it for a time, and unless it is registered as worth preserving (bevaringsværdig) it may be
discarded. An emigrated family left nobody to renew, so a missing stone there is weak evidence that
nobody was buried. Take the burial from the parish burial register and the cemetery's grave
register. Then check the cemetery wall or lapidarium, where some cemeteries keep selected older
stones. [P61, P62, P63]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Swedish grave search sends the deceased’s name and any entered dates, locality or cemetery filters to the selected grave-search service. Answer the privacy gate in `SKILL.md` before submitting those details.

According to the supplied ArkivDigital excerpt, use Svenska kyrkan’s
[Hitta gravplatsen](https://www.svenskakyrkan.se/begravning/om-gravratt/hitta-gravplatsen)
to choose a service for the cemetery administration. [S152† @2026-12-12] [S153 @2026-12-12]
Search the deceased’s name in the service
that covers the ground. [S171 @2026-12-12] In SvenskaGravar, use the grave position on the
cemetery map when the result supplies one. [S154 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: contact --> A Swedish grave-register inquiry sends the deceased’s name, any known burial date and cemetery, and the requester’s reply details to the local cemetery administration. Answer the privacy gate in `SKILL.md` before sending.

After a Swedish grave-search miss, ask the cemetery administration to check the **gravbok**
or **gravregister** for the burial and any recorded end of the **gravrätt**. According to the
supplied ArkivDigital excerpt, an administration may omit entries from its online search.
[S152† @2026-12-12] [S155 @2026-12-12] Use a recorded grave-right end date to check possible
reclamation and keep the original interment separate from the plot’s present use.
[S156 @2026-12-12]

For a Hietaniemi burial with no exact locator in Hautahaku, check contemporary newspaper
coverage for a description of the marker. File any description under its issue date as
evidence of the historical marker. [P456 @2026-12-11] Hautahaku omits some historical graves
and graves with expired tenure. [P457 @2026-12-11] Leave the present plot and any reuse
unresolved without separate cemetery evidence. [P458 @2026-12-11]

For an Israeli burial, work from the burial society (חברה קדישא, chevra kadisha) that served the
place. Nationwide aggregators are incomplete:
MyHeritage's Israel grave collection, built with BillionGraves, covers 138 cemeteries and says it
does not hold every grave. [P40] So a miss there, in JOWBR or in Find a Grave is not a negative.
Find the society in the Israel Genealogy Research Association (IGRA) list of burial societies, which is based on
the Ministry of Religious Services lists, and ask it for the entry when contact is authorized. [P39]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> An Israeli gravestone query sends the deceased’s name and any entered death or burial place to MyHeritage. Answer the privacy gate in `SKILL.md` before entering those details.

For an Israeli gravestone, search MyHeritage’s **BillionGraves** collection with Israel as the
death or burial place. [S74 @2026-12-12] [S75 @2026-12-12] [S76 @2026-12-12] To find Hebrew entries
from a Latin-script query, allow results from other languages under **+ More** in MyHeritage’s
historical records search and narrow to **BillionGraves**. [S77 @2026-12-12] Run a documented Hebrew
spelling as its own query. [S76 @2026-12-12]

Use a cross-language **Record Match** already offered for a MyHeritage tree profile as a lead to
the gravestone. Keep the platform’s transliteration with the index entry and read the inscription
from the marker photograph. [S74 @2026-12-12] [S78 @2026-12-12]

Search the heritage inventory once for the burial ground and again for individual markers. In a 2022 MACRIS search, Plymouth’s Old Burial Hill survey was under `Burial Ground` and individual markers appeared under `Object` [P38]. Keep the category and locator for each item.

For a published necropolis or burial list, record what it was compiled from: cemetery documents
or monuments, or the death section of parish metrical books. Treat the two kinds as separate
sources and compare them where both exist. A list built from death entries records deaths in the
parish, not observed graves, though it may be the only option once a cemetery has been destroyed.
A highly selective compilation, such as the consistory lists described in the
[necropolis-list discussion](https://rodgersforum.borda.ru/?1-7-0-00000136-000-0-0-1774709430=),
is not a coverage test, so a name missing from it proves nothing. The thread reports no result
from comparing the two kinds.

Grand Duke Nikolai Mikhailovich published three necropolises in 1907–1914: «Московский некрополь»
(three volumes, 1907–1908, compiled by V. I. Saitov and B. L. Modzalevsky), «Петербургский некрополь»
(four volumes, 1912–1913, compiled by Saitov) and volume 1 of «Русский провинциальный некрополь» (1914,
compiled by V. Sheremetevsky). The provincial volume covers eleven guberniyas, among them Moscow,
St Petersburg and Novgorod, and the Valaam and Konevets monasteries; its preface says it was built
from the lists of people buried in churches and cemeteries that a Holy Synod circular of 29 November
1908 asked every diocese to send. [P100], [P101], [P102]

The Presidential Library shows volume 1 of each without login, and the Russian State Library's copy
of the provincial volume is in open access. [P100 @2026-11-13], [P101 @2026-11-13],
[P102 @2026-11-13], [P103 @2026-11-13]

For a Jewish burial in Vienna's Zentralfriedhof, check both Jewish sections, at Gate I and
Gate IV. Record the section with the grave locator. Use the Jewish Community of Vienna's
online burial database through 1945. A later burial lies outside that database's stated
coverage. [P205 @2026-11-20], [P206 @2026-11-20]

For a South African burial, open the province’s photo collection in **eGGSA Graves**. If the
locality is uncertain, also check **Location Unknown**. Keep the photographed inscription with
its gallery or cemetery heading and take a burial or kinship claim to the underlying record.
[P278 @2026-11-22], [P279 @2026-11-22]

For an Estonian burial, check whether the cemetery participates in Haudi before searching its
burials. Save the plot locator and open the cemetery map when supplied. A hit can come from a
cemetery book or a marker inventory. Record the basis if given and use the underlying entry or
stone to settle a conflict. A miss leaves an unrecorded burial or a lost source possible.
[P280 @2026-11-22], [P281 @2026-11-22]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Tartu cemetery-map query sends the deceased’s name or plot number to the City of Tartu’s map service. Answer the privacy gate in `SKILL.md` before entering either.

For a burial in Tartu, follow CompGen’s route through the National Archives’ family-history
guide. [S94 @2026-12-12] The guide lists a separate city map alongside the national cemetery
database. [S95 @2026-12-12] In the [Tartu cemetery map](https://gis.tartulv.ee/kalmistud/),
search by the deceased’s name or known plot number. Save the cemetery, historical section
where shown and plot locator. Keep the burial open after a miss. [S96 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Petserimaa burial search sends the deceased’s name and any birth or death date entered to the Seto Institute’s cemetery search. Answer the privacy gate in `SKILL.md` before entering those details.

For a burial on the Russian side of historic Petserimaa, search the Seto Institute’s cemetery
database by surname, given name, date of birth or date of death. Start with the Orthodox surveys for a
Seto burial. For an Estonian burial, include both Petseri Lutheran and the Orthodox cemeteries
that fit the locality. Keep the cemetery name and any grave position shown on its map.
[P369 @2026-12-11] [P370 @2026-12-11]

After a name miss, try `Nimeta` in the surname field to locate surveyed graves with no recorded
name. Check their positions against an independent plot locator before assigning an occupant.
Keep the burial open after a miss because unnamed markers and later burials over existing plots
limited the survey. [P369 @2026-12-11] [P370 @2026-12-11]

For Petseri Lutheran, check the searchable entries even when the map has no pin. The index
retains names from the 1957 cemetery plan that could not be matched to the 2021 map. Use the
1957 plan as a dated locator and leave the grave’s present position unresolved if the maps
cannot be reconciled. [P369 @2026-12-11] [P371 @2026-12-11]

According to Scott’s supplied transcript excerpt, a Chalmette headstone search can miss an
earlier interment or a burial without an individual marker. [P294†] For a Confederate prisoner
originally buried at Chalmette, check Cypress Grove Cemetery in New Orleans for the reinterment.
The National Park Service documents the transfer there and records mass burials at Chalmette.
Use a dated burial or transfer record to place the individual. [P295]

For a death in war or a veteran's burial, search the official registers, which governments and
war-graves bodies compile, each as its own surface. A miss outside a register's stated coverage
is not a negative.

- **CWGC Find War Dead** covers about 1.7 million Commonwealth service dead of 1914–1921 and
  1939–1947, and civilians killed by enemy action in 1939–1947. A record generally gives the place
  of burial or commemoration, and next of kin only in some cases. [P68, P69]
- **ABMC** lists Americans buried or commemorated in its overseas First and Second World War
  cemeteries and on its Walls of the Missing, with plot, row and grave for a burial. It does not
  include those brought home for burial, or any burial in the United States. [P70]
- **VA Nationwide Gravesite Locator** covers national, state veterans', other military and
  Department of the Interior cemeteries. It covers a private cemetery only where the grave has a
  government marker, and has no private-cemetery burials before 1997. [P71] Even within that
  coverage, a miss there is not a negative; see
  [us-20th-century-military-service-reconstruction.md](us-20th-century-military-service-reconstruction.md).
- **Volksbund Gräbersuche online** lists over 5.4 million German war dead and missing, mainly of
  the two world wars, with places of death and grave locations. About 450,000 names are still to be
  entered. [P72] For the Volksbund as a lead beside service records, see
  [german-military-record-period-routing.md](german-military-record-period-routing.md).
- **ОБД Мемориал**, the Russian Ministry of Defence database of Red Army losses in the Second
  World War and after, gives the original burial places of more than 5 million soldiers and
  officers. [P73] An original burial place can differ from the present grave after a reburial, so
  look for the present grave separately.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Volksbund online grave lookup sends the subject’s name and any entered birth, death or disappearance details to the Volksbund. The follow-on form sends the requester’s name, postal address, email and any other required requester details to the Volksbund. Answer the privacy gate in `SKILL.md` before either submission.

If you already have a hit in Ancestry’s Volksbund index, collection `62723`, open the Volksbund’s
[Ahnenforschung page](https://www.volksbund.de/erinnern-gedenken/graebersuche-online/ahnenforschung)
and use the index’s name and birth details as clues for the grave lookup below.
[S5 @2026-12-12] [S6 @2026-12-12]

Search the Volksbund’s free **Gräbersuche online** directly for German war dead and missing.
[S5 @2026-12-12] [S6 @2026-12-12] [S7 @2026-12-12] Complete the follow-on requester form after
the privacy gate is clear. It asks for the requester’s name, postal address and email and also
shows a birth-date field. Enter only the required fields. [S5 @2026-12-12] [S8 @2026-12-12]
Check the privacy notice for the possible onward transfer to the German Red Cross tracing service
and the Bundesarchiv’s Department PA when needed to process the search. [S9 @2026-12-12]

Keep the burial open after a Volksbund miss. The Volksbund continues to add records, including
identifications from recoveries and reburials abroad. [S5 @2026-12-12] [S6 @2026-12-12]
Log the search date and repeat the lookup after relevant additions.

For a war burial in Viersen, check the Volksbund’s separate site pages for
[Dülken-Kommunalfriedhof](https://kriegsgraeberstaetten.volksbund.de/friedhof/viersen-duelken-kommunalfriedhof),
[Süchteln](https://kriegsgraeberstaetten.volksbund.de/friedhof/viersen-suechteln) and
[Viersen-Löh](https://kriegsgraeberstaetten.volksbund.de/friedhof/viersen-loeh).
Save the coordinates as locators for the war-grave sites and use an individual burial
record for the person’s grave.
[S103 @2026-12-12] [S106 @2026-12-12] [S107 @2026-12-12] [S108 @2026-12-12]

For a German Second World War burial lead at Lovrinac in Split, check the alphabetized
names on the Volksbund’s metal panels by the cemetery entrance. [S160] Treat a name there
as evidence of commemoration and check an individual burial or reburial record before
assigning a grave. CompGen describes a missing soldier named on a memorial panel in Croatia.
[S159]

For a burial lead tied to Nazi persecution, consult Arolsen Archives. [P430 @2026-12-11]
For a death march or an unidentified camp victim, browse **Attempted identifications**
(DE ITS 5.3.2). [P433 @2026-12-11] Start with the municipality in the community
grave investigations (DE ITS 5.3.2 Tote 59). Retain the map reference, burial date and whether
the entry gives a name, an identifying number or a count of unknown dead. Leave the occupant
unresolved when the record gives only a count. [P434 @2026-12-11]

According to Your Roots in Poland, choose a Polish military grave collection by the conflict or
service that fits the person. [P373†]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Named military grave searches send the deceased’s name and any entered service, date or locality details to Polegli1939, the Polish Institute of National Remembrance or the Warsaw Rising Museum. Answer the privacy gate in `SKILL.md` before entering those details.

Search Polegli1939’s September 1939 map for a soldier of that campaign. Use the name or
unit and keep any mapped place of death separate from the place of burial. [P385 @2026-12-11]

Search the Polish Institute of National Remembrance’s public veterans’ grave register by
name and, if needed, country or locality. It covers registered graves of veterans of the fight
for Polish freedom and independence, including graves abroad. [P386 @2026-12-11] [P387 @2026-12-11]

For a Warsaw Uprising participant, search the Warsaw Rising Museum’s **Baza grobów
Powstańców Warszawskich**. Compare the listed alias with the service evidence and retain
the cemetery and grave locator. Keep burials outside Warsaw in play. [P388 @2026-12-11]

For a January Uprising fighter, open the **Baza Grobów Powstańców Styczniowych** map.
Distinguish a wartime grave or a veteran’s grave from a place of commemoration before
assigning a burial site. [P389 @2026-12-11] [P390 @2026-12-11]

For a Greater Poland Uprising participant, open Poznań’s cemetery locator and choose
**Powstanki i Powstańcy Wielkopolscy 1918-1919**. Browse the group with the name fields empty.
Check the listed cemeteries before treating a miss as a coverage test. [P392 @2026-12-11] [P391 @2026-12-11]

For an Italian Second World War prisoner of war first buried in the Ogden area, check Fort
Douglas Post Cemetery in Salt Lake City as a possible later grave. The U.S. National Cemetery
Administration lists Italian burials there. [P394] According to Genealogia Familiare, one
reported case followed that route. [P393†] Confirm any individual move with a dated
transfer or interment record.

For an Italian civilian internee or prisoner of war who died in Australian detention during
the Second World War, check the Italian Ossario at Murchison Cemetery, Victoria, as a possible
later place of burial. [P466] The Victorian heritage assessment records 96 prisoners of war and 34
civilian internees reinterred there, including transfers from other states. Confirm the
individual transfer or interment and retain the original burial site separately. [P467]

For a death in Finnish military service in 1939–1945, search Sotasampo’s **Menehtyneet** by name.
Keep any **Hautausmaa** (cemetery) value separate from the place of death. The linked cemetery view
draws on the same casualty data. Check the interment register or a dated transfer record before
assigning a grave. [P300 @2026-11-23], [P301 @2026-11-23] For a 1918 Finnish Civil War death, search
**Sotasurmasampo 1914–1922** and use the death details to narrow the burial search.
[P300 @2026-11-23], [P302 @2026-11-23] According to Kyläkoski’s excerpt, these services carry data
from the National Archives’ older casualty searches. [P299† @2026-11-23]

When you need a photograph of a military grave or memorial, search The War Graves Photographic
Project by name and match the cemetery and unit to the official register. Search beyond Commonwealth
casualties when the case calls for it. Record whether the photograph depicts a grave marker or a
commemoration. [P226 @2026-11-21], [P229 @2026-11-21]

For a U.S. veteran whose grave may be in a private cemetery or outside the United States, search
MyHeritage’s *United States, Veterans Burials*, which lists records from 1763 onward. Keep the
stated burial place, birth and death dates and any spouse name. Use the named cemetery to look for
an interment entry. [P250 @2026-11-21], [P252 @2026-11-21]

ABMC covers more than its First and Second World War cemeteries. Its Honolulu Memorial names 8,209
people listed as missing from the Korean War and 2,504 from the Vietnam War, and ABMC also
administers Mexico City National Cemetery, Corozal American Cemetery in Panama and Clark Veterans
Cemetery in the Philippines [P99 @2026-11-13]. Do not rule ABMC out for a missing service member of
those wars or a burial in those three cemeteries.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> An overseas military burial query sends the deceased service member’s name and any death date or burial locality entered to MyHeritage. Answer the privacy gate in `SKILL.md` before entering them.

If a U.S. overseas marker gives only basic details, use the ABMC entry to recover service
fields. As another route to that entry, search MyHeritage’s *American Overseas Military
Burials, 1917–1974* by the deceased service member’s name. Retain the service number,
branch, unit, rank, place of enlistment, conflict and awards where supplied. Distinguish
a cemetery burial from a memorial entry and count matching ABMC details carried by
MyHeritage once. [P532 @2026-12-11] [P533 @2026-12-11]

If an overseas military burial entry lists the Purple Heart, keep the award in the service
fields. It can reflect a wound survived, a fatal wound or death in action. Early Second World
War Army awards could also recognize merit. Check the award citation or casualty record
before assigning the circumstances of death. [P532] [P534]

According to Katharine Andrew, DAR has a Revolutionary War grave marker index
[P211† @2026-11-20]. In the Genealogical Research System's Revolutionary War Records section,
use the **DAR Marker and Grave Location Index**. Search by the marker's locality when known.
The chapter state identifies the state of the chapter that placed the marker. A miss leaves the grave
unresolved because the index covers recorded reports from the 1890s to about 2005.
[P212 @2026-11-20]

According to Craig Scott, the Quartermaster records are a route to U.S. military cemetery
and headstone files [P216†]. In the Record Group 92 guide, search section 92.8.3 for the exact national
cemetery name and retain its date range. For post cemeteries in the Philippine Islands,
Puerto Rico or Cuba, use section 92.8.4 for the 1894–1917 reports and burial lists.
For the locating and marking of Confederate graves, use section 92.10.2, especially for
prisoners who died in the North. Distinguish a located grave from a name on a monument
commemorating people whose graves could not be found. [P217]

For a War of 1812 death, use the hospital or place of confinement named in the service
records to narrow the cemetery search. According to Craig Scott, local battle-cemetery
sites can supply leads in the Buffalo area [P224†]. For a death at the Williamsville
military hospital, check the Garrison Cemetery (War of 1812 Cemetery) in Cheektowaga.
Use the survey’s cemetery description and the hospital record as locators. A hospital
death alone leaves the individual’s burial place unresolved. [P225]

For an early U.S. government headstone in a private cemetery, route the search by the likely
application or order date. According to a supplied transcript excerpt, the presenter suggests
checking the Quartermaster files for an early marker [P172†]. For an application around 1910,
use Record Group 92, NM-81 entry 592, *Applications for Headstones in Private Cemeteries,
1909–1924* (National Archives ID 607866), arranged by state and county of burial. For an order
from about 1879 to 1903, check the card series M1845. Match the series to the date of the paperwork
and retain the series locator even when a database search misses. [P173]

For later applications, search Ancestry's *U.S., Headstone Applications for Military Veterans,
1861–1985*. Its description lists applications made in 1925–1963. [P191 @2026-11-18] For
M1916 (1925–1941) and M2113 (1941–1949), also search FamilySearch's *United States, Headstone
Applications for U.S. Military Veterans, 1925–1949*. [P173 @2026-11-18], [P174 @2026-11-18]
Search these series even for an earlier death if a later application is plausible. A miss in
the later collections leaves a circa-1910 application unresolved.

For a burial linked to a U.S. military post, camp or station, search FamilySearch's
*United States, Burial Registers for Military Posts, Camps, and Stations, 1768–1921*
(RG 92 microfilm M2014). If a name search misses, browse under the post. Check the remarks
for a removal and use its destination as a lead to the later grave. [P221 @2026-11-20]

For M1845 headstone orders, search FamilySearch's *United States, Records of Headstones of
Deceased Union Veterans, 1879–1903*. Copy the cemetery, grave or section if given, and
contract date. Use the cemetery fields to find the interment entry. Read the series years
as the headstone order period and retain the recorded death date separately. [P222 @2026-11-20]

Inspect the reverse of the 1925–1949 U.S. military headstone application. Record any service
entries, such as enlistment, unit or discharge, and any certification or stamps by image
number and side. If only the front is available, mark the reverse unexamined. According to
Scott's 2022 comparison, Ancestry displayed color in the copies he examined [P216†]. If a scan
obscures detail, compare the same application and side on both sites in the user's own account
where available.
[P173]

On a Soviet WWII mass grave (братская могила), check the name on the plate against the burial records. A 1965 Karelia plate drew on a military commissariat’s list of the dead [P94], and a Kaliningrad researcher reported names transferred between memorial lists without the remains [P93]. Under a 2023
Ministry of Defence letter, a soldier wrongly counted at a second burial is removed from its list
but his name normally stays on its plate. [P92] A user-contributed photograph of a plate, for
example on «Место памяти», shows only what is inscribed: record the contributor, date and page
locator. [P95]

For a burial in Russia, the record to check is the burial's passport (учётная карточка), the main
document for registering and identifying a military burial: the local administration drafts it and
signs it with the military commissariat, and each keeps a copy. [P92 @2026-11-08] Its named list
marks each person as «увековечен» (named on the plate) or «не увековечен» (not named), so absence
from the plate is not absence from the burial.

**Output:** `database | query | coverage checked | candidate URL | cemetery | section |
photo available | image examined | next source`.

**Check:** Distinguish a searched name, an included cemetery and an inspected inscription.

## 2. Search the recorded name fields separately

If a marker search under a Civil War veteran’s civilian surname misses, check the cemetery’s
military section for the documented enlistment surname. [S229] [S230] Read local obituaries
for the name printed at death and the burial location. According to the supplied Scott excerpt,
an obituary used the service surname, and Scott identified the soldiers’ circle as the burial
location. [S228†] Compare any inscribed unit with the service record before linking the names.

According to the supplied tutorial excerpt, Morton demonstrates broadening Find a Grave memorial and
cemetery searches using the available search controls. [P264† @2026-11-22] In **More search options**, enter a maiden surname in the surname field
and enable **Maiden name**. Run separate passes for the other options, such as similar spellings or a known spouse, parent, child or sibling.
Use `?` for one missing letter and `*` for zero or more. Add a cemetery location to narrow results.
Run a biography keyword as its own pass because it excludes entries without that word in their
biography. [P266 @2026-11-22] Where the burial ground is uncertain, open **Cemeteries** and search by name
or browse and zoom the map around the locality. [P267 @2026-11-22] Open a candidate cemetery and run separate surname
searches there for birth and married names, including for relatives absent from memorial links.
[P265 @2026-11-22]

If a common first and last name swamp the Find a Grave results, try the known distinctive
middle name alone. Compare the names and dates on any hit against the candidate’s records.
A miss leaves memorials that omit the middle name in play.
[P268]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> These Find a Grave queries send the deceased’s given name and selected cemetery or their memorial ID to Find a Grave. Answer the privacy gate in `SKILL.md` before entering them.

According to the supplied Genealogy TV excerpt, try a first-name-only search when the cemetery
is known and the surname is uncertain. [P438† @2026-12-11] On the cemetery page, run the search
with the surname field empty. Compare each plausible memorial with the candidate’s dates and
other records. [P266 @2026-12-11] [P439 @2026-12-11]

According to the supplied Genealogy TV excerpt, browse the cemetery’s full memorial list to
recover entries a name filter might exclude. [P438† @2026-12-11] Open the all-memorials list
from the cemetery page, including entries without map pins. [P259 @2026-12-11]

According to the supplied Genealogy TV excerpt, expand the search from the cemetery page
when its listings miss the person. [P438† @2026-12-11] If the burial ground is uncertain,
open **Nearby Cemeteries** on that page and check the listings for other plausible
grounds. [P259 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A nearby cemetery search uses the visitor’s current device location in the Find a Grave app. Answer the privacy gate in `SKILL.md` before sharing that location.

According to the supplied Genealogy Gems excerpt, browse from the visitor’s current location
for an on-site search. [S111† @2026-12-12] [S112 @2026-12-12] After clearing the gate,
allow the Find a Grave app to use device location and open **Cemeteries > Search Cemeteries**
to see nearby mapped grounds. Check a candidate cemetery’s memorial list for the burial.
[S114 @2026-12-12] [S115 @2026-12-12]

According to the supplied Genealogy TV excerpt, retain the Find a Grave memorial ID with the
URL. [P438† @2026-12-11] To reopen the entry when only the ID is available, search by memorial ID
under **More search options** with the name fields empty. [P266 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A UK burial or cremation index query sends the deceased’s name and any entered event date or place to MyHeritage. Answer the privacy gate in `SKILL.md` before submitting those details.

For a UK burial or cremation dated 1840–2014, check the locality list for MyHeritage’s
*United Kingdom, Select Burial and Cremation Index* before searching by name. Its coverage is
partial in the listed areas of England, Scotland and Wales. Carry the event type, date and
locality from a hit to the cemetery or crematorium register. [S48 @2026-12-12] [S49 @2026-12-12]

For a Dudley borough burial or cremation from 1859 onward, search MyHeritage’s
*England, Worcestershire and Staffordshire, Dudley Burials*. Record the birth year,
death date, and burial date and place as indexed. Check the entry for burial type,
service details and grave location before assigning a plot. [S256 @2026-12-12]
[S257 @2026-12-12]

For Manchester, use MyHeritage's *England, Lancashire, Manchester Burials* for entries from
1850 onward. Save the deceased's name and the stated date and place of burial. For parish
burials, search its separate Diocese of Manchester collection (1603–1910). The similar
titles and overlapping years cover different sets of records.
[P177 @2026-11-18], [P189 @2026-11-18], [P190 @2026-11-18]

For Oldham, compare a hit from MyHeritage’s *England, Lancashire, Oldham Burials*, announced with
burials from 1800 onward, with FamilySearch’s *England, Lancashire, Oldham Cemetery Registers,
1797–2004*. Use the FamilySearch registers for a 1797–1799 candidate. Keep death date and age
separate from the date and place of burial. [P236 @2026-11-21], [P237 @2026-11-21]

For Cumberland or Lancashire, search MyHeritage’s *England, Cumberland and Lancashire Burials* from
1728 onward. Record the place of death separately from the burial date and place. Use the named
burial place to follow the entry into cemetery or parish records. [P238 @2026-11-21], [P241 @2026-11-21]

For Stockton-on-Tees, search MyHeritage's Durham burial index from 1871 onward for the name
and stated date and place of burial. Check the council's burial register search as well.
Leave a miss unresolved. The council says its online entries are incomplete.
[P186 @2026-11-18], [P187 @2026-11-18], [P188 @2026-11-18]

According to the supplied interview excerpt, try the National Burial Index after a miss in an
index created by FamilySearch. [P292† @2026-11-22] In Findmypast’s **National Burial Index for England & Wales**,
search by name, year and locality. Keep the stated age, burial date and burial place. Check which
register or earlier transcription supplied the entry before treating a hit in another index as
independent. [P293 @2026-11-22]

For a French hit in MyHeritage's *France, Church Burials and Civil Deaths*, read the underlying
entry and label it as a parish burial or a civil death. The combined index gives the death
date and place. Take the burial place and date only from a statement about burial, and use the
death commune as a lead when the burial place is missing. Coverage varies by département.
[P180 @2026-11-18], [P181 @2026-11-18]

For Jewish deaths and burials in England, Wales, Jersey or the Isle of Man, search
MyHeritage's *United Kingdom, Jewish Death and Burial Records* (1733–2012). Record the full
name and stated death place, plus any birth date, death date or age. Check the JCR-UK
cemetery list for local coverage and shared submissions to JOWBR before counting another
hit as independent. Take the burial place from an explicit burial statement.
[P201 @2026-11-20], [P202 @2026-11-20], [P203 @2026-11-20]

If a Jewish grave search misses, search JewishGen's **Memorials & Plaques Database** for a
synagogue or society memorial. On a plaque hit, copy the deceased's name, civil and Hebrew
death dates, Hebrew name, parents' names, any cemetery ID and comments as supplied. Check
which name field matched. Use a cemetery ID to seek a burial record and keep the plaque as evidence
of commemoration. [P201 @2026-11-20], [P204 @2026-11-20]

For Stockholm, search MyHeritage’s *Sweden, Stockholm Burials* from 1773 onward. Use the stated
cemetery and burial date to choose a grave book in Hittagraven’s older indexes. Check the years
listed for that particular cemetery before using a miss. [P238 @2026-11-21], [P242 @2026-11-21],
[P243 @2026-11-21]

For a Paris municipal cemetery burial, search MyHeritage’s *Daily Burial Registers of Parisian
Cemeteries* and check its cemetery list, including the sites outside the city limits. In the
Archives de Paris, use the annual index and open the daily register by cemetery. Follow the
burial date or, if the index gives the death date, its entry number. Copy the grave location
and label the death and burial dates from the entry itself.
[P198 @2026-11-20], [P199 @2026-11-20], [P200 @2026-11-20]

For Santiago General Cemetery, search MyHeritage’s *Chile, Santiago Burials* from 1893 onward.
Retain the stated burial date and place. Test the cemetery before interpreting a miss for a death
elsewhere in Santiago. [P250 @2026-11-21], [P251 @2026-11-21]

When an East European Jewish stone has no surname, JOWBR documents searches using the deceased's
given name, the father's given name or the Hebrew Name field. Use the known locality to assess
the returned candidates; a common patronymic can produce many hits. [O1]

For an Eastern European database, inspect the form's native labels before entering the name.
The 2025 Pomnim example orders its boxes as surname, given name and patronymic; the Pogost example
adds gender and cemetery. Enter the supported native-script form rather than assuming that a
translated page has translated the database's names. Confirm the current form when executing
these older examples. [P3]

For a Russian municipal cemetery database, a result that shows only a count of matches
identifies no one: after a demand by Roskomnadzor (the federal communications regulator) dated
3 August 2026, Moscow's E-poisk shows only match counts. [P33] Search both е and ё spellings. If
a search matches fields exactly and caps the number of rows, split it by cemetery or year. If
dates come back as UTC timestamps, do not shift them yourself; keep the raw value and take the
calendar date from the card or the burial record. Treat a nationwide aggregator such as Pomnim
Online, which collects entries from users and organisations, as a copy: confirm the entry in the
local database and read the headstone photograph against the registry spelling. [P34] Recent
burials concern living relatives, so do not collect grave-holders' contacts. For a Russian death
with no burial hit, the notarial probate-case register is a separate locator; see
[soviet-personal-file-recovery § 3](soviet-personal-file-recovery.md#3-route-each-institution-to-its-series-and-present-custodian).

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Ritual Archive query sends the deceased’s surname and any given name entered to Ritual Archive. Answer the privacy gate in `SKILL.md` before submitting the query.

For a burial in Yekaterinburg, search [Ritual Archive](https://ritual-archive.ru/) by surname in
**Фамилия/№**. Add the given name if the first search returns too many candidates. [S177 @2026-12-12]
According to the supplied Novozhilova excerpt, she found dates through online cemetery searches
and lists Ritual Archive among the sites she used. [S176† @2026-12-12] Keep the cemetery and any
grave locator supplied, and read the dates from the marker photograph when available. Ritual
Archive says access to its maps is closed. Leave the plot open when the entry gives no locator.
[S177 @2026-12-12]

For Taganrog’s Old Cemetery, browse the project’s [Все захоронения (All burials)](https://cemetery.su/search)
and sort by **По фамилии** (surname). For an inscription, start with candidate entries that show
a photo count. [S178 @2026-12-12] According to the supplied Novozhilova excerpt, she points to an
online project for this ground. [S176† @2026-12-12] Leave the burial open after a miss. Novozhilova
identifies the site as a partial digitization of the cemetery. [S179 @2026-12-12]

For a burial in Moscow Oblast, follow **Поиск мест захоронений** from the [regional security
directorate](https://gurb.mosreg.ru/) to the regional geoportal (РГИС). [P424 @2026-12-11]
The regional government describes it as a free burial search. [P425 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Moscow Oblast burial search sends the deceased’s surname and any given name, patronymic, dates, municipality or cemetery entered to the Moscow Oblast geoportal. Answer the privacy gate in `SKILL.md` before entering those details.

According to the supplied November 2023 Dzen excerpt, search the Moscow Oblast geoportal by
surname first, then narrow the returned entries by municipality or cemetery. [P423† @2026-12-11]
Confirm the controls on the live form and run the name search with **Поиск**. [P425 @2026-12-11]
Yakovlev’s 2023 walkthrough reports matches with related surname endings and separate matching
for **е** and **ё**. Review related endings as candidates and run plausible **е** and **ё**
spellings as separate searches. Add a given name or patronymic only when supported and leave
dates blank on the first search, even if recorded elsewhere. [P426 @2026-12-11]

According to the supplied November 2023 Dzen excerpt, a result can show the recorded name, life dates
or years, age, cemetery, municipality and burial status. [P423† @2026-12-11] Keep those fields as
shown. If a date displays as 1 January and the marker gives only a year,
keep the portal date and the inscription’s year separate. [P426 @2026-12-11]

According to the supplied November 2023 Dzen excerpt, the detail card can give the burial method
and type, cemetery address, sector, row and grave number. [P423† @2026-12-11] Open the card and
save those fields where supplied. Inspect any grave map and monument photograph. Keep the plot
locator even when the map gives no exact grave coordinates. [P426 @2026-12-11]

For a Riga burial, search cemety.lv by given name and surname; do not stop at BillionGraves or Find
a Grave. Riga City digitised data on about 800,000 burials in 13 municipal cemeteries and published
it there, and the site's region filter also covers many other Latvian municipalities. [P41, P42]
Citizens can submit updates and additions, so treat an entry as possibly amended by a user and
check it against the municipal record or the gravestone. [P41]

For a Lithuanian burial, search cemety.lt, Cemety's Lithuanian site. On 2026-11-12 it
listed 2,927 cemeteries and 1,915,979 deceased, searchable by name, cemetery and region and by
birth and death year with a tolerance of up to ten years, with an English interface
[P96 @2026-11-12]. The Ukrainian site, cemety.com.ua, then listed only 2 cemeteries and 3,953
deceased, so a miss there is not a negative [P97 @2026-11-12]. Vera Miller reports that entries
give the full name, birth and death dates, the cemetery and the grave's location, with gravestone
photographs [P98 @2026-11-12]. Read a hit against its photograph or the cemetery's own record.

For a Ukrainian burial, also search MemoriaMap (memoriamap.com.ua) by surname, one person at a
time. Its terms bar scripts, headless or agent-driven browsers and AI assistants from bulk or
systematic extraction of its records without a written licence, and forbid hiding MemoriaMap as
the source. Tell the user this, copy no records in bulk and cite the site. Its data come from the
headstones and burial registers of the communities that digitise their cemeteries with it, so a
miss is not a negative [P308 @2026-12-10]. On 2026-12-10 its home page reported 223,711 burials
in 141 cemeteries in 82 towns and villages, 196,264 of them with a name read from the headstone
[P309 @2026-12-10]. They include all 55 cemeteries of the Drohobych community in Lviv oblast, and
a DOU news report says a burial page shows the headstone photograph, the person's details and GPS
coordinates [P310 @2026-12-10]. Those names and dates are the site's reading of the stone: save
the burial page's link and transcribe the photograph blind before using them (section 3).

For a Polish burial, do not stop at Find a Grave or BillionGraves either. Search Grobonet
(grobonet.com), a nationwide search fed by local cemetery systems. Then find the city's own
cemetery-administration locator by searching `[city] wyszukiwarka grobów` ('grave search');
Kraków, Warsaw and Wrocław, for example, run municipal locators. Coverage follows the
administrator or provider, so a miss is not a negative. Check a hit against the cemetery office's
record or the gravestone. [P55, P56, P57] For a Warsaw death in 1945, the Polish Genealogical
Society's obituary index (nekrologi.genealodzy.pl) covers the notices printed in Życie Warszawy
that year; each hit gives the issue, date and microfilm reference. [P58] For a former German
cemetery now in Poland, search the Grabstein-Projekt (section 1); it covers selected cemeteries,
not all of them. [P59]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Warsaw burial and Australian inscription searches send the deceased’s name to MyHeritage, as does the Adelaide burial search. Answer the privacy gate in `SKILL.md` before entering it.

For Warsaw, check the city locator’s cemetery list before interpreting a miss. [P332 @2026-12-11]
If the burial is still unresolved, search MyHeritage’s *Poland, Masovian, Warsaw Burials* by the
deceased’s name. Its stated coverage begins in 1793. [P330 @2026-12-11] [P331 @2026-12-11] Use
the burial-place details to choose the cemetery register and record the death date separately.

For a Warsaw Ghetto burial lead, check the Jewish cemetery on Okopowa Street for documented
mass graves. Use the memorial erected near the main entrance in 2023 to locate one of the
group burial sites. Leave the person’s interment open until a record places them there. [S38] [S39]

According to Your Roots in Poland, widen the search to other cemetery providers and to
collections for the person’s religious community. [P373†]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> These Polish burial searches send the deceased’s name and any date or cemetery filters entered to the provider you select from Mogiły.pl, iCmentarze, Cmentarnik, eCmentarze, WebCmentarz and Genealogiczne.pl. Answer the privacy gate in `SKILL.md` before entering those details.

Use another Polish cemetery provider when Grobonet does not cover the ground. Check the
cemetery listings in **Mogiły.pl** and **iCmentarze** and the cemetery selector in
**Cmentarnik**. [P374 @2026-12-11] [P377 @2026-12-11] [P378 @2026-12-11] In **eCmentarze**, check for an
inventory or burial list before using **Pochowani**. A cemetery profile supplies a site lead.
[P375 @2026-12-11] Where the cemetery uses **WebCmentarz**, search there. [P376 @2026-12-11]
In **Genealogiczne.pl**, select the cemetery and enter at least three letters of a given name
or surname. [P380 @2026-12-11]

Use **Cmentarze24** to identify candidate cemetery grounds in Poland or abroad with Polish
burials. Carry the cemetery name to its own locator or register. [P379 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Szczecin, Warsaw Orthodox and Armenian burial searches send the deceased’s name and any dates or cemetery filters entered to the city, cemetery board or Polish Armenian archive, respectively. Answer the privacy gate in `SKILL.md` before entering those details.

Use Szczecin’s municipal burial locator for city-run cemeteries. Start with the surname or
a known fragment and keep the returned section number with the cemetery plan. [P381 @2026-12-11]

For Warsaw’s Orthodox Cemetery in Wola, use its own **Wyszukiwanie nagrobków**. The
cemetery is still filling the index, so keep the burial open after a miss. [P382 @2026-12-11]

For the Jewish section of Szczecin’s Central Cemetery, consult Krzysztof Bielawski’s
*Kirkuty* inventory. Keep the listed photograph filename with the corresponding entry
and read the image separately when available. [P402]

For a Muslim burial in Poland, use the Muslim Religious Union’s **Cmentarze – mizary**
directory to distinguish candidate grounds. In Bohoniki and Warsaw, check which of the
two listed grounds fits the burial. Look for an inscription or interment record at the
identified site. [P383 @2026-12-11]

For a burial in Hyattstown, Maryland, find *The Cemeteries of Hyattstown* in the Maryland
State Archives’ Montgomery County bibliography. [S308] Confirm which edition you have before relying on its contents. Check whether its foreword
identifies the grounds and whether its index locates the inscription. The Baltimore County
Genealogical Society’s review describes a name index, lot maps and inscriptions arranged by lot
for the larger grounds. If your copy has the relevant map, carry the hit to its lot and check
the cemetery’s own record before assigning interment. [S309]

For an Armenian burial, use **Pochowani na cmentarzach** in the Virtual Archive of Polish
Armenians. Check the cemetery selector and retain the displayed section and grave location
with any inscription. A family tomb’s inscription can differ from the indexed occupant’s
name, so read both fields. [P384 @2026-12-11]

According to MyHeritage’s 2024 announcement, *Australia, Cemetery Inscriptions* starts in 1802.
[P333† @2026-12-11] In that span, search the inscription index by the deceased’s name for the
stated age at death, death date, burial place and any names given for parents or a spouse.
[P334 @2026-12-11] Open the image when supplied. [P335 @2026-12-11] Keep those details as
inscription leads and use the cemetery register to check the interment. [P336 @2026-12-11]

For an Adelaide burial from 1873 onward, search MyHeritage’s *Australia, South Australia,
Adelaide Burials* by the deceased’s name. Most entries come from West Terrace Cemetery, Enfield
Memorial Park, Cheltenham Cemetery and Smithfield Memorial Park. [P337 @2026-12-11]
[P338 @2026-12-11] Record the stated birth, death and burial dates separately, along with the
burial place and any grave locator. [P337 @2026-12-11] [P338 @2026-12-11] Keep earlier burials
and burials in other Adelaide cemeteries open after an index miss. [P339 @2026-12-11]

For a Canadian burial, also search Canadian Headstones (canadianheadstones.ca), a collection of
headstone photographs and transcriptions from cemeteries across Canada, by first or last name
[P121 @2026-11-14], [P139 @2026-11-14]. Middle names sit in its first-name field, so enter
`John%` rather than `John`; `%` is its wildcard elsewhere too, as in `M%Donald` for McDonald or
MacDonald. Its menus also offer Overseas Canadian Headstones and a cemetery lookup
[P139 @2026-11-14]. Records are submitted and transcribed by contributors, so a miss is not a
negative; read a hit against its photograph [P121 @2026-11-14], [P139 @2026-11-14].

For a Queensland burial, also search MyHeritage's Australia, Queensland Funeral Home and Burial
Records, which MyHeritage's wiki listed with 633,015 records on 2026-11-16 [P157 @2026-11-16].
MyHeritage describes it as an index of funeral-home and cemetery burial records whose entries
typically give the full name, age at death, burial date, burial place and notes, each marked as
coming from a funeral home or a cemetery [P156 @2026-11-16]. Record that marking with the hit. A
cemetery record normally names the cemetery and the Queensland town; a funeral-home record generally
names only the town [P156 @2026-11-16]. Read a funeral-home result's burial place as a town, not a
cemetery, and take the cemetery and plot from the cemetery's own record (Section 4). The
description names no date range and no contributing firms or cemeteries, so a miss is not a
negative.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Queensland burial lookup sends the deceased’s name and any entered dates and places to MyHeritage. Before directing the researcher to submit those details, answer the [privacy gate](../SKILL.md#privacy-gate) in your reply or cite a valid earlier gate record. If any answer is unknown, keep the data local.

For an additional Queensland index, have the researcher search *Australia, Queensland
Burials*, collection `20817`, manually in their own MyHeritage account if available. The
2024 release describes images, a death year and a burial date and place. Have the researcher
open any supplied image in their account and record each field separately. [S304]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A FamilySearch Queensland cemetery lookup sends the deceased’s name and any entered dates and places to FamilySearch. Answer the privacy gate in `SKILL.md` before submitting those details.

Open FamilySearch’s *Australia, Queensland, Cemetery Records, 1802–1990*, collection `1927198`,
for its index and browseable images. Check whether a hit comes from a register, inscription
transcript or another index. Some records are from outside Queensland, so verify the cemetery
on the image. [S305 @2026-12-20]

For Rockhampton, use MyHeritage’s *Australia, Queensland, Rockhampton Burials* from 1864 onward
alongside the Regional Council’s cemetery indexes. Search North and South Rockhampton separately
when the cemetery is uncertain. Record age and death date apart from interment date and cemetery.
For 1858–1864, check the council’s listing for the separate Rockhampton Court House records. [P238 @2026-11-21], [P239 @2026-11-21], [P240 @2026-11-21]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The following burial and cremation lookups send the deceased’s name and any date or cemetery filters to MyHeritage or the named city or council. Brisbane, New Plymouth and Tameside use Discover Ever After for their council searches. Answer the privacy gate in `SKILL.md` before entering the data.

For Brisbane, search MyHeritage’s *Australia, Brisbane Burials and Cremations* for either event
when the collection is accessible in the user’s account. [P343 @2026-12-11] [P344 @2026-12-11]
Search Brisbane City Council’s **Grave and memorial location search** for council cemeteries and
crematoria. The council reports gaps from missing registers. Record the stated burial or
cremation separately from any memorial location. Leave the resting place unresolved when the
entry locates only a memorial. [P345 @2026-12-11]

For a Calgary burial, search MyHeritage’s *Canada, Alberta, Calgary Burial Records* for the
cemetery and the recorded lot, block and section. [P343 @2026-12-11] [P346 @2026-12-11]
Use Calgary’s **Locate a grave** map for a city cemetery. On that map, a blank age or `0` means
the city was not given the age. Verify the age in a separate record before classifying the burial
as an infant’s. [P347 @2026-12-11]

For Winnipeg, search MyHeritage’s *Canada, Manitoba, Winnipeg Burial Records* for Brookside,
St. Vital and Transcona. Retain the burial order number separately from the grave locator if
both are given. [P343 @2026-12-11] [P348 @2026-12-11] Use the City of Winnipeg’s burial search
to check the location for those three municipal cemeteries. Leave other Winnipeg cemeteries
in play after a miss. [P349 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> An Auckland burial lookup sends the deceased’s name and any entered dates or places to MyHeritage. Before directing the researcher to submit those details, answer the [privacy gate](../SKILL.md#privacy-gate) in your reply or cite a valid earlier gate record. If any answer is unknown, keep the data local.

For Auckland, have the researcher search MyHeritage’s *New Zealand, Auckland Burials*,
collection `20152`, manually in their own account if available. The catalogue credits
Auckland Council. Have the researcher distinguish burial from cremation and keep any plot
locator with the cemetery. [S297 @2026-12-20]

For a Waikumete burial in 1886–1948, browse the burial records in FamilySearch collection
`2365063`. Preserve *Waikomiti* when it appears as the cemetery name. A catalogue date span
still leaves the coverage of an individual year or burial to the image check. [S298 @2026-12-20]

For the Hebrew sections at Waikumete, use Auckland Chevra Kadisha’s map to distinguish the
old Section A from Section B, dated from 28 November 1976. Check a claimed section against
the interment record and keep the photograph’s inscription separate. [S299]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Hamilton cemetery lookup sends the deceased’s surname and any entered names and death years to Hamilton City Council. Answer the privacy gate in `SKILL.md` before submitting those details.

For a Hamilton City burial, use the council’s **Search our cemeteries** by surname. Narrow
by first or middle name or a death-year range if needed. The council lists Hamilton East,
Hamilton West and Hamilton Park at Newstead, with records back to the 1860s. Keep other
grounds in play after a miss. [S300 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A MyHeritage Hamilton City lookup sends the deceased’s name and any additional entered terms to MyHeritage. Before directing the researcher to submit those details, answer the [privacy gate](../SKILL.md#privacy-gate) in your reply or cite a valid earlier gate record. If any answer is unknown, keep the data local.

Have the researcher search *New Zealand, Hamilton City Burials*, collection `20174`,
manually in their own MyHeritage account if available. MyHeritage’s 2022 release names
the collection. Have the researcher check its supplier before treating agreement with a
council hit as independent. [S301]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Scottish gravestone or memorial lookup sends the deceased’s name and any additional entered terms to MyHeritage. Before directing the researcher to submit those details, answer the [privacy gate](../SKILL.md#privacy-gate) in your reply or cite a valid earlier gate record. If any answer is unknown, keep the data local.

For a Scottish gravestone or memorial, have the researcher search MyHeritage’s
*Scotland, Gravestones and Memorials*, collection `20200`, manually in their own account
if available. The catalogue describes photographs and transcriptions. Have the researcher
compare the transcription with any image in that account. Check an independent interment
record before treating a commemorated person as buried there. [S302 @2026-12-20]

For Christchurch, search MyHeritage’s *New Zealand, Canterbury, Christchurch Burials* from 1851.
Its entries were made public by the Christchurch City Council, so agreement with a council
database entry can reflect the same record. [P343 @2026-12-11] [P350 @2026-12-11] Use a supplied
cemetery and plot number to locate surviving papers in *Christchurch Cemeteries Records*,
`CCC/ARC/S83`, at the Christchurch City Council Archive. For Barbadoes Street Cemetery, keep the
burial open after a database miss and check the burial books and plot plans. The city library
reports sparse online coverage for that cemetery. [P351 @2026-12-11] [P352 @2026-12-11]

For Palmerston North, search MyHeritage’s *New Zealand, Palmerston North Burials* for 1871–2021.
[P343 @2026-12-11] [P353 @2026-12-11] For a later burial at Ashhurst, Bunnythorpe, Kelvin Grove
or Terrace End, search Palmerston North City Council’s **Cemetery and cremation search**.
[P354 @2026-12-11]

For a New Plymouth burial or cremation, search MyHeritage’s *New Zealand, New Plymouth Burials*,
which describes records from 1839 onward. Record any stated disposition of ashes separately
from the cremation date and place. Leave their resting place open if the disposition is absent.
[P343 @2026-12-11] [P355 @2026-12-11] Check the New Plymouth District Council cemetery search
for a burial or cremation entry. [P356 @2026-12-11]

For Tameside, search MyHeritage’s *England, Tameside Burials* for burials or cremations from 1860.
[P343 @2026-12-11] [P357 @2026-12-11] The council identifies Droylsden, Hyde and Mossley as the
cemeteries whose burial records are fully online. Use Tameside Council’s burial and cremation
search for those cemeteries, and keep the remaining council burials and cremations open after
an online miss. [P358 @2026-12-11]

For a Grant County, Indiana, death or burial from 1899, search MyHeritage’s *Indiana, Grant County,
Death and Burial Records*. Record the death date and any stated burial date and place separately.
[P343 @2026-12-11] [P359 @2026-12-11] For an 1888–1898 death, start with the earlier death records
at Marion Public Library. Use a named cemetery to follow up the burial separately.
[P360 @2026-12-11]

For a Utah burial from 1859 onward, search MyHeritage’s *Utah Burials* by the deceased's
name. Keep each event’s date and place under its own label. Check the parents’ and spouse’s
names as clues to distinguish candidates, and verify those links in their own records.
[S256 @2026-12-12] [S258 @2026-12-12]

For a Hart Island burial, check MyHeritage’s index, which describes entries from 1872 onward,
and the city’s **Cemetery Management Tracking System**, which starts in 1977. Keep the place
and date of death separate from the interment. Use the Medical Examiner number if available and
carry a supplied plot number to the city’s plot map. A fire destroyed some burial records, so leave
a miss unresolved. Record the circumstances of public burial only when a source supplies them.
Families could choose public burial for a claimed relative.
[P274 @2026-11-22], [P275 @2026-11-22], [P276 @2026-11-22], [P277 @2026-11-22]

For Denver’s Riverside Cemetery, search MyHeritage’s *Colorado, Denver, Riverside Cemetery Burials*
and Denver Public Library’s *Riverside Cemetery Burial Register Index, 1876–1963*. The library dates
the first interment to 1876. If a MyHeritage hit gives an earlier date within its advertised
1855–1963 span, check for an earlier burial elsewhere or a later transfer and take the Riverside
burial date and location from the cemetery evidence. [P238 @2026-11-21], [P244 @2026-11-21], [P245 @2026-11-21], [P246 @2026-11-21]

For Walnut Hills Cemetery, search MyHeritage’s *Ohio, Hamilton, Cincinnati, Walnut Hills Cemetery
Burials* from 1843 onward. Preserve the reported birth place, birth, death and burial dates and any
parent or spouse names. Route Spring Grove and Oak Hill candidates to *Ohio, Hamilton, Cincinnati
Burials*, which covers those cemeteries from 1845 onward. [P238 @2026-11-21], [P247 @2026-11-21],
[P248 @2026-11-21]

For Norfolk, Virginia, start with the city’s **Search Burial Records** for its eight municipal
cemeteries and retain the stated burial cemetery and any mapped grave location. Use the *Virginia,
Norfolk Burials* index named in MyHeritage’s 2023 announcement as an additional lead when accessible
in the user’s account. Keep burial and death fields separate. [P238 @2026-11-21], [P249 @2026-11-21]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> These lookups send the deceased’s name to MyHeritage or to BS&A Online for the City of Saginaw. Answer the privacy gate in `SKILL.md` before entering it.

For a Saginaw County burial from 1850 onward, search MyHeritage’s *Michigan, Saginaw County
Burials* by the deceased’s name. [P323 @2026-12-11], [P324 @2026-12-11] Record the stated birth,
death and burial dates and places, and use any grave locator to check the plot in the cemetery’s
own records. For Forest Lawn, Oakwood or Brady Hill, use the City of Saginaw’s **Cemetery Search**
to check the locator. [P325 @2026-12-11] Keep burials in other cemeteries open after a city search misses.

To list the relatives the FamilySearch Family Tree places in one cemetery, open the cemetery in
FamilySearch's Cemeteries search on the website (the mobile Family Tree app lacks it), signed in
with the user's own account, and click **Only show my relatives**; only people in the Family Tree
appear [P122 @2026-11-14], [P140 @2026-11-14]. The list is tree data, not a burial record: open
each person's own burial source. A relative missing from it is not a negative. Users report that
the filter left out a relative by marriage buried beside a blood relative, that a relative whose
profile had an attached Find a Grave record never appeared in the cemetery's list, and that a
relative can be listed under a duplicate profile not linked to the user's tree
[P141 @2026-11-14].

**Output:** a query row for each field combination, retaining the exact entered strings and
the candidate record links.

**Check:** A search expansion supplies candidates; it does not equate a Hebrew patronymic with
a civil surname or identify the father.

## 3. Preserve the photograph and both inscriptions

Open the available photograph and save its URL, cemetery and plot information. Keep any permitted
original image separate from a working crop or adjusted reading copy. Record which image was
actually inspected. On a memorial site, open every gallery image at its original size (on Find a
Grave, **View original**). A main photo may be cropped to one name and hide a spouse on the same
face. Record a cropped image as a partial view of that face. [P66, P67]

According to the supplied GeneaVlogger excerpt, a JOWBR image opens in a zoom view.
[S239† @2026-12-12] When the full burial record supplies a headstone photo, zoom and pan it
to read the inscription across the image. [S242 @2026-12-12]

For a Schluckenauer Zipfel entry, use the inscription photograph for the full surviving text.
According to Weise’s CompGen account, he left mottoes out of the survey’s data lists.
[S188†] [S189] [S190]

A memorial's gallery can hold more than the stone: sites where volunteers photograph headstones
can also carry the person's portrait and a picture of an obituary clipped from a newspaper
[P153 @2026-11-16]. On Find a Grave the uploader marks each photo Grave, Person, Family or Other,
Other being generally a document or record, and the uploader's profile name shows beneath it as
**Photo added by** [P154 @2026-11-16], [P155 @2026-11-16]. Open every type, not only Grave: the
type is the uploader's choice. Record a clipping as the uploader's copy of an obituary, with the
newspaper title and date only where the clipping or caption shows them, and find the printed notice
before citing it as the obituary. Record a portrait as the uploader's attribution, not an
identification, and do not compare faces. A Family photo can show living relatives: note that it
exists without identifying them.

According to the supplied Genealogy TV excerpt, a clipping’s caption can supply its publication
place and page as well as the newspaper title and issue date. [P438†] Use the place to distinguish
papers with the same title, then go directly to the stated issue and page. Record any stated burial
plans and survivor relationships from the recovered notice. [P442]

Keep four things apart: the database entry, the photograph, your own transcription of the
photograph, and any epitaph that a publication, memorial page or family compilation quotes. A
database's name, father's-name and date fields are its statement about the burial, not a reading
of the stone, even when a photograph is attached. A transcription the database supplies is someone
else's reading, like a quoted epitaph. Read the photograph blind first: transcribe what is legible
and mark what is not before you look at the database fields or a quoted epitaph. If you saw them
first, say so beside your reading: it is then not blind. Then set the other readings beside yours
and mark each of their words as shown on the photograph, contradicted by it, or not visible in it.
A word that only the database or the quotation supplies stays attributed to that source and is not
reported as part of the inscription. Not visible is not absent: the word may be eroded, on a face
not photographed or outside the image.

On a Find a Grave memorial, trace each typed date to its own source. Count a date copied
from the pictured stone as a derivative reading of that inscription. If the date differs
or adds information, look for a cited record or an explanation in the memorial. Check the
identified record, such as a death certificate, and leave the typed date’s basis unknown
if you cannot trace it. [S92] [S93]

At Săpânța's Merry Cemetery, record the painted cross’s carved scene and epitaph separately.
Use a depicted activity as a lead for an occupation search. Confirm the occupation in a
record independent of the carver’s depiction. [P205], [P207]

Before using the comparison, check that the attached photo actually shows the target's
marker. If the name or plot evidence points to a different marker, log the attachment as
a mismatch. Read doubtful letters and symbols against the carving. Preserve even apparent
errors in the literal transcription and keep proposed corrections in the research notes.
[P160]

Preserve each face’s carved line breaks in the literal transcription. If a field takes only one
line, mark each line break with `/`. Keep apparent spelling and date errors as carved, with any
proposed reading or correction in the notes. [P226], [P230]

In a family plot, check the central monument as well as the individual stones. Inspect its
front, back and sides for shared inscriptions, and keep each date and relationship with the
name and surface it belongs to. [P230] According to the supplied RootsTech excerpt, a central
pillar can supply family details and dates beyond the individual markers. [S121†]

If her inscription reads only ‘Mrs. [husband’s name]’, transcribe the designation as carved
and keep the birth and death dates separately. Leave her given and maiden names unresolved.
Use the husband’s name as a search lead in the census and check the household against the
burial evidence. [P193]

For a Polish immigrant buried in the United States, inspect the stone and cemetery record
for an exact village of origin. Preserve the spelling and the place's stated role. Use a named
village to choose candidate parishes and check the lead in the immigrant’s U.S. parish
marriage or baptismal records. [P197]

Treat the birth name and birth date on the stone as leads when the informant's firsthand
knowledge is unknown. An accurate memorial transcription still carries the same inscription
claim. Check those details against a birth or baptism entry where available. [P160], [P163]

Record the pixel width and height of each image you read, and what was and was not legible at that
size, for example `1200 × 900 px; given name and month-year legible; father's name eroded`. Read
the largest copy available, not a thumbnail. A word that cannot be read in a small or compressed
copy is unread, not missing from the stone. An AI model may receive a smaller image than the file;
see [ai-for-documentary-records](ai-for-documentary-records.md#the-pitfalls-worth-internalizing-the-least-obvious-most-llm-usable-part).

On a sandstone marker, record where the face has peeled away before trying to improve the
image. Mark lettering on a lost surface as unavailable and look for a dated photograph or
transcription made before the loss. [S122] According to the supplied RootsTech excerpt, even
a standing stone can have lost its inscribed face. [S121†]

According to the Family Tree Magazine cemetery segment, try inverting the colors of a photograph of
faint lettering. [P231†] Use a local working copy and check the reading against the original. Label
each reading by image and mark any still-doubtful letters. [P226], [P232]

Record whether anyone outlined the inscription before photographing it. Compare a doubtful letter with an untreated image if available and label each reading by its image. In a matzevah discussion a reader proposed that an apparent מ was the traced ה of צנועה [P17]. Without an untreated image, record the expected formula as a reason to recheck the carving.

For a difficult inscription, an optional second photograph uses light directed from the side
by a hand-held reflector or flashlight, held clear of the marker. Keep the ordinary-light and
side-lit views together, label the surface and lighting, and leave uncertain letters unresolved.
This step does not involve rubbing, cleaning, wetting or touching the marker. [P27]

Record which faces of the stone, and of any family monument, the images actually show: front, back,
sides and any lower additions. A spouse, a second burial or a list of children can appear only on
the back. On a Jewish stone, the back can carry the Hebrew name and patronymic, while a
memorial-site photograph may show only the English front. Mark an unseen face `not examined`, not
absent, and queue a request for its photograph. Label the surface each image shows and keep
unreadable parts explicit. [P26] Do not record a person as absent from a marker after only one face
has been inspected. The [family-cemeteries video](https://www.youtube.com/watch?v=rA5-uq548q4),
[cemetery photographs tips](https://www.youtube.com/watch?v=7zW86N6q4Yc),
[cemetery steps session](https://www.youtube.com/watch?v=crq_j9WnVn8) and
[Lil Dicky tree session](https://www.youtube.com/watch?v=SKDoU7MJkds) motivate this. A name on
another face does not by itself establish burial at that spot or a relationship, and the back may
carry nothing.

On an authorized visit, photograph every accessible face and any smaller inscribed detail even when
writing the transcription on site. Check for footstones, cornerstones and enclosures. Record damage
and visible repairs with the affected face so later readings can be checked against the right
feature. [P226], [P230]

When a published transcription leads to a surviving marker, inspect the whole stone and its
setting where accessible. Add its carved imagery, dimensions, shape and placement to the packet
alongside the inscription. [S288] According to the supplied lecture excerpt, the presenter used
these observations alongside the Coming Street Cemetery transcriptions. [S285†]

According to the supplied Oren excerpt, pieces of the same stone near a fallen marker can carry
more of the inscription. [P468†] Record and photograph each possible fragment in place. Compare
its material, break edges and exposed lettering before combining readings. Leave any face-down
surface unexamined and check for an earlier photograph or a conservator’s record of that face.
[P483]

**Privacy gate:** <!-- privacy-gate: contact --> A fallen-marker inquiry shares the deceased’s name, the grave locator, the marker’s condition and the requester’s reply details with the cemetery operator. Answer the privacy gate in `SKILL.md` before sending.

If a fallen marker conceals the inscription, leave it in place and ask the cemetery
operator whether it can arrange a professional reset. Inspect the newly exposed face
if the work goes ahead. [S270] According to the supplied Garber excerpt, the presenter
had a fallen stone reset after finding its text unreadable. [S267†]

When a monument has an inset or added plaque, transcribe the original stone, the inset and
any maker’s mark on the enclosure under their own photo locators. Label a named maker and
place with the object they identify. In the Fasty survey, a Russian dedication surrounded
a Polish plaque naming a different set of people as buried there. [P290] Read each
surface’s burial statement on its own before checking the interment register. [P230]

When a full name occurs twice on one marker, keep each occurrence with its own dates
and photo locator. In the Fasty survey, the same full name appears with two overlapping
lifespans. Keep entries with distinct lifespans as separate candidates while checking
the interment record. [P290]

Give a loose plaque leaning against a gravestone its own survey code and transcription. Keep
the legible letters and mark any gaps under the plaque’s code. Record which stone it rests
against as a locator and leave its original attachment and grave open. [P578] [P230]

For a reused Spanish burial niche, transcribe each surviving tablet as an inscription and check
the niche’s interment history for earlier occupants. According to the supplied video excerpt, a
later interment can bring a new tablet in place of the old one. [P317† @2026-12-11] València
documents reuse of occupied niches and permits tablet replacement. [P319 @2026-12-11]
[P320 @2026-12-11] Use the recorded interments, exhumations and transfers to establish who was
placed there and what happened to the earlier remains. [P319 @2026-12-11]

At the Ligurian mountain cemeteries Holthausen surveyed, check the stone closures of stacked
coffin niches for names and dates. Include the slabs above eye level when assessing what the
survey can read. In a family burial house such as the one he photographed at Ville San Pietro,
group the inscriptions by structure and use the grouping as a kinship lead. Keep each person's
inscription and the evidence for any specific relationship separately. [P557]

When reading Polish and Lithuanian names in a burial group, retain each spelling as carved
and log any supplied variant separately. Repeat the search with both forms and include nearby
family stones outside a language-specific survey’s selection. A Pivašiūnai survey omitted a
stone it found because the surname was written in a Lithuanianized form. [P291]

Read the Polish and Lithuanian text on a shared stone together. Use the wording and layout
to record which names the inscription groups. A switch of language can occur within one
family’s inscription, as in the Kazokiškės survey. [S137]

For each person named on a family monument, retain the literal burial-place statement and its
image/surface locator separately from the monument's physical cemetery and plot. A family
monument can name people buried elsewhere; compare their location statements with available
burial records instead of assigning everyone named on the monument to its plot.
Unresolved burial locations stay open. [P26]

In Paczkowski’s published reading of Nemajūnai marker 10, attach the burial by the church to
Franciszek Jodkowski and leave the other names’ burial locations open from that clause. [S174]

For a deceased transgender person, check the inscriptions and burial lists already at hand
under their documented chosen name and any documented earlier name. According to the supplied
Leclerc Q&A excerpt, a family may use the chosen name on the stone. [S57†] Keep the literal
inscription and the other documented name forms with their own sources. A mismatch alone
leaves the identification open. [S60]

For a marker built into a wall or laid as paving, record its observed location and look for a
heritage survey or earlier description that traces its previous setting. Leave the grave location
open until burial evidence places the remains. [P287] The 1600 Mościcki slab in the church
vestibule at Jabłonka Kościelna had reportedly served as paving after the family chapel at
Tybory-Kamianka was demolished. [P285] [P286]

If a firsthand removal account identifies an off-site use for a missing marker, carry that site
as a lead to the stone. Dwyer describes tracing missing cemetery markers to turf-covered
stepping stones. [S149] Leave buried stone in place and use any pre-removal survey to check
the inscription. [S124]

If a church book marks a person as deceased without a date, check older markers displayed
around the church as well as standing graves. At Hemeln, check the stones along the south
side of the church and the crosses along the west side. Keep any inscribed death date
with its marker and leave the grave location open on a display stone alone. [P572] [S81]

For the inscribed stone recovered at Fort Anne in 1989, record `JOSEPH DE MENOV SIEVR DONES`
and `1651` as the reading supplied by Parks Canada’s tapestry guide. [P487] Follow Estes’s
suggestion to read the `V` as `U` in `MENOV` and `SIEVR`. Keep `Menou` and `Sieur` as working
forms alongside the literal reading. [P486] The guide leaves the stone’s purpose open. Keep
`1651` in the inscription field and require separate evidence for a death date, burial date
or grave location. [P487]

At Kalevankangas in Tampere, record inscriptions on stones outside the west wall under
their display locations. These markers were moved from inside the cemetery. Flowers at
a displayed stone still leave the grave location open. Use burial evidence to place
the grave. [P535] [P536]

At Šeduva’s Old Jewish Cemetery, distinguish the assembled gravestone fragments in the
Star of David lapidarium from markers for individual graves. According to the supplied
Kyläkoski excerpt, the display is by the Lost Shtetl Museum. [S214†] The museum describes
the lapidarium as assembled from unidentified fragments. Use the cemetery survey to locate
that display within the old ground and leave each fragment’s original plot open. [S215] [S216]

For a slab missing from the floor of Vadstena Abbey Church, follow the outdoor display lead
reported in Kyläkoski’s account. [P459† @2026-12-11] Check the Trossboden gravestone exhibit
for slabs moved from the church and transcribe any legible names under the slab’s display
locator. [P460 @2026-12-11] [P461 @2026-12-11]

For a St. Marien grave slab in Wismar, follow the paving and display leads reported in
Kyläkoski’s account. [P459† @2026-12-11] Check the paving outside St. Nikolai along the
Frische Grube, where fragments from St. Marien were reused. [P462 @2026-12-11] [P463 @2026-12-11]
At the St.-Marien-Forum, check the displayed slabs alongside the interpretive panels.
[P464 @2026-12-11] [P465 @2026-12-11]
Record any name supplied by a panel under the panel’s locator.

In a columbarium inscription, record a stated place of origin and any permitted destination
for a future transfer in their stated roles. Look for a dated record of an actual transfer before
changing the interment location. A published selection organized around stated origins can omit
people whose plaques give no origin. Keep the burial open and look for a fuller inventory or the plaques themselves.
[P288]

A name cut on a stone before that person died records where they meant to be buried when the
stone was set, not a burial. A couple's stone put up at the first death, or a stone bought at a
child's death that also names the living parents, can leave a survivor's death date blank or
part-cut (`19__`). That blank shows neither that the person is still alive nor that they lie
there: they may have moved, divorced or remarried and been buried elsewhere, been cremated, or
died with nobody to have the date cut [P111], [P112], [P113], [P114], [P144]. Record the burial
as unresolved until an interment entry or other burial record places it. Until a death record is
found, treat a survivor who could still be alive as a living person [P144].

A widow named beside her first husband may appear in later census, death and burial records only
under a later husband's surname, so search for her under each later married name [P110], [P112].
One person can have a stone with each spouse in different places while lying under only one.
Look for the other stone, and record each stone's wording apart from the place of burial
[P115], [P145]. A death certificate's burial-place field is a lead to the cemetery, not the
interment record (Section 4): settle the burial with that cemetery's interment entry.

Many 20th-century monuments in the former Soviet Union carry a portrait of the deceased: a
photoceramic or enamel medallion, or a photograph under glass or plastic. [P30, P31] A grave
photograph is then also a person photograph. Record the portrait as attributed by the inscription
on the same monument, never identified by face, and never compare it with other photographs.
Repeated photographs of one monument are one chain for its inscription and portrait, not
independent confirmations.

Check a damaged marker for a surviving portrait even when its inscription is unreadable.
Mark the affected field or the whole inscription as illegible, as appropriate. [S249] Record
a documented lost portrait as formerly present and cite the source that places it on the
marker. [S250] Leave the sitter unidentified when the portrait has no documented attribution.
According to the supplied Paczkowski excerpt, one damaged marker retained its portrait and
another had lost its photograph. [S248†]

If an altered plaque leaves its link to a portrait unclear, give each part its own photo
locator. Keep the name and dates with the plaque reading and leave the portrait’s subject
unresolved. Record any person’s recognition of the sitter as that person’s claim. [P400] According to the Ozerki account, a partly
painted-over name prompted the author to question the attribution. [P399†]

Transcribe relationship words in a dedication with the person to whom they refer. A role
such as wife or daughter can be recorded when the dedication leaves the relative unnamed.
Keep a dedicator’s role separate from any burial claim. [P400] According to the Ozerki
account, some inscriptions name a relative and others give roles alone. [P399†]

Read *Gew. von der Familie*, the wording reported in the supplied Předcůvky excerpt [S283†],
as “dedicated by the family” [S284]. Record the named family as the dedicators.

If the inscription dates a dedication from a relative, record the year and the named
relative under the dedication. Leave the dates of death and installation open unless the
inscription or another record dates those events. [P291] [S23]

According to the supplied Dzen excerpt, a dedication from the deceased’s wife or mother is a
lead to a later death for her. [S21†] [S22] Start the search for her death record in the year of
the commemorated death and search forward. Keep earlier years open until there is
evidence she survived the deceased. A dedication can be added well after a death. [S23]

When a shared gravestone caption ends with a parentage clause for the listed children,
attach the stated parents to each child it covers. Keep each pair of years with the name
it follows and record any shared locality for the group. Attribute the details to the
caption until the inscription supports them. [P579]

Record an inscription crediting the deceased’s children with erecting the stone as a collective
attribution. [P577] According to the supplied Family Locket excerpt, the presenter raised a
candidate child’s participation as an open question. [P576†] Leave each child’s participation
and any proposed parent-child link unresolved from that wording alone.

When a shared marker gives the same death year for several children, record each child’s
day and month where legible. Leave the cause of each death open from the dates alone.
Check the individual death entries before assigning a common cause. [S137] [S140]

When a stone says “erected by” and names someone, record that person’s stated role in
erecting it. Leave who supplied the birth or death date undetermined until evidence
identifies that informant. [S92]

When a caption says who paid for the marker, record the funder and the person commemorated
in their stated roles. Attribute any stated relationship to the caption. According to the
supplied Paczkowski excerpt, one caption names a daughter as the funder. [S248†] Use an
inscription’s relationship wording as a separate reading when it is legible. [S251]

For supplied cemetery-visit photographs, retain an actual cemetery-sign photograph as a
context image and link it to the corresponding grave-photo IDs using the supplied visit
notes or other documented association. On an authorized future visit, photographing the
cemetery sign first can help preserve this context. If no such image was supplied, record
it as absent; do not invent a sign image or assume that every adjacent camera file belongs
to that cemetery. A sign identifies the photographed place, not the person or burial. [P24]

Before surveying multiple graves, sketch the natural rows against fixed features such as fences,
paths or trees. Work section by section in row order, number the rows and assign each monument a
unique survey code. Use that code on the sketch, photos and transcript, keeping survey codes
distinct from official plot numbers. [P226], [P230]

If dictating inscriptions during an authorized visit, state the monument code and face first, then
say and spell each name and repeat each date. Record and transcribe the audio on the user’s device,
and check the transcript against the photographs before entering names or dates in the packet.
[P226]

Read any wide shot of a row or section in a supplied photo set as well as the close-ups. It
records where stones stand relative to one another and can show a stone with the target surname
that nobody photographed close up [P119], [P149]. Log such a stone as `seen in wide shot, not
photographed` with the image ID, read only what is legible at that size, and queue a close-up
or a return-visit item. On an authorized visit, photograph each group of graves together before
the single stones [P149].

For a bilingual stone, transcribe the Hebrew and secular-language portions separately. The
gravestone tutorial demonstrates the deceased's Hebrew given name and the father's Hebrew name
as useful leads that can be absent from the secular portion. Preserve the raw wording, the
person's stated role and uncertain letters before adding a translation. Do not require every
stone to contain the same fields. [P1, O1]

Compare the father’s Hebrew name on the candidate’s marker with the father’s name on the
markers of suspected siblings. According to the supplied livestream excerpt, the presenter
made that comparison to assess a family link. [P566†] Use a match to prioritize checking
for a shared father in independent records before assigning the sibling relationship. [P567]

According to the supplied Oren excerpt, check for German lettering on later Tarnów markers.
[P468†] The Tarnów museum’s guide also describes twentieth-century stones with Polish or German
inscriptions. Transcribe the visible Latin-letter name separately from the Hebrew reading and
use each form in the name comparison. [P472]

On a short formulaic Hebrew epitaph, transcribe the descriptor before the name as its own field:
for example איש or אשה, הבתולה (maiden), הבחור (young man) or הישיש (old man). Use it as a possible
life-stage or marital-status clue when comparing candidates. Keep the literal term when meanings compete: readers proposed both ‘groom’ and ‘young man’ for החתן on one matzevah [P17]. Leave exact age and marital status open.

Before treating a word on a Hebrew stone as a surname, check whether it is a status or occupation
marker, such as כ"ץ for a kohen, הלוי for a Levite, or, less certainly, שו"ב for a ritual
slaughterer. Record the literal letters and the proposed expansion separately. Assign the title to
the man it follows: after a woman's patronymic, it describes her father, not her. Try to find the
person in the locality's records for the period by given name and father's name rather than by the
apparent surname. The [matzevah-reading discussion](https://forum.j-roots.info/viewtopic.php?f=208&t=9621)
and [title question](https://forum.j-roots.info/viewtopic.php?f=75&t=7576) motivate this. כ"ץ (Katz) can be a real surname in other contexts, and neither thread proves an identification. A conflict such as
'bar' followed by a female name stays unresolved until the image is checked.

According to the supplied Oren excerpt, read a clear בן מורנו (*ben Morenu*) as “son of our
teacher.” [P468†] Enter the personal name that follows in the father’s field and retain the
honorific separately. A bare ב״מ can also expand to “son or daughter of Mister.” Preserve
the abbreviation and use neighbouring words to choose an expansion. [P475]

According to the supplied Oren excerpt, *Av Beis Din* identifies the head of the Jewish court.
[P468†] Preserve the title as written, including אב״ד where that is what appears, and record
the court locality if the text supplies it. Read an entrance sign that gives the office as an
attributed biographical statement. Seek separate evidence for the burial. [P475]

Transcribe ר׳ or ‘Reb’ as an honorific. Check ‘Rabbi’ or ‘Rev.’ against evidence for ordination and for the work the person performed. Community histories quoted for one man described as ‘Rev.’ identified him as a ritual slaughterer and teacher [P20]. Record those roles separately and leave ordination open where the sources are silent.

Do not expand ב"ב as the city of Bnei Brak by default. The abbreviation has many expansions, among
them בני ביתו ('his household'), the Talmud tractate בבא בתרא (Bava Batra), בעל בית ('householder')
and בן בנו ('his grandson'). [P48] In a rabbinic citation, test the tractate first [P49]; after a
person's name in a greeting or dedication, test 'his household'. Read it as Bnei Brak only when the
context is clearly a modern address; otherwise the family gets a false residence.

Keep the dates separately:

| Field | What to retain |
| --- | --- |
| Death date on inscription | Literal English/secular and Hebrew forms, each with its label |
| Age at death on inscription | Literal value and stated units, linked to the inscription's death date; missing units stay unknown |
| Calculated birth-date lead | Separate derived value, input death date and age, calendar and arithmetic; label `calculated, not stated` |
| Burial date | The date explicitly supplied as burial, with its source |
| Database date | Displayed value, field label and record URL |
| Photograph date | When the image was taken, if stated, and separately when it was posted, each with its source |
| Converted date | Separate derived value, calendar and conversion basis, if checked |
| Unreadable or absent value | Unknown; no guessed completion |

The death date that a record or database gives, the burial date, the date on the inscription and
the photograph's date are four different statements, and any of them can be unknown. Keep each as
its own labelled date with its source, and leave an unknown one empty, in the packet and in any
tree entry made from it. Do not fill a missing burial date with the death date, the inscription's
date, or the date the photograph was taken or posted.

**Check:** An unread inscription, missing date or unverified conversion stays unknown. The
packet records the source statements and does not select a final death date. [P1, O1]

When an inscription dates the death by a festival day or its abbreviation, such as אחש for the
last day of Pesach, expand it to the Hebrew calendar day before any Julian or Gregorian
conversion. Keep the literal phrase, the expansion and the reference used as the basis in the
Converted date row. Check the day against the community's festival practice, and convert only when
the year has been read. Do not replace the phrase with an approximate 'around Passover'. The
[festival-date discussion](https://forum.j-roots.info/viewtopic.php?f=208&t=9621) motivates this
with one abbreviation glossed by a link. It sets no conversion rules.

If a Hebrew date reading names a festival, check the inscription for a word that places
the death at night. A reader of CompGen’s Scribe AI example proposed a night-of reading where the
tool gave the festival alone. Keep both readings if the wording is unclear. [S85] [S86]
For a legible reading that places the death on the night of Shemini Atzeret, use the
night beginning 22 Tishrei. Check the civil evening and the date after civil midnight
against the civil record before choosing a civil date. [S87]

According to the supplied Oren excerpt, read Rosh Chodesh Shevat as 1 Shevat. [P468†] Tevet has
29 days in the fixed Hebrew calendar, so this Rosh Chodesh lasts one day. For another month,
check the preceding month’s length. If it has 30 days and the inscription gives only Rosh
Chodesh, keep day 30 of the preceding month and day 1 of the named month as candidates unless
the wording or weekday resolves the choice. [P476]

Read how a Hebrew year is written before converting it. לפ"ק (לפרט קטן, 'by the small count')
marks a year written without the thousands, so תשי"ח לפ"ק is 5718. [P44, P46] The numbers 15 and
16 are written ט"ו and ט"ז, not י"ה and י"ו. [P44] The Hebrew year begins in Tishrei: subtract 3761
for a date from Tishrei to 31 December and 3760 for a date from 1 January to the end of Elul.
1 Tishrei 5718 fell on 26 September 1957. [P43, P45] A year read without its month therefore
spans two civil years (5718 gives 1957 or 1958): record the span in the Converted date row, not
one year. In a leap year a bare Adar is ambiguous unless the stone says Adar I or Adar II; keep
both candidate dates. [P45, P46] נלב"ע expands to נפטר לבית עולמו ('departed to his eternal
home'). [P47]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Calendar conversion sends the deceased’s transcribed Hebrew date to JewishGen. Answer the privacy gate in `SKILL.md` before submitting it and keep names, images and other details local.

For a legible Hebrew day, month and year, use JewishGen’s standalone
[Calendar Converter](https://jewishgen.org/JOS/josdates.php). Submit only those three fields.
Keep the Gregorian result in the Converted date row beside the literal Hebrew date and preserve
the inscription’s event label. [P306 @2026-11-23], [P307 @2026-11-23]

According to the supplied GeneaVlogger excerpt, Hollander Waas used the converter for JOWBR
entries with dates given only in Hebrew. [S239† @2026-12-12] On a JOWBR record with a Hebrew-only
date, use the record’s Hebrew–Gregorian converter when offered. [P306 @2026-12-12] After clearing
the calendar-conversion gate, submit only the recorded Hebrew day, month and year. Use the
standalone converter if the record offers no shortcut. Keep the Gregorian result in the
Converted date row and retain the literal date with the database’s event label. [P307 @2026-12-12]

A Hebrew day begins at sunset. Converters return the civil date of the daytime part, so a death
after sunset may have fallen on the civil evening before the converted date: keep both civil dates
unless the time of death is known, and compare each with the civil record. [P74, P75] Most Hebrew
stones give the date of death, after נפטר or נפטרה ('died'); some older European stones give the
date of burial instead. Note which word the date follows before you label it a death date. [P76,
P77]

When an inscription supplies a death date and age in years, months and days, retain both
literal inputs before calculating a birth-date lead. Amy Johnson Crow's example counts
back the years, then months, then days, carrying the year and using the actual length of
each month crossed. Record that arithmetic and its calendar basis with the calculated
value. Incomplete age units, an uncertain calendar or unresolved month-end/leap-day
conventions do not support a unique exact birth date; leave the calculation unresolved
where its basis is missing. The recorded age may itself be inaccurate. Keep a separately
stated birth date alongside the calculation and send a conflict to evidence and proof
judgment, rather than overwriting either value. [P23]

Read an ordinal year of life as the year in progress. A death in the 70th year implies
69 completed years when the wording is used literally. [P500] [P501] According to the supplied
Litvinovka excerpt, the author estimated 1857 from an inscription giving 1927 and the 70th
year. [P499†] With only that death year, carry both 1857 and 1858 as calculated birth-year leads.

If a source reports reinterment or a replacement marker, retain original burial, reported
transfer and later marker installation as separate source-linked events. Keep original and
present cemetery/plot locators separately; seek the relocation or register evidence for an
unresolved transfer. George Estes’s 2023 marker dedication was announced for Oak Ridge Cemetery, but the transfer of his remains is reported in family accounts [P35].

For an older marker missing from the Evangelical cemetery in Nebužely, check the four relocated
stones beside the Evangelical church in Libiš. Místa reformace dates their presence there from
2000. [S200] For a match in that group, record Nebužely as the original ground and the Libiš
churchyard as the marker location. According to the supplied Lednická excerpt, the move included
remains and took place in 2000. [S199†] The Hungarian Reformed association’s photo caption reports
that the remains and stones were moved in autumn 1999. [S201] Keep the reported dates with their
sources and leave the exact reinterment date open.

Use the Libiš group for Judit Végh, Jan Végh’s wife, and the three Nebužely pastors identified
in the group according to the supplied Lednická excerpt. [S199†] [S200] [S201] For Judit’s stone,
check the maiden surname, stated origin, death date and age against Ferdinand Hrejsa’s
transcription. Record 13 September 1819 as the death date in that transcription and log the
1840 date from the church listing as a discrepancy. [S202] [S200]

Date the delivery or storage of a new sarcophagus separately from the transfer of remains.
For Kaarina Maununtytär, use the 1866 notices for the sarcophagus and the later transfer report
for the move of the coffin and remains on 27 August 1867. [P583] Use that report to resolve
the destination implied by the approved tablet wording. Record the Tott vault as the previous
resting place and the Kankainen chamber as the receiving site. [P583] [P584]

According to the supplied Oren excerpt, compare the inscribed name, the outline and specific
carved details, such as the shape of the candlesticks, in the older and newer photographs.
[P468†] For a Polish Jewish stone, record visible paint under the date of the image that shows
it. The Zduńska Wola survey documents traces of pigment and discusses repainting. Keep a
difference in color open while you compare the carving and lettering. Allow for pigment loss
or repainting between the two images. [P481]

According to the supplied Oren excerpt, a replacement can reproduce the old marker’s appearance
and occupy the same spot. [P468†] Compare the historical photograph with the present marker and
check the restoration record for a copy or reinstatement. Keep any original and replacement
readings under their own image or report locators, including text added to the replacement.
[P480]

When a funerary sculpture was recut during restoration, record its earlier position and condition,
the recutting and any planned placement under the dated report. Use a later observation to
establish where it was installed. In the *Tähti* report reproduced by Kyläkoski, the bust had
lain face down on the Tott chamber floor with wear from dragging. The report describes the
recutting and gives a wall as the planned placement. [P583]

Transcribe ‘woodman of the world’ or ‘Dum Tacet Clamat’ as carved and use it to look for
Woodmen of the World membership. Seek an explicit membership statement in contemporary
death or funeral coverage. A tree-stump shape alone leaves the affiliation unresolved.
[P209], [P210]

For a U.S. government headstone, distinguish the pointed, shieldless Confederate design
from the rounded Civil War–Spanish War design used for Union veterans. Use the shape to
label the design and check the inscription and service record for the veteran’s allegiance
and unit. [P223]

To recover the earlier inscription on a replaced U.S. government headstone or marker,
check photographs taken before removal. According to the supplied Scott excerpt, she kept
a photograph of the previous marker. [S228† @2026-12-12] VA guidance requires destroying
replaced marble and granite markers removed from graves so their lettering is unreadable.
Bronze markers go back to the contractor. [S231 @2026-12-12]

When a volunteer transcription runs a company letter into a regiment number, compare the upright
character with adjacent letters and digits on the stone, then test the candidate unit and company in
the service roster. According to Scott’s reading, `Company 113th Wisconsin Infantry` could be split
as `Company I, 13th Wisconsin Infantry`; use the National Park Service’s 13th Wisconsin Infantry
entry to check the unit name. [P255†], [P256]

When one grave has a family stone and a commemorative marker, such as a military marker a society
placed later, record each date with the marker it comes from, who placed it and when. Record
lettering cut later, such as sandblasted text beside raised original lettering, as a later
addition. A date conflict between markers stays an unresolved discrepancy (Section 5). [P66]

According to the supplied Genealogy TV excerpt, a Confederate foot marker can supply initials
and a surname or give details such as rank and company. [P438†] Transcribe each field as carved
on the foot marker. Read `C.S.A.` as a lead to Confederate service. Check the family stone and
the service record before expanding the initials or assigning a rank or company. [P441]

For a name on the Great War memorial along boulevard de Ménilmontant at Père Lachaise, record the
monument as commemoration of a Parisian death or disappearance and seek a separate burial record
before assigning a grave. [P233], [P235]

According to the supplied Oren excerpt, the pillars at the new Jewish cemetery in Kałuszyn
provide names to investigate. [P468†] Read the names on the three monuments unveiled in 2022
as commemorations of Kałuszyn Holocaust victims. Use a matching name as a locality lead and
seek individual evidence before assigning a residence or burial. [P482]

According to the Family Tree Magazine excerpt, burial in New York City’s Trinity Churchyard is
tentative for the soldiers commemorated there. [P326†] Record the Soldiers’ Monument’s claim of
churchyard burial as a collective claim about Revolutionary War captives. Require separate burial
evidence before placing an individual there. [P327]

For a U.S. government marker, look for the memorial designation `IN MEMORY OF` [P176]. A relative reported a Maryland veterans’ cemetery tablet for a sailor lost at sea aboard USS *Cyclops* [P175]. Record the memorial site separately and seek a disposition record before assigning a place of burial.

On a shared stone that includes symbolic commemorations, record each commemorated
person's stated place of death with their own inscription. Keep the interment open
until a burial record places them. Paczkowski describes a Fasty marker that also
commemorates two people who died in Siberia. [P290]

Date a stone independently of the deaths it records. One researcher found court records dating a stone to 1906 for a relative who died in 1888 [P116]. An Irish family stone may record deaths several decades after the event from relatives’ recollections [P117], [P142]. Check its dates against a census, civil death registration and burial register, testing even a death inscribed as 1899 against a possible 1901 census entry for the same person [P117]. For the marker’s purchase or erection, check estate or court accounts, cemetery burial or memorial registers, and funeral-home files [P116], [P143]. Record an unknown erection date as such.

For an anniversary monument, check the sponsoring association’s resolution and the dedication
proceedings for evidence of when the stone was put up. [S252] [S253] Attribute any inscribed
birthplace and birth year to the later commemoration and check earlier records for both.

Check dated repair accounts when the erection date is unknown. A completed repair that identifies
an existing stone establishes that it was already present by the repair date. [P585] [P587] Use
the Nederluleå Hembygdsgille’s account of the Ryssgraven restoration to establish that the stone
was present by 1933. [P587] Keep the erection date open until separate evidence establishes it.

When an earlier death appears on a stone that looks newer than an adjacent relative’s marker,
investigate later installation. According to the supplied road-trip excerpt, Elder inferred a
later installation from that comparison. [P549†] The publisher’s transcript also records it as
her impression. Leave the erection date open until a dated record places the marker. [P37]

When relatives’ markers share a design despite different death dates, check whether they
were installed together. Keep matching style as a lead and leave the installation dates
open until a dated record places the markers. [S139] [S23]

In a damaged or cleared cemetery, compare the present enclosure with any dated map of its former
extent. Record the areas outside the boundary as lost or not examined, so that a missing stone is
not read as absence of burial. For a stone recovered from a pile or dump, or reset in a special
row, record where it was found, the project's stone number or marking, and whether the reset spot
is reported as its original place. A displaced stone's present position does not locate the grave
and supports no neighbour inference. The
[cemetery-restoration discussion](https://forum.j-roots.info/viewtopic.php?f=208&t=9621) motivates
this. It does not show how original positions were determined, and its burial-count estimate is
simple arithmetic.

## 4. Carry the hit to the plot and cemetery records

Save the cemetery's name, address, section and plot exactly as supplied. JOWBR's full record or
cemetery link can provide cemetery contact information and maps. A BillionGraves photograph may
have GPS information; the cemetery-program tutorial demonstrates using its map to locate a
marker. Record a supplied coordinate as a coordinate, and a section/plot reference as a separate
locator. [P2, O1]

According to the supplied GeneaVlogger excerpt, JOWBR search results have a mobile layout.
[S239† @2026-12-12] At the cemetery, reopen the saved JOWBR burial record in your phone browser.
[P306 @2026-12-12] Check whether any supplied coordinates locate the individual grave. If the
point only locates the cemetery, use the section and plot to find the marker. [S244 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Dortmund cemetery query sends the deceased’s name and cemetery selection to the City of Dortmund’s online cemetery map. Answer the privacy gate in `SKILL.md` before submitting those details.

For a municipal grave in Dortmund, open the digital cemetery plan from the
[city’s cemetery page](https://www.dortmund.de/rathaus/verwaltung/friedhoefe-dortmund/).
Select the cemetery from the dropdown and search the deceased’s name under **Suche nach
Verstorbenen**. Log each miss against the selected cemetery. [S196 @2026-12-12] Open the mapped
grave and record its position and the grave type if shown. Read the background entry if the
map marks the grave with a blue star. [S195 @2026-12-12] [S196 @2026-12-12] [S197 @2026-12-12]

For a church cemetery in Dortmund’s outer districts, browse the published CompGen name list
for the matching ground. Roland zu Dortmund’s survey report lists Catholic Aplerbeck and
municipal Aplerbeck-Mitte separately. [S198] For a municipal grave, check the corresponding
CompGen survey for an inscription, including when the Ostfriedhof city entry supplies no
image. When both entries match the grave, compare the city’s cemetery-card names with the
names you can read on the CompGen photograph. Keep each with its source and leave marker
survival open after a photo miss. [S195]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Viersen Grabfinder query sends the deceased’s name or the grave locator entered to the City of Viersen’s cemetery service. Answer the privacy gate in `SKILL.md` before submitting either.

After a Viersen gravestone photo miss, use the City of Viersen’s **Grabfinder online** for the
burial lead. At Dülken, the city documents a QR code on the cemetery entrance signs.
[S103 @2026-12-12] [S105 @2026-12-12] In Grabfinder, search by the deceased’s name or known
grave locator. Save the cemetery, field and grave number, grave type, displayed name and
death date, and end of the rest period. [S104 @2026-12-12]

Check the map legend before using a colored polygon as a burial lead. In the city’s
documented 2024 scheme, red marks occupied grave sites and green marks available grave
sites. Use the field and grave number to match the result to the map. [S103] [S104]

For a Vitebsk burial described as being in the “German cemetery,” check the Lutheran
section of Old Semenov Cemetery (Старосемёновское кладбище), as identified in the
2009 exchange. [S82] Use the cemetery history to distinguish that section from the
former military and Orthodox grounds. [S83]

To match the Old Semenov grounds to the neighboring Yelagi district (Елаги), compare
the 1904 Vitebsk plans listed in the map catalogue with the cemetery’s historical
layout. [S82] [S84] Use the photographed brick gate as
a landmark for the Lutheran avenue and leave an individual grave unplaced until
burial or marker evidence locates it. [S83]

For Polish soldiers killed in Jabłonka Kościelna parish on 2–4 August 1920, check the
collective grave north of the main avenue in the parish cemetery behind the church.
[P285] [S91] Use figures 202 and 203 in the Karczewskis’ inventory to locate the grave
and check names on the 2015 marker. Keep any named soldier’s interment provisional
until an individual burial or transfer record supports it. [S91]

To check the cemetery attributed to a headstone photo, read its EXIF GPS and plot the camera
position against a mapped cemetery boundary on the user’s device. Record the boundary source and date and
whether the point falls inside or outside. [P366] [P367] Keep the comparison inconclusive if
the point is close enough to the line for GPS or mapping error to change the result. Check that
a tax-parcel outline actually represents the cemetery before using it as its boundary. [P368]
Use the inscription and plot records to locate the grave itself.

For a Salt Lake City Cemetery burial, use the [historic registration form’s boundary maps](https://ushpo.utah.gov/wp-content/uploads/2026/11/PRES-UT_Salt-Lake-County_SLC-Cemetery_form.pdf)
to distinguish the municipal plats from Mount Calvary Catholic Cemetery and the Jewish
grounds of B’nai Israel and Montefiore. Check the separately maintained Shaare Tzedek
ground in the North Plat when relevant. Keep the municipal plats in the search as well.
[S125] According to the supplied RootsTech excerpt, include both religious and general
burial grounds in the area. [S121†]

For a burial at the old Catholic cemetery in Saint-Ours, Québec, compare the mapped site
of the former Immaculée-Conception church with the separate cemetery opened in 1878.
Use the 1847 village plan reference for lot 2 and the 1880 Hopkins plan reference for
lot 47 to check which ground a pin identifies. The former church was demolished after
the 2025 fire. Keep the pin as a site locator and check the burial or transfer record
before assigning an individual plot. [P395] [P396] [P397] [P401]

For a Grande Ligne mission funeral described as taking place in the “English burial ground”
at St. John’s, check the old St. James Anglican churchyard in Saint-Jean-sur-Richelieu.
Roussy officiated at Lore’s burial, and the mission account places it at the English ground.
Keep the officiant, mission and cemetery as separate locators. [S210] [S211] [S212]

For the 1836 St. John’s burial, follow Roussy’s English wording in Estes’s transcription.
[S210 @2026-12-12] Use the mission account for the burial place. [S211 @2026-12-12]
Drouin’s Grande Ligne Baptist series on microfilm `3234` starts in 1839, after this burial.
[S213 @2026-12-12]

In Washington County, Virginia, keep Ebbing Spring Cemetery in the search for deaths after
the congregation moved to Glade Spring around 1792. [S33] [S36] [S50] Check the county will
books for a request to be buried at the old ground or beside a named relative there. Record
the request and verify its fulfillment separately.

For the original Ebbing Spring ground, look along the Middle Fork of the Holston near
Glade Spring. [S36] [S148] Use the monument erected by the Glade Spring congregation
as a locator for the old site. Require separate burial evidence to place an individual there.
[S36] [S147]

Use the Library of Virginia’s Washington County microfilm list to locate the will book for
the relevant period. [S37 @2026-12-12]

When a family burial may have been moved, check the surviving spouse’s will for a transfer
clause. Use the named destination to check who has a marker at the receiving cemetery. [S226]
Verify each reinterment separately. If an excavation report records mostly small bones or
fragments in the original grave, account for the reported transfer before interpreting the
find. Leave the extent of the removal open without evidence that establishes it. [S227]

At Mount Vernon’s African American Burial Ground, record 1760–1860 as the burial period stated
on the 1929 memorial. Use Mount Vernon’s archaeological survey to locate documented graves
and leave the occupants unidentified unless burial evidence places them there. Record any
named painted stones from the estate’s commemorative program as tributes. [S40] [S41] [S42] [S43]

When a churchyard has been paved or landscaped, compare the courtyard and gardens with a
dated plan of the burial ground. At Saint-Martial in Saint-Marsault, use the reused stones by
the church steps to flag the adjoining courtyard as a possible former burial area. [P493] [P494]
At Heuchelheim bei Frankenthal, use the churchyard on Estes’s 1840s map to test whether the
grounds around the fountain overlap the former cemetery. [P495] [P496] Keep individual plots
unresolved until burial evidence places them.

When a church is rebuilt or enlarged, align the old and new footprints on dated maps.
At Ellerstadt, compare the ground added by the 1893–94 rebuild with the old churchyard and
keep any overlap as a possible location for earlier graves. [P495] [P497] [P498]

For a burial before 1821 at Ellerstadt, keep the old churchyard in the search after a
marker miss. Estes describes the lack of earlier markers, and the local history puts
the opening of the separate cemetery in 1821. [S265 @2026-12-12] [P498 @2026-12-12]
Use the Palatinate church archive’s Ellerstadt inventory to choose the Lutheran or
Reformed burial register for the date. [S266 @2026-12-12]

For the former Beaubassin cemetery at Fort Lawrence, use the railway corridor as the locator
for reported exposure of remains during construction. The archaeological review places the
disturbance along the rail line and describes Cameron’s mapping of possible cellars. [P551]
Overlay the historical site and foundation plans and align them at the rail crossing, as Estes
suggests. Use higher ground near the village with no mapped foundations as a candidate area
and leave the cemetery’s limits and individual graves unresolved. [P550]

For a missing burial at the old Mustasaari church in Vaasa, open appendix 7b of Lena Spoof’s
*Vanha Vaasa* and check the names listed under the church and churchyard headings. [P513]
Look for the surviving spouse’s name as a plot lead, following the inference reported in
Kyläkoski’s excerpt. [P512†] Match the grave number to the plan in appendix 7a and record its
position relative to the aisle or chancel. [P513] Keep the listed name with the locator and
leave the interment unresolved until burial evidence identifies the occupant.

For an early grave at Joutsa, check block 9 beside the bell tower. The parish identifies it as
the oldest part of the cemetery and records the loss of its 1789–1901 burial list. Use the block
as a search area and leave the individual plot open until a marker or record places it.
[P511 @2026-12-11]

For the Tötterman marker at Joutsa, use the low ridge to the right of the old parish meeting
house on the approach from Hartola and the dark enclosure with two birches as 1858 locators.
Compare the enclosure with the photograph in the 2014 local history. [P510] According to
Kyläkoski’s excerpt, the account gives `C. C. A. T. 1826/47.` and presents Clas Christian Albert
Tötterman as the name locals would supply. [P509†] Keep `C. C. A. T. 26.2.1847` as the later
adaptation’s reading and check the stone before assigning a date from either text. [P510]

For a Sainte-Anne-d’Yamachiche burial recorded in the old churchyard by Lac Saint-Pierre,
retain that site as the original burial ground. Check the cemetery in the present village
as the receiving ground. The municipal history dates the transfer from the old cemetery to
3–5 November 1795. Keep that date range with the cemetery-wide move and leave the individual
plot unresolved unless a record locates it. [P449] [P450]

At Sainte-Anne-d’Yamachiche, record the 1995 Garceau–Doucet monument as a family tribute to
exile and resettlement. [S221] [S222] Assign each honoree’s burial or reburial site from their own
records. Leave Daniel’s reburial plot open and keep Anne’s burial search separate.

If a cemetery page has no marker photographs, leave open whether a marker was ever placed
and whether one survives. Check earlier surveys or records for the first question and a
dated inspection for the second. [P395] [P398]

According to the supplied Genealogy TV excerpt, a cremation can leave no cemetery marker.
[P438†] If the record gives only cremation, keep the disposition open. For a U.S. case,
allow for ashes kept by the family or scattered away from a cemetery as well as burial
or placement in a niche. Record a cemetery or other resting place only when evidence
specifies it. [P440]

To check a Find a Grave location, look for the same marker on BillionGraves. Match the carving
and marker before comparing the cemetery or any GPS point, and log the source of each locator.
BillionGraves distinguishes GPS headstone records from photos without coordinates. A shared
photo counts once for what is visible on the stone. [P160 @2026-11-18], [P161 @2026-11-18]

On a Find a Grave memorial page, use **Show Map** when available to inspect the contributed
marker location. GPS can be added separately from a photo. Read **Add to Map** as a prompt to add
coordinates, and check the photos separately. Confirm a plotted point against the section and plot
reference before using it on a visit.
[P258 @2026-11-22], [P260 @2026-11-22]

For an Arlington National Cemetery hit in MyHeritage, retain the interment date separately from
the death date. Save the service details and whichever locators appear, including a court, column
or niche for a columbarium burial. Open the cemetery’s **ANC Explorer** to check the locator
and both headstone faces where available. The MyHeritage collection comes from Arlington, so
matching entries there and in ANC Explorer can share a source.
[P272 @2026-11-22], [P289 @2026-11-22], [P273 @2026-11-22]

**Privacy gate:** <!-- privacy-gate: contact --> A Wilkes County cemetery lookup shares the candidate cemetery or deceased person’s name, any historic tract details supplied and the user’s reply details with Wilkes Heritage Museum staff. Answer the privacy gate in `SKILL.md` before asking.

For a family cemetery on former family land in Wilkes County, North Carolina, use the historic
tract as a search boundary. Estes suggests checking the McNeil survey for the cemetery location.
[P418 @2026-12-11] Ask Wilkes Heritage Museum staff to check the McNeil Cemetery Database for
the cemetery name or the deceased’s name. The museum’s collection includes cemetery and grave
locations and is available by appointment. [P420 @2026-12-11] Compare any returned cemetery
locator with the tract and leave the individual grave unresolved unless the record locates it.

If the section or plot is unknown, inspect the posted gravesite photos for the marker's
position in the grounds and its size relative to nearby stones. Use those features to choose
where to look on an authorized visit. Match the inscription before assigning the plot. [P209]

For the grave near Alaluulaja churchyard in Kyläkoski’s lead to *Illustrerad Tidning* no. 38
(1866), keep Ryssgraven in Gammelstad as the museum’s tentative identification she reports.
[P585] Plot the candidate memorial at 65°38′20″ N, 22°02′18″ E using the coordinates from the
2017 survey in Svenska Militära minnesmärken’s card Ö03. [P586] Compare its position relative
to the churchyard with the printed directions. Compare the cross Kyläkoski describes in the
illustration with dated views of the candidate site and check for later changes to the marker
before assigning the burial ground. [P585] [P587]

If a cemetery has no available plot plan, use legible dates on nearby stones to prioritize rows
from the burial period. According to the supplied road-trip excerpt, Elder started in the
oldest-looking section and was looking for a double marker described in the family history.
[P549†] Use the reported marker form as a visual clue and record which rows were actually
inspected if the marker remains unlocated. [P37]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Gidonim gravestone search sends the deceased’s entered name and cemetery selection to the Gidonim Project. Answer the privacy gate in `SKILL.md` before submitting them.

According to the supplied Oren excerpt, use a numbered Gidonim entry to check the inscription
shown in a Żarki grave photograph. [P468† @2026-12-11] In the
[Gidonim gravestone search](https://www.gidonim.com/he/tombstones/), choose Żarki (ז'ארקי).
[P478 @2026-12-11] Search by given name if the surname is uncertain or missing.
[P485 @2026-12-11] Open the numbered entry.
Keep its cemetery, section, row and marker number. Compare its surname, father and spouse
fields with the inscription and compare any supplied photograph with the inherited image.
[P479 @2026-12-11]

After locating a grave that would be hard to find again, keep a route sketch, photos, video
or directions from a named entrance or road. Mark turns by distinctive fixed landmarks, such
as a gate or path junction, and record any section and grave numbers. Mark the grave on a
local copy of the cemetery plan if one is available. [P417] According to the supplied
Novozhilova excerpt, record the walk back to the road if the outward route is unclear. [P410†]

If the GPS point and the cemetery layout disagree on a return visit, use the route sketch
and earlier headstone photos together to relocate the marker. [P417] Confirm the inscription
before recording a new position. According to the supplied Family Locket excerpt, Elder
relocated stones with her map and photos where some GPS coordinates were off. [S143†] [S144]

When a walk through the apparent oldest part of an unplatted cemetery misses the marker,
sketch the area you actually checked. Bound the miss by that area and leave the grave
location open. Elder’s visit to McGee Cemetery covered only the ground that looked oldest.
[S101] [S102]

**Privacy gate:** <!-- privacy-gate: contact --> A grave-location question shares the deceased’s name and suspected burial location, along with the user’s reply details, with a known relative, funeral attendee or person familiar with the cemetery. Answer the privacy gate in `SKILL.md` before asking and use an authorized route under Living people.

If the register is missing or the plot has no legible marker, ask someone who knows the burial
site to indicate individual graves and describe the features that locate them. According to the
supplied Novozhilova excerpt, use clues together, such as the number of graves in an enclosure
and a distinctive repair, and seek a second recollection separately if the first is tentative.
[P410†] Record each person’s identification as their own claim and mark the indicated plot as
provisional until other burial evidence confirms it. [P416]

For a secluded family plot, use a hand-drawn route from someone who knows the site. [S252] [S255]
After clearing the privacy gate, ask that person to accompany the visit if they are willing.
[S252] Keep the sketch as a route to the burial ground.

Use a distinctive surviving enclosure to test the reported location of a former family
plot. The Vitebsk account describes finding a family plot by its enclosure after other
people had been buried there. [S82] Record the enclosure and the later occupants under
separate locators and check the plot history before assigning an earlier burial to it.

For a reported family relocation, ask the relative to sketch the original burial ground
and identify the receiving family plot. [P35] Note which site the relative saw and who
supplied the account of the move. Keep the sketch and the indicated plot as leads to
the transfer or receiving cemetery’s interment record. [P451]

If a relative says a missing grave lies beneath a later burial, as reported in the supplied
Litvinovka excerpt, keep that plot as a lead and attribute the claim to the relative. [P499†]
Use the later grave’s locator to check the plot’s interment history for both burials and any
recorded removal. [P502] [P503]

According to the supplied video excerpt, a Spanish cemetery’s marker may be in a wall of
stacked niches. [P317† @2026-12-11] During an on-site search, check those niches where present.
Use the cemetery’s own numbering to identify the column and level. The Orusco de Tajuña ordinance
numbers niches from the bottom up within columns. [P318 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: contact --> A request to cross private land shares the visitor’s name, reply details and intended cemetery visit with the landowner. Answer the privacy gate in `SKILL.md` before sending.

Check the approach to a rural cemetery before planning the visit. If it crosses private land,
ask the landowner for permission before crossing, using an authorized contact route the user
already has. Keep the visit pending while permission is unresolved. [P321] [P322]

Before a cemetery visit, check the operator’s visitation hours for the planned day. At
Fort Snelling National Cemetery, use **Visitation Hours** under **Hours** and check the
season, the day of the week and any federal holiday. The office has separate hours.
[S296 @2026-12-20]

For Fuenteheridos in Huelva province, check Junta de Andalucía inventory entry `HU-FUE-005`,
*Cementerio Municipal*. It identifies a rectangular enclosure west of the built-up area. Use
the inventory to locate the ground and the interment record to check a burial. [S313]

If navigation ends without a visible cemetery, check nearby access lanes from the public road
and match a candidate entrance sign against an earlier photo. According to the supplied
road-trip excerpt, that comparison located a rural entrance on an overgrown gravel lane.
[P549†] Record the verified entrance separately from the navigation pin. [P37]

If a form can capture the device's current position, use that control only while physically at
the intended site. When entering information off-site, leave current-position capture unused.
Retain where the coordinate came from and what point it represents; keep an independently
supplied coordinate with its source instead of replacing it with the contributor's location.
Unknown point meaning stays unresolved. The dated Cemetery Registry demonstration motivates this
capture-origin check, not a guarantee of coordinate accuracy, grave identity or access. [P25]

If the death municipality in France is known but the cemetery is not, check whether its archival
descriptions list `registres des convois funéraires` or `registres des transports de corps` for the
relevant period. A Paris transport entry of 27 December 1955 gave Vignot in the Meuse as the destination for Victor Grandsire, four days after his death [P28]. Copy the date and destination, then seek the interment entry and plot at the receiving cemetery.

For an early burial in the Notre-Dame-de-Québec parish register, check whether the act
names a ground. Use the city’s cemetery history to distinguish Sainte-Famille, Sainte-Anne
and the cemetery of the Picotés. [S167] Keep the original burial separate from any later
deposit in the basilica’s ossuary. Leave an individual’s place in the ossuary open until
a record links the person to the deposit. [S166] [S168]

For a Père Lachaise ossuary reference, use the name recorded at deposit to trace the cemetery of the
former concession and search that cemetery’s daily burial register. Section 1.2.2 of the 2014 Paris
municipal audit identifies documentation of deposits from reclaimed concessions at Père Lachaise and
at the cemetery of origin. Record the deposit and earlier burial separately. [P233], [P234], [P200]

For a Gettysburg Union soldier missing from named burials, first look for evidence of death
in connection with the battle or of an original burial there. If the outcome is unknown,
check the [Civil War service records](us-civil-war-service-record-episodes.md#build-the-soldiers-card-timeline-before-writing-a-narrative)
for capture, later service or death. Once death or an original burial is supported, check
for evidence linking the temporary grave or a removal to reinterment. Weaver’s 19 March 1864 report
describes state lots used when the name was unknown but the state could be identified.
It also describes comparing coffin-book notes against the daily interment returns.
[S306] The National Park Service places Douglas Fowler probably among the unknown burials
and leaves his individual grave open. Keep evidence of death or burial separate from
proof of the individual grave. [S307]

To trace a U.S. service burial or transfer in the World War I era, look in RG 92,
NM-81 entry 1942, *Burial Case Files*, 1915–1939 (National Archives ID 595318).
Check for scans in the catalog by name, including surname group files when present.
Read reports, applications, letters and telegrams for the temporary burial, the next of kin's
choice of return home or permanent burial in Europe, and the actual transfer or reburial. Use the
**Report of Disinterment and Reburial** and any shipment papers to follow the remains
to the final cemetery. Keep a requested destination and the completed transfer separately.
[P173], [P218], [P219]

For an early military burial routed through Manila, use the post-cemetery papers in RG 92
to trace the death, temporary plot and shipment separately. According to Scott,
the route through San Francisco continued to the next of kin [P216†]. Follow the documented
route to the receiving cemetery. Treat a port or next-of-kin destination as a transfer locator.
Leave final burial unresolved until a burial record places it.
[P217], [P220]

When the plot cannot be located or the online entry lacks detail, identify the cemetery office
and prepare a request for the recorded burial and its plot location. The gravestone tutorial
recommends asking the office before visiting. Give the candidate name, known date, cemetery and
any existing locator; request the corresponding register entry or available burial information.
Send the request only when contact is authorized. [P1]

**Privacy gate:** <!-- privacy-gate: contact --> An unmarked church-cemetery inquiry sends the deceased’s name, known death or burial date and cemetery, and the requester’s reply details to the congregation or cemetery operator. Answer the privacy gate in `SKILL.md` before sending.

If the death certificate names a church cemetery and a marker search misses, ask the
congregation or its cemetery operator to check the burial records for a plot location.
According to the supplied Scott excerpt, the church helped locate an unmarked grave at
Cincinnati’s Union Baptist Cemetery. [S228† @2026-12-12] For that cemetery, direct the inquiry
to the church-affiliated Union Foundation, which manages the ground. [S232 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: contact --> A Calvary burial inquiry shares the deceased’s name, any known dates or grave locator, and the requester’s reply details with the Calvary Cemetery office. Answer the privacy gate in `SKILL.md` before sending.

According to the supplied livestream excerpt, a participant raised a coverage gap for Calvary
Cemetery in Queens. [P566† @2026-12-11] The operator’s public genealogy search covers only Ascension,
Gate of Heaven and Resurrection, so a miss leaves Calvary untested. [P568 @2026-12-11]
Contact the Calvary Cemetery office directly for the recorded burial date and grave location.
[P569 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: contact --> The Russian cemetery inquiries may share the deceased’s name, death date, cemetery or register number and the user’s reply details with the cemetery office, municipal funeral service or office that keeps the burial book. Answer the privacy gate in `SKILL.md` before sending.

When several cemeteries in a Russian locality fit and no index settles which one, ask the
cemetery office who holds each burial register. Provide the full name and exact death date if
known, and record which grounds and years staff checked. According to the supplied Novozhilova
excerpt, ask whether staff can check all candidate registers. [P410† @2026-12-11] In Yeysk, the
municipality lists the Center for Urban Services (*Центр городского хозяйства*) for funeral and
cemetery services. [P411 @2026-12-11] Use the burial book's labelled grave number to check the
site plan and keep the register’s sequence number separate. [P412 @2026-12-11]

Keep Yeysk’s old cemetery in the candidate list for a death after the new ground opened when a
relative’s burial is documented at the old ground. [S182] According to the supplied Novozhilova excerpt,
she suggests a burial near relatives there and reports seeing later dates on markers in the old
ground. [S180†] [S181]

Ask the Yeysk cemetery office to include the paper burial book even if another office describes
the registers as digitized. According to the supplied Novozhilova excerpt, staff consulted a
paper register kept in date order. [S180†] [S181] Use a dated family letter to narrow a death year
to a month or day where possible. If the book runs by application or burial date, start near the
known death date and read forward.

When the Yeysk register gives a grave number but the plan leaves its position open, use a
permitted local photograph of the target entry and the adjacent rows. Keep it outside shared or
synced folders. On newer family monuments, scan all dated names for deaths in the target window.
Match full names and dates to the adjacent entries, and inspect crosses for metal plates whose
numbers match the register. Use confirmed nearby graves to narrow the search. If the target’s
plate is missing or unreadable, require other plot evidence before assigning a grave.
According to the supplied Novozhilova excerpt, those matches narrowed the search to a cluster
of graves and left the target plot unresolved. [S180†] [S181]

For Rybinsk’s Southern Cemetery (*Южное кладбище*), ask the municipal Specialized Funeral Service
who holds the burial book for the relevant year. [P413 @2026-12-11] According to the supplied
Novozhilova excerpt, staff used the death date to find a burial number in the cemetery archive.
[P410† @2026-12-11] Request the entry using the death date and retain the returned number with its
field label.

If that book gives a burial number without a section, look for a dated cemetery plan and ask
staff where that sequence of numbers was used. The city has distinguished older and newer parts
of Southern Cemetery. [P414] According to the supplied Novozhilova excerpt, an on-site search of
the suggested sector missed the grave in one case. [P410†] Keep the sector provisional until a
plan or other plot evidence places the recorded burial there.

For a saved Moscow E-poisk result, retain the cemetery, full plot number and grave-type code
shown in the 2024 display according to the supplied Dzen excerpt. [S233†] [S234] Read **ГВЗ** as
*гробом в землю* (coffin burial in the ground). [S235] Record names under
**Надпись на надмогильном сооружении** as a transcription of the monument. [S234]
Use the cemetery register to confirm each interment.

**Privacy gate:** <!-- privacy-gate: request --> A Moscow burial-certificate request gives GBU Ritual the deceased’s identity and death certificate and the applicant’s identity and any required proof of kinship, which can name living relatives. Answer the privacy gate in `SKILL.md` before submitting and send only the required fields and documents.

For a cemetery served by Moscow’s GBU Ritual, check its requirements for an archival burial
certificate (*архивная справка о захоронении*). [P415 @2026-12-11] According to the supplied
Novozhilova excerpt, build the kinship proof link by link when the cemetery requires it.
[P410† @2026-12-11] Use civil-status documents that establish each required link, or a court
decision where accepted. Submit the archival burial certificate request once the gate is clear.
Keep the certificate’s section and burial registration number in separate fields. [P415 @2026-12-11]

Before treating a missing or unfindable marker as a wrong lead, ask the cemetery office about the
grave's type and status when contact is authorized. Is it a war grave? Was the stone removed, for
example as unstable? Record any reported grave status and the current section, row and number
beside the original locator. If the office reports an anonymous interment, ask for the recorded
field. A Berlin cemetery inquiry located a surviving war grave by section and row; in a separate anonymous-burial inquiry the discussion suggested asking for the field but recorded no answer [P19]. Log the locator the office actually provides.

**Privacy gate:** <!-- privacy-gate: request --> A German cemetery-register request shares the deceased’s name, known death or burial date and cemetery with the operator, along with the requester’s reply details and any required proof of eligibility. Answer the privacy gate and apply the Record requests rule in `SKILL.md` before sending.

For a missing German marker, check the cemetery operator’s disclosure rule and request the
burial entry if eligible. [S259 @2026-12-12] For cemeteries run by the Bremische Evangelische
Kirche, check § 3(5) of its *Friedhofsdatenverordnung* for the conditions for disclosure
of a burial and its location. [S262 @2026-12-12] For access to a civil-status register
within its retention period, check *Personenstandsgesetz* § 62(3). A credible legitimate
interest can suffice once 30 years have passed since the last relevant party died.
[S261 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: contact --> A German war-grave list inquiry shares the cemetery and grave locator, any proposed deceased person’s identifying details and the requester’s reply details with the cemetery administration or the authority that keeps the list. Answer the privacy gate in `SKILL.md` before sending.

For an unknown war grave in Germany, ask the cemetery administration who keeps the official
**Gräberliste** for the site and how to consult it. According to the CompGen excerpt,
Hoffschulte proposes making the lists available to researchers.
[P429† @2026-12-11] [P430 @2026-12-11] [P431 @2026-12-11]
Check the part of the list for unknown individual burials and the part for collective graves.
Keep the recorded location and any count of unidentified dead, with the occupant unresolved
where the list gives no identification. [P432 @2026-12-11]

For a war grave in Germany with a reported transfer, use the documentation section of the
Volksbund’s *Wenn Steine reden könnten …*, the handbook Junkers recommends. [P430] Look for an
**Umbettungsprotokoll** for the reported move. Use the form for a move within one cemetery or
the form for transfer to another cemetery to identify the records to check. Keep the dated
exhumation and reinterment and their grave locators separate. [P437]

**Privacy gate:** <!-- privacy-gate: contact --> A Volksbund research application sends the deceased’s known identity, service, loss and burial details, any supplied loss notice and the requester’s required identity, reply and relationship details to the Volksbund. Answer the privacy gate in `SKILL.md` before sending and keep optional membership and payment information local.

If the Volksbund online search gives no usable grave location, follow up with its **Antrag
Grabnachforschung**, the written grave-research application. [P430 @2026-12-11]
[P435 @2026-12-11] Use the known service, loss and burial fields the form asks for. Where the reply
locates a burial, keep the reply and the reference it gives with the original search result.
[P436 @2026-12-11]

For a civil burial permit in Spanish-language records, search the jurisdiction’s finding aids
under the locally used term. Try `pase de sepultación` for Chile or `licencia de enterramiento`
for Spain. Search alongside the civil death registration. Compare the permit’s death details against that entry. If the permit names
the intended cemetery, use that name to find its interment register and check whether burial went
ahead there.
[P282], [P283], [P284]

According to the supplied video excerpt, a missing niche marker in Spain can follow the expiry of
a concession and transfer of the remains to a communal ossuary. [P317† @2026-12-11]
Check the cemetery’s concession and exhumation records for nonrenewal and the recorded destination.
For example, the Orusco de Tajuña ordinance provides for transfer to the communal ossuary
(*osario general*) after nonrenewal. [P318 @2026-12-11] Retain the original niche and any documented
destination as separate locators. València’s concession register records interments, exhumations
and transfers by burial unit. [P319 @2026-12-11]

At Barcelona’s Poblenou Cemetery, use the Gispert pantheon entry for the monument locator
(Department 1, outer Island 1, pantheon 2). The operator describes the monument completed
in 1881 and the later transfer of Dorotea de Chopitea’s remains after her interment. If
the question is where someone now rests, check the interment and any later removal. [S310]

For an Almudena burial in Madrid, use the municipal description of the *legajos funerarios*
to identify the deceased-person files and burial books. The city describes a marginal note
about perpetual burial for the first two 1884 interments. Check the document that records
the concession or burial terms for the individual grave. [S311]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Madrid cemetery query sends the deceased’s name and any entered dates or locality to FamilySearch. Answer the privacy gate in `SKILL.md` before submitting those details.

Search FamilySearch’s *Spain, Madrid, Cemetery Records, 1884–2005*, collection `5000718`,
for a burial in that period. Verify the cemetery named by the entry before using it as
a lead to the Almudena files. [S312 @2026-12-20]

Custodians may produce only what is asked for by name. Request each record type separately:
interment register, plot purchase or deed, burial or grave-opening permit, transit permit,
funeral-home case file, and any sexton notes or folders. Log each as requested, produced or
reported absent. Where registers run in interment order, search a reinterred burial under its
removal date, not the death date. A plot owner, purchaser or payer is a relationship lead, not a
burial or proven kin. The [death-records class](https://www.youtube.com/watch?v=70ya-VPbkBc),
[cemetery-records class](https://www.youtube.com/watch?v=th8_R6cKTnw),
[funeral-home talk](https://www.youtube.com/watch?v=ybuFUjhcwok),
[sexton-notes episode](https://www.youtube.com/watch?v=7JQcEHgDwxs),
[plot-purchase distinction](https://www.youtube.com/watch?v=gG5ZL8ueNx4) and Mount Moriah
interviews ([2020](https://www.youtube.com/watch?v=WoBE9ZAMsg4),
[2024](https://www.youtube.com/watch?v=gLXeAlkY6j0)) motivate this. They are US examples, and
record survival and arrangement vary.

**Privacy gate:** <!-- privacy-gate: request --> A historical next-of-kin request shares the deceased person’s name, cemetery and any known plot with the cemetery office. Answer the privacy gate and apply the Record requests and Living people rules in `SKILL.md` before sending. Keep any living person’s details local.

According to the supplied Center for Jewish History excerpt, use the cemetery named by a
Find a Grave memorial as a locator when it leaves the next of kin unidentified. [S118†] For a
historical U.S. burial, give the cemetery office any known plot number and ask for the recorded
next-of-kin name and any stated relationship when its access rules allow release.
Check orders for interment or disposition paperwork as well as the cemetery roll. Keep the
recorded role and verify kinship separately if the paperwork names the person who arranged
the burial. [S119] [S120]

When two possible partners were buried separately, check the plot deed and any available
interment authorizations to identify who controlled burial in the family plot when the
decision was made. According to the supplied Leclerc excerpt, a family barred a partner from
burial in its plot. [S57†] Look for a documented restriction or refusal and check the
relationship in other records. Leave the reason for the separate burials open if the
records give none. [S58] [S59]

Identify the series and column headings before interpreting a cemetery index's name and
date. An entry in a lot sale register can name the purchaser and date of purchase, as in
Boston's Evergreen Cemetery records. Carry those fields to the interment record by lot or
grave number. Keep the purchase and interment as separate events. [P180], [P185]

For Friedens Cemetery, Elder suggests checking the cemetery’s own records for an uncertain
birth date, according to the supplied video excerpt. [P403† @2026-12-11] Use the matching
surname range under **Locations** on the cemetery’s website. [P409 @2026-12-11] The St. Louis
County Library also lists Friedens Cemetery records for 1854–1998 on rolls `SLCEM–8` through
`SLCEM–10`. [P408 @2026-12-11] Record whether the entry actually gives a birth date and keep it
attributed to that entry.

For Brooklyn's Green-Wood Cemetery, use MyHeritage's burial collection (1840–1937) to recover
the burial number, lot number and funeral director where shown. Use the burial number to
identify the entry and the lot number to locate the plot. Keep the undertaker as a separate
record lead. The cemetery's own online burial search may show the date of interment at the
current grave after a move. Check the register for the earlier interment before using that
date for the original burial. [P180 @2026-11-18], [P182 @2026-11-18],
[P183 @2026-11-18], [P184 @2026-11-18]

Address each request to the body that holds that record. In the United States the usual holders
are:

| Record | Usual holder or issuer | What it shows |
| --- | --- | --- |
| Church burial register | The church, parish or its archive | The burial service; the person may be buried elsewhere [P78] |
| Interment register; lot or plot-ownership books | The sexton or cemetery office; for a public cemetery, the town or county, or in some states, such as Utah, the state archives [P79, P80] | Burials, and separately who owned each plot |
| Burial, removal or transit permit | Issued under state law; in California, through a funeral establishment or the local vital-records office [P81] | Permission to bury, cremate or move the body |
| Funeral-home case file | The firm or its successor; some collections were given to libraries, archives or societies [P82] | Private business records, kept at the firm's discretion |

For a burial in Helsinki’s Swedish-Finnish parish from 1827 through 1842, browse the
National Archives’ digitized death and burial register [`I F:2`](https://www.finna.fi/Record/narc.VAKKA-121976.KA_VAKKA-1676771.KA).
[P548 @2026-12-11] Record the stated death date, age at death and marital status, including
widowhood where given. [P547 @2026-12-11] Keep any separately recorded burial date and leave
the cemetery and plot open unless the entry supplies them.

For a reported 1817 death in Hämeenlinna, check the city parish’s death and burial coverage
by record series. Kyläkoski reports a missing 1817 burial list. [S135 @2026-12-12]
The Genealogical Society’s parish inventory
lists the city’s later death-register microfilm from 1820 and also lists a Black Books
death transcript spanning 1811–1844. Check whether the transcript actually contains
1817 entries before treating its date range as coverage. If the year is missing from the
material inspected, record the gap and leave the death and burial open. [S136 @2026-12-12]

If a U.S. burial permit is missing from the cemetery’s records, check the county court’s records for
a permit series covering the place and period. According to Scott, permits are one target for
courthouse research. [P253† @2026-11-21] For Wicomico County, Maryland, route a 1900–1911 search to
the Maryland State Archives’ Circuit Court burial permit series T4244, paper unit T4244-1. [P254 @2026-11-21]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Allen County permit lookups send the deceased’s name and any death date entered to the Allen County Public Library’s Genealogy Center search or MyHeritage. Answer the privacy gate in `SKILL.md` before entering it.

Search the Allen County Public Library’s **Allen County, Indiana Burial Permits, 1994–2010** for
permits issued in that period. The Genealogy Center indexed permits supplied by the Fort Wayne–Allen
County Department of Health. [P362 @2026-12-11] Also check MyHeritage’s *Indiana, Allen County
Burial Permits* when accessible in the user’s account. [P343 @2026-12-11] [P361 @2026-12-11]
Keep the permit as evidence of authorization and use the interment entry to verify the burial.

Permit rules and record survival vary by state and period.

Date a burial petition and its ruling separately. Use the petition date as the latest possible
death date when its text reports that the death had already occurred and gives no exact date.
[P575] According to the supplied Nemenchin excerpt, a ruling can limit the position of a grave
and make permission conditional on the manner of death. [P573†] Copy the precise conditions with
the permission. Use a burial entry to establish where interment took place and separate evidence
to establish whether a condition was met. [P455] [P574]

**Privacy gate:** <!-- privacy-gate: contact --> A search request to the confirmed register holder can name the deceased. This may be a private cemetery operator, council, church, record office or Friends group. Clear the actual recipient and the identifying details needed for the search, such as the name, date of death and cemetery, under the privacy gate in `SKILL.md` before sending.

**Privacy gate:** <!-- privacy-gate: contact --> A former cemetery inquiry shares the historical site locator and the user's research interest with a local heritage group or a resident the user already knows. Use an authorized contact route and answer the privacy gate in `SKILL.md` before sending.

For a former Jewish cemetery at Borșa, Maramureș, look for the illustrated map in the
*Memorial Book of Borsha* and compare it with the accounts of the three cemeteries on
pages 49–50 [P208]. When contact is authorized, ask a local heritage group or a resident
the user already knows whether a cemetery used to stand at the mapped site.
Keep the site as a candidate when no complete marker is visible, as Horowitz reports
that an exposed fragment at Borșa turned out to be part of a tombstone with a legible
inscription [P205]. Record any inscription visible on an authorized surface inspection
and leave partly buried stones undisturbed.

At Hipson’s Brook in Pubnico, look for Jones Wharf in local records. D’Entremont’s account
attributes missing grave markers to reuse in the wharf and puts it roughly 300 metres south
of the burial ground. If a record locates the wharf, use the offset north as Estes suggests.
Compare the candidate area with the foot of the reported knoll and the 1896–97 railway
alignment. Keep the offset approximate and the grave locations open. [S51] [S52]

If local records leave the wharf unplaced, ask a Pubnico heritage group or a resident the
user already knows where Jones Wharf stood. Record any recollection with its source and treat
the location as a lead to check against dated records. [S51]

Compare any documented railway discovery point with the church and village in the 1900
photographs described by Estes. Keep her suggested later churchyard separate from the
pre-Expulsion burial ground in D’Entremont’s account. Leave the attribution of the remains
open until evidence connects the find to one of the grounds. [S51] [S52]

For Oak Hill Cemetery in Lebanon, Indiana, check the interment entry even if a marker gives
a name and dates. Lebanon Public Library lists records for 1872–2008 and identifies
1872–1883 as digitized under **Oak Hill Cemetery**. Use **View Records** for that span if
available and check the two Oak Hill rolls under **Miscellaneous** in the Heritage Center’s
microform inventory. Verify the actual year and entry before crediting a register detail.
[S289 @2026-12-20] [S290 @2026-12-20]

For a death before 1882 associated with Oak Hill, prioritize the interment record and check
for earlier local death evidence for the year and place. Indiana’s archives date the local
death-recording requirement to 1882 and suggest checking newspapers and religious records
for earlier deaths. [S291]

Indiana Department of Health state death records begin in 1900. For a death before 1900,
check the local health department in the county where the death occurred. For deaths from
1900 through 1917, identify the city or county of death to locate the state record. State birth
records begin in October 1907. [S314 @2026-12-20]

In England and Wales, the registers of a council-run cemetery are held by the council's
bereavement service, often called Cemeteries and Crematoria ('Cems and Crems') or Bereavement
Services; find it by searching either name with the town [P105 @2026-11-14],
[P125 @2026-11-14]. A privately owned cemetery keeps its own records [P105 @2026-11-14]. Older
registers may have been deposited in the local archive instead: Sheffield Archives hold the
city's civil cemetery registers from 1836 to the late 20th century [P128 @2026-11-14], and
Gloucestershire Archives list the cemetery records they hold [P126 @2026-11-14]. Search a
published register first where one exists, such as Birmingham's, digitised to 2014
[P125 @2026-11-14].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Birmingham collection lookup sends the deceased’s name and any additional entered terms to MyHeritage. Before directing the researcher to submit those details, answer the [privacy gate](../SKILL.md#privacy-gate) in your reply or cite a valid earlier gate record. If any answer is unknown, keep the data local.

For Birmingham, have the researcher search MyHeritage’s *England, Birmingham Burials*,
collection `20169`, manually in their own account if available. Its catalogue describes
burials and cremations from 1874. Have the researcher keep those events separate. Use the
council route above independently to check the cemetery and date coverage. [S303 @2026-12-20]

If no published register covers the relevant cemetery and period, confirm which cemetery,
archive or council holds the relevant register. After clearing the inquiry, request a search from
the confirmed register holder. Where the council still holds the register, ask its bereavement
service for the grave number and section and send the cleared name, date of death and cemetery
when required, as Leeds asks [P105 @2026-11-14], [P123 @2026-11-14]. Many councils charge for a search: on 2026-11-14 Leeds charged £47, with no
charge when no location is found, and Wirral £64 [P123 @2026-11-14], [P124 @2026-11-14]. Leeds
has no computerised records before June 1987, and many of its records are not indexed
[P123 @2026-11-14], so a failed council search means not found, not no burial.

Read what the cemetery register itself records before you order a death certificate. Registers
vary by cemetery and period, and some early ones hold less than later ones [P109], [P126]. Most
of those Gloucestershire Archives describe give the name, age, occupation, burial date, minister
and grave number, and some the date and place of death [P126]. York Cemetery's give the grave
type, dates of death and burial, residence, cause of death, the person who arranged the burial and
the officiating minister [P108], [P129]. Its
'informant' column names that relative, executor or undertaker, not the informant of the civil
registration [P129]. Record which fields the register has. It is a burial record, not the civil
death registration: where it lacks a field you need or its date conflicts, the certificate is
still the record to get [P108], [P109].

Read the section and the grave type too, not only the location. Under the Burial Acts, part of a
new public cemetery was consecrated for Church of England burials and part left unconsecrated for
other denominations; Leeds's municipal cemetery opened in 1845 with the two sections [P106],
[P130]. An Ulster-born man buried in the consecrated part had a first child baptised Catholic [P106]. Record the section and officiating minister as clues [P109], [P129], then compare baptism and chapel records, as in [english-nonregister-record-recovery § 5](english-nonregister-record-recovery.md#5-a-label-that-says-only-dissenter-or-nonconformist).

Do not doubt an identification because a suicide lies in consecrated ground. In England and Wales
the Burial of Suicides Act 1823 already allowed a person found felo de se to be buried in the
churchyard, but only between 9 p.m. and midnight and without a Christian service [P106], [P135].
The Interments (felo de se) Act 1882 repealed it and allowed the burial in any way the Burial
Laws Amendment Act 1880 permits, while stating that it did not authorise the rites of Christian
burial [P134]. Both Acts concern only a coroner's verdict of felo de se, so find the inquest
verdict before reading anything into the burial's place, hour or service [P134], [P135].

A private grave was bought, the purchase confirmed by a certificate or 'grave paper', and the headstone
was a separate fee, so an unmarked plot can still be a family's private grave: find it by its
grave number on the cemetery plan instead of calling it a pauper's grave [P106], [P132]. A
private grave usually held one family, though servants were sometimes buried in it too [P131]. A
common or public grave belonged to the cemetery and held unrelated people who died within a few
days of one another; the cheapest, the lock-up grave, stayed open under a locked wooden cover
between burials [P106], [P129], [P131]. Do not treat people sharing a common-grave number as kin,
or everyone named on one stone: an inscription grave, in Leeds the 'guinea grave', was a common
grave whose shared headstone gives each unrelated occupant's name, age and date of death [P106],
[P131], [P132]. Check the grave type in the register before you infer a family from a grave or a
stone.

Check the full plot reference in the register when someone appears on a family memorial
or is omitted from the stone at the recorded grave. According to the supplied RootsTech
excerpt, a child was named on a family stone and buried elsewhere under a marker that
omitted the child’s name. [S121†] In Manchester City Council records, read the burial-ground
designation, section and grave number together. A section and number can recur in different
grounds. Use the register image to check each interment and the grave class. [S126] [S127]

'Pauper's grave' was not an official term. It describes a burial at public expense, paid by the
parish before 1834 and by the Board of Guardians after, in an unmarked common grave [P106],
[P132], [P133]. For a death in a workhouse, also look in its registers: the master kept a
register of deaths, and the creed and admission and discharge registers record deaths too
[P133]. Find the poor law union from the jurisdiction table in
[english-nonregister-record-recovery § 1](english-nonregister-record-recovery.md#1-build-the-dated-jurisdiction-table-before-choosing-a-series).

**Privacy gate:** <!-- privacy-gate: contact --> A Wood County burial inquiry shares the deceased’s name and any known death date or infirmary connection, as well as the requester’s reply details, with the Wood County Museum curator. Answer the privacy gate in `SKILL.md` before sending.

For a possible county-funded burial in Wood County, Ohio, check the Wood County Museum’s
Paupers’ Cemetery list. [S276 @2026-12-12] If the burial is still open, ask the museum
curator for a referral to local records or a research partner. [S277 @2026-12-12]
According to the supplied Elder excerpt, the researcher made a separate inquiry through
the local museum about this burial possibility. [S275† @2026-12-12]

**Privacy gate:** <!-- privacy-gate: contact --> A churchyard plan request shares the site and the requester’s research interest with the church or county record office. Give the period or section if needed to identify the plan. Apply the privacy gate in `SKILL.md` for each recipient and the details to be sent before asking.

A churchyard burial is recorded in the parish register, which rarely says where in the ground the
grave lies [P104], [P127]. Ask at the church and the county record office for a plan of the
churchyard; at the record office, search the parish's deposited records, including its
miscellaneous records [P104], [P127]. Then look for a survey or map by the family history
society, a Friends group or the record office's volunteers; a society's may need membership
[P104], [P127].

**Privacy gate:** <!-- privacy-gate: contact --> A grave-location request to a Friends group shares the requester’s research interest and can give the cemetery, section, grave number and, if needed, the deceased’s name. Apply the privacy gate in `SKILL.md` before contacting the group, including when a council supplied the grave number.

With a grave number, find the plan before a visit: on the cemetery's own website, the council's
cemetery pages, which may sell plot maps, a Friends group's site, a local heritage group or the
family history society [P105]. Some Friends groups map each plot with its occupants and a
thumbnail of any recorded headstone, partly for members only [P105], [P136]. When the plan does
not settle where the grave lies, ask a Friends group to help find it; some do so on the ground,
sometimes for a donation [P105], [P107]. A plan drawn by volunteers from the visible stones,
without an official plot list, can leave out unmarked graves, and an original plan may be
incomplete, so a name missing from a plan is not a negative [P104].

If the grave reference is known but a plan is unavailable, compare it with the plot
numbers on nearby marker bases within the same burial ground and section. According to
the supplied RootsTech excerpt, neighbouring marker numbers narrowed the search area.
[S121†] Use an observed sequence along the row as a locator aid. Wigan Council’s guide
describes this use of numbers on memorial bases. [S123]

If that sequence leads to blank turf, keep an unmarked grave and a buried marker
possible. According to the supplied RootsTech excerpt, a search by nearby numbers led
to a stone hidden beneath grass. [S121†] Leave the turf in place and use the register or
an earlier survey to check the location. [S124]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Gisburn burial query sends the deceased’s surname to the Gisburn Village History site. Answer the privacy gate in `SKILL.md` before submitting it.

At St. Mary the Virgin in Gisburn, use the surveyed sections on the **Plan of Memorials &
Mounds** to locate the described markers. Include section 3, which records memorials on the
north and east boundary walls. Use a wall position as the marker’s locator and keep the burial
plot open. [P558 @2026-12-11] [P559 @2026-12-11] After a marker miss,
search the Gisburn burial database by surname. Its stated span is 1558–2013 and it combines
parish records and monuments. Check what supports the individual entry before assigning a plot.
[P564 @2026-12-11]

When a Find a Grave burial entry has no marker photograph and the plot is known, check
the plot on an authorized visit. According to Nicole Elder Dyer’s account, a broken and
partly buried marker survived with no legible text even though the online entry lacked a
photo. [P537†] [P538] Record the marker’s condition and the inscription’s legibility in
separate fields. [P539] Leave any partly buried marker in place and use the register or
an earlier reading for details the exposed surface cannot supply.

For a Church of England churchyard, the Church Heritage Record shows where each churchyard is, not
its graves [P104 @2026-11-14], [P137 @2026-11-14]. Plot-level plans and memorial photographs come
from the National Burial Grounds Survey, which covers Church of England churchyards diocese by
diocese and needs each parish's consent; in July 2024 the General Synod agreed that parishes
should be told not to sign up [P137 @2026-11-14], [P138 @2026-11-14]. Check the diocese's status
on the survey's map. Record a churchyard it has not reached as `not surveyed`, not as evidence
that the grave is absent.

A burial register or burial-certificate file can confirm a burial without giving any grave
location. Record the plot as `not recorded in this series` instead of expecting the register to
supply it. In a Moscow researcher’s account, the 1917 burial certificates in fond 1457 omitted the plot and closely paralleled the death register in fond 2372 [P15]. Compare the two series and record any dependence before counting confirmations.

When no funeral home or cemetery is named, or the named office or firm has closed, trace who now
holds the records and list the possible custodians for the period before concluding that no record
exists or that it is lost. Use that year's city directory
business and church listings, or an old telephone directory, and census records for the death
place. Widen to nearby towns or the county where a small place had one firm. Log each funeral
home, cemetery and church with the directory title and year. When contact is authorized, ask
surviving local funeral homes about closed firms and small family burial grounds. A listing names
a possible holder; it does not show that the firm handled this burial or that its records survive.
The [death-records class](https://www.youtube.com/watch?v=70ya-VPbkBc),
[burial-place talk](https://www.youtube.com/watch?v=Cfdt0Fd0opI),
[date-of-death video](https://www.youtube.com/watch?v=bc92E8Oq4zU) and
[funeral-home tip](https://www.youtube.com/watch?v=twrGXgz08S0) motivate this step.

If an inspected death certificate names an undertaker or funeral home, preserve its literal
name, address and date as a separate record-recovery route. Use a period city directory's
business or address entries to clarify a difficult name. For a closed firm, look for evidence
of a successor business or a funeral-record collection deposited at a historical society or
library. Another firm at the same address is a lead, not proof of business succession or
record transfer. Confirm the relevant dated holdings and access with the actual prospective
holder before treating the records as available; keep the certificate, directory entry and
custody evidence separately cited. Prepare a bounded request for the person's funeral or
burial record, retaining requested, unavailable and received states. Use the same contact
authorization rule above. The demonstration establishes no present holder, guaranteed survival
or entitlement to the records. [P22]

If no marker survives, look for the funeral home’s ledger. Keep a stated burial date separately
from any charges, and distinguish the party billed from the payer. [P364] According to the
supplied Price Genealogy excerpt, the author suggests considering inability to pay when the
county covered a burial. [P363†] [P365] Leave a claim of family estrangement unresolved when
payment is the only evidence for it.

Inspect the undertaker’s certification on every page and face of a death certificate. In a New York City example the person who hired the undertaker was identified as the deceased’s sister [P60]. Transcribe the name and role as written. For ‘M. [Surname], the sister of deceased’, test both a sister with that initial and one whose husband used it. Check the certificate’s burial-place field against the named cemetery’s interment entry, including when the cemetery lies in another state.

A funeral guest register or memorial book, usually kept by the family and handed down, lists
people who came to pay their respects. Use each name as a lead to relatives, associates and
neighbours, including relatives by marriage, some from marriages that had ended [P120], [P147],
[P148]. A signer with a family surname whom you cannot place is a candidate relative to research;
one you cannot connect is a candidate friend or associate, not evidence of kinship [P147].
Signatures can be hard to read, and people often arrived together, so read a difficult name
against the names beside it [P120]. For a recent funeral the signers are living people: keep
their names in the private research log.

Where the actual source offers it, inspect the matched plot's roster before a bounded
neighboring-plot search. Retain each burial/plot identifier and the actual distance or selected
area separately from coordinates. Use co-burial/proximity to nominate associates and retrieve
their burial records before proposing a relationship. The [co-plot search description](https://lostrussianfamily.wordpress.com/2025/10/25/free-database-offers-more-than-5-million-indexed-burial-records-for-moscow/)
supplies no fixed search radius or current provider/plot-accuracy guarantee.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Mount Si index search sends the deceased’s name and any entered dates to Washington’s Digital Archives. Answer the privacy gate in `SKILL.md` before submitting those details.

For Mount Si Memorial Cemetery in North Bend, search the Washington State Archives index,
title `1680`. Keep any birthplace and family names as readings from the visible-marker
survey. Use the cemetery’s interment record to test who actually shares the plot.
[S268 @2026-12-12] According to the supplied Garber excerpt, records of interments
in the same plot supplied relationship clues. [S267† @2026-12-12]

If a memorial's family link appears to come from neighbouring markers or a shared surname
in one lot, check the actual grave sequence and adjacent inscriptions on an authorized
visit or in a dated set of site photos. Keep the observed layout as a locator for the
relationship search. Confirm kinship from the records for the people named. [P160]

For a Swedish churchyard with farm allotments, compare the marker’s position and inscription
with the farm name or number on the dated plan. Lundby’s museum survey places the rectory
allotment immediately east of the church on the 1858 plan. [S292] On Övergran’s 1722 plan
(`B89-1:1`), Segersta is lot 22 south of the church. Keep an individual match provisional
until the marker, register or other evidence connects it to the allotment. [S293]

Keep the earlier farm identifier and any current plot number with the date and source of
each plan. At Övergran, Björklund found later markers consistent with the Segersta allotment.
She also found later graves in the northwest corner that the 1722 plan set aside for the
poor. Verify continuity for the particular location before connecting the identifiers. [S293]

Follow the farm named on the plan into the parish’s household examination book for the
relevant years. Record the volume and entry that places the person there as a resident. At
Vi, Björklund found residents in the household book while the recorded tenant’s actual
residence remained uncertain. Keep a person’s residence unresolved until the relevant
[parish record](scandinavian-parish-record-recovery.md) supports it. [S293]

Where paths and hedges divide a Walsrode-area cemetery, use those boundaries to locate the
candidate family plot. Walsrode’s cemetery guide describes hedge-separated plots with space for
several graves. [S11] Check the earliest dated stones within the plot for leads to the first
generation that lived locally, as in Falck’s survey. Confirm that generation in local records. [S10]

At Tarnów, include small or moss-covered markers immediately beside the identified stone.
According to the supplied Oren excerpt, a modest neighbouring marker supplied a relative’s
inscription. [P468†] If growth conceals the lettering, use the committee’s 2017–2019
survey to look for an earlier reading at that position. Use adjacency as a lead and check
the stated relationship. [P470]

Some online burial databases, including ones run alongside grave-care businesses, publish
burial cards with monument photographs and, for some entries, coordinates. [P32] Where one holds
a card for a known deceased relative, use its photograph and coordinates to find older
neighbouring monuments and cards on the same plot, as locators only. Coverage is limited to what
that site has recorded, and proximity is not kinship. Keep only a crop of the relevant monument,
because such photographs can show living mourners.

If a plot-owner card points to the named owner's other cards or lots, follow those
locators even when they fall outside the neighboring area; keep owners and referenced
lots separate from actual interments. [P29]

In immigrant-city Jewish cemeteries, such as those around New York, many plots belonged to
landsmanshaftn (hometown societies), as well as to synagogues, unions, family circles and
fraternal orders. [P51, P52] A society or section name in an interment record, such as
'First [Town]er … Society', points to a hometown. Not every member came from the named town, and
neighbouring graves in a society plot may belong to unrelated members. A married woman buried in
her husband's society plot gets his town, not necessarily her birthplace. The YIVO Archives at the
Center for Jewish History hold records of many landsmanshaftn, some with plot maps, and the
finding aid is arranged by ancestral town. [P50, P51, P52] In New York and New Jersey cemeteries,
a society plot usually has a gate or arch naming the society, often with its officers: record that
inscription as its own locator, with its photograph, beside the plot reference. Gate names can be
eroded, and a plot can pass from one society to another, so confirm it in the cemetery's records.
[P83] For congregation and society records as
origin evidence, see [immigrant-congregation-origin-records.md](immigrant-congregation-origin-records.md).

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The burial society lookup sends the published society name to the Jewish Genealogical Society of New York. Keep the researcher’s and relatives’ names and other personal details local. Answer the privacy gate in `SKILL.md` before submitting.

When a New York-area landsmanshaft is known and the cemetery is unresolved, use the society
name to find candidate plots. According to the supplied Soyer excerpt, hometown societies bought
enclosed lots in New York-area Jewish cemeteries. [S141† @2026-12-12] Enter the published society
name in the **Society** field of the [JGSNY Burial Society Database](https://jgsny.org/searchable-databases/burial-society-databases/burialsoc-joodb).
Open each matching cemetery result and keep any plot locator the entry supplies.
[S142 @2026-12-12] Check the interment before assigning the deceased to a society plot.

Treat the cemetery named on a volunteer memorial as that memorial's statement, not an observed
burial. A profile may be created speculatively to request a photo lookup, or by a relative before
burial arrangements are made, naming the intended cemetery. Record the creator and creation date
where the page shows them, and any photograph or cited source. Without these, carry the cemetery
as `cemetery claimed, unsupported` until an interment entry or equivalent burial evidence
confirms it; a grave photograph or dated society transcription corroborates the marker's location
and inscription, not the interment. The
[birth-and-death sources talk](https://www.youtube.com/watch?v=gG5ZL8ueNx4), its
[later version](https://www.youtube.com/watch?v=YW9oCpm5id4) and the
[Find a Grave discussion](https://www.youtube.com/watch?v=M6NwvqpYK58) motivate this. They give no
rate for speculative memorials and do not show how any site displays creation history.

**Privacy gate:** <!-- privacy-gate: contact --> Messaging a memorial's contributor about a
photograph reaches a living stranger and discloses the user's research interest; answer the privacy
gate in `SKILL.md` first.

Read a Find a Grave memorial against the site's own rules, which describe what contributors are
asked to do, not what was checked. Contributors are asked to add only verified burial places, not
presumed ones, and a memorial with the burial details unknown is warranted only in rare cases.
[P84, P85] Memorials for living people are not acceptable, and one is removed when the person or
a family member asks; a person may create a pre-need memorial for themselves once a pre-need
headstone is in place. [P84] A cenotaph, a memorial for someone buried elsewhere, is marked by a
setting among the grave-marker options, and family links belong on the memorial of the actual
burial. [P86] Members enter the family links themselves [P87]: record them
as the contributor's claim. Corrections go through Suggest Edits; the manager may decline one, and
an edit left unanswered for 21 days passes to Find a Grave's own queue. [P88] For a photograph,
the help pages direct you to the contributor for permission [P89]. The contributor is the contact
for permission and provenance, not proof of who owns the copyright: an uploaded studio portrait
may belong to someone else.

On a Find a Grave memorial marked **Burial Details Unknown**, keep any death date and
locality as memorial leads and leave the cemetery open. [P540 @2026-12-11] According to
Dyer’s account, a memorial with that label gave a death locality while the death and
burial details remained uncertain. [P537† @2026-12-11] [P538 @2026-12-11]

Follow family links as leads to other memorials, including ones in a different locality.
For each link, log the source that supports the claimed relationship, or mark the claim
unsourced. If a public tree repeats the claim for the same deceased person, open the tree's
attached evidence and trace which source each copy cites. A tree and a memorial that point
to one another leave the relationship unsupported. [P160]

According to the supplied Genealogy TV excerpt, read the notes under **Flowers** for
stated relationships or shared research interests. [P438† @2026-12-11] Keep an explicit note
as its author’s claim. The act of leaving a flower supplies no relationship evidence.
[P443 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: contact --> A message about a flower note gives Find a Grave and the note’s author the user’s profile and research interest, the memorial identifier and the text the user sends. Answer the privacy gate in `SKILL.md` and use an authorized route under Living people before sending.

If a note gives a specific burial or relationship lead and the user wants to follow up,
use **Send Message** on the note author’s Find a Grave profile when available. Ask for the
source behind the lead and keep any reply as an attributed account. [P444 @2026-12-11]

Find a Grave asks if the creator is a close relative for deaths within the past year.
For a memorial created by someone outside its transfer guidelines, it limits what others
see for the first three months. [P165 @2026-11-18] Keep original creator and current manager
separate. When the original creator is missing, log authorship as unknown and report those
unknowns if counting family and non-family creators. Check the informant's firsthand knowledge
for each fact before relying on it, even if the site shows a family relationship.
[P160 @2026-11-18]

Reopen a limited Find a Grave memorial once three months have passed from the death date.
This limited view applies to non-famous memorials added after January 11, 2022, by a
member outside the site’s transfer guidelines. Leave fields hidden by the view unassessed
until then. [P372 @2026-12-11] [P165 @2026-12-11]

According to a supplied transcript excerpt, the interview describes finding linked memorials
across localities and Daniel Loftus suggests requesting a photo when the marker cannot be
visited in person. [P164†]

**Privacy gate:** <!-- privacy-gate: contact --> A marker photo request shares the deceased's memorial, plot details and any note with Find a Grave and its photo volunteers, and appears with the cemetery's requests. Leave e-mail sharing off and answer the privacy gate in `SKILL.md` before sending.

Use **Request Photo** on the memorial when an on-site photo is needed. Supply the confirmed
plot reference and specify the face or detail needed, including why a new image is needed
if one already exists. Request the surviving marker without presuming it is a headstone.
[P166 @2026-11-18]

According to the supplied Genealogy Gems excerpt, send the volunteer request from the app.
[S111† @2026-12-12] [S112 @2026-12-12] With the marker-photo gate cleared, send the request
from the verified memorial with **More > Request Photo** on iOS [S116 @2026-12-12] or with
**Request** in the three-dot menu on Android. [S117 @2026-12-12]

According to the supplied Genealogy TV excerpt, use the account’s request list to follow up
after asking for a photo. [P438† @2026-12-11] In **Photo Requests**, open **My Requests** for
requests you sent. If fulfilled, open the memorial and check that the new photo shows the
requested marker or view. Use **Requests I Claimed** for requests you took on yourself.
[P445 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: link --> Putting memorials into a Virtual Cemetery sends the memorial IDs and the user’s list name to Find a Grave. Grouping can reveal the user’s family connections or visit plans if made public. Check visibility and answer the privacy gate in `SKILL.md` before saving.

If the user wants a grave-visit list across physical cemeteries, save the memorials to a Virtual
Cemetery with **Save to**. Choose **Private** and reopen the list from the user’s profile before
the visit. [P262 @2026-11-22] [P261 @2026-11-22] [P258 @2026-11-22] According to the supplied Morton tutorial excerpt, the
Save to menu offers the Virtual Cemetery option. [P264† @2026-11-22]

Before an authorized visit where the user wants to help, open the cemetery's **Photo Requests**
list. Use the requested memorial's supplied grave location and any cemetery plan to locate
the marker. Check the inscription and plot against the request before taking the picture.
[P167 @2026-11-18]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A location filter for photo requests sends Find a Grave the user’s device location or the area entered for a planned visit. Answer the privacy gate in `SKILL.md` before sharing either.

According to the supplied Genealogy TV excerpt, look for open requests near the place you
can visit. [P438† @2026-12-11] In **Photo Requests**, use **Other Location** for the planned
area or **Current Location** after clearing device location sharing. Open a request with
a usable locator. **Fulfill** is available directly from the memorial or the cemetery’s
request list, so claim only when taking responsibility before the visit. [P263 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: export --> A downloaded request list brings the requested memorials and any requester details in the file from Find a Grave onto the user’s device. Answer the privacy gate in `SKILL.md` before downloading and keep the list local.

According to the supplied Genealogy TV excerpt, take a local copy of the photo request list
on a visit covering several graves. [P438† @2026-12-11] Select **Download List** after
filtering to the intended visit area. Use it to plan the visit and check each request on
the site before fulfilling it. [P263 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Claiming a photo request sends the user’s account and chosen memorial request to Find a Grave. Check who can see the volunteer’s claim and answer the privacy gate in `SKILL.md` before confirming it.

If the user can visit the grave and wants to take responsibility for the photo request, select and
confirm Claim only after checking that the request has a usable locator. Reopen it through
**Requests I Claimed** before the visit.
[P258 @2026-11-22], [P263 @2026-11-22]

**Privacy gate:** <!-- privacy-gate: upload --> Sending a grave photo gives Find a Grave and memorial viewers the deceased's inscription and any included coordinates, which can disclose the photographer's location at capture. Crop bystanders and keep incidental living-person details local. Answer the privacy gate in `SKILL.md` before sharing.

Upload the marker photo through **Fulfill** only for the verified memorial with the photo
request. [P167 @2026-11-18]

**Privacy gate:** <!-- privacy-gate: upload --> A cemetery entrance upload sends the image, caption and any embedded location to Find a Grave for public display. Keep visible people and vehicle identifiers out of the image and answer the privacy gate in `SKILL.md` before sharing.

According to the supplied Genealogy TV excerpt, caption a photograph of the cemetery’s entrance
so the subject is clear. [P438† @2026-12-11] For a cleared entrance photo, use **Add Cemetery Photos**
on the cemetery page and keep it with the other images of the grounds. [P452 @2026-12-11]

Upload a geotagged marker photo only when the user has authorized sharing the location.
With Location Services on, Find a Grave's Android app uploads the coordinates with the
photo through **Add Photo**. Capture the location at the marker. [P168 @2026-11-18]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Device-assisted navigation gives the Find a Grave app the visitor's current location and the marker location. Answer the privacy gate in `SKILL.md` before using device location.

For device-assisted navigation, use **Map It** on a memorial with GPS in the iOS app.
Keep the grave's mapped point as the marker locator. [P169 @2026-11-18]

**Privacy gate:** <!-- privacy-gate: publish --> A memorial correction sends the deceased's corrected fields and supporting details to Find a Grave and, for a suggestion, the manager. Accepted changes are visible on the memorial. Keep living people's details local and answer the privacy gate in `SKILL.md` before submitting.

Submit a documented memorial correction through **Edit** if the user's account currently
manages the memorial or **Suggest Edits** if someone else manages it. Keep the inscription
as carved in the packet when the memorial field is corrected.
[P160 @2026-11-18], [P170 @2026-11-18]

**Privacy gate:** <!-- privacy-gate: link --> A family link sends the memorial IDs and relationship to Find a Grave and can disclose family connections to memorial viewers. Answer the privacy gate in `SKILL.md` before linking.

Enter the verified relative's Memorial ID in the corresponding **Family Members** field
when editing or suggesting a link. Check the target memorial and relationship first.
[P171 @2026-11-18]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A management claim gives Find a Grave the user's account, the deceased relative's memorial and their relationship. Management may be visible to viewers and the site's relationship setting controls its display. Answer the privacy gate in `SKILL.md` before submitting.

Use **Manage** on a recently deceased close relative's memorial within a year of death
if the user wants to manage it and qualifies under the site's transfer guidelines. Enter
the relationship through the prompt and keep its display private. Once the account manages
the memorial, use the correction step above.
[P165 @2026-11-18], [P170 @2026-11-18]

On BillionGraves, the app attaches GPS to photographs taken with it, volunteers transcribe the
stones, and records not uploaded through the app have no GPS. [P90, P91]

According to the supplied Genealogy Gems excerpt, use a mapped marker to look for neighboring
family graves. [S111† @2026-12-12] [S112 @2026-12-12] With BillionGraves Plus access, read
**Nearby Graves** on the marker’s record page for other photographed stones and their
distances. Use those entries as candidates and verify each relationship separately.
[S113 @2026-12-12]

**Output:** `cemetery | address | section | plot | GPS as supplied | map URL | office/register
locator | access or contact status | next action`.

**Check:** A map point helps retrieval. It does not establish that a same-named online memorial
belongs to the target, or that an adjacent burial is a relative.

## 5. Keep a discrepancy open and choose the next record

Compare the inscription, online transcription and available cemetery record. If a death date
differs from a civil or Social Security entry, preserve both values with their sources. The
gravestone webinar specifically recommends recording the discrepancy, because errors can occur
in either the stone or a government database. [P1]

When a later marker gives a conflicting death date, compare the civil death certificate
with the death-date field of the church burial register. Record the burial-date field
separately. [S294] Keep the date as carved. Before giving agreement extra weight, check who
supplied the date in each record, when they reported it and whether one account drew from
the other. Carry the conflicts and dependencies into [evidence proof](evidence-proof-judgment.md).
[S295]

If a restored inscription gives a death year that differs from the civil entry, check an
earlier photograph or transcription for a possible recutting error. CompGen’s Melaten
example pairs an inscribed 1837 with a civil death entry from 1857. Keep both readings
and treat an error during restoration as a hypothesis until an earlier reading supports it.
[S157] [S158]

For an 1864 Danish military burial at Minden, check the military church book even if the
Danish casualty list gives a death date. In Archion, browse Minden military volume 226030
for burials in 1844–1867. [S99 @2026-12-12] [S100 @2026-12-12]

Use the register columns to test which event an unlabelled date on the stone represents.
In CompGen’s Minden comparison, image 322 gives 13 May 1864 as the death date and identifies
the stone’s 16 May as the burial date. Keep the 1 September 1886 annotation under its own date.
[S99]

When checking a U.S. census-based list of children, look at the family’s cemetery markers
for infants missing from the census rosters. Use a marker naming a child as a lead and
verify the parental link before adding the child to the family. [P541]

For a suspect birth year, compare the stone with the index to see where the discrepancy starts.
[P492] Test a two-digit reversal as a search lead, as Paczkowski suggests. [P491] Keep the year
as carved and the proposed year separately. If a candidate marriage is known, use the marriage
entry to check the identity and narrow the search for a birth or baptism record.

If a couple’s marker gives another name on its side, compare the cemetery burial card
with the relevant marriage record to test whether the name belongs to a later spouse
or a child. According to the supplied Garber excerpt, the marriage evidence identified
a later spouse in her case. [S267†] Leave burial open when the name alone is all you
have. A Central Conference of American Rabbis responsum permits naming a wife on
both husbands’ stones even when she plans burial with one. [S269]

If the inscription names a spouse by initials, test the initials against the given names
in the marriage records for each candidate spouse, including any remarriage. Keep the
initials as carved and leave the spouse unresolved if more than one candidate fits.
[S281] [S282]

**Privacy gate:** <!-- privacy-gate: contact --> A family marker correction request shares the deceased service member’s grave locator and evidence of religious identity, and the signing relative’s name and relationship, with Operation Benjamin and ABMC. Answer the privacy gate in `SKILL.md` before sharing either the inquiry or supporting documents.

For a U.S. World War II grave under a Latin cross at an ABMC cemetery, record the marker and grave
locator, then check independent military and family records for evidence of Jewish identity.
According to the Just Genealogy excerpt, a family request and Operation Benjamin’s research led
to replacement markers. [P303† @2026-11-23] If the records support a correction, have a family member
work with Operation Benjamin and sign the request for ABMC to review.
[P304 @2026-11-23], [P305 @2026-11-23]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> An obituary phrase sent to Google can disclose details of the deceased and anyone named in the text. Use a short phrase free of living people's details and answer the privacy gate in `SKILL.md` before sending.

Search Google for a distinctive phrase from an uncited memorial biography, in quotation marks,
to trace it to an obituary. Open the funeral home's notice or the digitized newspaper and
cite that version for the death and any stated next-of-kin details. Keep names of living
survivors local and distinguish announced burial plans from an interment record.
[P160 @2026-11-18], [P162 @2026-11-18]

When a Find a Grave memorial repeats facts or a portrait from an obituary, death announcement
or news report, cite the notice for what it supplies and count each copied detail once.
Keep any discrepancies between the notice and memorial visible and check untraced memorial
details separately. [P507] [P508]

When two Find a Grave memorials place the same candidate in different cemeteries, keep both cemetery
claims and check each interment register for a dated burial or removal. Test a cenotaph at either or
both sites. A photographed stone can still be commemorative. [P257] According to Scott, one of two
competing memorials had a stone photograph and the other had a portrait, leaving the burial
unresolved. [P255†]

Check a monument’s position against the recorded grave even if both are in the same cemetery.
According to the supplied Kyläkoski excerpt, Matthias Calonius’s monument stands at a separate
spot in the cemetery. [S133†] Toropainen places the monument near the grave at St. Catherine’s
Cemetery in Turku. [S134]

Keep an earlier inscription transcript or research letter with its author/date, exact
reported reading and any available image reference. Record a later inspection separately
as not located, not inspected, unreadable or partly read, according to what happened.
A 1966 researcher transcribed a double marker at McGee Cemetery and noted faint lettering; a later visitor could not locate it [P37]. Keep both observations and leave the reason for the failed search open.

When readings of the same inscription disagree, compare the stone’s reported condition at each
reading. Give an earlier firsthand reading more weight for characters that were legible then and
are now damaged. Keep any letters the earlier reader marked doubtful unresolved. [P146]
According to the supplied Family Locket excerpt, Elder gave an earlier letter more weight
because its writer had already noted the stone crumbling. [S145†] [S146]

For a possible unmarked Quaker burial, compare the meeting’s burial ground with any
documented burial ground near the home. [S278] Check the monthly meeting minutes for
disownment and a later decision on reinstatement. [S279] Check the burial rules for
the ground and date and look for permission to bury a nonmember where the rules allowed it.
Keep the meeting ground in play when disownment is the only evidence against it. [S280]

According to the supplied Novozhilova excerpt, a search confined to an Orthodox churchyard
can miss a burial outside it. [P453†] Where the record identifies a person of another faith
in a rural Russian Empire parish, check nearby separate burial grounds. Nechaev’s 1893
pastoral handbook cites an 1890 order excluding such burials from rural church enclosures
and describes separate grounds near Orthodox cemeteries. [P454] Check the rule that applied
at the place and date. An 1884 history of the St. Petersburg diocese records permission
in 1819 to bury people who died by suicide in the ordinary cemetery without church rites.
[P455] A missing grave alone leaves both burial location and cause of death unresolved.

For an Orthodox burial in the early twentieth-century Vilna diocese, include a Catholic cemetery
section when a period record identifies it as set aside for Orthodox burials. [P574] According to
the supplied Nemenchin petition excerpt, the petitioner names such a section and asks to use
the churchyard instead. [P573†] Keep the section and the requested churchyard as separate
candidates until a burial record identifies the ground.

For a cemetery transcription printout with no visible URL, compare its names and dates with the
corresponding entries on the cemetery website. Elder suggests that a match across versions can
reflect a site redesign, according to the supplied video excerpt. [P403†] Keep the printout’s date
and the website’s URL separate. Count a second reading only when you can establish its independent
origin. [P404]

Use the earliest and latest legible death dates to describe the inscriptions you read.
Keep a date on an altered plaque with that reading while its occupant remains unresolved.
Check a burial register or dated cemetery history for when burials began or ended. [P398] According to the Ozerki account, the writer inferred a possible
closing date from a cluster of legible death dates. [P399†]

If an online memorial assigns an early burial to a named cemetery, compare the burial date
with that cemetery's documented opening or operating period. An opening after the burial
excludes it as the original burial ground; keep a later reinterment or marker transfer
unresolved until its own evidence is found (section 3). Record the dating source and any
uncertainty about earlier use of the site. Use the burial entry's parish or church and the
locality's cemetery histories to list grounds operating at the burial date as candidates,
with a source for each period and parish connection. A candidate ground does not locate
a grave. The reported 1884 opening of Saints-Anges excludes it as Anne Doucet’s original 1791 burial ground but leaves any later removal unresolved [P21].

At the Fortress of Louisbourg, use the burial date to choose grounds from the cemetery map.
[P517] [P520] For early burials, check the town grounds in Blocks 3 and 34. For a hospital
death, include the Block 40 hospital ground where its period fits. Include Rochefort Point
from the late 1730s onward. [P520] [P521] Keep the individual grave open until a burial record
or other individual evidence locates it.

For a winter or early-spring death at Louisbourg, search for burial entries beyond the
death date and into spring. Keep winter interment and burial after the thaw in play until
a record dates the event. [P517] [P522] [P523]

At Rochefort Point, compare the death date with the date of the specific burial group. The
communal grave in the burned Ste. Marie cellar dates to the winter of 1745–46. [P517] [P523]
[P524] For a 1733 death, search the earlier grounds first and require transfer evidence before
associating the person with the cellar.

For an execution with no burial record, check where accounts say the bodies were taken before
using proximity to rank burial grounds operating at the time. For the *Tryal* case, start
with Bird Island in Boston Harbor, the burial site in Estes’s later account. [S223] In Johnson’s
transcription of Bumstead’s 2 November 1726 diary entry, the execution took place at Charlestown
ferry and the burials on Bird Island. [S224] The National Park Service gives the same burial
site. Use its 1883 harbor map to locate the former island. [S225] Keep the match to the trial
roster provisional. Bumstead names one man, whom Jameson associates with a 1724 trial. [S224] [P506]
Treat Granary, King’s Chapel and Copp’s Hill as earlier leads based on proximity to Estes’s
assumed execution site. [P504] [P505] Leave individual graves and any shared plot unresolved.

If a family story places the death abroad, search for a grave by name without restricting
the search to the reported death place. Compare the candidate's dates and name against
independent records. In one reported case, a family story pointed to a death in Mexico
and a matching grave entry pointed to Petaluma [P209]. Carry the cemetery as a burial
lead and check the place of death separately in a death record or contemporary notice.

Choose the next retrieval action from the gap: a clearer photograph for uncertain letters, a
cemetery register for an unlabelled burial date, or the underlying civil record for a conflicting
death date. Finding a death record does not guarantee that a burial record will be found, and
finding a burial record does not guarantee a death record. [P2]

**Completion packet:** candidate identifier; exact searches; coverage observation; full-record
and image URLs; each image's pixel size and what was legible at it; raw inscriptions as read blind,
with uncertain readings, and any database or quoted reading kept beside them; separately labelled
dates, including death, burial, inscription and photograph dates; cemetery,
section, plot and supplied GPS; any register/office locator; discrepancies; and the next source.
All source-dependent fields are nullable. Use `not supplied`, `not examined`, `unreadable` or
`unresolved discrepancy` to explain the gap instead of filling it with an inference.

## Prompt pattern

> Build a burial evidence packet from these cemetery records and photographs. Keep candidates
> separate. Transcribe each photograph blind before reading database fields or a quoted epitaph.
> Preserve raw Hebrew and secular inscriptions, name roles, calendar labels, plot/GPS identifiers
> and source URLs. Keep death, burial, inscription and photograph dates apart. State which images
> were inspected, their pixel size and what was legible at it.
> Leave unsupported fields unknown; list discrepancies and the next original record to retrieve.
> Do not choose an identity or final date from the database label alone.

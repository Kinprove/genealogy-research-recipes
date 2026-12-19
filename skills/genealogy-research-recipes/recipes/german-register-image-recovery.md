---
id: "german-register-image-recovery"
title: "Recover a German register entry through its locality, record offices and register version"
summary: "Trace an emigrant's German place name to its church or civil register entry through locality, record office and register version."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "GERMAN-REGISTER-IMAGE-RECOVERY-01", "text": "**Narrow by the Kreis, Oberamt or state nesting.** Many towns share a name."}]
handoff: ["french-departmental-record-routing"]
checked: "2026-11-02"
checked_basis: "opened 2026-11-02"
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["request", "third-party-tool", "export"], "contact": ["contact"]}
router: {"section": "Western Europe", "group": "Germany", "order": 1231}
---

# Recover a German register entry through its locality, record offices and register version

Use this recipe when a German place name from an emigrant's records, usually written in the United States, has to be traced to a church or civil register entry. Typical starting points are a clerk's phonetic spelling, a bare kingdom or province name, or a village with several namesakes. The same applies when a transcript, extract, duplicate or village lineage book has pointed you to an entry. Three mistakes come up often:

- choosing the first town with a matching name;
- assuming that town kept its own church and civil records;
- citing a derivative as if it were the original entry.

For general dated-gazetteer checks and counting namesakes, use [evidence/proof judgment](evidence-proof-judgment.md). For letter-pattern candidates for an uncertain German word, use [AI for documentary records](ai-for-documentary-records.md). For Catalog/film/DGS work and jurisdiction by event year, use [FamilySearch workflows](familysearch-practical-record-workflows.md). For Polish seat and confession districts, use [Polish index-to-original recovery](polish-index-original-record-recovery.md). For Russian-Empire origins, use [Russian-Empire emigrant origin recovery](russian-empire-emigrant-origin-recovery.md). For Jewish registration offices, use [JewishGen family reconstruction](jewishgen-search-family-reconstruction.md).

## Contents

- 1\. Keep the literal string; generate readings before searching
- 2\. Resolve the candidate in a period gazetteer, then confirm it with context
- 3\. Separate namesakes with the Kreis and non-parish records
- 4\. Read the office line; record each jurisdiction separately
- 5\. Date the territory and convert the name
- 6\. Search catalogues as finding aids, not gazetteers
- 7\. Classify the register version behind every image
- 8\. Read the full entry, including the bottom of the page
- Close with a recovery packet

## 1. Keep the literal string; generate readings before searching

- **Copy the place exactly as written** in each record, with the record type, date and writer. Check every spelling before you search on it.
  - Preserve each spelling as a search term. Compare readings across independent records before choosing a normalized form [S1].
  - A pastor or census taker from a different dialect or language area often wrote the name by ear. [S1], [S14]
- **Generate candidate readings:**
  - b/p, d/t and g/k consonant swaps [S1];
  - a gazetteer wildcard query that keeps only the letters you trust, such as the first letter plus the ending. The Meyers site accepts asterisk wildcards. [S2], [S3]
  - reverse-alphabetical place indexes searched by ending, such as Roger Minert's German place-name indexes, which are arranged by state or province [S1], [S2];
  - alternate-language forms from a regional place register and a map of the period. The Saxon historical gazetteer lists Bautzen under both Bautzen and Budyšin [S4], [S82].
- **Treat every hit as a candidate.** Compare it with the handwriting before you accept it. [S3]
- **Keep an unresolved reading open.** Save the literal string and the candidates the handwriting or jurisdiction could not distinguish [S1].

## 2. Resolve the candidate in a period gazetteer, then confirm it with context

- **Choose the gazetteer that matches the area:**
  - Meyers Orts- und Verkehrs-Lexikon (1912) for the German Empire at its pre-World War I extent, including areas now in Poland, France, Denmark and Lithuania [S3], [S12], [S13];
  - GenTeam for Austrian, Czech, Slovak and Slovenian areas. It needs a free login and gives former and current names, the parish and archive information. [S3], [S6]
  - Kartenmeister for places east of the Oder–Neisse, including East and West Prussia. It gives the modern name and the nearest parish. [S8], [S10]
  - the 1905 Prussian municipality gazetteer (Gemeindelexikon) on Ancestry, which gives Protestant and Catholic parishes and the civil registry office. The presenter says its index gives a volume, page and line, and he warns that the Ancestry set is far from complete. [S8]
  - GOV (Geschichtliches Ortsverzeichnis, gov.genealogy.net) to fix a place's Kreis, parish and state at the event year. Each place has a unique GOV ID, and its memberships in higher administrative and church units are recorded for historical periods. Use it beside Meyers for border and Kreis changes after 1912, since Meyers shows only the 1912 state. Cite the GOV ID as place context only, never as evidence of the event. [S46], [S47]
- **Record the gazetteer and the entry you used.** The Meyers site shows the original Fraktur entry next to an indexed transcription, plus old and modern map views. [S3], [S13]
- **Confirm the candidate against a correctly spelled related place.**
  - Narrow a wildcard such as W*heim by historical state and Oberamt, then compare the candidates’ distances from an independently identified place in the same record. In the lecture’s Weikersheim example, Nassau supplied that second location in Oberamt Mergentheim [S2].
  - Write the reason you chose the candidate in your notes, next to the rejected namesakes.

**Use the *Historisches Ortsverzeichnis von Sachsen* (HOV) for places in present-day Saxony.** Read *Verwaltungszugehörigkeit* for dated district assignments and *Kirchliche Organisationen* for parish affiliations [S460 @2026-12-12], [S461 @2026-12-12]. If a village was divided between parishes, carry both into the register search until the entry or another source identifies the parish. For Mücka, check both Kreba and Förstgen [S459 @2026-12-12], [S461 @2026-12-12].

**For a Prussian locality around 1885, use the *Gemeindelexikon für das Königreich Preußen* based on the 1885 census.** Choose the provincial volume and record the Standesamtsbezirk and the Protestant and Catholic Kirchspiele as separate fields [S362 @2026-12-12], [S363 @2026-12-12], [S364 @2026-12-12]. Check GOV for relationships already entered from that edition. If the locality or an affiliation is missing in GOV, read the provincial volume directly [S363 @2026-12-12]. Verify the affiliation for the event year when it differs from the gazetteer year.

## 3. Separate namesakes with the Kreis and non-parish records

- **Narrow by the Kreis, Oberamt or state nesting.** Many towns share a name. [S13]
  - Record the historical district before choosing a modern name or the nearest Lutheran and Catholic parishes. Namesakes in different counties can point to different books [S9], [S10].
- **Do not write to every candidate parish.** For each namesake, take from the gazetteer the towns that held its court, military district and district office. Then search those non-parish series in the FamilySearch catalogue. [S11]
  - Compare the records that survive for each office. Court marriage contracts, a muster roll or a district house-owner book can identify the family. For two Rosenthals, a house-owner book supplied a sequence for the house back to 1767 [S11]. Check its names against the known family.
- **Use the office towns to place an unindexed village on a sheet** of the 674-sheet Karte des Deutschen Reiches (1:100,000). Meyers also lists the railway station and its distance. Find the station on the sheet and measure that distance as a radius. [S12]

## 4. Read the office line; record each jurisdiction separately

Before browsing baptisms, enter the birthplace and the serving parish as separate fields. A village may have no parish church, and the relevant church can depend on confession and year [S6].

- **Read the office abbreviations in the Meyers entry:**
  - evPfk: Protestant parish church;
  - kathPfk: Catholic parish church;
  - StdA: civil registry office (Standesamt);
  - AG: lower court (Amtsgericht);
  - BKdo: military district command (Bezirkskommando). [S7]
- **Use the punctuation to tell who held each office.** The presenter's rule: an office followed by a comma or semicolon was held in the town itself. [S7] Build the jurisdiction row on it; before you conclude from it that a town lacked an office, confirm the rule in the gazetteer's own introduction.
- **Do not read an absent church as a gap in the data.** The presenter says a church appears in the entry only if the town had one. [S7] For the civil, court and military offices, the gazetteer names the town that held them when the place did not. [S7]
- **Record each office independently.** For Hülshagen, the gazetteer walkthrough identifies a local Standesamt; the church archive lists Hülshagen under Lauenhagen [S5], [S45]. Use the civil office for civil registration and the serving parish for church entries.
- **Fix the Standesamt for the event year, and log what survives.**
  - Civil registration did not start everywhere at once. Check which rule covered the place in the event year:
    - Alsace and the annexed part of Lorraine (German 1871–1918): French civil registers from 1792; see [French departmental record routing, step 1](french-departmental-record-routing.md#1-route-by-département-not-by-a-national-index);
    - left bank of the Rhine, including the Pfalz and Rheinhessen: French-style civil registers from 1798 (in some places 1796), kept until 1875 [S56], [S57], [S58];
    - right-bank Rhineland: search civil registers from 1810 in the Grand Duchy of Berg or 1811 in the right-bank French departments. For Duisburg, Wesel and Emmerich, switch to church-book duplicates from 1815 under Prussian rule [S490], [S491], [S115]. Continue through 1875 where Rhineland civil registration persisted, such as Elberfeld [S56], [S217]. Westphalia returned to church-book duplicates in 1813/14 [S56];
    - Bremen and Lübeck: from 20 August 1811 to the end of 1875 (in Lübeck, after 1813 only the city and the areas just outside its gates) [S59], [S60];
    - Hamburg: civil registers under French rule (the archive holds volumes of 1814), then its own civil registers from 1866 [S61], [S62];
    - Frankfurt am Main: marriages from 1849, births and deaths from 1851 [S63];
    - Baden: church-kept civil-status books from 1810, mayors as registrars from 1 February 1870 (section 6) [S48];
    - Prussia: from 1 October 1874 [S64];
    - the rest of the German Empire, Württemberg included: from 1 January 1876. [S64]
  - For an event before your place's start date, search the church registers and any state copies (section 7).
  - Use the Standesamt district that covered the place in the event year, not the later Kreis or the nearest town. [S26]
  - Before you search an office, note which year ranges of its registers survive and where they are kept. Record a missing range as a coverage gap, not as evidence that the event did not happen. A civil death entry may cite the marriage office and its register number. [S27]

  - For former eastern territories, Standesamt I has an incomplete replacement collection, and the Landesarchiv holds transferred historical registers [S73 @2026-11-19]. Check the specific office, register type, surviving years and reported Ancestry coverage [S26 @2026-11-19], [S28 @2026-11-19].

- **Do not assume one village means one register.**
  - Read the gazetteer’s parish field and nearby churches separately. Meyers lists Preetz Stadt as Kührsdorf’s Protestant parish; after researchers missed a baptism in Preetz, a participant reported locating entry 26 at nearby Wankendorf [S31], [S85]. Cite the register image once inspected.
  - When following a family across several births, search each plausible church for every child. A researcher reported Meimersdorf baptisms in both Flintbek and Kiel St. Nikolai [S30].
  - Read a banns entry for the church that solemnized the marriage: the Teupitz transcription records banns locally and in Berlin but places the wedding in Berlin’s Luisenstadtkirche [S32].
  - Mark each parish's role (banns, consent, wedding, baptism). Before you call an entry missing, search neighbouring parishes, hospital towns and the mother's home parish, and record which book held each entry.
- **List a parish for each confession the family may have belonged to.** Regional tools give the nearest Lutheran and nearest Catholic church as separate targets. [S9], [S10]
- **Search the holding town only for entries about your village.** Search its records under the holding town's name. [S7]
- **Widen the year window.** A birth year worked out from an age at marriage or death is often rounded, so search several years either side. [S5], [S6]

**Route French-period Cologne events to the civil register.** From the 1798 changeover, look for births, marriages and deaths registered by the *agent* or *maire* [S215]. According to CompGen, the first city marriage act falls in Revolutionary year VII [S214†]. Check the opening date of the book for the event type you need.

**Check the local law before looking for a separate civil act for an early Prussian church wedding.** Article 16 of the 5 December 1848 charter called for marriage before the civil official to precede a church wedding [S537], [S538]. Article 19 of the 31 January 1850 revision left civil marriage and register keeping to separate legislation [S537], [S539]. Establish the rule in force for the place and wedding date, then look for the civil act with the designated official where the rule provided for one. Take the church ceremony date from the parish entry.

**Check whether the municipal administration kept the earlier civil register.** Start with §§ 58 and 114 of the 1850 *Gemeinde-Ordnung* where it applied [S537], [S540]. For a town, check § 62 of the 1853 *Städte-Ordnung* in the covered eastern provinces or the separate city ordinances of 1856 for Westphalia and the Rhine Province. For Frankfurt am Main, use the 1867 municipal law and the register legislation it refers to. In Schleswig-Holstein, check the 1869 law for cities and market towns [S537], [S541]. Identify the mayor, municipal head or other official actually assigned to the series before choosing a fonds.

**Check the exceptions to the Prussian start date of 1 October 1874.** For the district of the Cologne Court of Appeal and the territory of the former Free City of Frankfurt am Main, follow the applicable local civil series up to the Reich changeover. The Prussian law excluded both territories [S537], [S288]. Use 1 January 1876 as the general Reich start date [S387].

**Resolve a city district or a town–country split before opening a volume.** Berlin opened 13 numbered offices on 1 October 1874, with distinct offices in surrounding municipalities [S537 @2026-12-12], [S543 @2026-12-12]. Use the Landesarchiv Berlin’s holdings table to match the district (*Sprengel*), year and event type to the historical office [S544 @2026-12-12]. In the Rhineland and Westphalia, look for separate town and country offices when both are plausible. The archive listings distinguish Rees-Stadt from Rees-Land and Lüdinghausen-Stadt from Lüdinghausen-Land [S537 @2026-12-12], [S545 @2026-12-12], [S546 @2026-12-12].

**For a marriage covered by Prussia’s October 1874 law, search the Standesamt even if neither spouse’s parish records a wedding.** The law required civil marriage within its jurisdiction and removed marriage prohibitions based on different confessions [S287], [S288].

**Date the civil ceremony from the Standesamt act.** According to the depeve presentation [S313†], Prussia’s law effective 1 October 1874 required marriage before the registrar to precede any religious ceremony [S288]. Use the civil date as the earliest date to look for a church wedding, and verify the church ceremony and its date separately.

**Use a church wedding to find the separate civil marriage.** For a wedding covered by the Reich law in force from 1 January 1876, search for the Standesamt act on or before the church wedding date. The law required proof of the civil marriage before the religious ceremony [S518], [S387]. Use the spouses’ residences to choose candidate Standesämter and take the civil marriage date from the civil act [S387].

**Check Stadtarchiv Königs Wusterhausen for the district’s archived civil registers.** The current Königs Wusterhausen Standesamt district and its predecessors were excluded from the Dahme-Spreewald digitisation project [S511 @2026-12-12], [S512 @2026-12-12]. Open the city archive’s *Bestandsliste*, under *Personenstandsunterlagen*, and match the historical office and event year. The list includes Friedersdorf, Gräbendorf, Niederlehme and Prieros [S515 @2026-12-12].

**For Winzerla in 1892–1897, use Burgau as the historical Standesamt lead.** CompGen identifies Burgau as the office serving Winzerla in that period [S282 @2026-12-11]. Carry *Burgau* into the search for the volume. Jena lists it as a dissolved office served by Standesamt Jena and gives separate guidance for archived registers. Confirm custody of the volume before planning access [S283 @2026-12-11].

**Use the LAGIS map to identify a Hessian Standesamt at the event date.** Click the historical locality or use *Ortssuche*. Read *Zugehörigkeiten*, compare the dated office assignments and follow the register link when one is shown [S403 @2026-12-12], [S404 @2026-12-12]. If a district boundary is unclear, keep the assignment open and carry the candidate offices into the volume search [S402 @2026-12-12].

**Keep multiple Frankfurt offices in play when the district is uncertain.** For the old town, check *Frankfurt am Main* for 1874–1894, *Frankfurt I* for 1895–1957 and *Frankfurt-Mitte* from 1958 [S402 @2026-12-12], [S405 @2026-12-12], [S413 @2026-12-12]. If the district remains unknown, browse the separate name directories for every office listed for that year [S406 @2026-12-12].

**Look up the settlement before choosing a Rhine Province register.** In the WGfF Digital Library, open *Nachweise* and use Band 1 to find the serving parish for the locality or hamlet [S421 @2026-12-12], [S422 @2026-12-12]. For the part of the former province now in Rheinland-Pfalz, also check the locality entry for the serving Standesamt [S421 @2026-12-12], [S424 @2026-12-12]. Confirm each affiliation for the event year.

**Use the Meyers map to find alternative churches.** Open **Map**, then use the Protestant or Catholic option under **Toggle Historical Map** and click a pin to identify the church town. In **Ecclesiastical**, read the stated serving parish above the nearby-church table. Use the denomination columns and the approximate distances in miles to shortlist candidates for the event year [S106 @2026-11-22], [S107 @2026-11-22], [S85 @2026-11-22].

**Widen a fruitless parish search in passes.** Start with the serving parish, then search nearby churches of the relevant confession in distance bands, for example within about 5 km (3 mi), then out to about 10 km (6 mi). Record the books and years covered in each pass. Use distance to order the search and confirm jurisdiction separately [S106], [S107].

**For an Evangelical Lutheran locality in Oldenburg, use both Archion finding aids before choosing the book.** Under *Niedersachsen > Archiv der Evangelisch-Lutherischen Landeskirche Oldenburg > Allgemeine Hilfsmittel*, use *Ortsverzeichnis der Kirchengemeinden* to find the serving parish [S365 @2026-12-12], [S372 @2026-12-12], [S373 @2026-12-12]. In *Kirchenbuchverzeichnis*, compare the start year for the specific event type with the event date [S365 @2026-12-12], [S373 @2026-12-12], [S374 @2026-12-12]. When a parish split or a reassignment affects the locality, use the dated notes and check the candidate parish’s *Bemerkungen Ort* before choosing which parish’s books to browse [S365 @2026-12-12], [S375 @2026-12-12].

**Open the place's GenWiki article for each confession's parish and for where the books are.** Search the place in CompGen's GenWiki (wiki.genealogy.net) [S77 @2026-11-16]. A place article usually gives a short history, notes on the church books and civil-registration records, where the church books are kept, and references to microfilms and digitised copies [S78 @2026-11-16]. Read *Kirchliche Einteilung/Zugehörigkeit* for the parish each confession belonged to and *Genealogische Quellen* for the books [S79 @2026-11-16]. Treat the article as a lead, not as the jurisdiction row: confirm the parish against Meyers and, for the event year, GOV (section 2), and confirm the holdings with the custodian or portal (section 6).

Worked example, for the Weikersheim of section 2: the article (Internet Archive capture of 13 November 2025; page last edited 24 May 2024) assigns Catholic Weikersheim to Laudenbach parish and gives start years for the Protestant books of Weikersheim, Elpersheim, Nassau and Schäftersheim. It says the Württemberg Protestant books can be consulted on microfilm at the Landeskirchliches Archiv Stuttgart and, for many parishes, as images on Archion, and it links the digitised second copies of the Catholic books (1808–1875) in Staatsarchiv Ludwigsburg, holding F 901. [S79]

**For a Bavarian civil entry, check the municipality’s *Verwaltungsgemeinschaft*.** Use the municipal association named in the locality article as a lead to a shared Standesamt [S78], [S390]. Confirm the office that served the place in the event year, then establish who holds that office’s volume. A later shared office belongs in the custody search as a successor lead.

**For a Bavarian parish reassignment, compare the event date with the dated affiliations in GenWiki.** Read *Kirchliche Einteilung/Zugehörigkeit* for the village and confession. Use the parish serving the village at the event date and follow its register link if listed. Check both parish books when the event falls in the change year and the transfer date is unclear [S78], [S391], [S395].

**Use Bamberg’s 1872 *Schematismus* to identify the Catholic parish.** Open the Google Books edition linked by the diocesan archive and look up the village, hamlet or mill in the *Ortsverzeichnis* (pp. 383–404). Confirm the parish affiliation for the event year before choosing a register [S207 @2026-12-11], [S208 @2026-12-11], [S209 @2026-12-11].

**Route Borthen and Burgstädtel by the parish at the event date.** Start with Röhrsdorf from 1848 and check Dohna for the years just before the transfer. Search both parishes for 1847, the change year the Saxon gazetteer gives for Großborthen and Kleinborthen [S195], [S197], [S199], [S200]. Record Lockwitz as a later affiliation. The Röhrsdorf parish history dates the sister-parish arrangement with Dresden-Lockwitz to 1951 [S201].

**Use different parish leads for Wettsaasen and Merlau in the Vogelsberg.** Look under Nieder-Ohmen for Wettsaasen [S203]. According to CompGen’s historical account, Nieder-Ohmen is also a lead for early Merlau [S202†]. For Protestant Merlau entries, start with Merlau itself. The Hessian gazetteer records an evangelical pastor there in 1536 [S204].

**For a Catholic Steinweiler entry, start with St. Martin from 1746.** In Archion under *Bistumsarchiv Speyer*, the first listed volume is *ABSp 14.001.079.01* [S247 @2026-12-11]. For an earlier event, check *Rohrbach (Landau) > St. Michael*, the lead suggested by CompGen. Confirm that the entry names Steinweiler [S241 @2026-12-11], [S248 @2026-12-11].

**For Catholic Minfeld before 1753, check Kandel.** Start with *Kandel > St. Pius*, volume *ABSp 14.001.091.01*, and check the event section for the year [S251 @2026-12-11]. For 1753, check both parishes. The parish inventory dates Minfeld’s re-establishment to that year [S241 @2026-12-11], [S246 @2026-12-11].

**For early Schnait, check Beutelsbach as the parent parish.** Estes points to Beutelsbach for early Schnait residents [S322 @2026-12-11]. LEO-BW identifies Schnait as a filial parish and dates the establishment of its diaconate to 1555 [S323 @2026-12-11]. For early baptisms, check Schnait’s surviving book from 1562 and Beutelsbach’s from 1571. Use the event dates and the place named in the entries to establish coverage [S324 @2026-12-11], [S325 @2026-12-11].

**Test a return visit when an emigrant child’s death is missing at the family’s new home.** If the evidence points to a death and the mother’s home parish is known, check its death and burial books. According to Russell’s account in the available excerpt, the Bad Köstritz death and burial were recorded in separate books [S603† @2026-12-12]. For a Bad Köstritz burial from 1876 to 1927, start with *Kirchenkreis Gera > Bad Köstritz > Beerdigungen 1876–1927* in Archion [S604 @2026-12-12]. Where two books survive, compare the reported birthplace and death date with the place, date and plot of burial as recorded.

**Resolve the specific confession before choosing a church book.** Where *evangelisch* leaves two plausible congregations, check the Lutheran and Reformed series separately. Distinguish Roman Catholic from German Catholic. If the records point to a free church or to the Moravian Brethren (*Herrnhuter Brüdergemeine*), look for that congregation’s own registers [S256], [S257].

## 5. Date the territory and convert the name

- **Read a kingdom, duchy or province name as the place that applied when the person emigrated.** Many emigrants who left before the 1871 unification gave the state of origin as their birthplace. [S14]
  - Search under the name used at departure and the name under which the record was later catalogued. For the Duchy of Nassau, distinguish Prussia’s annexation in 1866 from formation of its Hessen-Nassau province in 1868 [S14].
  - A change of jurisdiction name between records is not a migration. A piece of Bavaria was moved into Hessen-Nassau without anyone moving. [S14]
- **Choose archives by the historical state, not the present Land.** Church, civil, town, district and state records for one village can sit in different archives. [S15], [S16]
- **For territory lost after World War I or II, convert the German name.**
  - Use a German-to-foreign locality register. It is arranged by country, with one section ordered by the German name and another ordered by the foreign name. [S16]
  - If it lists several places with the same name, choose the one whose Kreis matches the Meyers entry. [S16]
  - For the postwar Polish name, the *Amtliches Gemeinde- und Ortsnamenverzeichnis der Deutschen Ostgebiete unter fremder Verwaltung* gives German and Polish localities and districts. A BYU reference guide identifies FamilySearch film 824243, item 2 [S83]. The lecture places the German–Polish list at image 124 [S16], [S12]; check the title frames before citing an image.
  - For the part of East Prussia that went to Russia, use the U.S. Board on Geographic Names gazetteer for the USSR and certain neighbouring areas (Gazetteer No. 42, 1959), in seven volumes. [S16]

**Resolve a catalogue label of *Bavaria* to the locality before choosing a Jewish name-adoption series.** According to Roger Lustig’s advice [S396†], distinguish the left-bank Pfalz from the rest of historical Bavaria. In the Pfalz, check the 1808 French name declarations, such as Speyer’s *Umbenennungsliste* (34-10) [S57], [S412]. In a locality covered by Bavaria’s 1813 edict, check the *Judenmatrikel* for old and adopted names [S397]. Use the civil-registration changeover in section 4 to choose birth, marriage and death books. The Pfalz retained the *Code civil* until 1900 [S398].

**Work back from Mildensee and Waldersee to the village named at the event date.** Mildensee was formed from Pötnitz, Scholitz and Dellnau in 1933 [S267]. Waldersee was formed from Jonitz and Naundorf in 1935 [S268].

**Use that village and the event year to choose an Archion volume.** According to CompGen’s Pötnitz family-book announcement, the compiler used books for several of those villages [S265† @2026-12-11], [S266 @2026-12-11]. Under *Archiv der Evangelischen Landeskirche Anhalts > Kirchenkreis Dessau*, check *Dessau-Mildensee* for Pötnitz, Dellnau and Scholitz, including the combined 1651–1734 book that also names Jonitz. For the later Jonitz and Naundorf books, check *Dessau-Waldersee* [S269 @2026-12-11], [S270 @2026-12-11].

## 6. Search catalogues as finding aids, not gazetteers

- **For a town now in another country, search the FamilySearch catalogue twice:** once under the present foreign name and once under the historical German name. The catalogue's place database is good but not perfect. [S17]
- **If the village is missing, search under its parish town** or the town that held the relevant office. [S6], [S7], [S17]
- **Find the civil-register custodian through archive descriptions.** The Auprès de nos Racines article suggests searching the locality together with `Personenstandsbücher` in Archivportal-D and Deutsche Digitale Bibliothek. Treat this as a finding-aid search tactic; the article's Munich result and current search controls were not reproduced. [S40]
  - Open the description and record its level (fonds, series or item), named archive, archival reference and link to the partner's catalogue. In the inspected DDB civil-registration fonds description, the archive name and partner links supplied the next catalogue to check. [S41], [S42]
  - Follow the partner reference to establish the register type, years and next retrieval step. A fonds description is a lead to the books, not an inspected entry or a promise of images. Keep image access unverified until the relevant book or entry is actually opened.
- **Check the portals by the holding archive.** A missing FamilySearch film leaves Archion, Matricula and the archive’s own catalogue to check. Record which repository covers the parish, confession, book type and years [S6], [S7].

  - **Confirm that Archion has scans for the book you need before buying a pass.** Use the free search or browse *All Archives*. Open the parish’s listing for the event type and year and check whether that book has a digital copy [S426 @2026-12-12], [S427 @2026-12-12].

  - Archion normally uses paid, time-limited passes for viewing register images [S67 @2026-12-11].

  - **Browse Dippach’s books directly in Archion.** The listed Dippach images are free to view without signing in [S183 @2026-12-11], [S184 @2026-12-11]. Leave *komplett transkribiert* unchecked and open the volume for the event and year in the viewer, even when the book has no transcription [S184 @2026-12-11].

  - Archion’s directory lists Protestant Landeskirchen and state archives, as well as the Catholic dioceses of Hildesheim, Speyer and Trier [S68 @2026-11-19]. Matricula lists 19 German Catholic dioceses and the state copies for Baden, Württemberg and Hohenzollern. Berlin, Erfurt, Freiburg, Görlitz, Hamburg, Köln, Speyer and Trier were absent from its list [S69 @2026-11-19], [S70 @2026-11-19].

  - A listed archive may still lack the parish or years. Open the parish page and note the years shown.
  - Use the Ancestry collection titles for the Württemberg family tables and Protestant registers of Baden, Württemberg and Hesse as search terms. Check the specific book for images or an index [S66], [S71], [S86]. For Brandenburg and Posen duplicates, FamilySearch’s July 2026 update identifies collection 1491272. Check image access for the parish and year [S72], [S84].

**Follow a Rottenburg-Stuttgart FamilySearch hit to the parish book.** Check image access for the hit in collection 3499252 [S601 @2026-12-12]. If you have only an index entry, use its parish, event type and year to open the corresponding book under *Rottenburg-Stuttgart, r.-k. Diözese* in Matricula [S600 @2026-12-12], [S602 @2026-12-12]. If the volume is missing online, check the diocese’s linked *Findbuch* for the holding and record the coverage gap separately from the digitisation gap [S602 @2026-12-12].

**Check the register’s maintenance period before assigning modern custody.** According to the available excerpt, Calzareth suggests using the event town and the statutory periods to choose where to look [S605† @2026-12-12]. Under § 5(5) PStG, the periods are 110 years for births, 80 for marriages and 30 for deaths, with 80 years for deaths maintained by the Bad Arolsen special registry office [S165 @2026-12-12]. Within the period, identify the successor Standesamt and check eligibility under § 62 [S614 @2026-12-12]. After it expires, match the volume in the responsible public archive’s holdings and verify whether it has transferred. Section 7 requires an offer to the archive under the applicable archival law [S166 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The German vital and Prussian church collection searches send the subject’s name and any relative names, event dates or places entered to MyHeritage. Clear the gate in `SKILL.md` before submitting a query and keep details of anyone who may be living local until cleared.

**Search MyHeritage’s broad German vital indexes for a locality lead.** Choose *Germany, Births and Baptisms, 1558–1898* (30037), *Germany, Marriages, 1558–1929* (30038) or *Germany, Deaths and Burials, 1582–1958* (30055) by event [S376 @2026-12-12], [S377 @2026-12-12]. Use the place in a hit to find the serving parish or civil office. Check coverage by locality and year before interpreting a miss. In the death and burial index, the years covered vary by locality [S378 @2026-12-12].

**Search MyHeritage’s Brandenburg and Posen church-book duplicates** (30054, 1794–1874) for a birth, marriage or death in a covered parish [S376 @2026-12-12], [S377 @2026-12-12], [S72 @2026-12-12]. Open the available image and cite it as a *Kirchenbuchduplikat*, a copy the parish prepared for the court. Look for the archived duplicate in Brandenburgisches Landeshauptarchiv fonds *Rep. 5 KB*, which includes Brandenburg and some parishes historically in Posen [S380 @2026-12-12], [S381 @2026-12-12]. Search for the parish’s first copy separately. If the index misses, check whether a duplicate for that parish, confession and year survives [S380 @2026-12-12], [S381 @2026-12-12].

**Browse BLHA’s Brandenburg duplicates after a FamilySearch index miss.** Open Neininger’s *Brandenburgische Kirchenbuchduplikate 1794–1874* and match the historical place, confession, event and year. Follow any cross-reference to the parish that served the place. Expand a *KB* number to *Rep. 5 KB Nr.* and use it to open the corresponding scan when available in the Brandenburgisches Landeshauptarchiv catalogue. Check the place heading in the scan, since one volume can contain several parishes [S527 @2026-12-12], [S380 @2026-12-12], [S528 @2026-12-12].

**Check the Brandenburg inventory for the specific kind of entry.** For confirmations and communicants, look for *Kf.* or *Komm.* and check the listed years. Parishes varied in whether they copied those lists, so a missing list leaves the event open. Follow separate listings for German or French Reformed, Old Lutheran or Catholic congregations when the confession points there. For Jewish records, use the Jewish vital records appendix. When the case points to a garrison or an estate proceeding, also check the listed military church books or court death lists (*Totenlisten*) [S527 @2026-12-12], [S380 @2026-12-12].

**Use the Brandenburg inventory’s dissenter appendix for the historical court district.** Read *Dissidenten* in this context as people outside a church authorized to keep official registers. Check the appendix for the relevant civil register and follow its own shelfmark, which may be in a separate court fonds [S527 @2026-12-12], [S529 @2026-12-12].

**Search MyHeritage’s West Prussia Church Books** (10175) for leads from the 16th century through 1945. The compilation combines Catholic and Protestant register material with researcher submissions [S376 @2026-12-12], [S379 @2026-12-12]. Identify the source cited for each hit. Carry a parish citation to the named book. Treat a researcher submission or a hit with unclear provenance as a lead until you locate its register entry.

**Search MyHeritage’s Pomerania Church Records** (30306, 1544–1945) for births, marriages and deaths in the covered Lutheran and Catholic parishes. The collection includes both register material and transcripts [S376 @2026-12-12], [S382 @2026-12-12]. Browse FamilySearch collection 1874205 by parish and year if the name search misses or the MyHeritage result gives only a transcript [S383 @2026-12-12]. Use the Landesarchiv Greifswald finding aids for a source volume cited to that archive [S383 @2026-12-12], [S384 @2026-12-12]. Check whether the image shows a register, duplicate or transcript before citing it.

**Use French given-name forms in the French-period Cologne marriage search.** According to CompGen, these acts use French renderings of given names [S214†]. Search both language forms and retain each act’s spelling when comparing entries [S216].

**For the 1813 Aspenstedt civil register, start with Landesarchiv Sachsen-Anhalt fonds C 131.** Search *Aspenstedt* in *Online-Recherche*. If the full-text search misses, use *Archivplansuche* and browse C 131 under the courts in Regierungsbezirk Magdeburg [S171 @2026-12-11], [S172 @2026-12-11], [S173 @2026-12-11], [S174 @2026-12-11]. The fonds contains both civil-register duplicates and church-book duplicates. Use the unit description to identify the civil register and check image access for the unit [S172 @2026-12-11], [S174 @2026-12-11].

**For an Ossig (Kreis Zeitz) baptism, check the church-book duplicates in Landesarchiv Sachsen-Anhalt.** Use the duplicate reported in *The Legal Genealogist* [S193† @2026-12-11] as a lead. In the Magdeburg catalogue, open *C 131, O* and choose the archive’s film 923 for 1812–1857 or 924 for 1858–1874 [S172 @2026-12-11], [S194 @2026-12-11]. Verify the year on the film and cite the image as a *Kirchenbuchduplikat* (section 7).

**For a Reussen birth in the early nineteenth century, check the Protestant baptism book of Theißen.** The citations reported by Russell point to the Theißen *Kirchenbuchduplikat* for a Reussen birth [S443† @2026-12-12], [S444† @2026-12-12]. Use the parish as a lead. In Archion under *Kirchenkreis Naumburg-Zeitz > Theißen*, open *Taufen 1801–1854* and check the birthplace in the entry [S445 @2026-12-12]. Keep the church book and the cited duplicate as separate versions.

**For a Rüdersdorf baptism in 1811–1843, check the duplicate in Staatsarchiv Altenburg.** Use the duplicate reported by *The Legal Genealogist* as a lead [S355† @2026-12-12]. Under *Amtsgericht Eisenberg*, use *Kirchenbücher* no. 93 for 1811–1827 or no. 94 for 1828–1843, both on *Schutzfilm* 1356 [S360 @2026-12-12]. For the church archive’s books, open *Kirchenkreis Gera > Rüdersdorf* in Archion and choose the baptism volume by year [S361 @2026-12-12]. Match the baptism date and record each version’s entry number where given.

**Recheck Bremen’s state-archive church books in Archion after an older miss.** Archion added these holdings after CompGen’s 2023 coverage report [S365 @2026-12-12], [S369 @2026-12-12]. Browse *Bremen > Staatsarchiv Bremen* by congregation, event type and year [S370 @2026-12-12]. For free scans, check the corresponding volume in Arcinsys under StAB 6.18/20 *Kirchenbücher* [S369 @2026-12-12], [S371 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Bremen civil-register query sends the historical subject’s name and any other search fields entered to Die MAUS. Clear the gate in `SKILL.md` before submitting it and omit living people’s details.

**Find Bremen’s 1811–1875 civil entries through Die MAUS.** Choose *Geburten*, *Heiraten* or *Sterbefälle* in *Zivilstandsregister 1811–1875*. Follow the hit’s Arcinsys reference to the book in Staatsarchiv Bremen fonds StAB 4.60/3. Use page locators for deaths and generally through 1814, and entry numbers for most later births and marriages [S180 @2026-12-11], [S181 @2026-12-11]. If you start with a FamilySearch film citation of the kind reported in *The Legal Genealogist* [S179† @2026-12-11], use the named Zivilstandsamt, event type and year to choose the Arcinsys volume and check the page or entry number there [S180 @2026-12-11], [S182 @2026-12-11].

**Find Bremen Standesamt entries through Die MAUS’s Personenstandsregister index.** Choose *Geburten*, *Heiraten* or *Sterbefälle* under *Personenstandsregister ab 1874/76* and open the matching name result [S434 @2026-12-12]. Save the Standesamt, registration year and *Registernummer*. For a linked result, follow the Arcinsys reference to the volume in StAB 4.60/5 and use the register number to find the entry in the scans [S433 @2026-12-12], [S434 @2026-12-12], [S357 @2026-12-12]. If the volume covers several years, match the year before using the number [S434 @2026-12-12].

**Browse Bremen’s civil scans directly if the index is unavailable or the hit has no working link.** Die MAUS announced temporary members-only access to the civil indexes on 3 December 2026 [S524 @2026-12-12]. In Arcinsys, choose StAB 4.60/3 for *Zivilstandsregister* or StAB 4.60/5 for *Personenstandsregister*. Match the historical office, event type and year. For a Zivilstand death, use the page when given. Otherwise browse the death volume for the registration date [S520 @2026-12-12], [S357 @2026-12-12], [S531 @2026-12-12].

**For Bremen civil marriages from 1876, browse the archived registers in Arcinsys fonds StAB 4.60/5.** Use the Standesamt, year and entry number from citations like those reported by *The Legal Genealogist* [S355† @2026-12-12]. Choose the historical office, open *Heiraten* and select the year. If the year has several volumes, open the one whose entry-number range contains the cited number, then find that number in the register scans [S357 @2026-12-12], [S358 @2026-12-12], [S359 @2026-12-12].

**Open Bremen’s registry-office family sheets in Arcinsys.** Browse StAB 4.60/7 *Stammtafeln der bremischen Zivilstands- und Standesämter*. Choose the series for Bremen city, Vegesack or the relevant rural office. Match the sheet number to a volume’s number range when you have it. Use the sheet’s details to locate the individual acts [S519 @2026-12-12], [S521 @2026-12-12], [S530 @2026-12-12], [S531 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: export --> The Bremen scan download copies the selected register or family sheet, including details of anyone named, from Arcinsys to the user’s device. Clear the gate in `SKILL.md` before saving if anyone named may be living and keep the scan local.

**Save a displayed Bremen scan with the Arcinsys viewer’s *Download/Drucken* control** when a local copy is needed. Retain the archive reference and the page, entry or sheet number with the image [S519 @2026-12-12], [S522 @2026-12-12].

**Check Die MAUS’s workroom at the Staatsarchiv Bremen when a scan is missing.** For parish entries through 1811, check the Bremen church-book copies. Identify whether the workroom copy reproduces the register, a transcription or an extract. For Zivilstand entries from 1811–1875, look among the copies for Bremen city and its rural municipalities by office, event type and year [S519 @2026-12-12], [S523 @2026-12-12], [S525 @2026-12-12].

**Use Die MAUS’s public office hours for the workroom visit.** Its contact page lists 12:00–16:00 on both Tuesdays and Thursdays for visitors [S532 @2026-12-12], [S533 @2026-12-12]. Check the society’s homepage for closures before planning the visit [S524 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Bremen funerary and death-register queries send the deceased subject’s name and any other search fields entered to Die MAUS. Clear the gate in `SKILL.md` before submitting a query and omit living people’s details.

**Follow a Bremen city funerary entry to the civil death register.** In Die MAUS, search the *Namensindex* for *Leichenbücher der Stadtgemeinde Bremen 1875–1975*. Carry the cited Standesamt, registration year and *StA-Nr.* into the civil death-register search. Keep the page if given, as in the citation in *The Legal Genealogist*. Use the matching register reference to open the book in Arcinsys and read the death entry [S279 @2026-12-11], [S280 @2026-12-11], [S281 @2026-12-11].

**Find Archion books by parish.** Use **Location Search** with the parish town or browse **All Archives** down to the parish, then choose the book type and years. Look for the person inside the volume. Existing machine transcriptions for selected books are found through the place search and read in the viewer [S98 @2026-11-22], [S101 @2026-11-22], [S99 @2026-11-22], [S100 @2026-11-22].

**Check the Archion book for contributor finding aids.** With an active pass, open the book in the viewer and select **UGC** at the upper right for any contributed contents list, index or transcription [S457 @2026-12-12], [S458 @2026-12-12]. Use the contribution to locate the entry and take the wording from the register image.

**Browse Nürnberg’s Protestant parish-register cards by surname.** In Archion under *Dekanat Nürnberg*, open *Nürnberg-Kirchenbuchverkartungen*. The cards transcribe individual register entries and can be browsed across the parishes named in each set. Choose the event type, date band and surname range [S467 @2026-12-12], [S468 @2026-12-12], [S469 @2026-12-12].

**Match the Nürnberg card set to the event.** For *Lorenz/Sebald*, use baptisms 1533–1810, marriages 1524–1810 and burials 1547–1630. For 1810–1875, Archion labels the city sets *Stadt (alle - Jobst)* for burials, *Stadt (alle - Jobst - Mögeldorf)* for baptisms and *Stadt (alle - Jobst - Mögeldorf - Leonhard)* for marriages. Check both listed date bands for an 1810 baptism or marriage. For a burial in 1631–1809, go to the parish registers because this card catalogue skips those years [S467 @2026-12-12], [S469 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: request --> The Nürnberg card preorder gives the Bavarian Lutheran church archive the applicant’s return contact details and the historical parish, record type and years. Clear the gate in `SKILL.md` before sending it and omit subject names.

**Preorder additional Nürnberg card sets for the reading room.** If the set you need is absent from Archion, give the *Landeskirchliches Archiv der Evangelisch-Lutherischen Kirche in Bayern* the parish, event type and year range before your visit. Check which cards it can make available in the reading room [S467 @2026-12-12], [S468 @2026-12-12], [S470 @2026-12-12].

**For a Nürnberg death before the parish burial series, check the printed *Nürnberger Totengeläutbücher*.** Use Helene Burger’s first volume for St. Sebald (1439–1517) or second volume for St. Lorenz (1454–1517). Record a hit as a death-knell entry and verify the burial separately [S467], [S471].

**Check Lusatian church-book coverage by parish and year.** For a mid-nineteenth-century Lauta marriage, open *Kirchenkreis Senftenberg > Lauta > Gesamtkirchenbuch 1800–1852* in Archion [S459 @2026-12-12], [S462 @2026-12-12]. After a portal miss for a Mücka baptism or marriage, check the Görlitz church archive’s microfiche inventory under *Kreba, Kirchenkreis Weißwasser* and *Förstgen, Kirchenkreis Niesky*. For either event type, start with Kreba fiche 28649 for 1800–1840 and the Förstgen duplicate 28125/1 for 1825–1849. For other years, match the event year against the separate *Taufen* and *Trauungen* listings [S242 @2026-12-12], [S243 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: request --> The Görlitz lookup gives the church archive the historical subject’s full name, life dates, birthplace or residence and register locator, plus the sender’s postal address. Clear the gate in `SKILL.md` before sending it and omit living relatives’ details.

**Request a historical entry from Görlitz if you cannot consult the fiches on site.** Give the archive the fiche number, event type and year, the subject’s full name and life dates, the exact birthplace or residence, and your full postal address [S242 @2026-12-12], [S459 @2026-12-12].

**Recheck a recent Archion miss in *Neue Digitalisate*.** The list covers the last four weeks and groups additions by date and archive [S353 @2026-12-12], [S354 @2026-12-12]. Open the holding archive from the list and check the parish, event type and year in its books. For an older search, recheck the parish’s full catalogue.

**For Pfalz church books, check the three Speyer holdings in Archion.** Under *Rheinland-Pfalz*, start with *Bistumsarchiv Speyer* for Catholic parishes or *Zentralarchiv der Evangelischen Kirche der Pfalz* for Protestant parishes. Also check the separate *Landesarchiv Speyer* listing [S300 @2026-12-11], [S303 @2026-12-11], [S304 @2026-12-11], [S305 @2026-12-11]. If those listings leave a gap, match parish, confession and year in the *Kirchenbuchverzeichnis* and use *Lagerort* and *Signatur* to identify the holder and reference [S306 @2026-12-11].

**Check the state-archive listings in Archion for Koblenz and Schaumburg-Lippe church books.** Under *Rheinland-Pfalz > Landeshauptarchiv Koblenz*, choose the listed district (*Kreis Altenkirchen*, *Kreis Neuwied* or *Landkreis Koblenz*) and then the parish [S365 @2026-12-12], [S367 @2026-12-12]. For Schaumburg-Lippe, open *Niedersachsen > Niedersächsisches Landesarchiv*. The Bückeburg holding *NLA BU S 8* includes Lutheran and Reformed books [S365 @2026-12-12], [S368 @2026-12-12].

**Browse Archion’s Mennonite books under the holding archive.** Open *Rheinland-Pfalz > Archiv der Mennonitischen Forschungsstelle* and choose the congregation or regional group. Check this listing for Danzig and the group *Westpr. Gemeinden* even though the archive is filed under Rheinland-Pfalz [S365 @2026-12-12], [S366 @2026-12-12].

**For a Mennonite congregation in Königsberg or Kreis Marienburg (West Prussia), also check the Geheimes Staatsarchiv Preußischer Kulturbesitz.** Browse *VIII. HA, EKB/M* by congregation and year. The archive describes a small set of books spanning 1766–1905. Verify the event type and years for the congregation’s own book [S399 @2026-12-12], [S400 @2026-12-12], [S401 @2026-12-12].

**For Protestant Württemberg parish books through 1875, go from Stuttgart’s archive catalogue to Archion.** CompGen and the archive direct church-book readers there [S294 @2026-12-11], [S295 @2026-12-11]. Browse under *Evangelisches Archiv Baden und Württemberg/Württemberg*, the former *Landeskirchliches Archiv Stuttgart* listing, and choose the parish and event year [S296 @2026-12-11], [S297 @2026-12-11].

**For Lutheran Hemmingen in Oberamt Leonberg, match the Ancestry citation to the parish book.** Family Locket’s marriage citation uses the *Taufen, Heiraten, Tote, Kommunikanten und Konfirmationen 1560–1901* group in the Württemberg Lutheran collection. Its family-table citation uses *Konfirmationen und Familienbuch 1808–1918* in the separate Württemberg family-table collection [S314 @2026-12-11]. Check the individual register’s dates within the group. In Archion under *Dekanat Ditzingen > Hemmingen*, start with the *Eheregister* section of *Mischbuch*, Band 4 (1825–1860), for a marriage in 1834. For family tables, check the separately listed *Familienregister* volumes [S315 @2026-12-11].

**For a Reformed Steinweiler baptism in 1783–1793, open Rohrbach bei Landau, Band 2.** CompGen’s 2022 family-book announcement reports a baptism gap for 1782–1793 [S241 @2026-12-11]. Archion lists a separate Steinweiler-only baptism volume, *Mikrofiche 2/1*, under the *Zentralarchiv der Evangelischen Kirche der Pfalz* [S245 @2026-12-11]. For 1782, check the baptism section of Band 1 and the Reformed Billigheim volume *F 6 Nr. 26*, which also includes Steinweiler entries [S244 @2026-12-11], [S246 @2026-12-11].

**For early Lutheran Minfeld, check the separate baptism and burial volumes.** Both begin in 1571. In Archion under *Bad Bergzabern > Minfeld*, use Band 1 for baptisms and Band 2 for burials. Check the date segments for the event type before interpreting a gap [S241 @2026-12-11], [S249 @2026-12-11], [S250 @2026-12-11].

**For a late-eighteenth-century Minfeld event, check the civil microfiches alongside the parish books.** CompGen reports French-period civil material from 1793 [S241 @2026-12-11]. Archion marks the profiles headed *Taufen 1793–1810*, *Trauungen 1790–1803* and *Bestattungen 1788–1802* as civil registers (*nur Standesamtsregister*) and lists no scans for them [S252 @2026-12-11], [S253 @2026-12-11], [S254 @2026-12-11]. Use the date spans to identify the fiches and verify the earliest act for each event type separately. Check *657,291 Minfeld* in the Personenstandsarchiv Rheinland-Pfalz holdings by event and year [S255 @2026-12-11].

**Find Röhrsdorf bei Dohna under *Röhrsdorf (b. Lockwitz)*.** In Archion’s *Kirchenbezirk Dresden*, open the combined baptism, marriage and burial books for 1571–1770 and 1764–1799. Check both volumes for an event in the 1764–1770 overlap [S195 @2026-12-11], [S196 @2026-12-11].

**For Großschönau in Upper Lusatia, search the parish books before the 1 January 1876 civil-registration changeover** [S414], [S416]. Use 1706 as the listed opening year for baptisms, marriages and burials, and log earlier events as a gap in the surviving parish books [S414], [S415]. Keep 1618 as the reported opening year of the missing volume, which CompGen attributes to Karl Fritz Engelmann [S414].

**Browse the Detmolder Kirchenbuchkartei by community, event and surname initial.** For the former Principality of Lippe, open the Landesarchiv NRW’s community list, then choose the file by event code (*G* births or baptisms, *H* marriages, *K* confirmations, *S* deaths or burials) and surname letter group [S225 @2026-12-11], [S226 @2026-12-11], [S227 @2026-12-11]. Log a miss as a card-index result. The list identifies communities with files, and within a listed community years, event types and surname groups can still be missing [S225 @2026-12-11], [S226 @2026-12-11]. Use the card’s parish and date as leads. After a hit or a gap, browse the parish’s books in Archion under *Archiv der Lippischen Landeskirche* and check the event and year at volume level [S225 @2026-12-11], [S226 @2026-12-11], [S228 @2026-12-11].

**For early Schnait baptisms, check the page sequence in *Mischbuch*, Band 1** [S324 @2026-12-12]. Estes reports entries from October 1562 through March 1564 and a break until 1570 [S417 @2026-12-12]. Check the dated pages on either side of the reported break before counting a miss.

**Check the reported 1609–1611 gap inside Beutelsbach’s baptism volume.** Archion lists *Taufregister*, Band 1, for 1571–1626 [S325 @2026-12-12]. Check the dated pages around the break reported in Estes’s account [S417 @2026-12-12]. If the volume skips those years, leave baptisms in the gap open even if the same family appears later. Check marriage and burial coverage separately.

**For Beutelsbach’s wartime gap, check the start year for each event type.** Use Archion’s *Mischbuch*, Band 2, for baptisms and marriages from 1646 and burials from 1649 [S206 @2026-12-11]. When the event falls within a gap, keep the event open [S205 @2026-12-11].

**Check Schneverdingen’s parish coverage by event.** In Archion under *Kirchenkreis Rotenburg > Schneverdingen*, start with baptisms in 1642, marriages in 1714 and burials in 1690 [S437 @2026-12-12], [S438 @2026-12-12]. The church archive’s inventory marks baptisms in 1644–1669 as incomplete even though Archion lists a volume spanning 1642–1684. Keep a baptism unresolved after a miss in that incomplete span [S438 @2026-12-12], [S439 @2026-12-12].

**For a Beutelsbach resident displaced to Schnait after the 1634 fire, check the Schnait burial book.** Estes describes a burial recorded at the place of refuge [S322 @2026-12-11]. In Archion under *Dekanat Schorndorf > Schnait*, open the *Totenregister* section (1616–1710) of *Mischbuch*, Band 2. Check the entry for evidence that it concerns the Beutelsbach resident [S326 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Enger DES query sends the historical subject’s name to CompGen. Clear the gate in `SKILL.md` before submitting it and omit living people’s details.

**Search CompGen’s Kirchenbuch Enger in DES** for Evangelical Lutheran burial entries from Enger, Kreis Herford, 1679–1908, including when a search in the local family book misses [S155 @2026-12-11], [S156 @2026-12-11]. Include spellings from the records in the DES query. According to the project’s reports, DES transcribed names letter for letter, and the compiler standardized names when building family groups for the OFB [S154† @2026-12-11], [S157 @2026-12-11]. Use the burial year and page to find the book under *Kirchenkreis Herford > Enger* in Archion and check the wording there [S157 @2026-12-11], [S158 @2026-12-11].

**Use Basil’s January 2024 Archion maps and their uMap companion to identify candidate archives.** Read a marker as at least one mapped book for the place, and its colour as the archive or regional church. District and postal-area counts show where books are concentrated. If the village has no marker, search under its serving parish. Confirm the parish, book type and years in the archive’s own list before drawing a conclusion about coverage [S132], [S133], [S134].

**Use FamGEN’s *Archion-Karte* to find candidate registers near a known locality.** In *Historische Schriften*, enter only the public town name. According to Rittmeier’s demonstration in the available transcript, build the list of nearby places and follow a church’s Archion link when one is shown [S624† @2026-12-18]. Use *Ortsregister anlegen* to create the list, then open *Archion-Karte* under *Ortschaften in der Nähe* [S625 @2026-12-18]. Check the serving parish for the event year and match the event type and year in Archion. Under *Kirchenkreis Rendsburg-Eckernförde*, check *Rendsburg Christkirche* separately from the military listings [S626 @2026-12-18].

**Route Schleswig church books by the serving parish and event year.** For North Schleswig, start with Rigsarkivet’s *Sønderjyske kirkebøger*, including for years under Prussian rule [S627 @2026-12-18]. For South Schleswig, check the relevant *Kirchenkreisarchiv* and the parish’s listing in Archion. For an entry before 1 January 1876, check whether Rigsarkivet has microfiche for that parish and read the reading-room access rules [S628 @2026-12-18]. Check the language in the entry itself. Nordkirche’s Nordhackstedt inventory flags a Danish entry from 1860 and a bilingual title page in marriage book 5.2 [S629 @2026-12-18].

**For Protestant parishes in the former eastern provinces, start under Berlin / Brandenburg.** Archion’s **Alle Archive** map is organised by present-day German states. Open **Evangelisches Zentralarchiv in Berlin** (EZAB), then use the province labels to choose the historical Kreis and parish [S132 @2026-12-11], [S135 @2026-12-11], [S136 @2026-12-11], [S137 @2026-12-11].

**For a Lutheran parish in present-day Lithuania that was in East Prussia, check the German catalogues.** Use Lithuanian Genealogy’s regional lead [S621 @2026-12-18] to check Archion’s *Berlin / Brandenburg > Evangelisches Zentralarchiv in Berlin > Kreis Memel (Provinz Ostpreußen)*. Match the congregation and parish office within the district [S622 @2026-12-18]. For a baptism in 1830–1841 at *Memel, St. Johannis - 1. Pfarrstelle*, check *Namensverzeichnisse Taufen 1830–1841* for a locator and verify any hit in the separately listed *Taufen 1830–1841* [S623 @2026-12-18].

**Check the EZAB’s holdings when Archion has no image.** Archion shows most of the EZAB’s church books, but some listings provide metadata alone. Check the archive’s inventory and reading-room access for that parish and volume [S132 @2026-12-11], [S136 @2026-12-11], [S137 @2026-12-11]. If the volume is absent from the archive’s holdings, read its *Provinzen und Bestände* guide for documented wartime losses and copies held elsewhere before recording a loss [S138 @2026-12-11].

**For Protestant Königsberg and Samland, check the Berlin archive’s parish-register duplicates.** In the Geheimes Staatsarchiv Preußischer Kulturbesitz, browse *VIII. HA, EKB* for the congregation and year. The incomplete series spans 1800–1874 and includes the city, Landkreis Königsberg and Kreis Fischhausen [S399 @2026-12-12], [S400 @2026-12-12]. Use the *Königsberger Kirchenbuchkartei* (*VIII. HA, B 23*) for baptisms and marriages in city congregations in 1826–1874. For burials, earlier years and Samland parishes outside the city, check the duplicate inventory directly [S400 @2026-12-12].

**Check the Berlin archive’s separate Jewish and Dissenter registers.** For the Geheimes Staatsarchiv Preußischer Kulturbesitz, start with *VIII. HA, J 1* for Berlin and the relevant *VIII. HA, J 2* series for Königsberg, Stettin or Wreschen. Use the court or locality in the description and check the volume dates. The surviving holdings are fragmentary [S399 @2026-12-12], [S400 @2026-12-12], [S401 @2026-12-12].

**Check Archion’s publication limits against the book profile.** A volume can have a longer date range in the catalogue than it does in the viewer. Check the profile for a partial release, then record the dates visible online. For the withheld years, check the holding archive’s own access rules [S132 @2026-12-11], [S139 @2026-12-11].

**Find Matricula books by locality.** Use **Search for Places** with the parish town. If the place search misses, browse **Fonds** by country, holding archive and parish. Leave the date filter broad for the first pass and inspect the full parish book list, including additional pages. Narrow by register type or year once you know which book you need [S98 @2026-11-22], [S101 @2026-11-22], [S102 @2026-11-22], [S103 @2026-11-22], [S126 @2026-11-22].

**Follow the parish link in a Bavarian GenWiki locality article when one is listed.** In *Genealogische Quellen*, use the Matricula link for a Catholic parish in Augsburg or Eichstätt, or the Archion link for a Protestant parish [S391 @2026-12-12], [S395 @2026-12-12]. If the article has no usable link, open the relevant diocesan or regional church catalogue directly and check the serving parish, event type and year [S392 @2026-12-12], [S393 @2026-12-12], [S394 @2026-12-12].

**Jump to the event section in an Augsburg book on Matricula.** Use the baptism, marriage or death section link when listed. In a combined *THS* book, open the book icon and check *Nutzerkommentare* for the start page of the marriage or death section [S551 @2026-12-12], [S552 @2026-12-12], [S553 @2026-12-12]. Check the book contents for additional chapters such as vaccination lists, lists of priests or parish chronicles. Use the displayed page number or the separate chapter listing [S551 @2026-12-12], [S552 @2026-12-12], [S554 @2026-12-12].

**Read the parish description above the Regensburg volume list.** According to CompGen’s release report, it can list the localities served by the parish [S572† @2026-12-12]. The descriptions generally draw on the 1997 diocesan directory. Use a locality’s affiliation there as a lead and establish the parish for the event year before choosing a volume [S573 @2026-12-12].

**For Catholic registers of Moosbach in the Upper Palatinate, open *Moosbach (Oberpfalz)* under *Regensburg, rk. Bistum* in Matricula** [S307 @2026-12-11], [S308 @2026-12-11]. The same archive lists *Moosbach (Niederbayern)* separately [S308 @2026-12-11]. For the earliest listed coverage in the Oberpfalz series, start in 1698 with *Moosbach_Leuchtenberg001* for baptisms, *Moosbach_Leuchtenberg006* for marriages and *Moosbach_Leuchtenberg007* for burials [S309 @2026-12-11].

**Browse *Limburg, r.k. Bistum* on Matricula for church books and civil registers.** According to CompGen’s release report, the portal carries both series [S565† @2026-12-12]. Browse the diocesan locality list under the parish names in use around 1920. Use the *K* prefix for church books and *Z* for *Zivilstandsregister* [S566 @2026-12-12].

**For a birth, marriage or death in a covered Nassau locality from 1818 to September 1874, check the *Zivilstandsregister* across confessions.** The state required clergy of the local majority confession to register residents of all confessions. Check the locality itself under *Ortsgemeinde* for a catalogued civil series where the place had no church of its own [S566 @2026-12-12].

**Check Limburg’s Matricula publication windows before logging a miss.** The portal withholds the latest 120 years of baptisms or births and 100 years of confirmations, marriages and deaths. Apply these windows to online access and consult the diocesan archive’s rules separately for other access [S566 @2026-12-12].

**Check where the images end in a Limburg volume.** The 2005 filming stopped at 1900 for baptisms, 1920 for marriages and 1960 for deaths. When the catalogue dates extend beyond those cutoffs, check the viewer’s last dated entry and log unshown years as an image coverage gap [S566 @2026-12-12].

**Browse *Mainz, rk. Diözese* on Matricula for parishes within the present-day diocesan boundary.** Use the historical locality name and the church dedication, then select the event and year in the parish’s volume list [S578 @2026-12-12].

**For a Mainz register missing on Matricula, check the diocesan archive’s *Kirchenbuch-Digitalisierung* page.** According to CompGen’s launch report, the list of parishes with digitized books and the set of scans published on Matricula track different stages [S577† @2026-12-12]. Check the archive’s updated list for the parish and Matricula for the specific volume [S579 @2026-12-12], [S578 @2026-12-12]. Check whether the book could still be awaiting transfer, digitisation or release. The publication project covers closed books still in church ownership that can be digitised safely and whose protection periods have expired [S580 @2026-12-12].

**For Catholic registers in the Diocese of Essen, follow the parish link into the diocesan viewer.** Use *Essen, r.k. Bistum* on Matricula to find the parish and follow its link, or start at the Bistumsarchiv’s *Kirchenbuchportal*. Check the diocesan volume list for the event and year [S289 @2026-12-11], [S290 @2026-12-11], [S291 @2026-12-11].

**For an Essen register missing online, check the diocesan archive’s holdings list.** If the archive holds the book, check the archive’s digitisation notices and log any remaining online access gap. If the parish is absent from the archive’s inventory, check whether the books stayed with the parish [S289 @2026-12-11], [S290 @2026-12-11], [S292 @2026-12-11].

**Check Essen’s publication and reading-room limits separately.** For online publication, count 120 years from the last baptism or 100 years from the last marriage or death, as applicable to the book [S589 @2026-12-12], [S590 @2026-12-12]. The archive’s FAQ gives a protection period of 40 years after the death for individual death entries and bars personal inspection of books containing entries younger than 100 years [S591 @2026-12-12].

**For an early Catholic entry in Duisburg-Mitte, start with the 1622–1710 Liebfrauen volume.** Follow *Duisburg-Mitte, Liebfrauen* from Matricula into the diocesan portal and check the volume for baptisms, marriages and burials [S589 @2026-12-12], [S592 @2026-12-12], [S599 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Essen-Werden marriage query sends the entered family or spouse names to FaZiT. Clear the gate in `SKILL.md` before submitting it and omit living people’s details.

**Search FaZiT’s *Familien in Essen-Werden* by family or spouse name.** Use the marriage date and spouses from a hit to locate the register entry. The database covers selected families whose supporting materials were collected and cleared for publication. Keep the marriage search open after a miss [S589 @2026-12-12], [S593 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: export --> A WGfF DigiBib download copies the selected transcription, including the names and events it records, from WGfF to the user’s device. Clear the gate in `SKILL.md` before saving if anyone named may be living and keep the file local.

**For an Essen church-book transcription, check WGfF’s members’ *DigiBib*.** Match the parish, confession, event and years. Look for an *Abschrift* (*AB*) or *Verkartung* (*VK*) and download the matching item if offered. Use the transcription to locate the register entry [S589 @2026-12-12], [S594 @2026-12-12], [S595 @2026-12-12].

**For a Catholic Hattingen register, go straight to the Essen diocesan catalogue.** Hattingen lay in the Prussian Province of Westphalia, outside the WGfF’s Rhine Province *Nachweise* [S435 @2026-12-12], [S436 @2026-12-12], [S422 @2026-12-12]. Use the parish links in Matricula’s *Essen, r.k. Bistum* listing for Blankenstein, Niederwenigern or Hattingen’s St. Peter und Paul [S290 @2026-12-12].

**For Catholic parish books held by the Archdiocese of Cologne, open its Digitales Archiv.** Expand the locality under *Kirchenbücher* and use the eye icon to open the book in the DFG-Viewer. If the icon is missing, read *Bemerkung* for the access status [S289 @2026-12-11], [S293 @2026-12-11].

**For church books in the Landesarchiv NRW’s Rhineland holdings, start with Kurt Baltus’s WGfF Aachen PDF.** According to CompGen, it provides volume permalinks [S316† @2026-12-11], [S317 @2026-12-11]. Search the PDF by locality or parish, match confession, event type and year, then follow the listed permalink. Check *PA 1101* for local-court and mayoral-office holdings or *PA 1102–1106* for the Aachen, Bonn, Düsseldorf, Elberfeld and Köln court districts. Record the volume reference and check image access at item level [S318 @2026-12-11], [S217 @2026-12-11].

**Use the Rhineland shelfmark prefix to choose a fonds, then check the register version.** In the Landesarchiv NRW catalogue, open *Personenstandsarchiv Rheinland > Kirchenbücher > 6.1.1 Erst- und Zweitschriften* [S617 @2026-12-12]. Use *BA* for *PA 1101* and look under the mayoral office or local court. For the regional courts, use *LA* for Aachen (*PA 1102*), *LB* for Bonn (*PA 1103*), *LD* for Düsseldorf (*PA 1104*), *LE* for Elberfeld (*PA 1105*) and *LK* for Köln (*PA 1106*) [S318 @2026-12-12], [S217 @2026-12-12]. According to CompGen’s report, republished in its forum, the BA deposits are mostly first copies and the regional court deposits mostly duplicates [S616† @2026-12-12], [S617 @2026-12-12]. Use the volume description and opening pages to identify the version.

**Browse *6.1.2 Duplikate* for the right-bank Rhineland church-book duplicates.** In Landesarchiv NRW, Abteilung Rheinland, choose *PA 1201–1214* by historical *Amtsgericht*, then match the locality, confession and year. Check separate Jewish or dissenter listings where relevant. Use the volume’s own dates and scan status to judge coverage [S570 @2026-12-12], [S571 @2026-12-12].

**Use Baltus’s edition codes to find a separate church-book index.** According to CompGen, some earlier PT-Verlag discs include extra finding aids [S316† @2026-12-11], [S317 @2026-12-11]. In the PDF, *PT m.Vk.* flags a card index or structured transcription and *PT (NI)* a name index. Copy the edition number and check the separate *Verkartungen auf CDs und DVDs* list before looking for a library or secondhand copy of that edition. Use the resulting locator to find the register entry [S318 @2026-12-11], [S321 @2026-12-11].

**Look up the serving parish in Band 2.1 of the online Thorey–Geis *Nachweise*.** Use the parish from Band 1 (section 4) to find its church-register holdings, family books and structured transcriptions (*Verkartungen*) [S421 @2026-12-12], [S425 @2026-12-12].

**Use the WGfF’s *Nachweise* alongside the Baltus PDF** [S319 @2026-12-11], [S320 @2026-12-11]. According to CompGen’s instructions, the locality list also gives disc references and *Portale* leads to the provider’s archive page [S316† @2026-12-11], [S317 @2026-12-11]. Use the provider indicated in the listing, then find the individual volume there by parish, event type and year.

**Check the Thorey–Geis print edition before choosing a part.** In the 1998 edition, use Part 2 for settlements and their serving parishes and Part 1 for church-register holdings, family books and structured transcriptions [S421], [S423]. In the 2003 edition, use Band 1 for the locality and parish and Band 2 for holdings. Within Band 2, use Part 3 for civil-register listings in the parts of the former Rhine Province now in Rheinland-Pfalz and Saarland [S421], [S424].

**Browse *Bamberg, rk. Erzbistum* on Matricula for Catholic baptisms, marriages and burials through 1875.** Choose the parish or curacy under its *Schematismus* spelling. Check the dates and image access for the event section itself. The parish catalogue’s overall date span can include indexes that run later than the entries [S207 @2026-12-11], [S208 @2026-12-11], [S210 @2026-12-11], [S211 @2026-12-11].

**Check Bamberg’s *Pfarrbücherverzeichnis* when the needed year is missing on Matricula.** Browse the diocesan archive’s directory by parish initial and check the date range for the event type. For a listed year without a Matricula scan, check the digital register copies in the archive’s reading room [S207 @2026-12-11], [S208 @2026-12-11], [S212 @2026-12-11], [S213 @2026-12-11].

**Use the Matricula camera link to open the book's images.** If you cannot open the images, save the book's archival identifier and check the holding archive's catalogue for access or another copy. A listing alone establishes neither online access nor the reason images are unavailable [S101 @2026-11-22], [S103 @2026-11-22], [S126 @2026-11-22].

**Check the confession and record type of a Matricula fonds.** For Protestant military church books, check the Evangelical Church in the Rhineland's Boppard archive listing for the Koblenz and Cologne garrisons [S101 @2026-11-22], [S105 @2026-11-22].

**Look for a parish book's own name index before scanning images in order.** Check the first and last images for a surname index and the parish list for a separate *Namensregister* covering the event. Use the page or folio it gives to reach the entry. If the index misses, browse the relevant event and year in the book [S101], [S103], [S104].

**Check Staatsarchiv Leipzig fonds 21962 for a missing church book.** In *Familiengeschichtliche Sammlungen des Reichssippenamtes, Kirchenbücher*, look under the historical region and district for the parish and years. Record the item reference and the form consulted. The fonds includes original books, small-format films and bound paper copies made from the films. Cite a bound copy as a reproduction from film [S152 @2026-12-11], [S153 @2026-12-11].

**For Starkenburg and Oberhessen, check the HfV church-book duplicates.** In the Hessische familiengeschichtliche Vereinigung’s public *Kirchenbuchduplikate* list, match the parish and confession. Use its members’ area link for the listed books in the 1808–1875 span and classify the image as a duplicate (section 7) [S140 @2026-12-11], [S141 @2026-12-11].

**Browse Darmstadt’s *C 11* church-book duplicates in Arcinsys.** For Starkenburg and Oberhessen, choose *HStAD C 11* and match the locality, confession, event and year [S555 @2026-12-12], [S561 @2026-12-12]. Follow a *Verweis* to the parish for the relevant confession [S563 @2026-12-12]. At item level, use *Digitalisate öffnen* where shown and record the full reference of the duplicate [S562 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The card-index query sends the historical subject’s name to the HfV members’ area. Clear the gate in `SKILL.md` before submitting it and omit living people’s details.

**Look for HfV church-book card indexes.** Check its *Karteien* list for a collection covering the locality, then search the digitised cards in the members’ area by the main name on the card. Use the card to locate the underlying register. Check the card collection’s own parish and date coverage before interpreting a miss [S140 @2026-12-11], [S142 @2026-12-11].

**Look for civil registers from the Napoleonic period in covered Hessian localities.** In Arcinsys, check Marburg’s *HStAM 315 z* for originals from Niederhessen and *HStAM Protokolle* for duplicates from Oberhessen, both listed for 1808–1813 [S555 @2026-12-12], [S559 @2026-12-12]. For images from the Kingdom of Westphalia, also browse by locality in FamilySearch collection 1768560. Check volumes filed under a confession for civil registrations [S560 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Gatermann index query sends the historical subject’s surname and any locality or other search details entered to JewishGen. Clear the gate in `SKILL.md` before submitting it and omit living people’s details.

**Search JewishGen’s *Hessen Gatermann Index* for covered localities.** Use the Germany Database and check the index’s district and year coverage before interpreting a miss. Follow the image link from a surname or town hit [S555 @2026-12-12], [S557 @2026-12-12]. For a gap, browse Wiesbaden’s *HHStAW Abt. 365* in Arcinsys by locality and register type. Check the archive’s *Jüdische Standesregister* guide for separate holdings, including Darmstadt’s *C 12* and Marburg’s *Protokolle* [S558 @2026-12-12].

- **Hesse: open the civil-register second copies in Arcinsys Hessen.** The digitised Personenstandsnebenregister (the registry offices' second copies, now archive holdings) sit under Staatsarchiv Marburg > H Personenstandsarchiv Hessen, holdings HStAM 900–926. [S44 @2026-11-19]

  - A thumbnail beside the archival reference marks a digitised volume. Open it with 'Digitalisate öffnen' or in the DFG-Viewer. LAGIS lists the online volumes by registry office. [S44 @2026-11-19]

  - In January 2026 volumes were online up to births of 1900, marriages of 1930 and deaths of 1965; the death cut-off follows a 60-year rule (§ 9(2) sentence 3 HArchivG). [S44 @2026-11-19], [S64 @2026-11-19] So wartime deaths (1939–45) normally fall inside the online range and births after 1900 normally do not. Deaths up to 1980 were available on application, with a user form, to the Hessisches Staatsarchiv Marburg. [S64 @2026-11-19] Before you plan a request, check the archive's current cut-off and confirm coverage for the specific volume.

  - A missing thumbnail means the volume is not yet digitised or not yet cleared for publication, not that it is lost. [S44 @2026-11-19]
  - Check other Länder on their own official sites.

  **If the LAGIS map has no register link, go straight to the Arcinsys district holdings.** Find the historical office under the relevant district, then choose the event type and year [S402 @2026-12-12], [S44 @2026-12-12]. For Lorch am Rhein, start under *Rheingau-Taunus-Kreis*, fonds *HStAM 919*, which includes the former Rheingaukreis [S407 @2026-12-12], [S408 @2026-12-12].

  **Check both locations for a Hessian name index.** Look for a *Namensverzeichnis* at the end of the relevant annual volume [S402 @2026-12-12]. Also check separate listings for the office and event type in Darmstadt, Kassel and Frankfurt [S410 @2026-12-12], [S411 @2026-12-12], [S406 @2026-12-12]. Carry the office, year and entry number or page from the index to the full act.

  **Browse FamilySearch’s Hessian death registers and index volumes where listed.** In *Germany, Hesse, Civil Registration, 1874–1927* (1921142), select **Browse All Images** and choose the district. Look for the historical Standesamt, registration year and any death index volume. Use the index to locate the act. For a district, office or year missing from this collection, continue in Arcinsys [S504 @2026-12-12], [S506 @2026-12-12], [S507 @2026-12-12], [S44 @2026-12-12].

  **For deaths registered at Buchenau in the former Kreis Hünfeld, browse under *Fulda, Landkreis*.** In Arcinsys, choose *HStAM 904* and the Standesamt Buchenau death duplicate for the registration year. Use *Nr. 609* for 1906 [S504 @2026-12-12], [S508 @2026-12-12], [S509 @2026-12-12].

  **Distinguish digitisation from public access in Arcinsys.** The first Hessian project covered births through 1900, marriages through 1930 and deaths through 1980. Use those years to identify the project’s scope, then check the specific volume’s listing and public scan separately [S402 @2026-12-12], [S409 @2026-12-12], [S44 @2026-12-12].

  **Check the archive’s access guidance when a Hessian marriage duplicate is unavailable** [S402 @2026-12-12], [S44 @2026-12-12]. If the volume opens with pages missing in the DFG-Viewer, check page-level protection. The archive reviews marriage duplicates for information affecting third parties and releases withheld pages when their protection period expires [S44 @2026-12-12].

  **If a Hessian marriage scan is unavailable, browse the earlier duplicates.** Look for the bride’s parents’ birth entries and their marriage entry, as in the Neu-Isenburg example reported by CompGen [S339† @2026-12-11]. In LAGIS, select the Standesamt and register type for each earlier event and check whether an online volume covers its year [S340 @2026-12-11]. Keep the target marriage image on the search list.

  **Privacy gate:** <!-- privacy-gate: third-party-tool --> The Hessian civil-register query sends the subject’s name and any relative names, places or dates entered to Ancestry. Clear the gate in `SKILL.md` before submitting it and keep details of anyone who may be living local until cleared.

  **Search Ancestry’s selected Hessian civil-register collections.** On Ancestry’s *Hessen* page, choose births (61117), marriages (61118) or deaths (61119) and check the office and date coverage [S555 @2026-12-12], [S556 @2026-12-12], [S564 @2026-12-12]. Carry the Standesamt, registration year and act number from a hit into Arcinsys. Open the corresponding duplicate, where available, under *Staatsarchiv Marburg > H Personenstandsarchiv Hessen* in Neustadt [S44 @2026-12-12].

  **Privacy gate:** <!-- privacy-gate: third-party-tool --> The Hesse birth or marriage query sends the child’s or spouses’ names and any relative names, places or dates entered to MyHeritage. Clear the gate in `SKILL.md` before searching and keep details of anyone who may be living local until cleared.

  **Search MyHeritage’s Hesse birth or marriage index** for selected communities in present-day Hesse. Use *Germany, Hesse Birth Index, 1874–1911* (10816) for the child’s birth details and the mother’s names, address and named spouse. Record the informant separately and verify the stated relationship. Use *Germany, Hesse Marriage Index, 1849–1931* (10817) for the marriage date and each spouse’s age or birth details, residence, occupation and parents where recorded [S376 @2026-12-12], [S385 @2026-12-12], [S386 @2026-12-12]. If the index omits the office or the image, check Arcinsys by historical Standesamt, register type and year [S44 @2026-12-12].

  **Use the bride’s residence as a first lead for a Hessian marriage with an unknown place.** Beidler suggests starting there [S376]. If the search misses, check the groom’s residence and any documented ceremony place. Where the 1875 Reich law or the original BGB applies, either partner’s residence could qualify, and another office could act with authorization [S387], [S388].

  **Privacy gate:** <!-- privacy-gate: third-party-tool --> The Hesse death query sends the deceased person's name and any birth or death dates and places entered to MyHeritage. Clear the gate in `SKILL.md` before searching and omit living relatives' details.

  **Search MyHeritage’s Hesse death index** (*Germany, Hesse, Deaths*, collection 11007) for selected communities in present-day Hesse, 1848–1990. Open the entry image when available and extract the birth and death dates and places and the names of parents, including the mother's birth surname, where recorded. If the office or year is absent, return to the archive's Standesamt and volume search above [S117 @2026-11-22], [S118 @2026-11-22].

- **North Rhine-Westphalia: check the Landesarchiv NRW's second registers before writing to a Standesamt or municipal archive.** Marriages 1874/1876–1899 and deaths 1874/1876–1938 are digitised; coverage is partial and growing, and birth registers are not on the list. Start from the Landesarchiv's [Digital family research](https://www.archive.nrw.de/en/landesarchiv-nrw/geschichte-erfahren/familienforschung/digital-family-research) page. Westphalia-Lippe registers open through the archive.nrw.de search; Rhineland volumes (PA 3102 marriages, PA 3103 deaths) open through the department's online pages. [S50 @2026-11-19], [S51 @2026-11-19]

  - **Search the name index by birthplace, not only by surname.** The MyHeritage index of these registers is searchable in the Schlagwortsuche (keyword search) of the Archivportal NRW (archive.nrw.de). It holds the names and, where recorded, the birth date and birthplace of the people named on each certificate. Certificates are titled `Todesfall <name>`, so pair `Todesfall` with a place or region of origin (`Todesfall Pommern`, `Todesfall Kolberg`) to find migrants from the eastern provinces who died in Westphalia. Narrow the results with the Laufzeit (date range) filter, which uses the death date. [S52 @2026-11-19], [S53 @2026-11-19], [S54 @2026-11-19]

  - So far only death registers (1874/76 to June 1938) of Regierungsbezirk Münster are indexed: Kreise Ahaus, Beckum, Borken, Coesfeld, Lüdinghausen, Landkreis Münster, Recklinghausen, Steinfurt, Tecklenburg and Warendorf; Städte Bocholt, Bottrop, Gelsenkirchen, Gladbeck, Münster and Recklinghausen; and Isselburg. Marriage registers (1874–1899) and other districts are to follow; check the [current list](https://www.archive.nrw.de/landesarchiv-nrw/geschichte-erfahren/familienforschung/familienforschung-digital/indexdaten-zu-den). The image link opens the register without marking the name, so find the certificate and read all of it. [S52 @2026-11-19], [S53 @2026-11-19]

  **Compare the name-index and scan lists by finding aid and record type.** The archive adds name data in stages [S52 @2026-12-11], [S53 @2026-12-11]. For example, the name-index list marks *P 9/4* (Kreis Borken) *S* for deaths, while the scan list marks it *H, S* for marriages and deaths [S52 @2026-12-11], [S167 @2026-12-11]. When the name search misses or the series lacks the relevant index code, browse the available scans by Standesamt and year.

  **Browse Westphalia-Lippe death duplicates by district, office and year.** In the Landesarchiv NRW’s *Digitalisate Westfalen-Lippe* list, choose an *S* listing under Detmold (*P 3*), Arnsberg (*P 6*) or Münster (*P 9*), then open the historical Standesamt’s annual volume [S97 @2026-12-12]. Check the volume description for a *Namensverzeichnis*. If the scan includes the name list, use its entry number to find the act. If the list is absent, browse the dated entries [S504 @2026-12-12], [S505 @2026-12-12].

  **Privacy gate:** <!-- privacy-gate: third-party-tool --> The Archivportal NRW query sends a deceased subject’s name and any dates or places entered to the Landesarchiv NRW portal. Clear the gate in `SKILL.md` before submitting it and omit living people’s details.

  **Search Archivportal NRW for a Westphalian death by name.** Enter `Todesfall` and the deceased person’s name in *Schlagwortsuche* [S52 @2026-12-11], [S53 @2026-12-11]. In *Archiv*, select Landesarchiv NRW, Abteilung Ostwestfalen-Lippe. Set *Laufzeit* to the possible death dates [S52 @2026-12-11], [S238 @2026-12-11].

  **Read *Rolle* before assigning the death to a person.** Match *Verstorbene Person* to the deceased. A keyword hit can combine words from different people’s names [S52 @2026-12-11]. Treat *Anzeigende Person* (reporting person) and *Sonstige Person* (other named person) as leads to that person’s appearances in other entries [S52 @2026-12-11], [S53 @2026-12-11].

  **Privacy gate:** <!-- privacy-gate: third-party-tool --> The deceased person's search name and any birth or death dates and places entered go to MyHeritage. Clear the gate in `SKILL.md` before submitting the query and leave out living relatives' details.

  **Search MyHeritage's separate collection** *Germany, North Rhine-Westphalia, Deaths 1874-1938* (10864) for civil deaths in that span [S87 @2026-11-20], [S88 @2026-11-20]. Use a hit to identify the Standesamt, registration year and certificate number, then verify the date of death on the register image [S88 @2026-11-20], [S89 @2026-11-20]. Coverage is incomplete, so on a miss check the Landesarchiv's holdings for the office and year and browse the volume if available [S88 @2026-11-20].

  **Use collection 10864 for Arnsberg, Detmold and Münster deaths.** Its district coverage differs from the archive's keyword index above. Check the specific Standesamt and year in the archive holdings when the commercial index misses [S111 @2026-11-22], [S117 @2026-11-22], [S114 @2026-11-22].

  **Include Düsseldorf and Köln in the same death-index search.** Collection 10864 covers many Standesämter in those districts [S127 @2026-12-11], [S128 @2026-12-11]. If the index misses, continue in the PA 3103 volumes below [S97 @2026-12-11].

  **Privacy gate:** <!-- privacy-gate: third-party-tool --> The Cologne query sends historical subjects’ names and any dates, places or roles entered to CompGen’s DES. Clear the gate in `SKILL.md` before submitting it and omit living people’s details.

  **Search CompGen’s Köln Sterbeurkunden by name and role.** Search for people mentioned in a death certificate as well as the deceased. Read *Rolle* (role) before assigning the death to a person, then use the certificate number and date to look for the scan in the Digitales Historisches Archiv Köln [S129 @2026-12-11], [S130 @2026-12-11], [S131 @2026-12-11]. CompGen reported completing 1859 within the 1833–1938 project. Check the indexed years and offices before interpreting a miss [S129 @2026-12-11].

  **If a Cologne DES hit has a blank image, browse the archive’s duplicate volume.** Log the blank as an image-access gap in DES. According to CompGen’s 2022 report, some DES images were blank, and the author suggests using the indexed certificate number to recover the act at the archive [S418† @2026-12-12]. Carry the Standesamt, registration year and certificate number from the hit [S130 @2026-12-12]. In the Digitales Historisches Archiv Köln, open *Archivgut des Landesarchiv NRW* and expand the branch if needed [S419 @2026-12-12], [S420 @2026-12-12]. Choose *LAV 2 NRW R Zivilstandsregister* for 1833–1875 or *LAV 1 NRW R Personenstandsregister* for 1876–1978 and check the office’s death volume for the year and act number [S419 @2026-12-12], [S420 @2026-12-12]. Cite the duplicate under the Landesarchiv NRW reference shown with the scan [S419 @2026-12-12].

  **Browse Rhineland deaths by registry office in PA 3103.** For Düsseldorf or Köln districts, open the alphabetic group containing the Standesamt and choose the year. For a closed office, check its successor office's group. For a volume missing from the sequence, check the *Nachträge* (additions) [S112 @2026-11-22], [S115 @2026-11-22].

  **Use the pre-reform Standesamt to choose the PA 3103 group.** The alphabetical order reported by CompGen [S189† @2026-12-11] follows the offices active before the municipal reforms of the 1960s and 1970s. Check Ruhrort under Duisburg-Nord and Rheinhausen under its own name [S115 @2026-12-11].

  **Look for the annual name list at the end of the PA 3103 volume.** When a Standesamt’s year spans several books, start at the end of the last one [S115]. According to CompGen, the 2022 online release omitted the annual lists [S496†]. If the scans omit the list, browse the entries by year and office.

  **Check municipal and district indexes separately from PA 3103.** According to CompGen, local archives sometimes publish these indexes as scans or transcriptions [S496† @2026-12-12]. For Ratingen and the surrounding offices, open the Stadtarchiv’s *Vorhandene Personenstandsregister und Online-Übersichten* and choose the CSV by office, event and listed years [S499 @2026-12-12]. Use the index to locate the entry and check the version of the register you open.

  **Privacy gate:** <!-- privacy-gate: third-party-tool --> The deceased spouses' names and any birth or marriage dates and places entered go to MyHeritage. Clear the gate in `SKILL.md` before submitting the query and leave out living relatives' details.

  **Search MyHeritage's NRW marriage index** (*Germany, North Rhine-Westphalia Marriages, 1874-1899*, collection 20726) for civil marriages, including those in the Münster, Detmold and Arnsberg districts [S93 @2026-11-21], [S94 @2026-11-21], [S95 @2026-11-21]. Use a hit to find the register image and read the spouses' birth dates and places, the marriage date and place, and the names of parents and witnesses where recorded [S93 @2026-11-21], [S94 @2026-11-21]. If the name search misses or you cannot open the image, browse the Landesarchiv NRW's digitised marriage registers by Standesamt and year [S97 @2026-11-21].

  **For Rhineland marriages through 1899, browse PA 3102 by Standesamt and year.** In *Digitalisate Rheinland*, open the alphabetical range for the pre-reform office. The published ranges run from Aachen through Zweifall. Check the office range and the separate *Nachträge* list for a missing volume [S97 @2026-12-11], [S190 @2026-12-11].

  **For Rhineland marriages from 1900 through June 1938, check PA 3102 reading-room access.** The online cutoff reported by CompGen [S189† @2026-12-11] still applies to the archive’s PA 3102 publication, which ends at 1899. Log a later missing scan as a publication gap and check whether the specific volume is available in the Abteilung Rheinland reading room in Duisburg. Individual volumes can have access restrictions [S190 @2026-12-11], [S191 @2026-12-11].

  **For Westphalia-Lippe marriage duplicates, use the Personenstandsarchiv Westfalen-Lippe in Detmold.** In *Digitalisate Westfalen-Lippe*, choose Regierungsbezirk Arnsberg, Detmold or Münster, then the Kreis or city listing marked *H* for marriages. Browse the historical Standesamt and year for records through 1899 [S192 @2026-12-11], [S97 @2026-12-11].

  **Set the search window by the locality's jurisdiction.** For a marriage before 1876 in a Prussian locality, include 1 October 1874 through 31 December 1875 in the Standesamt search. For a locality then in Lippe, use 1 January 1876 as the series start [S96].

**Privacy gate:** <!-- privacy-gate: export --> The Langenfeld PDF download saves the archive’s index, including the names and event details it contains, from Stadtarchiv Langenfeld to the user’s device. Clear the gate in `SKILL.md` before saving if anyone named may be living and keep the PDF local.

**Search Stadtarchiv Langenfeld’s name-index PDFs locally.** On *Digitale Personenstandsbücher*, choose the *Namensregister* for births, marriages or deaths. Use the registration year and entry number from a hit to find the full act in the annual *Erstschrift* listed below the indexes. For 1810, open the combined *Sammelband* [S534 @2026-12-12], [S535 @2026-12-12], [S536 @2026-12-12].

**Check Langenfeld’s annual volumes beyond the name index’s last year.** The volume list includes 1915 births, 1945 marriages and 1995 deaths beyond the corresponding PDF cutoffs [S535 @2026-12-12]. If the next register year has no scan link, log an online access gap and recheck from the second quarter, the earliest window the archive gives for the following year’s scans [S534 @2026-12-12], [S535 @2026-12-12].

**For a Langenfeld (Rheinland) event before 1810, open Uwe H. Boelken’s church-book compilations.** Under *Digitale Personenstandsbücher*, choose Lutheran Reusrath (1656–1809), Catholic St. Barbara in Reusrath (1672–1809) or Catholic St. Martinus in Richrath (1659–1809) according to the place and confession. Use the compilation to identify the parish entry to look for [S534 @2026-12-12], [S535 @2026-12-12].

**Use Stadtarchiv Arnsberg’s *Transkripte* as name indexes.** Select the event and historical office. For Arnsberg, use births and deaths 1874–1890 and marriages 1874–1899. For Neheim, use births and deaths 1874–1889 and marriages 1874–1899, and check the combined 1874–1879 index under *Geburten* for all three events. For Hüsten, use the two marriage indexes for 1874–1885 and 1886–1894. Carry the office, year and register number into the volume search [S487 @2026-12-12], [S488 @2026-12-12].

**Check Arnsberg’s volume inventories beyond its transcribed years.** In *Übersichten: Verfügbare Urkunden-Register*, choose the event inventory and read the historical office and volume reference. Check historical names such as Hüsten-Land and Neheim-Hüsten. For the locality Hachen, start under Hüsten through 1887 and check Stadtarchiv Sundern under Hachen from 1888 [S487 @2026-12-12], [S488 @2026-12-12], [S489 @2026-12-12].

**Check the Arnsberg-area duplicate scans by event and office.** In *Digitalisate Westfalen-Lippe*, open *P 6/2 Standesämter im Landkreis Arnsberg* for the listed marriages and deaths. Use the office links on Stadtarchiv Arnsberg’s *Personenstandsarchiv* page as a second way into the holdings. Verify the volume’s year range and image access before counting a miss [S487 @2026-12-12], [S488 @2026-12-12], [S97 @2026-12-12].

**Browse Düsseldorf’s municipal first copies in *Archive in NRW*.** According to CompGen, the first copies are listed in Bestand 7 [S346† @2026-12-12]. Open the city archive’s portal page and choose the historical Standesamt and register type [S347 @2026-12-12], [S348 @2026-12-12], [S350 @2026-12-12]. Check the city’s holdings table by office and event. Its start years include 1798 for Oberkassel (Heerdt) and 1810 for Düsseldorf-Mitte [S349 @2026-12-12].

**Treat Düsseldorf’s online release dates as scan cutoffs.** The city announced a partial release, as reported by CompGen [S346† @2026-12-12]. Its scan limits were births through 1876, marriages through 1899 and deaths through 1938 [S347 @2026-12-12]. For a year outside that release, check the Stadtarchiv’s holdings table and reading-room access for the specific office and event type [S349 @2026-12-12].

**Browse Düsseldorf’s separate name indexes even when the certificate image is outside the release.** According to CompGen, the name indexes were digitised separately [S346† @2026-12-12]. In Bestand 7, open *7-0-6 / Standesamtsregister: Namensregister* and choose the Standesamt. Check *Laufzeit* for the years and *Inhalt* for the events covered, then open the index image and carry the register locator into the search for the full entry [S350 @2026-12-12].

- **Baden 1810–1870: open the Standesbücher.** From 1 January 1810 the clergy, and the rabbis for Jewish communities, kept their registers as civil-status books and sent a second copy (Standesbuch) to the district office after each year's end. Mayors became civil registrars only from 1 February 1870. [S48]

  - The second copies are at the Generallandesarchiv Karlsruhe (390) for northern Baden and at the Staatsarchiv Freiburg (L 10) for southern Baden, both fully digitised by the Landesarchiv Baden-Württemberg. [S48 @2026-11-19], [S49 @2026-11-19]
  - For a Baden event of 1810–1870, check this copy as well as the parish original. Classify it as a church-kept duplicate (section 7), not a Standesamt record.

  **Use a GenWiki image-order guide when browsing unindexed scans.** For a Baden *Standesbuch*, check the locality article for a *Schnellzugriff* overview. Match the archive reference, event type and year, then use the linked start image to browse the relevant section. If a table cell is blank, continue in the volume [S78], [S389].

  **Privacy gate:** <!-- privacy-gate: third-party-tool --> The South Baden query sends historical subjects' names and any event dates or places entered to MyHeritage. Clear the gate in `SKILL.md` before searching and omit living relatives' details.

  **Search MyHeritage's South Baden duplicate indexes** for 1810–1870 by event type, using births (21126), marriages (21127) or deaths (21128). For a birth, capture both the birthplace and place of baptism. For a marriage, record the birthplaces and residences of both spouses. For a death, keep the death and burial details separate. Check those leads against the Freiburg L 10 volume above and classify the image as a duplicate [S119 @2026-11-22], [S123 @2026-11-22], [S125 @2026-11-22], [S124 @2026-11-22].

- **Württemberg from 1808: check the parish Familienregister.** From 1 January 1808 the Protestant and Catholic parishes of Württemberg kept a Familienregister (family register) on printed forms, one sheet per couple with the couple's parents and children. [S65] Use the Ancestry collection title "Württemberg, Germany, Family Tables, 1550-1985". [S66] Classify a Familienregister line as a parish family register (section 7) and check it against the baptism, marriage and burial books.

**For a Mingolsheim Jewish vital event, open the Karlsruhe *Standesbuch* by year.** In Matricula under *Landesarchiv Baden-Württemberg > Bad Mingolsheim*, choose the *isr. Gem.* volume *GLAK 390 Nr. 665* for 1811–1841 or *Nr. 666* for 1842–1869 [S613 @2026-12-12]. According to the available excerpt, Calzareth points to Karlsruhe for the state copy [S605† @2026-12-12].

**For a Weingarten (Baden) Jewish household around 1810, check a household list alongside the vital books.** The Karlsruhe duplicate *GLAK 390 Nr. 2193* starts in 1812 [S619 @2026-12-12]. According to Calzareth’s account in the available excerpt, an earlier household list gave children’s birth dates [S605† @2026-12-12]. Use the municipal archive reference *A 483*, which Calzareth cites for a Jewish family list from around 1809, as a separate lead. Confirm the list date and read the children’s details in the document [S620 @2026-12-12].

**Check Jewish community records for events before the local Standesamt opened.** According to the available excerpt, Calzareth points to early registers in Berlin, Frankfurt am Main and Hamburg [S605† @2026-12-12]. For a Berlin marriage, start with Jacob Jacobson’s edition of Jewish marriages, which covers 1759–1813 with additions for 1723–1759 [S606 @2026-12-12]. For a Frankfurt death, check *H.13.61* at the Institut für Stadtgeschichte for the Jewish death-register microfiches covering 1709–1877 [S608 @2026-12-12]. For a birth in Hamburg’s Portuguese Jewish congregation, check *522-1, 995 a Band I*, catalogued for 1749–1864 [S607 @2026-12-12]. Match the congregation, event type and year within the listed series.

**Browse Stuttgart’s *J 386* for Jewish family registers.** According to the transcript excerpt, Garber points to the Stuttgart images for entries that list the couple, their parents and their children together [S581† @2026-12-12], [S588 @2026-12-12]. In the Hauptstaatsarchiv Stuttgart fonds, match the locality to the *Familienbuch* of the *israelitische Gemeinde*. For Niederstetten, check both *J 386 Bü 429* and *Bü 430* where the dates overlap, using the name index at the back [S596 @2026-12-12], [S583 @2026-12-12], [S584 @2026-12-12].

**Look for wartime copies when a Jewish community register is missing.** According to the transcript excerpt, Garber points to copies in Stuttgart and Jerusalem [S581† @2026-12-12]. For Württemberg, Baden and Hohenzollern, check Stuttgart’s *J 386* films [S596 @2026-12-12]. Also check the Central Archives for the History of the Jewish People in Jerusalem under *Personenstandsregister G5 (Gattermann)* by locality, event and year [S586 @2026-12-12]. Record the form you can consult and leave the original’s fate open unless the archive documents it [S582 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Württemberg family-register query sends the historical subject’s name and any other search fields entered to JewishGen. Clear the gate in `SKILL.md` before submitting it and omit living people’s details.

**Search JewishGen’s *Wuerttemberg Family Registers* through the Germany Database for an indexed birth.** Check the database’s locality list first [S587 @2026-12-12], [S597 @2026-12-12]. According to the transcript excerpt, Garber describes a link from an index hit to the register image [S581† @2026-12-12]. Follow the link when supplied. After a miss or a hit without a usable link, browse *J 386* by locality and use the volume’s own index where present [S596 @2026-12-12], [S584 @2026-12-12].

- **Recheck access against the holding archive’s list.** A February 2026 lecture relied on Hülshagen extracts, but Archion’s Schaumburg-Lippe collection now lists Hülshagen with Lauenhagen [S5 @2026-11-19], [S45 @2026-11-19]. Look for the volume covering the event and compare the extract with its image. Record the actual barrier if you cannot inspect the entry.

- **A no-hit in an online civil index is not absence.**
  - Browse the dated images and check side text as well as the printed form. A Stralau researcher reported unindexed death notifications written beside entries, including notices from hospitals or care institutions [S29].
  - Record the last visible entry number and date, and compare the online range with the archive’s inventory. The Berlin III images reportedly stopped at no. 882 when no. 910 was sought; wartime loss was a forum explanation [S29]. Record the gap as unavailable online until the custodian establishes whether the volume survives.
- **Date the parish, and treat a portal's year range as one custodian's holdings.**
  - Check when the parish began and which parish served the place before. Danzig-Emaus dates only from 1906; St. Nikolai served the area before then. [S34]
  - A participant who traced Behlendorf before the Archion series beginning in 1761 pointed to copies of the Nusse books for 1614/1618–1760 in the Lübeck city archive. [S33]
  - Build a table of custodian, register type, years and serving parish. If every church copy has a gap, turn to the civil registers (the Standesamt step in section 4). [S34]

**Places now in Poland: also search Szukaj w Archiwach** (szukajwarchiwach.gov.pl), the Polish State Archives' portal of archival descriptions and scans, which includes the PRADZIAD data on parish and civil registers [S81 @2026-11-16]. Records are listed under the place that created them, the parish or the civil registry office (*urząd stanu cywilnego*), so search the seat you fixed in sections 4 and 5, not only the village [S80 @2026-11-16]. Search under the German name and again under the Polish name from section 5: not every result is listed under both [S77 @2026-11-16], [S80 @2026-11-16]. Separate same-named places by the gmina and the archive shown with each result, and record each unit's reference code [S80 @2026-11-16]. FamilySearch's January 2022 guide says the portal does not include church diocesan archives, so a miss there does not settle where a Catholic parish's books are [S80 @2026-11-16]. For the vital-records search, PRADZIAD and coverage gaps, use [Polish index-to-original recovery](polish-index-original-record-recovery.md).

**Find the Allenstein fonds by historical parish and Kreis.** For the September 2022 release covering parts of today’s Kaliningrad Oblast and Masuria, use the OW-Preussen-L holdings list [S258 @2026-12-11], [S259 @2026-12-11]. On the Allensteiner Indexierungsprojekt’s *Neue Digitalisate* page (the chronicle’s *Neues*), find the entries dated 7 September 2022. Use their mapped places, parish names and Kreis labels to match the locality to a fonds reference [S258 @2026-12-11], [S260 @2026-12-11].

**Follow an Allenstein finding-aid reference into Szukaj w Archiwach.** If the project omits the holding or scan, or an old link fails, search the Archiwum Państwowe w Olsztynie catalogue directly by parish or fonds reference. Use the full unit reference from the current catalogue and check the file list and scans separately [S261 @2026-12-11], [S262 @2026-12-11]. For Drigallen (Drygały), start with *42/3524/0* and choose the series of register attachments when looking for supporting papers [S263 @2026-12-11].

**After an Ancestry gap for an eastern Prussian Standesamt, check the Polish holdings by office and year.** According to Lustig, the Ancestry series draws on duplicate registers [S446† @2026-12-12]. The Silesian guide identifies most of the collection’s Silesian volumes as *Nebenregister* [S450 @2026-12-12]. Verify the version on the image when it is available. Compare the office, event type and year in the Landesarchiv Berlin’s inventory with the holdings of the Polish state archive that covers the locality [S451 @2026-12-12], [S452 @2026-12-12], [S453 @2026-12-12]. Keep the two locators separate.

**For a Breslau civil entry missing from Ancestry, browse the Wrocław state archive’s published scans.** According to Lustig, the archive’s holdings and the JRI-Poland index are leads [S446† @2026-12-12]. Use the historical Standesamt to choose the fonds in *Die publizierten Scans*, such as *82/1425/0* for Breslau I or *82/1426/0* for Breslau II [S447 @2026-12-12]. In Szukaj w Archiwach, check the event type and year in that fonds’s unit list [S452 @2026-12-12], [S453 @2026-12-12]. For a Jewish entry, check *Records Overview* and *Source Inventory* on JRI-Poland’s Wrocław town page for the event and year [S448 @2026-12-12].

**Check Catholic holdings for missing prewar Lutheran books.** If the usual catalogues leave a gap in a place now in Poland, check the Catholic diocesan inventory under the former Lutheran parish's German and Polish place names. The Catholic diocesan archive of Koszalin–Kołobrzeg lists prewar Lutheran registers under *Ewangelickie księgi metrykalne* [S91 @2026-11-20].

**Privacy gate:** <!-- privacy-gate: contact --> The message gives an existing village contact the historical parish, register type and years. Omit family identifiers, follow the Living people rules in `SKILL.md` and clear the gate before sending it.

**Ask an existing village contact** whether the present Catholic parish has the former Lutheran parish's books or scans and where they can be consulted [S90], [S92]. Record the holding parish or archive and the book reference for any scan you receive, then classify the register version (section 7).

**For Zehden (Cedynia, Kreis Königsberg in the Neumark), widen the search when the Protestant books are missing.** Use the local family-book compiler’s 25 km radius as one search pass for neighbouring church books [S185], [S186]. In parallel, check population lists and special files for the years in question. Start with the 1599 muster or the extracts from Zehden’s joiners’, bakers’ and shoemakers’ guild records as the dates warrant [S187], [S188].

**Keep Hälse and Feldichen events open after a church-book miss.** The Hälse family-book announcement reports missing church books for both places, and GenWiki lists no surviving Protestant books under Neumühl. Check the serving parish for the event year before recording the coverage gap [S472 @2026-12-12], [S473 @2026-12-12].

**For a Hälse or Feldichen civil record, look under the historical Standesamt Neumühl.** The Brandenburg district list places both localities in that district and records Feldichen’s incorporation into Hälse. For 1938–1944 death and family registers, start with *Urząd Stanu Cywilnego w Namyślinie*, fonds *65/1824/0* at Archiwum Państwowe w Szczecinie. Use the file list to identify the volume by type and year [S474 @2026-12-12], [S475 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: contact --> The Neumühl holdings inquiry gives the Dębno civil registration office the sender’s reply address and the historical office, register type and year. Clear the gate in `SKILL.md` before sending it and omit subject names.

**Ask Dębno’s civil registration office about an unlisted Neumühl volume.** Use Dębno, formerly Neudamm, as the custody lead from the family-book announcement. Ask whether it or another custodian holds the book for the event type and year [S472 @2026-12-12], [S473 @2026-12-12], [S476 @2026-12-12].

**For a Piese church entry, look under Kienitz, Kreis Lebus.** The Brandenburg archive’s duplicate inventory includes Piese under Kienitz and identifies Kienitz as a daughter church of Letschin until 1854. Choose the listed Kienitz duplicate by event type and year for 1823 to September 1874. For baptisms in 1805–1854, also check Archion under *Kirchenkreis Seelow > Kienitz*. The catalogue identifies that scan as a reproduction from Leipzig microfilm *AS 1582* of a lost original. Keep its locator separate from the duplicates [S472 @2026-12-12], [S477 @2026-12-12], [S478 @2026-12-12].

**Log the reported loss of the Pritter Protestant books as a coverage gap.** Use Pritter as the historical parish lead for Klüß and Ostswine as well as Pritter itself, checking the affiliation for the event year [S472 @2026-12-12], [S482 @2026-12-12]. For an event after Prussian civil registration began, check the corresponding Standesamt series.

**Choose the civil office separately for the Pritter parish area.** In Meyers, Ostswine is the *Amtsbezirk* on Pritter’s *A* line. Pritter has its own *StdA* [S485 @2026-12-12]. For Standesamt Pritter, follow the Pommerscher Greif listing to the Szczecin holdings in Szukaj w Archiwach. Check the event and year in the scan list, and look under *Pritter* in the Landesarchiv Berlin inventory for the separately listed 1938–1942 deaths. For an event registered at Ostswine, check Berlin’s *Ostswine (ab 01.04.1939 Swinemünde)* listing from 1874 and the Swinemünde listing after that change. Match the available years to the event type [S472 @2026-12-12], [S483 @2026-12-12], [S484 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Berlin birth or death query sends the subject's name, any parent names entered and any event dates and places to MyHeritage. Clear the gate in `SKILL.md` before searching. Keep any possibly living person's details local until the gate is cleared.

**Search MyHeritage's Berlin civil birth index** (21095, 1874–1915) for the child's birth date and place and parents' names. Save the registration date and the Standesamt when supplied [S119 @2026-11-22], [S120 @2026-11-22].

**Search the Berlin civil death index** (MyHeritage 21124, 1874–1994) for the person's death date and place and birth date. Save the Standesamt when supplied [S119 @2026-11-22], [S121 @2026-11-22].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Berlin marriage query sends the spouses’ names and any dates, places or other details entered to Ancestry. Clear the gate in `SKILL.md` before searching and keep details of anyone who may be living local until cleared.

**Search Ancestry’s Berlin civil marriage collection** when the evidence points to a Berlin wedding. The Landesarchiv Berlin describes the digitised series as 1874–1940. Check the historical Standesamt and volume for the year you need, and save the office and register number from the hit [S472 @2026-12-12], [S479 @2026-12-12].

**Continue in the Landesarchiv Berlin name lists.** If a commercial index misses or omits the entry number, use the archive's *Standesamtsabfrage*. Select the Standesamt and register type, then browse the office's name lists for the register number and year. Use that locator to recover the full entry (section 7) [S122 @2026-11-22].

**Browse the Erzgebirgskreis digitised name indexes by historical Standesamt.** Use the Kreisarchiv’s *Personenstandsregister, Namensverzeichnisse* guide. Choose the office that served the place in the event year, then match the event type and years. Check the year transitions in a multi-year index [S341 @2026-12-12], [S342 @2026-12-12].

**Check municipal custody when the Erzgebirgskreis listing leaves a gap.** The district index can still list records now held by a town. For example, it marks Stollberg records as transferred to Stadtarchiv Stollberg, which publishes its own marriage and death indexes for the town and its districts [S341 @2026-12-12], [S342 @2026-12-12], [S343 @2026-12-12]. Check the custodian for the specific office before using the index to order an entry.

**For district-held Erzgebirgskreis register volumes and Sammelakten, use the Historisches Archiv at Aue-Bad Schlema.** Check the Kreisarchiv’s relocation notice before a visit or copy request. The archive announced a temporary closure at Wettinerstraße 61 and suspended written genealogy requests until the move is complete [S341 @2026-12-12], [S342 @2026-12-12], [S344 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: request --> The Erzgebirgskreis copy request gives the Kreisarchiv the applicant’s return contact details and the subject’s civil-register locator, plus a name if needed. Clear the gate in `SKILL.md` before sending it if anyone named may be living.

**Request the Erzgebirgskreis entry when the Kreisarchiv resumes accepting genealogy requests.** For a register it holds, send the *PStA* file reference, register entry number, year and historical Standesamt by post or email. Keep the *PStA* reference and the entry number in separate fields [S341 @2026-12-12], [S342 @2026-12-12], [S344 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Zschopau birth query sends the historical subject’s name and any parent names, event details or register identifiers entered to Ancestry. Clear the gate in `SKILL.md` before submitting it and omit living people’s details.

**Search Ancestry’s Zschopau civil birth collection** (61465) for entries sourced from Stadtarchiv Zschopau. If the name search misses, use **Browse this collection** to choose the civil registry office and year range. Log a coverage gap only if the collection lacks the office or year you need [S341 @2026-12-12], [S345 @2026-12-12].

**Browse APERTUS name-index scans for Rheinland-Pfalz civil entries.** In *Erweiterte Suche*, select *Familienforschung* and search by locality. Choose the Personenstandsarchiv unit for the historical office, event type and year [S300 @2026-12-11], [S301 @2026-12-11]. Read *Nähere Informationen* to distinguish a scan of the *Namensverzeichnis* from a scan of the whole register. Browse the index scan for the surname, then use the act number or page to locate the full entry [S302 @2026-12-11].

**Use the fonds number for a Rheinhessen civil register.** According to CompGen, *Familienforschung Rheinhessen* gives a *Bestandsnummer* with its APERTUS links and points to the state archive’s digitisation status [S464† @2026-12-12]. If you lack the number, look up the historical office in the Personenstandsarchiv’s district-by-district *Bestände* list [S332 @2026-12-12]. In APERTUS *Erweiterte Suche*, select *Nach Archivsignatur suchen* and enter the number under *Bestand* [S465 @2026-12-12]. If the locality has no scan link, open *Digitalisierung > Liste digitalisierte Bestände* and check the district and fonds for full registers, name indexes and work still in progress or planned [S302 @2026-12-12], [S466 @2026-12-12]. Verify public image access for the event type and year at the APERTUS unit [S302 @2026-12-12].

**Check transfer and cataloguing separately for a Rheinland-Pfalz duplicate.** According to CompGen’s Archivtag report, the Personenstandsarchiv uses a ten-year Standesamt transfer cycle [S328† @2026-12-11]. Check the relevant office’s place in the rotation and look for the specific volume under *Bestände* and in APERTUS. When the duplicate has yet to be catalogued, look for the first copy. Keep the duplicate search open while transfer or cataloguing is unresolved [S330 @2026-12-11], [S331 @2026-12-11], [S332 @2026-12-11].

**For a Rheinland-Pfalz municipal register missing online, check reading-room access.** According to CompGen’s Archivtag report, some surveyed municipal archives offered images in their reading rooms [S328† @2026-12-11], [S329 @2026-12-11]. Check the custodian’s access guide for the specific volume before logging it as unavailable.

**For Saarland civil entries, browse Ancestry’s digitised duplicates by office, event and year.** According to CompGen’s Archivtag report, the Saarländisches Landesarchiv in Saarbrücken holds the source registers and name indexes [S328† @2026-12-11]. For civil registers through 1875, check the *Zivilstandsregister* collection (61110) and the associated *Dezennaltabellen*. For later records, choose the birth, marriage or death collection and check the specific office’s years. On a miss, check the state archive’s holdings and keep its duplicate locator separate from any municipal first-copy locator [S335 @2026-12-11].

**For Nordhausen city, start with the Stadtarchiv’s *Personenstandsregister* name lists.** Browse the PDFs for births (1874–1909), marriages (1874–1915 and 1934–1939) or deaths (1874–1939) and copy the *Registernummer* and year from a hit. For an outlying locality, use the archive’s list of dissolved Standesämter to identify a candidate office and confirm which office served the locality in the event year [S147 @2026-12-11], [S148 @2026-12-11], [S149 @2026-12-11].

**Check survival by Nordhausen office, event and year.** The city PDFs can contain gaps and transcription errors. Check for the surviving volume after a miss. The Stadtarchiv documents losses of first copies in 1945; check whether a second copy survives before treating a missing first copy as a register loss [S147 @2026-12-11], [S148 @2026-12-11], [S149 @2026-12-11], [S150 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: request --> The Nordhausen copy request sends the applicant’s name, birth date and address and the subjects’ names, event details and register numbers to Stadtarchiv Nordhausen. Clear the gate in `SKILL.md` before sending it if anyone named may be living.

**Order a Nordhausen register copy by Registernummer.** Use the Stadtarchiv’s civil-register copy form and give the office, event type, year and number. Ask for the entry as a paper copy or scan [S147 @2026-12-11], [S148 @2026-12-11], [S149 @2026-12-11], [S151 @2026-12-11].

**Filter Archivportal NRW to Rhineland holdings with images.** CompGen suggests selecting *Landesarchiv NRW Abteilung Rheinland* under *Archiv* and ticking *Nur mit Digitalisat* [S570 @2026-12-12], [S575 @2026-12-12]. If the scan search misses, clear the image filter and browse the fonds by its reference before logging a holdings gap [S576 @2026-12-12].

**Browse Elberfeld district civil registers in PA 2104.** For births, marriages and deaths from 1810 through 1875, use the online *Zivilstandsregister Landgerichtsbezirk Elberfeld* at Landesarchiv NRW, Abteilung Rheinland (Duisburg) [S217 @2026-12-11], [S273 @2026-12-11]. According to CompGen, the registers are grouped by the registering *Bürgermeisterei*, described as *Munizipalität*, *Samtgemeinde* or *Gemeinde* [S272† @2026-12-11]. Choose that office, event type and year. If the locality changed offices, check the relevant groups. For Vohwinkel before 1867, start under Haan [S273 @2026-12-11], [S274 @2026-12-11].

**Check the PA 2104 volume description for an in-volume name index.** According to CompGen, descriptions can flag a *Namensregister* [S272† @2026-12-11]. A researcher describes indexes at the end of Elberfeld’s volumes [S277 @2026-12-11]. If the volume has one, use the act number or page it supplies to locate the entry.

**Include the years before 1834 in PA 2104.** According to CompGen, Elberfeld’s earlier court copies went to Düsseldorf, the seat of the French-era tribunal and, from 1820, a Landgericht [S272† @2026-12-11], [S276 @2026-12-11]. Landgericht Elberfeld opened in 1834, and the fonds reaches back to 1810 [S275 @2026-12-11], [S217 @2026-12-11]. Use the historical court to interpret the copy’s provenance and the registering office to find the volume.

**For other French- or Rhineland-law civil-register duplicates, choose the court fonds.** According to CompGen, the Personenstandsarchiv Rheinland in Duisburg holds duplicates for Aachen, Bonn, Düsseldorf, Kleve, Köln and OLG Hamm [S272† @2026-12-11]. Use Aachen (*PA 2101*), Bonn (*PA 2102*), Düsseldorf (*PA 2103*), Kleve (*PA 2105*), Köln (*PA 2106*) or OLG Hamm (*PA 2107*, through 1814). Read the archive’s *Digitalisierungsampel* to distinguish online scans, reading-room copies and originals for the series and years you need [S217 @2026-12-11], [S298 @2026-12-11].

**Browse *6.2.1 Zweitschriften der Zivilstandsregister* for the OLG Hamm civil acts.** Under *PA 2107*, choose the historical registering locality, event type and year. CompGen reports a release covering selected volumes from 1809–1814 [S570 @2026-12-12]. The archive’s table lists the series as digitised for reading-room use [S217 @2026-12-12]. Check public image access at item level.

**For a missing 1810–1814 marriage act or supporting file in the OLG Hamm district, check the civil banns.** Browse *PA 2207 Aufgebotsregister* at Landesarchiv NRW, Abteilung Rheinland in Duisburg. Choose the historical *Bürgermeisterei* and year and compare the result with the church books [S490 @2026-12-12], [S217 @2026-12-12]. Record the date of each *Heiratsaufgebot* as the date the intended marriage was announced. Keep the marriage date open until you find evidence of the ceremony [S492 @2026-12-12].

**Use Rhineland *Dezennaltabellen* for a civil-register name lead.** These indexes group acts in ten-year periods. Match the historical *Bürgermeisterei*, event type and year, then use the act number or date to find the register [S497 @2026-12-12]. CompGen reported in 2022 that the tables were absent from the state archive’s online release [S496† @2026-12-12]. Check *PA 2401* on microfiche or the municipal archive’s own holdings. Aachen lists its tables for 1798–1872 in the reading room. Bornheim offers scans for Hersel, Sechtem and Waldorf [S217 @2026-12-12], [S498 @2026-12-12], [S497 @2026-12-12].

**For a Paderborn civil register missing from the Digitaler Lesesaal, check the on-site copies.** According to CompGen, the municipal scans are available in the physical reading room [S284† @2026-12-11]. At the Stadt- und Kreisarchiv Paderborn, choose the held birth, marriage or death volume by office and year and browse it on a reading-room computer [S285 @2026-12-11], [S286 @2026-12-11], [S299 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: contact --> The Altenberge lookup sends the sender’s reply address and the deceased subject’s name, event type and approximate year to the Heimatverein Altenberge genealogy group. Clear the gate in `SKILL.md` before sending it and omit living people’s details.

**Ask the Heimatverein Altenberge’s *Ortsgeschichte und Genealogie* group for the civil-register locator.** According to CompGen, the group answers enquiries about its restricted civil-register database [S310† @2026-12-11], [S311 @2026-12-11]. Check the group’s published ranges before asking about a deceased person: births 1874–1912, marriages 1874–1942 and *Todesanzeigen* (death notices) 1874–1992 [S312 @2026-12-11]. Use the reply to locate the register entry and record any death notice separately.

**For a death in Borken in Westphalia, start with the Stadtarchiv Borken’s transcribed death-name PDF.** Search the October 1874–1995 list locally for Borken, Gemen, Marbeck and Weseke. Record the Standesamt, year and *Registernummer* from the hit [S159 @2026-12-11], [S160 @2026-12-11], [S161 @2026-12-11].

**Use the Borken death index to reach the register.** For October 1874 through June 1938, follow the PDF’s named Standesamt from the city archive’s death-index page to *Archive in NRW*. Find the entry by year and number in the freely viewable volumes from Landesarchiv NRW, Abteilung Ostwestfalen-Lippe, and cite the scan as a *Zweitschrift* [S159 @2026-12-11], [S160 @2026-12-11], [S164 @2026-12-11]. If an office link fails, start from *Familienforschung digital* and select *P 9/4 Standesämter im Kreis Borken* [S167 @2026-12-11]. Use the municipal PDF for name lookup and keep its end year separate from the scan cutoff [S160 @2026-12-11], [S161 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: request --> The Borken copy request sends the applicant’s postal address and the deceased subject’s name and register locator to Stadtarchiv Borken. Apply the record-request gate in `SKILL.md` before emailing. Include living people’s details only when needed and covered by the gate.

**For Borken deaths from July 1938 through 1995, consult the city archive’s register or order a copy.** The reading room is at Stadtarchiv Borken, Im Piepershagen 17, 46325 Borken. To order a paid reproduction, email a Borken death-entry copy request to <stadtarchiv@borken.de> with the applicant’s postal address, the deceased person’s name and the office, year and entry number [S159 @2026-12-11], [S160 @2026-12-11].

**Check Borken’s transfer status for later deaths.** Use Standesamt Borken while the death register is still within the 30-year maintenance period under § 5(5) PStG. For a year past that period, check the Stadtarchiv’s published holdings and the latest year in the volume before assigning custody. The archive can receive a multi-year volume after its youngest year clears the period [S159 @2026-12-11], [S164 @2026-12-11], [S165 @2026-12-11], [S166 @2026-12-11].

**For a Borken-area civil marriage, use the Stadtarchiv’s marriage-name PDF.** Search the October 1874–1945 list locally and carry the Standesamt, year and entry number from a hit. For entries through 1899, follow the office link on the marriage-index page to the state archive’s scans and check the register version (section 7). For later hits, check the city archive’s listed holdings by office and volume before planning a visit [S159 @2026-12-11], [S162 @2026-12-11], [S163 @2026-12-11], [S164 @2026-12-11].

**Search across the whole Borken marriage PDF.** Use PDF text search because the alphabet restarts in each year within an office’s block. The spouses can appear on separate rows. Rejoin them by *Quelle* (Standesamt), *Jahr* and *Registernummer*. The running row number (*lfd. Nr.*) identifies the index row [S237 @2026-12-11], [S163 @2026-12-11].

**Browse Hagen’s transcribed birth entries in the Stadtarchiv finding aid.** CompGen describes a 1874–1913 release with alphabetical surname lists by year [S567 @2026-12-12]. Follow the municipal archive’s finding-aid link, choose the historical Standesamt and year, and open the name entry for its transcription of the act’s principal details. Check which office and year are listed before interpreting a miss [S568 @2026-12-12], [S569 @2026-12-12].

**Use Stadtarchiv Göttingen’s civil name indexes before opening the register.** According to CompGen, the city archive published scans of the original indexes and separate suburb death lists [S500† @2026-12-12]. Follow *Namensverzeichnisse zu den Standesamtsregistern* from the Arcinsys description for *StadtA GOE, C 39*. The catalogue gives Göttingen city indexes for births 1874–1913, marriages 1874–1944 and deaths 1874–1994 [S501 @2026-12-12]. For a suburb death, check the former office separately. Start with Groß Ellershausen for Hetjerhausen or Elliehausen for Esebeck and Knutbühren [S501 @2026-12-12].

**Check Arcinsys for transcribed Göttingen birth index entries.** According to CompGen’s 2022 report, the archive had begun transcribing the indexes [S500† @2026-12-12]. In *C 39 > Geburten*, open the alphabetical index description for the year. For 1874–1883, *C 39, Nr. 1* lists names with registration numbers and years. Check whether the description for your year includes names and use the city’s index scans for coverage the descriptions lack [S502 @2026-12-12], [S503 @2026-12-12], [S501 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: request --> The marriage copy request gives Stadtarchiv Borken the applicant’s postal address, the spouses’ names and the marriage locator. Clear the record-request gate in `SKILL.md` before sending it if anyone named may be living.

**Order a copy of a later Borken marriage entry** from Stadtarchiv Borken when a reading-room visit is impractical. Confirm the office and volume first. The city archive lists marriage registers through 1945 for Borken and Marbeck, 1944 for Gemen and 1941 for Weseke. For a held entry from 1900 onward, email <stadtarchiv@borken.de> with the applicant’s postal address and the spouses’ names, office, year and register number [S237 @2026-12-11], [S162 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Genius lookup enters historical subjects’ names and any roles or relationships used for the search into the archive’s Genius workstation. Clear the gate in `SKILL.md` before entering them and omit living people’s details.

**Use Genius at Stadtarchiv Meerbusch in Osterath-Bovert** for historical civil births, marriages and deaths. According to CompGen and a local radio report, the on-site lookup is free [S229† @2026-12-11], [S230 @2026-12-11], [S232 @2026-12-11]. The city’s civil-register holdings start in 1798. Check the office, event type and year in the index before logging a miss [S231 @2026-12-11].

**Check which Genius edition covers a neighbouring office.** According to CompGen, Meerbusch’s edition includes data from other towns [S229† @2026-12-11], [S230 @2026-12-11]. The Stadtarchiv Erkelenz documents its own edition and shared datasets from places including Grevenbroich, Jüchen, Rommerskirchen and Bedburg. Check whether the terminal’s edition includes the locality and event type before searching across towns [S233 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: contact --> The Erkelenz seat enquiry gives Stadtarchiv Erkelenz the visitor’s name and reply details and the proposed date. Clear the gate in `SKILL.md` before contacting the archive and keep research subjects’ details local.

**Use the *Edition Stadtarchiv Erkelenz* at the archive’s Genius workstation.** Confirm a Genius workstation seat with Stadtarchiv Erkelenz before travelling. Search the historical name in the on-site edition and match the office, event type and year before carrying the hit into the register [S567 @2026-12-12], [S233 @2026-12-12].

**In Genius, try a role or relationship search when the name alone misses.** According to CompGen, the Meerbusch installation supports those search criteria [S229† @2026-12-11]. Use the fields if present in the archive’s edition [S234 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: contact --> The Grevenbroich lookup sends the sender’s reply details and the deceased subject’s name, if needed, together with the historical office, event type and year to the family-history working group. Clear the gate in `SKILL.md` before asking and keep living people’s details local.

**Ask the Grevenbroich family-history working group for a Genius lookup** for the former Standesämter of Zons, Nievenheim or Dormagen. Give the historical office, event type and year, plus the deceased subject’s name if needed. Confirm coverage for that office and year. Use the group’s booked research sessions in Grevenbroich or Korschenbroich if needed [S567 @2026-12-12], [S233 @2026-12-12]. Carry the register locator to the holdings of the Archiv im Rhein-Kreis Neuss for the full entry [S574 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: export --> The Genius export copies the selected historical subjects’ index entries from the archive workstation to the user’s own device. Clear the gate in `SKILL.md` before exporting, omit living people’s details and keep the file local.

**Export the selected Genius hits if the archive’s edition offers it.** According to CompGen, the software can assemble and export person records [S229† @2026-12-11]. Save just the hits needed to locate the underlying register entries [S234 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The depeve query sends any historical subject’s name, place and event date range entered to depeve. Clear the gate in `SKILL.md` before submitting it and omit living people’s details.

**Search depeve for historical civil certificates in Kreis Gütersloh.** Use the historical Standesamt in *Erweiterte Suche* to narrow the results. Only some offices are indexed [S175 @2026-12-11], [S176 @2026-12-11], [S177 @2026-12-11]. Check the extracted names and dates on the certificate image and record its archival reference. On a miss, check the Landesarchiv NRW, Abteilung Ostwestfalen-Lippe, for the office’s digitised duplicate volumes [S175 @2026-12-11], [S178 @2026-12-11].

**Check depeve for available NRW civil-register images by historical Standesamt.** According to CompGen’s advice, check which certificates the directory can open [S229† @2026-12-11]. Depeve’s creator describes NRW image coverage and documents without transcriptions [S235 @2026-12-11]. Check the office and year for a usable image even after a name miss. If the image is absent, return to the Landesarchiv NRW volume lists above.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Dahme-Spreewald index query sends a deceased subject’s name, birth date or historical residence, as entered, to the Kreisarchiv’s online finding aid. Clear the gate in `SKILL.md` before submitting it and omit living people’s details.

**Search the Dahme-Spreewald Kreisarchiv’s civil certificate index** for historical births, marriages and deaths. According to CompGen’s launch report, the search accepts names, birth dates and places of residence [S510† @2026-12-12], [S511 @2026-12-12], [S512 @2026-12-12]. Enter the known details for a deceased subject in *Suchbegriff* in the [online finding aid](https://www.kreisarchiv-lds.findbuch.net/php/main.php?ar_id=3727) [S514 @2026-12-12]. The county’s March 2026 release spans 1874–1995 across the three event types combined. Check coverage for the historical office and event year separately [S513 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: export --> The Dahme-Spreewald PDF download copies the selected certificate, including any named relatives, from the Kreisarchiv to the user’s device. Clear the gate in `SKILL.md` before saving if anyone named may be living and keep the PDF local.

**Download the Dahme-Spreewald certificate as a PDF when it is displayed.** Check the register number on the scan and retain the office and year with it. If no scan is visible, check the Kreisarchiv’s holdings for that office, event type and year. The archive withheld some certificates from online publication because they could identify living relatives [S511 @2026-12-12], [S512 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: contact --> The Dahme-Spreewald correction sends the register locator, the historical subject’s corrected index detail and any sender contact fields entered to the Kreisarchiv through the online finding aid. Clear the gate in `SKILL.md` before sending it and omit living people’s details.

**Report a Dahme-Spreewald transcription error through the entry’s comment function.** Compare the indexed detail with the certificate first. With the user’s authorization, send the archive the locator and the corrected reading [S511 @2026-12-12], [S512 @2026-12-12], [S513 @2026-12-12].

**Brandenburg and Berlin: also search the Brandenburg-Datenbank** (db-brandenburg.de), a volunteer database of transcribed sources [S76 @2026-11-12]. Its categories include church books, civil registers, address books, cemeteries and graves, war memorials including the fallen, genealogical evaluations (OFB), and Familienstammbücher und Ahnenpässe. Civil registers are added office by office and year by year, each marked as a name index (*Namensindex*) or a full transcription (*Vollabschrift*), for example "Standesamt Berlin 10b (B) Geburten 1904 (Namensindex)" [S74 @2026-11-12]. The Metasuche searches only the databases you select, also matches birth names, and does not yet cover every database [S75 @2026-11-12].

Record the databases, offices and years you searched and the form each was in. A name-index hit leads you to the register entry; it is not the entry. A miss counts only for the offices and years the database holds.

**Use the Brandenburg-Datenbank’s archive overview to find the holding archive.** Open *Übersicht zu Personenstandsunterlagen in verschiedenen Archiven* and follow the relevant archive’s finding-aid link [S511 @2026-12-12], [S516 @2026-12-12]. In the archive’s own inventory, match the historical Standesamt, event type and years. For Potsdam-Mittelmark, use the *Übersicht der Personenstandsunterlagen* table as a starting point for the volume search [S517 @2026-12-12].

## 7. Classify the register version behind every image

**Privacy gate:** <!-- privacy-gate: request --> The order for a full civil register entry and its Sammelakte (later in this list) can name people who may be living if the entry is recent; answer the privacy gate in `SKILL.md` before you order it.

- **Name the version for each image:**
  - parish original;
  - church-book duplicate (Kirchenbuchduplikat);
  - later recopy;
  - parish family register (Württemberg Familienregister);
  - transcript, abstract or extract;
  - periodical extract;
  - compiled Familienbuch, Ortsfamilienbuch or Ortssippenbuch.
- **Keep the original and the duplicate separate.** Two images of the same entry, one from each version, can differ: one may carry an entry number or page numbers added later, and stamps are later additions. [S18]
  - Cite each version with its own repository and locators. Never merge them.
  - Do not assume a duplicate exists. Requirements differed by state and period (Westphalia, for example, required them 1815–1874; for Baden 1810–1870 see the Standesbücher in section 6); check the rule for your state and years first. [S18], [S19]
  - Beidler says duplicates were usually made at about the same time as the originals and are often nearly identical; use one when the original is unavailable. [S19]
  - Transcribe conflicting fields from both versions. For one bride the original and duplicate reportedly named different mothers, and both proposed parental couples existed [S35]. Compare independent records for each couple before deciding.
- **Treat transcripts, abstracts and extracts as secondary gateways.** Check whether the original still exists and how to reach it; sometimes it no longer survives. [S19]
- **Treat a civil name-index line as a locator; order the full entry and its Sammelakte.**
  - A Standesamt Namensregister line (office, year, entry number) is not the entry. Ask for a complete, uncertified copy of the original register entry with all marginal notes, not an 'Urkunde', which archives read as an official certificate. [S36], [S39] In the same request, ask for the collected supporting file (Sammelakte or Beiakte); Landesarchiv Berlin catalogues these as separate units. If an online collection ends before your year, continue in the archive's own name indexes. [S36]
  - Follow every marginal reference by office, register number and year. A single birth entry can point to several later marriages; make a separate search for each referenced entry [S32].
  - Check the supporting files at each office that posted the banns. One reported marriage file contained only the banns and left a previous spouse’s death unresolved [S37]. A birth certificate filed for the banns or a death registration may identify the birth office and entry number [S38].
  - If the birth data rest only on an unsourced tree, get the civil marriage entry before you search for the baptism. [S31]
  - For the Standesamt I registers from former eastern territories, Berlin's official service description says name indexes and supporting files survive only occasionally. [S73] Do not generalise that survival statement to every German registry office; record an unavailable file as a coverage gap, not as evidence.
- **Read a 'Civil' christening in an index as a civil registration.** In a FamilySearch index, a 'christening' labelled 'Civil' is a Standesamt birth entry, and its date is the day the birth was registered; Ancestry searches return these entries too. Look for the church baptism separately, and check the image to see which date the index took. [S35]
- **Check how the register was compiled.** For a register grouped by family, read the introduction, handwriting and entry sequence for signs of later recopying. Classify it as a recopy only when the evidence supports that description, and compare a contemporary version when available [S20].
- **Use periodical extracts as a guide only.** Find them through the periodical's place index and table of contents, then read the original entry. [S23]
- **Use compiled lineage books to navigate, not as proof.**
  - Find the family through the surname index. Each family has a number, and each spouse's entry ends with the number of that spouse's parents' family. Follow those numbers back one generation at a time. [S22]
  - Note which parishes or villages the book says it covers. Find copies through the FamilySearch catalogue or WorldCat, since most are not online. [S21]
  - Before reporting a negative OFB result, record the compiler’s selection criteria and actual coverage. The Rieden OFB selected Sonthofen entries marked *aus Rieden* and chiefly covers 1800–1860, although the parent parish books start in 1610 [S55]. Browse the parent registers for unlabelled entries and earlier years.
  - Check every entry against the parish images before you use it. [S21], [S22]

**Check Niederstetten’s Jewish family-book details against the separate event registers.** According to the transcript excerpt, Garber identifies the community’s vital registers as a way to check information carried into the family book [S581† @2026-12-12]. In *J 386*, check *Bü 424–425* for births, *Bü 426* for marriages and *Bü 428* for deaths. Match the event year before looking for the entry and record any conflict with the family book [S584 @2026-12-12], [S598 @2026-12-12].

**Use a Jewish family register to look back before its opening year.** According to Calzareth’s account in the available excerpt, a later family entry can name parents from an earlier generation [S605†]. Check the parents’ fields even when their own births predate the book. Use their names and any recorded places to look for earlier records. The Schwäbisch Gmünd edition shows parent fields for householders born before the register began [S588].

**Use a remarriage or a move to find the next Jewish family-register entry.** According to the transcript excerpt, Garber suggests checking the new household entry after a remarriage and points to the earlier household in the locality named in a move [S581†]. For a remarriage, read the existing entry for separate accounts of each marriage, then look for the new couple’s entry and check which children belong to each marriage. For a dated move, compare the entry with the household in the prior locality and use the stated date and family details to test the link [S588].

**For an Aldingen lead in the Niederstetten books, check Aldingen am Neckar.** Under *Aldingen (LB)*, use the Jewish community’s *J 386 Bü 8* (1793–1871) and look for the earlier household and siblings [S584 @2026-12-12], [S585 @2026-12-12].

**Check where the Brandenburg duplicate series stops.** A missing year can reflect a copy never submitted or one lost after deposit. Check the parish’s own book for that year. For 1874, read the last date in the duplicate. Most end on 30 September because mandatory copying ceased when the Prussian Standesämter took over on 1 October. Start with the Standesamt for vital events from that date [S380], [S527].

**Match the Brandenburg duplicate across BLHA and FamilySearch before counting evidence.** According to CompGen, the two portals may reproduce the same duplicate [S526†]. FamilySearch identifies the source documents for collection 1491272 as duplicates held at BLHA [S72]. Match the archival reference, parish and entry on both views. Count a confirmed match once and look for the parish copy separately.

**Distinguish Bremen’s St. Pauli baptism copies from the parish books.** The 1733–1804 *Taufbuch* is an *Abschrift* (copy) and the 1793–1811 *Taufbuch* is an *Auszug* (extract), according to Russell [S428† @2026-12-12]. Find both under StAB 4.60/4 in the Die MAUS St. Pauli church-book list and compare them for the overlapping years 1793–1804 [S429 @2026-12-12]. Keep a baptism absent from the extracts unresolved even if both books agree on siblings’ entries.

**Check the surviving St. Pauli parish book after a miss in the extracts.** Use siblings’ baptisms as a parish lead and browse the baptism section for the estimated year. For 1777–1804, open StAB 6.18/20 no. 196 in Arcinsys [S430 @2026-12-12]. For 1805–1816, open StAB 6.18/20 no. 200 via the Die MAUS inventory’s Arcinsys link or Archion’s *Kirchenbuch 1805–1816* [S431 @2026-12-12], [S432 @2026-12-12]. Log the separately listed 1805–1820 book as missing [S429 @2026-12-12].

**Route Rheinland-Pfalz first copies through the municipality.** According to CompGen, the state archives also hold some first copies [S328† @2026-12-11]. Check the contract holdings in Landesarchiv Speyer (*S 1 VK Personenstandsunterlagen*) or Landeshauptarchiv Koblenz (*D.01* and *D.02*) for the municipality. Also check Koblenz for older civil first copies deposited by individual municipalities before the 1990 archive law. That date describes the deposit, so search the holdings by office and event year [S301 @2026-12-11], [S333 @2026-12-11].

**Split the Rheinland-Pfalz search for civil supporting papers at 1875.** According to CompGen’s Archivtag report, the early *Belegakten* and later *Sammelakten* follow different routes [S328† @2026-12-11]. Use the Personenstandsarchiv Rheinland-Pfalz in Koblenz for duplicates and for *Belegakten* and *Heiratsverkündigungsregister* through 1875. For *Sammelakten* from 1876, start with the responsible municipality and check Speyer or Koblenz with the first copies for contract municipalities. Check survival and catalogue both the register and the supporting file by their own references [S301 @2026-12-11], [S330 @2026-12-11], [S334 @2026-12-11].

**Check PA 2307 for surviving OLG Hamm marriage supporting papers through 1814.** In the *Belegakten*, look for birth or baptism certificates for both intended spouses and death certificates for parents or grandparents. Record the supporting file’s reference separately from the banns in PA 2207 and the marriage act in PA 2107 [S217 @2026-12-12], [S490 @2026-12-12], [S493 @2026-12-12].

**Check the *Erstschrift* when the signatures or their corrections matter.** Under Prussia’s 1874 law the registrar entered a certified copy in the *Nebenregister* [S288]. A clean *Zweitschrift* leaves open whether the original signatures were crossed out or entered again, as reported in the presenter’s Herzfeld example [S313†].

**Follow the Prussian *Nebenregister* to the archive and check custody of the *Hauptregister* separately.** Search the relevant Landesarchiv for the duplicate by office, event type and registration year. Check its inventory for the first copy too. In present-day North Rhine-Westphalia, look in the Rheinland or Westfalen-Lippe division for the duplicate and in the municipal archive for the archived first copy [S537 @2026-12-12], [S547 @2026-12-12].

**Compare both versions of a Prussian civil act when checking an amendment.** Under the 1874 law, the registrar made a certified copy the day of entry and sent the duplicate volume to the supervisory authority after the calendar year. Later additions to the main register had to be sent to that authority for addition to the duplicate [S537], [S542]. Read the margins of the matching acts and record which copy shows each change.

**Compare both Berlin registers when a duplicate was redesignated.** In the Landesarchiv Berlin finding aid, distinguish *Zum Erstregister erklärtes Zweitregister* from *Zurückgeführtes Erstregister*. For example, *P Rep. 555 Nr. 164* and *Nr. 45* cover the same 1914 special marriage entries in Charlottenburg III [S609 @2026-12-12]. According to Calzareth’s account in the available excerpt, a divorce or cancellation of a Nazi-imposed given name can appear in only one copy [S605† @2026-12-12]. Read the margins and foot of each matching entry and record the locator for each annotation [S610 @2026-12-12].

**Use an actual autograph to distinguish same-named people.** According to the available excerpt, Calzareth distinguishes the signers’ handwriting in the original from the clerk’s rendering in the duplicate [S605†]. Check the first-written register and read its closing attestation before assigning the hand. For a Prussian *Nebenregister* made under the 1874 law, treat copied signature text as the registrar’s transcription and exclude it from the autograph comparison [S542].

**For a Bretten Jewish marriage, compare the community entry and the state copy.** Under *Bretten* in the Landesarchiv Baden-Württemberg catalogue in Matricula, use the marriage section (pp. 56–93, 1813–1875) of *J 386 Bü 111* and the overlapping *GLAK 390 Nr. 541* or *Nr. 542* [S612 @2026-12-12]. According to Calzareth’s account in the available excerpt, the fuller entry supplied the rabbi, banns date and witnesses [S605† @2026-12-12]. Look for those fields and check the same passage in the other version when a hand is difficult to read.

**Check the original for a later death note when a Baden duplicate has an empty margin.** For the Jewish *Standesbücher* in section 6, check when the annual copy would have been filed and read the matching entry in the community register if it survives [S48], [S618]. According to Calzareth’s account in the available excerpt, a death was added to an original after the duplicate had been submitted [S605†]. Keep the death open until you have checked the later death or burial records.

**Check the Hagen birth transcription for later marriage and death notes.** CompGen describes later annotations in the municipal transcriptions that can be absent from the corresponding state-archive duplicate [S567 @2026-12-12]. Use any later office, year and act number to follow the referenced event. For the full wording or supporting papers, match the municipal register volume at Stadtarchiv Hagen and check for the associated *Beiakte* [S567 @2026-12-12], [S568 @2026-12-12].

**Check the first copy when a marginal note matters.** According to CompGen, later annotations can be incomplete in civil-register duplicates [S346† @2026-12-12]. When a state-archive image lacks the note, identify the register version. For a Düsseldorf city *Zweitschrift*, check the Stadtarchiv’s *Erstschrift* for later additions and keep the two locators separate [S347 @2026-12-12].

**Check Düsseldorf’s Sammelakten separately from the register release.** According to CompGen, the Düsseldorf release omitted the supporting files [S346† @2026-12-12]. Start with the Stadtarchiv for a transferred register and establish custody of the supporting file separately. For files still with the Standesamt, check the city’s separate *Auskünfte aus den Sammelakten* service [S351 @2026-12-12], [S352 @2026-12-12].

**Check the copy history of a Borken marriage image.** The Stadtarchiv holds the *Erstschriften*, including individual *Zweitschriften* designated as first copies [S164 @2026-12-11]. The state archive series is listed as *Heiratsnebenregister* [S162 @2026-12-11]. CompGen describes some scans as reproductions of Gatermann films of the first copies [S237 @2026-12-11]. Check the item description and opening images for evidence of the copy used before you label the scan.

**Follow an Ober-Ostern civil marriage lead from the family book into the duplicate registers.** Open *HStAM 916, Odenwaldkreis* in Arcinsys [S442 @2026-12-12]. For 1876–1937, start with *Nr. 358–361*, the *Heiratsnebenregister* references cited by CompGen [S437 @2026-12-12]. Match Standesamt Ober-Ostern and the marriage year in the volume description before citing the act from the duplicate.

**For a Germendorf OFB gap, go to the Protestant registers.** CompGen gives 1730–1910 as the family book’s span and reports consulting birth entries through 1915, marriages through 1920 and deaths through 1929 [S55 @2026-12-11]. In Archion, open *Kirchenkreis Oranienburg > Germendorf*. Choose the *Gesamtkirchenbuch* for the event year and check the coverage of the specific event section [S239 @2026-12-11]. CompGen describes parts of the 1689–1769 volume as hard to read [S55 @2026-12-11]. Keep any unreadable page range open in the search log.

**Follow an Altenbeken OFB lead into the Catholic registers.** For entries before 1894, open *Buke, St. Dionysius* in Matricula and choose a volume whose locality note includes Altenbeken. The earliest listed sections for Altenbeken are *KB001-03-T* for baptisms from 1730, *KB002-03-H* for marriages from 1763 and *KB002-05-S* for deaths from 1762 [S437 @2026-12-12], [S440 @2026-12-12]. Check both *Buke, St. Dionysius* and *Altenbeken, Heilig Kreuz* for 1894. For later events, check the Heilig Kreuz volume by event and year, including years beyond the family book’s 1900 cutoff announced in 2023 [S437 @2026-12-12], [S440 @2026-12-12], [S441 @2026-12-12].

**For a Lohsa baptism, marriage or burial in 1656–1800, use the Görlitz church archive’s microfiches.** CompGen’s launch announcement gives 1801 as the OFB start [S241 @2026-12-11]. Under *Lohsa, Kirchenkreis Hoyerswerda*, select 27920 for 1656–1689, 27921 for 1691–1723 or 27922 for 1726–1800. Log 1690 and 1724–1725 as gaps in the listed coverage [S242 @2026-12-11], [S243 @2026-12-11].

**Classify a PA 2104 image as a *Zweitschrift*.** According to CompGen, the *Erstschriften* went to the municipal archives [S272† @2026-12-11]. For Haan, look in the Stadtarchiv Haan civil-register holdings. Keep separate locators for the municipal first copy and state-archive duplicate [S273 @2026-12-11], [S278 @2026-12-11].

**Find the court duplicate behind Wendels’s French-period Cologne marriage tables.** According to CompGen, the underlying version is the *Zweitschrift* [S214† @2026-12-11]. In Landesarchiv NRW, Abteilung Rheinland (Duisburg), use *PA 2106 Standesamt Köln* for the city. The archive’s digitisation guide lists these scans for reading-room use [S217 @2026-12-11], [S223 @2026-12-11].

**Carry the act number and Revolutionary year from the table to the Cologne register.** According to CompGen, Wendels’s tables give converted dates and separate register locators [S214†]. Use the act number and any Revolutionary year shown to find the image. Keep the date written in the act alongside its conversion. Check for Gregorian dating from 1 January 1806 [S218], [S219].

**For a French-period Cologne divorce missing from the marriage register, check the separate marriage papers.** According to CompGen, those papers include additional divorces [S214† @2026-12-11]. Search *Bestand 350, Französische Verwaltung* at the Historisches Archiv Köln. Bound any divorce count to the register or file actually searched [S220 @2026-12-11], [S221 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: contact --> The enquiry gives the Historisches Archiv Köln the sender’s reply address and only the historical registry office, register type and year from the research. Clear the gate in `SKILL.md` before sending it.

**Ask the Historisches Archiv Köln about the pre-collapse first-copy photographs** if the Köln I marriage volume is unavailable, you cannot locate a duplicate or you need a later annotation. The photographing group lists Köln I marriage photographs for 1798–1899 [S224 @2026-12-12]. The city’s guide directs researchers to duplicates for some collapse-affected volumes [S223 @2026-12-12]. According to CompGen, the archive received the first-copy photographs in 2022 and the first copies can carry additional notes about children or deaths [S494† @2026-12-12], [S222 @2026-12-12]. Check for those notes even when you have a duplicate and cite any image obtained as a photograph of the municipal first copy [S495 @2026-12-12].

**Recover the church-book locator behind a Wittgensteiner Land OFB entry.** If you have the Access edition of the *Wittgensteiner Familiendatei*, which CompGen cites as GESIS ZA8509, take the source and *Fundstelle* from it. For the GEDCOM edition, use the Landesarchiv NRW’s *Wittgensteiner Familiendatei* page (D 77 Mehldau Nr. 1). Read Mehldau’s *Art der Erfassung* to decode the parish abbreviation and distinguish a page or folio and position on it from a year and entry number [S143 @2026-12-11], [S144 @2026-12-11], [S145 @2026-12-11].

**For a Hamm OFB entry or gap, check HammWiki’s register transcriptions.** Open the relevant year and event list, such as *1682 (Trauregister)*. Check which congregations the list draws on, then follow the *Quelle* column to the underlying register or index [S143 @2026-12-11], [S146 @2026-12-11].

**For the 1800–1876 Röhrsdorf gap, use the Ortsfamilienbuch to find substitute records.** Matthias Daberstiel used documents from the Lockwitz parish archive and confirmation papers from Röhrsdorf to cover part of the gap [S195], [S197], [S198]. Follow any identifiable source to the underlying document and cite it by record type. Mark an OFB-only detail as derivative.

**For a pre-1820 Hoogstede OFB entry, start with the Evangelical Reformed books of Emlichheim.** Follow a specific source reference if the entry supplies one. According to CompGen’s launch report, the earlier entries draw chiefly on Emlichheim [S168†]. The regional church-book inventory also directs searches for early Hoogstede (Arkel) to Emlichheim [S169].

**For a Misdroy OFB entry, look under the Lebbin Protestant church-book duplicates.** According to CompGen’s launch report, the compilation drew on the old Lebbin books [S168† @2026-12-11]. For 1820–1874, use Pommerscher Greif’s Misdroy source list to choose the volume and check access through its FamilySearch link [S170 @2026-12-11]. When a Laatziger Ablage entry points to Lebbin, follow the same route and confirm the place named in the register.

**Recheck the Allenstein holdings after a microfilm search or an earlier online miss.** CompGen’s 2022 release report describes colour scans made from original books that were previously available only on black-and-white film or unavailable online [S258 @2026-12-11]. For Pillupönen, start with *42/1734/0* in Szukaj w Archiwach [S264 @2026-12-11]. Match the parish, volume and years before substituting a scan for a film image. Check the image and catalogue description to establish whether it reproduces the original book.

**Match a Jonitz lead to the version cited by the Pötnitz OFB.** According to CompGen, the compiler used the parish books for 1725–1824 and duplicates for 1762–1849 [S265† @2026-12-11], [S266 @2026-12-11]. In Archion’s *Dessau-Waldersee*, choose *Kirchenbuch* or *Kirchenbuchduplikate* by the source reference, event type and year. If the lead leaves the version unclear for 1762–1824, check both series and keep their locators separate [S270 @2026-12-11].

**For old Edderitz, start with the parish books from the Anhalt church archive in Dessau.** In Archion under *Kirchenkreis Köthen > Edderitz*, open *B 10 (Kirchenbücher), Nr. 766* for baptisms, marriages and burials in 1671–1716. For later events, select the parish volume by event and year. Keep *Kirchenbuchduplikate Edderitz* separate from the parish books when their dates overlap [S472 @2026-12-12], [S480 @2026-12-12], [S481 @2026-12-12], [S486 @2026-12-12].

**Follow a Groß Heere or Klein Heere church-book lead into Archion.** Under *Landeskirchliches Archiv der Evangelisch-Lutherischen Landeskirche in Braunschweig*, open *Groß Heere mit Klein Heere* and choose the baptism, marriage or burial volume by year [S271 @2026-12-11]. According to CompGen, the Groß Heere, Klein Heere and Innerstetal family book also used some Matricula entries [S265† @2026-12-11], [S266 @2026-12-11]. Check Matricula by parish and year when the source reference or known confession points there.

## 8. Read the full entry, including the bottom of the page

**Read the historic Standesamt form letter where present.** Under the 1899 forms, A is birth, B is marriage and C is death. Confirm the event type from the text. Read both facing pages of a B entry, including the witnesses and signatures on the continuation [S98], [S108], [S109], [S116].

**For an early Baden civil act, read beside a crossed-out form.** Use the church-kept *Standesbücher* for events before the 1 February 1870 handover and the civil registers from that date [S548]. Baden’s 1870 instructions prescribed printed forms and put a handwritten act in the margin when the form was unsuitable. Follow the handwriting onto the next page if it continues there [S537], [S549].

**In a birth entry, capture the child's event details and the parents' own fields.** Record the child's name and birth date and place. Read the parents' names, residence and religion where stated [S98], [S109], [S110].

**Check the father’s age in a Bremen civil birth entry.** Look for it in the parent details, including under *dessen Alter* when that field is printed [S356]. Use a stated age to estimate the father’s birth year, as in the early Bremen example reported by *The Legal Genealogist* [S355†]. Transcribe the age as given and label the resulting year as inferred.

**In a marriage entry, read the bride and groom separately.** Record the entry number and registration date, the marriage place and date, and each spouse's birth details, occupation and residence where given. Record who signed as a witness from the continuation [S98], [S108], [S109], [S110], [S116].

**Preserve a parish marriage entry’s description of a parent.** When the entry gives only a descriptive phrase and surname, transcribe both and leave the given name open. Keep any given name supplied only by the FamilySearch index as a search lead pending independent evidence [S459], [S463].

**In a numbered Prussian civil marriage act, follow each spouse’s paragraph to their parents.** According to Lustig, item 1 is the groom and item 2 is the bride on the form shown [S446†]. Record the parents’ names and any wording that says whether each was living or deceased. For a living parent, record the stated residence at the time of the marriage. Read *zuletzt wohnhaft* attached to a deceased parent as their last residence. Keep it separate from the spouse’s residence and the parent’s place of death [S288], [S454].

**Scan the religion field when paging through unindexed Prussian civil registers for Jewish entries.** According to Lustig, read the handwritten designation just before the printed *Religion* where the form uses that layout [S446†]. Include *mosaischer Religion* and *israelitischer Religion* among the markers of recorded Jewish confession, and copy the wording as written [S455], [S456].

**Read the children’s section of a civil *Familienbuch*.** According to CompGen’s Archivtag report, civil marriage records in this form can list children [S328†]. For the 1938–1957 form, check the second part associated with the marriage entry. From 1958, look for the separate *Familienbuch* alongside the *Heiratsbuch*. Use any birth details given to identify the relevant birth-register volume [S337].

**Check the archive’s publication and reading-room rules after a miss for a 1938–1957 civil *Familienbuch* or death entry.** According to CompGen’s Archivtag report, the children’s section and recorded causes of death can affect access [S328† @2026-12-11]. For Rheinland-Pfalz, check whether personal protection periods apply to people in the *Familienbuch* and whether the death entry contains health information that limits publication. Check on-site access separately and leave the reason for the online gap open until the custodian’s rules or catalogue establish it [S336 @2026-12-11], [S338 @2026-12-11].

**For Rieden (Sonthofen), look for the locality and house number in entries from 1807.** CompGen describes both details in the Sonthofen church books [S55 @2026-12-11]. For 1807–1816, look under Sonthofen *4-TSH* in Matricula and record both fields where present [S240 @2026-12-11].

**Classify a Feudingen marriage-book hit before recording a wedding.** Distinguish the wedding (*Kopulation* or *Trauung*), banns (*Aufgebot* or *Proklamation*), a certificate of unmarried status (*Ledigenbescheinigung*) and a release to another parish (*Entlassung*). An indexed entry can record any of these. Follow the named parish and take the date and place from the entry that records the wedding [S143], [S145].

**Classify a French-period Cologne marriage entry before recording a wedding.** Keep a retrospective registration (*Nachbeurkundung*) distinct from the wedding it records [S219]. According to CompGen, some acts remained unfinished when the couple failed to appear [S214†]. If the record documents a no-show, log the planned ceremony as unrealised on that date. If the act is simply incomplete, leave the outcome unresolved [S236].

**In a death entry, record event and registration separately.** Transcribe the death date from the death statement and log the date of registration as a separate fact. Read the deceased's name, birth or maiden name, occupation and residence separately from the reporter's name, occupation and residence. Capture age, religion, birthplace and any spouse, parents or other relatives named, with each role or relationship as written. Transcribe an explicit birth date as given. Label any birth year worked out from the age at death as inferred [S98], [S109], [S110], [S111], [S112], [S113], [S114].

**Take the place of death from the death statement.** The 1875 Reich law lists the death location separately from the deceased’s residence and birthplace [S387]. According to Russell’s account in the available excerpt, the death registered at the home office took place near a different locality [S615†]. Preserve qualifiers such as *near* in the transcription. Use the named locality to search for the death site and record the registering office separately.

**Read the replacement text in a Cologne death act that copies a foreign certificate.** When the clerk wrote over the printed form, follow the handwritten narrative for the death date and place. Keep the foreign death and the Cologne registration separate [S550].

**Read a *Rectifikations-Urteil* in a Cologne death volume as a Landgericht correction judgment.** Match it to the act it corrects and record the original and corrected readings with their locators. Check whether the judgment changes a name’s spelling or the identification of a parent or spouse [S550].

**Read the burial narrative for the places of injury, death and burial.** Estes describes a Schnait entry for a person injured in Beutelsbach who was taken to Schnait before dying [S449]. Where the entry gives these places, record each with its event and leave any place the text omits open.

**Check the upper right and other margins of a marriage entry for a spouse's death note.** If the note identifies a death registration, record its date, office and entry number where given, then follow it to the death register [S109], [S110], [S116].

**Follow a divorce annotation from the marriage act to the court.** Copy the court, judgment date and case number where given [S110]. Use them to identify the court series for the judgment and check whether files survive [S611]. According to the available excerpt, Calzareth suggests checking each former spouse for remarriage or a separate household after the divorce [S605†].

**Identify the writer before assigning a relationship from a first-person phrase.** Estes’s Schnait burial example turns on the pastor’s reference to his sister [S322]. Match the hand to a signed entry or another identified sample and check who served the parish at the time. For Württemberg, use the *Pfarrerbuch* to check the appointment [S327]. Record the kinship as the identified writer’s statement. If the writer is uncertain, preserve the wording and leave the relationship unresolved.

**Look for the ancestor as a sponsor or witness in an associate’s entry.** According to Schober’s advice in the available transcript, take the family’s baptismal sponsors and marriage witnesses as leads to the associates’ own records [S630†]. Browse their marriages and their children’s baptisms for the ancestor in the witness and sponsor lines. A reported German example uses an earlier baptism naming the sponsor’s father as a lead when a later marriage omits the parents [S631]. Record the role and any identifying details from the entry, and verify any proposed family link separately.

- **Keep a named sponsor separate from a proxy.** When a baptism names someone acting in the sponsor’s place, transcribe the clause, record each person’s role, and mark an uncertain reading for image review. A translated extract can suggest which words to check in the original [S43].
- **Check illegitimate baptisms for a later note.** Read to the foot of the page for a father’s name, the later act and its date. If the note or another source identifies the local Amt, search its records for the legitimation separately [S24], [S25].
  - Search the child under both surnames. Later records, such as an emigration index, may use the father's name. [S24], [S25]
- **Treat the presenter's legal dates as leads.** He links naming the father to an 1826 ordinance and links the child taking the mother's status to a 1677 law, framed in Bavarian and Prussian terms. Do not apply these rules to Württemberg, other states or other periods without checking the law that applied. [S24], [S25]
- **Verify the meaning and timing of a cross beside a baptism.** Check the register’s notation and later marriage and burial records. A reported marked baptism could still be matched provisionally to a marriage about thirty years later [S35]. The mark alone cannot establish that the child died in infancy.

## Close with a recovery packet

Return the following:

- **Locality resolution:** the literal strings, the candidate readings with the gazetteer and entry used, the chosen place and why, the rejected namesakes, and the Kreis/state nesting.
- **Jurisdictions:** each confession's parish, StdA, AG and BKdo, each marked as held in the town or by a named other town.
- **Territory and names:** territories by period, the modern foreign name, and the catalogue search terms.
- **Versions:** a version classification for each image, with separate locators.
- **Entry text:** a full transcription that includes the marginal and closing notes, with separately labelled sponsor and proxy roles when the entry distinguishes them.
- **Status flags:** verified on the original image; gazetteer-stated; derivative-only; volume lost/unavailable (with the last entry number seen); or access-pending (only after the portals and catalogue were rechecked, with the check date).
- **Next step:** the next record that would decide the case (court legitimation file, house-owner book, muster roll, Sammelakte, marginal-note reference, or the other register version).

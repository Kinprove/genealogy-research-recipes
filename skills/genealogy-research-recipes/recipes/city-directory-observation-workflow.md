---
id: "city-directory-observation-workflow"
title: "Build a checked city-directory observation series"
summary: "Build a comparable series of city-directory names, addresses and occupations from checked editions and sections."
kind: "records"
scope: {"platforms": [], "tasks": ["a known address with unknown names, surrounding locality sections, abbreviation keys, index errors, address/occupation changes or a person missing from one directory edition."]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "CITY-DIRECTORY-OBSERVATION-WORKFLOW-01", "text": "A gap in a database's editions and an absent entry on inspected pages are different results. Neither alone establishes why the person is missing."}]
handoff: ["land-index-book-series-recovery"]
checked: "2026-10-07"
checked_basis: "checked 7 October 2026"
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "request"], "contact": ["contact"]}
router: {"section": "Records by type", "group": "Land, tax, probate and directories", "order": 3730}
---

# Recipe: Build a checked city-directory observation series

## Contents

- Goal
- Before starting
- 1\. Audit the editions and their internal sections
- 2\. Extract comparable rows without importing the index's mistakes
- 3\. Sort the series into questions you can investigate
- 4\. Describe gaps before assigning events to them
- Prompt pattern

## Goal

Turn city-directory entries into a comparable series of names, addresses and occupations.
Preserve which editions and locality sections you inspected, so a missing result does not
silently become a move, death or identity conclusion.

## Before starting

Choose a person or bounded surname group, locality and edition-year range. Keep an image
locator with every extracted entry. Use the directory's own wording for names and addresses;
put expanded abbreviations and proposed identity groups in separate fields.
The worksheets below work with manually read images or copied index rows.

## 1. Audit the editions and their internal sections

**Privacy gate:** <!-- privacy-gate: third-party-tool --> CompGen receives the directory subject's name, historical locality or occupation and any edition filters entered in its address-book or DES search. For the Stendal edition search, CompGen also receives the historical firm name, address or owner filter used for the query. Apply the privacy gate in `SKILL.md` before submitting person-specific terms or the Stendal edition query. For anyone who may be living, follow the Living people rule and keep their details out of the query.

1. List the editions actually available at each repository. Record individual years and gaps,
   rather than treating a collection's broad date range as uninterrupted coverage.
2. Open a volume's title page, contents and section headings. A directory named for one city
   can include separate alphabetic sections for surrounding communities or a county taxpayer list.
3. Record which section should contain the target and which you inspected. Inspect another
   relevant locality section when the first does not contain the expected entry.
   The contents may also show a separately printed racially segregated section; inspect it before
   recording no entry, and treat a no-hit as especially weak where a group was poorly canvassed.
   The [presenter's warning](https://www.youtube.com/watch?v=d39IOclm3wU) motivates this check
   without showing which editions used such sections.
4. Save the abbreviation key for that edition. Decode an entry with that key before expanding
   residence, boarding or occupational abbreviations.
5. Mark an inaccessible edition or uninspected section separately from an inspected section
   with no matching entry. [S2, S3, H1]
   Before marking an inspected edition 'no entry', also search its late-additions, changes,
   errata, 'removals and corrections' and necrology pages at the front and back of the volume.
   These sit apart from the main alphabetical list. Record whether each was found and inspected.
   A search of the index or main list alone is not an inspected-edition negative. An entry on
   these pages is a separate observation that may correct the main list or the previous edition.
   It shows the compiler's addition, not an arrival or move date, and gives no destination unless
   one is printed. An empty late list does not prove absence either, and such pages vary by
   edition. See the [Cleveland 1915](https://www.youtube.com/watch?v=VcsuFFgIrWw),
   [1814 Philadelphia](https://www.youtube.com/watch?v=b2O3BFQZ4mg),
   [Lisa Lisson](https://www.youtube.com/watch?v=31IdUHAYlKw),
   [removals](https://www.youtube.com/watch?v=a7aEIGoVXJw) and
   [late-update](https://www.youtube.com/watch?v=NmtuDJBE5eQ) examples.
6. For a former-resident directory, read the foreword to identify the addresses' roles.
   The 1949/50 Breslauer Adressbuch lists later addresses of former Breslau residents but
   orders entries by earlier street and house number. The ordering address is a lookup key;
   do not record it as residence in the titled city at publication. [S4]
7. From the title page, introduction or back matter, copy any stated coverage or canvass period
   (such as a directory 'for the year ending' a given month) and any stated inclusion rule (such
   as males over a stated age, widows, female heads of household or women in business),
   recording that rule with its locator beside the coverage row. If no period or rule is found,
   record that and leave the rule unknown. [S20] Judge a presence or absence against that period
   and rule, not the cover year. Someone who arrived after the canvass, or who falls outside the
   rule, is not a gap. Also check the business or classified section. Copy a firm listed under another household member's
   initials exactly, without saying whose it is. A son's first listing under an age rule gives at
   most a birth-year bound, because a move or an omission can also explain it. Rules differ by
   edition and may not have been applied consistently. See the
   [Cleveland title page](https://www.youtube.com/watch?v=VcsuFFgIrWw),
   [South Haven examples](https://www.youtube.com/watch?v=xjLPo2MMuHs),
   [front-matter tip](https://www.youtube.com/watch?v=8i1MYac23ec) and
   [Hayward firm case](https://www.youtube.com/watch?v=68DpL1IWZHc).
8. For a trade directory such as 'Вся Россия', read the inclusion rule in the volume itself. Posters in a [trade-directory discussion](https://forum.j-roots.info/viewtopic.php?f=4&t=4667) say only larger or guild-paying traders appeared, so a small trader's absence is weak. The town printed can be where the trader registered capital or traded rather than lived. A same-name hit in another town is therefore neither ruled out nor matched.
9. For a German town, search CompGen's Datenbank Historischer Adressbücher (adressbuecher.genealogy.net), a free index of transcribed address-book entries searchable by name and place. Also run CompGen's separate DES address-book search, which covers further books, and look for page images in CompGen's DigiBib. A hit is an index row: use it for yearly residence and occupation only after opening the edition, and cite the edition, place and page. [S25]

   Start with the merged search described within the available excerpt of CompGen's launch announcement [S111 @2026-12-11]. It brings together legacy offline transcriptions and imported DES projects [S112 @2026-12-11], [S113 @2026-12-11], [S116 @2026-12-11]. Use the separate DES search in step 9 when a book is still being transcribed or its import is pending [S113 @2026-12-11], [S114 @2026-12-11].

   Query the merged index by a deceased subject's name, an individual locality or an occupation. Narrow the results with the available facets. Use the facet counts to see which displayed values are most frequent in that result set, and leave unlisted values open [S112 @2026-12-11], [S116 @2026-12-11]. For a province-wide question, search the individual localities from the place list and log which ones you covered [S117 @2026-12-11]. If a broad occupation search misses, try the terms printed in the books, including abbreviations [S112 @2026-12-11].

   Use CompGen's [Karte aller Orte](https://adressbuecher.genealogy.net/place/map), reported in the October project roundup, to locate places represented in the transcribed database [S26† @2026-12-11], [S123 @2026-12-11]. Check the book list for the exact edition and verify its locality section in the volume. If the locality has no pin, check the place list before recording a coverage gap [S124 @2026-12-11].

   To look for editions beyond the transcribed index, use the *Bibliographie historischer Adressbücher* in GenWiki's address-book portal [S127 @2026-12-11], [S128 @2026-12-11], [S133 @2026-12-11]. On the edition's bibliography page, record the holding library when listed and follow **Digitalisat** to the scans when linked, including copies in CompGen's DigiBib [S127 @2026-12-11], [S130 @2026-12-11]. Record holdings and image access separately in the coverage row.

   To check where the bibliography has coverage, open the **Adressbücher** layer in [CompGen GeoVis](https://geovis.genealogy.net/?o=ab). Its pins cover georeferenced localities from GenWiki's bibliography, including places that appear inside a volume titled for another town [S128 @2026-12-11], [S129 @2026-12-11], [S123 @2026-12-11]. Use the pin to identify a candidate edition and verify coverage in the volume's locality section.

   Check the merged database homepage for recent books and the DES Project selection list for books still being transcribed [S114 @2026-12-11], [S115 @2026-12-11]. For a book whose transcription or import is pending, record a merged-index miss as unresolved coverage [S113 @2026-12-11], [S114 @2026-12-11].

   Open the edition's project description from its title in [DES Project selection](https://des.genealogy.net/start/selectProject) or from GenWiki's [Adressbuch in der Online-Erfassung category](https://genwiki39.genealogy.net/Kategorie:Adressbuch_in_der_Online-Erfassung), as reported in the October roundup's search-result excerpt [S172† @2026-12-11], [S173 @2026-12-11], [S174 @2026-12-11]. Check the edition's transcription notes for the sections scheduled for capture [S179 @2026-12-11]. Confirm completion on the DES project's start page. The 1874 Zittau book can appear in the wiki category even when its DES project says complete [S173 @2026-12-11], [S175 @2026-12-11].

   If the edition is missing from DES Project selection, follow **Adressbuch in der Online-Erfassung/fertig** under **Unterkategorien** on the GenWiki category page and look for the exact title and year among completed DES transcriptions [S173 @2026-12-11], [S191 @2026-12-11].

   For the completed *Einwohner-Verzeichnis der Insel Usedom 1939*, open the [edition's DES search](https://des.genealogy.net/usedom1939/search/index) listed in CompGen's roundup and linked from the GenWiki edition description [S191 @2026-12-11], [S192 @2026-12-11], [S193 @2026-12-11], [S194 @2026-12-11]. Search the Usedom form by a deceased subject's surname, using **Ortsname** for the period locality [S193 @2026-12-11]. Check the edition contents for the locality section before interpreting a miss [S192 @2026-12-11].

   For the 1939/40 Koblenz and Höhr-Grenzhausen volume in CompGen's roundup [S215 @2026-12-12], open the [edition's DES search](https://des.genealogy.net/koblenz_1939_1940/search/index). Search the Koblenz form by a deceased subject's surname and try **Vorort** for a Koblenz suburb [S216 @2026-12-12]. In the [dilibri scan contents](https://www.dilibri.de/rlb/periodical/structure/192698), use **Abteilung III** to check a suburban street and **Abteilung XI** to check a Höhr-Grenzhausen resident [S217 @2026-12-12].

   For the 1935 Kreis Wohlau volume in CompGen's roundup [S215 @2026-12-12], open the [edition's DES search](https://des.genealogy.net/wohlau1935/search/index). Search the Wohlau form by a deceased subject's surname and the period locality in **Ortsname** [S218 @2026-12-12]. In the [Wrocław scan](https://bibliotekacyfrowa.pl/Content/140013/PDF/GSL_P_26204_II_72727.pdf#page=4), check a district village in **Gemeinden des Kreises Wohlau**, beginning on printed page 41. For Steinau an der Oder, use the city's own alphabetical residents list, beginning on printed page 167 [S219 @2026-12-12].

   For the 1890/91 *Nassauisches Adreßbuch* in CompGen's roundup [S246 @2026-12-12], open **Search** on the [completed Nassau DES project](https://des.genealogy.net/nassau1890-91/list/overview) [S247 @2026-12-12]. Search the Nassau form by a deceased subject's surname and use **Ortsname** for the period locality [S248 @2026-12-12]. In the [RheinMain library's scan contents](https://hlbrm.digitale-sammlungen.hebis.de/adressbuecher-hlbrm/periodical/structure/3092934), choose a municipality under **Landkreis Wiesbaden** or **Kreis Höchst a. Main** for a district lookup. For Wiesbaden city, use the separate **Wiesbaden** section starting on printed page 370 [S249 @2026-12-12].

   For the 1930 Tübingen city and district directory in CompGen's roundup [S246 @2026-12-12], open **Search** on the [completed Tübingen DES project](https://des.genealogy.net/tuebingen1930/list/overview) [S250 @2026-12-12]. Search the Tübingen form by a deceased subject's surname and use **Ortsname** for the period locality [S251 @2026-12-12]. In the [city's scan](https://www.tuebingen.de/Dateien/adressbuch1930.pdf#page=6), browse Part 8 from printed page 257 for the district municipalities. For Waldhausen, browse the separate list under Bebenhausen on printed page 258 [S252 @2026-12-12].

   For the 1930 Kreis Achim directory in CompGen's roundup [S262 @2026-12-12], open **Search** on the [completed Achim DES project](https://des.genealogy.net/achim1930/list/overview) [S263 @2026-12-12]. Search the Achim form by a deceased subject's surname and use **Ortsname** for the period locality [S264 @2026-12-12]. Use the Geschichtswerkstatt Achim [library inventory](https://www.geschichtswerkstatt-achim.de/wp-content/uploads/2024/09/Bibliotheksbestand-Stand-2024-09-08.pdf#page=7), entry `ACH00145`, as a holdings lead for checking the printed edition [S265 @2026-12-12].

   For the 1891 Kreis Hattingen directory in CompGen's roundup [S262 @2026-12-12], open **Search** on the [completed Hattingen DES project](https://des.genealogy.net/hattingen1891/list/overview) [S266 @2026-12-12]. Search the Hattingen form by a deceased subject's surname and use **Ortsname** for the period locality [S267 @2026-12-12]. For a village in the historical Amt Herbede, use the [Stadtarchiv Witten finding aid](https://www.kulturforum-witten.de/de/stadtarchiv/bestaende/digitale-bibliothek-des-vereins-fuer-computergenealogie/) to locate printed pages 116–151 of the county volume [S268 @2026-12-12]. Check those pages before interpreting a miss.

   For the 1930/31 Görlitz directory reported complete in the search-result excerpt of CompGen's June roundup [S253† @2026-12-12], open **Search** on the [Görlitz DES project](https://des.genealogy.net/goerlitz1930/list/overview) [S254 @2026-12-12]. Search the Görlitz form by a deceased subject's surname and use **Ortsname** for the period locality [S255 @2026-12-12]. From [GenWiki's edition contents](https://genwiki39.genealogy.net/G%C3%B6rlitz/Adressbuch_1930), open the residents' list at scan image 41 for Görlitz, 211 for Groß-Biesnitz, 212 for Klein-Biesnitz or 213 for Posottendorf-Leschwitz [S256 @2026-12-12]. For a non-owner at a known address, browse the street pages because the street-list transcription captures only house owners [S256 @2026-12-12].

   When an edition's status is unclear, check *Adressbücher* on CompGen Discourse, the project update channel reported in the October roundup [S26† @2026-12-11], [S125 @2026-12-11]. Match the notices by directory title and edition year. Record the latest notice's date and whether it announces a start, completion or restart.

   A database no-hit is not an inspected-edition negative. Check CompGen's GenWiki address-book portal for whether that edition is listed in DigiBib but not yet transcribed, or was transcribed only partly (for example, only up to a certain surname). If so, page through the DigiBib scans. Where the volume's alphabetical name register has been broken down for navigation, as in some big-city series, jump through it to the surname. Record which layer you searched: transcribed database or page images. [S26]

   Find the 1867 and 1900 Stendal editions reported in CompGen's 2025 post [S153† @2026-12-11] in the DES search project list [S154 @2026-12-11]. For a Stendal year without a listed project, look for the volume in DigiBib and browse its relevant section before recording a negative.

   For the detailed search reported in CompGen's 2025 post [S153† @2026-12-11], open the [1900 Stendal DES form](https://des.genealogy.net/stendal1900/search/index) [S155 @2026-12-11]. Enter the historical firm name in **Firmenname**. Use **Adresse** for the historical street and number or **Eigentümer** to narrow an ownership query. Verify the match and any stated role on the printed page.

   For a locality in the 1911 political district of Trautenau (Trutnov) [S177 @2026-12-11], open the [district's DES search](https://des.genealogy.net/trautenau1911/search) reported in the October roundup's search-result excerpt [S172† @2026-12-11], [S176 @2026-12-11]. Enter the period locality in **Ortsname**. Check the printed locality section before recording a city or village match.

   For the 1874 Zittau edition, open the [edition's DES search](https://des.genealogy.net/zittau1874/search) reported in the October roundup's search-result excerpt [S172† @2026-12-11], [S178 @2026-12-11]. Search by a deceased subject's surname and verify the listing on the printed page. For a factory in the Zittau Chamber of Commerce and Industry district, follow *Uebersicht ... Fabrikgeschäfte* from the GenWiki edition contents to image 179 in the SLUB scan [S179 @2026-12-11]. Check the factory overview even when the name search in the city listings misses.

   For Suderwich or another community in the historical Amt Recklinghausen, use the [1914/15 Amt edition's DES search](https://des.genealogy.net/amt_recklinghausen1914-1915/search/index) from CompGen's September roundup [S180 @2026-12-11], [S181 @2026-12-11]. Search the Amt form by a deceased subject's surname and the period locality in **Ortsname**. Keep the Amt volume and the separate 1914 Recklinghausen city directory on separate coverage rows [S182 @2026-12-11].

   For a 1911 lookup in Schleswig-Holstein, Lauenburg or the Principality of Lübeck, use [Ibbeken's edition search](https://des.genealogy.net/schleswigholstein1911/search/index) from the September roundup [S180 @2026-12-11], [S183 @2026-12-11]. Search Ibbeken's edition by a deceased subject's surname and the period locality in **Ortsname**. For Eutin, enter Eutin as the locality and use the Principality of Lübeck as the jurisdiction when checking the printed section [S184 @2026-12-11].

   For the town or district of Nagold in 1936, use the [DES search for volume II](https://des.genealogy.net/nagold1936/search/index) of *Schwarzwald-Adreßbuch* from the September roundup [S180 @2026-12-11], [S185 @2026-12-11]. Search the Nagold form by a deceased subject's surname and the historical municipality in **Ortsname**. In the [Kreisarchiv Calw contents](https://digital.kreisarchiv-calw.de/content/structure/88616), open the municipality's section to check the printed pages. For Altensteig, check whether you need the town's resident list or the Altensteig-Dorf list under the district municipalities [S186 @2026-12-11].

   When a project announces a re-transcription to fix capture errors, check the printed pages for misses even within the earlier capture's stated range. For the 1950 Viersen–Dülken–Süchteln directory, the earlier capture ran through Jägers in the Viersen residents' section, and the project announced a full re-transcription because of errors, as reported in the project notices [S26†], [S126].

   Do not skip an address book whose DES transcription is still in progress: data entered through DES can be searched by anyone at once, so a partly entered book can already return hits [S24 @2026-11-12], [S28 @2026-11-12]. A miss in such a book is the partial-transcription case above, not a negative.

   The 1949/50 *Breslauer Adressbuch* lists postwar addresses of former Breslau residents, as reported in CompGen's indexing-day excerpt [S140† @2026-12-11] and documented in Martin-Opitz-Bibliothek's catalogue [S141 @2026-12-11]. Search for a deceased former Breslau resident by surname in the [edition's DES search](https://des.genealogy.net/breslau_adressen/search) even when the former street and house number are unknown [S142 @2026-12-11]. Verify the later address in the printed entry.

   **Privacy gate:** <!-- privacy-gate: contact --> CompGen's address-book team receives the sender's email address and the proposed edition's title, locality and year. Apply the privacy gate in `SKILL.md` before sending. Keep names of research subjects, case notes and scans out of the proposal.

   If the user wants a specific historical address book digitized or indexed, use CompGen's project proposal route [S269 @2026-12-12]. Email the address-book team at <info@adressbuecher.net> with the title, locality and edition year [S262 @2026-12-12]. Record the proposal separately from the edition's observed access status.

Before you call an edition missing, find out which directories were published for the place and where they are held. For a U.S. place, uscitydirectories.com lists directories by state and locality with the repositories that hold them; its pages carry a 2002–2005 copyright, so a year it omits is unlisted there, not unpublished [S32 @2026-11-14], [S36 @2026-11-14], [S42 @2026-11-14]. The Library of Congress guide *United States: City and Telephone Directories* indexes the Library's own city and telephone directories by state [S36 @2026-11-14], [S43 @2026-11-14].

If the needed U.S. city-directory edition is missing from Ancestry, FamilySearch or Fold3, check HathiTrust, following the presenter's example from the available excerpt [S163† @2026-12-11]. Use the city name and the word `directory` as the catalogue query [S164 @2026-12-11]. Check the record's **Viewability** list for the target edition year [S165 @2026-12-11]. Open the **Full View** copy and confirm the edition on its title page. Record a **Limited (search-only)** listing in the coverage row as an edition lead and leave page inspection open [S166 @2026-12-11].

To extend a deceased subject's U.S. address and occupation series past 1950, the latest federal population census open to the public [S225 @2026-12-12], follow Family Locket's directory lead to the Allen County Public Library Genealogy Center [S224 @2026-12-12]. For mid-century reels, select the state in the **City & County Directories** microtext search [S227 @2026-12-12], [S228 @2026-12-12]. For later print editions, including the Polk volumes, enter the locality in **Search catalog** on the Genealogy Center site [S226 @2026-12-12], [S232 @2026-12-12]. Confirm the exact locality, year and format before marking the edition held. Copy the address and any occupation from the printed listing.

For an edition missing online, check the local-history holdings of the library serving the town, following the lead from the available excerpt [S65]. Search its catalogue or holdings list by directory title or by locality and year, including print and microform holdings [S66], [S67]. Record the format and catalogue locator in the coverage row. Mark the relevant section as inspected only after viewing its pages.

For Los Angeles, browse the Los Angeles Public Library's digitized city and street directories in ResCarta [S58 @2026-11-20]. If the edition is missing there, check the library's City Directories Index for paper and microform holdings [S59 @2026-11-20]. Record a holdings match with its format and mark an edition viewable online only after opening its scans. A search-result extract from Nancy Hendrickson's guide points to both routes [S57† @2026-11-20].

For Ohio, start with the LDSGenealogy.com Ohio City Directories index and open the relevant county page [S60 @2026-11-20], [S61 @2026-11-20]. Check countywide listings as well as any section for the target locality [S62 @2026-11-20]. Follow the provider's link and verify access to the specific edition before marking it accessible in the coverage row.

If a small town has no listing in Ancestry's U.S. directory browse, check the larger cities in the same county [S3 @2026-12-11], [S146 @2026-12-11]. Record the available years and inspect each relevant edition's title page and contents for a section covering the town.

Identify each edition by its publisher as well as its place and year. In some cities competing publishers issued directories for the same year, and each can hold entries the other lacks, so give each its own coverage row and look for a rival before you treat a year as covered [S31], [S32], [S33].

Some U.S. directories marked Black or other non-white residents in the main list with an asterisk or an abbreviation such as `col'd`, besides or instead of printing them in a separate 'colored' section [S32], [S35]. Decode such a mark with the edition's key rather than reading it as a footnote, and copy it with the entry as the compiler's designation.

For England and Wales, search the University of Leicester's Historical Directories collection on its Special Collections Online: 689 trade and local directories from the 1760s to the 1910s, with at least one for every county, searchable by name, place and occupation and also available through Ancestry.co.uk [S37 @2026-11-14], [S38 @2026-11-14]. Then look under Directories on GENUKI's county pages for transcriptions and indexes, search Internet Archive for `directory` with the town's name, and check the county family history society's publications for transcripts [S37 @2026-11-14], [S41 @2026-11-14].

Before the 1841 census, an English trade directory can give a trader's street address and trade where the parish register gives only a village or district as the abode; place the address on a map close to the directory's date [S37], [S39]. Early directories listed only the chief inhabitants: gentry, clergy, professionals and the more substantial tradesmen. Later ones grew to cover most heads of household but still left out labourers, servants and the poor, so an absence from any of them is weak evidence [S37], [S39], [S40]. Some directories before about 1823 give only a surname and a trade, with no address [S39].

**Artifact:** One coverage row per edition and relevant section:
repository, directory title, publisher, edition year, locality/section, available/access status,
section image range, inspected range, abbreviation-key locator and result.

**Check:** The year and locality come from the volume, not only its database label. Another
repository's copy of that same volume supplies another access route, not another observation.

### Regional finding aids

For a historical Hessian locality, check the scans from the Marburg state archive that CompGen describes [S244 @2026-12-12]. Under **Kooperation** on the [GenWiki archive page](https://genwiki39.genealogy.net/Hessisches_Staatsarchiv_Marburg), follow **Literatur des Hessischen Staatsarchivs in der DigiBib** [S245 @2026-12-12]. Match the period locality and edition year before recording coverage.

For Wuppertal, check the DigiBib scans from both the city archive and the city library for the target year [S199 @2026-12-12], [S200 @2026-12-12]. Look under the period locality, including Elberfeld, Barmen, Cronenberg, Amt Langerfeld with Nächstebreck, or Vohwinkel, as reported in CompGen's 2025 announcement [S197† @2026-12-12], [S198 @2026-12-12]. Check the locality sections in district volumes such as Kreis Mettmann and Kreis Lennep before marking the place covered [S198 @2026-12-12].

If the Wuppertal edition is missing from DigiBib, follow **Adressbücher für Wuppertal** from the [city archive's family research page](https://www.wuppertal.de/kultur-bildung/stadtarchiv/familienforschung/400_Stadtarchiv_Familienforschung.php) to GenWiki [S201 @2026-12-12]. Use the edition entry to find another scan provider or a holding institution, as reported in CompGen's 2025 announcement [S197† @2026-12-12]. For example, GenWiki lists the joint 1838 Elberfeld and Barmen volume under the University and City Library of Cologne [S202 @2026-12-12]. If you find a holding without a scan link, record the institution and its stated viewing format, using the city archive's **Historische Adressbücher** page for its on-site access details [S203 @2026-12-12].

After a CompGen MetaSuche miss for a Jena-area locality, open its GOV entry and follow the link to the GenWiki place article where present. Check the dated parent jurisdiction's article as well for address-book leads [S156 @2026-12-11], [S157 @2026-12-11]. If those links leave gaps, use **Adressbücher Jena** on the [city archive's family research page](https://service.jena.de/de/familienforschung) and check which editions cover the locality [S158 @2026-12-11].

For a 1917 Gera address, use **Gera, 1917** (Ancestry collection `30881`) as the catalogue lead for the *Stadthandbuch der Haupt- und Residenzstadt Gera* cited by *The Legal Genealogist* [S221 @2026-12-12], [S222 @2026-12-12]. The [GenWiki inventory of Ancestry address books](https://genwiki39.genealogy.net/index.php?pagefrom=D%C3%BCsseldorf%2FAdressbuch+1850&title=Kategorie%3AAdressbuch_bei_ancestry.de) lists the edition as **Gera/Adressbuch 1917** [S223 @2026-12-12]. Check whether the images open in your account, then confirm the edition on its title page and copy the address from the printed entry.

For Paderborn, use the archive's [digital reading room](https://www.archive.nrw.de/stadt-und-kreisarchiv-paderborn/digitaler-lesesaal) reported in CompGen's 2022 post [S159† @2026-12-11]. Open the PDF linked for the exact edition under **Adressbücher der Stadt Paderborn und der Altkreise Büren und Paderborn**. The list includes selected city editions from 1883 and combined city and county editions for 1952, 1956 and 1960 [S160 @2026-12-11]. Check the edition's own locality sections before counting county coverage.

For the Trinidad, Colorado, directories described by Family Locket [S3 @2026-12-11], look up Polk's Trinidad city directory in the FamilySearch Catalog. In **Film/Digital Notes**, check the access message for the film containing the target edition and use the viewing route it specifies [S161 @2026-12-11]. For the 1921 edition, the Midwest Genealogy Center's holdings list gives microfilm `0407102` as another route [S162 @2026-12-11].

For a 1920s Worcester, Massachusetts, edition missing from Ancestry, follow the Family History Library microfilm lead from the available excerpt [S167† @2026-12-11]. Look up *Worcester (Massachusetts) city directories* in the FamilySearch Catalog. Use the slides' reel numbers `1612178` for 1921 and `1612181` for 1927 to identify those editions [S168 @2026-12-11]. Check **Film/Digital Notes** for how to view the target edition [S169 @2026-12-11]. If access remains unresolved, check Worcester Public Library's local history directory holdings for that year [S170 @2026-12-11]. Place the inspected listings in edition order between the census observations.

For historical Bremen names and addresses, open the Staats- und Universitätsbibliothek's *Bremer Adressbuch* series. Choose the edition from the year list, which includes the 1862 and 1863 volumes cited in the comparison reported by *The Legal Genealogist* [S118† @2026-12-11], [S119 @2026-12-11]. Use the resident list for a name and the street list for an address where the edition has both [S120 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Saxorum receives the deceased directory subject's name or historical street name entered in its search, along with the locality and year filters. Apply the privacy gate in `SKILL.md` before submitting person-specific terms. For anyone who may be living, follow the Living people rule.

For Dresden and other Saxon places, check Saxorum's [locality list](https://www.saxorum.de/adressbuecher/map), then select the locality and year in SLUB Dresden's [historical address-book search](https://www.saxorum.de/adressbuecher/) [S127 @2026-12-11], [S131 @2026-12-11], [S132 @2026-12-11]. Enter a deceased subject's name or the street name used in that edition. Saxorum indexes the first entry on each indexed page. Treat the results as page leads, and turn forward if the entries continue. If an edition lacks a searchable section, check the volume in SLUB's Digital Collections [S131 @2026-12-11].

In Saxorum, open the edition's business or government-office directory where available. Check the original contents for additional sections. Open any associated map or photograph that helps place the listing, and keep its locator alongside the directory page [S127 @2026-12-11], [S131 @2026-12-11].

For historic Belfast and Ulster, start with the Public Record Office of Northern Ireland's scanned street directories, 1819–1900 [S68 @2026-11-22], [S69 @2026-11-22]. In a Belfast volume, try the street list for an address and the alphabetical or trade list for a person or firm. For a provincial town, open its own section and check the lists of inhabitants and trades. The run has gaps and the provincial sections omit many residents [S69 @2026-11-22].

For European address and telephone directories, check the Library of Congress's country guides for holdings and format [S70 @2026-11-22], [S71 @2026-11-22]. For example, the Belgium guide separately lists uncatalogued directories. Use its inventory alongside the catalogue and verify access for the specific edition [S72 @2026-11-22].

For Central or Eastern Europe, try Genealogy Indexer for historical business, address and telephone directories [S70], [S73]. Check Kleinwaks's directory inventory for the locality. Use the edition's title and page for each observation [S73].

For a historical Sudeten German locality, use GenWiki's **Adressbuch im Collegium Carolinum e.V. (München)** category to find the volumes reported in CompGen's June 2025 announcement [S204† @2026-12-12], [S205 @2026-12-12]. Match the period town or district and edition year. For Karbitz or Türmitz in 1907–08, start with the [Aussig-Karbitz district entry](https://genwiki39.genealogy.net/Aussig/Adressbuch_1907-08) [S206 @2026-12-12]. For Kladrau or Tschernoschin in 1912, use the [Mies district entry](https://genwiki39.genealogy.net/Mies/Adressbuch_1912) [S207 @2026-12-12]. Follow **Digitalisat** to DigiBib and inspect the locality section before recording coverage.

For a historical photographer in Lauban, follow the local directory lead suggested in CompGen's post [S209 @2026-12-12]. If 1938 falls in the target range, browse **Photographen** on [printed page 98 of the Lauban city trade section](https://digital.martin-opitz-bibliothek.de/fileadmin/export/0462247-1938_periodical/images/full.pdf#page=108) in the county volume [S210 @2026-12-12]. From the [volume's contents](https://digital.martin-opitz-bibliothek.de/resolver/0462247-1938), also check **Alphabetisches Einwohner-Verzeichnis der Stadt Lauban** [S211 @2026-12-12]. Limit a miss to the edition and sections you inspected.

For a Polish locality, check **Geography & Maps** on PolishRoots for leads to specific editions, including commercial and city directories [S70 @2026-11-22], [S74 @2026-11-22]. Check which places and years the linked edition actually covers.

For Azerbaijan in 1924, look up S. E. Altshuler's *Весь Азербайджан* in Presidential Library catalogue record `720665`, which identifies the library's digital copy and the original at ГПИБ [S104 @2026-12-06]. Record 1924 as the title year and [1925] as the publication year of the Baku imprint [S104 @2026-12-06].

For industry, trade and agriculture in the North Caucasus and Transcaucasia, look up M. S. Shapsovich's *Весь Кавказ* (Baku, 1914) in Russian State Library catalogue record `01004201419`. Use **Читать онлайн** for the free reader or note `FB U 189/449` for the working microfilm copy [S105 @2026-12-06]. Its scope is industry, trade and agriculture, so a missing name does not show that the person was absent [S105 @2026-12-06].

In MyHeritage's historical record catalogue, open **Directories, Guides & References** and narrow by region to find collections with different coverage [S76 @2026-11-22], [S77 @2026-11-22]. Check the individual collection description before using its date range on the coverage sheet.

For Greek addresses and occupations, look for MyHeritage's *Greece, City Directories, 1901-1947* and check the list of selected business and resident directories before searching [S75], [S78]. Preserve the Greek text and its Latin-script transliteration separately, with the directory title and year [S75].

In the National Library of Finland's Digi service, look under **Aikakauslehdet > Almanakat ja kalenterit**, using the collection selector and the place-of-publication filter. Check the collection name in your session and screen Helsinki results by title to remove university almanacs from the city-directory search [S83 @2026-11-22], [S85 @2026-11-22]. If the filter leaves gaps or the menu has changed, use the Genealogical Society of Finland's locality list to open the individual titles and supplements [S84 @2026-11-22].

To browse from the **Kokoelmat** tab Kyläkoski describes [S85 @2026-12-12], open **Almanakat ja kalenterit** under **Aikakauslehdet** and select **Näytä kaikki niteet** [S83 @2026-12-12]. If the menu is unavailable, follow **Linkki verkkoaineistoon** in the [National Library's Finna collection record](https://www.finna.fi/Record/fikka.5858235) [S238 @2026-12-12].

For a nineteenth-century Helsinki student, consult the term issue of *Suomen yliopiston luettelo* for the student's reported address [S85], [S86], [S87]. Keep the term of the first address found separate from matriculation. Compare it with the street and number a relative reported in the general directories, recording the term or edition year for each row. Search across the overlapping series *Adressbok och yrkeskalender för Helsingfors* and *Adresskalender för Helsingfors stad* when the title you started with skips a year [S84], [S86].

For a historical Paris firm, look up the appropriate year of *Annuaire-almanach du commerce* through the Bibliothèque nationale de France's catalogue link to Gallica. Search the Paris listings for the firm. Record the printed partners and their roles with the edition and page before looking for separate evidence of when the partnership began or ended [S89 @2026-11-22], [S90 @2026-11-22].

For a German name in 1854 Paris, follow CompGen's lead to the *Adressbuch der Deutschen in Paris von 1854* [S212 @2026-12-12]. Download `adressbuch1854_v2.csv` from [Zenodo version 2](https://zenodo.org/records/7427439) and filter it locally by surname. Verify candidates against the page images in `SD.zip` from the same release [S213 @2026-12-12]. Limit a miss to the directory's listings of self-employed Germans in Paris and nearby suburbs [S214 @2026-12-12].

## 2. Extract comparable rows without importing the index's mistakes

1. Locate the surname group or candidate entry using the volume's actual arrangement.
   If the name index fails, browse a relevant alphabetical section only when one exists,
   and compare the printed entry with its indexed name. For a former-resident list, use
   the former street/house as a lookup key only when the foreword or heading confirms
   that ordering and the former address is available. If the required key is unknown
   and no usable index supplies another route, leave the entry unlocated and record
   the lookup as unresolved. Do not invent an alphabetical or DES route. [S3, S4]

   If Find in a local PDF viewer misses the surname, browse the relevant community sections by hand. Start a fresh surname lookup in each section with its own alphabetical run and log the pages inspected [S3].

   If a long surname run looks unordered, test other sort keys before scanning every line. Within one surname, some volumes sorted entries by occupation, men before women, and filed a widow under her late husband's occupation, e.g. 'verwitwete Hauptmann'. Look for her under that word and copy the printed form. A [Berlin address-book discussion](https://forum.ahnenforschung.net/forum/thread/2950717/) states this for Berlin up to about 1925. Do not assume it for other cities or years, and treat the widow wording as status, not a death date (section 3, step 8).

   If the names listed at a dated address are unknown, no usable street or reverse
   lookup exists, and the entries print addresses, a finite pass through the relevant
   locality section or volume in its actual arrangement can recover literal
   street/house-number matches. Add each match to the existing observation table
   and record the inspected range. A page-by-page search of the 1812 Bremen directory found two occupants at house no. 16, leaving the servant’s employer unresolved [S22].

2. Copy the entry as printed, including initials, spouse wording, occupation and address when
   present. Preserve uncertain readings. Keep any normalized name in a separate column.
3. If copying a site's tabular index into a spreadsheet, take the header once, paste subsequent
   records beneath it, and add the correct edition year to every imported row.
4. Compare imported fields with the image. Information printed next to a name can be a locality
   or post office rather than another given name; retain the correction and the original index value.
   Check the source image for ditto marks before splitting an indexed name. One index combined two people whose names the directory printed separately [S11]. Create one observation per printed person, expand the ditto only from its referenced line and retain the original index row for comparison.

Based on the available excerpt, a San Antonio preservation handout illustrates `r` as renter and `rear` as an accessory dwelling or multifamily address. Preserve `rear` in the printed address when it distinguishes a dwelling at the same house number. Check the edition’s own key before expanding `r` and record any confirmed renter status separately. This guidance is based on the available excerpt. [S270]

   If a county taxpayer list gives a post office after the name, label it as a post office and leave the residence address unknown unless the entry supplies it separately [S3].

   In a 1913 trade listing for a Kremenchug hotel, readers interpreted «Александровск., д. Соловья» as a street and a house owner, although the first reader had taken it for a town and village [S15]. Transcribe the address literally, check the edition’s key for «д.» and keep the proposed owner separate from the hotel operator until the expansion is verified.

   Record the fields and arrangement of a volunteer extract before searching it. A German directory transcriber kept just place, name and establishment and added an alphabetical surname sort [S18]. Return to the edition for the street, district, type of establishment and owner or lessee where printed. A field omitted from an extract stays unknown.
5. Check the first and last imported entries, remove repeated headers or interface text, and
   confirm that each row still has its year and locator. Manual extraction uses the same schema.
   [S1, S3]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The city-directory index provider receives the deceased subject's reordered name and any locality and edition-year filters. Apply the privacy gate in `SKILL.md` before submitting person-specific terms. For anyone who may be living, follow the Living people rule and keep their details out of the query.

For a deceased subject, rerun a failed city-directory name search with the first and middle
names reversed, following the advice from the available excerpt [S149†] and MacEntee's search
guide [S151]. Keep the locality and edition fixed. If a name part could be either a given name
or a surname, try the plausible field assignments [S150], [S152]. Keep the query order separate
from the printed name.

When a CompGen address-book project supplies a place match in the *Geschichtliches Ortsverzeichnis* (GOV), check it against the directory section and the GOV names and jurisdictions for that period [S134], [S135]. Keep the printed locality and the checked GOV identifier in separate fields. Leave the identifier unresolved when several places fit.

Compare historical German office and occupation titles from CompGen address-book entries against a local copy of OhdAB [S134], [S136]. Keep the printed title separate from the OhdAB term and identifier. Assign only the most specific category the printed wording supports, and leave the classification open if none fits.

Transcribe *Bäckergeselle* as printed and record “journeyman baker” as a separate gloss. Retain the journeyman rank when comparing occupations across editions. Leave rank open when the entry gives only *Bäcker*. [S271]

For an unclear dealer's title in a historical Manchester-area directory, test *fent dealer* as a possible reading, following the suggestion from the available excerpt [S233†]. Check the lettering against any matching entry for the person or firm in the trade or street list. Worrall's Bury listings use *fent dealer* [S234], and a period Cheshire glossary defines *fents* as cloth remnants [S235]. Keep the literal transcription and record the cloth-remnant gloss separately when the full title is confirmed.

When `Wwe.` follows a man's name, as in the Bremen example reported by *The Legal Genealogist* [S118†], expand it to *Witwe* (widow) [S121]. Record his widow as the listed person and retain the man's name in the literal transcription.

If the edition uses “Mrs.” followed by the husband's name, include that heading when looking for the wife, following the advice from the available excerpt [S145†] and the forms documented by the Boston Public Library [S148]. Transcribe the heading as printed and leave her own given name unknown if the heading supplies only his.

When a historical Finnish directory lists a widow under initials and identifies her by her late husband's trade, copy the initials as printed [S93]. Browse the same-period *henkikirja* by district and block and compare the household at the listed address [S92]. Record her given names in a separate field only when the household evidence identifies her.

For a consolidated hit for a deceased person in MyHeritage's U.S. City Directories, open the individual edition listings shown for the address [S108 @2026-12-11], [S109 @2026-12-11]. Treat MyHeritage's grouping as a proposed match across editions [S110 @2026-12-11]. Record one row per printed listing with its edition and page or image locator. Compare the printed names, addresses and occupations before grouping the rows, and count only the editions actually inspected.

If the entry date matters and the volume gives no canvass dates, search contemporary newspapers for the publisher's calls for submissions and publication announcements. Apply each notice only to the main volume or supplement it describes. Use the notices to bound when the address could have been supplied. If the listing was gathered ahead of the period it covers, consider whether it gives an intended address. Corroborate occupancy before dating the move [S88].

Give residence, business premises and other stated address roles separate fields. Where a historical Finnish listing gives a shop address or calls someone a property owner, compare the address with the same-period *henkikirja* (population and tax roll). Record the home, shop, property owned and tenancy separately when the records distinguish them [S92], [S93], [S95], [S99]. If only a contact address is given, keep residence open and compare independent records that place the person or household, such as an appointment or a record of a family event [S100].

**Artifact:** An observation table with these columns:

| Field | Preserve |
| --- | --- |
| Observation ID | A stable identifier for this row |
| Edition and section | Directory title, year, locality and section |
| Name | Printed form, indexed form if used, normalized form separately |
| Address | Printed street/number or locality/post-office wording |
| Other entry text | Occupation, spouse or other relationship wording actually present |
| Reading status | Image checked, index only, or uncertain reading |
| Locator | Repository/collection, volume, printed page, image link/number |
| Candidate group | A provisional identifier; leave competing groups separate |

For entries in a former-resident list, add these columns only where that structure applies:

| Field | Preserve |
| --- | --- |
| Former address / ordering key | Earlier street and house number as printed in the row or its heading, with locator |
| Later address as reported | Later address/place as printed, including care-of or household wording |
| Address-role and time basis | Foreword/heading locator, dates actually stated, and unresolved roles or dates |

**Check:** Do not import an index field as printed evidence when the image says something else.
An edition year identifies the volume; it does not by itself establish a residence date for
each printed address or an exact move date. Keep an unstated time basis unknown. [S4]

## 3. Sort the series into questions you can investigate

When people with the same or similar names could be confused, search for the subject and each plausible candidate in every available directory year in the period of interest and for a few years on either side [S63]. Compare their separate timelines by address and occupation [S64]. Report when each appears and how many distinct candidates the inspected editions support, keeping unresolved entries and coverage gaps visible.

When same-name directory listings differ in occupation, compare each listing's residential street and house number with the addresses in the subject's children's birth records, following Emily Garber's comparison from the available excerpt [S257†], [S258]. Check the named parents and what the address field describes before treating it as their residence [S259]. Use a matching residence to support the listing for the corresponding period. Leave an earlier same-name listing at a different address unassigned until evidence connects it to the same person.

When two immigrants' directory entries share an initial or abbreviated given name, compare the printed forms in edition order with the given names spelled out in a passenger list, as in the case from the available excerpt [S167†], [S168]. Compare each candidate's documented birth year with the interval implied by the census age on its reference date [S171]. Keep the literal names on their dated rows and leave the census link open if the names and ages still fit both candidates.

If a plausible directory entry has an extra given-name initial and the death may have been registered in Hamburg, identify the historical registry office and year before choosing a death index. Use the office-specific index for the formerly Prussian areas from 1874 through 1937. Use the *Generalregister* for old Hamburg from 1876 and for the formerly Prussian areas from 1938. When you have the relevant index, look up the surname locally and compare the indexed given names with the directory initial. [S272]

**Privacy gate:** <!-- privacy-gate: request --> Verify the Hamburg archive’s request channel, access and return scope for a copy of one death entry. Before sending the order reference, register year, entry number and any required requester name and return address to the archive, clear all identifying data and obtain permission from each living person whose details would be sent. Keep the work local if any condition remains unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Use the registry office, register year and entry number to locate the volume’s order reference in the Hamburg State Archives’ death-register finding aid for fonds 332-5. If the archive confirms the single-entry copy route and access, obtain the user’s approval for the exact request and clear the checkpoint before you request a copy of that death entry from the Hamburg State Archives using the order reference, register year and entry number. Compare the entry with the known evidence and leave the directory listing unassigned if several people still fit. [S272 @2026-12-20]

For a historical U.S. passenger manifest, use the stated final destination to choose the city directory [S242]. Browse the earliest available editions whose coverage could include the passenger after arrival, then the successive editions [S241]. Copy the passenger's listed address, occupation and any boarding status with each edition [S243]. Treat the manifest destination and any contact address as leads to residence.

When the manifest gives a U.S. contact's name and street address [S242], browse the last available directory for the contact's locality published before the sailing. Compare both the name and the street address [S241]. Log any match under the contact's name with the edition and page. Leave kinship and any stay with the contact open.

1. Append the next available edition using the same columns.
2. Sort complete rows by normalized surname and given name, then by edition year.
3. Compare occupation and address within each tentative group. Try an occupation-first or
   address-first view when repeated names remain ambiguous.
4. Keep raw spellings and initials visible while filtering variants. An initial-only filter
   may miss a spelled-out given name; inspect the records admitted and excluded by that filter.
5. When the volume has an address-arranged or reverse directory, use it to inspect the
   relevant street and nearby entries. Record those observations separately.
6. Create a question for each change or competing group, with the row IDs that caused it.
   A recurring name, occupation or address is a comparison clue, not an automatic merge. [S1, S2]
   Search the married woman’s own surname entry as well as her husband’s listing. Compare spellings, home and work addresses, occupation and employer across both entries. In a 1968 directory, Marion’s separate entry gave her occupation and workplace in Alexandria; the continuing occupation later suggested a remarriage [S10]. Record both row IDs and seek a marriage or other independent record before joining the names.

   If a business continues under one initial after a possible owner’s death, compare each edition’s name and occupation with the death and marriage records. Berlin researchers proposed that B. Fliegner could refer first to Bernhard, then to his widow Bertha in the egg trade [S16]. Keep the succession open until the dated entries support it. A different occupation on a death record merits a check against other identifiers.

   After a reported remarriage, search later editions by the earlier street address as well as by both surnames [S44], [S45]. Link the row IDs as a candidate sequence and use a marriage or other independent record to distinguish a surname change from a new occupant.

   For same-named people with different occupations at one historical Russian or Soviet address, locate the surviving house book (домовая книга) for that building and period. Its resident entries can help distinguish the people [S12], [S19]. If an authorized request is necessary, identify the volume by historical building and year. Compare the general and professional directories separately because their first listings may differ.
7. For a located former-resident entry with a reported later locality, use that place for
   one bounded follow-up, such as a later directory or a relevant civil-register search there.
   Keep it as a source-attributed lead; it does not establish a move at the edition date. [S4]

   Look for a departure note in place of a street address before closing a search. The 1891 Seattle directory printed ‘removed to S F, Cal.’ for James S. Adams [S30]. Preserve the wording, then check San Francisco’s directory for that and the following year [S29]. A same-name hit remains a candidate, and the edition dates the listing only.

   In a former-resident list, inspect other entries at the former house number for leads to later addresses. In a 1950 directory the entry ‘Post Raden über Haste’ distinguished Raden from the delivering post office [S17]. Copy ‘über’ or ‘üb.’ literally, check the destination locality’s own directory and supplement, and use a separate record to establish any household relationship.
8. Copy 'widow', 'wid of' or a printed death note exactly, as the status reported in that
   edition. When a man's run of entries ends and his wife next appears as his widow, rule out
   same-name men and record both row IDs as a death-interval clue. Propose a death-search window
   from these observations and the edition's stated coverage and publication frequency, because
   publication intervals varied; the window is conditional on their dating and accuracy, and the
   last listing is not an established alive-after bound. Some directories added the label only in the
   year after the death. Divorced or separated women sometimes reported themselves as widows, so
   look for the husband elsewhere. Record contents-listed deaths-since-last-edition or
   divorces-granted lists as separate observations. They are leads to the death or court record,
   bounded only by the stated period. A printed death date is the directory's statement and
   should be checked against the death or obituary record; widow labels and death or divorce
   lists only bound or suggest a death and do not prove one [S10], [S50], [S51], [S52], [S53], [S54], [S55], [S56].

When a later directory lists an apparent couple after a documented divorce, compare both printed
names and initials with those in the divorce record. Keep a different couple with similar names
open as a candidate [S143]. Record the directory's spouse wording as reported and require
independent evidence of remarriage before changing the marital timeline [S144].

For a kinship question, review the rest of the edition's surname run, especially for an unusual local surname, following the advice from the available excerpt [S145†]. Compare the other entries' addresses and occupations with the subject's rows [S146]. Keep the entries separate and carry any proposed relationship forward as a hypothesis to test with other records.

**Artifact:** The observation table, saved sort/filter criteria, provisional groups and a
worklist such as “retrieve a record linking observations D07 and D12.”

**Check:** Sorting preserves each row's year, source and raw wording. A group assignment remains
provisional until the records support that person's identity.

For a supported same-block or building question, retain each literal building and unit number,
including fractional addresses. Compare dated street/reverse entries and stable-neighbor
context before choosing between a move, unit conversion, renumbering or error. At 530 and 530½ W. Sycamore, a researcher reported a former two-unit house later restored to a single residence [S23]. Keep both literal numbers and record the evidence for any proposed correspondence.

For suspected Chicago renumbering, choose the guide by location: start with the separate 1911 table inside the Loop and the 1909 conversion guide outside it. Find the street and check both column groups for the old house number and its listed equivalent. If the number is absent, check the street-name changes guide. On north–south streets south of Roosevelt Road and east of the Chicago River, account for numbers retained from the 1880 adjustment. Verify a proposed match with a dated directory or map. If the site may have been vacant in 1909, use a pre-1909 directory or map to look for cross streets. If the evidence places only the block, leave the building, unit and any move unresolved. [S273]

Before treating the present building at that address as the historical dwelling, compare its
construction date with the record date and retain the construction-date source. An unverified
listing year flags a question; a supported construction date after the record excludes that
structure, while leaving an earlier building or changed address correspondence to investigate.
An earlier construction date is only compatible with the historical observation; it proves
neither occupancy nor that today's appearance is unchanged. [S21]

If an inspected auxiliary section labels a land-register reference, preserve its heading,
locality, street/house wording and land number separately. Carry the stated reference into
the [land-index/book-series workflow](land-index-book-series-recovery.md). A directory’s Grundbuchnummer can point to a land-register entry [S24]. Copy it separately from the house or parcel number and check the land record for ownership.

If a marriage record names an officiant without identifying a congregation, check an available
directory near the event's date for a clergy listing. Preserve the printed name, denomination
and address with the edition and entry locators; keep an unstated address role unknown.
Compare the directory's church listings for a possible congregation, then establish whether
its relevant marriage register survives and who holds it before requesting a record.
Keep the affiliation provisional: matching denomination or nearby addresses do not establish
the ceremony's location or either spouse's membership. [S2]

If a census or other record gives an occupation but no employer, check a classified or business
section from a directory near the record date for the town of residence. List every business of
that trade with its edition and page locators. Propose a specific employer only when it is the only
one listed, and keep it marked as an inference until an employment or other record names it. An
employer named by a web page or AI answer is not a substitute for this check. A business section
can be incomplete, so a single listing does not prove there was no other employer. [S27]

When you already have a deceased subject's itemized U.S. Social Security earnings statement, use the reported employer and employment period [S196] to match the job to the subject's printed entries in successive city directories [S195]. Copy each title with its edition. Treat a title change as a lead to a promotion or change in role and leave the effective date open.

When an entry names the employer, look the firm up in the same edition: in the business section or commercial register, often at the back and arranged by category, and among the advertisements [S34], [S35]. Copy the firm's printed address and trade with their page locators beside the employee's row.

### Address and business follow-ups

Compare the street and house number in a possible relative's historical death record with the family's residence in later directory editions, following the comparison from the available excerpt [S257†]. Record the death date and each directory edition's year and known coverage period separately. Keep the place of death distinct from any stated residence [S260]. Treat a match as a lead to a possible association. Leave shared residence and kinship open until other records establish them [S261].

When one dated local classified gives the target address and another names a possible occupant, compare their telephone numbers to investigate a conflicting city-directory house number. Log each ad separately with its issue date, page and number as printed [S23]. Preserve any exchange or suffix, and allow for several households sharing a party-line number [S23], [S220]. Use a number match as a lead and require independent dated evidence before assigning residence.

When a newspaper notice names a merchant but gives only a general title or mentions a shop, check the merchant's directory entry for the stated line of business [S122], [S35]. Record the trade as the directory reports it. Leave it unknown when the listing gives only the same general title.

When a dated Helsinki establishment notice names a firm, use its printed name to browse the business listings in the following year's address calendar [S239]. Record the full edition span for a directory titled across two years, such as *Adressbok och yrkeskalender för Helsingfors* [S240]. Copy the firm's listed street and house number and leave its address at establishment open.

When a historical traveling salesman's directory entries give a locality or firm, use the edition years to browse local news and store advertisements for buying trips and returns, following the example from the available excerpt [S229†], [S230]. Record the reported destination, any stated travel date and merchandise with each issue and page. Keep expected stock distinct from goods reported to have arrived, and leave the buyer's identity open when the notice names only the firm [S231].

When a trade directory names a firm's overseas markets, record each place as printed with the firm, edition and page. Check for a separate list of shipping houses and markets when the title page advertises one, as in Slater's 1879 Manchester and Salford directory [S236]. Use the listed markets as leads to a deceased merchant's possible travel, following the suggestion from the available excerpt [S233†]. Allow for trade through overseas agents [S237]. Check dated business correspondence or [passenger lists](uk-ireland-passenger-list-recovery.md) for a record that places the merchant there. Keep the trip and any intermediate stops open until a dated record places the merchant at each.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Ancestry receives the deceased directory subject's historical street and house number and the locality and year filters. Apply the privacy gate in `SKILL.md` before submitting the address. For anyone who may be living, follow the Living people rule.

For a historical U.S. address linked to a deceased subject, leave the name fields blank in Ancestry's [City & Area Directories](https://www.ancestry.com/search/categories/dir_city) search, following the name-free approach from the available excerpt [S145† @2026-12-11], [S147 @2026-12-11]. Enter the printed street and house number together in quotation marks in **Keyword**, and narrow to the target locality and year [S146 @2026-12-11]. Check the printed pages for the address, edition and listed names. Use the printed street list or the bounded browse in section 2 if the index misses.

For a dated address of a deceased person in MyHeritage's U.S. city directories, open the record in your account and look for **See who else lived at this address**. If present, open the address results and verify the address, unit and overlapping edition years on the underlying listings. Use a printed street list or the bounded page search in section 2 when the control is absent. Keep co-residence and kinship provisional [S79 @2026-11-22], [S80 @2026-11-22].

Use a directory address near the census date to look for the same person on the census schedule. For a U.S. urban census with street-based enumeration districts, use the historical street and number to find the district for that census year, then inspect its pages [S81], [S82].

For a historical Helsinki ownership claim, use the city archives' property cards in Sinetti. Search for *kiinteistökortisto*, open the district and use its map to match the block and lot before opening the card's PDF. Compare the card's dated evidence with the directory wording and follow any linked land records if title is still in question [S89 @2026-11-22], [S91 @2026-11-22].

For 10 Bolshaya Sadovaya in Moscow, open **Документы** in the Mikhail Bulgakov Museum's *Москва Михаила Булгакова* project. Use the apartment lists from house books begun in 1940 and 1958 for residents and the 1914 property inventory (опись владения № 556/480) for the property [S106 @2026-12-06].

For an April 1924 resident check at that address, use the housing association's list. The museum's 2026 description identifies it as the list filed with МУНИ (Московское управление недвижимого имущества), gives the file reference ЦГАМ ф. 2433, оп. 4, д. 725 and reports the house book for the 1920s–1930s as likely lost [S107].

When tracking a firm's size or possible succession, tabulate distinct listed premises by edition. Keep the count tied to the inspected sections and preserve a comparable coverage row. A personal occupational title and the last firm listing are separate observations. If the listings disappear and a former employee is a plausible successor, search the same year for that employee's firm under any independently known later surname. Compare the trade and premises, then seek independent evidence of a transfer [S94], [S95]. Track the household address independently through the same editions [S99].

If a personal listing gives a title such as house owner and the person's role at an institution is in question, inspect the institution's listing in the same edition for staff names and roles [S93]. Compare the institution's listings over time, keeping each department's address and public hours with its own edition [S97]. For an old police station, use the directory's police listing to identify the branch and copy its printed street address before comparing it with other records [S101]. In the 1861 Helsinki calendar, try *Fabriker och Manufakturinrättningar* for a factory. In the 1872 calendar, look under general addresses for an address office (*adresskontor*) and compare following editions for its listed operator [S102], [S103].

When a Helsinki *adresskontor* listing places the office on a newspaper's premises, record the listed operator and the host newspaper separately. Browse that paper's issues around the directory edition for the business announcement [S102]. Keep the issue date separate from any advertised opening date.

For *Hufvudstadsbladet*, follow the link to the digitized newspaper in the National Library of Finland's catalogue record [S208 @2026-12-12].

Check staff contact addresses and public premises separately, and use dated notices or an institutional history to establish when the public was admitted. The 1912 Helsinki directory placed caretakers at the National Museum site four years before the museum's 1916 public opening [S97], [S98].

Treat a school's printed term dates or an institution's hours as its published schedule. Look for dated notices of actual activity before using those dates to extend its operating period [S93], [S96].

When an institution's listing makes additional opening hours conditional on its caretaker being home, record the condition with the hours. Compare the institution's address with the caretaker's residential listing in the same edition. Use the condition and a matching address as a lead to a residence linked to the job [S93]. Leave the housing arrangement open until a separate record establishes it.

## 4. Describe gaps before assigning events to them

1. For the first or last apparent appearance, return to the coverage sheet.
2. Check whether an omitted year is absent from this repository, was not published, is
   inaccessible, or remains unlocated. Keep the unknown state when you cannot distinguish these.
3. Check whether the earlier edition included the same community or taxpayer/resident section.
4. Search another available edition or repository when that specific gap affects the question.
5. Report the actual observations and remaining gaps. For example: “Listed in the inspected 1931
   taxpayer section; not found in the inspected 1929 volume; comparable 1929 section coverage
   remains unconfirmed.” Do not replace that with a dated arrival. [S3, H1]

**Artifact:** A short timeline of observed entries plus a gap table and the next bounded search.

**Check:** A gap in a database's editions and an absent entry on inspected pages are different
results. Neither alone establishes why the person is missing.

For St. Joseph, Missouri, mark 1920 as a gap in the public library's directory holdings, which list 1918 and 1921 [S188 @2026-12-11]. Family Locket reports that no 1920 edition was issued [S187 @2026-12-11]. The *Cathedral Hill Historic District* nomination bibliography lists a Polk directory for that year [S189 @2026-12-11]. Leave publication unresolved while the references conflict.

Use dated newspaper or directory addresses from either side of the St. Joseph gap as leads to the 1920 census, following Family Locket's search across wards [S187]. Locate each candidate area in the 1920 enumeration district descriptions and browse the corresponding population schedules [S190]. Record who appears at each address and keep the subject's 1920 address open if the schedules only identify other occupants.

For a gap in the *Bremer Adressbuch* for Bremen city, check the civil death registers for the missing years that fall within 1811–1875. In Arcinsys, browse *Sterbefälle* by year in Staatsarchiv Bremen fonds `StAB 4.60/3` and open the relevant register [S138 @2026-12-11], [S139 @2026-12-11]. In a case reported by *The Legal Genealogist*, a death in Bremen fell within a run of directory omissions [S137† @2026-12-11]. If you find a matching entry, record its death date and place separately from the directory observations.

Check whom the directory intended to list before using a household member’s absence. For a listed woman, transcribe `Witwe` as widow and record an occupation only when the entry supplies one for her [S20]. A household-head list can omit other residents.

If a census shows a recently widowed person living alone and a later directory lists them as a
lodging housekeeper, record in the gap table the hypothesis that they took in boarders during
the intervening years [S48]. Keep the reported occupation with the edition that lists it [S49].
Leave the earlier livelihood and the start date unknown unless other evidence establishes them.

When no directory covers the town for the year you need, or the person is missing from the one that does, widen to other directories before you treat the year as empty. A small town can appear in a county directory, and some states had state directories: Delaware's early directories covered the whole state [S32], [S33]. Rural-route, farm, church, club and professional directories also place people in a time and place, often yearly [S32], [S33], [S36]. Newspaper classified ads can give the home or business address of someone the directory missed; search them as in the [Newspapers.com recipe](newspapers-com-search-recovery.md) [S46], [S47]. Give each such listing its own row with its title, year and locator.

When successive listings leave a move undated, search the intervening newspaper issues for move notices. Save the stated street, building owner or lot and notice date. Compare later listings for the same building and any tenancy wording before joining the addresses [S89].

If a tradesperson drops out of a directory while an independently known property or trade gives you a lead, search same-year newspaper reports of local licensing or workshop approvals. Record the occupation, lot, decision date and any conditions. Record an approval as authorization and leave the opening date and actual operation open [S93].

## Prompt pattern

> Using these directory images, edition descriptions and earlier worksheet rows, produce the
> coverage sheet and observation table above. Preserve printed names and abbreviations, identify
> which section and year each row belongs to, and show corrections to index fields separately.
> For former-resident lists, retain the earlier/ordering and later-address roles separately.
> Group candidates provisionally, keeping alternatives. Explain each gap using the recorded
> coverage, then give one bounded next search. Do not infer a move or death from a missing row.

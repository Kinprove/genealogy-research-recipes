---
id: "surname-distribution-locality-leads"
title: "Rank localities to search from dated surname-distribution sources"
summary: "Rank localities to search from dated surname-distribution sources for an uncommon surname."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "SURNAME-DISTRIBUTION-LOCALITY-LEADS-01", "text": "It turns time-sliced maps, attestation dictionaries, a couple's surname overlap and country-wide counts into a **ranked, bounded list of localities to search**. It never produces an origin finding."}]
handoff: ["scandinavian-patronymic-farm-name-record-recovery"]
checked: "2026-11-04"
checked_basis: "opened 2026-11-04"
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Research method", "group": "Search coverage and name searches", "order": 110}
---

# Rank localities to search from dated surname-distribution sources

Use this recipe when an uncommon surname has an unknown origin and the next step is choosing where to search registers. It turns time-sliced maps, attestation dictionaries, a couple's surname overlap and country-wide counts into a **ranked, bounded list of localities to search**. It never produces an origin finding. For measuring a namesake pool before you attribute a record to someone, use [evidence/proof judgment](evidence-proof-judgment.md). For a rare-surname survey inside an emigrant's contact network, use [emigrant origin recovery](russian-empire-emigrant-origin-recovery.md). For spellings across scripts and OCR, use [corpus-seeded name searches](corpus-seeded-name-search.md).

## Contents

- Record each source's basis and period first
- Choose the slice nearest the target period
- Bound a couple's search area by surname overlap
- Resolve dictionary attestations through a gazetteer
- Rank districts and keep the next one ready
- Size the bearer pool country-wide
- Use variants and etymology as search terms only
- Rank leads when they disagree
- Close with a ranked locality packet

## Record each source's basis and period first

Write down two things for every distribution source before you read its map:

- its **data basis**: telephone books, medieval manuscript attestations, a dated place list, or a site's own record set;
- its **reference period**: the date of the underlying data, not the date you viewed the site.

The sources show how far apart these can be:

- German surname maps such as verwandt.de, the one the presenter showed, are built from telephone-book entries, so they show a modern distribution [S4]. verwandt.de has since been shut down (its heise.de download entry was updated 26 May 2024 to say so). Geogen, another phonebook-based German map, uses data dated 31 December 2002. A "modern" phonebook map can therefore be twenty or more years old. Record the phonebook date, not just "modern".
- Black's *The Surnames of Scotland* is built from medieval and manuscript attestations [S2].
- Geneanet's surname timeline divides the distribution into periods using a slider. In the presenter's 2023 demonstration it started at about 1500 [S3]. Current Geneanet surname pages describe the distribution "from 1600 to the present day", so check the earliest slice on the live page and record what it shows.

If the date or basis is not stated, record "period unknown" and rank that source lower. Do not assign it a date.

**Keep phonebook counts in their stated units.** Record the number of directory listings and any estimated number of bearers separately [S57], [S58]. Use the same unit and comparable coverage across regions. Compare bearer estimates only when the sources document comparable estimation methods.

## Choose the slice nearest the target period

Use the time slice nearest the target generation, and save the location, period and source behind each dot. Gunther’s 2023 Geneanet demonstration showed a French cluster in the 1500s, a wider spread in the 1700s, and London and the Netherlands as well as France in the 1800s [S3]. Those later places suggest records to search for that period. A changing map alone cannot trace a particular household between them.

**Keep a town attested in the target generation.** If a parish register places the family there, keep the town in the search even when a later phonebook map gives no listing for the surname [S57], [S58].

**Test a modern cluster for return migration.** Compare the earliest dated local entries for the surname with arrival or resettlement records [S55]. If the records tie the cluster to returning families, use it to trace the resettled branch. Require a pre-emigration attestation of the surname to rank the place as a lead to the earlier origin. The 1767 Belle-Île-en-Mer declaration places Alexandre Aucoin on the island and records that he gave Cobeguit in Acadia as his birthplace [S56].

**For German-speaking Switzerland, check the *Familiennamenatlas der Deutschschweiz*.** Search a library catalogue by title [S29 @2026-11-21] or use the open-access edition (complete set ePDF ISBN 978-3-381-14512-6) [S30 @2026-11-21]. Search the surname locally in volume III’s *Familiennamenregister* to find the relevant pages [S31 @2026-11-21].

Read the map legend for the spelling and time layer. Label historical *Familiennamenbuch der Schweiz* localities as places of municipal citizenship [S30], [S32]. Label the modern layer as 2020 STATPOP population data [S30]. Rank the places in the layer nearest the target generation for register searches and record the volume, map number and layer. Keep the search area open if the atlas has no map for the spelling.

**Test a surname's rarity in the German home parish.** When a surname seems rare in the family's later home, check the birth or baptism register for the known or candidate home village in the target generation. Where the register gives the father's surname and the mother's maiden name [S46], count entries with the surname in either field. Count each matching entry once and divide by all entries for the same locality and year [S45]. Record the parish, locality, year, both counts and any gaps or missing parent names. Report the result as a share of register entries. Use it to judge how much weight to give a local surname match.

### Compare German surname clusters

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The research subject's surname alone goes to CompGen's Namensverbreitungskarte. Clear the gate first if the subject may be living.

Enter the surname alone in CompGen's [Namensverbreitungskarte](https://nvk.genealogy.net/map) and compare the same spelling in the 1890 and 1996 layers [S63 @2026-12-12]. According to Bernhard Mosolf's CompGen tip, the comparison pairs German First World War casualty lists with 1996 telephone directory data [S62† @2026-12-12], [S63 @2026-12-12]. Label the 1890 layer as a casualty-list proxy for the soldiers' birth cohort within Germany's pre-1918 borders [S63 @2026-12-12], [S64 @2026-12-12].

Rank localities for register searches using the layer nearest the target generation. Compare where the surname clusters and keep casualty-list counts separate from directory counts.

For a completed Geogen lookup that returns no match, log the queried spelling and the result against the telephone-directory data dated 31 December 2002. The provider warns that fewer than 100 hits usually give an unreliable statistical result and many people were unlisted, so keep the historical spelling and candidate locality open for register checks. If the map failed to load, log an incomplete lookup. [S58]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The research subject's surname alone goes to ZEITmagazin's surname search. Clear the gate first if the subject may be living.

If the search is available, enter only the surname in [ZEITmagazin's surname search](https://www.zeit.de/zeit-magazin/2026-01/nachnamen-verbreitung-erster-weltkrieg-migration/). Use the map legend from the available section of the article to label “Um 1890” as soldiers' recorded birthplaces from the German First World War casualty lists and “2005” as telephone-directory locations [S68 @2026-12-12]. Interpret about 1890 as the mean birth year of the soldiers represented and the 2005 locations as directory-listed places of residence [S67 @2026-12-12].

Read ZEIT's municipal shading as relative surname frequency [S67 @2026-12-12]. Record the frequency as displayed and leave absolute bearer totals open.

If ZEIT omits a spelling, leave its count unknown. A spelling needs at least 25 entries to appear in the casualty-list layer and at least 100 entries to appear in the 2005 directory layer [S67 @2026-12-12]. If a rare spelling is missing from either layer, use the CompGen lookup above. CompGen's maps can display surnames with counts below ZEIT's cutoffs [S67 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The research subject's surname alone goes to the Digitales Familiennamenwörterbuch Deutschlands. Clear the gate first if the subject may be living.

Enter only the surname in the [Digitales Familiennamenwörterbuch Deutschlands (DFD)](https://www.familiennamenwoerterbuch.de/), including for names of non-German origin [S65 @2026-12-12], [S66 @2026-12-12]. Use the map of Telekom's 2005 landline listings to rank localities for register searches [S66 @2026-12-12]. Use the proposed etymologies as search clues and keep candidate localities open if the spelling has no dictionary article [S66 @2026-12-12].

### Compare surname spellings around Luxembourg

For Glaser, Glesener, Glasmacher and their variants, read the published map in the GR-Atlas [*Familiennamen aus der Berufsbezeichnung für den Glaser*](https://gr-atlas.uni.lu/index.php/de/articles/sp59/na478?id=1620&task=view) article under **Sprache** [S76 @2026-12-12], [S77 @2026-12-12]. Use the mapped concentrations to choose areas for register searches. Keep Lorraine in the search because this map does not cover it [S77 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Only the research subject's surname spellings go to the Luxembourg Family Name Atlas. Clear the gate first if the subject may be living.

Enter up to four surname spellings in the [Luxembourg Family Name Atlas](https://lfa.uni.lu/) linked from the GR-Atlas article [S76 @2026-12-12], [S77 @2026-12-12], [S78 @2026-12-12]. Use **Rhein-Maas-Region** for the cross-border region, **Luxemburg** for Luxembourg alone or **Alle Länder** for the full database [S78 @2026-12-12]. Compare the spellings in the **Häufigkeiten** panel and use the map's pie slices to compare their shares within each plotted area [S78 @2026-12-12].

Label Luxembourg results as 2009 telephone-directory data [S78 @2026-12-12]. Gilles's published project methodology specifies 2009 German telephone directories, Belgium's 2008 population register and French birth-register data for 1920–1970 [S79 @2026-12-12]. Record the basis and period by country and keep raw counts from different kinds of records separate.

## Bound a couple's search area by surname overlap

Look up both spouses’ surnames in the same dated distribution source. If at least one is uncommon, map the places where both occur. Sinickas used three nearby Lithuanian villages to narrow the parish search [S1]. Her demonstration does not establish the reference period of the underlying data. Keep the locations as leads and search the registers covering each village in the couple’s lifetime. Shared markets or churches can suggest where to look next.

Limits [S1]:

- Run it only when at least one surname is uncommon. Decide that from the surname's country-wide frequency in a dated distribution source that covers the whole country, such as the total number of localities or bearers it shows nationally. A record site's hit count does not qualify a surname, because it measures only that site's indexed coverage (see "Size the bearer pool country-wide" below). Record which surname qualified, the source, its period and the figure.
- If both are common, or neither can be shown uncommon this way, report that the method doesn't apply. Do not plot it anyway.

Before you conclude that a name or place is absent, read the list in the source's own sort order. In the official Lithuanian alphabet, **y** comes after i and į (i with ogonek) and before j (…I, Į, Y, J…). Letters with a háček sort after the plain letter: č after c, š after s, ž after z. Computer collation that follows the Unicode proposal for Lithuanian treats y as a variant of i, so a list sorted that way files y-names among the i-names. Check both positions: after į, and among the i-names. (The presenter says y comes straight after i, which leaves out į [S1].) Follow the source's abbreviation sequence. It does not match the alphabetical order of the village names, so scanning by village name will miss entries [S1].

**Compare German-Jewish birth surnames in Menk.** For families from the territory of pre–First World War Germany [S81], look up each spouse’s birth surname in a local copy of Lars Menk’s *A Dictionary of German-Jewish Surnames*. Compare the dated town attestations [S82] and prioritize shared towns when at least one surname qualifies under the rarity rule above. If a surname has a long town list, follow Calzareth’s suggestion from the available excerpt [S80] and search towns in the independently established region first. Keep other towns in reserve.

## Resolve dictionary attestations through a gazetteer

Record the spelling, date and parish in each surname-dictionary attestation, then locate the parish in a contemporary or historical gazetteer. Brady read an entry in Black for Thomas Garmach, a minister associated with three parishes, and chose Tarves to look up [S2]. Groome’s *Ordnance Gazetteer* identifies Tarves as both a village and a parish in central Aberdeenshire [S22]. The place is established; a posting there alone does not determine the minister’s birthplace or the origin of other bearers.

- Resolve **every** attested parish, not just the first.
- If several places share a name, keep each candidate until the department or parish, neighbouring places or another contemporary reference distinguishes it. A place-derived French surname can point to several localities with the same place name [S3]. Record why the chosen locality fits.

## Rank districts and keep the next one ready

Below its phonebook map, the German site the presenter showed listed the top counties for the surname [S4]. Copy any such list as a ranked queue, with the source and the date of its phonebook data. Search the first district's registers. If they yield nothing, move to the next district rather than widening to the whole country [S4]. The presenter suggests that present-day bearers in the family's area may be cousins [S4]. Do not adopt that: a shared surname in a district is a contact or search lead, not kinship.

**A place-derived byname is a district lead too.** Sometimes a person who appears under the family surname in one list shows up in a later list under a byname taken from a place. Read the place as a possible origin district, then search that district's earlier census books for the base surname. Rank the district as a lead dated to the later list that carries the byname, under rule 1 below. Record any base-surname hits from that census as their own attestation, dated to that census. Record the byname, both list dates and the identity reasoning next to the locality.

Keep each dated attestation separate. A forum contributor transcribed a Perfiley Petrov Tenigin, aged 23, in Shadrinsk sloboda in 1710 (RGADA, f. 214, op. 1, d. 1525). The same contributor quoted a Perfiley Petrov Ustyuzhanin, aged 35, in Mogilnaya village of the sloboda in 1719 (d. 1527). The byname makes Ustyug an origin lead dated to 1719. The earlier surname occurrences reported for 1677–78 in part of Ustyug district have their own locator (RGADA, f. 1209, op. 1, d. 15047, fols. 332–363v) [S7]. All three references were taken from the forum; the manuscripts were not inspected.

To test the proposed identification, compare the household members in the original entries. The 1710 transcription names a wife Natalia, daughter Katerina and brother Arkhip. The two reported ages advance twelve years over a nine-year interval. The shared forename, patronymic and district leave the identity open. The contributor likewise treated the earlier Ustyug material as fragments [S7].

**If a candidate village’s registers are missing, look for namesakes in neighbouring settlements.** A researcher reported an unlocated birthplace written as Рбинское in a civil-registry reply. A suggestion of Зябень and a reported gap in its metrical books prompted a search for Силкин in service records. She found two namesakes associated with Зябенская Дубровка in Pamyat Naroda and another database she called «Гвара» [S19]. These are leads to a different locality. Check the original entries, their dates and place fields, and the register inventory before linking either man to the family. See [military and Soviet-repression record episodes](russian-military-repression-record-episodes.md#start-from-the-event-and-source-scope).

**Trace same-surname lines forward across neighbouring villages.** When early registers leave the lines unconnected, follow each historical line through the village family books (*Ortsfamilienbücher*), using family numbers where supplied [S70]. On a map kept on the user's device, plot the villages and mark later moves and marriages, including marriages into families also found in another candidate village [S69]. Keep the place of a wedding separate from where either spouse lived. Use the dated events to choose the next parish registers to search. Keep the earlier route and relationship open until evidence links the earlier generations.

### Chilean surname distributions

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The explorer may request a file derived from the entered surname from GitHub Pages or GitHub’s raw-content host [S87 @2026-12-19]. Clear the [privacy gate](../SKILL.md#privacy-gate) before entering a surname. Keep the lookup local if you cannot verify the recipients and fields in advance. Skip the separate emailed report.

Open the explorer linked on [Mapa de apellidos de Chile](https://www.apellidos.cl/mapa-de-apellidos). If it loads, enter only the surname spelling and choose **Comuna**, **Provincia** or **Región**. Compare values at one geographic level [S86 @2026-12-19] [S87 @2026-12-19].

**Read each share against the people represented in the area.** Cofré describes the map’s basis as SERVEL data from 2010. The calculation counts a person once when the surname occurs in either or both surname positions and divides by all people represented at that geographic level. Cofré reports 7.05% for Cornejo in Marchigüe commune. Label the share with the dataset and area. Keep the highest area and neighbouring areas where the share stays elevated in the queue for older records [S85].

**Keep the raw share and the study’s index in separate columns.** In Cofré’s analysis of the 2017 electoral roll for Chiloé, the index weights the squared surname share by the number of surnames represented by more than seven people. Table 4 ranks Mansilla highest by that index in Puqueldón, although Curaco de Vélez has the higher raw share. Keep both communes in the search queue and use earlier records to test origin or a family connection [S88].

### Polish metrical index locality leads

**Use local families' origin accounts to add a birthplace candidate.** When following up a birthplace reported in a historical death act, add a nearby village to the search queue if present-day local families with the person's recorded birth surname name it as their place of origin in accounts already on hand [S83]. Keep the place named in the act in the queue and date the accounts separately from the reported birth. Check which parish served each village at the reported birth date [S84]. Give the alternate village more weight when parish or land records near that date place bearers of the surname there [S83].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Geneteka receives the research subject's attested surname spellings and the parish and year filters. Clear the gate first if the subject may be living.

**Once a Polish record places the family in a village, look for other bearers in the metrical indexes.** Use the locality survey from the available excerpt [S71] to search the known village and nearby settlements. Queue places with several distinct bearers for follow-up in the original registers. Keep kinship open until the acts link the families.

Search each attested surname spelling separately in [Geneteka](https://geneteka.genealodzy.pl/index.php?lang=eng&op=gt) with **Exact search**, leaving the given name blank. Start with the parish serving the village and the target years, then repeat with **Include search in nearby parishes (15 km radius)** [S72 @2026-12-12], [S73 @2026-12-12]. Group hits by the village named in the index and keep parish-only hits at parish level. Compare the years and event types indexed for each parish before ranking the leads [S73 @2026-12-12].

### Virginia will and tax indexes

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The research subject's surname alone goes to the Library of Virginia's online index. Clear the gate first if the subject may be living.

**When an emigrant's Virginia county is unknown, search the surname in Virginia will indexes**, even if the emigrant's own will was recorded elsewhere [S33 @2026-11-22]. Start with the Library of Virginia's *Wills and Estate Records Index* for the early period. Check its coverage table for the counties, cities and years it indexes [S34 @2026-11-22]. Use each hit's recording date and jurisdiction to queue searches of the local will books and estate records. Keep unindexed places open.

**When 1787 is near the target period, look up the surname in volume 3 of Schreiner-Yantis and Love's *The 1787 Census of Virginia*.** Use the library index to shortlist counties, then read the corresponding county tax lists or their published booklets [S33], [S35], [S36], [S37], [S38]. Read the county booklet’s introduction and roll headings. Record the underlying personal property tax list’s jurisdiction and actual year for each hit. Keep other counties open and check tax lists nearer the emigrant's known dates when 1787 is too early or too late.

### Irish townland leads

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The research subject's given name alone goes to John Grenham's Irish Ancestors. Clear the gate first if the subject may be living.

**When an uncommon given name is the better clue, enter the given name alone in the “Forename only” search on John Grenham's Irish Names page** [S39 @2026-11-22], [S40 @2026-11-22]. Use the localities returned to rank register searches, even when the name sounds as though it came from outside Ireland. Label the distribution as birth registrations from 1864 to 1913 and weigh it against the target generation [S40 @2026-11-22].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The research subject's surname alone goes to John Grenham's Irish Ancestors. Clear the gate first if the subject may be living.

**When the surname is the better clue, enter the surname alone on John Grenham's Irish Names page** [S40 @2026-12-11], [S59 @2026-12-11]. Choose the record map nearest the target period, such as Griffith's Valuation or the 1901 or 1911 census [S60 @2026-12-11]. For Griffith's Valuation, use the site's county and parish household counts to shortlist civil parishes [S60 @2026-12-11]. Record the valuation's publication range (1847–1864) and keep places with no mapped households in play because residents without a holding can be absent from the valuation [S61 @2026-12-11].

Use the surname cluster to choose which registers to search. Assign the county from a family record that identifies the townland. In Watson's account, a Coffey surname cluster prompted a Cork guess for the branch she traced to Westmeath [S39], [S41]. See [Irish emigrant origin locality](irish-emigrant-origin-locality.md) for tracing the family's own locality.

**Test earlier English attestations alongside a later Irish cluster.** When a claimed Ulster origin predates Griffith's Valuation by generations, compare the Irish listings with dated English attestations of plausible surname forms [S74]. In *The Oxford Dictionary of Family Names in Britain and Ireland*, use the early-bearer section for spellings, dates and record references. Use the localities given there to choose English records to search [S75]. Keep both lines of inquiry open until a record from the target generation ties the family to a locality.

### First World War service records

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The research subject's surname alone goes to the Russian First World War portal (Памяти героев Великой войны). Clear the gate first if the subject may be living.

**If the Russian First World War portal (gwar.mil.ru) opens and the ancestor's locality is unknown, search the portal by surname alone** [S42 @2026-11-22], [S44 @2026-11-22]. Use same-surname entries for Russian Army personnel to shortlist places for register searches. On each original, record the date and the exact place field. Separate birthplace and residence from the place of a military event before ranking the leads [S42 @2026-11-22], [S43 @2026-11-22].

## Size the bearer pool country-wide

Run a surname-only search on one large record site:

- country-wide scope;
- no forename and no dates;
- the site's alternate-spellings option switched on (on Findmypast, "include name variants").

Record the date, spelling, geographic filters and result total for each search. Tanner’s 2016 UK-wide Findmypast exercise returned about ten records on one search and up to about eighteen as he varied the spelling [S5]. Inspect the places and repeated individuals in the results. A portal hit count measures that search’s indexed records and supplies no national count of surname bearers.

Limits:

- The count measures that site's indexed coverage, not the historical population. The presenter notes that many parishes in his target period (late 1600s to early 1700s) were not recording baptisms [S5]. English parishes had been required to keep registers since 1538. The real problem is gaps in the later 1600s, plus nonconformist baptisms that often never reached the parish register.
- He also claims that if the bearers are all in one place he is related to every one of them [S5]. Do not adopt that. A small, clustered pool shortens the matching list but proves no relationship.

### Compare U.S. census surname counts

Get File B of the U.S. Census Bureau's surname tables for both 2000 [S48 @2026-12-11] and 2010 [S49 @2026-12-11]. Each table lists surnames with at least 100 occurrences in that year's data. If a spelling has no row, record it as unlisted and leave its count unknown.

Search the downloaded tables locally for each exact spelling as tabulated. Record its national count and rank in each census year. Compare the same spelling across years and keep even one-letter variants on separate rows [S47]. Use the published occurrences per 100,000 to compare relative frequency [S50], [S51]. Check the editing rules before interpreting a change. The Census Bureau revised its treatment of spaces, punctuation and some spelling errors for 2010 [S51]. Use the national totals only to size the U.S. bearer pool.

### Compare Polish surname distributions

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The research subject's surname alone goes to Mapa Nazwisk. Clear the gate first if the subject may be living.

Ask the user to run the Mapa Nazwisk lookup manually for personal research. The site's terms restrict automated access [S25 @2026-11-20]. Have the user enter the nominative singular with Polish diacritics, using the masculine form where the surname has gendered endings [S24 @2026-11-20]. Use clusters for an uncommon surname to rank regions for register searches [S23 @2026-11-20]. Label the map as a distribution from Poland's 2000 telephone directories [S24 @2026-11-20].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The research subject's surname alone goes to Nazwiska polskie. Clear the gate first if the subject may be living.

Look up the surname in Nazwiska polskie (nazwiska-polskie.pl) for approximate national and local counts and use the listed places as leads [S26 @2026-11-20], [S27 @2026-11-20], [S28 @2026-11-20]. Keep unlisted places open because the site may omit localities [S28 @2026-11-20]. Without a fixed reference date, log "period unknown" and rank these leads last. Establish rarity from a dated nationwide source before narrowing the search.

**For Belgium, use Familienaam.be's population-register maps for 1998 or 2008.** Select the year nearer the target period under the time-slice rule above. Compare relative frequencies to rank concentrations and absolute counts to read numbers of bearers. Keep the selected spelling, capitalisation, spaces and accents with the result, and rank it as a population-register observation for that reference year. [S20 @2026-11-17], [S21 @2026-11-17]

**For Spain, use the INE count.** The surname tool of the INE (Instituto Nacional de Estadística, the national statistics office) counts bearers separately as first surname, as second surname and with the surname in both positions. It maps them by province or municipality of residence, by province or municipality of birth, or by nationality [S8], [S9]. Use a birth mode for origin leads, and record which mode and which count you used. Counts below 5 are not shown, so a blank cell is not zero [S9]. Read the data source and reference date in the query form's notes and record them with the result. On 2026-11-04 the form gave the Censo anual de población (annual population census) at 1 January 2025 [S10].

**For the Netherlands, use the CBG Nederlandse Familienamenbank** (cbgfamilienamen.nl). It gives a surname's count and distribution for two years: the census of 31 May 1947 and the population register of 2007 [S11], [S12]. The 2007 figure covers only people with Dutch nationality living in the Netherlands, and counts below 5 are not shown, so a blank is not zero [S11]. Label the result with the year you read.

**For France, use the INSEE surname file.** INSEE's *Fichier des noms* counts surnames given at birth by decade from 1891 to 2000, for France and for each département of birth (overseas départements from 1900) [S13]. It lists only names given at least 30 times over the whole period. In the département file, a name given fewer than 30 times in a département is grouped under the code "XX" [S13]. So a département missing for a surname is suppressed, not zero. In the overlap step above, keep such a département as unknown; do not drop it. The file also leaves out people born before 1946 who died before 1972, so for births before 1946 it counts only people still alive in 1972 [S13]. Record the decade, the département and that limit with the result.

Geopatronyme is no longer a separate site: geopatronyme.com now redirects to Filae [S14]. A Filae surname page shows births in France in four 25-year periods from 1891 to 1990 and names INSEE's surname file as their source [S14], [S15]. The same page also lists département and commune counts; they are larger than the births total, and the page does not define them [S15]. Use only the births block as a dated count, and label the other lists "Filae record set, period unknown".

**For Denmark, Norway and Sweden, the official counts are national totals.** Danmarks Statistik's *Hvor mange hedder…?* counts people living in Denmark on 1 January each year. It uses only the first given name and the last surname, and does not show an exact count below 3 [S16]. Statistics Norway (SSB) counts people registered in Norway and finds a name only when more than three people bear it [S17]. Statistics Sweden (SCB) stopped its name statistics in 2024. Use the Swedish Tax Agency's (Skatteverket's) search instead: it counts registered residents, is updated weekly and matches only the exact spelling [S18]. Record the date each figure refers to. None of these breaks a surname down by region, so use them to size the pool and to qualify a surname as uncommon, not to rank localities. Many Nordic surnames were fixed only in the late 1800s or later, often from a patronymic or a farm name, so a modern count says nothing about earlier generations (see [Scandinavian patronymic and farm names](scandinavian-patronymic-farm-name-record-recovery.md)).

**For historical Swedish counts, use the cutoff for the table you read.** Statistics Sweden’s 1999–2020 surname table counts people registered on 31 December each year, excluding people with protected identities [S53 @2026-12-11] [S54 @2026-12-11]. It lists spellings that reached at least 10 bearers in at least one year [S53 @2026-12-11]. Record a `..` cell as “fewer than 10” for that year [S53 @2026-12-11]. If a spelling has no row, record it as unlisted and leave the count unknown, since the spelling may still have had bearers [S52 @2026-12-11] [S53 @2026-12-11].

## Use variants and etymology as search terms only

Use the displayed variants as search terms and the listed localities to select registers. Gunther suggested Huguenot migration as one explanation for French surname hits in London and the Netherlands, and said she had not established it for that family [S3]. Look for a record connecting the named person to a congregation or movement. Trace any user-submitted tree claim to its underlying evidence before assigning religion, origin or kinship.

## Rank leads when they disagree

This ordering, including where byname leads rank, is authored, not taken from the presenters or the forum:

1. A slice or attestation dated nearest the target period outranks one from further away.
2. Within that, a couple's overlap locality (with at least one uncommon surname) outranks a single-surname cluster.
3. A gazetteer-resolved attestation parish outranks a phonebook district.
4. Phonebook district rank and country-wide pool clusters decide the order among the rest.

Sources with "period unknown" go last. Record which rule set each locality's rank.

## Close with a ranked locality packet

Return:

- **Ranked localities**, each with its source, data basis, reference period and the reason it ranks where it does (overlap, attestation, district rank, place-derived byname or pool cluster).
- **The bounded search area** as plotted, plus which surname made the overlap usable.
- **The bearer-pool estimate**, with the site, scope, variant setting, date run and coverage caveat.
- **The next register searches**: which parish or civil registers to search, for which locality and years, in rank order.

Log the queries in the [research log](research-documentation.md). Every locality remains a lead until an original register entry places the person there.

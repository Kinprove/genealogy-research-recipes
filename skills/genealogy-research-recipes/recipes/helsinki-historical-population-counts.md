---
id: "helsinki-historical-population-counts"
title: "Interpret historical Helsinki population counts and yearbooks"
summary: "Choose the correct Helsinki census or yearbook denominator before comparing historical districts, residents, subjecthood, birthplace or other population measures."
kind: "records"
scope: {"platforms": [], "tasks": ["Helsingfors population figures", "Töölö yearbook tables", "Aluesarjat historical series", "todellinen väestö"]}
privacy: "none"
gates: []
guardrails: [{"id": "HELSINKI-HISTORICAL-POPULATION-COUNTS-01", "text": "Use the denominator printed for the population, date and area you are comparing."}]
handoff: ["helsinki-household-record-recovery", "tax-roll-observation-workflow", "historical-map-record-recovery"]
checked: null
checked_basis: null
capabilities: {"browse": ["historical city yearbooks, census reports and statistical metadata"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Nordic countries", "group": "Finland: archives, parishes and population", "order": 2150}
---

# Interpret historical Helsinki population counts and yearbooks

Use this recipe to establish the population represented by a count when explaining a historical household’s neighborhood or comparing Helsinki districts and communities. For individual names and addresses, use [Helsinki household record recovery](helsinki-household-record-recovery.md).

## Choose the source and population definition

Use the denominator printed for the population, date and area you are comparing. In Vartiainen’s Working Papers 2016:1, read *henkikirjoitettu väestö* as the population recorded in the *henkikirjat* and *maassa asuva väestö* as the church-register population where the guide describes the two parallel systems. Use §2.1.4 for the national-register definitions. There, *läsnäoleva väestö* includes Finnish citizens and foreign nationals permanently resident in Finland, and Finnish citizens who moved abroad were transferred to *poissaoleva väestö*. Apply the municipal table’s own definitions when checking who was present on census day. [S1] [S3]

For the account Vartiainen cites, look for Markku Lankinen’s *Väkiluvun laskenta Helsingissä ennen ja nyt* in *Helsingin kaupungin tilastokeskuksen neljännesvuosikatsaus*, 1984, 35(3), pp. 19–30. [S1] [S3]

For citywide totals from 1875, open table `HIS_A02HKI_VR` under *Historialliset tilastot* → *Väestö* → *Väestörakenne* in the Aluesarjat archive. [S12 @2026-12-12]

Use Vartiainen’s guide alongside the citywide table’s notes on definitions and the original statistical publications. The nineteenth-century poll-tax figures in this series omit foreign nationals even if they lived in Helsinki permanently. Footnote 2 includes Russian subjects for 1915 and foreign nationals from 1951. Apply that note to this series and check other tables for their own coverage. [S1] [S3] [S12]

Read exemptions and inclusions against the table and year. For 1870 the published report describes omissions from the parish and poll-tax figures, including Russian troops and foreigners residing on passports. The cited Aluesarjat age series notes inclusion of foreign nationals in the poll-tax population from 1951. Treat exceptional years separately and require a note for the exact series before inferring who was counted. [S4] [S2] [S3]

Use Statistics Finland’s urban census guide for the published report or the archive of original household schedules. For an unpublished schedule, identify the enumeration district from the locality and year before choosing the folders. Check the actual delivery location and reading-room availability in the current order for the exact series before planning a visit. A 2024 account found the district list was a separately ordered item and the apparent catalogue location differed from the order location. [S5] [S6]

## Read the 1870 census categories

For 1 March 1870, use the Helsinki introduction to identify the census-day denominator. The *todellinen väestö* total of 32,113 includes the 5,055 non-Finnish subjects and counts the 628 travelers from elsewhere. The 817 city residents away that day belong in the resident total. Use the census-day total for shares of the people present. [S4] [S3]

Use the report identified by `URN:NBN:fi-fe2023013112022`. Open Helsinki table 7, *Kaupungissa olevia epäsuomalaisia alamaisia*, and take the Russian-subject counts by sex. The citywide counts are 3,512 men and 920 women. For *Töölöö ja huvilat ulkopuolella Espoon tullia*, use the combined area’s 220 men and 57 women. Divide by the matching *todellinen väkiluku* total in table 3. This gives 4,432 / 32,113 (13.8%) citywide and 277 / 1,601 (17.3%) for the combined area. [S4] [S3] [S13]

For a separate citywide birthplace share, sum the Baltic provinces and other Russian governorates rows in table 6. These two rows give 3,578 / 32,113 (11.1%). Record the included rows because Poland has its own birthplace row. Use table 7 for subjecthood, since a person born in Finland could be a Russian subject and a person born in Russia could be a Finnish subject. [S4] [S3]

## Compare the 1870 and 1880 censuses

Use the 1880 report’s comparison with 1870 to check how the garrison affected the language totals. Track Russian troops with their families and households separately from Russian speakers. The military group fell from 3,580 to 2,965 while the number of Russian speakers rose. Attribute the inference of civilian growth, and the estimate that the civilian group more than doubled, to the 1880 report. [S14] [S3]

## Check pre-1870 parish and military estimates

For early Helsinki poll-tax, parish and military counts, look for Marjaana Hakala’s University of Helsinki thesis *Helsingin venäläiset asukkaat ja heidän elinkeinonsa 1809–1840* (1997) as a lead to the underlying figures. [S3] [S15]

Search the university’s Helka catalogue by author or thesis title. [S16 @2026-12-12]

Before adding a military estimate to an Orthodox parish count, check whether the parish figure already includes soldiers or their families. In Tarasov’s 1830 comparison, the confession roll records 467 soldiers and family members omitted from the annual population register. Keep the 1840 estimate of 1,100 soldiers that Paloheimo cites from Hakala’s later study in its own row until you establish how it overlaps with the parish count. [S17] [S18] [S3]

In Warelius’s account of his 1847 research, record 367 only as the count of permanently resident members of Helsinki’s Trinity Church parish. Keep the additional city residents he describes as Russian or of mixed ancestry separate and leave their number open. [S23] [S24]

## Read the yearbook by table and observation date

Open the City’s digitized statistical yearbook for the edition needed, for example the 1910 volume. Record the observation year in each table and keep the edition or publication date in the citation. Check the table heading, district key and footnotes before comparing rows. If a topic is tabulated for the city or a combined area, keep the figures at that level and look for a separate district series. [S7 @2026-11-22] [S1 @2026-11-22] [S8 @2026-11-22]

For occupied dwellings by room count on 7 December 1910, use table 46 of the 1919 yearbook. Carry over the table’s exclusions for hospitals, prisons and similar institutions. Use a district row for the study area only when its historical boundaries match. For a neighborhood within a district, give the district figures as context and leave the neighborhood count open. [S21] [S22]

Start a birthplace or language comparison with each table’s population basis. Keep census-day totals apart from registered population and carry unknown birthplace or distinct language categories through the comparison. For a time series, test changes in boundaries and categories before joining successive editions. The Aluesarjat age series uses presence for the 1900–1920 censuses and city residence for 1930 and 1950, so the similar-looking rows do not answer the same question. [S2] [S1] [S8]

Use the 1910 yearbook’s appended settlement map to compare how densely districts were inhabited. To find the share of lots built on in Etu-Töölö (XIII) or Töölö (XIV), add the built lots in table 10’s sold and leased columns. Use the printed year-end lot total, which also includes lots still available for use. [S8] [S9]

For district birthplace shares in table 46, add the counts of people born in Helsinki, born elsewhere and of unknown birthplace to get the census-day denominator. District XIV gives 4,207 people on that basis. Record the 3,758 in table 37 separately as the population registered on 1 January 1910. [S8] [S9]

Transcribe table 48 as spoken-language categories. For Finnish and Swedish, keep the speakers who did not speak the other language separate from those who spoke one better than the other. Carry Russian speakers and the combined column for other and unknown languages as separate categories in any time series. [S8] [S9] [S10]

## Compare municipal voting and tax figures

In the 1910 yearbook, use table 250 for the 1909 municipal electorate. Look under *Huvilat ja saaret* when tracing Etu-Töölö and Töölö. Record the eligible voters and the votes they were entitled to use for the combined area. Use table 257 to look up the two districts separately for the 1910 municipal assessment. [S8] [S9]

To compare the reach of municipal taxation, divide the number of people assessed in table 257 by the matching district’s 1 January 1910 *henkikirja* population in table 37. Use the headcount of people assessed and check that geography and coverage match before calling the ratio a share of registered residents. [S8] [S9] [S11]

For citywide municipal assessment shares, divide the number assessed by the *henkikirja* population printed on the same row. Table 243 of the 1904 municipal report gives 13,421 / 93,626 (14.33%) for the 1905 assessment based on 1904 income. Test age structure with age counts on the same population basis. Require separate evidence of missed income declarations before using them to explain a low share. [S19] [S20]

Use table 259 to compare the mean annual assessed income in marks among municipal taxpayers by district. When extending the series, match the assessed population and income definition across years before comparing means. [S8] [S9] [S11]

## Return the measure and its denominator

For each figure give the publication, edition and table, reference date, geographic unit, unit counted, population basis, inclusions and exclusions. For a derived share, give the numerator, denominator and both locators. Mark an unmatched geography or changed definition before making a comparison.

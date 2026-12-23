---
id: "newspaper-finder-title-coverage"
title: "Find a digitized newspaper by title, place and issue date"
summary: "Use Newspaper Finder to discover alternate hosts for a historical newspaper and verify whether a host carries the target issue."
kind: "platform"
scope: {"platforms": ["Newspaper Finder"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "NEWSPAPER-FINDER-TITLE-COVERAGE-01", "text": "A listed year range is a lead to the host. Confirm the target issue in the host's own holdings."}]
handoff: ["newspapers-com-search-recovery", "historical-newspaper-section-search", "local-repository-uncatalogued-holdings"]
checked: "2026-11-20"
checked_basis: "Read 2026-11-20"
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": ["contact"]}
router: {"section": "Records by type", "group": "Newspapers", "order": 3830}
---

# Find a digitized newspaper by title, place and issue date

Use this recipe when the target town or title is known and you need to find an online copy of a particular issue. A listed year range is a lead to the host. Confirm the target issue in the host's own holdings.

## Contents

- Find titles by locality and year
- Compare hosts and confirm the issue
- Find holdings beyond Newspaper Finder
- Check Eastern Cape newspaper issues
- Distinguish a publication break from a holdings gap
- Handoffs

## Find titles by locality and year

Open Search in Newspaper Finder. Enter a start and end year and the publication country. Narrow by publication place or by title when known. Open the map pin for the locality and read the title, date range and database in each row. Inspect nearby towns' pins when they could have served the locality [S1 @2026-11-20] [S2 @2026-11-20] [S3 @2026-11-20].

Use Catalog for a title-first lookup. Enter the newspaper's title or a distinctive part of it in **Newspaper Title**, then sort the results table by clicking a column header. For an exact town lookup, select one country and one state before choosing the town in **Towns** [S3 @2026-11-22] [S4 @2026-11-22].

Start a locality search with all databases and narrow by state or province where applicable. If the target town has no listing, zoom out across county lines and inspect pins near the historical locality even where the modern map has no town label. If the event date is uncertain, compare map results for successive plausible date windows [S2 @2026-11-22] [S5 @2026-11-22].

If a locality search turns up no online paper for the target years, record the gap as of the search date [S52 @2026-12-12]. Repeat the same locality and year search in Newspaper Finder when you reopen the case, since its catalogue adds providers and refreshes existing listings [S12 @2026-12-12].

## Compare hosts and confirm the issue

Compare rows for the same title and choose the hosts whose listed runs cross the event date. Check any free host among them. Follow the title to the host and inspect its issue list for the exact date. Determine whether that issue can be searched or must be browsed. Use the host's own holdings and issue access when deciding whether a subscription would help [S1 @2026-11-20] [S3 @2026-11-20].

If one article is the reason to subscribe, verify that it appeared in the edition the host carries before recommending payment [S54]. Inspect any visible result that identifies the article or read it in an accessible copy of the same edition and match its page to the host's holdings. If you have only an issue listing or a page-level keyword hit, report that access to the article is unconfirmed [S55].

Before buying an individual subscription, check public and academic library database lists for **Newspapers.com Library Edition** or **NewspaperArchive**, following the suggestion from the available excerpt [S36 @2026-12-11] [S37 @2026-12-11] [S38 @2026-12-11] [S39 @2026-12-11]. Check the library's coverage for the publication place and whether access is remote or on site [S37 @2026-12-11] [S38 @2026-12-11] [S39 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The member link carries the signed-in user's National Genealogical Society access authorization to NewspaperArchive [S32 @2026-12-11].

If the user has a paid individual National Genealogical Society (NGS) membership, use **Access NewspaperArchive** from the signed-in NGS account before considering a separate subscription [S31 @2026-12-11] [S32 @2026-12-11]. In NewspaperArchive's **Publications** list, filter by **Location**, **Newspaper Name** or **Date Range**, then verify the exact issue date [S33 @2026-12-11].

When a Google News Archive listing omits the publication place, open the front-page scan of an issue from the target period and transcribe the place printed in the masthead. If the masthead gives no place, check the publisher's statement. Record the place as printed with the issue date and page URL, then compare it with the place and dates in the title record before treating similar listings as the same newspaper [S5 @2026-11-23] [S27 @2026-11-23] [S28 @2026-11-23].

## Find holdings beyond Newspaper Finder

For a U.S. title, search the Library of Congress **Directory of U.S. Newspapers in American Libraries** by title or publication place. Use its publication dates, place and links to preceding and succeeding titles to identify which paper and masthead to look for on the target date. Follow any digitized-issue or holding-library links and compare their issue or holdings lists against the title's publication span. If two papers shared a masthead, keep their runs separate by publication place and title record [S5 @2026-11-22] [S6 @2026-11-22] [S7 @2026-11-22] [S8 @2026-11-22] [S9 @2026-11-22].

Record the publication place, publisher and first and last publication years where the catalogue gives them. When a candidate issue names its publisher, compare that imprint with the title record alongside the issue’s place and date. [S75]

Read the dates on each publishing statement separately from the newspaper’s publication span. A new statement can reflect a change of place. If no dated statement identifies the publisher for the target issue, check that issue’s masthead or publisher’s statement. Leave the attribution open if you find no evidence for that date. [S77] [S75]

On 21 December 2026, the South Carolina holdings page for *The Bamberg Herald* displayed “No holding information available.” Record library holdings for 20 July 1899 as unknown and log the digitized-issue check separately. Leave the issue unresolved until a dated copy, an issue-level listing or an explicit repository holding confirms it. [S76]

To find German-language newspapers published in Pennsylvania, open **Advanced Search** in the directory. Set **State/Province (Geographic Coverage)** to **Pennsylvania** and **Language** to **German** [S46 @2026-12-12] [S47 @2026-12-12] [S48 @2026-12-12]. Open a matching title's **Libraries that Have It** tab to check for holdings that cover the target date, even if Chronicling America has no digitized match [S47 @2026-12-12].

Use the coverage map from the available excerpt to find titles in the Library of Congress's free **Chronicling America** collection [S36 @2026-12-11] [S40 @2026-12-11]. In **Exploring Chronicling America Newspapers**, narrow the timeline to the target years and inspect the dots near the publication place [S41 @2026-12-11]. In **All Digitized Titles**, open the matching title's digitized issues and check for the exact date [S42 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Chronicling America text search sends the exact query to the Library of Congress. Start with public terms that, taken together, do not identify anyone living or possibly living. If a needed term or combination could identify such a person, clear the recipient and exact query under the [privacy gate](../SKILL.md#privacy-gate) before entering or repeating it. If you cannot clear it, browse accessible issue pages.

**Reprocessed Chronicling America text.** After a text search misses, check the Library of Congress’s **Reprocessed Batches** list and follow the relevant batch link to check for the exact issue. For example, the table lists `dlc_mazda_ver02` for selected *New-York Tribune* issues in 1883, 1888 and 1893, reprocessed on 11 April 2025 [S73 @2026-12-20]. Rerun the text search using only the cleared terms if that issue is in a batch reprocessed after the first search. Verify any hit against the printed page. If you cannot match the issue to a batch, leave its reprocessing status open.

**Title essays.** If the Chronicling America title has an essay, check it for changes in name, format or ownership and for relationships with other area papers [S74]. Use any named titles and dates as leads and confirm the exact issue against the title’s date list or library holdings. Keep a proposed merger or succession open unless the essay or another source documents it.

To look for a smaller U.S. archive, follow the state links in The Ancestor Hunt's **Newspaper Links**. For Advantage Archives, also search **Community History Archives** by publication place or partner institution and open the local archive's title list. Check the institution's own holdings page if no online run turns up [S5 @2026-11-22] [S6 @2026-11-22] [S10 @2026-11-22] [S11 @2026-11-22] [S12 @2026-11-22].

To find another host, browse Cyndi's List under **Newspapers → General Resources** [S52 @2026-12-12] [S53 @2026-12-12]. Follow leads for the publication place and confirm the target issue in the host's own holdings.

Check **Fulton History (Old Fulton NY Post Cards)** for titles from New York, other U.S. states and Canada [S31 @2026-12-11] [S34 @2026-12-11]. Use the title as indexed in a Boolean **Filename contains** search, then confirm the issue date on the scan [S35 @2026-12-11].

If Newspaper Finder does not surface a host, open **Projects** on Veridian's website and choose **Newspaper Collections**. Scan the project descriptions for the publication place, period and type of newspaper. Follow a matching project's link to the institution's collection, open the title and verify the exact issue date [S24 @2026-11-23] [S25 @2026-11-23].

For Japanese diaspora newspapers, use the title or publication-place browse links in Hoover's **Asia Collections** guide to reach the **Hoji Shinbun Digital Collection**. Check the matching title's issues for the target date [S24 @2026-11-23] [S25 @2026-11-23] [S26 @2026-11-23].

Hoover’s [Digital Collections description](https://www.hoover.org/library-archives/collections/digital-collections) also lists **View Collection (Subscription May Be Required)** for Hoji Shinbun. It says publisher agreements restrict some content to Stanford University users [S72 @2026-12-20]. Check the title, exact issue date and scan separately. Record a listed issue with a blocked scan separately from a date you could not locate.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Hoji Shinbun text search sends the exact query to the collection’s search service. Start with public topic terms that, taken together, do not identify anyone living or possibly living. If the needed name or combination could identify such a person, verify the recipient and clear the exact query under the [privacy gate](../SKILL.md#privacy-gate) before entering it. If you cannot clear it, browse accessible pages for the date.

Hoover describes searchable OCR for Hoji Shinbun images where possible [S72 @2026-12-20]. If the target issue has searchable text, search using only the cleared terms to locate a candidate page and verify its printed wording on the scan. After a search miss or where OCR is unavailable, browse any accessible pages for the date. If an OCR hit points to a blocked scan, keep it as a lead and leave the wording unverified.

When the country or title has sparse results in Newspaper Finder, check the country's own newspaper collections. For Dutch titles, look in **Delpher** and check the Dutch national library's newspaper catalogue for print holdings if the target issue is missing online [S5 @2026-11-22] [S13 @2026-11-22].

**Brazilian official acts by publication date.** In the Hemeroteca Digital Brasileira, use the chronology reported in Pesquisar no Brasil to choose the first title to check. It lists Gazeta Official do Império do Brasil from 1 September 1846 to 1 July 1848, Correio Mercantil from 1 August to 23 October 1848, Diário do Rio de Janeiro from 24 October 1848 to 31 December 1854 and Jornal do Commercio from 1 January 1855 to 30 September 1862. The guide identifies the last three as private titles and gives no title for 2–31 July 1848. Check the issue inventory for those dates and verify the actual issue and act before citing it. [P1]

For a Swedish daily, open **Om innehållet i Svenska tidningar** and check the linked newspaper list for the title's digitized date ranges and any listed gaps [S15 @2026-12-12] [S50 @2026-12-12]. Use **Alla titlar** to select the paper, leave the keyword field empty and filter by year to look for the target issue [S44 @2026-12-12].

A remote keyword match can locate a protected page while its scan and surrounding text remain hidden [S15 @2026-12-12] [S44 @2026-12-12]. For a protected scan, follow the suggestion from the available excerpt [S49 @2026-12-12] and use **Bibliotek med full tillgång** to choose a reading location in Sweden [S51 @2026-12-12]. Confirm the exact issue on site.

For a Swedish title missing from **Svenska tidningar**, check the National Library of Sweden's holdings in **Libris**. Read the coverage through 1906 as the library's collection of Swedish daily newspapers, with selected periodicals. For example, if *Stockholm Gazette* is missing from your search, check Libris record 2811179 for the library's holdings [S14 @2026-11-22] [S15 @2026-11-22] [S16 @2026-11-22].

For historical Finnish-language material in the Swedish press, check *Haaparannanlehti*, *Pohjola* and *Pohjolan sanomia* under **Alla titlar** in **Svenska tidningar** [S14 @2026-12-12] [S43 @2026-12-12] [S45 @2026-12-12]. Narrow the title's issue list by year and open the scan for the target date [S44 @2026-12-12]. The archive offers free remote reading for digitized issues older than 100 years [S15 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A full-text query sends the exact terms to the Deutsches Zeitungsportal. Start with public topic terms that, taken together, do not identify anyone living or possibly living. Before entering an identifying term or combination, clear the recipient and exact query under the [privacy gate](../SKILL.md#privacy-gate). If you cannot clear it, browse by publication place, title or date.

For a historical German title, use the **Deutsches Zeitungsportal** to search the digitized text with the cleared terms or browse by publication place, title or calendar date. Use the **Zeitschriftendatenbank (ZDB)** to check publication dates, predecessor and successor titles, related editions and libraries reporting holdings. Follow an available full-text link. Check that the opened issue bears the target date. A miss in the digitized collection leaves the wider holdings search open [S29 @2026-12-09] [S30 @2026-12-09].

If the newspaper title is still unknown, submit a cross-title full-text query using the cleared terms across the Deutsches Zeitungsportal’s digitized issues and titles, a search described in its project documentation [S29 @2026-12-20]. If no candidate appears, use a known publication place or date to check for the issue, then check whether its text is searchable.

### Check Canadian newspaper issues

**Canadian microfilm loans.** Before planning an Ottawa visit for a reel held by Library and Archives Canada (LAC), check its last-resort loan policy. A Canadian library outside the National Capital Region can check eligibility when LAC holds the only circulating copy. Pre-Confederation publications and material available from another lender or online are excluded [S56 @2026-12-19].

**LAC microform holdings.** In [Newspapers on microform](https://www.canada.ca/en/library-archives/collection/research-help/newspapers/microform.html), select the region and search **Filter items** by title word, publication city or call number. Reuse the call number across title or place changes. Read the held dates and gaps, then open the row’s title in Aurora. For example, the Ottawa self-service listing for *The Ottawa Citizen* spans 1943–1949 and flags incomplete holdings in 1949 [S57 @2026-12-19] [S58 @2026-12-19].

**Aurora title and held copy.** In Aurora’s main search box, enter the title and publication city together, as in `Journal Edmonton`. The **Format** options **Newspaper** and **Journal, Magazine** mostly return print and microfilm respectively. Verify the format in the full record and use **Follows** or **Followed by** for a title change. Check **Retrieval Options** and the item location for an actual copy because Aurora also lists national bibliography records. For film, verify the held dates in the microform chart [S57 @2026-12-19] [S58 @2026-12-19] [S59 @2026-12-19].

**Archives of Ontario.** In finding aid L 23, look up the publication place in A2 for original newspapers (A3 for Toronto) or A5 for microfilm. Check **Run** and the gap notes alongside **Dates**. For film, copy the N number and match the date to a reel in the self-service reading room. For originals, record the container and allow for advance retrieval from off-site storage. The Colborne *Northumberland Pilot* of 9 April and 20 August 1857 is listed in print container 13-2 [S60 @2026-12-19] [S61 @2026-12-19].

**Nova Scotia Archives.** Search *Nova Scotia Newspapers on Microfilm* by title and publication place, record the reel and read its exceptions [S63 @2026-12-19]. For Halifax’s *Acadian Recorder*, reel 5214 excludes 19 March 1853 [S63 @2026-12-19], but the archive’s digital issue record has page links for that date [S64 @2026-12-19]. For 9 June 1869, carry both reels 5226 and 5227 until you locate the issue [S63 @2026-12-19]. If film and digital searches leave a gap, check the separate provincial index that includes paper originals [S62 @2026-12-19]. The archive’s listed reels are consulted in Halifax [S62 @2026-12-19].

**Canadiana.** In *Serials: Periodicals, Annuals and Newspapers*, use **Search within this collection** for the newspaper title and then read **List of Issues** under the matching title. For New Brunswick’s *Le Madawaska* (N_00749), the list jumps from no. 4 on 24 December 1913 to no. 6 on 7 January 1914. Leave no. 5 unconfirmed in this run and check another holding if the date matters [S65 @2026-12-19] [S66 @2026-12-19].

**BAnQ numérique.** Start in *Revues et journaux québécois archivés* and open the title under the publication place and date you need. On a dated notice such as Montréal’s *La Presse* of 30 November 1999, use **Calendrier** to move between issue dates. Keep the dated notice separate from the newspaper’s publication span [S67 @2026-12-19] [S68 @2026-12-19].

**Peel’s Prairie Provinces.** In the University of Alberta Library’s *Newspapers* list, search titles and places or filter by language, province or city. Compare the listed digitized issues with the publication span. Follow the title to its filtered Internet Archive issues, then narrow by year [S69 @2026-12-19]. The *Bassano News* title link leads to the 5 January 1910 issue, TBN_1910010501 [S69 @2026-12-19] [S70 @2026-12-19]. For a full-text search across the collection, use **Search text contents** with public terms that together do not identify anyone living or possibly living. Narrow by newspaper under **Subject** [S71 @2026-12-19].

**Ottawa titles in Google News Archive.** In **All Newspapers**, check *Ottawa Citizen* and *The Ottawa Daily Citizen* as separate listings. Record the title used for the target date and verify that date in the issue list or on a scan before marking either host run as covering the issue [S27 @2026-12-19].

## Check Eastern Cape newspaper issues

Cory Library’s alphabetical surname card index to *Graham’s Town Journal* lists birth, marriage and death notices and other entries. It includes events in Grahamstown, Lower Albany, Fort Beaufort, King William’s Town, Peddie and Queenstown. The library’s guide gives no complete date range for the index and lists no equivalent index for *Grocott’s Penny Mail*. [S78 @2026-12-22]

**Privacy gate:** <!-- privacy-gate: contact --> Verify what Cory Library’s front-desk staff receive or retain from your introduction, identification and exact Researcher’s Form entries, who can access those details and what access check-in provides. Clear all identifying data in those details for Cory Library before check-in and obtain separate permission from every living person whose information is included. Keep the work local if any of these checks remains unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

For a planned visit, have the researcher bring identification. After the researcher verifies and approves the exact details disclosed, check in at Cory Library’s front desk and complete its Researcher’s Form describing the nature of the research. [S78 @2026-12-22]

Look up the historical surname and use any issue reference to inspect the notice for the person, event and place. Record the *Journal*’s December 1831–1920 publication span separately from the dates indexed, issues held and issues inspected. Check index coverage for the target dates and issue availability before drawing conclusions from a surname miss. For *Grocott’s Penny Mail*, check holdings for the event window and browse the available issues. [S78]

## Distinguish a publication break from a holdings gap

If an installment series stops at the end of a digitized run, check the publication history for a pause or a successor title and check other holdings for the next issue. For Finnish-American newspapers, check the National Library of Finland's digitized holdings and microfilm listings. Track each installment by newspaper title, issue date, issue number and page [S17 @2026-11-22] [S18 @2026-11-22] [S19 @2026-11-22].

After *Amerikan suomalainen lehti* no. 6 of 9 February 1894, look under *Amerikan suomalainen* for no. 7 of 9 March 1894, listed on reel Mf 35 670 [S17] [S18].

If the issue is missing from a legal-deposit collection, look for evidence of receipt or non-delivery and check other holdings before ruling out publication. For *Tidningen Upsala* in 1874, the library's correspondence about missing issues records a failure to deliver the deposit copies [S20] [S21].

For U.S. research around World War I, verify which local German-language titles were still publishing at the target date and look for contemporaneous English-language papers serving the same place if the German-language search comes up empty [S22] [S23].

## Handoffs

- [newspapers com search recovery](newspapers-com-search-recovery.md)
- [historical newspaper section search](historical-newspaper-section-search.md)
- [local repository uncatalogued holdings](local-repository-uncatalogued-holdings.md)

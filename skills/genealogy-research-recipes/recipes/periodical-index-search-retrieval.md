---
id: "periodical-index-search-retrieval"
title: "Search a genealogical periodical index and retrieve the article"
summary: "Search a genealogical periodical index such as PERSI and retrieve the article."
kind: "records"
scope: {"platforms": [], "tasks": ["Full-text search of Russian newspapers, and provincial gazettes (губернские ведомости) on paper or microfilm."]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "PERIODICAL-INDEX-SEARCH-RETRIEVAL-01", "text": "A personal-name miss therefore usually means the article text was never searched, and a hit is only a citation."}, {"id": "PERIODICAL-INDEX-SEARCH-RETRIEVAL-02", "text": "Until the gate is answered, keep the request as an unsent draft on the user's device."}]
handoff: []
checked: "2026-11-07"
checked_basis: "checked 2026-11-07"
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": ["contact"]}
router: {"section": "Records by type", "group": "Books, periodicals and manuscripts", "order": 3880}
---

# Search a genealogical periodical index and retrieve the article

Use this recipe when an ancestor's surname, place or event might appear in a genealogical or historical society periodical, and you are searching an article index such as PERSI or the German indexes Der Schlüssel, Familiengeschichtliche Quellen and Quellenschau für Familienforscher. None of these is a full-text index. Most of what they record comes from article titles, plus authors and subjects that indexers assign. A personal-name miss therefore usually means the article text was never searched, and a hit is only a citation. The same logic applies to book searches that cover only metadata, which are handled in [HebrewBooks search recovery](hebrewbooks-search-recovery.md). To audit FamilySearch Catalog holdings for a locality, use [FamilySearch practical workflows § 2](familysearch-practical-record-workflows.md). For wording negative-search statements in a report, use the [standards audit](genealogy-standards-audit.md).

## Contents

- Record each index's depth and coverage before searching
- Build the query set from place, jurisdiction and event
- Search the Finnish Historical Bibliography
- Carry every hit to the article
- When a Russian periodical has no index: full text or the paper run
- Report bounded results

## Record each index's depth and coverage before searching

- **PERSI only matches what the indexers recorded.** PERSI was developed by the Allen County Public Library (ACPL). It is not an every-name or every-word index. A searched word has to be in the article title, or in a subject, place or surname keyword the indexers assigned, to be found. Presenters add two points:
  - S2 says authors are indexed along with titles.
  - ACPL staff in S8 say that when an author gives an article an oblique title (their example is "bones"), indexers add a plain subject such as cemetery records.

  [S2], [S7], [S8]

- **Search PERSI where it is hosted now.** Start with ACPL’s free PERSI search [S18 @2026-11-19]. In the published descriptions checked, ACPL staff compile PERSI, and this copy is the larger one. The archived Findmypast description lists a second copy with fewer entries but images of some articles [S19 @2026-11-19]. Check access and article coverage on the current collection page. Talks recorded before 2022 describe earlier interfaces.

- **Privacy gate:** <!-- privacy-gate: third-party-tool --> Repeating the PERSI query sends the research subject’s surname to the ACPL Genealogy Center. Answer the [privacy gate](../SKILL.md#privacy-gate) in writing before submitting data about anyone who may be living.

- **Recheck an earlier Findmypast surname miss at ACPL.** If the Findmypast PERSI search yielded no useful lead, run the same surname in ACPL’s **Surname Search** before closing the query. [S123 @2026-12-12], [S124 @2026-12-12]

- **German indexes: each one indexes to a different depth.** One presenter describes the three indexes the same way across four talks:
  - **Der Schlüssel:** nine volumes, each with locality, subject and surname indexes. All three are drawn only from article titles. He adds that the surname index also covers authors and compilers. A surname that appears only inside an article, such as a name in an extracted town census, is not indexed. [S4], [S10], [S11]
  - **Familiengeschichtliche Quellen:** a surname index only. He says it covers every surname in every article. [S4], [S13]
  - **Quellenschau für Familienforscher:** separate town and district locality indexes, plus subject and surname indexes. He says that for the years it covers, it indexes surnames, places and subjects throughout the articles, not just in titles. [S4], [S13]
- **Record each index’s years for the periodical.** In one comparison Der Schlüssel and Quellenschau both covered 1928–1931, but they indexed to different depths [S13]. Search each applicable index before ruling out a surname that appeared only within an article.
- **Look up each numbered entry.** In Der Schlüssel, a locality entry does not list the surnames or subjects in the article, and a surname or subject entry does not give the places. The presenter shows item numbers that lead to the full entry. Looking up each number is the only way to see what the article covers. [S10], [S11]

- **Privacy gate:** <!-- privacy-gate: third-party-tool --> The AMF journal search sends published journal titles and article-title words to the AMF Archive Database. Keep personal search details out of the query.

- **Search AMF society journals at article level.** For journals of the Arbeitsgemeinschaft für mitteldeutsche Familienforschung, open the catalogue from the [AMF search guide](https://www.amf-verein.de/archiv/recherche/archiv-datenbank-2). Use **Bibliotheksrecherche** (library search) where available. Search by journal title or article-title words and look for **Zeitschriftenartikel** (article records). Carry the matching citation to its issue. Keep a miss within the records searched, because the association continues to expand the catalogue and its indexes. [S111 @2026-12-12], [S112 @2026-12-12]

- **Search GPAI as well for English-language periodicals of 1962–2001.** The Genealogical Periodical Annual Index is a separate printed index, published yearly from 1962 to 2001 and indexed by surname, location or topic [S36]. A Library of Congress guide, read in its 2009 capture, shows the depth changing by volume. Volumes 1–4 (1962–65) are arranged by broad subject, article title, principal surname, author and place. Volumes 5–8 (1966–69) are arranged by male personal name, place, subject and author. Volumes 13–30 (1974–91) are arranged by personal name (surname and given name), locality and topic. The guide lists volumes 9–12 as not yet published [S35]. A PERSI miss for those years says nothing about GPAI. Record which volumes you searched and how each was arranged, and don't treat a woman's name missing from volumes 5–8 as a negative. One presenter recommends GPAI for articles about the research area but calls it hard to use (partial read: transcript excerpts only) [S37].

- **Search Jacobus for early U.S. genealogical periodicals.** Look up Donald Lines Jacobus's *Index to Genealogical Periodicals* in library catalogues under the original volumes (1932, 1948 and 1953) or the Genealogical Publishing Company reprint from Baltimore (chapter reading, partial read) [S48]. The 1978 reprint combines all three volumes in one [S49]. Use the periodical's publication year to choose a starting volume: volume 1 through 1931, volume 2 for 1931–1946, and volume 3 for 1947–1952. Check both volumes 1 and 2 for 1931. Search by surname, personal name or locality and check which issues of the periodical the volume indexed before interpreting a miss. Continue with PERSI or the journal's own index for years or titles outside Jacobus's coverage. [S49]

- **Choose the right index for the Register.** For the *New England Historical and Genealogical Register*, which began in 1847 [S56], use the *Index of Persons* for volumes 1–50 [S58] or Jane Fletcher Fiske’s *Index of Persons* for volumes 51–148 [S59]. Use Margaret Wellington Parsons’s 1959 abridged index to volumes 51–112 for genealogies, biographies, places and topics. Check separate volume indexes for individual names when the consolidated person index is unavailable or the target volume lies outside its range. Jacobus describes the Parsons and volume-index routes in the chapter reading (partial read of the transcript). [S57], [S60] The Register’s start date also appears in the periodical-history talk (partial read of the transcript). [S53]

- **Check annual indexes in *The New York Genealogical and Biographical Record*.** Include the journal when looking for record abstracts about a New England as well as a New York family (partial read of the chapter transcript). [S57] Search the annual indexes by surname in volumes 1–25 and by individual name from volume 26. For witnesses in church-record transcripts, supplement Worden’s cross-volume index with the publisher’s full-text search. [S61]

- **Choose a New Jersey journal index by what you know.** For records published in *The Genealogical Magazine of New Jersey* (begun in 1925, partial read of the chapter transcript) [S57 @2026-11-22], use the society’s **Digital GMNJ Name, Subject, Author and Place Indexes** and check the volume range of the index you choose. Carry the resulting volume and page to the journal. [S62 @2026-11-22]

- **Search *The Virginia Genealogist* by its full-run index.** For Virginia records in the journal Jacobus identifies (partial read of the chapter transcript) [S57], look up John Frederick Dorman’s *Index to the Virginia Genealogist*, volumes 1–50, covering 1957–2006. Use the smaller volumes 1–20 index only for 1957–1976. [S63]

- **Privacy gate:** <!-- privacy-gate: third-party-tool --> The journal search sends the ancestor's name and any entered search details to American Ancestors. Answer the [privacy gate](../SKILL.md#privacy-gate) before submitting data about anyone who may be living.

- **Search American Ancestors journal databases by name.** Use the [Journals and Periodicals search](https://www.americanancestors.org/search/category-search/98/journals-and-periodicals) to look for the ancestor even after a PERSI surname miss [S129 @2026-12-12], [S132 @2026-12-12]. Check *The New England Historical and Genealogical Register* and, with membership access, *The Virginia Genealogist* when relevant. Bound a miss by the volumes covered in the database you searched. [S131 @2026-12-12], [S133 @2026-12-12]

For *North Irish Roots* issues from 1984 through 2021, look in the North of Ireland Family History Society’s **Members’ Area** for the *Guide to the Journals*. The society says the guide supports lookups by ancestral surname, townland or other place [S83 @2026-12-08].

- **Find *AVOTAYNU* articles by country or topic.** Browse the publisher's subject index, such as [Poland](https://www.avotaynu.com/subindex/indexp.htm) or [General](https://www.avotaynu.com/subindex/indexg.htm). Copy the article title and the volume, issue and page from the entry. Limit a miss to the selected articles on the pages you browsed. [S136 @2026-12-12], [S137 @2026-12-12]

  The publisher lists the 1985–2011 anthology described in CompGen's search-result excerpt [S134† @2026-12-12] as temporarily unavailable [S135 @2026-12-12]. Match the citation to the issue in a library holdings list. The [Midwest Genealogy Center's periodical holdings](https://www.mymcpl.org/sites/default/files/MGC-periodicalholdings.pdf#page=27) list bound volumes 1–34 (1985–2018) [S138 @2026-12-12].

## Build the query set from place, jurisdiction and event

- **Write the locality list first.** Before searching, list the ancestral place's jurisdictions: civil, parish, court or district, and region. Use the list for locality searches and when scanning tables of contents. [S12]
- **Search the surname, then the place with event terms.** Start with a surname search for articles about the family. Then search the place combined with record-type or topic terms. For a death, try death, died, burial, probate, will and cemetery. An article is filed under whatever title its author chose. [S8]
- **Don't search an individual's full name; search the topic.** This does not contradict the surname search above. Articles rarely name a particular ancestor in the title, so a query for one individual's name mostly returns nothing. Presenters give two worked examples: a county with "churches" or "ministers", and a town with "probate". [S9], [S14], [S15]
- **Keep queries short.** Each extra keyword narrows the results. A 2016 presenter said PERSI accepts asterisk wildcards. That describes an earlier interface, so test whether wildcards work in the current ACPL search before relying on them. [S7]
- **Don't search only the target place's own journals.** Material about one place can be printed in an unrelated region's periodical, for example as filler pages. Use a cross-periodical index. [S1], [S2]
- **Follow cross-references,** such as a region pointing to its sub-regions, through to further entry numbers. [S13]
- **Copy any qualifier printed after a place name exactly.** Examples are Kr. (Kreis, district) or an abbreviation for a cultural or topographical region. Resolve the qualifier in the Meyers gazetteer, which separates same-named places by Kreis, before tying the article to one place. In the worked example, one of four like-named places matched the printed district. [S11]
- **Treat an entry marked Rez. (Rezension) as a book review.** It points to a separately published book. Look for holdings of that book, for example in WorldCat. [S11]
- **Track authors.** Note the author of any relevant article and add that name to later surname searches. Authors often write more than one article about the same family or area. [S10], [S12]

- **Browse society back issues for guides to local records.** Open the publications pages of genealogical and historical societies serving the locality. Scan the available back issues' contents for articles that describe records for that place, even when you have no article citation. [S139], [S140], [S141]

- **Privacy gate:** <!-- privacy-gate: third-party-tool --> The newsletter lookup sends the research subject's surname to the ACPL library catalogue. Answer the [privacy gate](../SKILL.md#privacy-gate) before submitting data about anyone who may be living. Use the published title and publisher for follow-up searches at other repositories.

- **Search the ACPL catalogue for surname newsletters.** Enter the surname in **Search catalog** on the [Genealogy Center's Research Resources page](https://www.acpl.lib.in.us/genealogy/research-resources), even if PERSI returns no article citation [S128 @2026-12-12], [S130 @2026-12-12]. Open the full record for a matching newsletter. When it lists a publisher, use that name with the newsletter title to look for copies elsewhere [S129 @2026-12-12].

- **Check the journal's own surname indexes before obtaining an issue.** When you have a likely journal, look for volume-level surname indexes on the publisher's site. Check the relevant volumes even after a PERSI surname miss. [S43]

  For *San Diego Leaves & Saplings*, open **Indexes – Leaves & Saplings** on the [San Diego Records page](https://casdgs.org/San-Diego-Records/) and browse the public surname index for each relevant volume. Use the index locator to read the matching page in the society's member archive or in a library copy. [S44 @2026-11-20]

- **Look for reader inquiries in *Everton's Genealogical Helper*.** In the [MyHeritage Collection Catalog](https://www.myheritage.com/research/records-catalog/), look up *Everton's Genealogical Helper* [S101 @2026-12-11], [S102 @2026-12-11]. Use this collection to look for ancestors named in readers' published inquiries [S101 @2026-12-11], [S103 @2026-12-11].

  **Privacy gate:** <!-- privacy-gate: third-party-tool --> A name search sends the ancestor's name and any identifying search details to MyHeritage. Answer the [privacy gate](../SKILL.md#privacy-gate) in writing before submitting the query.

  Search the Everton collection by the ancestor's name after clearing the gate. Read any matching notice, record its issue and page, and use the reader's statements as leads to verify.

- **Scan short PERSI surname hit lists before filtering.** Read the unfiltered titles for an unusual surname when the list is short. For a long list, put the place in the **Search Article Title** box under the **Article Title** column. Clear that filter and check the unfiltered list again when a relevant title could omit the place. [S38 @2026-11-18], [S39 @2026-11-18]

- **Browse PERSI's subjects within the locality.** For an English locality, open **British Isles**, choose England under **Country**, and enter the place in **County or City/Town** [S38 @2026-11-18], [S40 @2026-11-18]. For a U.S. county, open **United States**, choose the state, then choose the county [S38 @2026-11-18], [S41 @2026-11-18]. Open each relevant subject in the results. A county search starts from the articles indexed to that county, so follow it with a title-keyword pass for a distinctive town name. [S39 @2026-11-18]

- **Use county results to find local context.** Open **History** and **Maps** in the PERSI results for the county where the family lived [S31 @2026-12-12]. Compare the place and period described in the article or depicted on the map with the family's documented residence [S127 @2026-12-12]. Use any overlap as local context and seek separate evidence that the event affected the family.

- **Use PERSI’s Other Countries route for Eastern European localities.** Start with **Other Countries** on the ACPL search menu, then work through the localities and subjects relevant to the research question. [S50 @2026-11-22], [S51 @2026-11-22]

- **Add PERSI's record types to place searches.** ACPL's PERSI handout lists the subject categories and record types PERSI uses: biographies, cemeteries, census, church, court records, deeds, directories, history, institutions, land, maps, military, naturalization, obituaries, passenger lists, school records, tax lists, vital records, voter lists, wills and other. Pair the place with each type that could record the event. Before narrowing, read the wording of the titles already in the results and take your next keywords from it, as the handout advises. [S31 @2026-11-16]

- **Use PERSI's Research Techniques to find how-to articles.** Start with the broad record type and narrow to the method or topic you need. Keep this search separate from a locality search for published records. [S38 @2026-11-18], [S39 @2026-11-18]

- **Use Article Title Keyword for distinctive places or events.** Enter a distinctive town name of at least five characters and scan the titles for the right town [S38 @2026-11-18], [S39 @2026-11-18], [S42 @2026-11-18]. When an event name brings up several occurrences, filter the **Article Title** column by the event year. Leave **Publication Year** alone and check the unfiltered titles for articles that omit the year. [S38 @2026-11-18], [S39 @2026-11-18]

- **Search PERSI for an immigrant community.** For migration context, enter the immigrant group's name in the article-title search and screen the hits for the destination city, even after a surname miss [S42 @2026-12-11], [S110 @2026-12-11]. Read promising articles for the community's neighbourhoods and migration patterns. The city-and-group query comes from the available excerpt [S109 @2026-12-11].

- **Search PERSI for the institution by name.** When you know where an ancestor taught or studied, enter the institution's name in the **Keyword** field of PERSI's article-title search [S42 @2026-12-11]. Read local periodical articles about the institution for its history and leads to further sources, even when the ancestor's name yields no hit.

  The example from the available excerpt is Southland College [S104]. For that school, start with Dale P. Kirkman's article in *Phillips County Historical Quarterly*, vol. 3, no. 1 (September 1964), pp. 30–33. [S107]

- **When the original record is lost, look for a printed transcription.** Society periodicals printed abstracts and transcriptions of local records, cemetery transcriptions among them, and PERSI indexes those articles [S33], [S34]. A transcription located through the index preserved information from records later lost in a fire, according to the ACPL account (partial read: transcript excerpts only) [S30]. Before reporting a destroyed record's content as lost, search the place with that record type. Cite and weigh what you find as a derivative of the lost original, not as the original.

- **Find *Family Tree Magazine* articles by publication year.** Start with the index covering the year the article appeared (issue preview, partial read) [S45].

  Open the public [combined 2000–2004 index](https://familytreemagazine.com/wp-content/uploads/2017/08/ftmindex.pdf) for those years [S47 @2026-11-21]. The publisher's [article index page](https://familytreemagazine.com/freebie/article-index-downloads/) offers the PDF bundle at no charge and requires an email address on its download form. Search the relevant index by subject and use the listed issue date and page number to retrieve the article from the back issue. [S46 @2026-11-21]

  **Privacy gate:** <!-- privacy-gate: third-party-tool --> Submitting the download form sends the user's email address to Family Tree Magazine. Answer the [privacy gate](../SKILL.md#privacy-gate) in writing first.

  Submit the magazine's index download form only after clearing the gate. If the form route is unavailable, look for a public PDF for the publication year or browse the magazine's issue contents.

- **Check a yearbook bibliography for a named subject missing from an article title.** Read its annotations or subject entries alongside the titles and use the yearbook title, volume, year and pages to retrieve the article. For example, the Finnish Literature Society bibliography names Paul Widemark as the subject of Senni Timonen’s *Unohtunut Karjalan-kävijä* in *Kalevalaseuran vuosikirja* 57 (1977), pp. 195–215. [S70], [S71]

## Search the Finnish Historical Bibliography

- **Match the Finnish Historical Bibliography to the publication year.** Search its ARTO references in Finna. Melinda documents broad coverage from 1960 to about 2012, thinner coverage through 2018, about half of the 1950s, and scattered older entries. For publication years through 1990, also check the printed bibliography for the year in question, using [Doria’s volume listings](https://www.doria.fi/handle/10024/136376/browse?etal=-1&order=ASC&rpp=20&sort_by=1&starts_with=P&type=title). The early runs include 1544–1900, 1901–1925 and 1926–1950. Keep an ARTO miss within the limits of that coverage. [S72 @2026-11-22], [S73 @2026-11-22], [S77 @2026-11-22]

- **Use the specialist bibliographies for press and literary leads.** For Finnish press titles, look up Akseli Routavaara’s *Suomen sanomalehdistö 1771–1932* and Väinö Kaarna and Kaarina Winter’s *Suomen sanomalehdistön bibliografia 1771–1963*. Choose by publication year and carry any title and issue clues to the newspaper run. For literary studies from 1901–1925, look up Sulo Haltsonen’s *Luettelo suomalaisista kirjallisuudentutkimuksista 1901–1925* in *Kirjallisuudentutkijain seuran vuosikirja*, volume 11 (1954). [S72], [S74], [S75], [S76]

- **Start a Finna search from the record’s classification.** Open a relevant ARTO citation and follow its **Luokitus** classification link. For medieval history, retain the complete displayed `"z HIS:7"` when testing the classification search. Compare it with the shorter `"HIS:7"` keyword query in your own Finna session and inspect the classification on candidate hits before accepting them. [S77 @2026-11-22], [S78 @2026-11-22], [S79 @2026-11-22]

- **Check classifications against the edition for the work’s publication year.** Compare the printed schedules for 1981–85 and 1986–90 when a subject code disagrees with the article. Search the subject in words as well as by code. A Kanteletar article carries `HIS:17.2` in ARTO, even though the later schedule uses 17.2 for newspapers, periodicals and calendars. [S73 @2026-11-22], [S78 @2026-11-22], [S80 @2026-11-22], [S81 @2026-11-22]

- **Search medieval-history codes across publication years.** Check the medieval-history class in the corresponding print volume and run the ARTO `HIS:7` search across the older years as well. The 1980 article *Ålands kyrka intill föreningen med Åbo stift* carries ARTO code `HIS:7.3`, so a search restricted to publications from 1986 onward can miss it. [S78 @2026-11-22], [S82 @2026-11-22]

## Carry every hit to the article

- **Privacy gate:** <!-- privacy-gate: contact --> A request to a publisher or society, a library, an interlibrary-loan service or ACPL sends the user's name, contact details and wanted citations outside the user's own account. Before sending one, answer the [privacy gate](../SKILL.md#privacy-gate) in writing for that destination. Send only the citation and the requester details the holder asks for, and nothing from the user's tree or about living relatives. Until the gate is answered, keep the request as an unsent draft on the user's device.
- **Record the full citation.** For each hit, record:
  - article title
  - periodical title
  - issuing society or publisher
  - volume and issue
  - year
  - the index's entry or item number

  A hit list is a list of citations to work through, not a set of findings. [S3], [S7], [S10], [S14]
- **Try retrieval routes and log each one.** Presenters name these routes:
  - an online copy found by searching the article title
  - the publisher or society
  - other repositories, such as FamilySearch holdings or a state memory project
  - WorldCat holdings and interlibrary loan
  - a copy order from ACPL. One presenter treats this as the fallback when no other copy turns up. The presenter describes emailing the citation to ACPL for a copy quote [S2]. ACPL's contact page, checked 2026-11-07, confirms <genealogy@acpl.info> for the Genealogy Center. [S20] Ask for the current article-order procedure and quote rather than treating the old form or fee as current.

  [S2], [S3], [S6], [S7], [S8], [S9]
- **Confirm ACPL's current order terms before relying on them.** Presenters in 2021–22 mentioned these terms, and none has been confirmed as current:
  - a fee per order form (S14)
  - about four to six weeks' turnaround (S8)
  - staff sometimes checking whether the person is named (S14)

  [S8], [S14]
- **Check each holding volume by volume.** Library and digitized runs often have gaps. A digitized run only shows the copies one repository held, and Google Books results do not list volumes in order. Record which volumes and issues each holding actually has. [S5]
- **Check the volume itself.** Once you have the volume, also check its table of contents and any surname index for the volume or issue. [S12]

- **Verify the publication run before chasing announced issues.** Check the serial's title record for the first and last published issues or a cessation note (MARC field 362 when available) [S146]. A listed frequency can reflect the publisher's plan even when the title ended after one issue [S147]. If the first issue is confirmed as the last, search that issue and look elsewhere for branches slated for later issues. [S145], [S147]

- **Look beyond numbered article pages for a published portrait.** When a society-journal lead names a portrait, check the issue’s contents for a frontispiece and browse the plates. For the DAR portrait lead from the available excerpt [S116], turn to plate 3, “Faith Trumbull in Girlhood,” the frontispiece of *The American Monthly Magazine*, vol. 19, no. 3 (September 1901) [S117]. Cite the issue and plate together, and record the sitter name as printed.

- **Follow PERSI's issue link first.** Open the relevant subject's article list and look for the link icon by the ACPL call number. When present, follow it to the free digital issue [S108 @2026-12-11]. Use the citation and the issue's contents to locate the article. If the link is missing or the copy is inaccessible, continue with the other retrieval routes.

- **Prepare a pull list for a visit to ACPL.** Before visiting the Genealogy Center in Fort Wayne, record the article title, journal title, ACPL call number, volume and issue from each PERSI citation you want to retrieve [S110 @2026-12-12], [S127 @2026-12-12]. Pull the matching volumes on site. Scan or photograph the issue's title page and the article pages, and keep the images on the user's own device [S127 @2026-12-12], [S128 @2026-12-12].

- **Try retrieval routes in this order and log each one.** ACPL's PERSI handout puts the publisher first, a library that holds the periodical second and an ACPL order last, and says ordering from ACPL is not the fastest route [S31].
  - an online copy found by searching the article title, or a digitized issue on the publisher's or society's own website
  - **Privacy gate:** <!-- privacy-gate: contact --> A copy request to the publisher or society sends the user's name, contact details and the wanted citations to that publisher or society.
  - the publisher or society, at the contact details PERSI lists for the publisher in its results; ACPL calls a request to the publisher typically the fastest way to a copy [S31 @2026-11-16]. If the society has dissolved, go to the library routes; do not trace a former editor or member.
  - other repositories, such as FamilySearch holdings or a state memory project
  - **Privacy gate:** <!-- privacy-gate: contact --> A loan request sends the user's name, library account details and the wanted citations to the user's own library and, through it, to the lending library.
  - a library that holds the periodical. Search WorldCat for the periodical title, not the article title [S31], then visit a holding library or ask your own library for an interlibrary loan.
  - **Privacy gate:** <!-- privacy-gate: contact --> An article order sends the user's name and email address, the requested mailing address and the wanted citations to the ACPL Genealogy Center by email.
  - a copy order from ACPL, last (next bullet).

  ACPL staff add the publisher's own digitized issues and the WorldCat search by periodical title (partial read: transcript excerpts only) [S30]

- **Read eligible JSTOR articles in the browser.** A free personal account allows up to 10 eligible reads every 30 days. [S105 @2026-12-11]

  **Privacy gate:** <!-- privacy-gate: third-party-tool --> JSTOR receives the user's email address and password during email-based registration or sign-in. Answer the [privacy gate](../SKILL.md#privacy-gate) in writing before entering those details. [S106 @2026-12-11]

  Have the user sign in or register with JSTOR directly after clearing the gate. If the matching article has no PDF download, choose **Read online** when offered. [S105 @2026-12-11]

- **Order from ACPL on its current article order form.** Open the [article order form](https://www.genealogycenter.info/pdf/Article-ORDER-FORM.pdf) and enter the full PERSI article and journal titles for up to six articles per form [S38 @2026-11-18], [S32 @2026-11-18]. ACPL's handout directs you to email the completed form to <genealogy@acpl.info> and lists $7.50 per order plus $0.20 per copied page, excluding the cover or title page [S31 @2026-11-18]. The posted form calls for prepayment of the $7.50, asks you to allow six to eight weeks and rules out orders by phone [S32 @2026-11-18]. Confirm payment timing in the order inquiry before sending money.

  Copy the ACPL call number and issue details into the form [S32 @2026-12-12]. ACPL's handout specifies email delivery of the article copies and fee statement [S31 @2026-12-12].

If a PERSI heading is missing from the cited issue's table of contents, first confirm the journal,
volume and issue, then inspect the complete cited issue for the indexed subject. The ACPL
presentation explains that indexers sometimes create a title for an untitled passage. Preserve
the index heading separately from the printed passage and its page locator; a TOC miss alone
does not close the enquiry. [S16]

- **Recheck the issue number when a tree citation leads to the wrong pages.** Match the article's author and title in a periodical bibliography, then confirm the issue number and printed page range in the journal. [S143], [S141]

  Estes cites Geneviève Massignon’s *Les Trahan d’Acadie* at no. 4, p. 16 [S142], which falls in another article [S144], so use the fifth *Cahier* of the Société historique acadienne (1964), pp. 10–23 [S143], [S141].

When the citation or inspected article suggests continuation in another issue, identify the
additional parts in the copy request. If the extent is unclear, ask the holder whether it
continues and which parts the request covers. Record each supplied or still-outstanding part;
one indexed citation or one received copy does not establish that every instalment was obtained. [S17]

- **Use the journal title in effect for the issue.** For *The American Genealogist*, search *New Haven Genealogical Magazine* for volumes 1–8 beginning in 1922, *The American Genealogist and New Haven Genealogical Magazine* from July 1932, and *The American Genealogist* from 1937. For the early New Haven family sketches, also search *Families of Ancient New Haven*, the reprint title. [S54], [S55] Jacobus describes the early project and a later presenter mentions the title change (partial read of both transcripts). [S52], [S53]

- **Check the earlier title for Pennsylvania society articles.** In catalogues, search under the Genealogical Society of Pennsylvania’s *Publications* for volumes before 16 and *The Pennsylvania Genealogical Magazine* from volume 16 (1948). [S64] Jacobus recommends the society journal for Pennsylvania research (partial read of the chapter transcript). [S57]

- **Privacy gate:** <!-- privacy-gate: third-party-tool --> The *Die Fundgrube* lookup sends the published series title or publisher name to the AMF Archive Database. Keep personal search details out of the query.

- **Check *Die Fundgrube* issues for scans in the AMF Archive Database.** Search for the series title or use **Herausgeber** in the systematic search for *Korb’sches Sippenarchiv*. Match the issue number [S111 @2026-12-12], [S113 @2026-12-12], [S114 @2026-12-12]. Look for a thumbnail on the matching entry and open the full scan if you already have member access [S115 @2026-12-12]. If you can see only the catalogue entry or thumbnail, record the issue as held and unread.

- **Find the exact issue of *Hessische Genealogie*.** Follow the GenWiki link on the [HfV journal page](https://www.hfv-ev.de/wir-ueber-uns/zeitschriften/) and browse the issue tables of contents and any register listed for the year. Carry the year, issue number and any listed page to the copy you read. [S84 @2026-12-11], [S85 @2026-12-11], [S86 @2026-12-11], [S87 @2026-12-11]

  When matching a catalogue record, use the Hessische familiengeschichtliche Vereinigung (HfV) as the issuing body for 2018–2023. From 2024 the three Hessian genealogy societies issued the journal jointly under the same title. [S84], [S86]

  With HfV member access, read the matching digital issue in the **Mitgliederbereich**. If the viewer offers a PDF, keep it on the user's own device. Without member access, match the year and issue number in the [GENDI-Shop catalogue](https://shop.odw-verlag.de/Hessische-Genealogie_1) and check stock and delivery before ordering. [S84 @2026-12-11], [S85 @2026-12-11], [S88 @2026-12-11]

  **Privacy gate:** <!-- privacy-gate: third-party-tool --> GENDI-Shop receives the selected issue and any name, email address and delivery address the user enters at checkout. Answer the [privacy gate](../SKILL.md#privacy-gate) in writing before entering checkout details.

  Submit the order for the selected issue only after clearing the gate.

- **Find German postal-history articles in DGPT's issue archive.** Browse the [**Heftarchiv**](https://dgpt.org/die-zeitschrift/) for issue titles. Open a promising issue and use its **Inhaltsverzeichnis** to record the article title, issue number and page. [S118 @2026-12-12], [S119 @2026-12-12], [S120 @2026-12-12]

  On DGPT's [**Indices** page](https://dgpt.org/die-zeitschrift/indices/), match the index to the printed title and year. The 1925–1974 register covers *Archiv für Postgeschichte in Bayern*. Use the two-part 1953–1993 register for *Das Archiv für Deutsche Postgeschichte* and the annual indexes for *DAS ARCHIV* for 2015–2025. Keep misses within the title and years you checked. [S121 @2026-12-12]

  Use *Magazin für Kommunikation* for issues from 2026 [S122 @2026-12-12]. Check the issue listing for order availability [S119 @2026-12-12]. For issues marked **Leider vergriffen** (sold out), check holdings at the Museums für Kommunikation [S119 @2026-12-12] or browse antiquarian booksellers' listings under the printed title, year and issue number [S118 @2026-12-12].

- **Find earlier *COMPUTERGENEALOGIE* articles by subject.** Browse the A–Z links in GenWiki's [**Schlagwortregister**](https://genwiki39.genealogy.net/Computergenealogie/Register/R). Take the issue number, year and page from the **Heft** column. Check the register's **Erfassungsstand** before interpreting a subject miss. [S98 @2026-12-11], [S99 @2026-12-11]

  With existing CompGen member access, match the year and issue in the [**Download-Bereich für Mitglieder**](https://www.compgen.de/der_compgen_verein/downloadbereich/) and download the issue PDF when offered. [S98 @2026-12-11], [S100 @2026-12-11]

- **Retrieve early *COMPUTERGENEALOGIE* issues from the Danish library.** Browse [**Alle online** at Danskernes Historie Online](https://slaegtsbibliotek.dk/online-lister/alle-online) for the A5 issues, Heft 1–16 (1985–1989). Match the catalogue's year and issue label with the consecutive Heft number, as in [1989/3, Heft 16](https://slaegtsbibliotek.dk/900833.pdf). Use the scan's table of contents to locate the article page. [S89 @2026-12-11], [S90 @2026-12-11], [S91 @2026-12-11]

- **Use *Slægt & Data* to locate articles in foreign journals.** Find the Danish issue in **Alle online** and browse its **Læsekredsen** section. Start with [no. 3 (September 2005), pp. 25–27](https://slaegtsbibliotek.dk/900182.pdf#page=26) for summaries of *COMPUTERGENEALOGIE* 2005/1 and 2005/2 and the Finnish *Sukutieto* 2/2005. Use the foreign journal's title, issue number and any article details in the summary to retrieve the article itself. [S89 @2026-12-11], [S90 @2026-12-11], [S92 @2026-12-11]

- **Retrieve *Drevesa* from the society's issue archive.** Match the year, volume and issue in [**Arhiv revije Drevesa**](https://rodoslovje.si/drevesa-revija/) and download the issue under **Prenos revije (PDF)** [S95 @2026-12-11]. The Slovenian Genealogical Society offers free PDFs of the issues published from 1994 through 2016 [S93 @2026-12-11], [S94 @2026-12-11] and also provides the 2019, 2020 and 2021 issues [S96 @2026-12-11]. Match combined issues by their joint number, as in [vol. 8, nos. 1–2 (2001)](https://rodoslovje.si/images/Drevesa/Drevesa%202001-1-2.pdf#page=3) [S95 @2026-12-11], [S97 @2026-12-11]. If the contents list gives no lead, search the downloaded issue locally for the name or place [S94 @2026-12-11], [S96 @2026-12-11].

- **Check the series’ own index after an Alvin miss.** For *Kungliga Vetenskaps Academiens Handlingar*, use the [academy’s archive links](https://www.vetenskapshistoria.se/samlingar/vara-arkiv/) to open the dedicated 1739–1854 search. Search by author or title words, or browse by year and page. [S66 @2026-11-22], [S67 @2026-11-22] For later volumes, match the series, volume and part in the [HathiTrust volume list](https://catalog.hathitrust.org/Record/008891274). Check its **Previous Title** link for earlier holdings. The two routes cover different runs, so an Alvin miss leaves digitization unresolved. [S65 @2026-11-22], [S68 @2026-11-22]

- **Browse *Akti* for Finnish archival collection leads.** When tracing where a document or collection ended up, look for transfer accounts and collection descriptions in the Finnish archival service’s magazine [S125 @2026-12-12]. Open [issue 2/2015](https://abcdocz.com/doc/3699415/akti-2-2015) for examples in **Lyhyet** (brief notices) and **Arkistolöytöjä** (archival finds) [S126 @2026-12-12]. Use the printed collection name and any reference to check custody in the repository’s catalogue.

- **Privacy gate:** <!-- privacy-gate: contact --> An article-copy request sends the user's name, contact details and article citation to the interlibrary borrowing service at Kansalliskirjasto in Finland. Answer the [privacy gate](../SKILL.md#privacy-gate) before sending. Keep the request limited to the citation and required requester details.

- **Use Finnish interlibrary borrowing for an overseas yearbook article.** If Finna and online searches turn up no usable copy and you are a private customer of the National Library of Finland, send an article-copy request to the National Library of Finland using the full citation. Check for an existing digital copy first and plan for a paper copy through the service. [S65 @2026-11-22], [S69 @2026-11-22]

## When a Russian periodical has no index: full text or the paper run

For Russian newspapers and provincial gazettes, look for a full-text search of the recognised page text, or go to the paper run. Full text searches every recognised word, not only the terms an index recorded. Yandex's Поиск по архивам (yandex.ru/archive) searches text that its neural networks recognised; on 2026-11-15 its newspaper projects covered «Вечерняя Москва», the periodicals of 1941–1945 and «Советский спорт» from 1922, and viewing documents needed a signed-in account [S21 @2026-11-15]. In February 2025 it added «Известия» for 1917–2024 in full text and named diocesan gazettes and «Русский инвалид» among its other periodicals [S22 @2026-11-15]. For Siberia and the Far East, Tomsk State University's library runs PRO Сибирь, with more than 120,000 open-access sources, periodicals and manuscripts among them [S23 @2026-11-15]; a family historian recommends both services and PRO Сибирь's keyword search [S24 @2026-11-15]. Search an event, place or surname instead of reading issue by issue, and read the page image of every hit. Recognised text misreads, so a miss there is not a negative.

A provincial gazette (губернские ведомости) can name individuals. A Tula genealogist lists printed lists of conscripts, voters and candidates for elected posts, and notices of property sales, awards and incidents, in «Тульские губернские ведомости»; when a run was missing online, library staff located the bound newspapers for one reader [S25 @2026-11-15]. The library holds the gazette, which ran until 12 April 1917, in print and on microfilm [S26 @2026-11-15]. Check which years of a gazette are digitised before searching, and plan a microfilm or paper search of the library's run for the rest.

Two library finding aids show which Russian newspapers are digitised and where. The Presidential Library's collection «Отечественная периодика в фонде Президентской библиотеки» (prlib.ru/collections/684567) listed 190 newspaper and 223 journal titles on 2026-11-16, from imperial runs such as «Правительственный вестник» (1869–1917) to Soviet ones, most of them in full text [S27 @2026-11-16]. The National Library of Russia's guide «Газеты в сети и вне её» lists digital copies of newspapers by title and by place of publication, has chronological, geographical and language sections, and points to printed newspaper bibliographies and the largest newspaper holdings for titles that are not online [S28 @2026-11-16].

A family historian who recommends both reports that digitisation is slow and that a catalogue often says an issue can be read only in the reading room [S29]. Record such an issue as held but unread, not as lost, and note the reading room that holds it.

## Report bounded results

- **No hits:** report a no-hit as no match in the named index and the sections or fields you actually searched (for example "no PERSI title/author/assigned-subject match" or "no entry in the Familiengeschichtliche Quellen surname index"). Give the index's depth, the periodical years it covers and the queries you ran. It does not mean no article mentions the person.
- **Hits:** report a hit as a lead until you have retrieved and read the article. Report what the article contains only after reading it, and say it names the ancestor only after you have found the person in it. A title, an index subject or an entry in the place's locality index does not show that the ancestor is named.
- **Deliverables:**
  - a query log for each index
  - the citation list
  - a retrieval register: route, holding, volumes held, and whether you retrieved the article
  - findings from articles you have read, kept separate from the bounded no-hit statements

  Send identity questions to [evidence/proof judgment](evidence-proof-judgment.md).

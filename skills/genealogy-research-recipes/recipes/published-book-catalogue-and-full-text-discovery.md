---
id: "published-book-catalogue-and-full-text-discovery"
title: "Find a published local history, compiled genealogy or family book across catalogues and full text"
summary: "Find a published local history, compiled genealogy or family book across catalogues and full text."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "PUBLISHED-BOOK-CATALOGUE-AND-FULL-TEXT-DISCOVERY-01", "text": "A miss is only a miss for that tool, query and range. It never establishes that the book doesn't exist or isn't held."}]
handoff: ["hebrewbooks-search-recovery"]
checked: "2026-11-02"
checked_basis: "opened 2026-11-02"
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["link", "request", "third-party-tool"], "contact": ["contact"]}
router: {"section": "Records by type", "group": "Books, periodicals and manuscripts", "order": 3890}
---

# Find a published local history, compiled genealogy or family book across catalogues and full text

Use this recipe when you need a published county or local history, compiled genealogy or family book, or a mention of a family inside one. Before reporting "no book exists", "not held" or "no digital copy", work out whether each tool searches cataloguer metadata or OCR full text. Then query each tool in its own terms, check several holders and record what each check covered.

This recipe covers the cross-platform discovery of a book. Some steps overlap with sibling recipes, so use them for those steps:

- Ancestry catalogue-versus-content searches and carrying a locator off Ancestry: [Ancestry search recovery §3 and §12](ancestry-record-search-recovery.md)
- Opening and citing FamilySearch digital books: [FamilySearch workflows §2](familysearch-practical-record-workflows.md)
- MyHeritage name-index versus full-text routes: [MyHeritage record search §10](myheritage-historical-record-search.md)
- Hebrew-language book platforms: [HebrewBooks recovery](hebrewbooks-search-recovery.md), including [bound parts and per-part dates](hebrewbooks-search-recovery.md#bound-parts-and-date-evidence)
- Deciding whether a mention identifies your person: [evidence/proof judgment](evidence-proof-judgment.md)

## Contents

- 1\. Classify the target, then classify each tool
- 2\. Query catalogues the way a cataloguer would describe the item
- 3\. Browse the classification range from a relevant hit
- 4\. Search the full text inside candidate books
- 5\. Carry the confirmed title across holders
- 6\. Open the copy and cite the real host
- 7\. Search photographs and other non-text items through their descriptions
- 8\. Treat snippets, incidental mentions and transcriptions as leads
- 9\. Close with a book-discovery register

## 1. Classify the target, then classify each tool

**Decide whether the target is published or archival before choosing a catalogue.** A presenter from Library and Archives Canada called this the first decision point, because LAC is both a library and an archive and, when she spoke, used a separate catalogue for each [S4]. Those catalogues have since been replaced: Aurora searches LAC's published holdings, and Collection Search covers both archival and published records. Use the institution's current tools, but make this decision first.

**Treat a catalogue entry as holding information only.** The same presenter warned that:

- the library catalogue can show that a newspaper title is held, but it cannot find an individual obituary;
- archival descriptions do not index every file or name [S4].

**Label every tool you plan to use with its search type:**

- **Catalogue search** (WorldCat, a library OPAC) matches only the terms cataloguers assigned. WorldCat does not search a book's contents [S2], [S12]. Some records include a table of contents or a summary, and those are searched too.
- **OCR full-text search** looks for words inside scanned pages, including names absent from the catalogue record. Run a quoted name and spelling variants in Google Books and in full-text collections such as MyHeritage’s Compilation of Published Sources or HathiTrust [S6], [S12], [S15]. Google Books can return a snippet without showing all the matching pages. Record the volume and edition, then obtain the page in an accessible copy.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The HathiTrust discovery search sends the selected surname, town or county to HathiTrust. Use historical localities and surnames of deceased people. Answer the [privacy gate](../SKILL.md#privacy-gate) before submitting data about anyone who may be living.

**Run separate HathiTrust catalogue and full-text searches for a family or place.** According to the supplied transcript excerpt, the presenter suggests trying the historical surname, town or county on its own [S366† @2026-12-12]. Use **Catalog** to find works about the family or locality, and **Full-text** to look for mentions inside books [S367 @2026-12-12]. Full-text results can also match catalogue metadata [S367 @2026-12-12]. Check the page before recording a mention.

**Know which search each tool runs before you count a zero as a negative:**

- FamilySearch Books searches the full text of its books as well as their descriptions [S26].
- Internet Archive searches metadata (title, creator, description, subjects) by default. To search the OCR text of books, choose **Text Contents** in the search drop-down or tab (its help pages call the option "Search text contents"), or open `https://archive.org/search?query=TERM&sin=TXT`. A default search can miss a book whose pages contain the term [S27], [S28].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Danish library search sends the user's query, including any name or identifying locality, to Danskernes Historie Online or its library catalogue. Use public book details, historical place names and names of deceased people. Answer the [privacy gate](../SKILL.md#privacy-gate) before submitting data about anyone who may be living.

**Search Danskernes Historie Online for Danish genealogies, biographies, local histories and reference works.** CompGen points to the collection [S264 @2026-12-11]. Use **Fritekst** to find a historical name or place within digitised works [S266 @2026-12-11]. Use **Søg i kataloget** for title, author or publisher. The catalogue also includes physical holdings. Check the item for an online copy and log the full-text and catalogue searches separately [S265 @2026-12-11].

**Test any other tool whose search type you haven't established.** Search a distinctive phrase that you know appears only in the body text of a book the tool holds, such as a name from a page you have already read.

- One hit proves the tool searches page text.
- One miss proves nothing: OCR misreadings can keep a book out of the results for a word it contains. Test two more distinct phrases from different pages.
- If all three miss, read the platform's documentation. Until a hit or the documentation settles it, record the search type as unknown, keep running full-text surname searches there, and log each failed query as a miss for that tool and query only.

On any full-text tool, including HathiTrust, a zero result can come from an OCR misreading. Record the test result.

**Don't compare hit counts across tools.** Tools count different units: Google Books counts books, HathiTrust's full-text search lists individual volumes, and the presenter describes MyHeritage's count as word occurrences. They also search different fields and collections. A catalogue count reflects only how cataloguers described whole items [S12], [S6].

## 2. Query catalogues the way a cataloguer would describe the item

**Don't type the ancestor's name into a catalogue and stop.** A catalogue is arranged by subject categories and is not a word-for-word transcription. Searching by name and finding nothing is the failure this recipe exists to prevent [S2].

**Write the queries as subject descriptions.** For a Joseph City settler, try Arizona history, early settlement and the town or religious community [S2]. A catalogue record can describe the community while omitting the settler. Search that person's name inside the books the subject search identifies.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The EOD catalogue search sends public subject or title terms to EOD Search or the holding library's catalogue. Keep personal names and private research details out of the query.

**Search the eBooks on Demand (EOD) shared catalogue for genealogical works.** Try `Genealogie`, `Familienforschung` and `Ahnenforschung` separately [S388 @2026-12-12]. Open any link to an existing digital copy and check the edition before treating the work as order-only [S389 @2026-12-12]. If you have a holding but no readable scan, check the holding library's own catalogue for the edition.

**Check the references in a locality's Wikipedia article for published histories.** Open the footnote for the event or period and follow any book link. Carry a title, volume or page reference into the catalogue search when the link is missing or broken. The *Timeline of Pittsburgh* references link to Bausman's *History of Beaver County, Pennsylvania* in Google Books [S346 @2026-12-11], [S347 @2026-12-11]. According to the supplied transcript excerpt, the presenter suggests looking for histories in locality-article footnotes [S345† @2026-12-11]. Cite the edition you open.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The locality-history search sends the selected public place name and subject terms to the Digital Public Library of America. Use historical localities and leave personal names and private research details out of the query.

**Search the Digital Public Library of America for local histories.** Use its public search [S350 @2026-12-11]. According to the supplied transcript excerpt, the presenter suggests pairing the place name with `history` [S345† @2026-12-11]. Log the query as a metadata search and follow promising hits to their host copies as in [section 6](#6-open-the-copy-and-cite-the-real-host).

**Reconstruct a short book citation before choosing an edition.** Read the citing work's bibliography and compare its other short references. Search distinctive title words with the known author, imprint year, publisher or place of publication. Retry with a shorter title and the author's name when an ISBN search fails. Compare the candidate's subtitle, imprint and edition with what the citation actually supplies [S132].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The bibliography verification search sends public titles and credited author names to the library catalogues queried. Leave private research details out and answer the [privacy gate](../SKILL.md#privacy-gate) before submitting data about anyone who may be living.

**Verify each AI-supplied book against a catalogue record or the edition's title page.** Match the title and author even if the citation looks complete [S415]. Take any call number from the matching edition's record at the library that holds the copy [S416]. Search for a suspected omission by title and check the claimed author's catalogue entries separately. Estes reports that an AI-generated list omitted one of her books, then credited it to someone else when asked about the title [S414]. Leave unresolved titles and author credits open.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The VD bibliography search sends public author, title or imprint terms to the VD catalogues. Use published bibliographic details and keep private research details out of the query.

**Choose the VD bibliography by imprint year.** Search VD 16 for 1501–1600 [S333 @2026-12-11], VD 17 for 1601–1700 [S334 @2026-12-11] and VD 18 for 1701–1800 [S335 @2026-12-11]. Include works printed in the historical German-speaking area in other languages as well as German-language printing. CompGen suggests looking for regional publications by practising physicians when researching medical history [S332 @2026-12-11]. Search with the known author, title or imprint terms. Record the VD identifier and follow any scan link. Check whether it opens selected pages or the full book [S334 @2026-12-11].

**For an early Finnish-language proclamation, check Pipping's bibliography.** Use the scans listed under *Luettelo suomeksi präntätyistä kirjoista* in Doria record `10024/102043` [S280 @2026-12-11]. In a search-result excerpt, Kyläkoski cites Pipping for a proclamation about the Congress of Vienna [S279† @2026-12-11]. Match the full title and the place and date stated in the proclamation. Record the printing place and year in separate imprint fields.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Czech author search sends the selected writer's name to Národní digitální knihovna. Use names of deceased writers and answer the [privacy gate](../SKILL.md#privacy-gate) before submitting data about anyone who may be living.

**Find works by a named writer in Národní digitální knihovna.** Follow the query pattern in the Předcůvky link [S269 @2026-12-11]. Enter the full name in given-name-first order in **Hledat**, then select the matching `Surname, Given name` heading under **Autor**. If the heading does not appear, use **Pokročilé hledání → Autor** and enter `Surname, Given name` [S270 @2026-12-11]. Keep hits from the unfiltered search as possible mentions until you check the author credit.

**Search older imprints when an advertised title promises the latest methods.** Search the distinctive subtitle without limiting the imprint to the year of the advertisement. Kyläkoski gives *Afhandling om ridkonsten efter de nyaste och bästa grundsatser* from an 1801 *Åbo Tidning* advertisement [S244]. Compare the 1752 and 1783 printings listed under the fuller title *Nya Newcastle* [S245]. Use the recovered main title to search the credited author's bibliography. The Bibliothèque mondiale du cheval lists the Swedish and French titles under Claude Bourgelat [S246], and Backman identifies *Le Nouveau Newcastle* as the work translated into Swedish in 1752 [S247]. Keep the advertised printing open until you have evidence that identifies it.

**Use a contemporary bookseller's list to recover the titles offered in a place and their asking prices.** For Finnish-language books offered in Helsinki, start with Kyläkoski's lead to A. K. Öhman's advertisement in *Suometar* of 6 July 1849 [S312]. Record the seller, place, issue date, title as advertised and price with its currency. Compare each title with the catalogue before assigning an edition. A separate list signed by A. R. Hymanni, at the end of *Kristopher Kolumbuksen elämän vaiheet*, gives individual prices in kopecks [S313]. Keep each quoted price tied to its seller and list.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Finnish book and notice searches send public title, author or imprint terms to Fennica, newspaper archives or the book catalogues searched. Keep personal names from the user's research and other private details out of the queries.

**For a Finnish novel advertised in instalments, check for an earlier complete edition.** Search Fennica under title variants. Look separately for contemporary press reports that the work was already in circulation. Record the advertisement date, the date of any report of circulation and the complete edition's imprint separately [S140]. For Dumas's novel, compare Gummerus's 1889 *Kolme muskettisoturia* [S398] with the *Kolmikko Muskettisoturia* listed as parts 1–58 at lot 100 in a 1901 auction catalogue [S399].

**Read the Finnish edition's Fennica notes for how the book was issued.** Check any publication-history note in MARC field 500 [S400 @2026-12-12]. Look for *ilmestyi arkittain* (issued in sheets) or *myytiin vihkottain* (sold in fascicles) [S140 @2026-12-12]. Record issuance and sale separately. Use the wording to decide whether to look for separate parts or a collected copy.

**Check for a standalone edition when a Finnish newspaper serial opens with its own printer credit.** According to Kyläkoski's post excerpt, that credit appears at the start of *Sinisaaren kalliot* [S541† @2026-12-12]. Search the serial's title in Fennica for a separate book record [S542 @2026-12-12] and in Digi for contemporary publication or sale notices [S543 @2026-12-12]. Cite the printer credit to the instalment. Leave separate issuance unresolved until a copy, catalogue record or notice establishes it.

**Search both Finnish titles when tracing Eugène Sue's *Le Juif errant*.** In Kyläkoski's post, Leinonen calls it *Jerusalemin suutari* and gives *Vaeltava juutalainen* as the later title [S440]. Look for the full early title *Kuljeksiva juutalainen eli Jerusalemin suutari*, listed as fascicles in lot 824 of the 1900 auction catalogue [S442]. Use *Vaeltava juutalainen* to find the later editions. Record the translator or adapter and imprint for each edition under its own title [S441].

**Search for a chapter in a parallel-language edition under both its own title and its volume title.** In Kyläkoski's bibliography, Alpo Silander's *Aikakautinen kirjallisuus* is in *Suomi. Maa. Kansa. Valtakunta*, volume 3 (1925), pp. 445–454 [S465]. For the Swedish counterpart, look for *Tidningar och tidskrifter* in *Finland. Land, folk, rike*, volume 3 (1925), pp. 446–454 [S465], [S466]. Carry the page range from the language edition you are retrieving.

**Check the Swedish original for Ignatius's wording in the 1876 Helsinki exhibition survey.** Kyläkoski points to the language editions [S503 @2026-12-12]. Open *Storfurstendömet Finland* in Doria under `URN:NBN:fi-fd2010-00001985` [S504 @2026-12-12]. If you cite the Finnish [S505 @2026-12-12], German [S506 @2026-12-12] or Russian [S507 @2026-12-12] text, give the language, title and page of that edition.

**Search sale notices under the preceding work's title when the sequel has no separate catalogue hit.** Read the neighbouring listings for the sequel. Take Kyläkoski's lead from *Montekriston kreivi* to *Maailman herra* [S140]. In the auction catalogue, check lots 433 and 439 on p. 14 for the separate listings and credits to Dumas and `Mütselburg` [S401]. Carry the sequel's own title and credit into the edition search.

**When a footnote's title and year disagree, search them separately.** Look up the exact title and the same author's works from the cited year. Compare the citing bibliography, title pages and date ranges. If the cited pages land in front matter, use the event date to find the relevant chapter in each plausible volume. Keep the citation unresolved if no passage matches [S138]. The footnote Kyläkoski transcribes gives 1951 for Castrén's *Nuori Arwidsson ja hänen ympäristönsä* [S138], whose Helka record gives 1944 [S139].

**Check contemporary trade bibliographies when the accessible periodical copy omits the editor.** Search the journal title and volume years in digitized book-trade listings [S170]. For the St. Petersburg society's *Mittheilungen der Kaiserl. freien ökonomischen Gesellschaft*, look in *Bibliotheca mechanicotechnologica et oeconomica* for the listing of the 1861 and 1862 volumes, which credits Dr. J. Johnson as editor [S171]. Record the credit with the years named in the listing and compare it with the corresponding volumes when available.

**If the catalogue cannot identify an original from a translated title, search for an intermediary edition.** Search both halves of the title in the likely intermediary language, including any subtitle. Search under the credited writer, translator or editor to find candidates. Check original-title links, title-page credits and prefaces before matching editions [S140], [S141]. If the source garbles the original author's name, search for the translator and subject together, then use the resulting edition's credits to identify the original author [S157], [S158]. Keep the original, translation and adaptation as separate candidates until their credits or texts establish the relationship.

**For a possible German original of a Finnish instalment novel, check Kosch and Nagl's *Der Kolportage-Roman*.** Kyläkoski points to the bibliography [S140]. Start with the title bibliography on pp. 77–254 and its supplement on pp. 255–259 [S402]. If you find entries under the credited name but no matching work, leave the original title and language open [S140].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The translation-source search sends the published intermediary title to a web search engine. Leave private research details out of the query.

**Search the recovered intermediary title for scholarship on the original work.** For the Finnish *Yön herra*, Kyläkoski points to the Swedish *Nattens herre eller Paris nyaste mysterier* [S140]. Waahlberg links the Swedish title to Scholl's *Les Nouveaux Mystères de Paris* [S403]. The Swedish trade bibliography lists a German title alongside the same Swedish work [S404]. Compare the texts before assigning an original to the Finnish translation.

**Check a translated title without the bookseller's author credit.** Kyläkoski transcribes Öhman's listing as “Almqwistin Naapurit Merensaaristossa” [S312]. In Vasenius's bibliography, the Finnish title points to Otto von Feilitzen [S314]. Use that author and the Swedish title *Grannarne i skärgården* to identify the source work [S315]. Keep the advertisement's wording with its citation and use the corroborated attribution for the book.

**Check the contents of the credited author's collections when the translation gives no original title.** For *Vaimo*, Kyläkoski points to a Washington Irving credit and cites the 15 and 22 November 1867 issues of *Ilmarinen* [S307]. Compare both installments with “The Wife” on p. 68 of Krapp's edition of Irving's *The Sketch Book* [S308]. For the story's publication date, use the first American installment, which Krapp's introduction dates to 1819 [S308].

**Use P. William Filby's *A Bibliography of American County Histories* as another title finder.** The Family History Library's Ohio research outline recommends the 1985 bibliography for local histories [S54]. Carry a discovered title, author and edition into current catalogues, and also search regional titles covering the locality rather than limiting the query to a single-county title [S58].

**For a Finnish library's history, open the bibliography appended to Milla Järvelä's 2017 thesis.** Kyläkoski points to *Valikoimabibliografia Suomen kirjastojen historiasta 1785–2016* [S316]. Start with the title index (*Nimekehakemisto*) or the sections by publication year. Use the list for monographs, including library histories and doctoral dissertations. Follow up separately for articles, serials and other theses, which Järvelä excludes [S317].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Finnish artist search sends the deceased artist's published name or surname to the Finnish National Gallery bibliography, Finna and Helmet. Keep private family details out of the queries.

**Check the artist lookup in Suomalaisen kuvataiteen bibliografia.** Use the bibliography for literature about Finnish art life before 1970 [S533 @2026-12-12]. Include works published after 1970 [S534 @2026-12-12]. According to Kyläkoski, a web result headed by the artist's name should be checked against the bibliography's own artist lookup [S532† @2026-12-12]. Use **Taiteilijat** (Artists) [S534 @2026-12-12]. If the artist has no entry there, treat references on the web-found page as possible incidental coverage.

**Search Finna and Helmet by the artist's surname as a keyword.** According to Kyläkoski, these searches are worth running when the bibliography misses or turns up only older writing [S532† @2026-12-12]. Use the general keyword field so the query can match a subject as well as a credited author [S535 @2026-12-12], [S536 @2026-12-12]. Check promising records for the article title and containing volume. Log each catalogue search separately.

The art bibliography lists an 1899 article on Bilang [S534 @2026-12-12]. Välimäki's early modern biography list also gives Sven Hirn's 2002 article on Bilang in *Historiska och litteraturhistoriska studier*, pp. 133–162 [S537 @2026-12-12].

**For publications on the Finnish War of 1808–1809, open the Rutakko bibliography.** Kyläkoski points to the June 2008 *Totta ja tarinaa Suomen sodasta 1808-1809* [S511 @2026-12-12]. Use the PDF to find titles by battle, unit or locality and record the author and publication year of each lead. Check each work's genre before using it as historical evidence. The list includes novels alongside diaries and military studies [S512 @2026-12-12].

**For a seventeenth- or eighteenth-century Finnish town or parish description, start with Robert Boldt's bibliography.** Kyläkoski points to *Ortbeskrifningen i Finland på 16- och 1700-talen* [S508 @2026-12-12]. Use the browser's Find on the Internet Archive OCR to locate the heading under the historical place name. For Loviisa, look for `Lovisa` and `Petrejus`. Boldt lists *Bref om Staden Lovisa* in *Svenska Mercurius*, December 1758, pp. 279–290 [S509 @2026-12-12]. Record the article title, issue month and printed pages as the retrieval lead.

**Check contemporary publication notices when a locality bibliography leaves the collected printing unresolved.** Kyläkoski transcribes a notice on Pernaja and Laihia from *Götheborgska Magasinet*, no. 48 (26 November 1759), and suggests *Samling af äldre och nyare rön uti land-hushållningen* for the notice's shortened title [S508]. Use Hebbe's entry 563 for the Stockholm 1758–1759 collection and entries 470 and 489 for the two descriptions in its 1759 printing [S510]. Keep the notice date and the collection's imprint separate.

**Follow the review and the collected printing back to the academy articles.** For Kyläkoski's Laihia lead [S508], follow the January 1759 *Svenska Mercurius* review (pp. 55–62) to Ephraim Otto Runeberg's description in *Kongl. Vetenskaps Akademiens Handlingar*, vol. 19 (1758), pp. 108–162 [S509], [S510]. For Pernaja, Hebbe gives Jacob Faggot's article in *Handlingar*, vol. 11 (1750), pp. 257–268, and the 1759 collection's printing on pp. 362–377. The collected Runeberg text follows on pp. 377–446 [S510]. Count a statement repeated from an article by its review or reprint once.

**Look up the surname in Munsell's *Index to American Genealogies* for early published U.S. research.** Use the 1900 fifth edition and search the *Supplement, 1900 to 1908* separately. The Genealogical Publishing Company reprint issued in Baltimore in 1979 contains both [S113], [S114]. Carry each cited book or article into the catalogue search. Search later publications separately. According to the chapter transcript, Jacobus describes the index as useful for the earlier literature [S112†].

**Browse The Family History Guide's Surname eBooks for digitized family histories.** Bob Taylor suggests the alphabetical index [S203 @2026-12-11]. Choose the surname's initial in **Book Index** and open the matching links at their hosts. The list includes family histories from America and the British Isles [S204 @2026-12-11]. Check the book's branch and locality before recording a match. Log an absent surname as a miss in this list and continue to other catalogues.

**Browse Cyndi's List for family-book leads under the surname's initial.** Estes suggests starting with the letter in **Surnames, Family Associations & Family Newsletters** [S467 @2026-12-12], [S468 @2026-12-12]. Open **Surname Specific Sites & Resources** and use the browser's Find on the open page. The directory mixes book records with family websites [S469 @2026-12-12]. Follow book links to their hosts and record the edition and access there.

**Use Crisp's bibliography to find his editions of parish registers and other genealogical works.** In Frederick Arthur Crisp's 1897 *List of Parish Registers and Other Genealogical Works*, browse by county and check the date span for the specific event type. Copy the listed work's title into a catalogue search and open that work for the entries [S200]. According to the transcript excerpt, the presenter points to the bibliography [S197†].

**Search the catalogue of each library that serves the county, not only WorldCat and the FamilySearch Catalog.** WorldCat shows a library's copy only when the library is an OCLC member, has chosen to represent its collection in WorldCat and keeps the subscription that makes its holdings visible [S48 @2026-11-16]. The FamilySearch Catalog describes material that FamilySearch has collected [S49 @2026-11-16]. A book held only by a local library can be missing from both. Find the online catalogue of the public library or libraries serving the county and run the subject queries there too. The Just Genealogy video on county research makes this a step of its own for that reason (known here only from transcript excerpts; the video itself was not read) [S46† @2026-11-16]. Log each of these catalogues as a separate catalogue-search tool in the register.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The church-record book search sends the selected locality, public congregation name and record-type terms to the county-serving library's catalogue. Use public catalogue terms and leave individuals' names and identifying research details out of the query.

**Search the county-serving library's catalogue for published church records when county record books omit them.** Pair the historical county name with `church records` and repeat with the town or congregation name if known [S305]. According to the Just Genealogy transcript excerpt, look for baptisms and marriages and check for burial and membership lists [S46†]. Inspect the volume's contents for the congregations and years covered by each record type before counting a miss [S306].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The neighboring-county search sends public county names and book subject terms to the catalogues queried. Keep family names and private research details out.

**Search the period's neighboring counties for published histories.** After searching the documented counties of residence, use the Newberry's *Atlas of Historical County Boundaries* to identify neighbors as of the period you are researching. If the event falls between boundary changes, select the latest change before it [S488 @2026-12-12]. Repeat the locality subject search under those county names, including neighbors across a state line. Estes reports widening her county-book search to historical neighbors [S485 @2026-12-12]. Record the date used to choose the boundaries.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Jewish community book search sends public historical town names and published titles to JewishGen, the Center for Jewish History or the Leo Baeck Institute. Leave personal names and private research details out.

**Open the JewishGen town result for book leads.** According to the transcript excerpt, Arden suggests following the icon next to the town and checking the resulting page for books [S494† @2026-12-12]. In **Town Finder**, select the icon for the matching community [S495 @2026-12-12]. Check the locality page's Yizkor Book links and the bibliographic resources under **Connect & Share** [S496 @2026-12-12]. Copy the title and edition details from the book entry.

**Search the Center for Jewish History catalogue under both town names.** From the JewishGen Locality Page's **Geography & Context** tab, take the documented Yiddish name and the form in the country's current language [S496 @2026-12-12]. According to the transcript excerpt, Arden suggests carrying the town into the Center's catalogue and trying both forms [S494† @2026-12-12]. Run separate keyword searches at `search.cjh.org` [S497 @2026-12-12]. The Center's Galicia guide warns that place-name cross-references across languages are inconsistent [S498 @2026-12-12]. Record which query returned each title.

**Search the Leo Baeck Institute catalogue by the town named on a wimpel.** According to the supplied panel transcript excerpt, a local history supplied a lead to a child's photograph [S546† @2026-12-12]. Use the full **LBI Catalog** so print books stay in scope [S547 @2026-12-12]. In the retrieved book, check the index, family entries and photo captions for the child or family named on the binder. Record the page and the book's stated identification. Attribute a person's recognition to that person and give facial resemblance no weight for identity.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Swedish unit-publication search sends the public name of the military unit or a published title to Libris. Leave names from the user's research out.

**Search Libris for a published Swedish unit history by the unit's name.** Kyläkoski suggests Armémuseum's library as a lead [S489 @2026-12-12]. Check the book's Libris holdings for Armémuseum (`Am`) [S492 @2026-12-12] and Krigsarkivets bibliotek (`Kra`) [S493 @2026-12-12]. Use the holding library's call number and check the volume's period before planning a visit. For muster rolls and service files, use [Swedish military record routing](swedish-military-record-routing.md).

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Tula catalogue search sends public subject or title terms to the Tula Regional Library and Information Complex. Use historical topics and published titles and leave personal names from the user's research out of the query.

**Search the Tula Regional Scientific Library catalogue for published clergy and Jewish local histories.** According to the supplied post excerpt, the author suggests the catalogue for both topics [S417† @2026-12-12]. In the RBIC catalogue, select **Областная научная библиотека** under **Местонахождение** and **Книги** under **Вид ресурса** to check that library's books [S418 @2026-12-12]. For Tula Governorate clergy, try *Синодики Тульской губернии* and the historical uezd name [S419 @2026-12-12]. For Jewish families in the city, try *Евреи Тулы в XIX–XX веках: архивы и воспоминания* [S420 @2026-12-12]. Confirm the holding on the individual record and check the volume's coverage before counting a miss.

**Browse Runivers for editions on Russian history.** According to the supplied post excerpt, the author points to the Runivers library as a place to find published editions [S432† @2026-12-12]. In **Библиотека → Алфавитный каталог**, choose **По названию** or **По автору** and the corresponding initial [S433 @2026-12-12]. For a historical description of a region without a known title, browse **Путешествия и описания земель** [S434 @2026-12-12]. Treat catalogue hits as edition leads and open the volume before recording a page citation.

**Browse the Altai Electronic Library by topic for books and by title and year for periodicals.** According to the supplied post excerpt, the author points to the library for regional books, newspapers and magazines [S432† @2026-12-12]. Browse **Тематические коллекции** for regional publications and **Периодические издания** for newspapers and journals [S435 @2026-12-12]. For *Алтайская правда*, start from its title listing and follow the link for the year you need [S436 @2026-12-12]. Check individual issue numbers before recording a year as covered. The 1942 list, for example, skips issue 21 [S449 @2026-12-12].

**Check the local museum's publications list as a separate route to a county history.** For Cassia County, Idaho, look under **Books** on the Cassia County Historical Society & Museum site for *The Foundation Years* [S303 @2026-12-11]. Match that short listing to Kathleen Hedberg's *Cassia County, Idaho: The Foundation Years*, published by the Cassia County Commissioners in 2005 [S304 @2026-12-11]. Use the book's bibliography, which Diana Elder notes in her account of browsing the museum's books, to find sources for the period covered by the family stories or photographs [S302 @2026-12-11].

**For a Baden-Württemberg locality, look for an *Ortsfamilienbuch* at the Grundbuchzentralarchiv Kornwestheim.** CompGen points to the library collection [S248 @2026-12-11]. Use the Kornwestheim **OPAC** listed under **Dienstbibliotheken** for the book search [S250 @2026-12-11]. Search by municipality and try both *Ortsfamilienbuch* and *Ortssippenbuch*. Keep any search of the land-register finding aid separate. If the catalogue is unavailable or inconclusive, browse the reading-room shelves alphabetically by locality. Record the title and call number of any match and log the print copy as on-site only [S249 @2026-12-11].

**Check GenWiki for a printed *Ortsfamilienbuch* alongside the online database.** CompGen points to GenWiki for Hans W. Henkel's printed volumes [S258 @2026-12-11]. Open **Genealogische Bibliografie** on the locality page or its parent municipality's page. Mücke lists separate print and online leads for Henkel's *Ortsfamilienbuch Nieder-Ohmen* [S259 @2026-12-11]. Match the title, author and format in the GENDI-Shop catalogue, where the Nieder-Ohmen hardcover is item `BHH-08` [S260 @2026-12-11]. Carry the confirmed title into the library search.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The local family book searches send the selected locality and any title or surname entered to CompGen's sites or the library and society catalogues queried. Use public book details, historical localities and surnames of deceased people. Answer the [privacy gate](../SKILL.md#privacy-gate) before submitting data about anyone who may be living.

**Browse GenWiki's *Ortsfamilienbuch* category by locality.** Use it to identify print and online titles, then use CompGen's separate **Online-Ortsfamilienbücher** project to open a matching online book and check its surname list [S282 @2026-12-11], [S283 @2026-12-11]. Log the GenWiki title lookup and the search inside the online book separately. CompGen cautions that recent print and privately issued titles may be missing from the category [S281 @2026-12-11]. For those titles, continue with regional library and family-history society catalogues.

**Check the GenWiki name and place registers before retrieving a printed local family book.** Look for the historical surname and locality in the registers on the book's page. Use the hits to choose a volume and read the family entry in that edition [S282 @2026-12-11], [S284 @2026-12-11]. CompGen points to both registers for Daberstiel's *Geschichte von Röhrsdorf bei Dohna* [S281 @2026-12-11]. Match the print title for Röhrsdorf, Borthen and Burgstädtel using ISBN `9783864245916` in the SLUB Dresden catalogue [S285 @2026-12-11].

**For the town or Kirchspiel of Lüdenscheid, open the city archive's surname volumes.** CompGen points to Thomas Hostert's *Lüdenscheider Familienbuch* [S527 @2026-12-12]. Under **Downloads und Links zu dieser Seite**, choose the matching surname range and download its PDF from the 53-volume list [S528 @2026-12-12]. Log this lookup separately from the CompGen search. Before interpreting a miss, check the congregation and register years in the introduction to volume 1, pp. 1–2. Hostert includes entries from the Protestant death registers after 1874 selectively [S529 @2026-12-12].

**For a Saarlouis-area *Ortsfamilienbuch*, browse the VfH's *Einwohnerbücher* catalogue.** CompGen points to the society's print and CD listings [S428 @2026-12-12]. Use the browser's Find on the open list for the historical locality, including under **Vergriffene Ausgaben** [S429 @2026-12-12]. Open the item and follow any reissue link before stopping at a sold-out print listing. The 1741–1789 Saarlouis print entry leads to a CD reissue covering 1680–1815 [S430 @2026-12-12], [S431 @2026-12-12]. Record the reissue's own date range, format and listed availability.

**For a Nahe-area family book, check the regional publications list as well as CompGen's online books.** According to the supplied post excerpt, CompGen points to family books for Windesheim, Winzenheim, Hüffelsheim, Mandel and Waldböckelheim [S437† @2026-12-12]. On the WGfF Nahe-Rhein-Hunsrück publications page, check **Sonstiges** for Windesheim and Winzenheim and for the Hüffelsheim and Mandel compilations listed as *Einwohner der Bürgermeisterei* [S438 @2026-12-12]. For Waldböckelheim, use the Pfalzbibliothek listing for Karbach's Catholic parish family book, 1677–1869, call number `1b 7571` [S439 @2026-12-12]. Carry the title into the holdings search and match the parish or municipality and years before choosing a copy.

**Retry a Finna title or author search with the book material-type filter cleared.** Inspect results under other types, including archival material, and compare the holding institution and imprint. A museum copy of a printed work can be excluded by the book filter [S135 @2026-11-22]. Remove the individual filter and log both searches [S136 @2026-11-22].

**Test a narrow subject search against titles already known to fit.** When using Melinda to find Finnish biographies, query a known title or author without the *henkilöhistoria* subject heading and century limits. Read the returned subject terms. If a known title disappears under either restriction, rerun the discovery search with that restriction cleared and assess the time period from the item itself [S137], [S136].

**Check *Suomen historiallinen bibliografia* for Finnish biographical publications issued from 1951 through 1990.** Kyläkoski points to the bibliography in her account of Mari Välimäki's survey [S137]. Choose the bibliography volume by publication year. For early modern lives, check the 1951–1990 entries in Välimäki's companion list of books and articles [S405]. Use the years of the person's life to assess the work's relevance and the publication year to locate the bibliography entry.

For the 1951–1960 volume, open Doria record `10024/162493` and follow the linked scan [S406 @2026-12-12].

**Identify the individual study in *Historiallisia tutkimus-kokeita* before looking for a copy.** Kyläkoski found the series through the 1880 *Finsk bok-katalog* [S421]. Use entry 134 on pp. 13–14 of *Suomen historiallinen bibliografia 1544–1900* to resolve the lead to an individual title, author and imprint year. Check the full 1876–1883 run, including the final part listed as `[21]` [S422].

Search the National Library of Finland for the selected part by its own title and author. Check whether the catalogue describes the part itself or a volume that contains it. Confirm the copy and reading-room access before planning a visit [S423 @2026-12-12].

**Keep publication status open when a notice only announces a plan, a manuscript submission or an intended sale.** Record the exact stage that the notice describes and search later notices for evidence of issue [S153], [S155]. Check whether a catalogue date was projected [S154]. If you have an ISBN, compare dated publisher, catalogue and bookseller records for that identifier and log each separately [S159]. Search under the author as well as the proposed title. Confirm the edition from an issued copy or a verified holding for that edition.

**Date translation work from correspondence and publication from the edition.** Distinguish a proposal from work already underway. For Topelius's *Luonnon-kirja*, Kyläkoski points to the Bäckvall–Topelius letters [S357]. Use the sample Bäckvall sent with his letter of 19 March 1856 to establish that translation had begun by then [S358]. Record 1860 as the publication year of the first Finnish edition [S359].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The publisher-page lookup sends the public book-page and advance-listing URLs to the Internet Archive's Wayback Machine. Use public publisher addresses and omit private links and account tokens.

**Recover a publisher's book page from a dated release announcement.** According to the blog excerpt, Kyläkoski followed the publisher's social media announcement to an archived book page [S336† @2026-12-11]. If the live link is gone, look up the exact linked publisher URL in the Wayback Machine and inspect a capture near the announcement date [S337 @2026-12-11]. Look up the advance listing at its own URL. Compare the title and author credits across the two pages. Record the forecast publication date, the announcement date and each capture date as distinct observations.

**Search contemporary newspaper sale reports and summaries when catalogues turn up only a later printing of a historical autobiography.** Look for the published title in the press. Record the issue date separately from any reported imprint date, and use any stated place of publication, language and page count to look for the earlier printing [S267]. Keep the newspaper summary and the book you inspect as separate sources. Attribute details from the summary to its issue. Leave the printing unresolved if a notice mentions an edition without details that match it to a particular printing [S267], [S268].

**Record WorldCat's holding libraries for each title.** Enter a postal code or location and WorldCat lists the nearest libraries that hold the title [S2], [S6].

**Set WorldCat's location to the county before you read its holdings list.** WorldCat.org lists holding libraries within roughly 200 miles of the location it is given. It asks you to sign in with a free account to see more than the first results, and it does not display every type of library [S47 @2026-11-16]. Enter a place in the target county, not your own or the server's location, and record the location you used.

**Read WorldCat records critically:**

- Compare the full title, author, imprint, date and pagination before counting editions. Two WorldCat descriptions of the same 1964 book about Henry Martin Tanner used different title lengths [S6]. Keep both identifiers and their holdings, and use the title page to decide whether they describe the same edition.

**Expand a WorldCat result to check for a later printing.** Just Genealogy suggests this step, according to the transcript excerpt [S64† @2026-11-18]. Open **View All Formats & Editions** when offered and use the **Sign in** prompt to see the full list [S65 @2026-11-18]. A single search result can group records for different editions and formats [S66 @2026-11-18]. Compare the imprint and date, then check holdings for the printing you need.

**Read Library of Congress-style records critically:**

- Catalogue and finding-aid entries for manuscripts and archival groups describe whole groups of items, sometimes hundreds, not individual items [S3].
- Not all manuscript collections have finding aids. The presenter notes that much of the Library of Congress's manuscript material is still waiting to be catalogued [S3].
- A catalogue that finds nothing is not evidence that the library doesn't hold the material.

**Search a genealogy publisher's catalogue by county and state when a county bibliography has gaps.** The presenter reports a 2022 FamilySearch Catalog miss for the Highland County death book [S95† @2026-11-20], which the Library of Virginia lists as Woodrow Clay Hamilton's *Highland County, Virginia Death Records, 1853–1898*, F232 H8 H36 2010 [S97 @2026-11-20]. Recheck the title and county in the FamilySearch Catalog you can access. For Virginia, search Heritage Books' Virginia catalogue by county and record type [S96 @2026-11-20], then carry any discovered title into a holder's catalogue.

**For a printed atlas of first federal land patents, look for Arphax Publishing's *Family Maps* volume for the present-day county.** If the patent names a historical county, use the tract's location within today's boundaries to choose the volume [S187 @2026-12-11]. Search Heritage Books for `Family Maps of` with the county and state [S186 @2026-12-11]. According to the supplied transcript excerpt, the presenter suggests checking Heritage Books for the county volume [S185† @2026-12-11]. If the retailer has no listing, check Arphax's books-by-state catalogue before recording the title as unresolved [S188 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: contact --> An Antient Press title inquiry sends the user's reply address and any sender name to Heritage Books customer service, along with the old stock number and any public book details. Leave out personal research details and answer the [privacy gate](../SKILL.md#privacy-gate) before the user sends it.

**If an old Colonial Roots number yields no Antient Press title, browse the Antient Press Books collection at Heritage Books.** Use the county, record type and date range to narrow the listings [S209 @2026-12-11]. Record any matching title, ISBN and Heritage Books stock number in separate fields [S210 @2026-12-11]. If the title is still unresolved, have the user ask Heritage Books customer service to identify it from the old number and any known bibliographic details [S211 @2026-12-11]. According to the transcript excerpt, the presenter described a numbering change for reprints and said he had answered such queries [S205† @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The edition lookup sends the published title and imprint to the selected host or catalogue. Use public bibliographic terms and leave private research details out. Answer the [privacy gate](../SKILL.md#privacy-gate) before submitting the query.

**Browse WikiTree’s source pages for a title lead.** The Source Free-Space directory groups pages by place and subject, including Family Genealogies [S565 @2026-12-20]. The Massachusetts page links Charles Flagg’s *A Guide to Massachusetts Local History* (Salem, 1907) [S566 @2026-12-20]. Carry the title and imprint to the linked host or another catalogue and verify the edition there.

**Check the publisher’s catalogue issue separately from the book listing.** Heritage Books directs readers from **Catalog Requests** to its digital catalogues [S587 @2026-12-20]. The *Catalog - Mid-Atlantic* listing describes delivery of a link after checkout and displays an **Unavailable** label [S588 @2026-12-20]. Record any issue you can open and its date. Use the individual book listing for format and availability.

## 3. Browse the classification range from a relevant hit

**Use a relevant WorldCat record to start a new subject or author search.** In the item details, expand **Show More** under **Subjects** and click the heading that matches the place, topic and period [S100 @2026-11-21]. Run a separate **Author** search in **Advanced Search** for other works by the author [S101 @2026-11-21]. Log both queries. According to the episode transcript, Sunny Jane Morton demonstrates following a subject heading and suggests searching by author [S99† @2026-11-21].

**Search each series separately when Finna returns books from similarly named series.** Check the series name and part number in each item record before grouping the hits. Run a new query for each relevant series by its full name, using quotes around a multiword name [S252 @2026-12-11]. Treat *Penni-kirjasto Suomen kansalle* and *Pennikuvakirjasto* as separate series [S253 @2026-12-11], [S254 @2026-12-11]. Kyläkoski found more parts of *Pennikuvakirjasto* by searching its name after it surfaced in her search for the first series [S251 @2026-12-11]. Log the queries and their results separately.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The JYKDOK search sends the selected subject, title or series to the University of Jyväskylä. Use public topics and bibliographic details and leave private research details out of the query.

**Search JYKDOK for Finnish historical studies in JYX.** Kyläkoski points to theses and dissertations alongside older works [S368 @2026-12-12], including essay collections in *Jyväskylän Historiallinen Arkisto* [S371 @2026-12-12]. Search by subject or known title and follow the catalogue record to the JYX copy [S369 @2026-12-12]. To find other volumes of *Studia historica Jyväskyläensia*, open record `jykdok.2018815` and follow the **Sarja** (Series) link [S370 @2026-12-12]. Check the volume's access statement and open its file before recording the copy as readable [S370 @2026-12-12].

**Search across separate author entries when one heading yields only part of a writer's work.** Query the credited name and documented variants, open each relevant author entry, and compare dates, roles and attached titles before combining the results [S142], [S143]. Keep title searches separate when the entries cannot be reconciled.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The scholarly publication lookup sends the credited author's name or a public work title to the university's research portal. Opening a supplied public profile link sends its author's profile identifier to ORCID or Google Scholar. Keep private research details out and answer the [privacy gate](../SKILL.md#privacy-gate) before sending data about anyone who may be living.

**Search the university's publication register for a scholar's other works.** Kyläkoski suggests starting with the university's own records [S475 @2026-12-12]. Use the university credited on a known publication or supplied by the user. For the University of Helsinki, start in **Find Publications** [S476 @2026-12-12]. Check the author credit and publication status on each matching record. Keep a miss bounded to that register.

**Check a supplied ORCID or Google Scholar link for additional publications.** Kyläkoski suggests using these publication lists as another route [S475 @2026-12-12]. Read only public work entries [S477 @2026-12-12], [S478 @2026-12-12]. When the author may be living, follow the [Living people rule](../SKILL.md#living-people). If the user supplies no link, continue with the university's publication records.

**Browse CompGen's DigiBib by collection when looking for historical genealogical works.** According to the author-archive excerpt, Mosolf suggests exploring CompGen's Digitale Bibliothek [S277† @2026-12-11]. In the viewer, follow the documented **Sammlungen → Genealogie** route for genealogical compilations [S278 @2026-12-11]. Record the collection you browsed and open the relevant digitised work before reporting what it covers.

**Use WorldCat's public lists as another source of titles.** Once you have a relevant family history, use its historical surnames and localities as leads for list names in **Lists** search. Open promising lists and check each title against your scope [S107 @2026-11-21]. According to the episode transcript, Morton suggests looking for overlap in surnames and places and revisiting a relevant list for later additions [S99† @2026-11-21]. Record the list locator with the [book-discovery register](#9-close-with-a-book-discovery-register).

**Use one relevant catalogue hit to find its call-number range.** Then browse that whole range:

- In person, read the shelves item by item.
- Online, use the catalogue's subject or call-number browse.
- Check each volume's index or full text for the surname.

Use a relevant catalogue hit to identify a shelf range. At BYU, a Vermont history volume led to neighbouring books in the social sciences section, where an index pointed to a transcribed probate record [S10]. Note the range and indexes inspected, then verify the transcription against the probate file.

**Repeat the browse under every other plausible classification.** The presenters give several reasons:

- the same or similar material sits in two, three or more places in one library;
- different cataloguers can classify the same item differently;
- some material is uncatalogued [S1], [S9], [S3].

Record each range you browsed and the volumes you actually opened.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Salt Lake City print-holdings search sends public county and book subject terms or known titles to the FamilySearch Library catalogue. Keep family names and private research details out.

**Check the FamilySearch Library catalogue after a county-shelf miss.** Estes reports finding a book shelved elsewhere after reviewing the library's holdings [S485 @2026-12-12]. From **Search > Catalog**, use **Browse the Library Catalog** for the Salt Lake City holdings [S486 @2026-12-12]. Search by county keyword or subject [S487 @2026-12-12] and compare the call numbers with the ranges you browsed. Keep an item marked **Storage** on the retrieval list as a holding outside the browsed shelves [S487 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Frescati print search sends historical topics and public book titles to Stockholm University Library. Leave personal names and private research details out.

**Check Stockholm University Library's catalogue for books outside the history shelves.** Kyläkoski describes browsing older history books and using the catalogue for books shelved by year [S489 @2026-12-12]. At Frescati, read the shelf location in the print result [S490 @2026-12-12]. If it says **Årssvit**, use the year and number shown in **Hyllplacering** to locate the copy [S491 @2026-12-12]. Record the history shelves browsed and the catalogue queries separately.

**At the Allen County Public Library Genealogy Center, browse the 929.2 Family Histories shelves by surname.** Use the surname ranges on the library's floor plan [S444 @2026-12-12]. Include family-donated compilations alongside commercially published books, as Elder suggests [S443 @2026-12-12]. The center accepts print family histories for its collection [S445 @2026-12-12]. Record the shelf range and the volumes you actually opened.

## 4. Search the full text inside candidate books

**Map bound parts before recording a passage as absent.** For a HebrewBooks scan, use the
[bound-part and date check](hebrewbooks-search-recovery.md#bound-parts-and-date-evidence):
list each part's title-page viewer page, record the inspected spans and keep the printed
locator, viewer page, part and its dating evidence separately. An opening-page search
does not cover a later part; do not carry the outer title-page year into that part's citation
without evidence that it applies there.

**Within digitised county histories and compiled genealogies, run full-text searches for the surname.** Don't rely on the title, the table of contents or the printed index. The presenter found that many county-history indexes list only the main subject of each biographical sketch [S8].

**Check the book's own index after a full-text miss.** In an indexed Shenandoah Valley land or settlement volume, look under the documented surname variants and read every page the index points to [S523]. Log the index pass separately from the digital search, which can miss words in older digitised histories [S524].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The in-book given-name search sends the selected person's given name to Google Books. Use names of deceased people and answer the [privacy gate](../SKILL.md#privacy-gate) before submitting the name of anyone who may be living.

**Search a distinctive given name on its own in a county history.** For early Shenandoah Valley families, open John Walter Wayland's *A History of Shenandoah County, Virginia* (1927), Google Books volume `MyUSAAAAYAAJ` [S525 @2026-12-12]. Use **Search inside** where offered and leave the surname out of the query [S526 @2026-12-12]. Estes reports using a given-name-only pass in Wayland to find people with other surnames [S523 @2026-12-12]. Read those hits for possible family or neighborhood leads and test the connection in independent records.

**When no study matches the topic, place and period together, widen one part of the search at a time.** Kyläkoski suggests checking studies of related subjects for incidental treatment of the topic, even when their titles omit it. Read studies of the same topic set elsewhere for references to the target locality. In studies centred on other periods, check the introduction and review of earlier research for coverage of the target years [S344]. Record the place and dates the passage actually discusses.

**Read the opening chapter of a travel account for earlier trips by the same traveller.** According to Kyläkoski's post excerpt, Henry Lansdell's *Through Siberia* is a lead for his earlier visit to Finland [S544†]. In chapter I of the fifth edition (1883), use p. 2 for Lansdell's account of Åbo and Wiborg in 1874 and p. 3 for his account of the 1876 Gulf of Bothnia journey [S545]. Give each passage its own date and locator in the timeline.

**Look for people named inside someone else's sketch.** A county-history sketch named Effie Barnes as the daughter of John and Emma even though Barnes was absent from the table of contents. A separate surname hit appeared on a church membership list [S8]. Record the page and whether it names a relative or a church member, then follow the appropriate family or congregation records.

Based on the available excerpt, in the Wood County, Ohio, history, look for Samuel C. Dimick’s sketch. The quoted passage names Chester as his father, gives Chester’s birth as 6 July 1802, and describes Chester’s father Samuel as a native of Dorchester, Massachusetts. Match the volume to its title page and read the full sketch to resolve Chester’s birthplace. Verify both parent–child links and the elder Samuel’s origin separately. Use the reported aid to the Colonies as a lead to contemporary records and leave his role open. This guidance is based on the available excerpt. [S592]

**When the ancestor has no sketch, look for each child's.** A child's biography may name a parent who has no entry [S44]. Search the index and full text for each child and each daughter's husband. A sketch indexed under the husband's name can identify his wife's parents [S8]. Treat the relationship, origin and migration reported by a county history as leads until independently verified [S45]. Follow [section 8](#8-treat-snippets-incidental-mentions-and-transcriptions-as-leads).

**If the immigrant lacks a named sketch, extend the search to documented later descendants.** The Maine examples described in the Bangor Daily News include parents' and earlier generations' origins inside descendants' biographies [S53]. Extract the literal origin statement, whose ancestor it concerns and the relationship asserted. Use it to choose an origin search; a sketch does not guarantee an exact birth town [S57].

**For a late-nineteenth- or early-twentieth-century mug book, check its subscription and biography-selection process.** Frevert describes advance subscribers buying inclusion and sometimes portraits, and subjects editing their sketches [S52]. A missing biography does not establish absence from the locality or lack of status. Treat the published sketch as a contributed account and pursue its named people, places and events in other records [S56].

**Check how a reunion genealogy collected its entries before interpreting a missing branch.** Read the compiler's introduction or call for contributions to establish how families were included [S530], [S531]. If the volume relied on voluntary submissions, allow for branches that sent no material and leave their descent unresolved.

**Search a compiled-genealogy collection by surname keyword.** A search inside a book titled for another family turned up several familiar names and a possible collateral relative [S5]. Record the page and the proposed relationship separately, then look for each link in independent records.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Bookshelf sends the user's search terms, including any ancestor's name or locality in the query, to VitalSource during the user's American Ancestors partner session. Use public book details or historical terms and names of deceased people. Answer the [privacy gate](../SKILL.md#privacy-gate) before submitting any personal data.

**Search the GPC eBook Collection through the user's American Ancestors partner access.** Have the user open the Genealogical Publishing Company entry under **Partner Databases From Home** in their own session and choose **Continue without an account** in VitalSource Bookshelf [S191 @2026-12-11]. For a known book, search its title and check **Titles**. To find a mention in the collection, enter the historical term and check **Book Content** even if **Titles** is empty [S192 @2026-12-11]. Kenney points to this partner route and to both types of search [S189 @2026-12-11]. Log the two result sets separately.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The unfiltered full-text search sends the selected public search term to Internet Archive. Use historical terms and names of deceased people. Answer the [privacy gate](../SKILL.md#privacy-gate) before submitting data about anyone who may be living.

**Run the first Internet Archive full-text pass without a publication-language filter.** Search `Familienforschung` for genealogical literature or `Computergenealogie` for mentions of CompGen. Keep English- and Dutch-language hits in scope. Junkers reports finding works in other languages with German queries [S318 @2026-12-11]. The item's language field describes the primary language of the material [S322 @2026-12-11]. Read the matching passage before narrowing by publication language.

**Rerun the target term inside the Internet Archive book.** After opening a result from a compound query, enter the historical name or phrase on its own in **Search Inside** so the broader term's highlights do not determine what you inspect [S144 @2026-11-22]. Select the hit markers to reach the corresponding pages and record the printed pages you read [S145 @2026-11-22].

**Use the American Genealogical-Biographical Index to find a published mention of a deceased person.** Search the name, then follow the result's source reference to the printed work or newspaper column. Godfrey Memorial Library's index covers both [S146], [S147]. Record the index locator separately from the edition, issue and page read.

**Look for the alphabetical subscriber list in the first annual volume of *Den Swänska Mercurius*.** Use the National Library of Finland's *Den svenske mercurius* record in Finna (`fikka.1529443`) to identify volume 1 (1755/56) [S168 @2026-11-23]. Look for the list in the opening material of the volume beginning in July 1755 [S169 @2026-11-23]. Record the subscriber's name, title or office and any locality given. According to the blog excerpt, the author's transcriptions from the paper copy include entries with Finnish localities [S167† @2026-11-23].

**Search Google Books for the ancestor's name across all books, not only full-view ones.** For a common name, put the full name in quotation marks and add a place or occupation qualifier [S6]. Record every query string exactly as you ran it.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The magazine search or repeat search sends the user's query, including any ancestor's or relative's name and identifying terms, to Google Books. Use historical terms and names of deceased people. Answer the [privacy gate](../SKILL.md#privacy-gate) before submitting any living person's data.

**Search Google Books for periodical mentions of a deceased person.** Use **All content** in **Advanced Book Search**, then run a separate pass with **Magazines** selected [S225 @2026-12-11]. For a known journal, also search its title with **All content** and open the relevant volume. Google Books presents volumes of *The New England Historical and Genealogical Register* as books [S226 @2026-12-11]. According to the supplied post excerpt, Genealogy Tip of the Day suggests looking for names in magazines and journals as well as books [S224† @2026-12-11]. Record which issue or volume each hit covers.

**Rerun a Google Books name query after a gap of several years.** According to the supplied post excerpt, Genealogy Tip of the Day suggests repeating the search because the indexed material can change [S224† @2026-12-11]. Google accepts books from authors and publishers for search and preview [S227 @2026-12-11]. Repeat the logged query with the same filters and record the new search date beside the result. Bound each miss to its own search date.

**Run the same historical name-and-place query under both Books and All in Google Search.** For a deceased ancestor, quote the full name and add the locality. Crume suggests applying **Books** to find published family and local histories and also checking **All** for copies at other hosts such as Internet Archive [S59 @2026-11-18]. Google varies which filters it displays by query, so check the available filters for **Books** [S60 @2026-11-18]. Record the filter with each set of hits and misses.

**For Central and Eastern European directories, yizkor (memorial) books and military lists, search Genealogy Indexer (genealogyindexer.org).** It searches the OCR text of these publications, and its guide warns that the OCR is not fully accurate [S16], [S17]. An empty 'surname near uezd' proximity query is weaker evidence than an empty surname-only query, because an OCR error in either word blocks the match. Also try its OCR-Adjusted matching and wildcards [S17]. If the source list shows no edition for the target guberniya, look for its residents in empire-wide editions and the WWI casualty lists. The page images sit on the holders' websites, and a moved image shows the host's error page, so find the volume at another holder [S18]. Its robots.txt disallows /search/ and /words/ for all robots (checked 2026-11-02), so run searches only in the user's browser [S19].

In these sources a given name is often not spelled out. Genealogy Indexer's guide warns that some give only an initial or an abbreviated given name, and suggests searching for both forms near the surname, as `"j pytel"~3 | "joz* pytel"~3` [S38 @2026-11-12]. Vera Miller adds that in Russian and Ukrainian sources the given name and the patronymic may each be cut to about four letters, or given as initials only [S39 @2026-11-12]. Run the surname with an initial and with a short wildcard stem of the given name, and the surname with the place. Do not read a miss on the full given name and patronymic as a negative, and match an abbreviated hit to the person on the page image, not on the hit line.

**For a historical Caucasus locality or office, look up the issue of *Кавказский календарь* by year.** The Presidential Library catalogues the Tiflis series (1845–1916) under the Office of the Caucasus Viceroy and names the Russian State Library (РГБ) as the copy source for the issue for 1905 (item `417311`, printed in 1904) [S176 @2026-12-06] and the issue for 1912 (item `417317`, printed in 1911) [S177 @2026-12-06]. Keep the issue year and imprint year separate and check holdings by issue.

**Use the Internet Archive OCR to locate passages in the issues for 1856 and 1905.** The 1856 upload lists Presidential Library item `417284` as its source [S178 @2026-12-06]. The 1905 upload lists item `417311` [S179 @2026-12-06]. Log each OCR copy under its source issue. Check spellings and figures on the scanned page and cite the printed locator from the copy you read.

**For a village spelling in the 1856 issue, open section III (*Отдѣленіе третье*).** Browse the village tables under the *участок* or *магал* headings. Record the Russian and local-script forms and the entries for nationality, religion and language. For household counts (*дымы*) and population by sex and religion, use the separate district or town summaries. Keep those totals at the level the summary names [S180].

**For a locality in the 1905 issue, check the alphabetical settlement list in section III (pp. 3–23).** It covers places with more than 1,000 inhabitants and seats of government offices. Use the abbreviation key to expand the province and district and record the list's nationality label. Date the city population figures to the 1897 census and attribute the other figures to the regional statistical committees. A small settlement can fall outside this list's coverage [S181].

**For an official in the 1905 issue, start at p. 577 of the *Адресъ-календарь*.** Follow the alphabetical name index's page references into the institution entries. Use the ministry headings to browse offices when the surname alone gives no usable hit [S181].

**For people who lived in Latvia, search the National Library of Latvia's periodika.lv and its digitised books.** Periodika searches the OCR full text of Latvian periodicals from the 18th century to the present, with a language filter [S20]. It includes Russian-language press of the Latvian SSR, such as the Riga paper *Советская молодежь* (Sovetskaya molodezh) [S21]. Some titles still under copyright are not available in full text [S22]. The digitised books collection holds interwar telephone subscriber lists, such as Jelgava 1932/33 [S23]; use them as an address and occupation lead. OCR can merge adjacent columns into a false match, so confirm every hit on the page image.

**For Pennsylvania, search the published *Pennsylvania Archives*, which is not the Pennsylvania State Archives.** The *Pennsylvania Archives* is a printed set of transcribed records, issued 1838–1935 in ten series: the Colonial Records and the First to Ninth Series. The State Archives is the repository in Harrisburg [S40], [S41], [S42]. The transcribed lists include militia and muster rolls, tax lists, land warrantees, church marriages and baptisms, oaths of allegiance of foreigners arriving at Philadelphia, and governors' papers [S40], [S41], [S42]. The set runs from 1614 (Second Series volume V, on the Delaware colonies) to 1902 (Fourth Series, governors' papers), and the Ninth Series covers 1790–1838, so do not skip it for an event after 1780 [S41], [S42], [S43]. Search its own name indexes as a separate route: the last four volumes of the Third Series index the sixteen volumes before them, volume XV of the Sixth Series indexes the Fifth, and the Seventh Series indexes the names in the first fourteen volumes of the Sixth [S41]. Fold3's description of the set warns that names were misread in transcription, German names above all [S42]. Search spelling variants, and trace each entry you rely on to the original record, as in [section 8](#8-treat-snippets-incidental-mentions-and-transcriptions-as-leads).

Fold3 has page images of all ten series, which you can search by name or browse by series and volume, under the title "US, Pennsylvania Archives, 1660-1780"; the title understates the set's dates [S40 @2026-11-13], [S42 @2026-11-13]. The Pennsylvania Historical and Museum Commission names Ancestry and HathiTrust as other hosts, and its summary of each series helps you choose a volume [S41 @2026-11-13]. Wikipedia's volume list covers only the Colonial Records and the First to Seventh Series; it links the volumes to scans at Internet Archive, Google Books and FamilySearch [S43 @2026-11-13].

**For colonial Virginia, use the Antient Press surname index to choose which volumes to open.** Just Genealogy suggests looking under the surname's initial or using the combined index, according to the transcript excerpt [S61† @2026-11-18]. Heritage Books lists both kinds of entry under [Antient Press Indexes](https://heritagebooks.com/collections/antient-press-indexes) [S62 @2026-11-18]. If you have only a listing, locate the matching alphabetical volume of Ruth and Sam Sparacio's *Virginia County Court Records Surname Indexes* in a library catalogue [S63 @2026-11-18]. Record the surname range you searched and follow each hit into the cited volume to read the abstract.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The historical name, place, year and keywords entered for Full Text Search go to Ancestry. A collection search also sends any entered terms to Ancestry. Use public historical terms and names of deceased people. Answer the [privacy gate](../SKILL.md#privacy-gate) before submitting the query.

**Search selected family history books by words from the text.** Ancestry’s public Help includes family history books among its selected Full Text Search collections and describes the feature as a beta for All Access members that may still be missing from an eligible account [S567 @2026-12-20]. Check both your account’s **Search** menu and the target book’s coverage. For a name-free context pass, enter the period terms only, such as a locality and date or the name of a documented regiment or ship. Verify the resulting passage in the source image, and keep it as context until a separate record connects the person to the event or voyage. If Full Text Search is unavailable in your account or the book is outside its coverage, find the collection in the Card Catalog and use its own search form [S589 @2026-12-20]. Browse the book’s images if your account can open them [S590 @2026-12-20]. See [Ancestry collection coverage and browsing](ancestry-record-search-recovery.md#5-diagnose-coverage-inside-the-collection).

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The historical names, jurisdiction and case terms you enter go to Google Books. Use names of deceased people and leave private research details out. Answer the [privacy gate](../SKILL.md#privacy-gate) before submitting the query.

**Use book search to find published legal leads.** In Google Books Advanced Book Search, combine the historical surname, county or state, and an event term such as guardianship or divorce in the all-words field. Choose **All content** if the publication type is unknown. Use an opened printed hit to identify the jurisdiction and record series to inspect. [S575 @2026-12-20]

**Follow a reported opinion to its underlying court.** *McMahan v. Trautvetter*, 297 Ill. 604, identifies the Hancock County Circuit Court as the court appealed from and describes the earlier county court guardianship petition of 12 February 1920 [S577]. Keep those as separate record targets. For a legislative hit, separate the petition recital from the operative law. Maryland’s 1837-session ch. 51, passed 12 February 1838, directed Harford County to fund an amount William Rampley could substantiate for the Deer Creek bridge [S576]. Look for the petition and commissioners’ records to establish the amount or payment.

### Choose the compilation by place, period and question

**For a Southern Jewish congregation, check local histories for names by congregational role.** According to the supplied transcript excerpt, Rabin suggests checking accounts of residents and lists of synagogue presidents and rabbis [S551† @2026-12-12]. For Petersburg, Virginia, use Louis Ginsberg's *History of the Jews of Petersburg, 1789–1950* (1954), Project Zikaron item `petersburgva1954` [S552 @2026-12-12]. The Fairfax County library guide identifies a 1950 Brith Achim membership list and local burials in the volume [S553 @2026-12-12]. Record the congregation, role and year given by the list you read.

**For a small Arkansas congregation, check the congregational histories within Carolyn Gray LeMaster's statewide *A Corner of the Tapestry* (1994).** According to the supplied transcript excerpt, Rabin recommends the book for Temple Beth El in Helena [S551†]. Start with **Early Congregational Histories** [S556]. For Helena, also check pp. 164–170 for the community material cited in the Temple Beth El Cemetery nomination [S557]. Keep those page leads separate from any congregation-wide membership list.

**For early twentieth-century Jewish Norfolk, start with “America” in Menachem Mendel Frieden's *A Jewish Life on Three Continents*.** According to the supplied transcript excerpt, Rabin suggests the memoir for Norfolk [S551†]. Use Lee Shai Weissbach's 2013 edited translation [S554]. Date the passages to Frieden's period of residence as described in the editor's introduction [S555]. Use a source covering the 1840s for a Norfolk question about that decade.

**Check the preface's geographic boundary before using a regional history's index to assess an omission.** Shari Rabin's *The Jewish South* centers on the future Confederate states and selects people and places to illustrate its history [S558]. Its main period is 1669–1967 [S559]. According to the supplied transcript excerpt, Rabin points out that Maryland falls outside the book's regional scope [S551†]. Maryland remained in the Union [S560]. For Maryland research, continue with local histories even after a miss in the regional synthesis.

**For late-eighteenth-century Tula gunsmiths who dealt with the Bogoroditsk and Bobriki volosts, open Andrei Bolotov's memoir.** According to the supplied post excerpt, the author found accounts of a gunsmith's workshop and social circle in the memoir [S516†]. Start with volume 3 of *Жизнь и приключения Андрея Болотова*, letter 187 for Bolotov's account of contracting and visiting Pastukhov's household and workshop, and letter 215 for the gatherings he describes [S517]. Record the episode date and the role Bolotov gives each named person. Leave attendance at a gathering open for anyone he does not name.

**Look up a historical Tula apple variety under both the author's label and its local name.** According to the supplied post excerpt, the author found a family lead in Bolotov's description of `Пастуховка` [S516†]. Milov gives the local form `Харламовскими` and connects it to Pastukhov's grandfather [S518]. Use Bolotov's *Изображения и описания разных пород яблок и груш* and check whether the 1900 edition in *Плодоводство в России*, volume 3, includes the entry [S519]. In a digital copy, use the browser's Find with `Харламовск` to catch inflected forms. Read the explanation of both names for the source of the grafts and any stated kinship. Treat each name's origin as a lead to verify in family records.

**For the Drozdowo estate workforce around 1900, open Wacława Lignowska's memoir.** Use the catalogue title *Pamiętnik Wacławy Lignowskiej (Pani Oczki)* (Muzeum Przyrody, Drozdowo, 2007, ISBN `978-83-924267-3-8`) or the cover title *Pamiętniki 1897–1918* [S480]. Paczkowski points to the companion's accounts of residents, staff and daily events at the Upper and Lower Lutosławski manors [S479]. Start with the 1897 Easter account for leads to guests from the Lower Manor and estate occupations, including the steward and brewer [S481]. Record the manor and role each passage actually gives.

**For a woman mentioned in Szymon Datner's account of the Białystok ghetto, check whether Adam Czesław Dobroński gives her a chapter.** Use Datner's *Walka i zagłada białostockiego ghetta* (1946) for the account of the fighting [S460]. Paczkowski points from Datner's mentions of Chajka Grossman and Bronka Klibańska to their biographies in Dobroński's *Kobiety w białostockim getcie* [S459], [S461]. Use ISBN `9788395989728` for the 2023 edition [S462]. Read the relevant chapter for leads to the woman's wartime and postwar life. Cite each account for the details it supplies.

**For a settlement in Rostov Oblast's Matveyevo-Kurgansky District, check *Мой край, ты песня и легенда*.** According to the supplied post excerpt, the author points to the Alexandrovka essay [S463† @2026-12-12]. Use the online volume's contents to choose the village and start at printed p. 31 for **АЛЕКСАНДРОВКА** [S464 @2026-12-12]. Bound a miss to the 23 major settlements covered by the compilation. The preface says the librarians prepared it for the district's 90th anniversary [S464 @2026-12-12].

**For a nineteenth-century Stockholm biography that probate leaves thin, browse *Nordisk familjebok* at Project Runeberg** [S385 @2026-12-12], [S386 @2026-12-12]. Use the alphabetical volume ranges in the edition list. Check the supplements and other editions if the first volume gives no entry [S386 @2026-12-12]. Read the individual sketches under a grouped surname heading and follow any continuation onto the next page [S387 @2026-12-12]. Cite the edition, volume and printed columns from the facsimile.

**For a historical Cologne family, check Robert Steimel's biographical and genealogical works separately.** Use *Kölner Köpfe* (1958) for appointments and associates of people it profiles [S452], [S453]. Use *Mit Köln versippt*, volume I (1955), for ancestral tables and their leads to places of origin, occupations and dated citizenship grants [S452], [S454]. Keep each lead with the book and entry that supply it.

**For an Ochsenbach family, check the Spielberg local history behind the *Ortsfamilienbuch*.** CompGen identifies the municipality's self-published 1961 *800 Jahre Spielberg, 1161–1961* as one source for the compilation [S450]. Start with Franz Schofer's chapter *Spielberg und seine Bewohner* for sketches of Spielberg families [S451]. If the same detail appears in both works, check whether the family book took it from Schofer before counting it as corroboration.

**For a possible Sursill descendant, check Juha Vuorela's numbered branch tables.** Find the historical person on the page, then follow each `Taulusta` reference back to the parent table. Check the entries under `Lapset` for sibling leads and record the table number with each stated birth date, place and relationship [S324]. According to the search-result excerpt, Kyläkoski used the tables to recover those leads for a Finn in Stockholm [S323†]. The page covers selected lines. Carry the dates and relationships into parish records for verification [S324].

**For a pre-revolutionary Russian noble family, browse the State Public Historical Library's electronic library.** Novozhilova suggests looking for published generation-by-generation pedigrees of prominent families [S353 @2026-12-12]. Use the library's *Генеалогические и биографические справочники* collection [S354 @2026-12-12], [S355 @2026-12-12]. Open the volume's contents, follow the family heading and check which branch and generations the pedigree covers [S356 @2026-12-12]. Keep a miss bounded to the works you inspected.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Gotha pedigree search sends the selected surname to MyHeritage. Use surnames of deceased people and answer the [privacy gate](../SKILL.md#privacy-gate) before submitting data about anyone who may be living.

**For a family with a documented *Freiherr* title, check the Gotha baronial pedigrees.** Beidler suggests the MyHeritage collection for *Gothaisches genealogisches Taschenbuch der freiherrlichen Häuser* [S372 @2026-12-12]. Check the collection's year and part before searching by surname. For the 1919 yearbook, use Śląska Biblioteka Cyfrowa item `951003` to locate volume 69 [S373 @2026-12-12]. For earlier issues, check the volume list in ULB Düsseldorf record `8031926` [S374 @2026-12-12]. Keep each miss bounded to the year and part searched.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Geschlechterbuch surname query sends the selected person's surname to MyHeritage. Use surnames of deceased people and answer the [privacy gate](../SKILL.md#privacy-gate) before submitting data about anyone who may be living.

**For a German non-noble pedigree, check *Deutsches Geschlechterbuch*** [S425 @2026-12-12]. CompGen points to the series on MyHeritage [S424 @2026-12-12]. Use MyHeritage's **Germany Books and Publications Index** and **Germany Family Histories Index** to locate individual volumes and parts, such as volume 34, parts 1 and 2 [S426 @2026-12-12], [S427 @2026-12-12]. Search by surname in each relevant part the user's account lets you search. Log each miss by volume and part. If only the listing opens, log the part as unsearched and look for another copy in [section 5](#5-carry-the-confirmed-title-across-holders).

**Check published local compilations after courthouse record loss.** When a fire destroyed the records for the years you need, look for a local compilation of births, marriages, deaths or burials [S286], [S287]. Match the book's county, years and event type to the gap. Read the source note for each entry and record any resident-supplied detail as a contribution, with the contributor's name if given [S286], [S288].

**For early Izard County, Arkansas, read the settlement accounts as well as the biographies.** Diana Elder included county histories in her plan to look for relatives and associates after record loss [S360]. Her later research plan names Shannon and Goodspeed [S361]. In Karr Shannon's *A History of Izard County, Arkansas* (1947), start with **The First Settlers** and **Other Early Settlers** at pp. 1 and 5 [S362]. In Goodspeed's *Biographical and Historical Memoirs of Northeast Arkansas* (1889), open chapter XXVI for Izard County [S363]. Compare the passages before counting a repeated settlement account as corroboration.

**For the 1861 McDonald County, Missouri, taxpayer list, start at p. 10.** Use the McDonald County Historical Society's 1972 reprint of the McDonald and Newton County sections of Goodspeed's history [S340]. According to the episode transcript, Elder used that page for township and range and describes a `C` marking reported Confederate Army service [S338†], [S339]. Read the list's explanation and record the location and any service mark separately. Use the mark as a lead to military records and leave service unresolved when it is blank [S341].

**In an architect's biography, check whether a project was built and what role the architect had.** For Rudolf Macura's family chronology and projects, look up Sebastian Wicher's *Rudolf Macura (1886–1940). Portret architekta niestrudzonego* (2020, ISBN 978-83-64413-59-9) [S255], [S256]. Distinguish built works from unrealized designs and leave the outcome open when the entry gives none. Confirm the design credit when the entry names Macura for his part in an official decision [S255], [S257].

**For nineteenth-century Helsinki travel guides, search both `Helsingfors` and `Helsinki` in Doria's *Maantiede ja matkailu* collection** [S237 @2026-12-11]. Kyläkoski uses earlier guides to test the claim that a 1910 guide was the city's first [S236 @2026-12-11]. For spa visitors, start with Fredrik Berndtson's *Notiser om Helsingfors för resande* (1845, `10024/101633`) [S238 @2026-12-11]. For the later city's layout, look for the two maps listed with *Helsinki ympäristöineen* (1889, `10024/117240`) [S239 @2026-12-11]. Match the guide's date and coverage to the visit you are researching.

**For old Cassville in Georgia, search for town histories written as theses alongside county histories.** According to the episode transcript, Elder found a thesis on Cassville while consulting paper county histories at the FamilySearch Library [S240† @2026-12-11], [S241 @2026-12-11]. Look up *A History of Old Cassville, 1833–1864* and check the edition and access through FamilySearch Catalog lead `67808` [S242 @2026-12-11]. For added maps and illustrations, look for the Etowah Valley Historical Society's revised edition of Joseph B. Mahan's work [S243 @2026-12-11]. Record which edition supplies the page you cite.

**For a family in the Mountain Valley section of Rockingham County, Virginia, check both volumes of Mary Marie Koontz Arrington's *Mountain Valley People*.** Check the family sketches, including those for Black families, and browse the illustrations, letters and local newspaper material for additional mentions [S222]. Use `R975.5922 A776M 1992`, listed in the Dallas Genealogical Society's accession report, as an edition and holding lead [S223]. Bound any miss to the valley and the volumes you searched. According to the supplied transcript excerpt, the presenter points to the family sketches and the material accompanying them [S221†].

**For someone prominent in New York City in the late 1890s, check Moses King's *Notable New Yorkers of 1896–1899*.** Use the name index on pp. 8–26 or the topic and vocation index on pp. 27–30. Follow the printed page number to the portrait caption and record the occupation and accomplishments as the compiler describes them [S229]. Shuman uses an entry from this volume to identify the work for which a subject was credited [S228]. Treat the volume as a selection of people connected to the city. A miss cannot establish absence from New York.

**For Nolan-area settlers, the March 1859 Riggs pursuit or the Bell County Independent Blues, look for George W. Tyler's *The History of Bell County*.** Match the Naylor 1936 edition edited by Charles W. Ramsdell [S232 @2026-12-11]. Choose collection `28182` in Ancestry's Bell County collection list [S231 @2026-12-11]. Use Elder's published draft to locate p. 159 for Nolan-area settlers, pp. 179–183 for the raid and posse, pp. 185–186 for the separate Comanche County relief account and pp. 187–188 for the Blues roster and service [S230 @2026-12-11]. Carry a year into the settler list or relief account only when the text dates that event.

**For the Bell County relief expedition to Comanche County, follow the citation into E. L. Deaton's *Indian Fights on the Texas Frontier*.** The draft in Elder's post traces Tyler's pp. 185–186 to Deaton's pp. 80–81 [S230 @2026-12-11]. Open the 1927 copy in The Portal to Texas History under item `metapth27721` [S235 @2026-12-11]. Match the episode in the copy you read before using the page citation. Leave the date open unless the passage dates the relief itself.

**For the March 1859 Riggs pursuit, check volume I of *The Story of Bell County, Texas* alongside Tyler.** Match the volume edited and compiled by E. A. Limmer Jr. under the Bell County Historical Commission's 1988 copyright [S343]. Elder reports consulting it in the county histories at the Milam County Genealogical Society Research Center [S342]. Compare the raid account there with Tyler, and trace the letter and interview that Elder identifies to their cited sources [S342]. Count a passage repeated from Tyler once.

**For Sussex County, New Jersey, use the *Sussex Register* centennial volume for town histories and biographical sketches.** Browse the town's section in Whitfield Gibbs's *One Hundred Years of the Sussex Register and County of Sussex, 1813–1913* [S198 @2026-12-11]. For a dated newspaper article, check the issue against the first and last holdings and the gaps in the Sussex County Library System's separate microfilm inventory [S199 @2026-12-11]. According to the transcript excerpt, the presenter points to the centennial volume [S197† @2026-12-11].

**For newspaper accounts of Boston events from 1766 to 1775, check Armand Francis Lucier's *Boston, the Red Coats, and the Homespun Patriots*.** Price Genealogy suggests the collection [S201]. Use the index to locate reports in the book [S202]. Carry any newspaper title and issue date given into a search for the original issue. Keep a miss bounded to the compilation.

**For a notice in northwestern South Carolina from 1894 to 1903, check Rich and Whitehurst's abstracts of the Pickens *People's Journal*.** Use the surname and topic index for vital notices, sheriff's and mortgage sales, estate settlements and notices to creditors or debtors. Start with Pickens, Oconee and Anderson counties and include occasional notices from Greenville and Spartanburg [S215 @2026-12-11]. Follow the issue date into **Browse Issues** for title `sn93067634` at Historical Newspapers of South Carolina. The newspaper's run begins in 1891, so search the issues directly for dates outside the abstracts [S216 @2026-12-11]. According to the transcript excerpt, the presenter points to the abstracts for both vital and legal notices [S212† @2026-12-11].

**For a person in Worcester's Greek community, open Hellenic Genealogy Geek's name list for *Greeks of Worcester*.** Use the browser's Find on the open page. If the full name misses, retry with the surname alone and check entries filed under a title or a family label [S351 @2026-12-12]. Search both name forms in reciprocal `aka` entries. Preserve both forms and count the pair once in a tally of candidates [S351 @2026-12-12]. Use the list as a finding aid for Christopher J. Helali's *Greeks of Worcester* (Arcadia Publishing, 2022) [S352 @2026-12-12]. Check the book's photographs, captions and surrounding text for each candidate and record the page and what the caption or text actually identifies.

**For a person in Rhode Island's Greek communities, check Hellenic Genealogy Geek's alphabetical list for *The Greek People in Rhode Island*.** Use the browser's Find on the open list and follow its `see` and `aka` cross-references as leads [S391 @2026-12-12]. Open the 1994 booklet PDF from Rhode Island's **Heritage Pamphlets** page [S392 @2026-12-12]. Check the text and photograph captions for Providence, Pawtucket or Newport, and record the printed page and what it says about the candidate [S393 @2026-12-12]. Keep an unmatched list entry as a lead.

**For a person associated with Greek Orthodoxy in the United States, check Hellenic Genealogy Geek's name list for Alexander Kitroeff's *The Greek Orthodox Church in America*.** Use the browser's Find on the open list and retain any `aka` form as a search lead [S407 @2026-12-12]. For page references, check the index beginning on p. 297 in the 2020 Northern Illinois University Press edition [S408 @2026-12-12], [S409 @2026-12-12]. If the index gives no locator, use the contents to select chapters by period or topic [S408 @2026-12-12]. Read the passage before treating a name-list hit as a match.

**Browse the Electronic Library of Historical Documents by region for Soviet wartime document compilations.** According to the supplied post excerpt, the author looked for surnames and villages in the Amur and Altai compilations [S410† @2026-12-12]. Open **Содержание коллекции** and choose the region's volume [S411 @2026-12-12]. For Amur use *Амурская область в годы Великой Отечественной войны. 1941-1945* [S412 @2026-12-12]. For Altai use *Алтай в годы Великой Отечественной войны* [S413 @2026-12-12]. Open **Документы** in the volume and check individual documents for the historical surname and village. Keep each miss bounded to the documents you inspected.

**For an early Concord, Massachusetts, Wheeler line, start with the branch contents in *The Wheeler Families of Old Concord, Massachusetts*.** Morin uses both Tolman's compilation and *The Genealogical and Encyclopedic History of the Wheeler Family in America* [S446 @2026-12-12]. Open the Concord Free Public Library's Special Collections edition and choose the early settler's line. Locate the entry afresh when following a print citation because the online editor renumbered the entries [S447 @2026-12-12]. Compare the passage with the corresponding entry in the American College of Genealogy's 1914 compilation at Internet Archive, item `genealogicalency00amer` [S448 @2026-12-12]. If an entry gives a spouse's given name alone, leave the surname open.

**For Civil War soldiers associated with Boylston, Massachusetts, start with the soldier sketches in *Boylston, Massachusetts, in the Civil War*.** For a firsthand account of events in North Carolina, look in John W. Partridge's letters, starting with his March 1862 account of New Bern [S214]. Keep his dated letters, the officer's letters to his father and the editors' biographical sketches under their respective authors [S213]. According to the transcript excerpt, the presenter points to the volume for both Partridge's letters and the other Boylston soldiers' sketches [S212†].

**For the Prindle or Pringle line beginning with William of New Haven, look up *Prindle-Pringle Genealogy*.** Check both surnames in the catalogue [S218]. Leave William's origin and the reported connections to other branches open [S217]. Use the edition's front matter to distinguish Franklin Cogswell Prindle's 1881–1906 manuscript, Edith May Tallmadge's 1930s updates and Robert E. Wallace's additions extending the work into the 1960s. Keep attribution at the edition level if the entry's contributor is unclear [S217], [S218]. According to the transcript excerpt, the presenter describes the New Haven starting point and the later updates [S212†].

**For a nineteenth-century account of Black achievement, look up W. H. Quick's *Negro Stars in All Ages of the World*.** Foster points to the 1898 Richmond second edition [S193 @2026-12-11]. Use the index in that edition to find a sketch [S195 @2026-12-11]. Dallas Public Library lists the 1898 edition under Family History Library fiche `6079170` [S196 @2026-12-11]. The Internet Archive copy `negrostarsinalla00quic` is the 1890 Henderson edition [S194 @2026-12-11]. Match the imprint before carrying over a page reference and record the edition you actually read.

**Choose the state edition before looking for a sketch in A. B. Caldwell's *History of the American Negro and His Institutions*.** According to the transcript excerpt, the presenter suggests looking for other state editions after finding the 1917 Georgia edition [S309†]. Use *Generations Past*, entry 313, to select volumes 1–2 for Georgia, 3 for South Carolina, 4 for North Carolina, 5 for Virginia, 6 for Washington, D.C., or 7 for West Virginia [S310]. Use the person's documented place of activity to choose the volume and check the edition on its title page. Record each miss against the edition you searched. For example, the South Carolina edition appeared in 1919 [S311].

**For a Swiss locality, look for a *Familienbuch* before abandoning the book search.** The MyHeritage author suggests looking through regional libraries and historical societies [S109]. Query their catalogues and bibliographies with the place name and *Familienbuch*. For the Basel region, check the genealogical society's source list for local family compilations [S110]. Verify the place and years covered and classify the item before using it. The Basel-Stadt archive guide also uses *Familienbuch* for household registers [S111].

**For a longstanding Zürich family, choose the surname volume of Carl Keller-Escher's *Promptuarium genealogicum*.** CompGen points to the handwritten compilation [S294 @2026-12-11]. Use Zentralbibliothek Zürich's surname ranges to open the relevant volume on e-manuscripta.ch. All seven volumes have published transcriptions [S295 @2026-12-11]. Browse **Content** for the family heading [S296 @2026-12-11]. Use the transcription to locate the passage and inspect both facing manuscript pages. The left page can carry additions and corrections to the entry on the right [S297 @2026-12-11].

**For nineteenth-century U.S. contributors claiming colonial descent, search Joel Munsell's Sons' *American Ancestry*.** Use the twelve-volume set or the Clearfield reprint in four books. Start with the nineteenth-century descendant and work backward through the asserted line [S115]. Verify each link in the records. According to the chapter transcript, Jacobus describes the series as inviting contributors to submit their own lines [S112†].

**For submitted U.S. pedigrees, search Frederick A. Virkus's seven-volume set.** Search under *The Abridged Compendium of American Genealogy* and *The Compendium of American Genealogy*. The original series used the shorter title for volumes 4–7 [S116]. Check the volume indexes for the descendant or the earliest American ancestor named in the line, and verify the reported links [S117]. According to the chapter transcript, Jacobus describes the scope of the pedigrees [S112†].

**For early Québec families, open René Jetté's *Dictionnaire généalogique des familles du Québec des origines à 1730* first.** This 1983 Presses de l’Université de Montréal dictionary revises and corrects material in Cyprien Tanguay's *Dictionnaire généalogique des familles canadiennes* within Jetté's period [S68], [S69]. For years beyond 1730, check Tanguay's coverage. Resolve conflicting entries with the records behind them.

**Search Ancestry for the Tanguay Collection or collection number 2177.** Check the collection label for Cyprien Tanguay's seven-volume *Dictionnaire généalogique des familles canadiennes* [S68 @2026-11-20], [S70 @2026-11-20]. If the surname is elusive, check volume VII for surname variants and *dit* names [S70 @2026-11-20]. Record the volume and printed page and follow the entry's details into the relevant register.

**Look for the Red Drouin under *Dictionnaire national des Canadiens français*.** Use the American-French Genealogical Society's Red Drouin listing to locate the CD or USB edition [S68 @2026-11-20], [S71 @2026-11-20]. In Genealogy Quebec's unified search, look for book 4 from the legacy Great Collections tool [S98 @2026-11-20]. Match the exact title and book number before using a Drouin result.

**Trace a Red Drouin entry through Tanguay before counting corroboration.** The Red Drouin carries forward some of Tanguay's entries and errors [S68], [S72]. If the two give the same relationship, check what each cites and use the underlying record to settle it.

**For Acadian families, search by exact title and author before choosing a volume.** Look in WorldCat for Bona Arsenault's *Histoire et généalogie des Acadiens* and Stephen A. White's *Dictionnaire généalogique des familles acadiennes* [S68], [S73], [S74]. Check the Arsenault edition and its contents for the settlement you need. For White's first part, use volume I for A–G or volume II for H–Z, and check that the family was formed before 1715. Apply the holding copy's lending rule in [section 5](#5-carry-the-confirmed-title-across-holders).

**Check a Québec locality compilation for earlier Acadian generations under the later branch name.** Estes cites volume 4 of François Lesieur Desaulniers's *Les vieilles familles d’Yamachiche* for the Hébert line [S563]. In the 1908 Montréal printing, open p. 71 under *Hébert (Branche de Nicolet)* for the Port-Royal entry. Read note 1 on that page for the claimed sibling link and the branch the compiler assigns to Yamachiche [S564]. Verify the proposed links in the underlying records.

**For a Polish locality, search Polona for published material about the place.** Search by locality and inspect books, periodicals and maps before narrowing to surname hits. Record which types you checked and carry the titles you find into the within-book search [S80 @2026-11-20], [S81 @2026-11-20].

**Distinguish the village of Starosielce from the railway town before choosing a history.** Edyta Bezzubik and Wiesław Wróbel cover the former village in *Starosielce. Metryka wsi i ludzi*. For a village family, start with *Tablice genealogiczne* in part II, p. 251 [S365]. Check the village tables for marriages into neighboring Klepacze, as Paczkowski did [S364]. Keep a miss bounded to the village families represented in the tables.

**For an ethnic German family in a known Romanian village, look for an *Ortsfamilienbuch*.** According to the podcast transcript excerpt, one such book led between family groups through cross-references [S84† @2026-11-20]. Check the St. Louis County Library list by village for a title, including the village's German name if known [S85 @2026-11-20]. Check the parish and years covered, start with the surname, and follow family numbers across surnames to track marriages and children's births. Record the family number and cited register entries before drawing a relationship conclusion [S86 @2026-11-20].

**After an Ellis Island search, look for books about the migration identified by the record.** The podcast suggests Harvard's collection, according to the supplied transcript excerpt [S82† @2026-11-20]. Use Harvard's *Immigration to the United States, 1789–1930* to find publications on voluntary immigration by migrant group or destination [S83 @2026-11-20]. Use them for migration context and retain the passenger record for the individual arrival.

**For historical context on an Arkansas immigrant group, retrieve Lucey's article through its containing volume.** Diana Elder points to the immigration history [S513], and her locality guide identifies J. M. Lucey as the author [S514]. Use the contents of *Publications of the Arkansas Historical Association*, volume 3 (1911), to locate “History of Immigration in Arkansas” at printed p. 201 [S515]. Record the group and years the passage actually describes.

**For Palatines who may have reached Pennsylvania through New York, look for Matthias Henry Richards's *The German Emigration from New York Province into Pennsylvania*.** The presenter suggests this route, according to the transcript excerpt [S87†]. Search for the standalone reprint or Part V of *Pennsylvania: The German Influence in Its Settlement and Development*, in volume IX of the Pennsylvania-German Society's *Proceedings and Addresses* (1899) [S88]. Use it to test the Schoharie-to-Tulpehocken route alongside a search for a direct arrival.

**For families who reached southwestern Pennsylvania from the Shenandoah Valley, search the Pennsylvania settlement separately.** The presenter suggests Howard L. Leckey's *The Tenmile Country and Its Pioneer Families*, according to the transcript excerpt [S87†]. For Greene and Washington counties, use the reprint's every-name index, then read the family sketch under its place of settlement [S89]. A Shenandoah book's coverage can end before the later settlement.

**For Virginia claims in western Pennsylvania or Pennsylvania donation lands, open Third Series, volume 3 of the published *Pennsylvania Archives*.** The presenter suggests checking the set, according to the transcript excerpt [S87†]. Use William Henry Egle's *Old Rights, Proprietary Rights, Virginia Entries, and Soldiers Entitled to Donation Lands* as the volume locator [S90]. Start at that volume in the Fold3 browse described above. Check the section heading before treating an entry as a Virginia claim or a donation-land entitlement.

**For West Virginia's Kanawha Valley, choose a volume by the kind of evidence needed.** According to the transcript excerpt, the presenter distinguishes settlement history from resident sketches [S91†]. In the 1891 *History of the Great Kanawha Valley*, start in volume I for early settlements and border events, including chapter X for the account of Cornstalk's death and later attacks [S92]. In volume II, browse the resident's county under the biographical sketches and check the medical history for pioneer physicians [S93]. Record volume and printed page with each lead.

**For homes and settlers of the upper Kanawha, check Ruth Woods Dayton's *Pioneers and Their Homes on the Upper Kanawha* (1947).** The presenter suggests this title, according to the transcript excerpt [S91†]. Compare the target home or locality with the book's coverage before using a miss to assess the family's presence [S94].

**For a pioneer of Madison or Hancock County, Indiana, check Samuel Harden's *The Pioneer* (1895) for earlier places of residence.** Use Library of Congress item `42045536` to confirm the title and edition [S183 @2026-12-11]. Start with the **Biographies** index in the Internet Archive copy `pioneer_00hard` before pursuing a CD. Follow the page reference and record the birthplace and each stated move separately [S184 @2026-12-11]. According to the supplied transcript excerpt, the presenter points to the sketches for origins and describes the CD edition [S182† @2026-12-11].

**For a possible early Springfield Land Office purchaser, check Marsha Hoffman Rising's *Opening the Ozarks: First Families in Southwest Missouri, 1835–1839*.** The study covers the first 1,000 purchasers through that office [S299 @2026-12-11]. Choose the volume by the purchaser's surname or start with the index in volume IV. The San Antonio Genealogical and Historical Society catalogue lists all four volumes under `MO 00004 (20)` through `MO 00004 (20c)` [S301 @2026-12-11]. Use the sketch's reported pre-Missouri residence as a lead and keep a miss bounded to the study's purchasers [S300 @2026-12-11]. According to the episode transcript, Diana Elder suggests consulting the set for families who may be in the study [S298† @2026-12-11].

**For early settlers of Canton, Connecticut, search under West Simsbury as well.** Open Abiel Brown's *Genealogical History, with Short Sketches and Family Records, of the Early Settlers of West Simsbury, Now Canton, Conn.* (1856) for the family sketches [S128]. According to the episode transcript, the presenter recommends the book for these settlers [S123†].

**For Brent Town and the Elk Run Valley in Fauquier County, Virginia, choose the volume by question.** Use Joan W. Peters's *Brent Town and the Elk Run Valley, A History*, volume I (*From Acquisition to Settlement, 1688–1800*) for land and settlement [S126]. Use volume II (*The Families and Homes, 1759–1800*) for family entries arranged by surname, and follow the probate records behind the family charts [S127]. According to the episode transcript, the presenter recommends both volumes [S123†].

**For a line from an early Virginia settler or Virginia Company investor, check whether the founder appears in John Frederick Dorman's fourth edition of *Adventurers of Purse and Person, Virginia, 1607–1624/5*.** Use the founding family's surname to choose volume 1 (A–F), 2 (G–P) or 3 (R–Z) [S165]. Start in volume 3 for Woodson [S166]. Trace each claimed path from the later generation back to the founding entry. Record marriages along each path and verify the parent–child links against the underlying records. According to the supplied transcript excerpts, the presenter recommends the compilation [S163†] and points to volume 3 for Woodson [S164†].

**For the Newton County, Mississippi, Amis compilation, choose the chapter by the family branch's earlier locality.** Search Lucius F. Wright's edition by ISBN 9780788455667 or by title words *Amis*, *Brewer* and *Newton County*. Use the chapters for Lewis or William Amis of Granville County, North Carolina, John Amis of Maury County, Tennessee, or the Brewer families of Sumter County, Alabama, through 1860 [S124]. According to the episode transcript, the presenter describes Wright's edition as an expansion [S123†]. Use Wright's second-edition introduction to identify what he added or recast in Register format and what comes from the 1936 manuscript by A. B. Amis. Count a claim carried over from the manuscript as one account [S125].

**For a Charleston patriot thought to have been exiled to St. Augustine in 1780, check the appendices in *Patriots in Exile*.** In the book by James Waring McCrady and C. L. Bragg, start with appendix A for the exiles and appendix C for sources identifying them [S130]. Use those citations to follow the individual into the underlying records. According to the episode transcript, the presenter suggests using the names, sketches and citations in the book [S129†].

**For someone who disappears from Memphis-area records around 1878, search J. M. Keating's *The Yellow Fever Epidemic of 1878, in Memphis, Tenn.* (1879).** Check the Memphis mortality index [S162] and the lists of deaths elsewhere, physicians and nurses, contributors, and names associated with the Howard Association [S161]. Record the page and list heading so each name hit retains its role. According to the supplied transcript excerpt, the presenter suggests looking up names in Keating's volume [S160†].

**If a Missouri county history omits the ancestor, read the county section and search its sketches for documented associates.** Look for Goodspeed's *History of Franklin, Jefferson, Washington, Crawford & Gasconade Counties, Missouri* (1888) and the added index in Southern Historical Press's 2001 reprint [S122]. Treat anyone found as an associate only when a record or passage supports the connection. According to the episode transcript, the presenter suggests the county history and the sketches of possible associates as alternate leads [S121†].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The farm-volume search sends the title and any parish or region entered to Libris or the selected library catalogue. Limit the lookup to the published title and public locality terms. Answer the [privacy gate](../SKILL.md#privacy-gate) before submitting the query.

**Check both illustrated entries and back-of-volume farm lists.** Compare county or regional parts of *Svenska gods och gårdar* and the rural *Sveriges bebyggelse* for the relevant parish. Look up a missing *Svenska gods och gårdar* part in Libris or a local library [S571]. Lange describes separate back lists of properties without illustrations, with owner, area and assessed value [S569]. Record whether you checked both sections and leave the reason for an individual omission open.

**Keep the building and each printed attribution separate.** In Lange’s comparison for Barkö 3, *Svenska gods och gårdar* gives 1931 and 1937 for different outbuildings, while the *Sveriges bebyggelse* entry for Barkö 3:6 gives the outbuildings as 1935 [S569]. Record each building, year and edition. Look for the dated building record before choosing a year. For Grumphult 1:2, Skogsjö’s text and the viewer caption give different county-part numbers. Confirm the county part against the printed volume. Record the builder attributed in Skogsjö’s later account separately [S570]. Check the printed farm entry or the plan it cites for any builder or designer attribution and keep the author’s later account separately cited.

**Follow separate homestead, illustration and family locators.** In the 1897 *Old King William Homes and Families*, open **Old Homes** for the Aspen Grove description and the illustrations list for its plate facing printed p. 32. For a family cross-reference, **Old Families**, p. 78, Lewis entry 8 sends the reader to **Edwards’ Genealogy** for Anne Barbara Lewis’s marriage. Cite each section separately and check it in the edition you actually read. [S578]

**Read a genealogy’s explanation of entry numbers before following a line.** In the 1889 *Descendants of William White of Haverhill*, a smaller cross-reference returns to the parentage entry and a larger one advances to the marriage and family entry. Record both entry numbers and the pages from their respective passages. [S579]

**For an early Ipswich family, use the index to *The Hammatt Papers*.** The Ipswich Public Library guide gives the spelling Hammatt and the title span 1633–1700. Use the entry’s references to choose original wills, deeds, inventories or court orders to check, and retain the original record’s locator separately from the compilation. [S580]

**Use an article’s note to locate a cited office roster.** In *A History of Lloyd House*, the Jacob Hoffman account’s endnote 24 points to T. Michael Miller’s *Alexandria (Virginia) City Officialdom, 1749–1992* (1992), pp. 9–12, 14 and 15. Use the note as a locator for that edition and check the office and term in the book or contemporary record before recording them. [S581]

**Check the main *Visitation of England and Wales* and its separate *Notes*.** The available transcription of the main series, vol. 2 (1894), gives “Hopkins, Mr.” with p. 102 [S582]. Use the spelling and page as leads until you check the printed index image. *Notes*, vol. 1 (1896), has a separate entry headed with Sir John Hopkins’s will and 1796 [S583]. Keep the two series and their people separate until the passages establish an identity. Follow the cited original when a conclusion depends on the will.

**Find a recollection by the dinner year and speaker.** The Springfield-Greene County Library’s transcription of *Personal Reminiscences* (1914) has dinner sections for 1907–1911 [S584]. For example, open the 1907 section at bracketed p. 5 for Judge J. Y. Fulbright [S585]. Hubble’s foreword dates his first dinner to March 1906 [S586]. Record the speaker, dinner date and publication date separately from the date of the remembered event.

### Follow a separate all-person index into the biography

When the book's headings or index cover only the principal subjects, look for a
separately held index of people mentioned in the text. ArkivDigital's February 2024
demonstration describes photographed Riddarhuset cards for incidental people in
Lewenhaupt's *Karl XII:s officerare. Biografiska anteckningar* [S24]. The title is
confirmed by the digitized book [S25]. This supplies a route for a woman or another
secondary person who has no officer biography of their own; an officer-name miss
has not searched that separate index.

1. Confirm the book's exact title, author and edition, and establish what its own
   index covers. Locate the separately described card index in the actual catalogue;
   the historical demonstration does not guarantee its current menu or availability.
2. Search the secondary person's supported name forms in that index. Preserve each
   card's literal name, any married-name or other cross-reference, and any stated
   family designation separately. A family reference is another lead, not an identity
   or relationship ruling.
3. Copy the card's cited principal subject, book/volume and page exactly as supplied.
   Keep the card image locator separate from the biography's printed page and viewer
   image. Leave an unreadable or absent locator unresolved instead of inventing a page.
4. Open the referenced biography in the matching edition and read the complete entry
   and its continuation. Verify that the secondary name actually appears and record
   the role and relationship wording the text supplies. Preserve a discrepancy between
   the card and book rather than silently making them agree.
5. Link the card and inspected biography as finding aid and target. A card hit alone
   is not an inspected mention, and the two objects are not independent evidence for
   the biography's statements. Pass any identity or kinship question to the evidence
   workflow.

Add the card-to-biography crosswalk and its retrieval status to the book-discovery
register. The demonstrated names and card/page references have not been independently
verified here; use the procedure to check the actual case rather than copy its example.

## 5. Carry the confirmed title across holders

**Once the exact title is confirmed, search for that title at each other holder.** Check:

- FamilySearch Books
- Internet Archive
- HathiTrust
- Google Books
- WorldCat holdings (on a Google Books page, use the "Get the book" tab and its "Search WorldCat" link under Borrow; the presenters knew it as "Find in a library" [S15])
- a general web search

- the catalogue of each library serving the county ([section 2](#2-query-catalogues-the-way-a-cataloguer-would-describe-the-item))

**Open the electronic-access links in the catalogue record before planning a visit.** Check which links lead to the edition, which describe another format, and which lead to related material. Confirm that the linked copy contains the pages you need [S132], [S156].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The memorial-book copy search sends a public town name or published title to the New York Public Library or the Yiddish Book Center. Keep personal names and private research details out.

**Check both digital routes for a Yizkor book.** According to the transcript excerpt, Arden suggests checking New York Public Library and the Yiddish Book Center [S494† @2026-12-12]. In NYPL's *Yizkor Books* guide, find the town or its alternate name and follow **View online** for the page images or **Download PDF** for the Yiddish Book Center copy where linked [S499 @2026-12-12]. After a miss, search the Yiddish Book Center's collection by town and known title [S500 @2026-12-12]. The institutions digitized books from both collections together [S500 @2026-12-12]. Compare editions and page images before counting the two links as separate copies. Log a catalogue-only holding when the guide lists the book without a scan [S499 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Allen County catalogue and partner searches send the query to Allen County Public Library, FamilySearch or Internet Archive. Use public book details, historical localities and surnames of deceased people. Answer the [privacy gate](../SKILL.md#privacy-gate) before submitting data about anyone who may be living.

**Search the Allen County Public Library catalogue even for a locality outside Allen County.** Estes suggests searching by locality, keyword or surname [S271 @2026-12-11]. Use the library's **Search catalog** field with the title if known, or the locality and record type. For a compiled family history, also try the historical surname. The Genealogy Center collects beyond Indiana [S272 @2026-12-11]. If a catalogue hit has no readable copy, follow **Family History Archives** to the FamilySearch Digital Library and Internet Archive partnerships and search for the same edition [S273 @2026-12-11]. Log the catalogue holding and any readable copy separately.

**Run a separate locality-history search in the Allen County collection on Internet Archive.** Use the Genealogy Center's collection `allen_county` [S348 @2026-12-11]. In a metadata search, combine `collection:allen_county` with the historical locality or known title [S349 @2026-12-11]. According to the supplied transcript excerpt, the presenter suggests searching within the library's contributions for local histories [S345† @2026-12-11]. Record the collection restriction with the result. Keep an unrestricted Internet Archive search in the register as a separate pass.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The family-book metadata search sends the selected historical surname and book-type terms to Internet Archive. Use surnames of deceased people and answer the [privacy gate](../SKILL.md#privacy-gate) before submitting data about anyone who may be living.

**Find candidate family books in Internet Archive metadata before searching inside them.** Estes suggests pairing the surname with `genealogy` in the texts collection [S467 @2026-12-12]. In metadata search, use `SURNAME AND genealogy AND mediatype:texts`, substituting the historical surname [S474 @2026-12-12]. If that misses, drop `genealogy` and log the broader pass. Use the book's own text search for incidental mentions as in [section 4](#4-search-the-full-text-inside-candidate-books).

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Gutenberg catalogue search sends the book title and any author's name entered to Project Gutenberg. Use public titles and names of deceased writers. Answer the [privacy gate](../SKILL.md#privacy-gate) before submitting data about anyone who may be living.

**Check Project Gutenberg's own catalogue for an older locality book.** Estes points to Project Gutenberg as a source of digitised books [S271 @2026-12-11]. In **Advanced Search**, use **Title** and **Author** [S275 @2026-12-11]. Project Gutenberg focuses on works in the U.S. public domain, and its ebooks can omit the source edition's page numbers [S276 @2026-12-11]. Use a matching ebook as a reading copy and check a paginated copy when you need a print page citation.

**Check the separate Heritage Books PDF shop for a digital edition.** According to the transcript excerpt, the presenter describes a separate storefront [S205† @2026-12-11]. Follow **PDFs** from the main Heritage Books site to the PDF storefront and check the title there [S206 @2026-12-11]. If the storefront displays sample products, check the HeritageBooks.pdfs listings in Shop [S207 @2026-12-11], [S208 @2026-12-11]. Match the title and format on the listing and log the main store and PDF shop separately.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The reprint search sends the selected author, title or locality terms to Heritage Books. Use public bibliographic details and leave private research details out of the query.

**Check Heritage Books for a reprint before marking a title out of print.** According to the transcript excerpt, the presenter suggests checking the publisher's catalogue, including for Mid-Atlantic titles from earlier imprints [S375† @2026-12-12]. Browse **Back in Print** [S376 @2026-12-12]. For older DelMarVa Roots titles, also check **Imprint: Colonial Roots** [S377 @2026-12-12]. For a Family Line Publications citation, search the main catalogue by title and author. The Family History Library lists F. Edward Wright's *Colonial Families of Delaware* under Willow Bend Books and Family Line Publications [S378 @2026-12-12]. Heritage Books lists volume 1 under stock number `101-W9019` [S379 @2026-12-12]. Check the volume, edition and availability on the listing.

**Privacy gate:** <!-- privacy-gate: contact --> A family-history PDF inquiry sends the user's reply address and any sender name, with the public title and volume, to Stevenson Genealogy & Copy Center's designated reprint inbox. Leave private family details out and answer the [privacy gate](../SKILL.md#privacy-gate) before the user sends it.

**Check a former publisher's reprint notice for a PDF of an out-of-print family history.** Dyer points to Stevenson Genealogy & Copy Center's **Family History Reprints** page for *Richards Family History*, edited by Joseph Grant Stevenson [S561 @2026-12-12]. The notice lists volumes 1–4 and describes PDF requests for most listed histories [S562 @2026-12-12]. Have the user request the specified PDF volume through the posted reprint route if the publisher still displays the offer. Record delivery as pending until the volume arrives and you match its title page.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Higginson catalogue search sends the selected historical surname, locality or title terms to Higginson Book Company. Leave private research details out and answer the [privacy gate](../SKILL.md#privacy-gate) before submitting data about anyone who may be living.

**Search Higginson Book Company for a print-on-demand genealogy or local history.** Estes suggests searching by surname or keyword [S467 @2026-12-12]. Use the product search or browse **Genealogy & Family History** or **Local History** [S472 @2026-12-12]. Check the listing for the original title and whether the reprint covers the whole book. Some surname listings are extracts, such as the Lester booklet from *Early Friends Families of Upper Bucks* [S473 @2026-12-12]. Carry the original title into the digital-copy search before choosing a reprint.

**For another digital copy of a family or local history, browse the Brim-DeForest Library in American Ancestors' Digital Library & Archives.** Kenney points to the library's digitized books [S189 @2026-12-11]. Open **Family History Books** or **Local History Books** under that repository. Browse for the title even after a name search comes up empty. The library guide describes mostly unindexed material and lists both collections under member access [S190 @2026-12-11]. Record any restriction on the copy and continue to other holders for that edition.

**Use a bookseller listing to recover bibliographic clues for a scarce title.** At AbeBooks, try the full title, a distinctive title fragment and the author's name [S133 @2026-11-22]. Extract any author, edition and imprint details visible in the listing or title-page photographs. Carry those details back to a library catalogue and verify them against the copy you open [S132 @2026-11-22].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The bookseller availability search sends the public book title and any author name or edition identifier entered to BookFinder. A surname-only title search sends the selected historical surname to BookFinder. Leave private research details out and answer the [privacy gate](../SKILL.md#privacy-gate) before submitting data about anyone who may be living.

**Try BookFinder when an out-of-print county record book is needed and the user wants a copy for sale.** Estes points to it for out-of-print titles [S271 @2026-12-11]. Use the confirmed title to check multiple booksellers through its search [S274 @2026-12-11]. Match the listing's edition to the locality list or catalogue record and log it as a lead to a copy for sale.

**Have the user search BookFinder's title field by historical surname when the family-book title is unknown.** Estes suggests entering the surname as title text [S467 @2026-12-12], [S470 @2026-12-12], [S471 @2026-12-12]. Treat hits as title leads and check which family branch the book covers. If the title is known but no copy is offered, date the miss and have the user repeat the title search later if a copy is still wanted, as Estes suggests [S467 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The early-print search sends the public title or imprint terms and any signed-in session association to ProQuest or Gale. Use public bibliographic details. Answer the [privacy gate](../SKILL.md#privacy-gate) before sending personal data or using the user's institutional session.

**Choose the early-print collection by imprint year.** CompGen points to Early English Books Online (EEBO) [S325 @2026-12-11]. Search EEBO for early English printed works dated 1473–1700 [S326 @2026-12-11]. For imprints dated 1701–1800, check the user's library for access to Gale's Eighteenth Century Collections Online (ECCO) and search there [S327 @2026-12-11]. Log which collection and imprint you checked before drawing a conclusion from a miss.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The collection lookup sends the public title or author query to Internet Archive. Use published book details and leave private research details out. Answer the [privacy gate](../SKILL.md#privacy-gate) before submitting data about anyone who may be living.

**Check Books to Borrow for the needed edition.** CompGen points to the lending collection for digitised research books [S318 @2026-12-11]. Search the public title or author and open the matching item's access options [S319 @2026-12-11]. For a German-language example, Open Library links the 1982 edition of *Historische Familienforschung* to Internet Archive item `historischefamil0000unse` [S321 @2026-12-11]. Use the item's access label to decide whether it can be read or borrowed [S320 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A timed loan sends the selected item and links it to the user's account at Internet Archive. Registration sends the user's email address and any signup details to Internet Archive. Answer the [privacy gate](../SKILL.md#privacy-gate) before the user registers, borrows or checks out the item again.

**Have the user take the timed loan in their own account.** When the item offers **Borrow for 1 hour**, have the user sign in or register for a free account and choose that option [S318 @2026-12-11], [S320 @2026-12-11]. Read in BookReader. For more time, check the item out again if a copy is available. If the item also offers a 14-day loan, record that option separately [S319 @2026-12-11].

**Check a multi-volume work volume by volume.** Start with the catalogue's stated extent and search for the needed volume or part by number and individual title. Match each scan to its own title page. Log duplicates as additional copies of the same volume, and record which part is still missing from the holders checked [S148], [S134].

**For late-medieval Wesel, identify Roelen's study by series and part.** According to the search-result excerpt, CompGen points to Martin Wilhelm Roelen's *Studien zur Topographie und Bevölkerung Wesels im Spätmittelalter* [S289†]. Look for *Studien und Quellen zur Geschichte von Wesel*, no. 12, Wesel 1989–1990, in two printed parts [S290]. Include the series title because *Repertorien* no. 12 is a DVD of later tax rolls [S290]. Start with part I for the study of the town's layout and population and part II for the tax and muster lists and *Häuserbuch* [S291]. Both parts share ISBN `3-924380-07-4`, so verify the part number even on an ISBN match [S292].

**Privacy gate:** <!-- privacy-gate: contact --> A Wesel book inquiry sends the user's name and reply address, the book title, and the requested part numbers to Stadtarchiv Wesel staff. Leave out personal research details and answer the [privacy gate](../SKILL.md#privacy-gate) before the user sends it.

**Have the user ask Stadtarchiv Wesel about the availability of the specified parts.** Use the order contact in the archive's publication list [S290 @2026-12-11] and confirm the email address against the archive directory [S293 @2026-12-11].

**For Finnish almanacs, choose the National Library collection by the year of the issue.** For an issue before 1810, start at *Almanakat* under Swedish Era Literature in Books [S149 @2026-11-22], [S150 @2026-11-22]. For later issues, start at *Almanakat ja kalenterit* under Journals [S151 @2026-11-22]. Open the collection's online-material link and check the individual issue's access. Check the Almanac Office guide for Helsinki-horizon issues and distinguish free online reading from on-site access [S152 @2026-11-22].

**Treat each platform's statement as that platform's own knowledge only:**

- **Check the book's viewing options separately from its purchase options.** Google Books showed “No eBook available” for a 1964 volume on Henry Martin Tanner of Joseph City, Arizona. A search by name and place located a complete downloadable copy at FamilySearch Books [S6], [S15]. Record the holding and the extent actually visible at each host.
- **Google Books "preview" or "snippet"** is that platform's access level only. Look up the same book at Internet Archive or HathiTrust [S11].

- **Check the HathiTrust volume's rights and download options [S67 @2026-11-19].** Anyone can read a public-domain Full View item. Visitors can download unrestricted public-domain volumes in full, including many scanned by Internet Archive and items released under Creative Commons. For vendor-restricted scans, visitors can download single pages. Users signed in through a member library can download full public-domain volumes [S67 @2026-11-19]. A member login alone does not open a search-only copyrighted volume for ordinary reading [S67 @2026-11-19].
  - Check the place and date of publication and the item's rights code. HathiTrust's 2026 guidance treats U.S. publications through 1930 and non-U.S. publications through 1900 as public domain. For non-U.S. publications from 1901 through 1930, its default full-view access applies from a U.S. IP address. For 1931 and later it generally treats the item as in copyright, subject to the individual volume's rights. Recheck the current thresholds when repeating a search [S29 @2026-11-19]. The code `pdus` restricts full view to a U.S. IP address, and `icus` to locations outside the U.S. [S30 @2026-11-19].
  - To find volumes outside the default viewable set, choose All Items under Item Viewability [S31 @2026-11-19]. The Bibliographic API documents `usRightsString` as the U.S. user's view. Check the volume page from your own location before recording access [S32 @2026-11-19].

  Google digitised most HathiTrust content, so check Google Books for a locked item, as the presenter does [S7 @2026-11-08]. Google Books also decides what a reader may view from the reader's country and IP address [S33 @2026-11-08].
- **A FamilySearch access-restriction message** (such as "not authorized to view") means the book is restricted, not missing. FamilySearch gives each book one of three access levels, shown in its search result and in the Access Level filter [S34 @2026-11-08]:
  - **Available Online:** searched and viewed online; it can be downloaded and printed [S35 @2026-11-08].
  - **Protected (search only):** searched online, generally not viewable. One current help article says it cannot be viewed; another says it can be viewed but not printed or downloaded [S34 @2026-11-08], [S35 @2026-11-08]. Do not claim that it can be viewed.
  - **Viewable in Library:** searched online and viewed only on site ("from a Family Search Center or Library", in the help's words), without printing or downloading [S34 @2026-11-08], [S35 @2026-11-08].

  Affiliate libraries do not get restricted Books images [S36]. Read the level on the book's search result and confirm that book's access with FamilySearch or the center before you plan a visit. The presenter adds that a "not authorized to view" message can also mean the book's limit on simultaneous viewers has been reached [S6]. Record the exact restriction message you saw.

**Record a view level for each holder checked:** full view or "read", snippet, preview, timed loan, restricted/on-site, or catalogue only. Note which copy and edition you actually read, and the country you searched from.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The visit search sends the city chosen by the user to WorldCat. Use a public destination city and leave out home addresses and device location.

**For an in-person visit, centre the WorldCat holdings search on a city the user can visit.** Use that public city name in the location setting [S102 @2026-11-21]. In **Find a Copy at a Library**, match the edition and compare the distances shown for featured libraries. Check **All libraries** for additional holders when available [S103 @2026-11-21]. According to the episode transcript, Morton used a city-based search to locate a copy she could visit [S99† @2026-11-21].

**Check visitor access separately from lending at a seminary library.** Read the holding library's guest policy and opening hours before planning an on-site consultation. Saint Charles Borromeo Seminary's library allows visitors and lists separate borrowing eligibility [S104 @2026-11-21]. According to the episode transcript, Morton consulted a WorldCat holding on-site at a private seminary [S99† @2026-11-21].

**Privacy gate:** <!-- privacy-gate: request --> An EOD digitisation request sends the public book title and holding identifier and the user's email address and any required contact details to the holding library or its EOD order service. Leave personal research details out and answer the [privacy gate](../SKILL.md#privacy-gate) before the user submits the request.

**Check EOD digitisation before planning a visit for an on-site-only book.** Use the participating library's rules to check copyright and scanning eligibility for the edition [S389 @2026-12-12], [S390 @2026-12-12]. When the copy is eligible and you find no existing scan, have the user request an EOD scan of that edition [S388 @2026-12-12], [S390 @2026-12-12]. Have the user check the library's quote before confirming the order [S390 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: request --> A loan or page-copy request sends the book's title, call number and pages, and the name of any person it mentions, to library staff (the user's own library for a loan, the holding library for page copies). An index lookup sends the title and identifying search details to the holding library's staff. Before a request names a person or asks staff to search for one, answer the [privacy gate](../SKILL.md#privacy-gate) for that person, who may be living.

**For a book held only on paper, record whether the holding copy lends.** Read the holding library's lending rule before you list interlibrary loan as the route. Allen County Public Library, for example, excludes reference materials and rare or unique materials from interlibrary loan, and its Genealogy department lends nothing but offers copying services [S50 @2026-11-16]. Where the copy does not lend, record a request for copies of the pages you need as the follow-up route. The user sends any loan or copy request, including the interlibrary loan in [section 8](#8-treat-snippets-incidental-mentions-and-transcriptions-as-leads). Draft it with the title, call number and pages only.

**For an indexed work with an unknown page number, check the holding department's lookup policy.** Look for reference, local history or genealogy services at the holding library. If it offers lookups, draft a targeted index lookup for the user to send with the title, volume or edition, call number and the minimum name or date needed. St. Louis County Library accepts requests identifying an indexed source [S105 @2026-11-21]. According to the episode transcript, Morton suggests watching the holdings for these departments and describes asking for a lookup in an obituary index [S99† @2026-11-21].

**Privacy gate:** <!-- privacy-gate: request --> The Finnish acquisition proposal sends the user's name, email address, library card number and affiliation, along with public book details and the rationale, to Kansalliskirjasto staff. Keep private research details out and answer the [privacy gate](../SKILL.md#privacy-gate) before the user submits it.

**Use the National Library of Finland's acquisition proposal for a printed book missing from its collection.** If the user needs the book quickly, check the library's interlibrary loan service [S539 @2026-12-12]. Otherwise, draft the acquisition proposal with the exact title, author, edition details and a short rationale for the user to submit [S540 @2026-12-12]. Kyläkoski recommends giving reasons for the acquisition based on her own proposal [S538 @2026-12-12]. The user can request the first reservation on the form. Log the proposal as pending until the library confirms the outcome [S540 @2026-12-12].

**For a family account of U.S.–Canadian migration, check Allen County Public Library's Family Resources.** The article suggests Allen County Public Library, according to its search-result extract [S75† @2026-11-20]. Open **Family Resources** from the Genealogy Center's Research Resources and check for a submitted family history or file even if a published-title search found nothing [S76 @2026-11-20]. Record the account and the places it actually covers.

**Check the item-level listing for a printed yizkor edition.** The JewishGen Press listing for *Memorial Book of David-Horodok* identifies *Sefer zikaron Dawidgrodek* as the original and specifies a 516-page hardcover translation [S572] [S573]. Match language, edition and format on the particular listing. Kestenbaum’s Auction 32, lot 186, lists two Babroisk volumes in a mixed lot [S574]. Use the listing as a title lead and check each volume’s title page for language and imprint. Confirm access to the individual copy separately.

## 6. Open the copy and cite the real host

**Verify a claimed digital copy.** A result advertising a free copy of the 1964 Tanner book led to advertisements [S6]. Open the title page and the relevant printed page. If neither is available, record the listing as a lead and try a library holding.

In an accessible Ancestry compiled family history, use the filmstrip or left and right arrow keys where available to read the surrounding pages and follow the entry to its end. Confirm the edition on the title page. Record each detail’s printed page if numbered and keep the viewer image number separately. [S591 @2026-12-22]

**Identify the Litteraturbanken format before interpreting a search or copying a page number.** Searchable e-texts are proofread, and searchable facsimiles use OCR [S329 @2026-12-11]. For a Fraktur facsimile, use the contents and page images to inspect the relevant span after an OCR miss. Lewenhaupt's *Karl XII:s officerare* has a facsimile viewer with both controls [S330 @2026-12-11]. For a numbered e-text such as Geijer's *Minnen* [S331 @2026-12-11], match the edition and the passage to the printed page in a scan before citing a print locator. Kyläkoski used that comparison for Geijer [S328 @2026-12-11].

**Match the physical features your question needs to the copy you choose.** For a map, plate or foldout cited in the text, check the physical description and any accompanying-material field, then locate it in the actual scan or holding copy [S134]. Compare its locator with the edition cited. A reprint can serve a text lookup if the needed passage is present. For missing supplements, check another copy for the specific item [S132].

**Use an aggregator hit to find the host institution's item, then cite that host:**

- DPLA collects other institutions' metadata and does not hold the objects. Follow the hit to the host's item page for the object, its rights and download options [S7].
- On Internet Archive, compare the date range, volume and sponsor for near-identical titles. When the sponsor field names a library such as Allen County Public Library, use its catalogue or collection index to identify the right item, then match its details back to the scan [S14].

Record both the aggregator locator and the host or sponsor locator.

**Inspect an accessible library copy for handwritten annotations, corrections and inserted material even when you have read another copy of the edition.** UVA's Book Traces account documents such copy-specific additions [S51]. Cite the particular holding copy and page or insertion, and distinguish its printed text from later handwriting. Determine who wrote a note before attributing it to the donor or author [S55].

**Check a reprint's front and back matter for added indexes, corrections and additions.** Search any added index and cite the edition and section that supplied the hit. Compare a correction with the original and record the source named for it. The Genealogical Publishing Company editions of *History and Genealogy of the Families of Old Fairfield* and *Kentucky Soldiers of the War of 1812* illustrate added corrections and an added index, respectively [S118], [S119]. According to the chapter transcript, Jacobus also describes reprints made from annotated copies [S112†]. If copied handwriting appears in a reprint, identify it as an annotation and look for the source copy.

**Check an author's separately published follow-up for revisions to an earlier work.** For Paavali Juusten's arms or descendants, use Kyläkoski's lead to Porthan's *Anmärkning* on Juusten's nobility and descendants (look for *Juustens Adelskap och efterkommande*) in *Opera selecta*, volume 5 (1873) [S455], [S457]. Compare the 1782 follow-up [S456] with the 1775 dissertation on Juusten's Russian embassy [S458]. Record which text supplies each assertion and cite the edition you actually read.

**For the Riggs pursuit in *Bell County: A Reprinted History*, look for the passage in the county section of the 1893 original.** Elder describes the 1990 Newhouse printing as a reprint of *A Memorial and Biographical History of McLennan, Falls, Bell and Coryell Counties, Texas* [S230 @2026-12-11]. Her published draft gives p. 40 in that reprint [S230 @2026-12-11]. In The Portal to Texas History scan, confirm the Lewis Publishing Company imprint and 1893 date on the title page [S233 @2026-12-11]. Start with the Bell County **Settlement** section at printed p. 218 [S234 @2026-12-11]. Match the passage by wording and record the printed page of each edition you read. Count a matching passage as one account.

**Record the Heritage Books edition of Horace A. Keach's *Burrillville* as a retypeset edition.** According to the transcript excerpt, the presenter describes the retyping [S212† @2026-12-11]. Use Patricia A. Mehrtens's added index for names, places and subjects [S219 @2026-12-11]. To cite the 1856 edition, locate the passage by its heading or wording in Internet Archive item `burrillvilleasit00keac` and take the page number from that copy [S220 @2026-12-11].

**Search for a separate reprint when you have a reference to a periodical or printed archives volume.** Try the article or record-set title with the parent publication and the reprint publisher. Check the reprint's contents and citation to the original. For *The Pennsylvania Magazine of History and Biography*, check *Genealogies of Pennsylvania Families* [S120]. For Virginia land entries and Pennsylvania donation lands, check William Henry Egle's *Virginia Claims to Land in Western Pennsylvania Published with an Account of the Donation Lands of Pennsylvania*, the Clearfield reprint of two *Pennsylvania Archives* excerpts [S131]. According to the chapter transcript, Jacobus describes separate reprints of previously published records [S112†].

**Privacy gate:** <!-- privacy-gate: third-party-tool, link --> Typing a profile name gives that term to Ancestry, and saving links the book image to the selected tree and person. Check the image’s reuse terms and who can see the tree. Clear that audience and any living people named on the page through the [privacy gate](../SKILL.md#privacy-gate) before entering a name or saving.

**Save a book image to a verified profile only when the supported option is present.** For an approved attachment, use the image’s **Save** control and the option to save to a person in your tree. Select the intended tree and verified person, then check the resulting citation and image in that profile. Use a local citation when the book viewer offers no attachment route. Keep the printed page number alongside the viewer locator. [S568 @2026-12-20]

## 7. Search photographs and other non-text items through their descriptions

Photographs, plates and other items without searchable text can be found only through the descriptions written for them. Ohio Memory searches both OCR text and the descriptive metadata its partners add. A presenter from Ohio Memory gave two tips for that site [S13]:

- use keywords and place names from the item's own period;
- if the "exclude full text sources" box is on the home page, tick it so newspaper OCR hits don't bury these items.

**Browse the illustrations in a county history or a town's anniversary book.** According to the author's search-result excerpt, county histories and commemorative books are places to look for photographs [S77†]. Search library and historical society catalogues for the place with `history`, `centennial` or `bicentennial` [S78], [S79]. Once you have the book, browse its plates and captions even when the name search is empty. Record the edition, page or plate and the exact caption. Use a person's recognition only as their attributed claim. Facial resemblance carries no weight for identity.

**Choose Wijnblad's book by the kind of drawing you need.** Kyläkoski points to two 1765 titles for estate plans [S382]. *General planer til fem sätesgårdar* and *Tilökning af General-planer til tio sätesgårdar* cover different estates. Use Hebbe's entries 223–224 to choose which set of plates to open [S383]. Use *Beskrifning, huru allmogens bygnader* (1766) for model rural buildings in stone or timber [S384]. Compare individual plates before treating a drawing in the 1766 book as a reprint of an estate plan.

**Search KB Digitalt for historical illustrations, portraits and catalogued texts from Sweden's National Library.** Query the historical place and compare matches in the title (**Titel**) and subject (**Ämne**) fields. When an item credits a deceased creator (**Upphov**), run that name on its own as a separate search [S173 @2026-11-23], [S174 @2026-11-23]. Log these queries as metadata searches. According to the blog excerpt, the author compared fields for `Finland` and suggests `Sveaborg` for eighteenth-century imagery [S172† @2026-11-23]. Check the date and Regina ID on each `Sveaborg` hit to distinguish records with the same title [S175 @2026-11-23].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Swedish Era Literature lookup sends words from the published title, which may name historical people, to Finland's Digi service (Kansalliskirjasto). Use public title words and leave private research details out of the query.

**Check Finnish digital holdings for a Swedish-era poem or decree found in KB Digitalt's `Finland` results.** In the National Library of Finland's Swedish Era Literature collection in Digi, check *Henkilökirjallisuus* for occasional poems or *Asetukset* for decrees [S380 @2026-12-12], [S381 @2026-12-12]. Search by words from the printed title and compare the title and original imprint in both copies. Keep a miss bounded to the digitised portion you checked. According to the blog excerpt, Kyläkoski found the same prints in Finnish digital holdings in spot checks [S172† @2026-12-12].

## 8. Treat snippets, incidental mentions and transcriptions as leads

**Check which version supplies an edited chapter epigraph.** According to the supplied transcript excerpt, Hell describes using Abraham Idaña's observations to open chapters [S548†]. The introduction to Hell's *Verloren wereld in de Amstelbocht* says that Teensma's Dutch translations were corrected where needed and sometimes shortened for the book [S549]. To check whether a passage appears among the 1977 fragments, use B. N. Teensma's *Fragmenten uit het Amsterdamse convoluut van Abraham Idaña*, *Studia Rosenthaliana* 11(2), pp. 127–156 [S550]. Cite the wording to the version and page you actually read. Check the Spanish text when an inference depends on Idaña's exact phrasing.

**Use a snippet for triage, not for facts.** A snippet shows only the search term in context on its page. It can tell you which book and page are worth chasing [S6], [S15]. Before you record any fact, find a complete copy and read the whole entry.

**Keep an incidental mention as a candidate.** A presenter warns against copying a surname book into a family file without first verifying that the people are actually related [S12]. Pass identity questions to evidence/proof judgment.

**Read each witness under their own heading in an edited collection of accounts.** For the 11 June 1843 Nauvoo Temple Stand discourse, use Dyer's lead to the Religious Studies Center text of the 1980 edition of *The Words of Joseph Smith* [S520 @2026-12-12], [S521 @2026-12-12]. Open **Levi Richards Diary** for the reported remarks and attribute note 43's assessment of the First Vision reference to the editors. Under **Willard Richards Diary**, read the personal entry for the same date, which records that Smith preached. Use note 1 to distinguish Willard's personal diary from the journal he kept for Smith [S522 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The printed-life search sends a deceased subject's public religious name and historical locality to the book catalogue searched. Keep other identifying research details out.

**Look for a printed life when a death entry gives a religious name and leaves the birth identity open.** Search under the religious name and parish. According to the community post excerpt, the Kolupanovo case points to a printed life with a proposed birth identity [S501†]. Open Surikov's 1911 *Жизнеописание подвижницы* and look for the passage giving `Евдокия` as the baptismal name and the title's claim that she was a Princess Vyazemskaya and a lady-in-waiting to Catherine II [S502]. Record the name and roles as Surikov's claims and verify each against independent records before identifying the person.

**Check a compiled child list against the court-recorded will.** Compare every claimed child with the will's wording and record names found only in the book or only in the will. Resolve discrepancies before carrying a relationship forward. According to the supplied interview excerpt, Carter found that Miller's summary includes Thomas and omits Samuel, whom Carter lists from Anne Carter's recorded will [S482†], [S483], [S484].

**Trace the salmon-clause story through the published accounts before assigning a term to an apprentice's indenture.** According to the blog excerpt, Kyläkoski points to Thomas Nadauld Brushfield's *The Salmon Clause in the Indentures of Apprentices* [S394† @2026-12-12]. Open Google Books record `yAwsAAAAYAAJ` for the offprint [S395 @2026-12-12]. For the journal article, use the *Journal of the Chester Archaeological Society*, new series, vol. 6, part 1 (1897), pp. 5–35 [S396 @2026-12-12].

In Thomas Fuller's *The History of the Worthies of England* (1662), read **Salmons** under Herefordshire and record the clause as hearsay about Scottish servants [S397]. Leave a particular apprentice's terms open until a record gives them.

**For documents behind a Boonesborough account, open the appendix of George W. Ranck's *Boonesborough* (1901).** Diana Elder points to the appendix's document transcriptions [S261 @2026-12-11]. Open Internet Archive item `boonesboroughits00ranc` [S262 @2026-12-11] and use the appendix's own contents to choose a document. For the July 1776 captivity, start with appendix X, pp. 249–250, which prints an extract of John Floyd's letter to William Preston [S263 @2026-12-11]. Record the letter and Ranck's narrative with their respective authors and pages.

**Privacy gate:** <!-- privacy-gate: request --> An interlibrary loan sends the book's title and call number, and the name of any person the request mentions, to staff at the user's own library and the lending library. If it names a person, who may be living, or asks staff to search for one, answer the [privacy gate](../SKILL.md#privacy-gate) for that person before the user sends it.

**Trace a transcription back to its original record.** For example, a transcribed probate record found in a book should lead you to the original probate record. If the book itself is held only on paper elsewhere, request it through interlibrary loan [S10].

## 9. Close with a book-discovery register

Return one register containing:

- **For each tool:** its search type (catalogue, full text, or unknown if untested) and the result of any body-text test, the exact queries, the classification ranges browsed, and the hits and misses.
- **For each holder:** the title searched, the record identifiers, and the view level or restriction message.
- **For each copy read:** its edition, copy, page and image locator, plus host and aggregator locators.
- **Candidate mentions** still to verify.
- **Follow-up routes**, such as interlibrary loan or the original record behind a transcription.
- **Holders or ranges not checked**, listed separately.

A miss is only a miss for that tool, query and range. It never establishes that the book doesn't exist or isn't held.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Saving or following a list sends the user's account association, selected titles or list identifier, and any supplied list name or description to WorldCat. Use public bibliographic details only, leave living people's details out, and answer the [privacy gate](../SKILL.md#privacy-gate) before any account action sends personal data.

**Save titles to a private WorldCat list when the user chooses account-based tracking.** In a personal account, use **Add item to list** and verify **Private** before saving. A public list is visible to WorldCat visitors [S106 @2026-11-21]. According to the episode transcript, Morton suggests grouping books by topic [S99† @2026-11-21].

**Follow the public list if the user wants to revisit it and their account offers that control.** OCLC documents access to followed lists from the user profile [S108 @2026-11-21]. Keep the list locator in the register for later checks.

---
id: "portuguese-parish-civil-register-recovery"
title: "Recover a Portuguese ancestor in the parish and civil registers of mainland Portugal, the Azores and Madeira"
summary: "Find a baptism, marriage or death in mainland Portugal, the Azores or Madeira in the parish books or the civil register."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "PORTUGUESE-PARISH-CIVIL-REGISTER-RECOVERY-01", "text": "Use it before you treat Portuguese records like Spanish or Hispanic ones. That mistake leads to four failures: searching a civil register that did not cover the person, looking in the wrong archive, reading the first surname as the father's, and calling a book missing when another archive holds it."}]
handoff: []
checked: "2026-10-23"
checked_basis: "checked on 2026-10-23"
capabilities: {"browse": ["record catalogues and original images", "MyHeritage district indexes"], "local_script": [], "extensions": [], "data_transfer": ["request", "third-party-tool"], "contact": []}
router: {"section": "Western Europe", "group": "Spain, Portugal and Andorra", "order": 1540}
---

# Recover a Portuguese ancestor in the parish and civil registers of mainland Portugal, the Azores and Madeira

Use this recipe to find a baptism, marriage or death in mainland Portugal, the Azores or Madeira, in the parish books or the civil register. Use it before you treat Portuguese records like Spanish or Hispanic ones. That mistake leads to four failures: searching a civil register that did not cover the person, looking in the wrong archive, reading the first surname as the father's, and calling a book missing when another archive holds it. Brazil is out of scope. So are Portuguese-Jewish communities abroad; for Amsterdam, use [Amsterdam archival record recovery](amsterdam-archival-record-recovery.md).

It covers the choice of register, who holds the books, tombo.pt, the separate series, what each period recorded, name order and an emigrant's parish. Link out for the shared steps:

- **Parish original versus diocesan copy, dispensations and online misses as coverage gaps:** [Catholic parish and diocesan record recovery](catholic-parish-diocesan-record-recovery.md).
- **Baptism date versus birth date, adult baptism, devotional name prefixes and the family sweep:** [Hispanic Catholic register recovery](hispanic-catholic-register-recovery.md). Do not use its surname order for Portugal (step 6 here).
- **FamilySearch Catalog, film and DGS mechanics and browsing unindexed images:** [FamilySearch practical workflows](familysearch-practical-record-workflows.md).
- **The U.S. arrival and naturalization side of an emigrant:** [U.S. immigration search recovery](usa-immigration-search-recovery.md).
- **Identity rulings and same-named people:** [evidence/proof judgment](evidence-proof-judgment.md).

## Contents

- Inputs to gather first
- 1\. Choose the register by date and religion
- 2\. Find who holds the book before you search
- 3\. Use tombo.pt as a list of books, not as an archive
- 4\. Search the marriage-process file and other series separately
- 5\. Read the fields and extra details in each period
- 6\. Build the name in Portuguese order
- 7\. Find the parish of an emigrant
- Close with a register packet

## Inputs to gather first

Gather these before searching:

- the event type and approximate year
- whether the person may not have been Catholic
- the district (or, in the Azores, the island), the municipality (concelho) and the parish (freguesia), each as named at the date of the event
- every name form seen so far, with the record it came from
- for an emigrant, the departure years and any destination record that names a place

## 1. Choose the register by date and religion

**Privacy gate:** <!-- privacy-gate: request --> A request to a diocese or a parish for a church entry after 1911, as described below, sends the names and dates of people who may be living; answer the privacy gate in `SKILL.md` before you send it.

- **Before 1911, look for a Catholic's events in the parish books, not in a civil register.** The decree of 16 May 1832 began a civil registry and gave non-Catholics the right to register. The decree of 28 November 1878 then gave parish priests the registration of most of the population. It left municipal administrators only the non-Catholic minority's registrations, and this lasted until the end of the monarchy [S5], [S12]. Between 1878 and 1911, a Catholic's event therefore normally has no civil entry. Do not record its absence as a gap [S1], [S5]. The earlier civil registry, from 1832 to 1878, never worked well [S5]. Treat any civil book from those years as a bonus, not as a series you should expect.
- **Do not use Napoleonic or Latin American start dates.** One presenter ties Portuguese civil registration to Napoleon [S2]. Portuguese sources date it from the 1832 and 1878 decrees above [S5], [S12].
- **For a non-Catholic event before 1911, or an 1830s civil entry, search the municipal administration's books.** tombo.pt lists them under an *Administração do Concelho* fonds. Only some years may survive. Elvas, for example, shows births for 1834–1836 and 1910–1911, and marriages for 1834–1836 and 1898–1911 [S10].
- **From 1911, search the civil register first.** The Civil Registry Code of 18 February 1911 made civil registration compulsory for everyone and gave it priority over the church record [S5]. For an event in 1911 itself, search both registers. Parish books continued after 1911, but those later books are held by the diocesan archive or the parish, not by the state archives [S5]. Ask the diocese or the parish for a church entry after 1911.
- **From the 1940 Concordat, also search the transcription books.** A Catholic marriage was then copied from the parish record into the civil register of that parish's area [S5]. In the civil registry fonds these copies form their own series, for example "Transcrições de casamento" in Braga [S10]. Search that series as well as the ordinary marriage books.
- **Do not take 1563 as the first year of every register type.**
  - The Lisbon diocesan constitution of 25 August 1536 already required baptism entries in its area.
  - The Council of Trent session of 11 November 1563 made marriage and baptism registers general.
  - The Roman Ritual of 17 June 1614 added deaths [S5].

  One presenter and the FamilySearch Wiki give 1562 for Trent [S2], [S11]. Use the decree dates above. Take each parish's first year from its own list of books.

**Check the day against each 1911 death book.** For Santa Marinha, Vila Nova de Gaia, tombo.pt lists parish death book PT/ADPRT/PRQ/PVNG16/003/0072 from 1 January through 29 March 1911. The separate *Administração do Concelho* death book, PT/ADPRT/AC/ACVNG/003/0002, ends on 28 March [S51 @2026-12-19] [S52 @2026-12-19]. For 29 March 1911, start with the parish book and record that the date is outside the municipal book’s listed range. From 30 March onward, the date is outside the listed range of both books. If a volume may contain the event, inspect its boundary entries before ruling it out and search both the applicable civil series and the parish register covering the date.

**Search forward from a First Republic gap.** If the family drops out of the records during the First Republic (1910–1926) [S35], look for the family's later baptisms, marriages and burials in the Catholic parish registers [S34]. Check the date span of each parish series and include books from after 1926 where they survive [S36]. Use the later entries as leads back to the gap.

## 2. Find who holds the book before you search

**Privacy gate:** <!-- privacy-gate: request --> A certificate (certidão) ordered for an entry still inside its threshold (the last step in this list) names people who may be living; answer the privacy gate in `SKILL.md` before you order it.

- **Treat most pre-1911 parish books as state archive holdings.** In 1911 the parish books were handed over for the new civil registry offices. They now sit on district-archive shelves [S5], and some were lost in the transfer [S11]. They are spread over 26 archives, each with its own website: 1 national, 17 district, 4 regional, 3 municipal and 1 diocesan [S6].
- **Check these exceptions before you call a book missing** [S6]:
  - **Diocese of Lamego:** most of its parish books were never handed to the state and are in the Diocesan Museum and Archive of Lamego [S6]. The Viseu district archive holds some books for the same parishes; for Almacave, for example, the diocesan archive lists books for 1565–1911 and the Viseu archive books for 1837–1898 [S19]. Search both, book by book and year by year.
  - **Elvas:** one account places the books of the former Diocese of Elvas (abolished in 1881) in the Historic Archive of Elvas [S6]. The Portalegre district archive nevertheless lists parish fonds for the Elvas parishes and publishes the Diocese of Elvas marriage-process files [S20], [S21]. Search the Portalegre district archive and the Elvas municipal archive before you call an Elvas book missing.
  - **Lisbon:** the Lisbon District Archive became part of the Torre do Tombo National Archive again on 16 May 2012. Pre-1860 books for Beja, Bragança, Castelo Branco, Faro, Guarda, Santarém and Vila Real can be in the Lisbon collection, because those districts' archives never received them. For those seven districts, search both the district archive and the Torre do Tombo [S11].
  - **Coimbra:** the district archive is an annex of the University Archive.
  - **Books never handed over:** some books stayed with parish priests whose predecessors refused to hand them over in 1911. Others are in private hands.
- **Braga's books open in the University of Minho archive's own catalogue,** pesquisa.adb.uminho.pt [S10]. Do not assume that one national catalogue covers every district.
- **In the Azores, choose the archive by island.** There are three regional archives, one for each former island district [S6]:
  - **Ponta Delgada:** São Miguel and Santa Maria.
  - **Angra do Heroísmo:** Terceira, São Jorge and Graciosa.
  - **Horta:** Faial, Pico, Flores and Corvo.

  The three archives publish their parish registers on one site, the Centro de Conhecimento dos Açores [S6]. Passport registers follow the same split by island [S15], [S10].
- **In Madeira, search the name indexes first.** Madeira's regional archive is the Arquivo Regional e Biblioteca Pública da Madeira [S6]. A 2022 FamilySearch class reported name indexes for marriages 1539–1962, baptisms 1860–1911 and passports 1860–1975 [S16]. Most mainland books are browsed by parish instead [S11], [S8].
- **Expect civil books to move on a schedule.** Article 15 of Decree-Law 324/2007 sends a digitized register book to the national archives authority once its last entry is more than 30 years old for deaths, more than 50 years for marriages, and more than 100 years for all other books, births included [S5], [S12]. A 1950 marriage can therefore already be in an archive while a 1950 birth is still at the civil registry office (conservatória). For each civil entry, record whether its book has passed its threshold. Check both custodians before you call it missing.
- **Inside the threshold, order a certificate (certidão).** The Civil Online service says anyone may request a birth, marriage or death certificate, either their own or another person's [S17]. The FamilySearch Wiki warns that privacy rules may still require proof of relationship [S12]. Record any refusal as an access state, not as an absent record.

**Find other Guimarães parish books through the municipal index.** Use the *Paroquial* section of the Arquivo Municipal Alfredo Pimenta’s *Índice de Arquivos* to select the historical parish fonds. Within it, use the baptism, marriage or death series and event year to identify the book reference [S65 @2026-12-19].

## 3. Use tombo.pt as a list of books, not as an archive

- **Do not cite tombo.pt as the national archive.** One author runs it privately, without any tie to the archives [S7 @2026-11-08]. It holds no images; every book opens on its holding archive's site [S8 @2026-11-08]. One presenter calls it the Torre do Tombo's website [S2 @2026-11-08], and a genealogy firm describes it as holding record sets [S1 @2026-11-08]. Both are wrong. Cite the holding archive and its reference code.
- **Look under the level that kept the record.** Church books are listed under the civil parish (freguesia), civil registration under the municipality (concelho), and passports under the district [S16 @2026-11-08]. Browse district, then municipality, then parish. In the Azores, choose the island first [S8 @2026-11-08].
- **Search the historical parish name.** tombo.pt lists parishes that no longer exist [S8 @2026-11-08]. A modern "União das Freguesias de X e Y" is a merger made under Law 11-A/2013 (a Leiria council proposal; only the opening section was read) [S18 @2026-11-08]. Search each former parish under its own name.
- **Read a title without a link as "exists, not online".** Use the book's contact link to ask its archive [S8 @2026-11-08]. Portugal's National Archives put a condition marker on each document, and one rated red is withheld from both reading-room use and digitization [S3 @2026-11-08]. Record such a book as withheld for condition, never as missing.
- **Read the holding archive on every row.** Some books are held by an archive outside their own district [S7 @2026-11-08], so one parish page can mix books from several archives. For example, a Braga-district parish lists its 1593–1911 books at the Braga archive and a second set of yearly books for 1886–1911 at the Viana do Castelo archive [S22 @2026-11-08]. Record each set as its own holding with its own locator. Then use the Catholic holdings recipe to compare them.
- **Do not stop at FamilySearch.** Images appear first on the district archive's site and reach FamilySearch later, and tombo.pt links to books that FamilySearch does not have [S11 @2026-11-08]. The FamilySearch indexes (Portugal Baptisms 1570–1910, Marriages 1670–1910 [S23 @2026-11-08], Deaths 1640–1910) cover only some localities [S11 @2026-11-08]. Treat a miss in them as a possible coverage gap, not as proof that no record exists.
- **If a book is on no online list,** check the national archive's 1993 two-volume *Inventário Colectivo dos Registos Paroquiais*. It names the holding archive for each parish's books (FamilySearch Library book 946.9 A3i) [S11 @2026-11-08].

For a parish with a community index, use Genealogia FB’s district and island directory to reach its inventory. Match the municipality, parish, event type and year before opening the linked index. Carry the event label and any book reference into the holding catalogue, then verify the index hit in the register. A linked index can cover fewer years than the book. [S44]

For Rebordelo in Vinhais, follow the Bragança directory’s Rebordelo note to the local book inventory. Its 1870 marriage row identifies Arquivo Distrital de Bragança book PT/ADBGC/PRQ/VNH36/002/00011. For baptisms dated 1623–1629, the same inventory points to parish book 3, labelled for the Confraria de São Venâncio in 1763. The Bragança index describes these early baptisms as a copy. Follow the early-baptism link to the leaves and check for signs of copying before citing an entry as contemporary. [S45], [S46]

**Deaths on 1 November 1755.** Choose the parish before you search. For Nossa Senhora do Monte da Caparica in Almada, start with the death book PT/ADSTB/PRQ/PALM02/003/00010. Isabella Baltar’s index places the first earthquake-day entry at folio 99, image 108. Use the folio to find the entry and check its date and wording in the book. [S40] [S41]

For Nossa Senhora da Anunciada in Setúbal, read the earthquake list at folios 1–3v of PT/ADSTB/PRQ/PSTB01/003/00002. The book listing starts on 8 November, but the archive identifies people who died on 1 November on those opening folios. When a register starts soon after a disaster, check the opening leaves for an earlier event date before excluding the book. [S42] [S43]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Clear the [privacy gate](../SKILL.md#privacy-gate) before submitting any relative’s name in a Guimarães catalogue query. The Arquivo Municipal Alfredo Pimenta receives the name and any accompanying dates and places. Browse by parish and approximate year while the name query is pending.

**Search a Guimarães baptism by a relative.** Genealogia FB reported searching for a parent or grandparent in the Arquivo Municipal Alfredo Pimenta’s catalogue in 2014 [S49]. Before using that method after a miss by the child’s name, check whether catalogue descriptions or index guidance show relative-name coverage for the target parish and year. If that field is searchable and the query has cleared the privacy gate, try the relative’s name with any supported place and date filters. Verify a hit in the parish book and record its reference and folio. Browse the relevant books if the catalogue only describes volumes, the indexing scope is unclear, or the relative-name query returns no match.

For São Miguel de Creixomil, start with the municipal parish fonds PT/AMAP/PRQ/PGMR13. Its description covers 18 August 1581 through 30 March 1911. Check the date range of the baptism book within the fonds for the target year [S50 @2026-12-19].

### Read the limits of community indexes

**Check both indexes when the book type or boundary year overlaps.** For a Mogofores marriage in 1600–1729, check the marriage-book index and the separate index of marriages found in the baptism book. For a Sangalhos baptism in 1657, check both published parts, 1574–1657 and 1657–1669 [S53]. Carry the book type and locator from the matching index to the original entry.

**Distinguish a book index from an entry index.** At Arões, Vale de Cambra, use the baptism-book index to find where a year begins in the linked volume. Use the separate entry index when it covers the target. For example, the publisher points to book 43 for baptisms from 16 January 1894 through 26 December 1898 [S53].

**Search the archive’s series between index blocks.** For São Cristóvão de Ovar marriages between the community index blocks [S53 @2026-12-19], choose a volume in Série 2 by full event date. The Aveiro District Archive lists PT/ADAVR/POVR05/2/11 for 26 December 1699 through 21 November 1706 and PT/ADAVR/POVR05/2/75 for 9 January 1707 through 9 January 1718 [S54 @2026-12-19]. Log the volume actually searched.

**Read the Bragança index notes before counting a miss.** For Vinhais marriages, start with the consolidated file marked (2), then check the dated companion block if needed [S55]. For an early Moimenta baptism, check the date-sorted index for the 1744–1774 volume, which includes leads back to 1719, and verify the date in the book [S56]. For Rebordelo baptisms in the damaged volume covering 1741–1746 and 1748–1774, follow note (1) to the parish inventory [S55] [S46]. Identify the surviving leaves before logging a miss.

**Decode the locator across a parish split.** In the Castelo Branco marriage index marked (a), use Casegas as the predecessor for Cebola and Sobral. Resolve the jurisdiction at the event date against the holding catalogue. The author gives folio locators through 1859 and entry numbers from 1860. Use the applicable locator to open the book [S57].

**Bypass an index when it omits the event.** Genealogia FB lists a Palhais (Sertã) mixed index for 1676–1763 that omits deaths [S57 @2026-12-19]. Search the corresponding mixed book for a death. For 1763, also check the separate death book that the directory starts in that year [S58 @2026-12-19].

**Read the Faro table’s legend before citing a hit.** A row marked `[1]` links to images of the index. Use its locator to find the event entry in the parish book. An asterisk marks other *naturalidades*. Check the original entry for the person whose birthplace or origin is indexed [S59 @2026-12-19].

**Keep the archive route open for a Giões death.** The Faro table offers an incomplete death index [S59 @2026-12-19]. Choose the volume by date in the district archive’s *Óbitos* inventory after a miss or inaccessible link. For 1803–1824, its guide points to Torre do Tombo, PT/TT/PRQ/PACT02/003/O 2. For 1905, it points to Faro, PT/ADFAR/PRQ/ACT02/003/00 49 [S60 @2026-12-19].

### Search the district indexes by name

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A name search sends the subject's name and any dates, places or relatives' names you enter to MyHeritage. Apply the privacy gate in `SKILL.md` before entering personal data.

**Search MyHeritage's district indexes by name** when you know the district and need a parish or event date. Pick the collection by event type and historical district.

- **Porto and Viana do Castelo baptisms (1535–1949).** Search *Portugal, Porto, Catholic Church Baptisms* for either district. Use the baptism date, place and parish to locate the book and compare the parents' names [S24 @2026-11-22], [S26 @2026-11-22].
- **Setúbal baptisms and deaths (1555–1911).** Search *Portugal, Setúbal, Catholic Church Baptisms* for the baptism date and place and the parents' names, or *Portugal, Setúbal, Catholic Church Deaths* for the birth year and death date and place. Compare parents and spouse if listed in a death hit [S24 @2026-11-22], [S27 @2026-11-22], [S28 @2026-11-22].
- **Portalegre baptisms (1859–1911).** Search *Portugal, Portalegre, Catholic Church Baptisms*. Record the child's birth year separately from the baptism date and place, and compare the parents' names [S25 @2026-11-22], [S29 @2026-11-22].
- **Porto and Viana do Castelo deaths.** Search *Portugal, Porto, Catholic Church Deaths* for either district. Use the birth year and death date and place to distinguish candidates, and compare any parents or spouse listed [S25 @2026-11-22], [S30 @2026-11-22].

**Search the Catholic marriage indexes.** Use *Portugal, Porto, Catholic Church Marriages* for Porto. Include it for Viana do Castelo, where it covers some parishes [S37 @2026-12-11], [S38 @2026-12-11]. Use *Portugal, Setúbal, Catholic Church Marriages* for Setúbal [S37 @2026-12-11], [S39 @2026-12-11]. Compare both spouses' names and any parents listed [S38 @2026-12-11], [S39 @2026-12-11].

**Return to the parish book.** Use the event place and date to find the book in the holding archive's catalogue. For hits in the Porto indexes, start with the Arquivo Distrital do Porto, including for entries from Viana do Castelo [S26 @2026-12-11], [S30 @2026-12-11], [S38 @2026-12-11]. Browse by parish and year in FamilySearch's district image collections for Porto and Viana do Castelo [S31 @2026-12-11], Setúbal [S32 @2026-12-11], or Portalegre [S33 @2026-12-11]. If a name search misses, check the parish books for the event year.

## 4. Search the marriage-process file and other series separately

- **A marriage-process file (processo de casamento) is not the marriage entry.** Couples compiled it for the church authorities before the wedding. It can name the bride's and groom's parents and give their birth dates, birthplaces and any former marriage [S11]. A genealogy firm lists it among the parish record types [S1]. Files survive more often for the 19th and 20th centuries [S11]. Search the holding archive's catalogue for the series by name. Record the result as searched, found or not found.
- **Search the dispensation as a third record.** Dispensations covered impediments such as consanguinity, affinity or an earlier marriage, and most are not digitized [S11]. They sit in the diocese's own records, so look for the current holder of that diocesan fonds: the diocesan archive, or a district archive where the diocese's records passed to the state, as the Diocese of Elvas files did at Portalegre [S11], [S21]. Use the Catholic holdings recipe to read which impediment a dispensation names.
- **Use the confession rolls (róis de confessados) as a household list.** A priest listed each Catholic in his parish who had reached the "age of reason", family by family. The rolls often give age and marital status, and they are at district archives or the parish [S14].
- **Do not search for national census returns.** The returns from 1864 onward are believed destroyed once the statistics were compiled [S14].
- **When the vital records run out,** search passports, wills and de genere files (the investigation of a candidate for the priesthood) [S9]. In some municipalities, wills sit in the municipal administration's fonds [S10].

- **Find parish copies inside a clerical inquiry.** For a historical Portuguese *inquirição de genere*, locate the candidate’s file and give each copied parish entry and each witness statement its own reference. Soveral cites Bernardo Álvares Velho’s inquiry in Câmara Eclesiástica de Lisboa, m. 95, p. 18 [S47]. For the 24 March 1625 Rio de Moinhos baptism, the copy he quotes from the inquiry points to folio 52 and the other version he describes points to folio 55 with different residence wording [S48]. Use the parish, date and both folio leads to test the copies against the register. Keep the residence as reported in each copy until the evidence resolves the difference.

**Find the will from the parish death entry.** Read the body and margins together. Transcribe the executor and stated relationship and use a named notary to locate the instrument. Soveral’s Tentúgal abstract puts an executor in the margin. For the 1654 Vila Boa de Quires death, he points to António da Rocha Ferraz as the notary. Read the will for the heir or entail clause [S61 pp. 63, 68, 80–81].

**Use dated acts to bound a wedding.** Verify that a lease or will names the proposed spouses as already married. Use the act date as the latest possible wedding date, and establish the ceremony locality separately. Soveral reports that the Nossa Senhora da Oliveira marriage series opens on 4 June 1600 and the couple is already married in a 19 February 1601 lease. Search the covered interval before that lease along with leads for an earlier wedding. For the Cabeço de Vide lead, follow the 30 October 1605 will copy in Arquivo Distrital de Évora’s testamentary accounts, box 21, no. 299 [S61 pp. 57, 83].

**Use a dated act to bound a death when the register is damaged.** Log the torn or illegible leaves. Follow a cited *quitação* and read who made it and in what capacity. Use its date as a sign of life if the act attests the subject’s own action or presence. For Nossa Senhora da Oliveira, Soveral’s published lead is the discharge dated 20 January 1607, ADPRT/CMGMR/002/10-26-23-8-34 [S61 p. 55].

**Search descendants’ inquiries for a missing event or place.** For the reported Salreu marriage of 13 March 1696 at Nossa Senhora do Monte chapel, follow Soveral’s reference to Xavier Francisco de Souza e Lemos’s Holy Office inquiry of 10 August 1735. Cite the dossier and the marriage copy inside it separately, and follow any register locator in the copy. If baptism coverage is missing, look in a descendant’s Holy Office or *de genere* inquiry for an ancestor’s stated *naturalidade*. Log the speaker and relationship when shown and compare additional inquiries before using the place as a lead [S61 pp. 84, 88].

**Check what a published genealogy actually cites.** For the reported Aveleda marriage before the surviving series, follow Soveral’s reference to Gayo, *Farias*, §169. Check whether Gayo gives a transcription or cites the book. Soveral treats Gayo’s access to the register as probable. Use any locator to look for the original or a surviving copy [S61 p. 72].

## 5. Read the fields and extra details in each period

**Use the period as a guide to typical fields.** Ventura’s overview describes early baptisms as commonly recording the child, parents, godparents and date, and early marriages as recording the couple, witnesses and date. Early deaths often record the name, date and sometimes widowhood [S9]. Read the complete entry and record any additional kinship, former residence or individual cause of death, as the published early examples show [S64].

In Ventura’s outline, baptisms from the late seventeenth century into the nineteenth century can add the parents’ birthplaces, and marriages can add the couple’s birthplaces and parents. After the decree of 19 August 1859, the standardized entries can give the grandparents in a baptism, the spouses’ ages in a marriage, and the deceased’s parents and birthplace in a death. A pre-1860 entry can omit grandparents even when complete [S9].

**Read the margins of a civil birth entry.** A civil birth entry can carry later notes of the person’s marriage or death [S9]. Treat each note as a separate event and follow it to the corresponding record.

**Search legitimations in their own series.** For Braga, use the directory section for acknowledgements of paternity and legitimations. Open the register or index covering the relevant period and find the corresponding entry [S66 @2026-12-20].

**Check the date role in emigrant records.** According to the available presentation summary, Azorean and Madeiran Catholics sometimes gave the baptism or confirmation date as a birth date [S4†]. Check which event each date represents before using it as a birth date.

### Read baptism and marriage clauses

**Separate a home baptism from later rites.** Assign each person to the action in the clause where they appear. In Soveral’s 1587 Vila Boa de Quires excerpt, the home baptizer and the sponsor for the exorcisms are different people. Check the referent of a kinship term before attaching it to either person [S61 p. 62].

**Date the memorandum and the rite separately.** Keep 20 March 1716 as the date of the São Torcato memorandum and search São Cosme Damião da Lobeira for the baptism it recounts. Leave the rite date open pending a dated entry or clause. Record who requested the baptism and naming, who performed it and who witnessed the reported actions. Require explicit evidence before treating a requester or witness as a parent or sponsor [S63].

**Read sponsorship clauses for place evidence.** Search for the target as godparent or named relative. Record *ora estante* as being at the stated place at the time and *morador* as residence for the person described. In Soveral’s Tentúgal baptism of 28 January 1601, check whether the plural *moradores* covers both the sponsor and his named father. If a separate death age implies an unusually young godparent, retain both observations and compare identifiers such as the two siblings named together in the Vila Boa de Quires baptism of 29 August 1590 [S61 pp. 63, 68, 79, 84].

**Keep birthplace evidence tied to the person it names.** In Soveral’s Tentúgal example, only the youngest child’s baptism survives in the available series. Check coverage for each older sibling’s estimated birth period and seek that sibling’s own birthplace evidence. In the Trofa case, preserve the subject’s matriculation place term and log the brother’s baptism separately before testing the proposed Vila Maior birthplace [S61 pp. 15, 87].

**Separate ceremony venue from register jurisdiction.** If a marriage names a private oratory, search under the cited parish. For Soveral’s 14 January 1636 marriage at the Casa do Patim oratory, start with Porto’s Victória parish and record the property as the ceremony venue [S61 p. 84].

**Read who represents whom in a marriage by procuração.** Record the bride, groom and proxy in their own roles and follow any citation to the proxy instrument. Soveral’s Nandufe example of 9 March 1666 names the bride’s uncle as the absent groom’s representative [S61 p. 86]. In the published São João de Lobrigos entry of 16 June 1752, the bride’s brother represents the groom [S64]. Keep the kinship and the representation attached to their respective parties.

### Follow pointers and corrections in parish books

**Cite the leaf that contains the entry.** If a cross-reference occupies the expected chronological position, log it as a locator and follow it. For the 1757 Óis da Ribeira death, Soveral reports that the preceding leaf points to folio 41. Confirm the subject on folio 41 before citing the entry [S61 p. 88].

**Follow a correction on an adjacent leaf.** The published transcription for Costa in AMAP P-226 links the correction dated 18 February 1760 on folio 95v to the baptism on folio 95. Retain the earlier maternal identification, and follow the corrected name, locality and named parents as leads [S64]. Mark both original folios unchecked until you inspect them.

### Read death and burial clauses

**Separate the death, burial and recording dates.** In the published Painzela mixed book 1, folio 83, treat 30 March 1640 as the reported verification of deaths at sea on the Seville to New Spain route. Keep the closing of 21 March with its year rendered as 639 and leave the actual death dates open. In the Cedofeita example, search under the 12 June 1833 entry for the 16 May death and burial, and retain the priest’s reference to *Burrão* as a source lead [S64].

**Follow the burial church to its own register.** Soveral’s Óis da Ribeira entry for the death of 2 February 1757 points to Trofa, where a second entry places the 3 February burial in the main chapel. Compare the identifiers and log the death and burial with separate places, dates and locators. A relative’s death entry can narrow a reported burial church to a family chapel. Verify that the chapel wording applies to the person whose burial you are locating [S61 pp. 63, 88–89].

**Keep transport, intended reburial and completed burial distinct.** For a transfer order, extract the first grave, the person charged with the transfer and the destination. Soveral’s 1654 Vila Boa de Quires example directs the heir to the Conceição chapel at São Francisco in Porto. Seek a burial or transfer entry to establish completion [S61 p. 68]. In the published 1569 Monte de Fralães death in mixed book 1562–1694, folio 73, Vilar de Frades is reported as the destination of the body [S64]. Look there for a burial entry.

**Attribute reported information and observations to their speakers.** In Soveral’s Trofa death entry, distinguish the reported sacraments and testament from the priest’s burial clause [S61 p. 89]. In the published 1657 Infantas account, AMAP P-468, folio 133v, distinguish what the priest was told when summoned, what he saw on arrival and what the community alleged about the death [S64].

**Keep competing places and kinship claims attributed.** In the published 1712 São Torcato account, preserve Serafão as a statement attributed to Jerónima through an informant. Keep the account’s Santa Cristina d’Agrela identification, named father and witnesses’ recognition with their respective attributions. Record the reported niece claim separately from the account’s daughter assertion [S62].

**Use the signature to read first-person kinship.** In the published 2 October 1642 Infantas entry, AMAP P-467, folio 69, attribute the parentage and parents’ former residence in Cabeceiras de Basto to the signing priest. Keep the stated eleven children distinct from the eight sons and one daughter described. Use the sons’ religious and marriage details as leads, and search separately for the reported June 1641 deaths of Bento Ferreira, abbot of Faia, and Frei Máximo [S64].

**Check where a group heading begins.** In the published Arco de Baúlhe sequence, the entry of 22 June 1599 gives its own cause of death before a plague heading. Preserve the individual clause and inspect the original page and adjacent entries to establish which entries fall under the heading [S64].

## 6. Build the name in Portuguese order

- **Do not read a Portuguese name in Spanish order.** When both parents' surnames appear, the mother's usually comes first and the father's last [S13]. Search the last surname first, then each other surname alone, then the full string. In a married woman's name, the final surnames may be her husband's [S13], [S2].
- **Do not reject a sibling for a different surname.** Portugal never had a standard way of passing on surnames [S13]. Daughters often took the mother's surname and sons the father's, and women usually kept their maiden surname [S13]. Test a candidate on the parents, the parish and the dates.
- **Compare every element of a long name.** A married woman could have two given names and six surnames, so a full name can run past twelve words [S2], [S13]. Two different people can differ in a single element [S2].
- **Keep Marian name pairs together as the given name.** Maria da Conceição, Maria das Dores and Maria de Fátima are double given names [S13]. Do not split off "da Conceição" as a surname without evidence.
- **Allow for drift in emigrant names.** One presenter says Azorean and Madeiran families switched surnames between records, for example to honour a favourite great-uncle or a godmother [S4]. Names were also anglicized in the U.S., for example Rodrigues to Rogers, Pereira to Perry, Silva to Silver or Sylvia, and Oliveira to Oliver [S15]. Search the Portuguese form in Portuguese records, and keep each form as a separate entry in the name register.

## 7. Find the parish of an emigrant

- **Search the passport registers.** District civil governments (Governo Civil) kept them, and they are now at the district archives. Examples: Porto 1834–1966, Lisbon 1839–1944, Braga 1868–1965 [S15], [S10]. Migration records can give the birthplace and former residence [S15]. In the Azores, the passports are held by the archive for the island. In Madeira, use the regional archive's passport index [S15], [S16].
- **Trace the relatives who emigrated.** Siblings, parents or other relatives who left Portugal, even on the same voyage, may name the hometown [S1].
- **Search the destination community's own records.** For Azoreans and Madeirans in the U.S., one presenter recommends the records of Portuguese lay societies in the Northeast and in California [S4]. For the U.S. arrival and naturalization search, use the U.S. immigration recipe.
- **Once you have a parish name, go back to step 2** and find who holds its books.

## Close with a register packet

Return:

- **Jurisdiction row:** district or island, municipality, and parish under its name at the event date, plus the diocese.
- **Register decision:** parish, civil or both for each event, with the reason (date, religion, the 1940 transcription rule).
- **Holdings rows:** one per book or set of books, with the holding archive's code, the years covered, whether it is online, its locator, and the level inspected (index, catalogue entry, published transcript or original image).
- **Civil-book rows:** whether each book has passed its transfer threshold, and the office or archive checked.
- **Separate-series rows:** marriage-process file, dispensation, confession roll and passport register, each marked searched, found or not found.
- **Name register:** every form in Portuguese order, and which surname was searched where.
- **Coverage gaps:** books listed but not online, books withheld for condition, post-1911 parish books held by the church, and the Lamego, Elvas and Lisbon exceptions checked.

The model assembles this packet. The researcher decides identity and kinship.

---
id: "russian-estate-registration-status"
title: "Read a Russian-Empire estate label as a dated registration status and choose the series by date"
summary: "Read a Russian-Empire estate label as a dated registration status and pick the record series by when it was acquired."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "none"
gates: []
guardrails: [{"id": "RUSSIAN-ESTATE-REGISTRATION-STATUS-01", "text": "**A town mark on мещанин or купец names the society of registration, not the birthplace or residence.**"}]
handoff: ["russian-revision-list-household-chaining"]
checked: "2026-11-04"
checked_basis: "opened 2026-11-04"
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Central and Eastern Europe", "group": "Muscovy, Russian Empire and Soviet Union", "order": 980}
---

# Read a Russian-Empire estate label as a dated registration status and choose the series by date

Use this recipe when a record gives an ancestor's estate (сословие) with a place: "Ирбитский мещанин", "Далматовский 2-й гильдии купец", "личный/потомственный почетный гражданин", "Каменского завода сельский обыватель", or a translated label such as "Honorary Citizen of [town]". These labels cause four common errors:

- reading the town as the birthplace or residence;
- reading "завод" or "сельский обыватель" as a job;
- accepting a status that did not exist on the claimed date;
- sending a person who was admitted after the last revision to the 1858 revision list.

The recipe builds a dated status timeline for each person, tests each status against its chronology, and chooses the record series by the date the person acquired the status. The method works anywhere in the Empire. The fund and дело numbers below are Ural examples (GASO, GAPK, Kungur, Shadrinsk), so for another region look up the matching series in that region's archive.

Related recipes cover the neighbouring ground:

- For registration (приписка) versus residence in Jewish families, a merchant reverting to his former estate, and naming mechanisms, use [Russian-Empire Jewish identity attribution](russian-empire-jewish-identity-attribution.md).
- For keeping registration, residence and event place in separate search columns, use [JewishGen search and family reconstruction](jewishgen-search-family-reconstruction.md).
- For choosing Ukrainian archival cases by society, use [Jewish archival list triage](jewish-archival-list-triage.md).
- For getting from an emigrant to the locality and archive, use [Russian-Empire emigrant origin recovery](russian-empire-emigrant-origin-recovery.md).
- For AI transcriptions and translations of status words, use [AI for documentary records](ai-for-documentary-records.md).
- For identity rulings, use [evidence/proof judgment](evidence-proof-judgment.md).

## Contents

- 1\. Parse the estate phrase into separate fields
- 2\. Test each status against its chronology
- 3\. Date when the person acquired the status
- 4\. Choose the record series by the acquisition date
- 5\. Search where the family actually lived
- 6\. Treat catalogue annotations and absences as leads
- Output: status timeline and series worklist

## 1. Parse the estate phrase into separate fields

For each record, copy the estate phrase exactly as written, with its date, record type and locator. Then split it into these fields:

- **Status:** мещанин, купец of a named guild, купецкий сын, личный or потомственный почетный гражданин, сельский обыватель, крестьянин, and so on.
- **Registering society:** the town, or the works settlement or volost, that the status belongs to.
- **Residence:** for example "временно проживающий в г. Ирбите", or "проживающего в Невьянском заводе [town] … купецкого сына". [S7], [S3]
- **Occupation:** teacher, clerk, trader, and so on.

Rules for reading the phrase:

- **A town mark on мещанин or купец names the society of registration, not the birthplace or residence.** A мещанин of Irbit could live anywhere and was only registered there. Factory parishes record many "[town] мещанин" families living outside the town, including some marked "временно проживающий". [S8], [S3], [S7]
- **Separate "a merchant in Petersburg" from "a Petersburg merchant".** Only the second names the merchant society whose fund you should search. [S2]
- **"X-ского завода" names a settlement, not an employer.** A завод here is a populated place, of the kind later called a посёлок. [S4]
- **"Сельский обыватель" and "крестьянин" are estate categories, not jobs.** Never record them as an occupation. Participants describe two ways the label was applied:
  - factory мастеровые were moved into this category after 1861, when they were released from compulsory works labour, for example "сельский обыватель Берёзовского завода" [S5];
  - сельский обыватель also applied to peasants, including people living in town [S4].
  A works-settlement address does not show that the family were works people. Follow a family into the works (заводские) records only when a record shows it among the former мастеровые; otherwise search the records of its documented registering community and estate category.
- **Check what «Почетный гражданин» names before assigning an estate.** Check the kind of grant, following the advice reported in the community excerpt [S137†]. Record a documented award of «Почетный гражданин города» among the person’s honours and establish the estate separately [S138]. For the imperial estate, which existed from 1832 to 1917, record whether the grant or confirmation says «личный» or «потомственный» [S13], [S1].
- **Formulary lists give birthplace and estate as separate facts.** For example, a man born in the city of Perm could be registered "из крестьян [X] волости [Y] уезда". Keep both fields, and search the registering community as well as the birthplace. [S12]

- **Trace the issuing society through the passport.** Copy the holder’s status, the issuing office, date and number. The authority for a мещанин or peasant might be the мещанская управа, town elder or volost board [S21], [S22]. A Moscow baptism in 1907 cites a Klin town elder’s passport, while a 1908 baptism gives separate numbers and dates for the father and mother [S23]. Search the society the document names and record residence from evidence of where the holder lived.

**Read «Звание» in a late imperial passport booklet.** The community author reports «крестьянин» in this field [S237†]. Enter that wording as the holder’s peasant estate on the issue date [S238]. Take any recorded occupation from the separate «Род занятий» field [S239].

**Read an artisan certificate for estate, trade and residence.** In a «ремесленное свидетельство», enter «мещанин» as the estate and its attached town as the registering society. Record the issuing board and authorized trade separately. A 1913 certificate issued in Kharkiv names a Konotop мещанин and specifies the trade he may practise [S217]. Use an explicit statement of where the holder lived, a detail reported in the supplied community excerpt [S216†]. Leave residence open when the certificate gives only the estate town and place of issue [S217].

**Read temporary travel and estate transfer from separate records.** According to the supplied transcript excerpt [S188†] and Garber’s handout [S189], the 1804 statute addressed them separately. Under §28, governors’ passports authorized temporary visits to the interior provinces and capitals by Jewish manufacturers, artisans, artists and merchants for commerce or to develop or demonstrate their skills [S190]. Record the authorized destination, purpose and term as stated on the passport. To date an estate change, look for the separate admission or transfer record (§3). Under §32, transfers took place with the knowledge of local authorities and under the general laws [S190].

**Read the village in a peasant estate phrase as an affiliation.** In a town metrical entry, put the village and volost attached to «крестьянин» in the registration field [S92], [S93]. Take residence from separate wording such as «проживающий» [S92]. According to the supplied community excerpt, peasants who moved to town still carried their village designation [S91†]. Date a move from evidence of residence at each place.

**Read «помещичьи крестьяне» as peasants under a private landowner.** In a pre-emancipation entry, copy the label and any named owner [S194]. According to the community excerpt, the author distinguishes dues to the landowner from taxes owed to the state [S193†]. Record «оброк», «барщина» or a combination as the obligation to the owner when the record specifies it [S195]. Record state assessments such as the poll tax separately [S194]. Establish title to the cultivated land from evidence that names its owner [S194].

**Read Tula state-peasant wording as one estate.** When comparing parish entries and revision returns, preserve the forms reported in the community account, «казённый крестьянин», «государственный крестьянин» and «крестьяне казённого ведомства» [S42†]. Enter each as state-peasant status under the 1832 code. Record personal freedom and check the rural society’s records for the household’s land allotment, treasury dues and any permission to resettle [S233].

**Read «дворовые люди» as household-serf status.** According to the community excerpt, a metrical entry uses the wording «крестьянин из дворовых людей» [S186†]. In a pre-emancipation entry, keep that qualifier in the status field. The category included people listed under factories and works as well as estates and houses [S187]. Require separate evidence for the person’s occupation.

**Read «однодворец» as a taxable estate label.** In the Central Black Earth region, the estate grew out of landholding service families who defended Muscovy’s southern frontier, according to the community excerpt [S161†] and the regional study [S162]. Use the label as a lead to earlier records of «служилые люди» for the locality. Enter noble status only when a dated record establishes it for the person (§4).

**Distinguish «однодворец» from «однодворческий крестьянин».** In Central Black Earth entries governed by the 1857 code, read «однодворец» as personally free [S214]. According to the supplied community excerpt, odnodvortsy could hold land and serfs [S213†], rights the code recognised under specific conditions [S214]. Check a deed or grant for private title to the land, since odnodvortsy also used state or communal land [S214]. When a revision index groups «однодворцы» with «их крестьяне» [S215], take the status and any named owner from the person’s own entry.

**Read «служилые люди» as a service designation.** For late-seventeenth-century southern frontier districts, use the label as a lead to a possible service allotment worked by the holder, as described in the community post [S200] and documented in Skobelkin’s regional study [S201]. Copy the specific service rank when given. Establish the allotment, its tenure and who cultivated it from evidence for that household [S201].

**Search under both «пахотные солдаты» and «пашенные солдаты».** Use either form in a Tula return as a lead to earlier military service and the land the household worked [S42], [S234]. Establish the unit, allotment and any tax or service exemptions from records for that place and period [S235]. Keep the qualifier in «прежних служб пашенные солдаты», wording reported in the supplied excerpt [S42†]. The 1832 code describes service labels that survived the service performed by a person or his ancestors [S233]. Require a dated service entry before assigning active duty.

**Keep «пашенные драгуны» as the dragoon designation.** The community excerpt reports this form alongside ploughing soldiers [S42†]. Use it as a lead to mounted dragoon service [S234], [S235]. Use the settlement and any named unit to check the dragoon rolls for the person’s own service [S235].

**Check personal status separately from the works label.** When an entry says «заводские крестьяне» or «мастеровые», keep that wording and check the works return’s heading and the person’s own entry. According to the community excerpt, both state and estate peasants worked at factories [S153†]. In Ural returns, distinguish «приписные», state peasants assigned to factory duties, from «переведенные», serfs transferred to privately owned works [S154]. Leave personal freedom open when the entry gives only the works label.

**Use «кирпичники» as a Tula registration lead.** For the 1782 revision, test the designation reported in the community excerpt against the return’s heading and household entry [S111†]. The 1740 order assigned Tula’s «каменщики и кирпичники» to the arms works under the Оружейная канцелярия [S112]. Search the arms works records under both terms. Enter the label as registration when the return uses it that way, and require separate evidence of the person’s trade.

**Assign the estate to the person the wording describes.** In an Orthodox marriage entry, attach the estate and locality in «мещанина … дочь» or «крестьянина … сын» to the named father [S74]. Record the spouse’s relationship to him and look for the spouse’s own stated registration. According to the community excerpt, a bride from a family described as merchants is entered as the daughter of a мещанин [S73†]. Preserve that estate wording on the father’s timeline.

**Look for a recorded estate in the birth entry.** According to the community author’s advice in the supplied excerpt [S240†], use the given name, surname, birthplace and birth year to find the Orthodox metrical entry. Leave estate open when all you have is a surname or a village or town birthplace [S241]. In «О родившихся», copy each estate designation from the parents’ column to the timeline of the parent it describes [S242]. Enter the child’s own estate as recorded only if the wording assigns it to the child.

**Distinguish a merchant’s serf from an enrolled merchant.** When a revision identifies a person as a merchant’s serf, copy the person’s status and record the merchant separately as owner [S116]. According to the community excerpt, a person listed this way later entered the merchant estate [S115†]. Use the person’s own enrolment entry or admission remark to date merchant status (§3) [S116].

**Assign the rank in an owner’s clause to the owner.** In a pre-emancipation metrical entry with «помещика ротмистра … крестьянин», enter the person as the named landowner’s peasant and record the rank with the owner [S183], [S184]. The community author reports this formula for Alexandrovka [S182†].

**Read «укрепление» as part of the place name.** At «Ейское укрепление», record «мещане» as townspeople registration [S118]. According to the community excerpt, the households discussed in the revision were recorded as townspeople [S117†]. Require a record of military service before entering anyone as a soldier.

**Test «дом купца» against the named person’s dated estate.** A Bogoroditsk tourism guide calls one property a merchant’s house [S109], and the community author reports a confession entry that records its namesake as a peasant [S108†]. Use the house name to identify whom to look up in dated confession lists and metrical entries. Date trading activity separately. To establish guild membership before the 1917 decree abolished the estates [S110], find an enrolment record or a guild certificate for the year in question (§4).

**Use the street to identify candidates when a property label gives only a surname.** For a «купец» label on a map or heritage listing, check the city’s merchant lists for the relevant years. Also list the same-surname traders in dated trade records for that street, following the lookup reported in the supplied community excerpt [S155† @2026-12-12]. In Tula, use Zaytsev’s «Купцы Тулы» appendix for the merchant files and entry 3 of his Tula city section for the trade files [S156 @2026-12-12]. For Jewish families, use the Tula Jewish community’s metrical catalogue to locate birth entries [S157 @2026-12-12]. Match given names, patronymics and recorded relatives before entering the estate for the person and date stated in the metrical entry. Leave the link to the named premises open when the trade record gives only the street.

**Keep courtroom descriptions out of the estate field.** Attribute labels in a defence speech to counsel. According to the community excerpt, a lawyer called a defendant «пролетарий» whom the author identifies as a hereditary noble [S130†]. Copy the dated estate designation from the formulary list when it gives one and record any «из какого звания происходит» entry as origin [S131]. In a case under the 1864 criminal procedure statute, check the court’s resolution for the defendant’s recorded «звание» [S132].

## 2. Test each status against its chronology

Test every status before you search for it:

- **3rd guild.** The 3rd merchant guild was abolished in 1863. After that, a former 3rd-guild merchant either declared capital in the 2nd guild or became a мещанин, even if he went on trading. [S2], [S8] A "3rd-guild merchant" born in the 1880s is an anachronism. Look for 2nd-guild or мещанин registration instead, or move the claim to a parent's or grandparent's generation. [S2] People also moved between estates before 1863, so a record can show someone as мещанин who was earlier a 3rd-guild merchant. [S7]
- **"Почетный житель" or a translated "Honorary Citizen" with a place.** "Почетный житель" of a town or shtetl was not an estate designation [S1]. Copy the locality separately and recover the original-language wording. Apply the distinction in §1 before choosing the honorary-citizen grant series in §4.
- **First guild.** Check for a transfer between merchant societies before interpreting a disappearance as a death or a move (§4) [S2]. For a Jewish merchant relying on guild membership to live outside the Pale, check the city and years of membership. The 1859 law’s qualification was two years already spent in the first guild within the Pale when the law was issued on 16 March, or five years under the new rule [S54]. Remaining outside after leaving the guild generally required ten continuous years in the first guild outside the Pale. Moscow required permission from the finance minister and governor-general and residence rights under this rule lapsed on resignation [S54], [S55].

**«Экономические крестьяне».** Read the label in Tula returns as a lead to former church estates, including monasteries [S71 @2026-12-11]. The 1764 decree placed peasants of bishops’, monasteries’ and other church estates under the College of Economy [S70 @2026-12-11]. According to the community excerpt, Senyukhino is an example of the economic-peasant designation [S69† @2026-12-11]. Zaytsev indexes it under «Экономические» in the seventh revision (ГАТО ф. 393, оп. 1, д. 4) and under «Государственные» in the ninth (ф. 391, оп. 1, д. 7) [S71 @2026-12-11]. Search both headings and match the household across returns before linking the labels to the same people.

**Check declared capital against the schedule for the year.** The 8 November 1807 decree set the minimum declared capital at 50,000 rubles for the first guild, 20,000 for the second and 8,000 for the third [S81]. Use the schedule in force for the year of the declaration, and record the amount as declared capital [S28], [S81].

**Read «бывший оружейник» against the 1864 Tula reform.** The community author reports this designation for a marriage guarantor [S168†]. The measure approved on 14 April 1864 ended the separate estate of the Tula state works’ gunsmiths and transferred them to the town’s population with the rights of мещане [S169]. In a later Tula parish entry, record the wording as evidence of former estate membership. Establish the person’s later registration and occupation from dated records.

**Read «оружейник» in a pre-reform Tula estate entry as registration.** According to the community excerpt, children of Tula gunsmiths carried the designation [S171†]. A history of Tula describes the hereditary status [S172]. When the register’s heading and the child’s entry establish that use, record the child’s estate. Establish the person’s trade separately, since a Tula gunsmith by birth could retain the registration while running another business [S173].

For Tula, start in ГАТО ф. 187. The archive guide lists gunsmith revisions, records of the 1864 abolition and transition to the мещане, and separate lists of hired factory workers [S170 @2026-12-12]. Check the estate records for the person’s registration and the worker lists for any continued employment at the factory.

**Read the scope of a trade certificate by guild and activity.** Record the issuing office, then check the rules in force for that guild and type of trade [S28], [S80]. Under the 1824 rules, a first-guild merchant doing retail business in another town needed a separate certificate there. The same rules gave first-guild merchants much wider wholesale rights [S80]. Search the other town for the separate certificate where required.

**Match a serf label to the system in force at the date of the entry.** Follow the reference reported in the community excerpt [S193†] to M. M. Speransky’s «О крепостных людях». Use the section «Сравнение прежнего крепостного порядка с настоящим» to distinguish his account of the system under the Sobornoye Ulozheniye of 1649 from the later system shaped by the revisions [S194]. In his account of the older system, «помещичьи» identifies peasants on «поместные» lands, and «вотчинные» identifies peasants on a «вотчина» [S194]. A bare «крестьянин» can also occur for the latter. Verify the tenure in the land or census book before assigning it [S194], [S196].

**Check the basis of an older «дворовый» entry.** In the system Speransky describes under the 1649 code, read an explicit «кабальный» as bound for the master’s lifetime, with sale or pledge barred for that category [S194]. Look for the release or a fresh bond after the master’s death [S197]. For a peasant taken into the household, record the household assignment and retain the person’s attachment to the «вотчина» under the peasant rules [S194].

**Check the locality before applying the 1796 restriction on peasant moves.** Start with Paul I’s decree of 12 December 1796 (Old Style), the date reported in the community excerpt [S193†], [S198]. In Ekaterinoslav, Voznesensk and Caucasus guberniyas and Taurida oblast, the decree barred unauthorized moves and fixed settlers in the place and status entered in the current revision [S198]. Compare the household with its fifth-revision entry [S199]. For the Don and Taman, check the household’s place and status at the date of the decree [S198]. Date any change to serf status from evidence for the person.

- **«Временнообязанный» and «крестьянин-собственник».** A временнообязанный peasant was personally free but had not redeemed his land and still owed the landowner obrok or barshchina for it [S24]; record the landowner an entry names beside the label [S25]. On redemption the state paid the landowner, and the peasants became крестьяне-собственники who repaid the state until the payments ended on 1 January 1907 [S26]. The 1868 birth and 1872 marriage entries mark the transition to redemption with «крестьянин-собственник». Neither dates the household’s final payment [S25], [S27]. Redemption was compulsory from 1 January 1883, and by the end of the 19th century временнообязанные remained only in Transcaucasia. [S24]

- **Find a redemption file by landowner and village.** In RGIA f. 577 (Main Redemption Institution), choose the guberniya’s inventory. Op. 46 lists 1,278 Kherson files with titles naming landowners and villages [S51 @2026-11-19]. For Tambov, the cited 1870 title combines the landowner А. М. Ратч with деревня Любезная, Kozlov uezd [S50 @2026-11-19]. Search both names.

**Leave redemption open when the register says only «крестьянин».** Copy the unqualified label as written. The community author reports this wording in Alexandrovka [S182†], [S183]. Use an explicit designation to distinguish «крестьянин-собственник» from «временнообязанный» [S185]. Use the redemption papers to date a change (§3) [S158].

## 3. Date when the person acquired the status

A status in one record does not show the status at birth, the status of siblings, or the status of the father.

In an Orthodox marriage entry, record each spouse’s stated мещанин or мещанка status and registering town on the marriage date [S63]. Keep a family tradition of noble descent as an open lead and test it in records of the earlier generations [S62].

**Test marriage as a route to мещанка status.** The community author describes acquisition through marriage [S37†]. Under article 82 of the 1785 Charter to the Towns, a мещанин could pass the estate to a wife of equal or lower status [S174]. Check the rule in force on the marriage date. Establish her estate at birth from the birth entry or family records from that period.

**Keep a noble bride’s estate separate from her husband’s and children’s.** When a late nineteenth-century marriage entry records a noblewoman marrying a non-noble man, carry her documented nobility forward on her own timeline [S210], [S211]. Check the estate rules in force on the marriage date for any limits on her rights [S212]. Require a separate basis for any claim to nobility for her husband or children [S211], [S212].

**Find the basis for hereditary honorary citizenship.** Read the grant or confirmation and record whose qualification it names. Check whether the holder qualified through his own service or had a right by birth [S75]. According to the community excerpt, a grant attributed to the holder’s own service is paired with a marriage entry that calls his father a peasant [S73†]. Check the service basis in the holder’s formulary list and establish the father’s estate from records that identify him.

**Check the guild separately from hereditary honorary citizenship.** When a marriage entry and a family recollection name different guilds, as reported in the community excerpt [S163†], record the person and date each statement describes. Under the 1857 code, ten consecutive years in the first guild or twenty in the second could qualify a merchant family for hereditary honorary citizenship, subject to dues, solvency and court-record conditions [S164]. Leave the guild open when the entry gives only the honorary-citizen designation. In the Senate grant file (§4), look for the supporting municipal certificate [S164]. Read it for the years in each guild and any change of guild [S165].

- **Service (formulary) records.** These record grants. The wording in participants' extracts includes "пожалован в звание личного почетного гражданина", "утвержден в звании потомственного почетного гражданина" and "за выслугу 10 лет в гражданской службе утвержден в звании личного почетного гражданина". They give the estate of origin separately, as "из мещан", "из солдатских детей", "из заводских детей" or "сын личного почетного гражданина". Date each transition separately. An 1859 discharge from the military department and admission to the Perm мещане preceded an 1871 grant of personal honorary citizenship to the same man [S9].
- **Date a transfer from the revision remark.** Read «причислен из» and «записался … из» for the former estate and year of admission. The cited 1858 return dates a former serf’s admission to 1852 (GAPK f. 111, op. 1, d. 1890), and the 1850 return dates another admission to 1849 (ГАШ f. И-605, op. 1, d. 8) [S7]. Preserve the direction of a transfer: «выбыл в Екатеринбургское купечество» in 1831 and «перешел из Екатеринбургского купечества» in 1843 point to opposite sides of the register. Record exactly who moved when a remark names more than one person, as in the father and son admitted to the Yekaterinburg мещане in 1818 [S11].
- **Read the status of witnesses and godparents.** Bracket a transfer with the person’s latest explicit old registration and earliest explicit new one. An 1892 witness entry calls the father an Alapaevsk мещанин, and a 1901 entry does the same for his son. The father’s earlier marriage in Petrokamenskoye in 1861 establishes the event place alone unless it states his registration [S6]. Likewise, a merchant’s son serving as godparent in another town’s parish supplies no address without residence wording [S7].
- **Search printed administrative lists for a missing registration.** The 1908 Ведомость справок о судимости gives «мещанин г. Белебей», a lead to Belebey’s society records. Transcribe the estate and town separately from the place of the offence or any address [S2].

  To reach the printed Ведомость справок о судимости when the year is unknown, search the Russian State Library catalogue (search.rsl.ru) for the annual alphabetical index of names (Алфавитный указатель имен и фамилий лиц, помещенных в Ведомости справок о судимости) for the right part (часть) and year. The catalogue lists such an index by part, for example 1886, ч. 2 (general courts), with a free online scan. [S14] Read the surname's entry number in the scan, then open that year's issues of the same part, which are split into numbered books (кн.). [S15] The index for a year can be printed the next year (the 1886 index appeared in 1887), so do not cite the publication year as the conviction year. [S14] The entry number is not a page or book number. An empty catalogue or OCR search is not a negative for the scan.

- **Find a missing treasury chamber decree in its monthly meeting journal.** A date in the 1850 Klin revision led to the Moscow Treasury Chamber’s decision of 30 March 1840 admitting a family of ямщики from the state peasants to the third guild (TsGA Moscow f. 51, op. 1, d. 373) [S28], [S29]. Follow the request back to the Chamber of State Properties and the orders forward to the town duma and uezd treasury. For the town’s copy, look for enrolment files such as Orenburg’s 1851–1867 мещане file (OGAOO f. 368, op. 1, d. 535) [S28], [S30].
- **Take the year of enrolment from a merchant family list to the petition.** In Tula, search f. Р-1905, op. 5 even for pre-1917 lists: its 1890/1891 list compares the family across both years, and the enrolment year led to a petition in f. 174 naming the former estate and village, Новое Павшино, Aleksin uezd [S31], [S32]. Check the relevant year’s entry in the inventory.
- **Part 2 of a noble genealogy book identifies the military route to hereditary nobility.** [S33] Date the qualifying ancestor's rank from his service record: hereditary nobility came with the first ober-officer rank, from 11 June 1845 with a staff-officer rank received in service rather than on retirement, and from 9 December 1856 with the rank of colonel. [S34] Record each child's birth date and estate at birth against that date: children born before it in a taxable estate shared the nobility only under the law of 5 March 1874 [S35], except that a military father with no children born after his promotion could petition for the nobility of one earlier-born son [S43]. Look for such a petition before you date a son's nobility from 1874. A Vladimir Part 2 admission in 1838 followed the former serf’s recruitment in 1815 and later promotion to ober-officer [S36]. Look for the promotion date and original estate in the service record, and for the birth in the parish books.

**Date hereditary nobility earned by civil rank.** When a late eighteenth-century Don Host service account gives «действительный статский советник», as reported in the community excerpt [S202†], [S203], find the dated promotion in the service record. A documented award of this class IV civil rank establishes hereditary nobility by the award date [S204]. Record the appointment as ataman separately. Check for an earlier qualifying civil or military rank before dating first acquisition to this promotion [S204].

**Read the poll-tax statement separately from the officer’s rank.** If the nobility papers state when an officer ceased to be assessed for the poll tax, as reported in the supplied Vladimir excerpt [S36†], enter that date on the tax timeline. For a case governed by the 1832 code, verify actual service at the qualifying ober-officer rank in the service list [S232]. Read the assembly’s decision for the grounds it accepted and any stated date of entry in the book.

- **Find a noble family in its guberniya's genealogy book, by part.** Under the Charter of 1785 each guberniya's noble deputy assembly kept its own genealogy book in six parts: 1 nobility granted by the sovereign's diploma, 2 military nobility, 3 nobility earned by civil rank, 4 foreign noble families, 5 titled families, 6 ancient families whose nobility went back 100 years or more. Only hereditary nobles were entered; personal nobles were not. [S33] A genealogist advises opening the book of the guberniya concerned [S44], and an index on the heraldry site goldarms.narod.ru gathers lists of the families entered in the books, guberniya by guberniya. [S45] Search the book of the guberniya where the family was registered, read the part that matches how it gained its nobility, and do not read a personal noble's absence from the book against the status.

If the bracket is open, record it as open. Do not fill the gap by assuming the status was inherited.

**Date an admission even when the origin is missing.** Take the year attached to «приписаны в мещане» as the year of townspeople registration for the people named [S181]. The community author reports this wording with an admission year and leaves the Yeysk Fortification household’s origin unresolved [S178†]. If the remark gives only the receiving society, leave the prior estate and locality open and look for the admission papers (§4).

**Look for a certificate attesting мещанин registration.** Follow the advice reported in the community excerpt and look for an «удостоверение» from the registering town [S137†]. Copy the issuing office, town and date attested. If the certificate gives a family-list entry number, use it to find the household in that list [S141]. Date admission from the admission record.

**Read the signature clause of a court petition.** Look for the signer’s registering town and guild next to «руку приложил» [S90]. According to the supplied community excerpt, a Klin petition gives the guild in this clause [S89†]. Enter the designation on the petition date, then compare earlier dated entries for the same person to bracket any guild change.

**Date the change to «крестьянин-собственник».** Under the 1861 redemption regulation, find the date set for issuing the loan in the approved redemption papers. Enter it as the effective date for the rural society or households the transaction covers [S158].

To test the Savinkovo transition reported in the supplied community excerpt [S159† @2026-12-12], compare the household’s entries in the Three Hierarchs parish birth register, catalogued as 1863–1890 at ГАТО ф. 93, оп. 1, д. 1077 [S160 @2026-12-12]. Use the landowner named in the entries to identify the corresponding redemption file (§2).

**Date the order, enrolment and issue separately.** Copy any proposed start of enrolment from the minute and give the order its own date [S28]. Where the minute orders reports back, look for the duma’s confirmation of enrolment and the district treasury’s confirmation that the trading certificate and any shop tickets were issued [S28]. Under the 1824 rules, the town’s удостоверение of payments and guild was presented to the district treasury to obtain the trading свидетельство [S80]. Keep those two documents distinct in the timeline.

**Choose the legal text and release papers by date and prior estate.** For a privately owned peasant entering town status after manumission, look for the landowner’s release (отпускная or вольная) [S28], [S79]. Article 79 of the 1785 Charter addresses released serfs [S79]. For a nineteenth-century transfer, check the code edition and supplements in force on the date of the decision [S78], [S88].

**Keep «по увольнительной» as the stated basis of merchant enrolment.** The wording appears in an enrolment remark quoted in the community post, according to the supplied excerpt [S176†]. Enter the year attached to «записаны в купечество» for each person the remark covers. A release could come from a palace volost [S177]. Take the issuing authority and the date of release from the release itself or from an explicit reference to it.

**Check whether a grant changed a palace-peasant household’s status.** Record «дворцовые крестьяне» on the date of the revision. If the family later appears under a private landowner, look for a grant of the village, the explanation reported in the supplied community excerpt [S223†]. Read the grant and any attached schedule for the date, grantee, village and whether its peasants were included [S224]. Compare the household’s entries in the palace return and the return under the grantee. Keep the change bracketed by dated entries until a record establishes when the grant took effect for that household. For the Bogoroditsk lead, start with Paul I’s order of 12 November 1796 (Old Style), which names the Bogoroditsk volost and excludes its district town [S225].

**Read a manumission remark person by person.** Assign the date in «отпущен на волю» to the person or people the remark covers. The community author reports a revision entry recording the husband’s release alone [S106†]. Check the corresponding отпускная for who was released [S107]. Leave a spouse’s or child’s release date open until a dated record establishes it.

**Follow the court reference in a manumission remark.** From a remark like the one reported in the supplied community excerpt [S226†], copy the court name, decision date and decision number. Keep the return’s date with the original entry and log the decision on the date cited in the note. Use the date and number to check the named court’s session journal or register of decided cases and locate the ruling [S228], [S229]. Read the ruling and any отпускная to distinguish an order releasing the person from attestation of an existing deed [S227]. Enter the effective release date only when the wording establishes it.

For the Kashira uezd court of Tula guberniya, start with ЦГА Москвы, ф. 2150, оп. 1 [S228 @2026-12-12], [S229 @2026-12-12].

**Date private release and town enrolment separately.** When a mediator’s report puts a landowner’s release before promulgation of the 19 February 1861 reform, as reported in the Klin excerpt [S94†], record «до обнародования» as a bound on the release. Check the release deed for when it was issued and whether it was attested before promulgation [S98]. Take the date of enrolment in the named мещанское общество from the admission record [S99].

**Check the enrolment surname against the next revision.** If a freed serf’s enrolment in the Tula мещане gives the former landowner’s surname, check the next townspeople’s return before carrying that surname forward [S120]. Match the entry by given name, patronymic, age and any transfer remark [S121]. The community author reports in the supplied excerpt that the next revision recorded the man’s own surname in one such case [S119†].

**Read the state-peasant transfer papers for each condition.** Under the 1832 code, look for the village society’s certificate that dues and arrears were clear and the land would continue to be cultivated [S78]. Check for an advance or deposit of three years’ taxes at the new rate if the receiving society demanded it. Look for earlier urban work or habitual residence in the petition and date those separately from the transfer [S28], [S78].

**Follow the petition through the two Treasury Chambers.** Under the 1832 code, the chambers of both guberniyas handled a state peasant’s transfer between provinces. The destination chamber checked consent of the town society through the duma or ratusha, and the origin chamber verified the village society’s release. Follow a case to the Senate via the finance minister only where the chamber referred a difficulty unresolved by general law [S78]. Keep town society consent to the transfer separate from admission to a guild [S28], [S78].

**Track old dues alongside new registration.** Under the 1832 code, state peasants remained liable for village dues until approval, and coachmen who transferred individually with their families retained their coachman obligations [S78]. If an old assessment overlaps new registration, check both lists in the next surviving revision and use the approval or enrolment record to date the status change [S28], [S78].

**Trace each tax demand through to payment.** When a district treasury still assesses the old revision count, follow that assessment through the rural society that collects for it [S100], [S101]. Log any claim by the receiving town society separately, with the charge and period it names. According to the Klin excerpt, two demands could reach the same people while payment differed by person [S94†]. Use the societies’ collection accounts or receipts to establish who paid whom for the period [S101].

**Trace passport-booklet dues through the registering society.** For cases governed by the 1894 residence rules, use the registration named in the parish entry to find the society’s assessment (раскладка), following the lead in the community excerpt [S23†]. For dues entered in the booklet, the rules directed мещане to pay the registering society’s office and allowed сельские обыватели to pay at a treasury where they were staying [S166]. Record the receiving office named on the receipt or payment endorsement [S166].

**Date entry into the Orthodox clergy from the admission papers.** Record seminary graduation as education [S104]. For a candidate from a taxable estate under the 1857 code, look for the prior society’s release and the civil decision on admission to the white clergy [S103]. A parish post could precede ordination to the priesthood, according to the community excerpt [S102†]. Date the parish appointment from the consistory file and any ordination from the bishop’s certificate [S105].

**Establish a priest’s child’s own estate.** Check the child’s schooling, following the advice reported in the supplied community excerpt [S191†], and record it as education. Under the 26 May 1869 reform, read a child’s listing in the father’s clergy return as a record of family relationship [S192]. Check the child’s own church appointment or a dated record that states the child’s estate. Under the 1871 rules, test hereditary honorary citizenship for a priest’s child without higher estate rights [S192]. Look for the child’s certificate in the consistory for the father’s place of service under the 1872 procedure [S192].

## 4. Choose the record series by the acquisition date

The 10th revision (1857–1859) was the last; later revision-list files also survive. [S16] Town lists of that revision are usually dated 1858 and are called the 1858 revision below. Compare the acquisition date or bracket with that revision before you send anyone to a revision list. [S10] For an Orenburg Cossack household after 1834, check the holding archive's inventory for which revisions exist; see [revision-list household chaining, step 10](russian-revision-list-household-chaining.md#10-for-an-orenburg-cossack-household-confirm-which-later-revisions-exist).

**Honorary citizens, whatever the acquisition date.** Go first to the honorary-citizen grant files and formulary lists under the post-1858 branch below; RGIA f. 1343, op. 39 starts in 1830. Do not let the revision cutoff decide their series. [S1], [S9]

**Status held by the 1858 revision.**

**Follow a marriage certificate into the society’s revision.** In the papers of the брачный обыск, read the мещане society’s certificate for the bride’s own registration and the date it attests [S63]. According to the community excerpt, a certificate cites a numbered entry «по 8-ой народной переписи» and gives a second age after «ныне» [S76†]. Read this numbered census reference as the eighth revision [S77], then use the entry number to find the bride in the society’s return. Record the quoted revision age under the revision date and the «ныне» age under the certificate date.

- Read the registering society’s revision for household composition and any explicit residence remark. The Irbit мещане revision of 1858 lists households without their addresses [S8]. In the 1816 Yekaterinburg revision, «имеет жительство у отца своего» places a daughter with her father (GASO f. 8, op. 1, d. 453). Establish the father’s address before assigning one to her [S11].
- Check every sub-series. A participant listed how Yekaterinburg 1858 is split in the GASO catalogue: f. 8, op. 1, d. 1776 (цеховые мещане), d. 1777 (мещане), d. 1778 and 1778а (частные сказки), and d. 1779 (newly admitted мещане). [S3]
- Merchants and мещане of one town and one revision are often in separate дела. Participants cite GAPK f. 111, op. 1, d. 2461 (1834 мещане) and d. 2463 (1834 купцы), while d. 2471 (1850) covers купцы, мещане and цеховые together. If a family is missing from one list, check its remarks and then the other estate's list. [S11]
- A participant cited digitised Yekaterinburg revision lists for купцы, мещане and цеховые on "Поколения Пермского края" (GAPK f. 111, op. 1, d. 2413, 2415, 2416). [S3]
- Read the confession note at the foot of the page for each person. A household can mix Orthodox and Old Believer members. [S3]

**Follow the former town and estate named in the revision.** Read the household head’s remark for the former town, estate and dates [S121]. When it gives only an end year for the earlier status, start with the latest revision before that year and check both registrations if a return falls within it. After finding a household in the townspeople’s returns, check later merchant returns of the original town for readmission. The community author reports a dated end to an earlier merchant registration in one case and re-entry into the merchant estate in another [S122†]. Keep each spell of registration on its own dates.

To work back from Bogoroditsk townspeople to the earlier Epifan merchant registration reported in the community excerpt [S122† @2026-12-11], start with the townspeople’s section in ГАТО ф. 384, оп. 1, д. 10 (Bogoroditsk, 1850) [S123 @2026-12-11] and the merchant section in ф. 362, оп. 1, д. 13 (Epifan, 1834) [S124 @2026-12-11]. According to the community excerpt, the prose and caption name different towns for an 1816 townspeople’s entry, Efremov and Epifan [S122† @2026-12-11]. Check the townspeople’s headings in both seventh-revision files, ф. 371, оп. 1, д. 32 for Efremov [S125 @2026-12-11] and ф. 400, оп. 1, д. 9 for Epifan [S126 @2026-12-11].

**Use a nondeclaration remark to trace former merchants.** When a townspeople’s entry records a transfer from the merchants «за необъявлением капитала», copy nondeclaration as the stated reason and look for the household in the preceding merchant return. Read the remark person by person because relatives can stay in the merchant estate [S149].

For the Belëv transfer reported in the community excerpt [S148† @2026-12-12], start in the townspeople’s section of the 1795 return, ГАТО ф. 402, оп. 1, д. 9 [S150 @2026-12-12], [S151 @2026-12-12]. Then look for the earlier household in the merchant section of the 1782 return, ф. 396, оп. 1, д. 7 [S152 @2026-12-12].

**Follow a second transfer within the same revision.** For the 1782 arrival from the Venev merchants reported in the community excerpt [S144† @2026-12-12], read entry 265 of the Venev merchant return at ГАТО ф. 838, оп. 4, д. 95 [S145 @2026-12-12]. Follow its 1781 enrolment remark back to the Vvedenskaya Church clergy [S145 @2026-12-12]. Look for the earlier household under that church in the 1782 Venev clergy return, ф. 1770, оп. 1, д. 152 [S146 @2026-12-12], [S147 @2026-12-12].

**Follow a Chern townspeople enrolment back to the clergy return.** For the 1784 transfer «из церковников в мещанство» reported in the community excerpt [S205† @2026-12-12] and summarized by «История фамилии» [S206 @2026-12-12], start with the 1795 Chern townspeople’s section in ГАТО ф. 373, оп. 1, д. 13, лл. 404–428 [S207 @2026-12-12], [S208 @2026-12-12]. Use the former estate in the remark to switch to the 1782 Chern uezd clergy return, ф. 323, оп. 1, д. 8 [S209 @2026-12-12]. For a lead to Покровское, use Zaytsev’s index entry «Покровское на Плаве» to find a candidate parish heading [S207 @2026-12-12]. Match names, ages and household relationships across the two returns.

**Keep the search in the same town when the arrival remark says «того же города».** According to the supplied Belëv excerpt, a merchant return records an arrival from the same town’s мещане [S133†]. Enter the year in the remark as an estate transfer [S134]. Start with the latest revision of that town’s мещане taken before the transfer. Date any residential move from separate evidence.

In Belëv, start with the merchant returns for 1833–1834 in ГАТО ф. 392, оп. 1, дд. 25–26 [S135 @2026-12-11]. For a transfer after the seventh revision, check the 1816 townspeople’s returns in ф. 393, оп. 1, дд. 11–12 [S136 @2026-12-11]. Use the мещане section in the combined file д. 11 [S136 @2026-12-11].

**Follow a Tula transfer back to the coachmen’s returns.** If a revision remark dates admission to the Tula мещане from the ямщики, as reported in the community example [S66† @2026-12-11], use that date to switch to the coachmen’s returns in earlier revisions. For Tula city, Zaytsev indexes the seventh revision (1815–1816) at ГАТО ф. 327, оп. 1, д. 11 [S67 @2026-12-11]. For the sixth revision, the 1811 file title includes мещане, купцы and ямщики [S68 @2026-12-11]. Go to the ямщики leaves at ф. 328, оп. 1, д. 9, лл. 694–710 [S67 @2026-12-11].

**Trace Klin coachmen by their recorded category.** Read «ямщики Клинского яма» as a community enrolled for state transport and postal duty [S95]. According to the community excerpt, Klin coachmen later appear as «государственные крестьяне» [S94†]. Search both headings and follow the same household across dated entries before assigning a change of category [S96].

For early Klin coachmen, start with the returns for 1723–1724 in РГАДА ф. 350, оп. 2, ч. I, д. 1371. Check the headings within the file because the inventory entry also lists other groups [S97 @2026-12-11].

**Status acquired after the 1858 revision.**

The original 1858 return predates the new status [S10]. Check the following series.

- **Later revision tales of a single estate.** Some archives hold revision tales of one estate compiled after 1858, so read the registering society's inventory for them first. The Astrakhan treasury chamber's fond in the State Archive of Astrakhan Oblast holds revision tales of the мещане of Astrakhan and its guberniya for 1858–1877 (f. 687, op. 2, d. 2144) and for 1880 (d. 2508) [S47 @2026-11-15], [S48 @2026-11-15], and the Orenburg town duma's fond holds supplementary tales of the 10th revision for the town's мещане, 1859–1862 (OGAOO f. 368, op. 1, d. 531). [S49 @2026-11-15] A genealogist says such tales were compiled by estate in some regions from 1858 to 1897 [S46 @2026-11-15]; no file later than 1880 was checked here. Take each file's dates from the file, not from the inventory range.

- **Admission (причисление) and transfer files.** Participants cited GASO f. 8, op. 1, d. 1922 and 1922а (1864, works people discharged into the town мещанство) and d. 1935а (1867, an enrolment file for the мещанское общество). [S3] For a works serf in 1858 described as a Kungur мещанин by 1867, the reported lead is Kungur city archive f. 585. Request its inventory for lists, a revision and admission petitions after 1864 [S10].
- **1874 conscription family lists and later call-up lists in the city administration (городская управа) fund.** These substitute for revision lists at household level. A participant cited GASO f. 62, op. 1, d. 27а (Yekaterinburg мещане family list, 1874) and d. 28 (call-up lists 1878–79). [S3]
- **Honorary-citizen grant files.** Choose the inventory in RGIA f. 1343 by status and date. Op. 39 (1830–1890) and op. 40 (1890–1917) cover hereditary grants [S56], [S57]. The op. 41 heading covers personal grants from 1833–1917, although the fond summary starts that series in 1890 [S58], [S59]. Op. 47 (1897–1917) says only «почетного гражданства», and the fond summary groups it with hereditary grants. Read the individual grant before assigning a status [S59], [S60]. Also check the provincial archive [S1]. Provincial formulary lists can record the grant, including the cited GAPK f. 36 and f. 111, op. 1, d. 1030–1034 [S9], [S12].
- **For merchants of any date**, a participant listed these series:
  - guild-certificate cases and registers of trade certificates;
  - family lists of the мещанское and купеческое общества;
  - declarations of people who wished to join a merchant society;
  - lists of property owners;
  - alphabetical lists of a province's merchants.
  Follow the footnotes of local merchant studies to the relevant society and fonds. For a transfer, search both towns’ first-guild records. The reported 1914 transfer from Vasylkiv to Kyiv has a specific file reference, RGIA f. 573, op. 13, d. 15303. Verify the file for registration and look elsewhere for evidence of a residential move [S2].

- **Moscow мещане: find the sloboda, then the family number.** Catalogue data of the Central State Archive of Moscow (TsGA Moscow), as listed by NashiPredki, give f. 5 as the Moscow мещанская управа with one inventory [S17 @2026-11-08] and title the 1782 revision books of Moscow merchants and мещане («купцов и мещан») by sloboda, for example Taganskaya (f. 51, op. 18) [S18 @2026-11-08]. A genealogist's 2024 account says that metrical books, revision lists and confession lists name a family's sloboda, that f. 5, op. 1 holds alphabetical lists of мещане by sloboda and sloboda books in which each family has its own number, and that the sloboda's alphabetical list should be ordered first when the number is unknown [S19 @2026-11-08]. Record the sloboda in the registering-society field (§1), not as an address. Citations from before 2013 may name the Central Historical Archive of Moscow (TsIAM), which Russian Wikipedia says became part of TsGA Moscow in April 2013 [S20 @2026-11-08]; check file numbers in TsGA Moscow's own inventory before citing them.

- **Moscow sloboda books: go from the revision numbers to the revisions.** A sloboda book gives each family's numbers in the 9th (1850) and 10th (1858) revisions and when and from which estate each man entered the мещане. [S19] Open the 1850 and 1858 revisions by those numbers, take a post-1858 admission date from the column on entry into the мещане (§3), and read the «Приметы», occupation and remarks columns for passports and addresses. [S19], [S37]

**Follow the document cited in the Moscow admission column.** Read «Когда и из какого звания поступил в мещанство» for the stated basis of admission, as discussed in the community excerpt [S37†]. Where the column gives a document date and number, copy them with the prior estate and use them to find the admission decision [S175]. Leave the grounds open if the column gives only a date and prior estate.

**Check the court column in a Moscow sloboda book.** Look for «Кто был под судом и чем дело кончено» [S19]. According to the supplied community excerpt, one entry records a court sentence and cites the admission decree [S222†]. Copy the admission decree’s date and issuing authority from the admission entry. Record the court note separately with the ruling date, offense and sentence as stated. For a justice-of-the-peace ruling, use the court and decision date to locate the judgment in the judge’s book or case protocol [S132].

**Search separate admission records for Yeysk Fortification.** According to the community excerpt, a separate admission file is a lead for this settlement [S178† @2026-12-12]. Start in the Rostov uezd treasury inventory, ГАРО ф. 376, оп. 1 [S179 @2026-12-12]. For 1862–1863 admissions, check the dedicated townspeople’s return in д. 727 [S180 @2026-12-12]. Check the 1864 file д. 415а, titled «О мещанах Ейского укрепления», for an admission decision covering the household [S180 @2026-12-12]. Match the people and admission dates before linking either file to a revision remark.

**Find Barnaul admission files in Tomsk.** According to the community account, the parish designation «барнаульский мещанин» prompts a search for the society’s records in Tomsk [S142† @2026-12-12]. For early twentieth-century admissions, start with ГАТО ф. 196, оп. 15, дд. 3476–3478. The transcribed inventory lists admissions to the Barnaul мещане and mentions family lists in дд. 3476 and 3478 [S143 @2026-12-12]. Choose the file by the estimated admission date and read the decision for the actual date of entry.

**Read the merchant section of a town’s обывательская книга.** Start with part 2, the guild section specified in article 64 of the 1785 Charter to the Towns [S139]. Copy the guild and the year stated for the entry. If the book gives a range of years, leave the year of admission open until you find a dated entry or certificate.

For Verkhoturye, start with «Обывательская книга города Верхотурья», ГАПК ф. 111, оп. 1, д. 2908, л. 48. The transcribed heading covers first- and second-guild enrolments for 1866–1868 [S140 @2026-12-12]. The community author reports a first-guild entry in the same volume [S137† @2026-12-12].

**Check the certificate for the year you need.** Record the year the merchant certificate covers and look for renewal in the next year before extending the status on the timeline [S28], [S80]. The 1785 Charter specified an annual one-percent levy on declared capital [S79]. The 1824 rules charged fixed amounts for trading certificates [S82]. Read the year’s levy from the applicable rules and payment record.

**Find the certificate in the issuing office’s register.** Follow the district treasury or the municipal or merchant administration named in the transfer papers [S28], [S80]. Search its inventory for «книги записи промысловых и сословных свидетельств».

The Ryazan archive guide lists both kinds of register under district treasuries [S83 @2026-12-11]. The St Petersburg guide lists the merchant board’s certificate-issue registers dated 1857 and 1916 (ЦГИА СПб, ф. 221) [S84 @2026-12-11]. Check the register’s heading and the certificate type before entering merchant status on the timeline.

**Limits on substitute lists.** A participant expected community tax-allocation (раскладка) files to list at most heads of household, not full families. Do not promise family detail from them. [S1]

**Read a substitute list's coverage and columns before you read an absence or an age.** A family list made for the call-up can list males only, and a tax list names only the people liable, so a wife or daughter missing from either says nothing about her death or about who the mother was. Take each age's reference date and each figure's meaning from the column headings, not from the year on the file's label; if the headings leave an age's reference date open, record no birth year from it. The full checks are in [volost and town administration records, step 6](russian-volost-town-administration-records.md#6-record-inspected-entries-as-household-observations).

For hereditary nobility, pair a provincial noble genealogy-book entry with the admission or confirmation file, preserving the province, part and date. The FEEFHS guide reports noble registers among RGIA fond 1343, inventory 51, with family members dispersed through the books; treat that as a finding-aid lead and verify the actual inventory before requesting a file. Its current archival access was not checked here. A surname match in a book does not establish descent from the registered family. [S52], [S53]

**Use the surname to find the Heroldry case behind a Vladimir entry.** For a missing family grant, follow the Heroldry file route reported in the supplied community excerpt [S36† @2026-12-12]. In RGIA f. 1343, choose the admission or confirmation inventory by period and the surname as entered in the book. For an 1830s entry under Е–Ж, start with op. 21 [S230 @2026-12-12], [S236 @2026-12-12]. Match the person and province in the case. For the provincial decision, check the assembly’s journals and genealogy-book admission papers in ГАВО ф. 243 [S231 @2026-12-12].

**Follow a police inquiry into the noble deputies’ files.** When a Tula police inquiry refers disputed nobility to the provincial noble deputies’ assembly, as reported in the community excerpt [S39†], look for the reply and any earlier admission case it identifies. If a petition cites an older family petition, use its year and any named petitioner to find the earlier file and its journal entry. The community author reports following such a citation to an earlier petition [S39†].

At ГАТО, look in fond 39, opis 2 for the admission case and in opis 1 for the assembly’s journals by year [S127 @2026-12-11].

**Extract the petition’s evidence and find the decision.** Copy the generations it names, the ancestors it places in service and the village and uezd of any claimed land grant, as reported in the community excerpt [S39†]. Use those details to look for the cited service and grant records [S128]. Find the assembly’s dated decision in the case or its journal. Record whether it ordered entry or deferred it, and which relatives it covered. Leave admission open when all you have is the petition [S128], [S129].

**Look up Vilnius guberniya noble families by district and surname.** Follow Lituanistika’s open-access link to Czesław Malewski’s *Rodziny szlacheckie na Litwie w XIX wieku* (Instytut Historii PAN, 2016, ISBN 9788363352752). Start at Lida (p. 33), Oszmiana (p. 236) or Wilno (p. 383), then look up the surname alphabetically. Where given, record the date nobility was verified, places of residence or landholding, estate size and number of peasants. The study draws on church registers, parish lists and the Vilnius Noble Deputation registry; use the dates and places to search those records. Leave the family’s status open if the surname is absent, since the study covers landowning and settled nobility. [S64 @2026-12-06], [S65 @2026-12-06]

**Check the bride’s surname and village in Chernopyatov’s Tula genealogy.** Open V. I. Chernopyatov’s *Родословец. Материалы*, vol. 3 (XII), part 6 (1909) [S219]. Compare both the surname and village from the marriage entry with the pedigree, following the lookup reported in the supplied community excerpt [S218†]. Use the pedigree’s names and places to choose earlier revision or service records. Establish each generation’s relationships and estate from dated records.

## 5. Search where the family actually lived

- Search the metrical books of the works, village and town parishes where the person lived or traded, not only the registering town. The threads document "[town] мещанин", "временно проживающий" and "[town] купецкий сын" entries for births, marriages, deaths and godparents in Nevyansk, Shuralinsky, Rezh, Polevskoy and other works parishes (GASO f. 6, various inventories). [S3], [S6], [S7]
- Check the parish name and inventory before declaring a gap. The reported 1905 start for Yekaterinburg’s Holy Trinity Edinoverie books misses GASO f. 6, op. 9, d. 860: the inventory lists Holy Trinity parish registers for 1891–1895 [S3], [S61]. Check the volume for the event and year you need.
- An age or date mismatch between a candidate and the expected person lowers the candidate's rank but never excludes the candidate.

**Trace the former village when the transfer decree is missing.** Keep the revision remark as evidence for the transfer it records [S114]. According to the community author’s advice, search the candidate parish’s metrical books for years before enrolment [S113†]. Use the village and volost in matching entries as leads to the household’s earlier registration (§1) [S92].

**Search the destination town’s confession lists before enrolment.** Use the admission year in the revision remark for the start of мещане registration. According to the supplied community excerpt, the family may already have been living in town [S220†]. Check the town’s Orthodox parish confession lists from before that year. Use the earliest matching entry that places the household in town to establish residence by that date [S221]. Leave the date of the move open unless a record specifies it.

**Test a seasonal stay before dating an urban move.** When a Moscow metrical entry names a peasant registered elsewhere, compare dated residence wording in the city and home-parish registers. Test an urban winter stay and a return for sowing or harvest as one possible sequence, as described in the community excerpt [S23†]. Check the season against the person’s documented work [S167]. Leave permanent settlement open until a dated record supports it.

## 6. Treat catalogue annotations and absences as leads

- Before you rely on a case title taken from a catalogue annotation, check its years and, where relevant, its geography. [S2]
- A merchant’s absence from his town’s 1850 revision cannot establish later enrolment or a trading address elsewhere [S7]. Check the other estate’s list and the next revision (§4), then look for an admission or transfer between societies. Record the missing entry until a dated record explains it.

- **Search the state-peasant lists of the same revision for однодворцы or пахотные солдаты.** A Tula household appears among the state peasants in 1850, before the 1866 reclassification, although the revisions of 1782–1834 list it among the однодворцы [S38], [S39]. For пахотные солдаты, search under both казённые and государственные крестьяне [S40], [S41]. A second Tula household is labelled пахотные солдаты in 1816, крестьяне казённого ведомства in 1834 and государственные in 1850 [S42]. Match family members across revisions and preserve the wording at each date.

**Read «из дворян в однодворческий подушный оклад» as a change of assessment.** According to the community excerpt, this wording appears in a Tula revision [S85†]. Read it as entry into the odnodvortsy poll-tax assessment from the nobility [S86]. Apply the remark to the people it names and trace that household forward under both «однодворцы» and «государственные крестьяне» [S87].

**Use a grave inscription to test an estate change.** According to the supplied excerpt, the community author suggests comparing the estate stated on a historical grave marker [S72] with the village’s peasant-return heading when a person is missing from those returns [S69†]. If the inscription names a different estate, search that estate’s series. Confirm and date any transfer from a revision remark or admission record.

## Output: status timeline and series worklist

For each person, give:

- **Status timeline:** one row per observation, with status as written, registering society, residence wording, occupation, origin estate, and acquisition date or bracket. Each row carries its locator.
- **Chronology check:** for each claimed status, the result (consistent, anachronistic, or untranslatable back to a real estate) and the reason.
- **Series worklist chosen by date:** revision-list sub-series, admission and petition files, 1874 family lists and call-up lists, grant files, merchant series, and residence-parish metrical books. Each row gives the fund and the coverage as a participant reported it, and is marked inspected or uninspected.
- **Gaps:** open brackets, missing books and unchecked inventories, kept as gaps.

---
id: "catholic-parish-diocesan-record-recovery"
title: "Recover a Catholic sacramental entry through parish, diocesan and successor holdings"
summary: "Search for a Catholic sacrament across the parish, nearby parishes, the diocesan copy, the successor custodian and dispensation files."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "CATHOLIC-PARISH-DIOCESAN-RECORD-RECOVERY-01", "text": "State negative results only for the holdings you actually inspected."}]
handoff: []
checked: "2026-11-04"
checked_basis: "opened 2026-11-04"
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["request", "third-party-tool"], "contact": []}
router: {"section": "Records by type", "group": "Church records and civil registers", "order": 3630}
---

# Recover a Catholic sacramental entry through parish, diocesan and successor holdings

Use this recipe before you conclude that a Catholic baptism, marriage or burial does not exist or that a register was lost. Use it when one parish search or one online collection has failed, when a parish name matches several churches, when a parish has closed or merged, or when the spouses in a marriage may have been related. It builds a holdings register: the parish that kept the register, alternative parishes, the diocesan copy, the successor custodian and any dispensation file, each with the level actually inspected.

For Irish parishes and the National Library of Ireland (NLI) images, use [Irish Catholic parish image recovery](irish-catholic-parish-image-recovery.md). For FamilySearch Catalog and DGS steps, use [FamilySearch practical record workflows](familysearch-practical-record-workflows.md). For cemetery follow-up, use the [burial evidence packet](burial-evidence-packet.md). For identity and kinship rulings, and for comparing a register with its copy, use [evidence/proof judgment](evidence-proof-judgment.md).

## Contents

- 1\. Find the parish that kept the register, not just a church name
- 2\. Widen the search in a fixed order and record each step
- 3\. Record originals and copies as separate holdings
- 4\. Treat an online miss as a coverage question first
- Coutances and Avranches marriages
- Croatian-language confirmation registers
- St. Leo’s confirmations in Denver
- 5\. Search dispensations and status proofs as separate records
- 6\. Check for batch recording before using exact dates and places
- 7\. Read names in sacramental entries
- Output: holdings register

## 1. Find the parish that kept the register, not just a church name

- Begin with the town or address and the event date. Do not begin with the dedication name. Patron names repeat, so a single country can have several parishes with the same name. Record every candidate as *dedication + town + diocese*. Never record it by dedication alone. [S4 @2026-11-19]
- Search a Catholic directory for the town or address and confirm the parish against a map or catalogue for the event date [S2 @2026-11-19], [S3 @2026-11-19]. If an [AI documentary search](ai-for-documentary-records.md) suggests a parish, check the same town, dedication and diocese before using it to select a register.
- If the event took place at a chapel, mission or subsidiary church served by a visiting priest, search the parish church's books first. Registers were kept at parish level. The priest brought his notes from secondary churches and pastoral centres back to the parish register. An entry may or may not name the other building. [S1 @2026-11-19], [S2 @2026-11-19], [S3 @2026-11-19]
- Modern directories show today's parishes. Parishes split, merge and close, so check the candidate against historical boundaries or diocesan maps for the event date. Also note adjoining parishes that were created later or earlier. [S3 @2026-11-19], [S11 @2026-11-19], [S12 @2026-11-19]
- **Switzerland: route by canton, confession and place of origin.** For a Swiss citizen, a civil-status event is registered where it happened and also at the place of origin (Heimatort, lieu d'origine), which can differ from the birthplace and the residence. Nationwide civil registration began in 1876; before that, the church registers are the record, and Reformed and Catholic parishes kept separate ones. [S17 @2026-11-19] Check the canton's holdings first, because some cantons kept civil registers earlier: Geneva's civil registers start in 1798, for the city and for the rural and suburban communes. [S23 @2026-11-19] Look for those registers in the parish or communal archives, and ask the cantonal state archive, which keeps directories of them. [S17 @2026-11-19] Access to recent family registers needs permission from the competent supervisory authority. [S17 @2026-11-19] Do not send the request to the Swiss Federal Archives. Civil status is a communal and cantonal matter, and the Federal Archives mainly hold files on people who dealt with federal authorities, such as refugees and emigrants. [S18 @2026-11-19]

**Matricula map.** To find candidate parishes around the event locality, open *Map* (*Landkarte*) [S95 @2026-12-11] and enter the locality in the map's search box [S96 @2026-12-11]. Confirm which parish served the locality at the event date before selecting a register.

**Germany's current parish finders.** Use the result as a lead to today's parish office. Confirm the serving parish for the event date separately.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A street, house number or locality tied to someone who may be living can disclose their address to the Diocese of Mainz or the Diocese of Eichstätt. Follow the [Living people rule](../SKILL.md#living-people) and answer the privacy gate in `SKILL.md` before entering any of their address details.

- Enter the street and postal code in Mainz's *Pfarreifinder* for dioceses in the Mainzer Meldewesen-Verbund [S154 @2026-12-12], [S155 @2026-12-12], [S156 @2026-12-12].
- For an address in Bavaria, enter the street, house number and locality in Eichstätt's *Pfarreienfinder* [S154 @2026-12-12], [S157 @2026-12-12], [S158 @2026-12-12].
- If you know the parish name and need its present office address, search by parish name in the nationwide *Pfarreienverzeichnis*. Match the locality before using the address [S154 @2026-12-12], [S155 @2026-12-12], [S156 @2026-12-12].

**Suppressed German parishes.** If the parish is missing from the modern *Pfarreienverzeichnis*, keep its historical existence open [S154 @2026-12-12], [S155 @2026-12-12]. Search CompGen's *Geschichtliches Ortsverzeichnis* (GOV) by the patron's name and locality [S154 @2026-12-12], [S159 @2026-12-12], [S160 @2026-12-12]. Match the Catholic parish object to the event date before choosing a register [S160 @2026-12-12].

**Poitiers baptisms for Sainte-Triaise.** For a 1620s baptism associated with Sainte-Triaise, look for the Saint-Hilaire-le-Grand baptism register covering the target year [S209]. The collegiate church housed the font used by Sainte-Triaise [S211], [S212]. Record the mother's stated parish separately from the church of baptism [S209].

**Guesnes villagers and Dercé.** For a baptism or marriage involving a Guesnes villager in the 1640s, check Dercé's parish series for coverage [S209 @2026-12-12], [S213 @2026-12-12], [S214 @2026-12-12]. The Cercle Généalogique Poitevin's listing starts Dercé's baptism and marriage rows at 1675, so leave a 1640s event unresolved if you cannot locate earlier coverage [S215 @2026-12-12]. Use the 1671 agreement at Saint-Jean-de-l'Habit to date permission for villagers to attend Mass. Require separate evidence to place a baptism or wedding at the chapel [S213 @2026-12-12].

**Vepriai and Upninkai.** For nineteenth-century Vepriai (Wieprze), look for the combined parish name reported in Paczkowski's search-result excerpt [S218† @2026-12-12]. Use *Upniki–Wieprze* in Polish sources [S220 @2026-12-12]. For records from before the parish seat moved to Vepriai in 1845, include the Upninkai parish books for events at its Vepriai filial church [S219 @2026-12-12]. After the move, check the shared *Upninkų–Veprių* books through 1904. For 1905 onward, check the separate series [S219 @2026-12-12]. At the Lithuanian State Historical Archives, check fond 1391, inventory 1, under Veprių and match the event type to an individual volume [S219 @2026-12-12].

**Colonial Maryland private chapels.** If the parish search misses a burial from the period when Maryland restricted public Mass, identify private homes or chapels that served local Catholics [S146]. Include any documented burial ground at the worship site [S145], [S147]. For Upper Zachia in Charles County, use the parish history to locate the early mission [S148] and Maryland Historical Trust inventory CH-620 to locate Old St. Peter's Cemetery at the Reeves Chapel site [S147]. Verify the cemetery's use in the target period before assigning a colonial burial to it.

For a colonial Upper Zachia baptism or marriage, keep private homes and chapels among the possible venues when the locality had no public Catholic church [S151], [S147]. Follow the visiting Jesuits to St. Ignatius at St. Thomas Manor (Chapel Point) when identifying which registers to check [S147], [S152].

**Louisbourg funeral venues.** Include Saint-Louis, the King's Bastion military chapel, for civilian Catholic funerals from about 1735, when it began serving the parish of Notre-Dame-des-Anges [S117], [S118]. For a civilian funeral in the late 1720s or early 1730s, check the Récollets' chapel [S118]. Keep the funeral venue open if the entry names only a burial place.

For a Louisbourg burial in 1722–1738, use Archives nationales d'outre-mer reference *COL G1 406/118p.* in the Archives de la Nouvelle-France catalogue. Browse *Sépultures* for 1722–1728 and the combined *Baptêmes, Mariages et Sépultures* for 1728–1738. Check both parts for 1728 [S119 @2026-12-11].

## 2. Widen the search in a fixed order and record each step

If the parish that kept the register has no entry, check these in order. Record a separate row for each, with the reason you checked it:

1. **Other parishes in the same town.** A family could use a neighbouring parish, for example because they disliked the priest. [S4]
2. **For a marriage, the bride's parish first, then the groom's.** Marriage in the bride's parish was the usual practice, so search it first. There are exceptions, so a miss there sends you to the groom's parish. [S4], [S10]
3. **The diocesan copy series** (step 3).
4. **The successor parish.** In Philadelphia, the records of a closed or consolidated parish went to one designated holding parish. The archdiocesan archive (now the Catholic Historical Research Center, CHRC) sends requesters to that parish and uses parish boundary maps (for 1891, 1921 and 1971) to place an address in its former parish. Elsewhere, ask the diocese which parish received the registers. Do not assume the nearest surviving church holds them. [S11], [S12]

**A widower's remarriage around Protivín.** For 1780–1830, check the parish serving the groom's residence in the same pass as the bride's [S174], following the suggestion reported in the Předcůvky excerpt [S89†].

**A Lutheran marriage miss in Finland.** If the local Lutheran marriage book is silent, check the groom's parish affiliation at the wedding date and keep the marriage unresolved. According to Kaisa Kyläkoski's indexed account of a Pori case, the groom's Roman Catholic affiliation accounted for the missing Lutheran entry [S164†].

For a marriage in Finland from 1812 through 1855 with evidence of Roman Catholic affiliation, include the Roman Catholic parish of Viipuri (Vyborg), whose jurisdiction extended across Finland from 1812 [S165 @2026-12-12]. Check the Petrograd Deanery of Roman Catholic Churches fonds 1822 at the Central State Historical Archive of St. Petersburg for Viipuri's returns [S166 @2026-12-12], [S167 @2026-12-12]. Confirm that the file covers the parish, year and marriage section before recording coverage. Keep the wedding venue open until an entry identifies it.

**A published baptism with no matching entry.** Browse the original register on either side of the reported date [S125]. If the entry remains unfound, test the date and parish separately [S124]. Widen the date range in the reported parish and check other plausible parishes around the reported date. Log the register and dates inspected for each search.

**A gap in a family's baptisms.** Start with parishes that recorded the couple's other children, including parishes in neighbouring villages. Use any dated account of interrupted parish service to identify other registers to check. When the known baptisms stop, browse later years in the candidate registers, log gaps in coverage and look for the burial of either parent. Keep additional children possible after the last baptism located. [S113], [S114], [S115] Use later baptisms of other households in the same register to document coverage on the dates you find [S124], and keep possible gaps in the intervening span open [S126].

**Siblings baptized in different parishes.** In early seventeenth-century Poitou, use each baptism parish as a lead to the household's residence. Keep both a move and a baptism outside the home parish possible [S209]. The Roman Ritual allowed priests to serve another parish's members in cases of necessity or with permission [S210]. Look for dated evidence of residence before inferring a move, and leave the reason for an out-of-parish baptism open until a source gives it.

**A sibling's baptism after a miss.** When a child's baptism is missing, check the same candidate parishes for a known sibling's baptism [S192]. Record the mother and father as named in the sibling's entry [S192], [S193]. Leave the target child's baptism unresolved.

**Parishes named in a marriage entry.** Record the wedding church and the stated parish of each spouse or parent separately. Use the stated parishes to look for other records of those people. When the entry gives a parish for a parent, keep that association with the parent. [S107], [S110]

In an early French marriage entry, check the margin for each spouse's origin [S209]. Record *natif de* or *native de* as a statement of birthplace [S216]. For *natif de ceans*, identify what “here” refers to from the priest's wording and keep the stated birthplace separate from residence and the wedding venue [S209], [S217].

**Parents' marriage as a baptism lead.** If the child's baptism parish is unknown and the parents' wedding is the only locality clue near the estimated birth date, start with the wedding parish's baptism register. If it yields no entry, check baptism registers of the town's other parishes serving at the time. Keep the child's birthplace and baptism parish open until each is documented. [S149], [S150]

**A parent witnesses a wedding in another parish.** When a marriage or betrothal entry places the parent there as a witness, record the date and place of the appearance [S65], [S208]. Leave residence open even after repeated appearances. If the children's baptisms or burials are missing, search the witness parish alongside the parents' wedding parish. Include the registers serving villages and chapels between them if they are plausible for the family in those years [S208].

**A wedding and funeral at the same church.** If a marriage entry names the wedding church and a separate source identifies it as the funeral venue for someone associated with another family under study, start with the registers of the parish that served the church in the relevant years [S196]. Browse for the couple's children's baptisms, family burials and both family surnames, following the suggestion reported in the supplied transcript excerpt [S195†]. Compare the godparents and marriage witnesses with the people already documented in both families. Require separate evidence for any family relationship.

**Marriage banns.** For a historical French Catholic marriage, check for banns before the expected wedding in each spouse's parish when the parishes differ. If the notices are missing, check the marriage entry for a dispensation from banns. Use a bann to find the celebration entry. [S65], [S70]

In MyHeritage's *France, Church Marriages and Civil Marriages*, open the underlying entry and identify it as a bann, a church marriage or a civil marriage. The collection includes selected banns. Record a bann as notice of an intended marriage and leave the celebration unconfirmed until you find evidence of it. [S70 @2026-11-22], [S71 @2026-11-22]

**Later marriage inquiry.** If the expected marriage entry is missing, inspect the same parish book for a retrospective protocol, including additions outside its listed year span. Keep the protocol date and the wedding date it reconstructs at their respective precision. Work back from independently dated events named in the testimony, such as a first child's birth or a witness's own wedding. Verify a reported same-day wedding in the named person's parish register before using its date as a lead. [S72]

The published Bzí protocol transcription places the inquiry in 1878, outside SOA Litoměřice marriage book L13/21's listed span of 1807–1847, and gives only November 1835 for the ceremony. [S72], [S73]

**Keep the date of a baptism ruling separate from the event it reports.** A Portuguese *sentença de justificação de baptismo* can point to an earlier parish record. Soveral dates the Viseu ruling of vicar general José Vaz Leitão to 19 September 1753 and gives São Miguel do Outeiro and February 1730 for the reported baptism [S246]. His account gives the month without a day. Seek the ruling itself, its testimony and exhibits, and the parish entry for finer detail.

**Check the opening leaves of a mixed register for a later attachment.** The listed Rio de Moinhos (Sátão) *Misto*, PT/ADVIS/PRQ/PSAT06/004/0001, ends on 17 June 1736 [S252 @2026-12-19]. Soveral places Bernardo Álvares Velho’s petition at the front of the book by order of the Viseu chantre dated 20 January 1739 [S251 @2026-12-19]. Follow the stated places separately. Macieira in Santo Adrião do Sul is recorded as the man’s birthplace and the couple’s residence, while Covelo de Paivó in Arouca is given as the woman’s birthplace [S251 @2026-12-19]. Leave the wedding venue and the reason for the attachment open.

**Children's marriages.** When baptisms or a parent's remarriage are missing, search for the children's marriage entries. Use the parents named there to build candidate sibling groups. Follow witnesses explicitly identified as siblings into their own marriages and the parents' burial entries. If a parental pair suggests a second household, check whether the father is the same man in both households and seek separate evidence of the remarriage. [S113], [S115], [S116]

**Parish household books.** For a Roman Catholic parish of the Lviv archdiocese, look for *status animarum* in AGAD fonds 303 as a separate holding. Select the parish and village, then browse by house number if the book is arranged that way. Use the household entries to identify people and dates to follow into the sacramental registers [S133 @2026-12-12].

**Parish and cemetery records for the same death.** For a deceased Catholic, check both the parish death or burial register and the cemetery's interment record, following the advice reported in the supplied transcript excerpt [S195†]. Compare any burial details both give. Record the funeral date and venue from the parish entry and the interment date and grave locator from the cemetery record, where stated [S197].

Treat burial separately. In the Archdiocese of Philadelphia, the archdiocesan cemeteries (for example Old Cathedral, New Cathedral and Holy Sepulchre) were leased in 2013 to StoneMor, which holds their records, and the archive holds no burial records. Parish cemeteries keep their own records. Check who currently operates the cemetery, and do not assume this split applies in other dioceses. [S11], [S12]

## 3. Record originals and copies as separate holdings

- Dioceses customarily made a periodic copy of parish registers, usually yearly, sometimes called bishop's transcripts in English (other countries use other names). This copy can survive when the parish book is lost, so it is a second place to look. [S1], [S2], [S3], [S5], [S6] S1 calls the practice a general tradition, not a fixed rule. Before you rely on it, confirm that a copy series exists for that diocese and those years.
- An online collection may contain only one of the two series. FamilySearch may have filmed the diocesan copy and skipped the parish books, or the reverse. [S3], [S5] For every holding, record whether it is the **parish original** or a **diocesan copy**, who made it, the years it covers, its locator, and whether you inspected an index, a catalogue entry or the image.
- A copy and its original are not independent corroboration. If they differ, keep both readings ([evidence/proof judgment: compare the creation stages](evidence-proof-judgment.md)).
- If a priest says the registers are missing or burned, record that as his statement. Then look for the diocesan copy before you write that the register is lost. [S3], [S7]

**Poland.** If the parish lacks the register or target year, check the diocesan or archdiocesan archive for that parish's *księgi metrykalne* [S61 @2026-11-20]. At the Archdiocesan Archive in Poznań, search by parish name [S62 @2026-11-20] and check for deposited parish originals as well as duplicates [S63 @2026-11-20]. Compare the years each holder lists for the sacrament and record the archive's call number and whether it identifies an original or a copy.

**East and West Prussian microfiches.** For a Catholic parish, follow the Regensburg microfiche lead reported in the CompGen search-result excerpt [S221† @2026-12-12]. In the diocesan archive's *Kirchenbücher aus Ost- und Westpreußen* inventory, match the parish, event type and year, and record the fiche's *Signatur* [S222 @2026-12-12], [S225 @2026-12-12]. For a returned original, look to the responsible diocesan archive in Poland and verify that archive's locator [S226 @2026-12-12]. For Silesia and other formerly German settlement areas, treat Regensburg's few originals and fiches as supplemental holdings. Keep the search open after a Regensburg miss [S222 @2026-12-12].

**Mérida–Badajoz parish fonds.** At the Archivos Eclesiásticos de Mérida–Badajoz, locate the parish fonds by its archpriest district (*arciprestazgo*) and then by parish. Search the parish's sacramental books and follow a marriage into its marriage files. Check parish foundation and account records separately when the question concerns those activities. [S74 @2026-11-22], [S75 @2026-11-22]

**Würzburg parish and curacy papers.** Use a register note about a local event, a confraternity or a priest's observation as a lead into the papers of the same parish or curacy [S168 @2026-12-12], [S169 @2026-12-12]. Check the diocesan *Pfarr- und Kuratiearchive* listing for the fonds and its *Findmittel* column for a reading-room finding aid [S173 @2026-12-12].

## 4. Treat an online miss as a coverage question first

**Early registers.** Use the local inventory to establish the first surviving year for the place and sacrament. The Council of Trent's 1563 decree called for marriage registers and for recording baptismal sponsors [S64], [S65]. Search for earlier books when the event predates the decree. Florence's San Giovanni baptistery began recording baptisms in 1450 [S66].

**Early Catholic metrical books in the Russian Empire.** Check parish books for events before 1826, when the standard form was prescribed [S241 @2026-12-12]. For the 1710 start reported in the community excerpt [S240† @2026-12-12], check the St. Catherine baptism books in fond 347 at the Central State Historical Archive of St. Petersburg [S242 @2026-12-12]. Establish coverage separately for each parish and sacrament.

**Fredericia marriage coverage after an Odense probate lead.** When a probate names a priest’s denomination and town, use both to identify the likely congregation. Brejl’s Odense Byfoged abstract 903 (10 January 1693, fol. 104B) reports that a Catholic priest in Fredericia married the widow. Record the probate date separately and check the original for the wedding date and locality [S243]. The mixed Fredericia Catholic parish book C599F.1 spans 1685–1905 [S245]. Rigsarkivet lists marriages (*Viede*) for 1696–1891 [S244]. For a wedding placed before 1696, record the listed coverage gap and look for another early holding before ruling out a marriage record.

**Upper Zachia marriage coverage.** Record the 1866 fire at St. Ignatius, Chapel Point, as a documented loss of church records and leave the fate of the target marriage volume open [S151 @2026-12-12], [S152 @2026-12-12]. Log the Upper Zachiah St. Ignatius portion of Maryland State Archives reel M1462 (1852–1870) separately and mark it outside the eighteenth-century search window [S153 @2026-12-12]. Keep the marriage unresolved when the surviving records leave the target years uncovered.

**La Rochelle siege gap.** For a Catholic burial sought at Sainte-Marguerite, log a coverage gap between the last entry on 13 July 1627 and the resumption on 6 November 1628 [S107], [S108]. Leave the burial unresolved if the expected date falls within the gap.

**La Rochelle after the siege.** Start at Sainte-Marguerite for Catholic baptisms at the resumption of worship, even if the family belonged to another city parish [S107], [S109]. The baptism entries resume on 10 November 1628 [S108]. For burials starting 6 November 1628, check the alphabetical table in the 1628–1636 Sainte-Marguerite burial register. It includes burials at Sainte-Marguerite and in the city's five parishes [S108].

**La Rochelle's Sainte-Marguerite baptisms.** For the 1620–1639 volume, open *Ms 253* under *La Rochelle → Collection communale* in the Charente-Maritime departmental archives viewer [S204 @2026-12-12], [S205 @2026-12-12]. Check this book for baptisms at the chapel even when a different city parish is named for the family. Record the parish named in the entry separately from the chapel [S206 @2026-12-12].

**Eighteenth-century places south of Maryland.** Keep Catholic affiliation open after a local register miss. Date each parish and its surviving registers separately. The reported regional cutoff of 1796 [S91] would exclude St. Mary's in Charleston, established in 1789 [S92], and St. Mary's in Alexandria, founded in 1795 [S93]. If the event predates the local parish, trace visiting clergy and check parishes across jurisdiction lines. For late-eighteenth-century Alexandria or Dumfries, Virginia, include Holy Trinity in Georgetown, whose early parishioners came from both places [S94].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A marriage search can send the spouses' names and wedding date or place to Ancestry. If either spouse may be living, answer the privacy gate in `SKILL.md` before submitting their details.

**Atlanta sacramental registers.** Search Ancestry collection 62456 for an Atlanta-area Catholic marriage [S161 @2026-12-12], [S162 @2026-12-12]. Ancestry titles it *Atlanta, Georgia, U.S., Catholic Archdiocese of Atlanta Sacramental Records, 1840–1984* [S163 @2026-12-12]. Check the archdiocese's parish list, then open the register image to confirm the parish, sacrament and year before counting the search as coverage [S161 @2026-12-12], [S162 @2026-12-12].

## Coutances and Avranches marriages

In its July 2022 collection announcement, MyHeritage described *France, Coutances and Avranches Diocese, Catholic Parish Marriages* as an index with images of marriages from 1692 onward. [S257]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before submitting the spouses’ given names and surnames to MyHeritage’s Coutances and Avranches Catholic parish marriage collection, verify the destination, access and exact return scope, including any linked images and relatives’ details. Clear all identifying data for this submission and also obtain any required permission from living people. Keep the search local if any condition remains unverified. The researcher performs the search and inspection in MyHeritage manually. External AI assistance uses permitted independent records and notes free of site content. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Verify current access and coverage for the parish and year. Have the researcher manually search the MyHeritage collection with the spouses’ historical names. If an image is available, the researcher manually confirms the record type, spouses, date, place and any parents named. Keep the marriage entry unresolved after an index miss or an unavailable image. [S257]

**New Orleans combination books.** For a St. Louis Cathedral entry dated 1764–1774, look under *Combination books, 1731–1774* on the Archdiocese of New Orleans's *Online records* page. Check the three parts of *Baptisms, Marriages, and Funerals, 1764–1774* [S103 @2026-12-11]. Search that series before treating a gap in the separate marriage listing as a coverage gap [S102 @2026-12-11], [S103 @2026-12-11].

**Koper diocesan registers.** On Matricula, open the Slovenian fonds for *Škofijski arhiv Koper* and select the parish that served the locality at the event date [S104 @2026-12-11], [S105 @2026-12-11]. Match the event type and year to an individual baptism, marriage or death book before marking the parish as covered for that event [S106 @2026-12-11].

**Trier diocesan registers.** On Archion, open *Rheinland-Pfalz → Bistumsarchiv Trier* and check the Catholic parish's book for the event type, year and digitized span [S179 @2026-12-12]. The initial A–K release included registers from the 16th to the early 20th century [S178 @2026-12-12], [S179 @2026-12-12]. Check the live list even for parishes outside that initial range [S179 @2026-12-12].

**Burgbrohl deaths.** For the early death entries reported in CompGen's caption [S177† @2026-12-12], open *Burgbrohl – St. Johannes der Täufer*, *Kb 1* in Archion. The death section spans 1543–1798 [S180 @2026-12-12], [S181 @2026-12-12].

**Trier online closure periods.** For a missing Trier year on Archion, check the collection's closure periods of 120 years for baptisms and 100 years for marriages and deaths [S178 @2026-12-12], [S179 @2026-12-12]. Compare the last online year for the event type with the dates of the volume. Record an inaccessible year as a coverage gap.

**Trier reading room.** After an online miss, check the diocesan archive's *Findbuch der Kirchen- und Familienbücher* for the parish and volume [S181 @2026-12-12], [S182 @2026-12-12]. The reading room is open Tuesday–Thursday by appointment and self-directed family research is free [S178 @2026-12-12], [S182 @2026-12-12]. Consult parish register entries through 1899. The archive withholds entire family books that contain any data from 1900 onward [S182 @2026-12-12].

**Trier registers held in Luxembourg.** On Matricula's free portal, open *Diözesanarchiv Luxemburg → Diözese Trier (einzelne Register vor 1817) → Kb-01* [S178 @2026-12-12], [S183 @2026-12-12], [S184 @2026-12-12]. Match the parish and year in *Inhalt* before browsing. The listed parish entries span 1811–1815 inside a volume catalogued as 1811–1817 [S183 @2026-12-12].

**Würzburg diocesan registers.** Open Matricula's *Würzburg, rk. Bistum* fonds and browse the serving parish or curacy for baptism, marriage and death books [S168 @2026-12-12], [S169 @2026-12-12]. In a mixed volume, read *Matrikelinfos* for the years each event type covers and browse the relevant pages. The volume's overall dates can span years missing from the section you need [S169 @2026-12-12].

**St. Genevieve’s burials in Las Cruces.** Based on the available excerpt, Price Genealogy cites Cecilia Nevarez’s burial as entry 89, image 998 of 1088, in FamilySearch image group 007854353. The cited title lists Communion records and confirmation certificates. Use the locator to check the register heading and burial date if the image is accessible. Establish the burial section’s dates separately before relying on the group for another year. This guidance is based on the available excerpt. [S256]

**Würzburg reading room.** If the parish or volume is missing online, look for it in the digital parish books on the reading-room computers at Archiv und Bibliothek des Bistums Würzburg, Domerschulstraße 17, Würzburg [S168 @2026-12-12], [S169 @2026-12-12], [S170 @2026-12-12]. Apply the archive's closure periods of 120 years for baptisms and 100 years for marriages and deaths [S170 @2026-12-12].

**Würzburg companion books.** Check the parish's volume list for Communion and confirmation entries, and look under *Sonstiges* for parish chronicles (*Pfarrchroniken*) and confraternity books (*Bruderschaftsbücher*) [S168 @2026-12-12], [S169 @2026-12-12], [S171 @2026-12-12], [S172 @2026-12-12]. Check the dates of the relevant section and whether its images are online [S171 @2026-12-12], [S172 @2026-12-12].

## Croatian-language confirmation registers

Based on the available excerpt, in a Croatian-language inventory, look for *matica krizmanih*, a confirmation register. Match the listing to the parish and year, verify access and read the entry to see which people it names. This guidance is based on the available excerpt. [S254]

The Fojnica monastery inventory labels its second confirmation register 1888–1908 and lists entries for 1888, 1895, 1902 and 1908. Check the listed entry years before counting a year within the volume’s span as covered. [S255]

**Essen register deposits.** If the parish is missing from Matricula's Essen list [S120 @2026-12-11], match its town and dedication in the diocesan archive's *Kirchenbücher im Archiv des Bistums Essen* [S121 @2026-12-11], [S122 @2026-12-11]. Use the diocesan listing as a custody lead and verify the volume for the event type and year. Keep local parish custody open after a miss in both lists [S123 @2026-12-11].

**Rottenburg-Stuttgart register holdings.** If Matricula has no scan for the parish and year, open the *Findbuch* linked from *Rottenburg-Stuttgart, r.-k. Diözese*. It lists books held by the Diözesanarchiv Rottenburg whether digitized or undigitized [S232 @2026-12-12], [S233 @2026-12-12]. Match the parish, sacrament and years, then record the volume's reference and log online image access separately [S234 @2026-12-12].

**Passau diocesan registers.** Browse the digitized parish registers identified by CompGen and the diocesan archive under *Passau, rk. Bistum* on Matricula [S236 @2026-12-12], [S237 @2026-12-12], [S238 @2026-12-12]. Choose the parish and book for the event type and year. Read the book's *Inhalt* notes for gaps or narrower dates before logging coverage [S239 @2026-12-12].

**Regensburg register deposits.** If a volume is missing from Matricula, use the *Pfarrbücherverzeichnis* reported in the CompGen search-result excerpt [S221† @2026-12-12]. Open the PDF under *Kirchenbücher der Diözese Regensburg* on the diocesan *Familienforschung* page and match the parish, event type and years [S222 @2026-12-12], [S223 @2026-12-12]. If both lists omit the book, keep local parish custody open. Registers that include entries more than 100 years old can still be in parish use [S224 @2026-12-12].

**First Communion.** If the baptism is missing, check whether the parish maintained a First Communion register. Use any baptism date and place given there to find the baptismal entry. Record the Communion date separately and use the parish's practice and register coverage to choose the search years. [S78], [S79]

**First Communion before burial.** If a historical French burial leaves First Communion uncertain, look for the child in a *liste des premiers communiants* that covers the period before burial [S142 @2026-12-12]. Check the departmental inventory for the parish under series G where the archive uses that classification [S143 @2026-12-12]. Also browse the parish register for a list among the ordinary entries [S144 @2026-12-12].

**Marriage-register browse order.** When the wedding month is unknown, use month counts from the same parish and period to decide where to start browsing. Check a seasonal pattern reported in a community account [S89†] against local counts before applying it. For Mosty near Jabłonków in 1791–1910, start with February and November, then check May and January [S90]. Browse the remaining months, including December, before recording a miss.

**Mérida–Badajoz ordination files.** Keep the search open after a miss in Fernando Castón's card file, where cards have been misfiled or lost [S86 @2026-11-23]. In the diocesan fonds, open *Expedientes de órdenes sacerdotales* and check every box and *expediente* range that covers the target year [S87 @2026-11-23]. Search the downloadable inventory by name across boxes and record the full box and *expediente* locator for each candidate [S88 @2026-11-23]. The detailed inventory lists files dated 1738 in box 7, whose summary range is 1731–1733. [S87 @2026-11-23], [S88 @2026-11-23]

**Évora ordination inquiries.** In Diligências de Estilo de Vida e Costumes, check the parish priest’s assessment, witness list and examinations separately. The collection description says examinations were taken where applicants lived or had lived. Record the examiner’s location separately from an expressly stated residence and date. Attribute statements about conduct, a promise of marriage or an impediment to their speakers. [S253]

Before you record "not found", check:

- **Closure period.** The Southwark diocesan guidance sets a 110-year restriction on information from parish registers and lists exceptions [S53 @2026-11-19]. A 2021 presentation gave 1907 as a collection endpoint [S13 @2026-11-19]. Findmypast's baptism list gives a later end for individual parishes, including 1916 for Holbeck, St Francis [S54 @2026-11-19]. Check the parish and record type before interpreting a missing year.
- **Retained registers.** A diocese can appear in a collection while a particular parish is absent. Birmingham's archive warns that some parishes retained their sacramental registers and will be missing in its search results [S55 @2026-11-19]. Check the archive's holdings and the published parish list separately [S13 @2026-11-19], [S54 @2026-11-19].
- **Philadelphia.** If a name search fails, browse the parish images for the sacrament and year. Archive representatives described browsing the Catholic Heritage Archive and gave 1941 as the cutoff then used for staff searches [S11 @2026-11-19], [S12 @2026-11-19]. For a staff search, the Catholic Historical Research Center now directs records at least 75 years old to the center and more recent records to the parish. A certified copy must come from the parish that performed the sacrament or holds the closed parish's registers [S56 @2026-11-19]. Verify online access and coverage separately for the collection you plan to view.
- **Each holder's span, by record type.** For a Hungarian-era Bačka parish, check church films on either side of the 1895 start of civil registration and look for diocesan duplicates even if the film ends. Kalocsa researchers reported second copies mostly from 1826, some earlier originals (Sombor from 1719), later volumes into the 1920s–1940s and military books represented in a different collection [S14 @2026-11-19], [S15 @2026-11-19]. In the archive's locality list, compare every row under the place. K denotes baptisms, E marriages and M deaths. The quoted Zombor K 1794–1802 row describes an original (*eredeti*). A lone E 1826 row cannot establish the parish's full marriage coverage [S14 @2026-11-19]. If the town is absent, check its diocese for the event date. A Kalocsa searcher suggested Pécs for Bátaszék [S14 @2026-11-19]. The Hungarian National Archives actually catalogues a Bátaszék mixed Roman Catholic register for 1757–1770 under Pécs [S57 @2026-11-19].
- **Latgale (Vitebsk guberniya) parishes on Raduraksti.** Do not conclude that years are lost from a parish's own page on Raduraksti (the Latvian State Archives' register site). Also check:
  - the separate deanery copy collection, *Romas katoļi → Dekanāti* (Roman Catholics → deaneries), which lists ten deaneries [S20 @2026-11-19]. Lejasdaugavpils includes entries from 1835 [S58 @2026-11-19], while Augšdaugavpils includes entries from 1827 [S59 @2026-11-19]. Check each parish's own span.
  - the copies sent to the Mogilev consistory. These were obtained from fond 1781 of the National Historical Archives of Belarus (NIAB) and placed under each parish. They cover parishes of Daugavpils, Ludza and Rēzekne uezds, 1677–1801 overall, with a different span for each parish. They are in Latin and Polish, and the archive's notice offers a spreadsheet listing them. [S19 @2026-11-19]
  - the official inventories of NIAB fond 1781 published on niab.by, as a lead for copies after 1801. [S22 @2026-11-19]

  Raduraksti describes its revision-list collection (*Dvēseļu revīzijas*) as covering Vidzeme and Kurzeme. A miss there for a Latgale person is a coverage gap, not a negative. [S21]

  For a Latgale household's 1782 or 1795 revision, search NIAB in Minsk. Encyclopedia entries place Dinaburg, Lyutsin and Rezhitsa uezds in the Polotsk viceroyalty, so named from 10 January 1778 until its merger into Belarusian guberniya on 12 December 1796 [S29 @2026-11-08], and then in Vitebsk guberniya, formed from Belarusian guberniya in 1802 [S30 @2026-11-08]. A 2017 congress paper on Latgale sources lists the 1795 revision in NIAB fond 2567 (Polotsk viceroyalty board) and the 1782 revision in fond 3223 (Polotsk Treasury Chamber) [S31 @2026-11-08], and the NashiPredki summary of fond 2567 shows one inventory, op. 1, for 1775–1798 [S32 @2026-11-08]. Take any file number from the NIAB inventory itself, not from a secondary list.

- **Grodno-area Catholic parishes.** Before you call a year lost from the Belarusian holdings, add the Archdiocesan Archive in Białystok (Archiwum Archidiecezjalne w Białymstoku) to the register: its holdings page lists copies of Catholic acts of the Grodno deanery for 1865–1937 and of the Łunna deanery for 1922–1937 [S33 @2026-11-08]. The Białystok archdiocese grew out of the apostolic administration for the part of the Vilnius archdiocese that lay inside Poland after the Second World War [S35 @2026-11-08]. The archive opens for genealogy only books at least 100 years old and notes that many acts are in Russian [S34 @2026-11-08], so in 2026 the copies after 1926 stay closed, and the cutoff moves each year.

- **Acadian registers outside Nova Scotia.** Do not assume the pre-1755 Acadian registers were all lost, or look for them only in Nova Scotia: the Nova Scotia Archives say the two Port-Royal (Annapolis Royal) volumes are the only associated materials to have survived and remained in the province [S28 @2026-11-12]. The Saint-Charles-des-Mines (Grand-Pré) registers survive for 1707–1748 in three volumes because parishioners took them into exile; they reached St. Gabriel in Louisiana [S36 @2026-11-12], [S37 @2026-11-12]. A survey of surviving pre-Deportation registers gives their custodian as the Diocese of Baton Rouge's Diocesan Archives, with microfilm at the Centre d'études acadiennes in Moncton and an 1895 transcription at Library and Archives Canada [S37 @2026-11-12]. Confirm the custodian with the diocese before you send a request.

  The same survey says images of the original registers are not online, and lists Canadiana (the transcription on LAC reel C-1869) and FamilySearch for online viewing [S37 @2026-11-12].

**Privacy gate:** <!-- privacy-gate: request --> A request to a diocesan archive or a parish can name people who may be living, whether the register is closed or already open. For a Philadelphia parish lookup, the Catholic Historical Research Center can receive the spouses' names, wedding date and any historical address you provide. For an individual Regensburg death lookup, the central diocesan archive receives the deceased person's name and death date and any accompanying details about people who may be living. To ask where a Mainz register is held, give the Dom- und Diözesanarchiv only the parish, sacrament and years. Answer the privacy gate in `SKILL.md` before sending the request.

If any of these apply, record a **coverage gap** naming the parish, diocese and years, not a negative result. Send the request to the diocesan archive or the parish. At the start, offer to pay costs or make a donation. [S1], [S3]

**Mainz register deposits.** For an older church-owned register missing from Matricula's *Mainz, rk. Diözese* fonds [S231 @2026-12-12], check the Dom- und Diözesanarchiv's *Zentralisierung der Pfarrarchive* page for the list of parish archives already received [S229 @2026-12-12]. CompGen's search-result excerpt describes the transfer of older registers as deposits [S228† @2026-12-12]. For a deposited volume, record the diocesan archive as custodian and the parish or its legal successor as owner [S230 @2026-12-12]. If the list leaves the volume's custody open, ask the Dom- und Diözesanarchiv whether it holds the volume, giving only the parish, sacrament and years [S229 @2026-12-12].

**Regensburg register access.** Use 120 years for baptism books and 100 years for marriage and death books [S222 @2026-12-12], [S224 @2026-12-12]. Check the book's latest entry for baptism and marriage closures and its closing date for full access to a death book [S223 @2026-12-12], [S227 @2026-12-12]. The 40-year period reported in the CompGen search-result excerpt applies to individual death information [S221† @2026-12-12], [S222 @2026-12-12]. If the volume is still closed and the death is at least 40 years old, request individual death information from the central diocesan archive [S222 @2026-12-12], [S223 @2026-12-12].

**Philadelphia marriage image with no parish.** If the Ancestry image and source details leave the parish unidentified and the marriage qualifies for staff research [S56 @2026-12-12], ask the Catholic Historical Research Center which parish kept the register, following the suggestion reported in the transcript excerpt [S175† @2026-12-12]. Use the center's marriage request form with the spouses' names, marriage date and any known address from the time of the event [S176 @2026-12-12]. Keep the Ancestry image locator and name the creating parish in the citation once confirmed.

## St. Leo’s confirmations in Denver

Price Genealogy cites a 9 June 2026 email from the Archdiocese of Denver Archives reporting no St. Leo’s confirmations before 1938. Use the report as a lead to verify the volume dates. [S258]

**Privacy gate:** <!-- privacy-gate: request --> Verify the Archdiocese of Denver Archives’ official enquiry destination and access rules before sending St. Leo’s parish name, Denver, the sacrament of confirmation and the target year. Verify that the reply can be limited to volume survival and dates. Clear any identifying data before submission and also obtain any required living-person permission. Keep the enquiry local if any condition remains unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

The Archdiocese of Denver Archives lists St. Leo’s sacramental registers among its holdings. It limits genealogical research to records dated before 1930 and withholds certificates and certified copies for deceased people. After clearing the checkpoint and obtaining the user’s specific approval for the exact enquiry, ask the Archdiocese of Denver Archives which St. Leo’s confirmation volumes cover the target year, giving only the parish, city, sacrament and year. If the year is confirmed to be uncovered, log a coverage gap and leave the confirmation unresolved. [S259 @2026-12-21] [S260 @2026-12-21]

## 5. Search dispensations and status proofs as separate records

**Check the blood relationship in a remarriage.** Trace the spouses' lines through parent–child links before you infer consanguinity. If a widower marries the sister of his son's wife, that in-law link alone gives no basis for a consanguinity dispensation [S97]. Check any affinity impediment under the rules in force at the wedding date [S98].

**Privacy gate:** <!-- privacy-gate: request --> When the marriage is recent, a dispensation or status-proof enquiry can send the spouses' names and the instrument date and number to the holding archive, and can disclose kinship or earlier marriages. The spouses may be living. Answer the privacy gate in `SKILL.md` before you send the enquiry.

- If the spouses share a surname, are suspected cousins, or the marriage entry mentions a dispensation, search the diocesan matrimonial or dispensation records. The parish marriage entry is not the only record. Dispensations for related couples went through the diocese, so the files sit at diocesan level. [S1], [S2], [S7], [S8], [S10]
- First read which impediment the dispensation names. Only a consanguinity dispensation means the couple were related, and a dispensation for another impediment, such as marriage to an unbaptized person, says nothing about kinship. For a consanguinity dispensation the couple had to show how they were related, so expect a declared pedigree or statement of the relationship. Files often also contain affidavits and witness testimony. They are free-form, vary in length and are less often digitized than parish registers. [S1], [S2], [S8] Record the file with its own locator, and mark it searched, not searched or not available.
- **Turn the stated degree into a generation before you search.** Until 1983, canon law counted generations from one spouse to the common ancestor, not the two lines added together: siblings are 1st degree, first cousins 2nd, second cousins 3rd and third cousins 4th. Before the 1917 Code the impediment reached the 4th degree, so fourth cousins (5th degree) needed no dispensation. [S24], [S25] The 1917 Code cut it back to the 3rd degree. [S27] Since 1983, canon law adds both lines together (c. 108), and the impediment reaches the 4th degree, which means first cousins (c. 1091). [S26], [S60] Check which system applies at the marriage date before you read the number. "Third degree" under the old system means second cousins. It does not mean third cousins. When the two lines are unequal, the degree given is the longer line. [S24], [S25] Wording such as "3rd and 4th degree" or "3rd mixed with 4th" gives the length of each line, so look for the common ancestor at both generations.
- **Count every shared couple.** Each common ancestral couple was a separate impediment, so a dispensation for "double" or "multiple" consanguinity records two or more shared couples. Search for every one. [S24], [S25]
- For a foreign-born spouse marrying in Puerto Rico, add a separate enquiry about **probanzas de soltería**, proofs of single or widowed status described in the cited research account. They are a different target from consanguinity dispensations. The account reports possible origin statements, baptism extracts and evidence of a former spouse's death. [S16] Confirm the actual custodian, series, period and locator before requesting a file. In a retrieved file, keep each document's issuer, date and stated purpose separate. A status-proof file does not itself establish consanguinity.
- A pedigree in the file is the relationship the parties declared, so treat it as a claim to check. A shared surname or a related witness stays a hypothesis. [S10] Applications for cousin marriages were very common, so this search is worth doing wherever the couple came from a small or close community. [S9] If no dispensation file is found, that does not prove the couple were unrelated.
- **Test the declared degree.** List descendant marriages within surviving register coverage. The surviving pre-deportation Port-Royal registers start in 1702 [S28]. Build both spouses' lines to the generation indicated and test candidate ancestors against their birth years. In a 1762 Quebec marriage, Estes found a third-degree dispensation but could not identify a common ancestor at that degree for Madeleine Bourg and Jean-Baptiste LePrince. The possible Gaudet and Hébert connections were a generation out. She suggested the priest acted cautiously after the Acadian displacement [S24]. Keep that explanation as her hypothesis and the shared ancestor unresolved.

**Paired degree numbers.** In an old-system dispensation or its abstract, read *3-3 consanguinity* as three generations on each spouse's line [S111], [S110], [S112]. Trace both lines to the great-grandparent generation to test the shared ancestry.

**Check existing lines before proposing a missing parent.** Compare all branches of both spouses' pedigrees at the generations named in a mixed-degree dispensation, following the comparison reported in Estes's article [S185†], [S186]. For a shared ancestor already shown at both distances, verify the parent–child links on each line and count the generations from each spouse [S112]. If those paths account for the stated degrees, leave the missing parent unresolved.

**Keep the stated degree when the proposed lines disagree.** In the 1620 Arco de Baúlhe marriage, Soveral quotes a fourth-degree entry and proposes four generations on the groom’s line and five on the bride’s [S249]. For the 1680 Santa Marinha de Ribeira de Pena marriage, he reports a third-degree dispensation, while note 276 reconstructs two and four generations and calls the relationship within the second degree [S250]. Record the wording and each proposed path in separate fields. Check the original dispensation or kinship testimony and the links on both lines before choosing a reading.

**Test a proposed sibling link beyond the surviving registers.** When two four-generation paths fit the dispensation, compare the documented great-grandparents of both spouses for possible sibling pairs. For the 1661 São Cosme de Gondomar marriage, Soveral proposes Belchior Martins and Braz Martins [S248]. Keep all consistent pairs provisional until a will, deed, inquiry or other record supports the sibling link. Test unequal paths if the original wording permits them.

**Test a proposed mother against the ancestor's own marriage.** If descendants' dispensations suggest a maternal family, trace the kinship that the proposed mother would create between the ancestor and their spouse [S235]. Check whether that degree was prohibited or required a dispensation under the rules at the wedding date [S65]. Keep separate families with the same surname possible and leave the mother unidentified when the marriage evidence cannot distinguish them [S235].

**A second marriage in the pedigree.** If the dispensation points to a generation where one spouse has a single unidentified ancestral couple, test whether an ancestor already documented for the other spouse belonged to that couple through a second marriage. Use the child's birth to rule out chronologically impossible parents. Look for evidence of the other union and a record linking the candidate to the child [S24].

**Impediment and validity.** For a marriage governed by the 1917 Code, distinguish a prohibitory impediment (*impediens*), which made the marriage illicit, from a diriment impediment (*dirimens*), which prevented a valid marriage. Identify the class of the stated impediment before inferring what the dispensation addressed [S134].

**Latin dispensation terms.** In a marriage annotation, read *consanguinitatis* as blood kinship and *affinitatis* as affinity [S187], [S188]. For affinity through an earlier marriage, trace that marriage to identify the connection [S189].

**Use separate Braga series for dispensations and proof of unmarried status.** In the Arquivo Distrital de Braga, search for the dispensation in the records of the *Mitra Arquiepiscopal de Braga*. Meneses’s classification places *Dispensas de Casamento* in *Apostólico* and *Justificações de Estado Livre* in *Câmara Eclesiástica* [S247]. Soveral gives process 2052 in *Dispensas matrimoniais*, 1698–1857, for the 21 September 1837 São Martinho de Sande wedding. Verify that published number before requesting the file. His note 202 gives no. 7521 in *Justificações de estado livre*, 1811–1903, for the separate status proof linked to the 21 November 1870 Santa Leocádia de Briteiros wedding. Verify this second published number independently [S248]. Match each catalogue description against its own parties, parish and year before assigning the complete reference. Record the file date separately from the wedding date.

**Marriage annotations and episcopal protocols.** Copy the impediment, degree, issuing authority, date and document number from the marriage entry where stated. If you have the date and number, request the instrument from the archive by that locator. Otherwise browse the bishop's incoming and outgoing correspondence for the relevant year. In the Spiš protocols, check the personal index under the spouses and the parish priest who submitted the petition [S128].

**Silent marriage entries.** According to the conference transcript, compare the parish original and diocesan copy for dispensation annotations in Orawa [S127†]. If neither gives a locator, check the bishop's protocols for the parish and year [S128].

**Kraków's 1890 index.** Look under D for *Dyspensy* in the episcopal correspondence index. Carry the document number, impediment, spouses' names and submitting parish into the file search [S128].

**Orawa jurisdictions.** For an Orawa parish transferred to Spiš in 1776, check Esztergom's *Archivum ecclesiasticum vetus* for an earlier case [S135 @2026-12-12], [S137 @2026-12-12]. For the Spiš period, search the bishop's office fonds 24650 at the Spiš Archive in Levoča and check the diocesan archive at Spišská Kapitula for later files [S136 @2026-12-12], [S128 @2026-12-12]. Keep coverage before the surviving 1790 protocol open until you identify records for the year [S128 @2026-12-12].

**Tarnów consistory correspondence.** In the Diocesan Archive's consistory holdings [S131 @2026-12-12], use the subject index and the year's incoming and outgoing protocol. Carry the date and entry number into the underlying files [S129 @2026-12-12], [S130 @2026-12-12].

**Tarnów marriage attachments.** Check the parish papers and the diocesan parish listing for *alegaty* separately from the marriage book. For Nowa Wieś, the diocesan catalogue lists *Alegaty małżeństw* for 1828–1940 under KMN X/1 [S132 @2026-12-12].

**Petition and decision.** Use a protocol entry that records only a petition to locate the file. Leave the outcome open until you find the decision, and record the pedigree separately as the stated relationship [S128].

For a Roman Catholic Lviv-archdiocese case, check the Baziak archive's consistory series and indexes in the Digital Archive of the Archdiocese of Kraków. Match the year to a protocol volume before treating it as covered [S138 @2026-12-12], [S128 @2026-12-12].

**Grants and applications.** For a marriage impediment referred to Rome, search the diocesan *libros registros de dispensas* (*Preces a Roma*). In these books of grants, record the notary's entry as the decision and look separately for the bishopric's application when you need its testimony or supporting papers. For Mérida–Badajoz, use the published series span of 1806–1955 to narrow the search. [S74]

In Tarnów, search the consistory files for the parish priest's petition, a lead reported in the conference transcript [S127†]. If it points to Rome, check the separate papal briefs and Roman congregation correspondence described in the historical inventory for the reply [S129].

**Later convalidation.** When a marriage entry has a later dispensation or convalidation note, record the wedding, dispensation and convalidation dates separately, where given. Search the bishop's correspondence around the later date even when the wedding was years earlier [S128].

**Read and test the pedigree.** Record named siblings and any additional spouses on their stated branches. Keep unnamed ancestors unidentified. Read the petition for the stated reason and household circumstances. Extract witness names and ages where given and check each reported generation against contemporary parish records. If repeated names suggest that two generations may have been conflated, test for a skipped generation before using the stated degree [S128].

**Order of Alcántara.** In the Mérida–Badajoz archive, follow *Administración → Parroquias → Registros sacramentales → Expedientes de matrimonios* in the Order's fonds. Check the separate *Expedientes de matrimonios extraordinarios* and *Expedientes de fe de soltería* entries for their own dates and box and file numbers. [S76 @2026-11-22], [S77 @2026-11-22]

**Parish marriage investigations.** In Hispanic holdings, check the parish's *informaciones matrimoniales* alongside the diocesan dispensation series. Look under that series even when the ordinary marriage register has no supporting papers. Extract each spouse's line from the testimony or pedigree, keeping it as the declared relationship to verify. [S81], [S82]

**Czech premarital pedigrees.** For a historical Czech marriage with a kinship lead, look for a drawn pedigree in the parish's premarital examination books (*snubní protokoly*, *Examina sponsorum*) [S187], [S190] or in the marriage-register supporting papers (*doklady k matrikám oddaných*) [S191]. Search these series alongside the marriage register and diocesan file.

**Italian royal dispensations.** Use a royal civil dispensation for collateral affinity as a lead to a separate church dispensation when the couple also intended a Catholic marriage and canon law treated their relationship as an impediment. Look in the parish or diocesan *processetti matrimoniali*, according to the search suggested by Genealogia Familiare [S99†]. Check the diocesan inventory for a separate *Dispense matrimoniali* series [S101]. Record the royal decree as civil permission [S100] and use the parish marriage entry to establish whether the church wedding took place.

Apply the code in force at the wedding date. Canon 1077 of the 1917 Code included collateral affinity through the second degree [S85]. Canon 1092 of the 1983 Code limits the affinity impediment to the direct line [S60].

**Marriage by proxy.** For an Italian Catholic proxy marriage, look for the mandate in the parish or diocesan premarital file under *processetti matrimoniali*, *processicoli*, *atti matrimoniali* or *pratiche matrimoniali*. If the parish act cites the Ordinary's permission, use that reference to look for a separate licence in the named curia's marriage series, such as *Matrimonialia*. Record the act's reference even if the licence itself remains unlocated. [S83], [S84], [S85]

Read old German kinship words in their period sense. *Vetter* first meant the father's brother and later also the mother's brother [S38]. *Base* first meant the father's sister, then also the mother's sister and more distant female relatives, and narrowed to today's cousin only in the 18th century [S39]. *Muhme* meant the mother's sister and, from late Middle High German, also a female relative [S40]. Middle High German *Oheim* could mean the mother's brother, an uncle, a sister's son or a relative in general [S41]. Record the term as written and take the relationship from the other entries.

For German, Latin and English terms, and for degrees under old and new canon law and civil law, use Heiko Hungerige's free brochure *Verwandtschaftsbezeichnungen und Verwandtschaftsgrade* (RzD-Forschungshilfen Heft 2) and the Roland zu Dortmund's info-graphics in the society's online document collection [S42 @2026-11-12], [S43 @2026-11-12].

## 6. Check for batch recording before using exact dates and places

If several baptisms are entered under one date, the priest may have gathered notes from his circuit and written them up together. Such entries can be less accurate than they look. [S1], [S2] Flag the run as possible batch recording, compare sequence and handwriting, and keep the date and church as written. Treat them as the date and place of entry rather than of the ceremony only when the entry itself or the register's demonstrated practice shows that.

**Birth and baptism dates.** Read the column or wording before assigning a date. Record birth and baptism separately, including when a paired date repeats the same day. If an early-year baptism is the only dated entry, include the preceding year in the birth search when local entries show delays long enough to cross New Year. Leave the birth date unresolved until you have evidence for it. [S78], [S79], [S80]

**Age at baptism.** Use the recorded birth and baptism dates to determine age at baptism when both are given [S140], [S141]. According to the transcript excerpt, the entry could be for an adult convert [S139†]. Leave age open when the baptism date is the only evidence for it.

When a priest supplied the ceremonies for a child already baptized privately (*ondoyé*), record the private baptism and the later church ceremonies separately. A valid baptism could be given in danger of death, with the other ceremonies supplied later [S44]. At Port-Royal in 1742, Honoré was born on 17 June. The entry says Abraham Bourg baptized him at his father's house and that the priest supplied the ceremonies on 24 June. It does not give a separate date for the baptism at home [S45]. Copy the lay baptizer's name and the place as written. Acadian families could wait for a missionary to record a baptism [S46]. Bourg also appears as lay baptizer for children in 1709 and 1719 [S47]. Use that recurrence to search for neighbours or relatives, and verify the family's residence in a dated record.

If an infant's emergency baptism is reported and the parish baptism search misses, browse the household's parish register for a later entry supplying the ceremonies [S209], [S210].

**Ondoiement.** Read *ondoiement* as baptism without the full ceremonies [S202], [S203]. Read *ondoyé* or *ondoyée* as describing the person who received it [S201], [S202]. Take the officiant and circumstances from the act. Reserve the conditional label for a rite the act describes as conditional [S203].

**Conditional baptism.** Read “under condition” or “baptized conditionally” in a Catholic baptism entry as doubt about whether an earlier baptism occurred or was valid, unless the entry specifies a different condition [S198], [S199], [S200]. Record the dated rite as conditional and leave the first valid baptism unresolved [S199], [S200].

## 7. Read names in sacramental entries

**Register language.** Determine the language from the entry and its neighbours before transcribing names. Check for Latin and the local language on either side of Vatican II, whose language provisions concerned worship [S64], [S67]. Early St. Augustine sacramental records include Spanish and Latin [S68]. For a Latin entry, keep the recorded form and use the West Yorkshire Archive Service's *Roman Catholic Latin Glossary* to interpret case endings and identify possible name equivalents [S69].

**Additional saints' names.** Check whether a local baptismal custom accounts for an added saint's name [S48]. In late-15th-century Florentine baptisms, *Romolo* or *Romola* added after the other given names can reflect devotion to a local saint [S49]. Keep the names in the recorded order. Do not use a shared *Romolo* or *Romola* by itself as evidence of kinship.

**A godmother's given name.** In an early modern French Catholic baptism, check whether a girl shares a given name with her recorded godmother [S204], [S207]. Keep the godmother as a possible namesake. Record her religious sponsorship and leave actual caregiving, guardianship and kinship open [S203], [S207].

**Mother's maiden name.** Check her children's baptisms and her own marriage entry first [S50], [S51]. The baptism may give her maiden name alongside the father's name, and the marriage may give it as the bride's surname [S51]. Check confirmation for her surname when the register records parents. A confirmation list can give a recipient and sponsor without naming either parent [S52]. Keep the maiden name unresolved if the entry gives only a married surname or leaves the surname blank.

**Godparent pair and a candidate maternal family.** When a child's baptism names the mother and both godparents, compare all three recorded names with the candidate mother, her proposed brother and his spouse in a DNA match's tree you already have [S192]. Keep the recorded surname forms. Use agreement across all three names to prioritize that family [S192], [S194]. Leave the proposed sibling link and the sponsors' marriage open until other records establish them.

**An adult named as godparent.** If the adult's own baptism and marriage are missing, look for the adult among the godparents in nearby parish baptism entries. Compare the child's and parents' surnames with the spouse's family name. Use a match to choose households to investigate and look for separate evidence of the relationship. [S113], [S109]

## Output: holdings register

Return one row per holding: parish (dedication + town + diocese) and the reason it was chosen, original or copy, years covered, locator, level inspected, and result. List coverage gaps separately: closure, retained registers, not filmed, outside a holder's span, or browse-only and not browsed. Add the successor custodian, separate dispensation and status-proof file rows, and any batch-recording flags. State negative results only for the holdings you actually inspected.

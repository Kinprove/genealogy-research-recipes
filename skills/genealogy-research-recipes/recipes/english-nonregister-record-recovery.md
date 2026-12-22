---
id: "english-nonregister-record-recovery"
title: "Recover English records beyond the parish register"
summary: "Take an English or Welsh question past the parish register to poor-law, apprenticeship, church-court probate, dissenter and Catholic records."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "ENGLISH-NONREGISTER-RECORD-RECOVERY-01", "text": "Record which series do not cover the case. The register being silent does not make the question unanswerable."}]
handoff: ["scandinavian-patronymic-farm-name-record-recovery"]
checked: "2026-11-04"
checked_basis: "opened 2026-11-04"
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Britain and Ireland", "group": "England, Wales and the Channel Islands", "order": 1610}
---

# Recover English records beyond the parish register

Use this recipe when an English parish register runs out before the question is answered: a baptism with no father, a death with no will found yet, or a person whose denomination is unclear. List the parish's dated jurisdictions first. Then take each question to the series that applies to it: poor-law, apprenticeship, pre-1858 ecclesiastical probate, or dissenter and Catholic records. Carry each locator from the index to the original. Record which series do not cover the case. The register being silent does not make the question unanswerable. For a Welsh parish, also apply §6, which covers Welsh names and the Welsh custodians. Sections 8 to 11 cover probate from 1858, a marriage the register does not show, gaps in the register itself, and name lists made before the 1841 census.

Other recipes cover the neighbouring steps:

- Once a probate case is found, list its documents with [probate case inventory](probate-case-document-inventory.md).
- For allegations, presentments and negative findings, use [evidence/proof judgment](evidence-proof-judgment.md).

## Contents

- 1\. Build the dated jurisdiction table before choosing a series
- 2\. Pre-1858 probate: court first, then index, then register
- 3\. Father missing from a baptism
- 4\. Apprenticeships
- 5\. A label that says only "dissenter" or "nonconformist"
- 6\. Wales: names and record routing
- 7\. A man's age with no census entry
- 8\. Probate from 1858
- 9\. A marriage the register does not show
- 10\. Before you read the register's silence as an absence
- 11\. Name lists before the 1841 census
- Deliver

## 1. Build the dated jurisdiction table before choosing a series

1. Identify the exact ancient parish, not just the town or the county.
2. Open a dated jurisdiction finding aid such as the FamilySearch England Jurisdictions 1851 map. Copy each jurisdiction into its own row, with the period it applies to [S1], [S2]:
   - county
   - civil registration district
   - probate court
   - diocese
   - rural deanery
   - poor law union
   - hundred
   - province
3. Do not let the county stand in for the other rows:
   - **Registration district.** Formed in 1837 for civil registration. It can share the town's name, be much larger than the town, and cross county boundaries [S1].
   - **Diocese and deanery.** These decide where to look for wills and other church-court records [S1].
   - **Poor law union.** Created under the Poor Law Amendment Act 1834. This decides where to look for workhouse and post-1834 poor-law records. Union boundaries often match registration-district boundaries [S1]. Fill in both rows separately from the map instead of copying one into the other.
4. FamilySearch rebuilt the map in 2025, and the former version is no longer available [S2], [S30]. Open the new map at <https://www.familysearch.org/en/mapp/>; the old maps.familysearch.org address redirects there. If the address fails, take the current link from the FamilySearch Research Wiki page "England Jurisdictions 1851", not from FamilySearch's help article, which still sends readers to a preview in FamilySearch Labs [S30]. Cite the version and the date you consulted it.
5. For each question below, write down the chosen series, its custodian and the jurisdiction row that justifies the choice.

Check any supplementary place list for the settlement, then use the church descriptions to identify candidates. The Birstall description places Birstall village in Gomersall township and lists Cleckheaton among the places covered by its supplement. Confirm which church served the settlement in the event year before choosing a register. [S203]

**Cross-check the English probate court in the Phillimore atlas.** Use the parish’s county map in the *Phillimore Atlas and Index of Parish Registers* to identify the probate jurisdiction [S171], [S172], [S184]. Confirm that the court served the parish during the target probate years before opening its index.

For a combined census place such as Prestwich cum Oldham, identify the ancient parish, its townships and the churches that served them. Its ten townships included places that used Prestwich parish church or a church outside the parish [S37]. Search the serving church under its own name: Leeds traced an 1841 Prestwich cum Oldham household to an 1839 marriage recorded under Prestwich [S38].

If a baptism or burial index gives the event parish and omits the abode, read the matching register entry. Forms introduced in 1813 can give a village or an address. Record any abode separately from the event parish and use it to narrow the next local search. Leave residence open if the entry gives no abode. [S185]

**Add the parish's manors to the table.** A parish can contain several manors, and the 1851 map does not show them. Search the Manorial Documents Register in The National Archives' Discovery catalogue by parish (England only) or by manor name [S41 @2026-11-14], [S42 @2026-11-14]. Each manor's entry lists its surviving documents with their dates, where they are held and their references, or says "No records known to survive" [S41 @2026-11-14]. The index does not name every manor that existed, and a manor with no surviving records may be left out, so record a manor you cannot find as unlisted, not as recordless [S41 @2026-11-14]. Compare each candidate’s mapped extent with the township and residence in the dated entry before choosing a manor to search [S43 @2026-11-14].

**Widen the candidate list after an English parish miss.** Use a known manor alias or broaden the list to the historic county. Warwickshire County Record Office’s 2018 guide describes a single parish link for each listed English manor, usually the ancient parish containing the demesne or most of its lands. It describes civil parish links in Cumberland, Westmorland and Lancashire, and no parish links for Welsh manors. Its historic-county dropdown covered counties revised at the time. For omitted English counties, the guide pointed to National Archives microfilm. Check current coverage and access before relying on that fallback. [S198] [S199]

In the 2018 guide’s manor results layout, the record-creator section describes the manor’s location and any available history. The *Collections* section gives a brief description of each document or group. Use that description with the date range to choose the entry, then record its reference and holding archive. [S199]

**For a Bedfordshire copyhold transaction, check the Manors index’s copies sub-section.** Bedfordshire Archives says these court-roll extracts were usually deposited with title deeds. Use the extract’s manor, court date, parties and parcel to look for the matching entry in the rolls, which the archive indexes by the parish where the manor lay. If the extract recites an earlier transaction, search for it under its own date and keep that date separate from the court date of the extract [S196].

In a copyhold admittance, record the share granted, the capacity in which each person acted and any wording about seizin. In the Reigate example, John Charrington was admitted as the lord’s tenant for a half share and had “seizin by the Rod.” The entry separately describes the occupation as “Thomas Shove or his assigns” and leaves the annual rent blank. Preserve the wording and leave the actual occupier and rent amount open. [S204]

The Mansfield Woodhouse surrender names Francis Ellis as the deceased mortgagee and refers to his will when describing the capacities of John and Catharine Ellis. Check the will for those capacities and read the full surrender and admittance to establish who acted at each stage and what interest passed. [S204]

**Look up the parish chest when the register leaves a gap.** In the FamilySearch Catalog, use **Place** with the English parish and county [S135 @2026-12-11]. Check both **Church Records** and any poor-law headings for relief accounts, apprenticeship papers and churchwardens’ accounts [S132 @2026-12-11], [S136 @2026-12-11]. Check the dates and access for the relevant film or image group. Browse accessible images for the target years if there is no usable index [S135 @2026-12-11].

**If FamilySearch omits the series or you cannot view it there, open the county or local archive’s parish collection.** Search the archive catalogue by parish name, then expand the series for the officer who kept the records, such as Overseers of the Poor or Churchwardens [S132 @2026-12-11], [S137 @2026-12-11], [S138 @2026-12-11]. Log the archive reference, dates held and access separately from the result of the FamilySearch search.

**Use parish accounts to recover a dated role or address.** Read vestry minutes alongside churchwardens’ and overseers’ accounts. Look for payments for named work, such as repairs, and check parish property deeds for leases [S132], [S137]. Record the parties, the service or property and the date given. Look in the constable’s papers for expenses or summonses. Record any summons as its own event and follow the named court and date to the outcome [S139].

**For a newcomer during the parish poor-law period, start with the receiving parish’s overseers’ papers.** Look for settlement certificates, examinations and removal orders [S132 @2026-12-11], [S138 @2026-12-11], [S140 @2026-12-11]. Copy the names and each parish in its documented role. In an examination, extract any stated birthplace, residences, occupations, employers, periods of service and relatives [S140 @2026-12-11], [S141 @2026-12-11].

**Read the certificate as the issuing parish’s undertaking.** The parish of legal settlement agreed to take the person or family back if they became chargeable to the receiving parish. Check whether the wording also promises to repay relief or allows them to remain while being supported [S132], [S140]. Keep legal settlement separate from birthplace [S141].

**Follow the examination to a separate removal order.** An examination sought the legal place of settlement. Look for an order by justices of the peace before recording removal as ordered, and copy its date, people named and both parishes [S132 @2026-12-11], [S140 @2026-12-11]. Check Quarter Sessions for any appeal. Look for evidence that the order was carried out, such as a constable’s bill for the removal, before recording the move [S139 @2026-12-11], [S141 @2026-12-11].

**For an English ancestor reported orphaned as a child, search workhouse records alongside orphanage registers.** Find the workhouse resources in The Family History Guide under England, Goal 5, Choice C, in “Poor, Workhouse, and Debtors” [S125 @2026-12-11].

Use the dated jurisdiction table to choose which body’s records to search. In the local archive catalogue, look for parish workhouse admission and discharge registers for dates when the parish administered relief [S126 @2026-12-11]. For a union-era case, look for the union workhouse’s admission and discharge registers and any separate workhouse school admission or boarding-out records [S127 @2026-12-11].

**Check for separate stays when a child is enumerated elsewhere.** In a case reported in the Family Locket podcast excerpt, the researcher considered repeat stays after finding family members listed separately [S162†]. Browse the surviving admission and discharge books on both sides of the census date and pair each documented admission with its discharge where both are recorded [S163], [S165]. Leave the duration open when one end of the stay is missing.

**Follow a relief inquiry to its decision.** Read questions about family support and means as part of the application [S153], [S154]. Copy the applicant’s stated settlement, family circumstances and means where recorded. Look for the relieving officer’s application and report book, then check the guardians’ minutes for the decision before recording a grant of relief [S154], [S163].

**Read the relief decision before assigning a workhouse stay.** “Out relief” is assistance provided outside the workhouse. Look for its entries in outdoor relief records [S153], [S154]. An “order for the House” authorizes workhouse admission [S153], [S154], [S155]. Look for an admission entry before recording a stay.

**Keep outdoor relief open in a sickness case.** Where the 1844 Outdoor Relief Prohibitory Order applied, illness affecting an able-bodied applicant or a family member could qualify the case for outdoor relief [S153], [S164]. For an award on those grounds to an able-bodied man or a member of his family, check the guardians’ minutes for the recorded medical grounds [S164].

**Check for voluntary or family discharge.** Where the 1847 Consolidated General Order applied, an inmate could leave on reasonable notice [S153], [S154]. For a child’s discharge, check the same date for a parent’s departure. Under the order, an able-bodied inmate leaving voluntarily normally took their family with them unless the guardians directed otherwise for a special reason [S154]. Use the discharge entry or guardians’ minutes to establish what happened.

**Look for the child’s destination after discharge.** Check the guardians’ minutes for a relative’s application to take the child and the discharge register for who took the child out [S153], [S165], [S166]. For a girl who may have gone into domestic service, look in the minutes for a placement and in the discharge register for wording such as “to service” [S153], [S154], [S165]. Use any named employer or destination to choose the next household or employment record.

**Separate schooling from work assignments.** Where the 1847 Consolidated General Order applied, article 114 prescribed at least three hours of instruction daily for boys and girls [S153], [S154]. Use the workhouse’s school records to establish what was taught and its timetable for the scheduled hours [S167]. For work assignments, check which group the local account describes by age, sex and ability to work [S153], [S154]. Record a particular child's hours or duties only when evidence links the child to them.

**For Boston Union in Lincolnshire, check each series’ dates.** Lincolnshire Archives’ general workhouse admission and discharge books are listed for 1838–1839 and 1876–1930 [S153 @2026-12-12], [S156 @2026-12-12], [S158 @2026-12-12]. Log an intervening year as a gap in those books and check the other series for that year.

**For a girl at Boston Union Workhouse, check the separate school registers.** Lincolnshire Archives’ girls’ school admission and discharge records are listed for 1850–1901 [S153 @2026-12-12], [S156 @2026-12-12], [S158 @2026-12-12]. The Lincolnshire Family History Society’s *Boston Union Workhouse Records volume 1* (LIN-021C) also lists the girls’ registers for 1850–1901 [S157 @2026-12-12]. Copy the school admission and discharge dates and any stated placement after discharge. Establish the date she left the workhouse separately.

**Check the Boston Board of Guardians’ minutes for the decision behind a relief entry.** Lincolnshire Archives’ minute books are listed for 1836–1838 and 1841–1930 [S153 @2026-12-12], [S156 @2026-12-12], [S158 @2026-12-12]. Use the minutes for decisions on individual relief cases and for workhouse administration [S154 @2026-12-12]. The society’s volume gives extracts from 1836–1901 [S157 @2026-12-12]. Check the original minutes for business outside the extracts.

**For Norfolk poor relief, search beyond workhouse admissions.** Use MyHeritage’s *England, Norfolk, Poor Law Union Registers, 1796–1900* (collection 21104) for admission and discharge books, rate books, relief lists and registers of births, baptisms, deaths and burials [S119 @2026-11-22], [S120 @2026-11-22]. In each entry, record the birthplace, residence at the date of the entry, any previous residence, union and parish, and any named parents or spouse. Use the dated jurisdiction table to choose the parish or union. The collection’s dates extend back before the unions formed in 1834, so check parish records for the earlier years [S121 @2026-11-22].

**For a distressed foreigner missing from early nineteenth-century London parish relief records, search the Society of Friends of Foreigners in Distress’s printed accounts** [S122 @2026-11-22]. Start with the case appendix in the 1814 *Account*, Lewis Walpole Library shelfmark 63 814 So678 [S123 @2026-11-22], [S124 @2026-11-22]. Keep recipients separate from subscribers. Compare the date and circumstances of an anonymous case before treating it as a lead. Keep eligibility for parish relief and receipt of private aid open after a parish search misses.

## 2. Pre-1858 probate: court first, then index, then register

1. **Choose the court from where the property lay, not from the county of death.**
   - Goods worth more than £5 in more than one diocese of the same province (bona notabilia) sent the grant to that province's prerogative court: the Prerogative Court of Canterbury (PCC) for the southern province, the Prerogative Court of York (PCY) for the northern [S4], [S17].
   - Personal property worth more than £5 in both provinces needed a grant from each prerogative court [S17], so search both the PCC and the PCY.
   - Otherwise start with the court shown on the jurisdiction row, such as a bishop's consistory court [S3].
   - Besides the PCC, check the local and regional probate courts for the place and period. Each county's arrangement differs, so no single route works everywhere [S3].
   - **1653–1660 (Interregnum):** the PCC and the church courts were replaced by one civil court in London, the Court for Probate of Wills and Granting Administrations, with jurisdiction over all of England and Wales. Its registered wills are in the PCC series PROB 11 at The National Archives. Search there first for a probate of those years, wherever the property lay. Some executors avoided the court, and some of their wills were proved in the church courts after 1660, so for a death in those years also check the local court's probates from 1660. [S103], [S32]

   - **Where to search.** Search Discovery for registered PCC wills in PROB 11, 1384–1858 [S103 @2026-11-19]. TNA’s April 2026 notice described a temporary free home download for signed-in users, subject to fair use. Check the terms on the chosen item [S110 @2026-11-19]. Prerogative Court of York records are at the Borthwick Institute. Its April 2026 announcement identifies Ancestry images of York registered wills, 1389–1858 [S104 @2026-11-19]. Use the 1688–1858 Findmypast probate index as a locator [S105 @2026-11-19].

2. **Search by probate date.** A will may be proved years after the death. Widen the index search accordingly [S4].
3. **For deaths from 1796, check the death duty register index (IR 27) on the original image** [S3]:
   - Record the court abbreviation (for example PC, ArchCt, BishCt, ExCt) and each name in the entry under its column heading. The National Archives' guide shows these as "Executor" for wills and "Name of Administrator" for administrations. The index does not establish who benefited. Take beneficiaries only from the will or from the IR 26 register entry the folio points to.
   - Compare the transcription with the index image. In the presenter’s example the image supplied a court abbreviation and the name of the testator’s wife, details absent from the transcription [S3]. Record the wife under the heading on the image and check the will or register before assigning a beneficial interest [S106].
   - TNA’s death-duty guide distinguishes the 1796–1903 IR 27 index from the narrower 1796–1811 country-court registers. Check which series and courts the searched collection covers [S106].
   - The index is not a complete list of estates. Exemptions narrowed over time: in 1796, bequests to children, spouses, parents and grandparents were exempt; from 1805, only those to spouses and parents; from 1815, only those to spouses. Entries for estates under £1,500 are often incomplete [S106].
   - Record which provider and which date range you searched.
4. **Copy the locator exactly.** From the court index, copy the book (Libra) letter or volume number and the folio [S3], [S4]. Then use a court guide to find the register film for that book and date range. The presenter uses a digitised FHL binder she finds by searching the FamilySearch Catalog for the title *Register of pre-1858 probates* [S3]. Record the catalog number of whatever guide you actually use.
5. **Go to the folio, not the image number.**
   - Use a visible folio to estimate the offset introduced by front matter, then check the number on the page itself. In the York demonstration, folio 87 appeared at viewer image 95 [S4].
   - A second index can be bound in just before the wills [S3].
   - Confirm the printed folio and name on the page before citing it.
6. **No folio?** Use the probate date from the printed index to pick the volume covering that date, then browse it [S4].
7. **Separate the index from the document.**
   - An index image is a locator, not the will [S4].
   - Record whether you are holding the registered copy or the original probate [S4].
   - Record the film’s catalogue reference and any access restriction, including a requirement to view it at a FamilySearch centre or affiliate. Keep an inaccessible image on the unsearched list [S3], [S4].
8. Hand the will you found to the probate inventory recipe. Finding a will is not the end of the case.

**Search administrations after a will-only miss.** Keep open the possibility that the person died intestate, including for a farmer or labourer. Search the court’s administration entries and inventories for the same years. Inventories were made for intestate estates as well as for estates with wills [S171], [S173]. Leave will-making unresolved if the searches are silent.

**Widen the will search when baptisms leave a sibling group uncertain.** If the parents' wills are missing, check the lowest applicable court's index or calendar for the surname and variants. The BYU local-search guide proposes searching forward from the ancestor's marriage or earliest child's birth for the next 50–100 years, and reading wills within roughly 15–20 miles of the last known residence. Adjust that search window to the actual surname frequency, jurisdiction and dated family evidence. Make a separate shorter pass in applicable superior courts if needed. [S47]

**Include workhouse inmates in the will search.** In Durham University’s transcription of his 1840 will, John Clark describes himself as a labourer living in Heworth workhouse. He directs his executor to repay as a debt any Heworth chapelry relief received or to be received by him or his late wife, Margaret Clark. Check relief or estate accounts before recording actual relief or repayment. [S200]

**Search the PCC even when the property rule points to a local court.** The relatively wealthy used it, as over time did many less prosperous people and those who feared to die abroad; sailors and soldiers are well represented [S17]. It also took the wills of people living in England or Wales who died abroad, and wealthier people and nonconformists often chose it [S44]. A post adds people of status [S45]. Do not record "no will" until the PCC has been searched.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The historical decedent’s name and any probate date entered go to Ancestry. Apply the privacy gate in `SKILL.md` before submitting the query.

**For a PCC name search on Ancestry, use collection 5111**, *England & Wales, Prerogative Court of Canterbury Wills, 1384–1858* [S171 @2026-12-12]. Enter the decedent’s name and, if known, the probate date. The collection indexes images of the PCC will registers in PROB 11 [S176 @2026-12-12]. If an archdeaconry or diocesan court proved the will, search that court’s own series even if it lay in the Province of Canterbury [S172 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The deceased parent’s name and any probate date entered go to MyHeritage. Apply the privacy gate in `SKILL.md` before submitting the query.

**For a child’s guardian, look for the deceased parent’s will.** Aíne Lagan suggests starting with probate [S145 @2026-12-11]. For the PCC, search MyHeritage’s *England & Wales, Prerogative Court of Canterbury, Index of Will Registers, 1384–1858* (collection 10791) by the parent’s name and, if known, the probate date [S146 @2026-12-11]. Use the hit to locate the registered will in The National Archives’ PROB 11 [S147 @2026-12-11]. Take the guardian’s name, which children the clause covers and any conditions from the will itself [S148 @2026-12-11]. If the index has no match, continue the court search above.

For a minor left goods in a case under York probate jurisdiction, check the probate act books for a tuition or curation. Record the children, any named parent, the appointee, any stated age and whether the grant covers the child’s person, estate or both. If the act begins “The same day,” look back for the date it refers to and record it with the folio. Keep the appointment date separate from the probate date. A living father could be appointed to manage a third-party bequest. Establish the child’s residence from separate evidence. [S205]

**Record joint appointments and investigate care separately.** For each appointee, copy every capacity the will gives them, the children covered and the stated term. In Lisa Rex’s account of the Dawson will proved at York in 1810, three men were named trustees, executors and joint guardians, and Elizabeth was also named a joint guardian. Keep a separate list of possible everyday carers. Rex uses one sister’s reported residence in Moss in 1821 and another’s reported residence in Arksey at her 1822 marriage to set search windows for Susannah. Verify those dated leads and leave the child’s placement open until a record links the child to that household [S197].

Keep a separate placement timeline for each sibling. Record each stated abode with its date and source, then follow each locality for evidence of the child and possible carers. Leave shared residence open until a record places the children together during the period in question. [S197]

Use a possible carer’s stated marriage abode and a later family event to focus a search for a move. Lisa Rex reports that both spouses gave Moss as their abode at Ann Dawson’s 1815 marriage in Campsall, with Henry Dawson Jr as a witness, and that Ann’s first child was baptised in Lincolnshire in 1818. Check both entries and record any abode in the baptism separately from the place of the ceremony. Use the two dates to focus the search. Leave the date of any move and Susannah’s placement open until records establish them. [S197]

Compare the occupants of a possible carer’s later census household with beneficiaries in the householder’s will. Lisa Rex reports that two different young women lived with John Boothroyd in 1841 and 1851 and that he left a bequest to each. Record each occupant with the census date and locator, then verify the identity against the relevant bequest. Use any match to identify household associates. Look for evidence from the care period before assigning the child to that household. [S197]

**Separate support directions from the transactions that carried them out.** Record the asset, the people charged with managing it, the income, the authorized expenses and the ending condition. Rex reports that the Moss farm’s income was to support the children’s maintenance and education until the youngest turned twenty-one. Copy any legacy condition and sale authority separately. Rex’s account gives a date of eligibility and discusses a possible sale. Check the will and documented birth evidence for the conditions and their timing, a receipt or account for actual payment, and a conveyance or other transaction record for a completed sale [S197].

To date an age-based end condition, verify the clause in the correct will and identify the child it specifies. Check the wording and law in force for the provision. For an anniversary-based condition, add the stated age to the documented birth date or both bounds of a supported birth interval. For legal attainment under the historical English rule described by Blackstone, full age was reached the day before the twenty-first birthday. Apply the relevant rule to each bound and record the result as a possible end date or range. Leave it open if the child or birth timing is unresolved. Track each child’s guardianship term and actual care separately. [S197] [S211]

**Follow names in bequests through the marriage records.** Copy the testator’s relationship wording, surnames and any spouses named. Thomas Pechill’s will, as transcribed, names Elizabeth Fancourt as a sister and identifies two other sisters through their husbands, Anthony and John Thorold. A husband’s name gives a marriage lead when the sister’s given name is absent. Check each intervening marriage before testing a baptism under the earliest name. In Batchelor’s account, Ann Brandis’s bequest of a ring commemorating her brother William Small gives a surname lead. The reported Hinwood, Rumsey and Brandis marriages lead to a candidate baptism for Ann Small at Wylye. [S201] [S202]

**Take the court in force when probate was granted, and search that court's own records.** The 1851 map gives each parish's court in 1851. A peculiar was exempt from the bishop's jurisdiction and handled its own probate, sometimes for scattered parishes across county boundaries [S44 @2026-11-14]. In the diocese of Lichfield the peculiars came under the bishop's control by an Order in Council of 1846, and each had kept its own records [S46 @2026-11-14]; a post's Staffordshire example used the peculiar of Wolverhampton before 1846 and the Lichfield consistory court after [S45 @2026-11-14]. Start with that court, then search the courts above it, which may have taken the case [S47 @2026-11-14]. Most local church-court records are at county record offices [S17 @2026-11-14], but a diocese's records can be in a separate diocesan archive, as York's are at the Borthwick [S44 @2026-11-14]. Record a peculiar's series you cannot find as a gap, not as "no will".

**Map the goods to each probate jurisdiction they occupied.** When personal property lay in two archdeaconries of the same diocese, check the bishop’s consistory court [S171], [S172], [S173]. Where the goods lay on both sides of a peculiar’s boundary, establish the higher court from the local probate guide. For example, in the diocese of York, search the Prerogative Court of York for *bona notabilia* in more than one probate jurisdiction within the diocese [S174].

**Look up the identified court in the FamilySearch Catalog.** Enter the court’s name under **Keywords** and check the matching entries for the type of record, years and film or image group [S171 @2026-12-12], [S175 @2026-12-12]. A catalogue miss leaves the court’s own records to check.

**Look for Estate Duty copies when a local will from Devon, Cornwall or Somerset is missing.** The Exeter registry raid in 1942 destroyed local probate records transferred there from those counties [S171], [S178], [S179]. For probates of 1812–1857, look for a surviving Estate Duty copy. If the copy is missing, use the IR 27 index and IR 26 registers to look for an abstract [S180].

**For a York will before 1688, use the printed indexes.** The Borthwick lists its online index of the Prerogative and Exchequer Courts of York as covering 1688–1858 [S48 @2026-11-14]. Earlier wills in the York Registry are indexed in the Yorkshire Archaeological Society Record Series, starting with volume 6 (1389–1514), and volumes of the series are on Internet Archive [S45 @2026-11-14], [S49 @2026-11-14]. Take the volume for the probate date, then go to the register as in steps 4 and 5.

**From 1530 to 1782, ask for the inventory as well as the will or administration.** In those years the executor had to have three or four local men value the personal estate and give the court an inventory; after 1782 one was made only on request, so fewer survive [S50]. An inventory lists goods, often room by room, and leaves out land and buildings, so its total is not the whole estate [S50], [S51].

When a historical will or inventory treats a fixed-term lease as a chattel real, copy the parcel and term and check both against the lease. Once the holding and unexpired term match, trace the leasehold interest through the personal-estate papers. Use title deeds or estate papers to trace the freehold separately. Blackstone classed even a thousand-year lease as personal estate. [S206]

**Read “nuncupative” as a will spoken by the testator.** Look for who heard the declaration and record when it was spoken if the document gives a date. Keep the declaration, its written record and the court’s proving of the will separate [S171], [S177].

**Read the margins of the registered will and of the act book.** Check whether a marginal note names a surviving executor or legatee, records a further grant, or both, and copy its separate date [S52]. In the Prerogative Court of Canterbury's act books, a later grant is usually noted beside the earlier entry with its month and year; a grant *de bonis non administratis* was made when an executor died or renounced before the estate was fully distributed [S53]. Take a widow or legatee named in such a note as having outlived the testator only when the note says she survived him or records an act of hers after his death, such as taking a grant; a note can name a legatee who died first. Read the later grant as a date she died before only when the note says she died, because a renunciation produces the same grant [S53].

**Use a dated grant to bound the grantee’s birth.** Take the grantee’s name, capacity and date from the grant or act book. Verify the minimum age in force for that capacity on the grant date. Subtract the verified minimum from the grant year to estimate the latest possible birth year [S168]. Record it as an inferred bound. Check the exact grant date and the court’s dating conventions before ruling out a birth near the boundary.

**Read the capacity in which the person acted.** Under the older English rule, someone entitled to administer an intestate estate in their own right had to be 21 [S169]. A grant *durante minore aetate* appointed someone else to act during the minority of the person entitled [S169]. A named executor could act at 17 before 38 Geo. III c. 87 changed the rule for sole executors [S169], [S170]. Leave the age bound open if the record gives only a nomination or the capacity remains unclear.

**For a landed family, find the settlement before reading a will or sale as a disposal of the land.** Under a strict settlement the estate was conveyed to trustees, the holder was tenant for life, and sales were often difficult to arrange [S54]. A post warns that a gentry family's apparent owner may have been only a tenant for life, with trustees in control [S55]. Before inferring heirs or a sale from his will or a deed, look for the settlement in the family or estate papers.

## 3. Father missing from a baptism

1. **Before 1834, search the parish chest** for the parish where the baptism took place and the period around it [S5], [S7]. Look for:
   - bastardy examinations
   - bastardy bonds
   - lump-sum settlements paid to the parish
   - overseers' or churchwardens' accounts showing regular payments to the mother [S7]
   - vestry minutes and court leet presentments [S6]

   Under the 1733 Bastardy Act (6 Geo. II c.31), a reputed father who failed to support an illegitimate child could be imprisoned [S7]. That is why the parish pressed for a name and a bond.
2. **After 1834, move to the union and workhouse records** for the poor law union in your jurisdiction table, and to petty sessions records [S7]. Parish-chest bastardy material largely stops under the new poor law [S7].
3. **Treat the named man as an allegation.** Authorities pressed the mother to name a father so that someone could be made to pay. A bastardy record therefore records an allegation, not proven paternity [S8]. The presenter says regular payments to the mother suggest the child was the payer's [S7]. That makes the payer a hypothesis to test, not a finding. Parish entries can also note that the father was dead or serving in the militia [S7].
4. **Do not infer paternity from a stepfather.** A later census that shows the child first as the wife's son and later as the son of her husband does not settle paternity [S6].
5. **Log the gaps.** Many parish chests have not survived, and many that survive are not digitised [S7]. Record survival, digitisation and the date range you inspected. A gap in coverage is not a negative finding.
6. **Other routes** the presenter names [S7]:
   - who raised or supported the child, including an apprenticeship master
   - petty sessions and quarter sessions records
   - newspapers

## 4. Apprenticeships

1. **The stamp-duty registers (1710–1811, TNA series IR 1) do not cover everyone.**
   - They leave out apprenticeships arranged by the parish or by public charities, because no duty was due [S9].
   - Informal arrangements, such as with a relative, may not appear [S9].
   - For London, IR 1 also holds separate Town Registers for 1711–1811 (The National Archives). Search them before treating a London case as uncovered.

   Record a miss in these registers as "no entry found", not as proof there was no apprenticeship. Class the case as uncovered only when its type (parish, charity or informal) or its date (outside 1710–1811) puts it outside the registers. Either way, go next to parish-chest, guild or company, and freedom-of-the-city records. The registers are richest from 1710 to about 1754 [S10]. Read the actual entry for any parent named; do not infer a parent or its omission from a universal year cutoff.
2. **A family-held indenture is one of two counterparts.** The agreement was between the master and the apprentice's father or guardian, and each side kept a copy [S10]. Supporting records exist only in particular cases: a stamp-duty entry only where duty was paid, and freedom records only where the indenture was used to gain the freedom of a city, particularly London [S10].
3. **Searching by master's name.** The stamp-duty registers name the master, so if the ancestor became a master, his apprentices can be found there. TNA also holds contemporary master indexes (IR 1/74–79). Indentures are rarely indexed by master [S10], so record a failed search there as "no entry found", not as proof he took no apprentices.
4. **The premium payer is a candidate, not a parent.** The person who paid the indenture premium or signed for the child is someone to test as a supporter or father. Do not record him as a proven parent [S7].

**For a child who may have been bound by the parish, look under Overseers of the Poor.** Search the parish apprentice register and indentures, then the overseers’ accounts or vestry minutes if the indenture is missing [S132 @2026-12-11], [S141 @2026-12-11]. Record the child’s name, age and home parish, any named parent, and the master’s name, trade and parish where given [S132 @2026-12-11], [S142 @2026-12-11], [S143 @2026-12-11].

**Take the term and the parties from the binding.** Use the stated years, ending age or other condition to determine the term [S132], [S141], [S142]. Parish officers could bind a poor child with the assent of two justices [S144]. Record who bound the child. Enter parental consent only where a source attests it.

**Read “parish apprentice” as a placement.** Check the indenture for the work or training specified, which could be agricultural labour or domestic service [S153], [S161]. Read “husbandry” as a lead to agricultural work and “housewifery” as a lead to domestic service [S161]. If a transcript reads “midwifery”, check the original wording before assigning a trade. Record promised work separately from documented duties.

**Trace both parishes when the master lived elsewhere.** Start with the named home parish’s records of children bound out. Use the named master’s parish to follow the placement. If the placement parish is missing, add neighbouring parishes to the search, then follow any evidence of a more distant placement [S132], [S141], [S143].

**Use a binding to test settlement in the parish where the child lived.** The Poor Relief Act 1691 made binding by indenture and residence in a parish a basis for settlement [S159]. Take the master’s parish from the indenture as a lead and check the settlement examination for where the apprentice actually lived [S153], [S159], [S160]. For later relief, establish the last qualifying settlement and check the rule in force on the relief date before assigning responsibility [S160].

**A northern mill worker with no local baptism may have been a parish apprentice sent from far away.** London parishes bound pauper children to distant employers, and those sent furthest were generally placed in northern cotton mills. In a sample of 3,285 London parish apprentices of 1767–1833, cotton bindings were concentrated in the 1790s and 1800s and none were made after 1819; an 1816 Act limited how far London parish apprentices could be sent [S56]. A post applies the same test to children of southern parishes generally, and the reverse search to a southern sibling who disappears without a burial [S57]. Treat it as a hypothesis: search candidate sending parishes' apprentice registers and indentures, and confirm the birthplace from the 1851 or a later census.

## 5. A label that says only "dissenter" or "nonconformist"

1. **Keep the label exactly as written.**
   - The two terms were used almost interchangeably for Protestants who did not conform to the Act of Uniformity 1662. In many places Presbyterians and Congregationalists were treated as one group, and records often do not name the denomination [S11].
   - Do not upgrade the label to a specific denomination.
2. **To identify the group, look outside religious registers** [S11]:
   - the nonconforming minister whose meetings the person regularly attended
   - prosecutions in church or civil courts
   - quarter sessions records
   - tax records
3. **For a suspected Catholic, roughly the 1570s to the Roman Catholic Relief Act of 1829** [S11]:
   - Sporadic, inconsistent Church of England entries may mean minimal outward conformity. Treat that as a hypothesis only [S11]. It does not apply to a marriage of 1754–1837, which the law required to take place in the Church of England (step 4).
   - The Act of Toleration (1689) gave Protestant dissenters freedom of worship but excluded Catholics [S11] and those who denied the Trinity (Queen Mary University of London, Dissenting Academies Online).
   - Search Anglican, parish-chest, nonconformist and Catholic records for the whole period before calling the person absent. Not being in a Catholic register is not proof they were not Catholic [S11].
   - The presenter names the Catholic Record Society's transcribed Catholic censuses as a route to check [S11]. The Society published the 1767 Returns of Papists. The presenter's claim that it has transcribed most surviving censuses is unconfirmed.
4. **For a marriage from 1754 to 1837, search the Anglican register first.** From 25 March 1754 (Hardwicke's Marriage Act, replaced in 1823 by a Marriage Act with the same rule) until civil marriage began in 1837, only Church of England marriages were legal in England and Wales [S12], [S16]. Quakers and Jews (where both partners were Quakers, or both Jewish) and the royal family were exempt [S12], [S14], [S35]. A nonconformist or Catholic couple of those years will normally be in the parish register. The rule did not apply in Scotland or Ireland [S14], [S15].
5. **Do not treat TNA as the home of every chapel register.** Registers surrendered to the Non-Parochial Registers Commissions of 1837 (deposited in 1840) and 1857 are at TNA in RG 4 and RG 8 [S12], [S13]. The other surrendered series are RG 5, the birth certificates of the Dr Williams's Library and Wesleyan Methodist registries; RG 6, the Quaker registers (1578–1841); and RG 7, the Fleet and other clandestine marriage registers (1667–c.1777) [S34]. From 1742 until 1837, Dr Williams's Library registry recorded almost 50,000 births of London-area dissenters, with entries back to 1716. Its registers and indexes are in RG 4 [S34]. Search RG 4 to RG 8 on TheGenealogist (TNA's partner) or its pay-per-view site BMDRegisters; Ancestry has RG 4, RG 5 and RG 8 in one collection and RG 7 in another [S12], [S34]. Many chapels kept theirs. Most post-1837 nonconformist registers are in local record offices, and many burial registers are still at the burial ground [S12]. A miss in RG 4 or RG 8 is not a search of the chapel's own registers.

**For a disputed descent, date the court proceeding as well as the chapel entry.** Record what the register says about the ceremony and distinguish it from the evidence accepted in court [S181]. Under the Non-Parochial Registers Act 1840, eligible deposited registers became admissible, and certified extracts could be used in civil cases. The Act excluded the specified Fleet and other clandestine registers from that provision [S183]. Check the case papers for what the court admitted and what it found about the relationship.

**Search by event when the Anglican register falls silent.** Keep the family’s denomination open if you find an Anglican marriage during the period in step 4. Search the family’s births, baptisms, deaths and burials in the nonconformist collections as well [S113], [S115].

For a birth or baptism, search MyHeritage’s *England & Wales, Nonconformist Births and Baptism, 1660–1848* (collection 20981). Include suspected Catholic families in the search. Copy the child’s name, birth date and place, baptism date and parents’ names as given, and record the denomination only when the entry supplies it [S115 @2026-11-22], [S116 @2026-11-22].

For a death or burial, search MyHeritage’s *England & Wales, Nonconformist Deaths and Burials, 1665–1837* (collection 20980). Record the deceased’s name and residence, then capture each event’s date and place separately where given, along with any age at death or names of parents or spouse. A miss in either collection leaves the chapel’s own records and any separate Catholic registers to search [S115 @2026-11-22], [S117 @2026-11-22], [S113 @2026-11-22].

**Check the parish burial register if the chapel appears to have had no burial ground.** For a Baptist or Congregational chapel, look in the Church of England burial register of the parish that served the place at the time [S185]. Check dated evidence for separate local burial grounds as well, and record the person’s denomination only when evidence identifies it [S186].

Check the death or burial hit for a birth date and a stated denomination [S116 @2026-12-11], [S117 @2026-12-11]. Use the birth date to look for a birth or baptism entry. Keep any birth-year estimate from the age at death separate from a stated birth date.

**Compare both hits when one child’s name is shorter.** Compare both parents’ names and the birth date and place. In your account, follow each hit to its image and compare the record references before counting separate births or independent evidence. MyHeritage’s January 2026 example gives Mary Wollstonecraft Godwin and Mary Wollstonecraft for the same birth and parents [S115], a birth TheGenealogist locates in Dr Williams’s Library registry [S118].

**Dr Williams's Library registry was not only for London families.** It served the Baptist, Independent and Presbyterian congregations of London and within twelve miles of it, but parents from most parts of the British Isles, and even from abroad, also used it [S13]. The almost 50,000 births in item 5 are the registry's total, not a count of London families [S13]. Search RG 4 for a dissenter's birth of 1716–1837 wherever the family lived.

**Read an older "Nonconformist" label as "outside the Church of England".** Gloucestershire Archives counts Roman Catholic and Jewish congregations among its nonconformist records [S58], and a post reads a public cemetery's "Nonconformist" section and its separate register in the same wide sense [S59]. Do not rule out a Catholic because of the label, or take it as proof of Protestant dissent. Where the cemetery also kept a Catholic section, search its register too.

**Do not read a will's religious preamble as the testator's own belief.** J. D. Alsop treats preambles as formulae (based on the available excerpt of his 1989 article and its notes): read in isolation, a preamble would have to be highly personal to show conviction, and he cites the test that only wording unusual within one scribe's series of wills counts [S60]. Extend the comparison to neighbouring scribes when the same opening recurs, as similar formulae can cross parish boundaries [S51]. Compare the preamble with other wills of the same place, period and scribe before using it as a denomination clue.

**For a possible Huguenot family, check the Huguenot Library's list of family research files.** The Huguenot Society publishes the list of surnames for which the library holds a research file [S61 @2026-11-14]; the library is currently housed with UCL Special Collections at The National Archives [S62 @2026-11-14]. The list includes common English surnames such as Archer and Baldwin [S61 @2026-11-14], and a post notes that other Huguenot surnames may simply not have been researched [S63 @2026-11-14]. Treat a listed surname as a lead to test, and a missing one as no evidence either way.

## 6. Wales: names and record routing

1. **Do not identify a Welsh person by surname alone.** Fixed surnames came late and from the top down: most noble families had them by the 16th century, the gentry generally in the 16th, yeomen in the 17th and 18th, and many farmers and labourers only in the 19th or later. Patronymics lasted into the early 19th century in rural areas [S22], [S23], [S27].
   - Before a fixed surname, a man is named as X ap (or ab) Y, "son of Y", and a woman as X ferch Y, "daughter of Y" [S22], [S23].
   - Surnames grew out of these forms: ap Rhys became Price, ap Hywel Powell and ap Hugh Pugh; others add -s to the father's forename, as in Jones or Davies [S22], [S23].
   - Father and son, or brothers, can therefore carry different surnames [S22]. Do not reject a candidate father for that reason. Identify people by parish, farm, occupation and spouse.
   - Search places in both their English and Welsh forms. The same patronymic problem in another region is handled in [Scandinavian patronymic and farm-name record recovery](scandinavian-patronymic-farm-name-record-recovery.md).
2. **Look for pre-1858 Welsh wills at the National Library of Wales (NLW), not at TNA or a county record office.** NLW holds the wills proved in the Welsh church courts [S17], and they are free to search and view on its website (1521–1858, with dates varying by diocese) [S36]. For a probate of 1653–1660, use PROB 11 at TNA instead, as §2 describes. TNA has only PCC wills, for example where the deceased held land in more than one Welsh diocese [S17]. Some border parishes in Powys and Monmouthshire lay in the diocese of Hereford; their wills are at Herefordshire Archive and Records Centre [S18]. Read the diocese from the §1 jurisdiction table before choosing.
3. **Use NLW for the other diocesan series too.** It holds the marriage bonds and allegations (search its catalogue for them), the bishop's transcripts (not digitised) and the diocesan copies of the tithe maps and apportionments, except for districts that went to English dioceses at disestablishment [S19], [S20], [S21].
   - **Use the marriage entry to choose the supplemental search.** For a pre-1837 marriage that gives only a parish, copy whether it says *by banns* or *by licence*, its date and both parties' stated parishes. For banns, seek the surviving banns register for the relevant parish or parishes; for a licence, seek the issuing authority's bonds and allegations, using the dated jurisdiction and custodian above. Keep the marriage, banns, allegation and bond as separate records. A licence application or banns entry does not establish that the wedding occurred. GenealCymru describes this overlooked branch and notes that some licence papers add a farm name [S28]. NLW confirms that its bonds can give location details [S29]; neither source guarantees a house name in a particular file.
   - **Turn an added house or farm name into a bounded search.** Preserve its spelling, date and source locator. Locate the place within the recorded parish, then inspect relevant census households, tithe map/apportionment entries and parish events for the supported people and period. Keep landowner, occupier and resident roles separate. List competing households and co-resident namesakes explicitly; a shared house name alone does not identify the spouses. Retain a missing supplemental record, an unresolved place or a gap between the marriage and later residence as that specific open link. This targeted chain is authored synthesis, not a verified reconstruction of the presenter's family.
4. **Search chapel registers alongside parish registers.** On Census Sunday 1851 most people attending worship in Wales were nonconformists [S24], [S25]. Apply §5 to Welsh chapels.
5. **Search Welsh newspapers in Welsh and in English.** An English-only search misses the Welsh-language press.
6. **Find the local archive with the Archives Wales repository map.** Services follow modern local authorities, not historic counties [S26].

**Search for Welsh chapel membership lists and minute books as well as registers.** Look up the chapel by name and locality in the local archive catalogue and the National Library of Wales’s Main Catalogue. If baptisms, marriages or burials are missing, check the lists and minutes for a dated entry linking the person to the congregation. Record that link separately from any vital event [S112 @2026-11-22], [S113 @2026-11-22], [S114 @2026-11-22].

## 7. A man's age with no census entry

For a man who died before the 1841 census, do not rest his birth year on the burial age or a death notice alone. Search the United Grand Lodge of England membership registers: the Museum of Freemasonry says over 1.7 million names from the registers of 1751 to 1921 are on Ancestry, and that an entry normally gives the man's age, address and occupation with the date he joined the lodge, but no date of birth [S39 @2026-11-12]. That dated age is a separate estimate to compare with the burial and newspaper ages. Calculate the possible birth years from the dated age at admission and record which newspaper or burial age agrees and which conflicts [S40 @2026-11-12]. Record the age as the lodge return gives it, and a miss as "no entry found": only freemasons appear.

## 8. Probate from 1858

1. **Search GOV.UK's probate records from the year of death forward.** They cover grants in England and Wales from 1858 and are filed under the year the grant was issued, not the year of death; if the person is missing from the death year, check the following years [S64 @2026-11-14], [S65 @2026-11-14].
2. **Read the National Probate Calendar entry before buying a death certificate or a copy.** It may give the deceased's address and occupation, the date and place of death, the date and place of the grant, the executors or administrators with their relationship to the deceased, and the value of the estate [S66 @2026-11-14], [S67 @2026-11-14].
3. **The people named received the grant; they are not the heirs.** Executors and administrators may or may not also inherit, and the calendar lists no beneficiaries [S65 @2026-11-14], [S66 @2026-11-14]. Take beneficiaries from the will.
4. **Read the grant type before deciding whether there is a will.** "Probate" and "Admon with Will" grants contain a will; a plain "Administration" (Admon) does not [S64 @2026-11-14]. Do not read every administration as intestacy, as one post does [S65 @2026-11-14]: order the will for an "Admon with Will".

## 9. A marriage the register does not show

1. **1653–1660: look for a civil marriage, including in neighbouring parishes.** From 29 September 1653 couples married before a Justice of the Peace, with the parish's elected "register" present to record it [S68 @2026-11-14], [S70 @2026-11-14]. Not every parish had a justice, so the marriage may be recorded where the nearest one lived [S68 @2026-11-14]. In 1657 Parliament repealed the clause that made this the only valid form, and from 1660 the Book of Common Prayer was again the only sanctioned basis for a marriage [S69 @2026-11-14]. Search the neighbouring parishes' registers for these years before calling the marriage missing.

2. **Search beyond home when affinity may have barred a marriage.** Establish the exact relationship and date before interpreting legal validity. The 1835 Act protected earlier marriages from annulment for affinity unless a suit was already pending, and made later marriages within the prohibited degrees void [S111]. Later reforms covered a deceased wife’s sister in 1907, a deceased brother’s widow in 1921 and specified nieces or nephews by marriage in 1931 [S71], [S109]. A researcher reported a niece-by-marriage couple marrying 200 miles from home [S72]. Check distant and overseas registers and the possibility that the couple lived together unmarried. Keep successive marriages to sisters open for documentary testing [S73].

3. **For a marriage by licence, look for the allegation and the bond.** They exist only for licence marriages [S74 @2026-11-14] and were kept by the issuing authority, usually a church court; the licence itself went to the couple [S75 @2026-11-14]. The register should say "by licence" [S76 @2026-11-14], but the note was not always made, so its absence does not rule out a licence [S74 @2026-11-14]. Bonds were required until 1823 [S75 @2026-11-14]. The bond's sum was a penalty owed only if the allegation proved untrue [S77 @2026-11-14]; do not read it as the groom's or the bondsman's wealth [S74 @2026-11-14].
4. **If the marriage register is lost or damaged, look for the banns.** From 1754 banns entries are found either in the marriage register or in a separate banns register [S102 @2026-11-14], and surviving banns books are at local archives [S76 @2026-11-14]. A separate banns book can survive the loss of the marriage register. Banns were read on the three Sundays before the wedding [S75 @2026-11-14], so an entry gives the approximate date of the intended marriage; it does not prove that the wedding took place [S74 @2026-11-14]. The banns-or-licence routing in §6 applies to English marriages as well.

**For a parish miss before Hardwicke’s Act took effect, check for a clandestine marriage if London is plausible.** Browse the Fleet registers and notebooks in RG 7 for the years they cover from 1667 up to the 1754 change described in §5 [S181], [S182]. Use the entry’s stated residences and ceremony location to test the match. Apply the marriage rules for the date of the ceremony.

## 10. Before you read the register's silence as an absence

**For a baptism, marriage or burial before 1538, keep the event open if the parish register is silent.** Thomas Cromwell’s 1538 injunction required parish clergy in England and Wales to record these events [S129], [S130]. An earlier event may never have been entered.

Use §1 to identify any manor that covered the locality, then search its surviving court rolls for evidence about the family [S128]. For a possible death, look for an entry reporting a tenant’s death or recording an heir’s admission to the holding [S128], [S131]. Record the court date separately from any death date the roll gives.

When a court entry reports a tenant’s death and calls for someone to be admitted, trace the parcel through later sessions. Record the reported death, the presentment, each proclamation and any admission separately. Use dated recitals in a later admission to locate earlier sessions. In the Hethersett Woodhall transcript, the July 1790 entry calls its proclamation both first and second, and the November admission gives conflicting names for the deceased tenant. Preserve the conflicting readings and check the original court book before resolving them. [S207]

**If the event predates the parish, search the church that served the place at the time.** Use the parish history to identify the older parish [S132], [S133]. For baptisms in the early years of a daughter church, check its mother church’s register as well as any surviving register of the daughter church. The daughter church could have opened before keeping its own baptism register [S134].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The baptism subject’s name and any event details entered with it go to FamilySearch. Apply the privacy gate in `SKILL.md` before submitting a person query.

**For a baptism at St Mary the Virgin in Dover, search FamilySearch collection 2384987**, *England, Kent, Canterbury Parish Registers, 1538–1986* [S149 @2026-12-12], [S150 @2026-12-12]. The image list includes churches outside Canterbury city [S151 @2026-12-12]. If the index search comes up empty, open the collection’s image browser and choose **Dover, St. Mary-the-Virgin Church** [S150 @2026-12-12], [S151 @2026-12-12]. Use the baptism register’s own dates to establish coverage before logging a miss.

If the images cannot be opened, use the Kent History and Library Centre’s parish register guide. It lists the Dover St Mary parish registers at Canterbury Cathedral Archives and photographic copies at the Kent History and Library Centre [S152 @2026-12-12].

**Find the parish in FreeREG’s Records menu.** Choose the historical county and open the place’s coverage page. FreeREG uses its 1831 county boundaries. Dewsbury is listed under **Yorkshire, West Riding** [S187 @2026-12-20], [S189 @2026-12-20].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A FreeREG person query sends the entered name, locality and event filters to FreeREG. Apply the privacy gate in `SKILL.md` before submitting identifying terms.

**Narrow the FreeREG surname search.** In **Search**, select just that county to enable the place list. Choose the place, enter the surname and use the known event type and year range [S188 @2026-12-20].

**Check coverage at each FreeREG level.** Compare the same event and decade in the place, church and individual register tables. A blank or zero leaves the underlying register’s coverage open. At Dewsbury the place and All Saints church tables both show 2,895 baptisms for 1780–1789. At All Saints the baptism cell for that decade is blank under **Parish Register**, while **Other Transcript** lists 2,895 [S189 @2026-12-20], [S195 @2026-12-20], [S190 @2026-12-20], [S191 @2026-12-20]. Check **Gaps and Embargoes** and the source notes for the register you used. If the blank or the transcript’s source remains unexplained, check the archive’s underlying register for the event and year [S191 @2026-12-20], [S192 @2026-12-20].

**Read the wording of neighbouring entries in an early Anglican register.** If the parish kept baptisms, marriages and burials in one chronological sequence, browse adjacent entries and classify each event before transcribing its date or recording a gap [S193]. Chadwick’s printed Dewsbury extract shows all three types on a single page [S194].

**Check the margin for a death date.** In an Anglican entry using the burial form introduced in 1813, take the burial date from the entry and check its margin for a separately recorded death date. Keep the two dates in separate fields and leave the death date open if the entry gives none [S193].

In a pre-1837 Anglican burial, copy any wording that names a married woman’s husband or a child’s father. Leave the name open if the entry gives none. [S185]

If successive groups of baptisms name different wives, look for the first wife’s burial and the husband’s remarriage. If the names are interspersed, look for marriages of men with the same name. Check a single discrepancy as a possible register error. Put the woman’s burial and any stated death date on the same timeline as the child’s birth and baptism, with a separate date for each. If both identities and the dates are secure, a birth on a later date than the woman’s established death or burial excludes her as the mother. If the baptism followed the burial and the birth date is unknown, leave maternity open. [S208] [S193]

1. **Check the register’s contents year by year.** Read clerks’ notes and compare entry counts. Tarporley’s clerk explained a break in 1643–1648 [S78]. A reader of the Leeds registers reported missing chapelry baptisms and Interregnum entries copied later from the civil clerk’s notes despite continuity in the dates [S79]. Identify the years, chapelries and event types the surviving entries actually cover.
2. **1640–1660: expect gaps in the register and in the bishop's transcripts.** In the diocese of Gloucester no transcripts at all were kept between 1640 and 1660 [S80]. Check the diocese's own list of surviving transcripts before relying on one to fill these years. From 1653 an elected parish "register", who need not be the minister, kept the record [S68], and births were entered instead of baptisms [S81]. Treat patchy or missing entries for these years as a coverage gap [S81], [S70].
3. **The register may be a later fair copy.** Many clergy noted baptisms and burials in a day book and wrote them into the parchment register later, often much later; entries could be miscopied or left out, or a day book lost [S82]. Blank names or dates suggest an entry written long after the event, and some bishop's transcripts hold entries that the register lacks [S83]. Compare the transcript with the register entry by entry.
4. **Read "chrisom child of [father]" as a term, not a name.** It meant a child who died within a month of baptism, and London's bills of mortality used it for infants who died within a month of birth [S84]. A post reads it as covering a baby who died before baptism too [S85]. Do not enter "Chrisom" as a given name, and do not infer a baptism, or its absence, from the word.
5. **Look for burial-in-woollen affidavits outside the register.** The Burial in Woollen Acts required woollen burial and an affidavit within eight days. Loose affidavits were kept in parish chests, with uneven survival [S86]. At Leeds, one reader found that the register’s woollen-burial notes stopped in 1704, long before repeal in 1814 [S87], [S86]. Search for loose affidavits even where the register falls silent.

Whenever a parish register is missing, check for a separately kept bishop’s transcript for the same parish, event type and year. Read the dates and events the surviving return actually covers before logging a miss. Gloucestershire Archives reports that many parishes stopped keeping transcripts after civil registration began in 1837. [S210]

For an east Kent parish with both series, check the archidiaconal return on its Michaelmas-to-Michaelmas cycle and the consistory return on its Lady Day-to-Lady Day cycle. For a parish exempt from archidiaconal jurisdiction, check its single series. Read the dates on each surviving return because some cover only half a year. [S83]

Transcribe the date as written, including both years when the entry gives them. For a single-year date from 1 January through 24 March under Lady Day dating, if you establish that the written year is under that convention, add the January-based year in square brackets and note the basis for it. Keep the written day and month. If the convention is unclear, check both possible years and leave the supplied year open until the record supports it. [S209]

**Check whether the parish kept a Dade-style register.** From 1777 the archbishop of York required extra detail in every parish of the diocese, though few clergymen consistently complied, and the practice largely ended in 1813 [S88 @2026-11-14]. BYU's Discovering English Ancestors site maps the parishes in Yorkshire and elsewhere whose registers record extra information, with the years and the details given, and offers the data as a spreadsheet [S88 @2026-11-14]. A post adds that any register with habitually fuller entries is now called a Dade register [S89 @2026-11-14]. Use the extra details where they exist, and do not read a plain York register of 1777–1812 as a lost series.

## 11. Name lists before the 1841 census

1. **1641/2: the Protestation Returns.** Search surviving returns for men who took the oath or were recorded as refusing it [S90 @2026-11-19], [S91 @2026-11-19]. Parliament’s archival collections have moved to The National Archives at Kew [S107 @2026-11-19]. TNA reports surviving returns for about a third of English counties [S108 @2026-11-19]. Check the parish’s coverage and any locally retained return. Absence cannot establish that a particular man was under 18: he could have been absent, deceased or omitted [S70 @2026-11-19]. Resolve competing ages with independent records.

2. **1662–1689: the Hearth Tax.** The occupier paid, and people who paid no poor or church rate were exempt [S92 @2026-11-14], as were paupers whose house was worth under £1 a year and who had no other property worth over £1 a year and an income under £10 [S93 @2026-11-14]. From 1664 anyone with more than two hearths was liable even if otherwise exempt; the lists were to name exempt householders by 1665, and printed exemption forms from 1670 recorded names [S93 @2026-11-14]. A post's rule that paupers with one hearth were excluded is not the test [S94 @2026-11-14]. An exempt household may be in a separate list, on a certificate, or nowhere, so its absence is not proof that it did not live there.
3. **1780–1832: the Land Tax.** From 1772 the returns list occupiers as well as owners, paupers excepted. The duplicates of 1780–1832, used to establish the right to vote, are with the Quarter Sessions records at county record offices; earlier survival is patchy [S95 @2026-11-14]. Read a parish's returns year by year to date a move in or out and property passing to the next generation [S94 @2026-11-14], keeping the owner and occupier columns apart.
4. **Before 1832: poll books exist only where the franchise and a contest produced them.** Wikipedia's list of counties and boroughs of the unreformed House of Commons in 1800 gives each English and Welsh borough's franchise type, its voters in 1800 and how often it was contested [S96 @2026-11-14]; a post uses the franchise type to judge whether name-rich voter lists can exist [S97 @2026-11-14]. With no contest there was no poll, and no poll book [S98 @2026-11-14]. Check Gibson and Rogers, *Poll Books c. 1696–1872*, for survivals, then the county record office's catalogue: local archives hold manuscript poll books for their area [S99 @2026-11-14], [S43 @2026-11-14]. A man missing from a poll book may simply not have been an elector.
5. **1801–1831: surviving local listings.** The official 1821 returns were numbers only; some places drew up lists of names, which usually give only the head of household [S100 @2026-11-14]. In 1821 each family was counted as chiefly employed in agriculture, in trade, manufacture or handicraft, or in neither [S100 @2026-11-14]. A broad class that disagrees with a directory occupation is a lead (two occupations, or a change between the dates), not proof of a different man [S101 @2026-11-14].

## Deliver

Return:

- the dated jurisdiction table, with the map version and the date you consulted it
- for each question: the series chosen, its custodian, the reason for the choice, and the dates and extent inspected
- the probate locator chain: court (both prerogative courts where property lay in both provinces) → index (with any court abbreviation) → book/volume and folio → register film and image → registered copy or original probate
- a parish-chest, union or petty-sessions search log listing survival, digitisation and access gaps
- named men, premium payers and denomination clues, each recorded as a separate hypothesis with its source
- original labels quoted exactly
- for Welsh cases, the diocese and custodian chosen for wills, the name forms searched, and any marriage → supplemental entry → house/farm → targeted-record chain, with unresolved namesakes and residence links

Where they apply, also return: the manors listed and ruled out; for a grant from 1858, the years searched and the grant type; the marriage routes tried (civil marriage of 1653–1660, licence, banns, prohibited degrees); each register gap found and its likely cause; and each list before 1841 that you searched, with its survival and exemption limits.

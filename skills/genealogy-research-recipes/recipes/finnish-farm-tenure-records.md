---
id: "finnish-farm-tenure-records"
title: "Reconstruct a historical Finnish farm’s tenure and transfers"
summary: "Identify a Finnish holding and reconstruct title, cultivation and transfers using farm histories, tax rolls and district court minutes."
kind: "records"
scope: {"platforms":[],"tasks":["maakirja","lainhuuto","syytinki","Suomen maatilat","Crown farm occupancy"]}
privacy: "none"
gates: []
guardrails: [{"id":"FINNISH-FARM-TENURE-RECORDS-01","text":"Identify the holding and the role attached to each name. Cultivation, residence and title are separate observations."}]
handoff: ["finnish-court-book-recovery","tax-roll-observation-workflow","scandinavian-parish-record-recovery","deed-content-relationship-clues"]
checked: null
checked_basis: null
capabilities: {"browse":["catalogues and public historical records"],"local_script":[],"extensions":[],"data_transfer":[],"contact":[]}
router: {"section": "Nordic countries", "group": "Finland: farms, property and trades", "order": 2380}
---

# Reconstruct a historical Finnish farm’s tenure and transfers

Use this recipe when a historical Finnish farm has several names, more than one household or a change of holder. Gather the historical village and parish, the farm’s names and numbers, and the years of the reported changes.

Identify the holding and the role attached to each name. Cultivation, residence and title are separate observations.

For related work, use [Finnish court-book recovery](finnish-court-book-recovery.md), [tax-roll observations](tax-roll-observation-workflow.md), [parish household reconstruction](scandinavian-parish-record-recovery.md), [deed relationship clues](deed-content-relationship-clues.md).

## Contents

- Distinguish the holdings
- Recover the terms and dates of the transfer
- Trace tenants in the 1912 land-rental survey
- Interpret advertisements as dated offers
- Return packet

## Distinguish the holdings

Search Sarka’s *Sukutilat Webissä* by historical municipality and holding name [S73 @2026-12-12].

Find candidate entries by village and read each farm’s account separately. When a newspaper history and Suomen maatilat use different farm labels, compare the sequence of family names in each candidate entry. Use a matching sequence to choose which holding to test in the court records [S1] [S2].

Keep both candidates open when the farm entries credit the same family with similar lengths of tenure [S1]. If one holding was split from the other, establish the split date before assigning an earlier transfer to either holding [S90].

When a tenancy entry gives a village and farm number without a farm name, look up that pair in Maanmittaushallitus’s survey index (*Uudistushakemisto*) [S75] [S76]. Keep the indexed name alongside the original number and check the match in a parish register close to the tenancy date [S77].

Look for a Finnish Heritage Agency site description under the village named in the estate sale notice. The Mattila offer reported by Kyläkoski names Mälikkälä [S42†]. Compare the notice date and named holding with the description’s dated manor affiliations before assigning the holding to a manor [S45]. Compare the notice’s building descriptions with construction dates in the local museum’s manor history. Exclude buildings whose earliest parts postdate the notice from the advertised inventory [S46].

When the 1888 *Hämeen Sanomat* account of southeastern Häme calls a manor a *sukutalo*, record the historical association with a noble family. The excerpt reproduced by Kyläkoski includes manors already in peasant hands [S89]. Use the title records to establish ownership at the time of the account [S3].

When a retrospective newspaper account calls someone by a farm name, check the farm’s communion-book page (*rippikirja*) for the person’s arrival and entry as farm head [S21] [S23]. If the entry confirms the person held that role at the named farm, record the newspaper wording as a farm byname and require separate evidence before treating it as an inherited surname [S22].

When two holding names appear together in a communion book, check the same village in the earliest surviving book and work forward through the intervening volumes [S80]. Record the earliest attestation you can verify for each name and use those entries to test the proposed order in the parish books. Leave the start of each name’s use open unless a record dates it. In Ikaalinen’s Riitiala village, the locator for Muumäki in I Aa:1 (1734–1740), p. 103 [S81], predates the pairing of Muumäki and Kokemäki indexed in I Aa:9, p. 388 [S82].

When a historical Finnish obituary names a house as the birthplace, record the house and any stated village as the reported birthplace [S88]. If the notice gives only the place, leave the father’s status on that holding open. Check the father’s occupation in the child’s baptism entry [S23] and look for separate title evidence before assigning ownership [S3].

When a memorial notice describes a child’s family as lodgers and a communion-book entry lists a parent as *talollinen*, compare the family’s farm and croft entries in successive volumes [S39] [S23]. Keep each role with the entry that records it and leave the parent’s status at the child’s birth open unless the dated evidence establishes it.

When an owner held both a manor and another farm in the same village, compare the farm headings and household entries in the communion book for the years in question [S23] [S79], following the comparison reported by Kyläkoski [S78†]. Record the holding where the household is listed and leave the site of a specific dwelling open unless the evidence locates it.

When one brother managed an estate and another appears in a different parish, compare the first estate’s dated ownership history with those of candidate estates in the second parish [S3]. Treat an owner who held both properties at the relevant dates as a lead, as Kyläkoski suggests [S10]. Check the second brother’s communion-book entry under the candidate holding for his role and any arrival note [S23]. Leave his reason for appearing there open until a record links it to the owner.

When a later owner’s biography reaches back into a gap in the estate’s ownership history, record whom it names as proprietor during the management period. Date the manager’s later purchase separately [S95]. At Jokioinen, von Willebrand managed the estate for Reuterholm before acquiring an interest in it in 1791 [S94].

Test a memoir’s claim of parental farm ownership with the parish-register comparison reported by Kyläkoski [S48†]. Compare the father’s designation at marriage, his occupation in the child’s baptism entry and the household’s placement in successive communion books, including any pages for landless residents [S23]. Read *talollisen poika* (*bondeson*) as a parentage designation and *renki* (*dräng*) as an occupation [S49]. Keep each status tied to the date or span its entry supports and establish ownership from separate title evidence [S3].

Copy the reporting or submission year from the compiled farm account. Give earlier ownership, construction and renovation dates their own fields. Preserve the stated production period and keep it separate from the reporting year [S11] [S2].

When a later manor history dates the main house, compare its account of construction and alterations with the farm-book description of the same building [S11] [S74]. Match each outbuilding by its own description [S2]. If the accounts give different dates for the same building phase, keep each reported date with its source and leave the date open.

Keep separate rows for each holding in the poll-tax roll (*henkikirja*) and land register (*maakirja*). Copy the village, holding number or name, mantal share, tenure label and the role the record attaches to the person. Compare the rows before treating a second cultivator as a formally divided property [S4] [S5].

For an *akumenttitila* in the 1888 southeastern Häme account, record the destination of the reported tax journey (*veromatka*) separately from the holding’s parish. The excerpt reproduced by Kyläkoski gives routes from Asikkala to Hauho and from Nastola to Kärkölä [S89]. Look up the holding by its own parish and village in the land register [S5].

If the location of a married daughter’s Finnish holding is unclear and her mother died in Stockholm, check the mother’s probate inventory (*bouppteckning*) for the daughter’s parish and holding, as in the case reported by Kyläkoski [S61†]. Read the heir entries in the preamble and check the asset list for the same holding [S62] [S63]. Record the stated residents and any named owner with their roles and dates.

For an early eighteenth-century holding named in a probate inventory, use the parish and farm to work back through the poll-tax rolls in the provincial voucher books (*tositekirjat*) [S4] [S5]. Record any tenants or stewards listed in earlier years, following the comparison reported by Kyläkoski [S61†]. Use the earliest entry that places the household at the farm to say by when it lived there. Leave the exact arrival date open unless a record dates the move.

When a title entry gives only a shared village name, distinguish the households in the poll-tax roll and use the land-register names, shares and tenure labels to identify candidate holdings [S4] [S5]. Assign the transfer to a holding only when its identifiers or chain of transfers match the court record [S3]. According to Kyläkoski, the two rolls distinguish Hajala and Antintalo where the Antikkala church books obscure the split [S18†].

Check the named holder’s death date before using a land register to date ownership. A reported Pyhänkorva entry carries a deceased holder’s name forward. A single cultivator in the roll supplies a dated listing. Seek a lease or other instrument before assigning the entire estate to that cultivator [S10] [S4] [S5].

When a holder dies and the widow remarries, use the death and marriage dates to select *henkikirjat* before the death, during widowhood and after the remarriage [S23] [S4]. Record who is listed for the same holding in each roll, as in the sequence reported by Kyläkoski [S57†]. Require title evidence before treating the new spouse’s listing as a change of ownership [S3].

For a widow in Iso-Iivari’s Kaarina farmholder list, read the holder’s death under *kuollut* and the original marriage and remarriage under *vihitty* [S98] [S99]. Keep the locality beside each date separate from the farm’s parish and use it to choose the parish register to check [S99] [S23].

When a later *henkikirja* repeats an earlier holder’s name and office, compare the roll year with each candidate’s term of office. Check for a same-named successor before carrying forward the earlier holder’s identity, as in the succession reported by Kyläkoski [S50†]. For a *nimismies* in 1721–1808, check Walta’s *Virkamiehiä* [S52]. For an alumnus of the Turku Academy, compare the term and parentage recorded in Kotivuori’s *Ylioppilasmatrikkeli* [S51].

When a manor history credits building work to a name shared by two generations, check both people’s entries in Kotivuori’s *Ylioppilasmatrikkeli* where available. For each person, copy the stated dates for ownership, arrival at the estate and death into separate fields [S71] [S72]. Compare each timeline with the period the history assigns to the work [S11]. Require evidence linking the work to a specific person before crediting either owner.

When a *Ylioppilasmatrikkeli* biography ends with a dated residence [S53], use the place and year to find the next surviving *henkikirja* [S4]. Compare the entries as in the case reported by Kyläkoski [S50†]. Record the farm and role on any later matching entry. Keep the end of residence open when the biography gives only a dated sighting.

If the relevant communion-book pages are missing, use Iso-Iivari’s farmholder compilation to shortlist the farm, holder and possible year of arrival. Carry those leads into the tax and court series [S7] [S8].

When a sale notice names more than one holding, look up each holding in Iso-Iivari’s farmholder compilation. Use entries whose headship spans include the issue year as holder leads, following the Rymättylä comparison reported by Kyläkoski [S59†] [S60]. Keep each span with its own holding even when the names match.

When one *henkikirja* gives the same name for two holders of separate farm shares, compare the named shares in Iso-Iivari’s farmholder compilation [S54], following the comparison reported by Kyläkoski [S50†]. Use the compiled birth and marriage details to find dated tax or parish entries that distinguish the households [S4] [S23]. Leave either assignment open if the entries fail to link the holder to a share.

When a communion-book entry leaves a person’s next holding unclear, check the relevant farm entries in Iso-Iivari’s compilation for a wedding date, the spouse’s farm byname and the holding the couple later ran [S24] [S25]. Use those leads to locate the marriage entry and the couple’s later communion-book household [S23].

When a child’s birth or baptism entry identifies a historical farm and the parents, browse that farm in Iso-Iivari’s farmholder compilation and match the couple by name [S34] [S35]. Follow the mother’s farm byname to the candidate holding of her parents and use her compiled baptism date to find the parish entry. Confirm the date and parentage there [S35] [S23].

When tracing a child who may have stayed on the family farm, look for the child’s row under that holding in Iso-Iivari’s farmholder compilation [S40] [S41]. Keep any reported death date (*kuollut*) separate from the end of the listed headship (*isännyys*) [S41]. Use the reported death date to find the parish death or burial entry and check the farm’s communion-book household for the last dated evidence of residence [S23].

When checking an age estimate based on a succession in Iso-Iivari’s farmholder compilation [S83], read *isännyys* as headship and *syntynyt* as birth [S84]. Use the earliest underlying entry that places the holder alive in the role. Take the shortest interval that the entry and the later event dates allow as the minimum age. For a higher minimum, look for a recorded birth date or an age stated in a dated marriage or burial entry [S23].

For Crown-tax payments, look up the farm, village and use period in the National Library of Finland’s digitized receipt books. Follow the cited Digi binding number. Keep the printed year apart from the years when the book was used and leave a missing farm unresolved [S12 @2026-11-23] [S13 @2026-11-23].

## Recover the terms and dates of the transfer

Check a published parish description (*pitäjäkuvaus*) for the reported buyer, seller and historical holding name [S14] [S15]. For Hovi in Vihti, search under Suontaan Skoo and consult image 26 of Hipping’s parish description [S16] [S17]. Carry the parties and holding name into the title registration search. Keep the household’s arrival year separate from the purchase date established by the transfer record [S14] [S3].

When tracing a holding associated with a mill, look in the municipality’s planning documents for a cultural environment survey (*kulttuuriympäristöselvitys*, *kulturmiljöutredning*) under the village or mill site [S65] [S66]. Compare the survey’s narrative with its chronology and record the reported farm purchase, each mill’s establishment, trade and permission to establish it as separate observations [S65]. For the Trollshovda survey lead reported by Kyläkoski [S64†], use the narrative to classify the 1739 flour-mill entry as permission and leave the start of operation open [S65].

If the notice leaves the seller unclear and an owner list is unavailable, compare the estate’s communion-book pages before and around the issue date [S23]. Use the outgoing holder as a seller candidate, as in the Piiloinen search reported by Kyläkoski [S42†] [S35]. Check later communion-book entries for the candidate’s next holding [S23]. Establish the seller’s role from the transfer record [S3].

Read a published summons concerning the holding for a reference to an earlier transfer, as in the case reported by Kyläkoski [S56†]. Record the date as a reported transfer date and keep the issue date separate. Use the reported date to look for the transfer instrument and leave the farm’s disposition open until a transfer record or ruling establishes it [S3] [S58].

When a memoir says a parent owned and sold a farm and baptism entries list the parent as a tenant (*torppari*) on the same farm’s land, use the memoir’s timing to target the title registration search [S28]. Check whether the parent appears as the seller and look for evidence of the parent’s earlier title in the sale record and any prior registration it cites [S3]. Keep each tenant label tied to the date of its parish entry [S23] and leave earlier ownership open until title evidence establishes it [S3].

When a family account attributes a farm handover to a will (*testamentti*), check the title-registration minutes and attachments for the instrument covering the holding [S3]. Compare its parties, the share conveyed and any support terms with the account. Record the transfer under the instrument’s own type. Kyläkoski compares a will recalled in a memoir with a signed gift deed (*lahjakirja*) conveying a share of the farm [S85].

When a newspaper reminiscence describes a cottage and cultivation rights received in settlement of an unpaid inheritance share, record the reported arrangement separately from title evidence [S97]. Check what the account says about whether the rights were formally documented and whether the seller disclosed them to the buyer when the holding was sold [S97]. Compare the account with the sale deed and the title-registration attachments before assigning ownership [S3].

When a reminiscence describes the loss of cultivation rights, read on for a separate statement about whether the household was allowed to stay in the cottage [S97]. Record any permission and its stated duration [S97]. Use dated parish or poll-tax entries to test continued residence [S15]. Leave the move-out date open until the evidence dates it.

When a family account puts a forced auction after a farm holder’s death, compare the death date in the parish death or burial register with the earliest dated communion-book entry naming a different holder for the same share [S23], following the comparison reported by Kyläkoski [S86†]. Record the dated holder listing separately from the reported auction. Leave the auction and its date open until an auction record documents the sale of that share [S87].

When a retrospective newspaper account links a courtship to taking over a farm, compare the date attached to the farm-head role in the communion book with the wedding date in the marriage register [S21] [S23]. Record whether the dated evidence places the person in that role before, on or after the wedding. If the communion book dates only the move, leave the start of headship open.

When a marriage entry describes the groom as the old farm head (*vanhaisäntä*), check the farm’s communion-book household for a successor [S26] [S27] [S23]. Leave the handover date open unless a record dates it.

When *Suomen asutuksen yleisluettelo* (SAY) lists a new head for the same holding, record the change in headship as a lead to a handover [S36]. Keep both death and a handover during the former head’s lifetime open [S34] [S35]. Check the parish death or burial register and look for a dated record that places the former head alive after the change [S23].

Before treating the succession as permanent, check the same holding in the next SAY volume and record any years when the former head is listed in that role again [S67] [S36].

When a Stockholm probate inventory names a Finnish farm and its owner, check the inventory of the owner’s previous spouse for the same property, as in the comparison reported by Kyläkoski [S61†]. Match the holding to its SAY entry and check the underlying roll for the role it gives each person [S36]. Keep each ownership statement with its date. If neither inventory records the acquisition, leave its date and terms open and look for the instrument in the Finnish title-registration minutes [S3].

When a later *henkikirja* lists the former head on a share now headed by someone else, test the possibility of a reserved right of residence under a *syytinki*, as suggested in the case reported by Kyläkoski [S50†]. Check the transfer deed, any separate agreement and the court minutes for a clause granting that right [S3] [S55]. Keep the right provisional until a record states it.

When a retrospective farm history gives an owner only by surname, match the surname and holding in a contemporary newspaper notice [S1]. Use that match to locate the court minutes for the holding and record the full name and any office as the minutes give them [S1] [S3].

To identify the owner of an estate before it passed to a company, use the reports of the family’s purchase and resale to bracket the year in question. Keep each issue date, any stated transfer date and the company’s formation date separate [S93]. For Jokioinen, start with the issues reported by Kyläkoski, *Björneborgs Tidning* of 27 September 1861 and *Finlands Allmänna Tidning* of 3 February 1872 [S92†]. Confirm the transfers in the title records [S3].

When the village name is also the court venue, screen place-name hits for the holding’s tenure designation and an explicit reference to a sale [S1]. If an ordinary proceeding (*varsinaisten asioiden pöytäkirjat*) mentions a sale, take the named holding and parties into the search for the deed or title registration [S3]. For the Paimela sale reference reported by Kyläkoski, start with Hollola’s renovated ordinary minutes for Kymenkartano County, KO a:73 (1825), p. 209 [S1] [S91].

Search for the farm and the outgoing owner when a search for the buyer under a later surname fails. Copy both parties as the minutes name them. Use later surnames with given names to find subsequent issues rather than backdating those surnames to the sale [S1] [S3].

In the reported Paimela example, the seller’s name led to the sale in Iitti court district, KO a:27 (1857), page 1163, where the buyers appear without their later surname [S1].

For rural holdings covered by the Turku Provincial Archives’ title-registration card index, look under *Maaseudun lainhuudatuskortisto* (Bdb1) [S20 @2026-12-11].

Use the first registration date from the card to locate the case in the court minutes [S15]. For a sale heard at successive sessions, read the second hearing for any relationship wording between the buyer and seller [S3]. According to Kyläkoski, the second hearing for one Antikkala sale records the parties’ relationship by marriage [S18†].

If the earliest dates on the title-registration cards postdate a roll listing separate holders, find the earliest purchase deed you can for each share in the district court’s title-registration minutes [S3], following the search reported by Kyläkoski [S50†]. Follow any references to earlier title separately for each share [S3]. Leave the date and cause of the original split open when the deeds document later transfers only.

In the title registration minutes, record the sale or deed date separately from the date it was presented in court. Copy the holding and shares conveyed, the price, any relationship wording and any retained rights. For a Crown farm, check the inspection proceedings for the prior occupancy grant and any transfer document cited there [S3] [S6].

When a court book records a claim to a Crown-farm share, as in the case reported by Kyläkoski [S57†], record the claimant and fraction separately from any ruling [S58]. Record the holding’s tenure at the date in question and check the occupancy grant for the right it confers [S6]. Require separate title evidence before assigning private ownership [S3].

From an autonomy-era newspaper notice about establishing a farm (*uudistalo*) on Crown forest land, copy each proposed farm’s name, village and the date of the governor’s decision [S68]. Use those details to look for the application through the provincial office’s petition diary (*anomusdiaari*) and for the governor’s decision among its drafts (*päätöskonseptit*) [S69]. For a reported Senate appeal, look up the appellant in the Senate Economic Department’s appeal diary (*valitusdiaari*). Use the issue date to bound the search for the Senate ruling and follow the diary or decision index to the decision copy (*päätöstaltio*) [S70].

Read the appeal notice through to the disposition. If it says the Senate upheld the governor’s refusal, record the farm as proposed and refused in those proceedings [S68]. Keep each named applicant’s role separate from the notice’s account of who built on the site or recruited applicants for payment [S68].

Look for the sellers’ *syytinki* terms in the title-registration minutes as well as among their attachments [S3]. If the clerk copied the terms into the minutes, as reported by Kyläkoski [S50†] and illustrated by Siponmaa’s transcription [S55], cite the court copy for its wording and record the session and page.

When a forum gives a farm-sale lead, follow its volume and page to the court minutes and identify the proceeding [S34] [S37]. For purchase financing, check the mortgage entry (*kiinnitysasia*) in the registration minutes for the lender’s name and any relationship stated to the buyer [S37] [S38]. Record the loan and security separately from the transfer of title. Leave payment open if the entry only records a loan request or the court’s ruling on security [S37] [S38] [S3].

When tracing a private loan secured on a historical Finnish holding, look for a valuation notice issued for the lender’s estate settlement [S95]. Copy the lender, borrower and pledged holdings. Record the stated loan amount separately from any appraisal of the security [S95]. Use the names to check the receivables in the lender’s probate inventory [S96].

When a notice describes a lifetime *läänitys*, check whether the arrangement gave the beneficiary the revenues of the holding or share. Record the reported right and duration separately from title, establish ownership from the land and title records, and keep the start date open until the grant or agreement dates it [S19] [S5] [S3]. According to Kyläkoski’s reading of the Antikkala notice, the lifetime arrangement concerned the revenues of one holding [S18†].

## Trace tenants in the 1912 land-rental survey

For a tenant covered by the 1912 general land-rental survey (*Maanvuokratilasto*), look for the local returns [S31]. According to the *Akti* excerpt reproduced by Kyläkoski, the survey booklets were added to the Ministry of Agriculture’s Settlement Department (*ASO*) fonds [S29†].

Look under *Maa- ja metsätalousministeriön asutusasiainosaston arkisto* at the National Archives of Finland in Hämeenlinna. Use on-site catalogue 438 to identify the relevant units [S30 @2026-12-11].

Start with the historical province and municipality. According to the *Akti* account reproduced by Kyläkoski, the booklets within a municipality are organized by land-rental district (*maanvuokrapiiri*) [S29†]. If the village is missing from the first booklet, check the municipality’s other districts before treating the village as absent from the survey [S32].

In the village table, match the tenant’s name and rented-holding type, such as *torppa* or *mäkitupa* [S33]. If the croft name is blank, use the farm number alongside those fields. According to the *Akti* excerpt reproduced by Kyläkoski, the table gives that number under the village [S29†].

Check whether the agreement was oral or written before looking for a signed lease [S32]. According to the *Akti* excerpt reproduced by Kyläkoski, the return records the agreement date, term and form, along with annual income and income from outside farming [S29†]. Copy each field separately from the matching row.

## Interpret advertisements as dated offers

For an eighteenth-century Finnish estate, browse the *Posttidningar* advertisement columns for sale notices like those reported by Kyläkoski [S42†] [S43]. Record the land, buildings, livestock and tools listed in the offer, including any crofts or harbor it explicitly includes. List tenants’ deliveries in kind and labor obligations separately from the assets offered [S44].

Find repeat notices for the farm. If a later offer refers to an earlier listing, record its claims about the outcome as the seller’s statement on the later publication date. Keep rental and purchase clauses separate, and align the two issues by beneficiary, tax obligations, payment rate and term, and livestock upkeep [S9].

For a bank’s pledge auction advertised in *Posttidningar*, copy the pledged holdings, associated mills and subordinate farms. Record the stated appraisal separately from the sale price [S95]. Group reprints by scheduled auction date, then match the pledged holdings and appraisals across notices for different dates [S95]. Record each date as a scheduled offering. Check the auction proceedings for the result and the transfer record for title [S87] [S3]. Leave the reason for a repeat offering open unless the records state it.

Read a notice that names a buyer and seller through to any statement cancelling the agreement [S47]. Record the parties to the original sale and date the reported cancellation separately from the sale and the issue. Check the title records before counting the reported sale as a transfer [S3].

Carry the amount mentioned in each advertisement as an offered or reported amount. Use the completed-sale instrument to establish the buyer, date and price for that transfer. Read any reserved maintenance (*syytinki*) clauses for rights to buildings as well as for upkeep obligations [S9] [S3].

Transcribe the mantal share separately from field area. Keep each field-area estimate with its own measurement basis and record any explicitly excluded slash-burn cultivation (*kytö*) separately. For harvest figures, separate the amount already threshed from the expected yield still to be threshed and retain the seller’s time window and qualifications. Enter potential livestock capacity separately from the stock reported on hand [S9].

## Return packet

Return one row per holding and one per dated source observation. Label the person’s role, stated date and date type, farm identifier, exact locator and any unresolved name, subdivision, title or agreement.

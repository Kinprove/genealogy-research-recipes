---
id: "us-freedpeople-record-recovery"
title: "Trace an African American ancestor across the 1870 boundary"
summary: "Trace an African American family back across the 1870 boundary."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "US-FREEDPEOPLE-RECORD-RECOVERY-01", "text": "Surname, enslaver, list order and DNA signals stay separate hypotheses until a record names the person."}]
handoff: []
checked: "2026-11-04"
checked_basis: "opened 2026-11-04"
capabilities: {"browse": ["record catalogues and original images", "public WikiTree categories and profiles", "FamilySearch Family Tree profiles"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "United States", "group": "People, vital and church records", "order": 2700}
---

# Trace an African American ancestor across the 1870 boundary

Use this recipe when an African American family is documented in 1870 or later and the next step is to go back before 1870. It does two jobs. First, it tests whether the family was free or enslaved instead of assuming either. Second, for an enslaved ancestor, it follows a candidate enslaver's personal-property chain. Surname, enslaver, list order and DNA signals stay separate hypotheses until a record names the person.

Overlapping steps live in sibling recipes:

- Changing surnames and family-group comparison across censuses: [census workflows § 9](us-census-practical-workflows.md).
- Full Text Search mechanics and associate searches: [AI for documentary records](ai-for-documentary-records.md) and [FamilySearch workflows § 11](familysearch-practical-record-workflows.md).
- Recovering a whole estate file: [probate case inventory](probate-case-document-inventory.md).
- Identity rulings: [evidence/proof judgment](evidence-proof-judgment.md).

## Contents

- What goes wrong
- 1\. Test free versus enslaved status first
- 2\. Look for a document that names the enslaver
- 3\. Generate and eliminate candidate enslavers
- 4\. Follow the personal-property chain, not land
- 5\. Build a per-document register of named enslaved people
- 6\. Check segregated series before calling a search negative
- 7\. Keep narratives and DNA as separate tests
- Outputs

## What goes wrong

An unaided assistant tends to make these mistakes:

- It assumes every Black ancestor before 1870 was enslaved.
- It treats the freedperson's surname as the name of the last enslaver.
- It searches under the ancestor's own name, or in land indexes, or stops at an indexed will.
- It merges same-name inventory entries into one person.
- It reads list adjacency as proven kinship.
- It cites a WPA narrative from the same county as evidence about the ancestor.
- It calls a single register with no hit a negative search.

Each section below blocks one of these mistakes.

## 1. Test free versus enslaved status first

Use the 1870 federal population schedule to anchor a named household after emancipation. When earlier freedom is plausible, search the 1790–1840 federal schedules for the free Black household head. Use other members’ tallies to guide the household search and look for records that name them [S114], [S133].

- **Check before assuming.** Before moving to enslaver-side records, look for the household as free people of color in the 1850 and 1860 population schedules, which name free people of color. The slave schedules, by contrast, list enslaved people mostly by age, sex and color under the slaveholder's name. If the free-household search fails, move to enslaver-side records [S17], [S10]. A free household found in 1850 or 1860 shows freedom at that census date only. Record it with that date, and if the family could have been enslaved earlier, still search for the will, deed, purchase or manumission that freed them [S2]. Make a status table with three values (free, enslaved, unknown), each with its evidence and date. A failed name search sets the status to "unknown", not "enslaved".
- **Date the status evidence.** Compare the date the will was written with the date emancipation took effect locally. A Texas will bequeathing Mariah and her son Bob in April 1864 reached probate in September 1865, after emancipation, without specifying their status at probate [S26]. Enter the bequest at the writing date.
- **Free people of color in court records.** Search available court minutes and registration books for the phrase “free man of color” and related terms. The 1863 court terms for Richmond County, Georgia, are a lead for registrations [S2]. Transcribe abbreviations such as FPC, FMC and FWC literally [S5].
- **Pennsylvania.** Living in Pennsylvania after the 1780 Gradual Abolition Act does not mean a person was free. The act ended slavery gradually, not at once [S21], [S23]:
  - People already enslaved when the act passed stayed enslaved for life, provided their enslavers registered them by 1 November 1780. Unregistered people were freed. Look for the 1780 slave register in the county.
  - Children born afterward to enslaved mothers were held as servants until age 28 (not for a 28-year term counted from some later date).
  - Registering each such child's birth comes from the amending act of 29 March 1788, not the 1780 act. The holder had to deliver the child's name, sex and age as best known, in writing, to the county clerk of the peace within six months of birth. Search county birth returns from 1788 onward. In Chester County these are the "Negro Servant Returns", 1788–1821.
  - Because of the age-28 term, people enslaved for life and term servants can turn up in the same households for decades after 1780.

- **New Jersey "apprentices for life".** On the 1860 New Jersey census, read this term as a person still held under the state's 1846 act, not as a free trade apprentice [S49], [S50]. Those still held were freed by the Thirteenth Amendment in 1865, but a master or mistress could discharge an apprentice earlier by written certificate, so do not assume that someone listed in 1860 stayed in bondage until 1865 [S50]. The official 1860 total was 18, yet a page-by-page study found 64 names connected to slavery in the regular population schedules [S51]. Search the population pages and inspect each entry’s own status wording.

- **Do not infer freedom from a Northern residence.** The 1840 U.S. census still reported enslaved residents in New Hampshire (1), Rhode Island (5), Connecticut (17, not counting 37 Amistad captives), New York (4) and New Jersey (674), so living in one of these states around 1840 does not settle status [S52]. Nor does Vermont's 1777 clause show that a person there was free: abolition there was a process, not a single event, and law and practice differed, so look for a record of that person's status [S49], [S53], [S54].

- **Local registrations in gradual-abolition states.** Search for local records naming enslaved people and children bound to service: The Legal Genealogist reports such records in most Northern states that adopted gradual emancipation [S49]. The Pennsylvania registers described below went to the county Clerk of the Peace, or in Philadelphia to the clerk of the court of record [S55]. Elsewhere, search at the level each state used: the county clerk under New Jersey's 1804 act [S56], the city or town clerk under New York's 1799 act [S57], and the town clerk in Connecticut, so in New York and Connecticut look in town rather than county records [S58].

  Search these Pennsylvania sources:
  - the 1780 county slave registers and the post-1788 birth returns described above;
  - the septennial census returns (Pennsylvania State Archives RG-7, 1779–1863), which include enslaved people in a household [S23]. Only about 11% of the returns survive, and many enumerators listed only people enslaved for life, not the term servants born after 1780. A blank entry therefore does not rule out a term servant;
  - the Pennsylvania Abolition Society's "Manumissions and indentures, ca. 1780–1840", held at the Historical Society of Pennsylvania and available as a seven-reel microfilm set. The series is arranged by name of master or slaveholder, so search under the master's name. It also includes records from several other eastern states, not only Pennsylvania [S22], [S24];
  - county manumission records. The presenter points to an index found by searching "manumissions" at chesco.org and credits it to the Chester County Historical Society [S22], [S24]. chesco.org is actually the site of Chester County Archives and Records Services, the county government's archive. The Historical Society is a separate private organization. The county archive lists slave manumissions among its holdings and posts online indexes to the 1780 Slave Register and the Negro Servant Returns. Confirm which index you are using, and cite the county archive as its custodian.
- **Other gradual-abolition states.** In other Northern states that abolished slavery gradually, a person born before the act's cutoff date was not freed by the act. Connecticut's 1784 act, for example, covered only people born after 1 March 1784 and did not free their parents [S27].
  - For a person born on or before the cutoff, look for separate evidence of manumission and check the later 1848 abolition act [S27].
  - Check an estimated census age against the town birth record. The Woodstock entry placed Gin’s birth ten months before the cutoff, and an 1845 will described her as having passed to the heirs [S27].
  - Do not assume that "servant" in these states' wills means hired help: a "servant" left to the testator's heirs can be a person held as property [S27]. A support duty split among heirs is not proof on its own, since Connecticut also made former owners' heirs liable for supporting people they had freed. Compare the birth date, the census status columns, the terms of the applicable act and any later evidence of freedom.

  "Held for life" means only that the state's first act did not free the person; a later act could. New York's 1799 act did not free people born before 4 July 1799, and legislation enacted in 1817 freed the remaining enslaved people in 1827 [S57]. Before ruling on a person's status at a date after the first act, look for a later act in that state.

- **A free woman heading an 1850 or 1860 household.** When a free woman of color heads a household with a growing number of children and no husband listed, keep an enslaved husband as one hypothesis. The FamilyTreeDNA guide reports that marriages between free and enslaved people, not uncommon in the Upper South, could not be formalized, and that the free-born children of an enslaved father carried their free mother's maiden name [S59]. Enslaved people could not legally marry [S64], and a child's status followed the mother's: Virginia's 1662 act held children "bond or free only according to the condition of the mother" [S63]. Search the children under the mother's surname as well as under any surname a father used. Widowhood, separation and an unmarried mother fit the same household, so keep the enslaved-husband reading open until a record names him. The same guide reports that such couples often registered in the 1866 cohabitation registers described in §2 [S59].

**Reading and writing in 1870.** According to the American Ancestors book-launch discussion, compare the literacy entry with the person’s emancipation date [S244†]. Read columns 16 and 17 separately. For a person aged ten or older, a mark records reported inability to read or write, respectively. Record a blank as no inability marked and allow for an omitted answer. The instructions excluded children under ten from both questions [S66], [S246]. Keep learning before emancipation possible, as Frederick Douglass’s account shows [S247]. Use separate dated evidence to narrow when each skill was learned.

**“Single” in the 1880 census.** Record the mark as the mother’s reported civil condition on 1 June 1880 [S235]. Keep a possible pre-emancipation union open when other evidence points to one [S234], [S236]. Require separate evidence to assign her pre-emancipation status. For a North Carolina union, use the county cohabitation records in §2 to test when it began. Before weighing a miss, check whether the couple was still living together as spouses on 10 March 1866. The act’s registration provision covered couples cohabiting on that date with one or both partners formerly enslaved [S236].

**Thomas County, Georgia.** Look for the Court of Ordinary records under the FamilySearch catalog title Judy G. Russell gives, *Free persons of color and indentures 1858-1895, Thomas County, Georgia* [S227 @2026-12-12]. For free-status evidence, start with the 1858–1862 register listed in Georgia’s state microfilm guide [S228 @2026-12-12]. Log the register by the years you read and record the apprenticeship indentures as a separate series [S229 @2026-12-12].

**Texas emancipation dates.** According to Judy Russell’s account, distinguish the federal proclamation from its announcement in Galveston [S196†]. Use 1 January 1863 for the Emancipation Proclamation, which covered Texas [S197]. Use 19 June 1865 for General Order No. 3 in Galveston [S198]. Use dated local records to determine the status of the person under study.

**Record a Fort Monroe designation at its date.** The National Park Service reports that Benjamin Butler refused to return three freedom seekers at Fort Monroe. Its account places use of the phrase “contraband of war” after the decision and says the decision did not mention emancipation [S305]. For the person under study, record who applied the designation and when. Use separately dated evidence to determine the person’s legal status or emancipation date.

**Emancipation directed by a will.** According to Genealogy Just Ask, record the clause as the testator’s intention [S211†]. For each person named, follow the executor’s actions in estate accounts and court petitions, orders and later proceedings. Use the record that establishes the outcome to date any change in status. In *Bennehan’s Executor v. Norwood*, the account from the available excerpt describes a grant of freedom to the mother and a refusal for her two children under the same will [S212].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before submitting the historical name of the person for whom freedom was sought to the New Orleans City Archives’ digitized Parish Court emancipation-petition search, verify access and confirm the search returns matches from the 1813–1843 petition series. Clear all identifying data for that destination before submission. Also obtain permission from each living person whose identifying data would be sent. Keep the query local if the destination, exact result scope, access or permissions cannot be verified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

For a possible Orleans Parish emancipation, search the New Orleans City Archives’ digitized collection of Parish Court emancipation petitions (1813–1843) by the name of the person for whom freedom was sought. If a later record shows a family was free and the mother may have been enslaved, start with her name. Use a match to locate the petition. Record the petition, any Police Jury determination and any evidence that emancipation took effect as separate events. Leave each person’s outcome open until a proceeding or instrument establishes it. [S309 @2026-12-22]

If a family biography says an enslaver freed everyone, compare that claim with accounts of the individuals it concerns. Attribute disagreements to their sources and keep the outcome open for each person until dated evidence establishes how and when they became free. The source description is based on the available excerpt. [S310] [S172]

**Manumission in deed and order books.** For a possible antebellum manumission in Virginia, check the locality’s deed books and court orders, following the advice reported in the transcript excerpt [S289†]. Browse the estimated years if there is no index. In the deed and its court record, distinguish the date freedom was to begin from the date the clerk recorded or certified the instrument [S290], [S292].

**Virginia free-status registrations.** According to the speaker, look for people born free as well as people freed from slavery [S289†]. Check the locality’s bound register and any loose certificate. Copy the name, stated age, physical description and basis of freedom, with any parents, former enslaver or instrument the clerk names [S290]. Follow a cited deed or will to the instrument it identifies.

**When the free register is missing.** Follow the advice reported in the transcript excerpt to look beyond separately titled registers [S289†]. In Virginia, browse court minute and order books for registrations embedded among other proceedings [S291], [S292]. Use the deed books for a manumission instrument when the evidence points to one [S292].

**Free papers carried to Ohio.** Following the comparison reported in the transcript excerpt, check the Virginia origin locality’s registration and the Ohio destination county’s common pleas court register [S289†], [S293]. In the Ohio entry, look for the issuing court and date of the Virginia proof. Compare names and descriptions across both entries. Keep the date of the earlier proof separate from the date it was recorded in Ohio [S294].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The surname of the historical person goes to FamilySearch with the census, birth and race filters. Keep living people’s details out of the query.

**Filtered 1900 census.** Diana Elder suggests searching the filtered 1900 census by surname when an 1880 search misses the family [S199 @2026-12-11]. Use the filtered search linked from FamilySearch’s announcement for Black Americans recorded as born through 1865 [S200 @2026-12-11], [S201 @2026-12-11]. Treat a hit as a lead to a named person and check earlier status separately. Open the full census image and recover the other household members, including children born after the cutoff. If the filtered search fails, search FamilySearch collection 1325221 without the birth cutoff [S202 @2026-12-11].

According to the Just Genealogy livestream excerpt, Dorothy Provine’s register abstracts are a starting point for free-status research in Alexandria County and Washington, DC [S99†]. Search the Alexandria County volume for 1797–1861 and the District of Columbia volumes for 1821–1861. When logging a miss for the District, account for the gap between the volume ending in 1846 and the one beginning in 1855 [S100], [S101].

For Boston, look in the Overseers of the Poor’s almshouse records for entries that describe a person as enslaved or formerly enslaved. Record the status the entry states and leave it open when the entry gives only an admission [S94], [S96].

Search period vocabulary as well as modern subject terms. In North Carolina material, the UNC Greensboro exhibit identifies terms such as absconding, truancy, eloping and running away. Combine the terms actually used by the local records with place and date; do not expect a contemporary heading to use a modern research label. [S73], [S74]

According to Just Genealogy, Paul Heinegg’s *Free African Americans of North Carolina, Virginia, and South Carolina, From the Colonial Period to About 1820*, sixth edition, is a starting point for early free families [S123†]. Use the full-name index in each volume and follow the family entry to the tax, court, church or other record it cites. Check what that record establishes about status and kinship [S130].

According to Just Genealogy, Paul Heinegg’s *Free African Americans of Maryland and Delaware from the Colonial Period to 1810*, second edition, is a starting point for families in those states [S134†]. Follow its family sketches to the cited court and census records when testing a family link [S135].

According to Just Genealogy, Heinegg’s *List of Free African Americans in the American Revolution* also covers earlier military service [S134†]. Search the list for people in Virginia, North Carolina, South Carolina, Maryland and Delaware. Use the service entry to locate the cited record and the companion family history for the fuller account [S136].

According to Lindsay Fulton, the 10 Million Names census map can help compare the distribution of free and enslaved populations [S115† @2026-11-21], [S121 @2026-11-21]. Use it to compare candidate localities. Determine individual status from records about the person.

**Date residence and freedom separately.** According to Genealogy Just Ask, compare the evidence for the move with the evidence for the person’s status [S251†]. When a Black person born in North Carolina appears later in Indiana or Ohio, bracket the move with dated residences. Keep migration by a person born free, migration after manumission or emancipation, and escape from enslavement open until records distinguish them [S255]. Leave the circumstances of the move open when the evidence establishes only birthplace and later residence.

**Keep the wartime years in a possible escape search.** The National Park Service’s definition of the Underground Railroad includes escape through the end of the Civil War [S306]. If the person’s dated residence and status evidence still allows a wartime departure, include the relevant wartime years. Leave the date and circumstances open until a record ties the departure to the person.

**A child’s birthplace before emancipation.** Use the child’s own reported birthplace and age in the 1880 census to estimate a birth window [S295]. According to the speaker, the birth can place the mother in the state if the birth details and maternity hold up [S289†]. Seek separate evidence for the father’s presence. If the birth window precedes local emancipation, keep movement while enslaved and movement after an earlier grant of freedom open. Test the timing with dated records [S232].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The deceased subject’s or associate’s historical surname and any county filter go to the Allen County Public Library Genealogy Center’s settlements database. Keep living people’s details out of the query.

**Choose Indiana communities to investigate.** According to Genealogy Just Ask, prioritize settlements with documented ties to North Carolina or nearby Quaker communities [S251† @2026-12-12]. Use the Indiana Historical Society’s county profiles to identify those places [S253 @2026-12-12]. Search Indiana’s African American Settlements by a documented historical surname and use the listed townships and counties to choose census and local record series [S252 @2026-12-12]. Keep settlement associations as locality leads until records place the person there.

**Compare the communities at both ends of a possible move.** According to Genealogy Just Ask, put the last documented North Carolina community beside the first documented Indiana or Ohio census community of each candidate [S251†]. Compare dates, reported birthplaces, names of neighbors and witnesses, and churches or meetings. From the Midwest end, trace North Carolina-born neighbors, households with surnames found at the origin, known Quaker neighbors, and later marriage or deed witnesses back one and two censuses where possible. Look for an independently documented connection to the specific North Carolina community or its associates, as in the Randolph County study’s comparisons across censuses and meeting records [S254]. Treat a shared surname or birth state as a lead to check.

## 2. Look for a document that names the enslaver

Look for a record that names the enslaver before you guess one from a surname.

**Latter-day Saint pioneer biographies.** According to Genealogy Just Ask, use the National Park Service’s Mormon Pioneer National Historic Trail profiles and the University of Utah’s *Century of Black Mormons* to identify households and records to investigate [S170† @2026-12-11], [S171† @2026-12-11]. Extract reported birthplaces, transfers, baptism dates and places, officiants and any stated status at baptism [S173 @2026-12-11], [S174 @2026-12-11], [S175 @2026-12-11], [S176 @2026-12-11]. If profiles disagree about a gift or an inheritance, check for the deed of gift and the probate distribution before dating the transfer. When a pioneer company entry leads to several enslaving households, carry those associated names back to their church records, diaries, probate files and correspondence.

For households linked by a pioneer company, compare their documented Mississippi localities and dates before choosing congregation records. Look for a dated baptism, membership entry or account of worship that names the person. Keep earlier attendance and membership open when the evidence establishes only shared travel or the household’s affiliation. The source description is based on the available excerpt. [S310] [S311]

- **Find out how freedom came.** Possible routes include [S9]:
  - USCT service, with pension files claimed by widows, children or even parents;
  - self-emancipation;
  - flight to a contraband camp. Camp histories turn up in local history sources; a census will not show them;
  - wartime employment.
- **USCT testimony and questionnaires.** Look for questions naming former enslavers, including who held the soldier at enlistment. Record the answer, speaker, document type when known and file locator. The surviving question in one demonstration did not identify the form [S14]. Keep same-surname enslavers separate until another record identifies the person.
- **Later records of the children.** Look for family biographical forms in a child’s World War I Gold Star file. Extract any named former enslaver, occupation, county of enslavement and postwar destination [S28]. Attribute the account to its informant and test those leads in earlier records.
- **A woman's maiden name.** Identify the men in her life first: husband, father and brothers. Then search the Civil War pension file of any of them who served, or of another member of her community, and the Freedmen's Bureau marriage records [S29]. These can give her maiden name.
- **Freedmen's Bureau field-office records.** The Bureau operated from 1865 to 1872, and its records are in National Archives Record Group 105 [S1]. Field-office records include rations and labor contracts [S17]. Check who signed the contract and copy any stated relationship: a mother’s signed identification of her children can distinguish them from other people in the same 1870 household [S11]. Search the field office covering the person's home, and also the office in the nearest larger town, because people sometimes travelled there to file [S20].
- **Locate the Bureau series.** The field-office publications are M1900–M1913, one for each state or district, with Florida in M1869 [S43], [S104], [S105]. The Washington headquarters marriage records for 1861–1869 are M1875 [S103]. Use the collection for the relevant office [S44]. Check which pages the Smithsonian project transcribed before relying on its text search [S46].

  FamilySearch offers Alabama’s M1900 field-office images for browsing [S45 @2026-11-19].

**Cross-office name search.** Start with FamilySearch collection 2721171, *Records of Freedmen*, as suggested in the Family Tree Magazine show notes [S168 @2026-12-11]. Check the collection description for the office, series and roll. It covers selected census lists, arrival and departure registers, and transportation records [S169 @2026-12-11]. Log a miss against the indexed records only and search the relevant field-office collection for other series.

**A possible move before a 1870 census miss.** According to the speaker, check Freedmen’s Bureau records at both ends of a suspected move [S289†]. Browse the offices covering the plausible origin and destination for the years their records overlap the move [S43]. Use each record to date the person’s presence where it places them. Leave the reason for the census miss open. The 1870 instructions directed marshals to count temporarily absent household members at their usual home [S66].

**Browse Bureau correspondence by office and date.** According to Shelley Viola Murphy, follow a name search with a browse of the letters for other people in the community [S106†]. Use the office’s roll list to define the series and dates, then log the image range you read. Check the registers of letters received for correspondents, places of origin and entry numbers that lead to the letters [S107].

For a Hampton, Virginia, lead, follow the Hampton cross-reference in M1913 to Fort Monroe. Choose rolls whose descriptions cover the period under study and log the images you read. Date the person’s presence from an entry that places them there. Keep camp residence open until a record identifies it. [S109]

**Relatives separated by sale.** Start with the “Letters Sent” at the office where the applicant sought help, and check transportation requests and endorsements as well. Extract the requester’s account of kinship, the relatives’ names and the reported destination. Use the destination to find the receiving office’s correspondence or a reply, and log the request separately from any evidence of reunion [S107], [S108].

**Descendants of separated siblings.** Start with the siblings named in the Bureau request, following the approach reported in the Family Tree Magazine podcast excerpt [S279†]. Use each sibling’s reported locality and any children named for that sibling to identify candidate households in post-emancipation records [S280]. Even if the Bureau correspondence yields no reply, trace each supported line forward and document each parent–child link [S281]. Follow the [Living people rule](../SKILL.md#living-people) and use only the user’s supplied materials for anyone who may be living.

**Complaints and hearings.** For disputes over pay or reports of violence, check the office’s complaint register, letters received and proceedings or docket of the Freedmen’s Court, where they survive. Record the parties, locations and allegations from the complaint, then look for a separate disposition. Check the roll description for dockets filed within another series. The Charlottesville register of complaints, M1913 roll 67, also contains a court docket [S107], [S109].

**Jewish people in Freedmen’s Bureau records.** Include the Bureau when tracing a Jewish person in the Reconstruction-era South, according to Shari Rabin [S299†]. Browse correspondence and reports of violence for the person’s locality and dates [S302]. If correspondence gives the date an investigation report was forwarded, use it to look for the report in the Commissioner’s letters received [S302], [S303]. Record the person’s role as stated. A mention in an investigation leaves receipt of aid and prewar status open [S303], [S304].

**Ration applications and registers.** Read both the application and the issue register. Record the applicant, any named household members and their ages, and the place or landowner if given [S107]. Include white relief recipients in an office search when the series covers them. At Selma, Alabama, check both recipient categories in the ration register for freedpeople and destitute white people, M1900 roll 31, volume 182 [S104]. Keep the register’s labels as recorded and test each person’s earlier status separately.

**Bureau education records.** According to Lisa Louise Cooke, the Bureau series worth checking include school reports [S137†]. When researching schooling in Georgia, browse M799 by month and county for Bureau officers’ reports and by month for teachers’ reports. Record the school and locality. Treat pupil totals as evidence about the school, and look for a record naming the ancestor before assigning attendance [S138].

**Military claims for U.S. Colored Troops.** In RG 105, look for bounty, back pay or pension claims and claimant registers. Copy the company, regiment, claimant and any stated relationship, then compare with the compiled service record in RG 94 and the pension file. If the claim continued after the Bureau closed, check the Freedmen’s Branch field-office records, M2029, 1872–1878 [S107], [S110].

- **Cover the Bureau before calling a search negative.** The home town may have had no field office, and one agent could cover several counties. Find the offices near the home on a map, or on the Mapping the Freedmen's Bureau site, and search each one whose district may have included the home [S30]. Field offices are not the whole Bureau: also search the Headquarters, state Assistant Commissioner and state Superintendent of Education records [S30]. Transcription coverage differs by office. Where a series is not transcribed, browse its images, including the agent's "Letters Sent" [S30]. Record each office and series in the coverage log.
- **Cite the Bureau item.** Record the collection, office, series, NARA publication and roll, page and letter number, together with the range searched. If a finding aid omits roll numbers, match the item’s title and position to NARA’s descriptive pamphlet. The Smithsonian’s Tennessee finding aid preserved the NARA sequence while omitting its roll numbers [S30].
- **Freedman's Bank registers.** The Freedman's Savings and Trust Company opened about 37 branches in 17 states and the District of Columbia. The surviving signature registers of only 29 branches, 1865–1874, are NARA M816 [S39], 27 rolls in Record Group 101 [S47]. What each branch asked varied, but entries can name parents, brothers and sisters, spouse and children, and sometimes a former owner [S39]. The NARA indexes (M817) lack many account numbers, sometimes give numbers that differ from the registers, and leave out some depositors who appear in the registers, so read the register images themselves [S39]. A miss counts only for a surviving branch near the person, within its years. Record which branches you read.

  FamilySearch provides a name index and images of the surviving branch registers [S48 @2026-11-19].

  **Trace an unnamed bank entry.** According to Just Genealogy, use the account number on an unnamed financial entry to look for a record that names the account holder [S161†]. For Freedman's Bank, use the branch city and account number to select a roll from the M816 signature-register roll list. Browse that branch by account-opening date, when known, and account number [S162]. Treat an M817 deposit-ledger index number as a lead. Check the number on the register image and compare the depositor’s residence or relatives with known details. If the number is missing or differs, browse the branch rolls for candidate depositors [S39]. Log the numbers as written and cite both entries. Leave the amount unassigned if the link remains unresolved.

**Residence and occupation in bank registers.** Renate Yarborough Sanders suggests reading the depositor’s residence and occupation alongside the relatives and any former enslaver named [S18]. Copy the residence and occupation from the M816 signature entry. Use those details to distinguish same-name depositors before carrying the family or enslaver lead forward [S272].

- **Information Wanted ads.** Search Last Seen: Finding Family After Slavery (informationwanted.org). It collects newspaper ads, mostly 1865–1922, placed by formerly enslaved people looking for relatives separated by sale [S40]. Search the places and both the relatives’ and former enslavers’ names. Record each ad as the advertiser's own account, with the newspaper and issue date.

  Last Seen’s advanced search provides keyword and location searches. Enter an enslaver’s name as a keyword because the form has no dedicated enslaver field [S41 @2026-11-19].

  **Privacy gate:** <!-- privacy-gate: third-party-tool --> Historical names and place terms go to the Historic New Orleans Collection’s Lost Friends search. Keep living people’s details out of the query.

  **Lost Friends ads.** Trace the reunion ads discussed by Family Locket, as reported in the publisher’s transcript [S223† @2026-12-11], [S224 @2026-12-11], to the Historic New Orleans Collection’s *Lost Friends* database [S225 @2026-12-11]. Search by historical name or place even if Last Seen yields no hit [S225 @2026-12-11]. Limit a miss to the database’s selection of *Southwestern Christian Advocate* ads from November 1879 through December 1900 [S226 @2026-12-11].

- **Enslaved.org.** It links person-level data from many contributed datasets and projects [S42]. Follow each hit to its contributing dataset and that dataset's original source, and cite those, not the hub.
- **Postwar labor contracts.** Record the employer and other workers in labor or sharecropping agreements. If the employer shares a freedperson’s surname, trace that employer’s land and family records in the county [S31]. The employment relationship gives a candidate to investigate. Seek an earlier record identifying an enslaving relationship.
- **Apprenticeship records.** Inspect county court minutes and bonds in the years after a child first appears in another household. A Tennessee bond dated 2 March 1874 named the mother and her current husband for a child living with the future master in 1870 [S32]. Record the census observation and legal placement separately, with the boy’s age and the wording of the bond.
- **Southern Claims Commission files.** Search by county, not by surname. Read the testimony in allowed claims and also in disallowed and barred claims (NARA M1407). Look for digitized copies in the Ancestry and Fold3 catalogues. Formerly enslaved witnesses in someone else's claim may name their owner [S20].
- **Fugitive Slave Act cases (post-1850).** The 1850 act used federal commissioners and U.S. marshals to return fugitives, so it created federal paperwork: a petition, an ownership affidavit and witness testimony. Search under the claimant slaveholder's name [S8].

**Federal civilian correspondence.** According to Genealogy Just Ask, use the National Archives’ *Civilian Records relating to Slavery* to choose a civilian record group when tracing an enslavement or escape lead [S251† @2026-12-12]. For a case that drew federal correspondence, check the state entries under RG 60, *Registers of Letters Received, 1809–1863*. Carry the letter number, date and sender to *Letters Received, 1809–1870* for the correspondence itself [S133 @2026-12-12].

**Antebellum Indiana court and status records.** According to Genealogy Just Ask, use the Indiana Archives and Records Administration’s *Antebellum Black History Records* to find entries on enslavement, indenture and freedom [S251† @2026-12-12]. Use its county and state court case references to look for allegations of escape or attempts to remove a person from Indiana. For evidence of legal status, check the county registrations or indenture cases identified in the guide. Record what the parties alleged separately from what the court decided [S256 @2026-12-12].

**Ohio freedom-seeker records.** According to Genealogy Just Ask, start with the Ohio county and town before looking for manuscripts in the Ohio History Connection’s archives catalogue [S251† @2026-12-12], [S257 @2026-12-12]. Use the Wilbur H. Siebert collection’s state and county arrangement to find Underground Railroad correspondence and notes [S258 @2026-12-12]. Identify the writer and distinguish later recollections from firsthand accounts. When a case reached local authorities, also look for the prosecutor’s correspondence and any indictment alongside the federal proceedings [S259 @2026-12-12].

Read the Bureau labor contract for wording that explicitly identifies a former enslaver, such as “former slave of,” and copy the statement with its locator. Keep a named employer as a candidate while the prior relationship is unverified. Clause 12 of Penick’s 1865 contract allowed replacement hires under the same terms, so being covered by the agreement establishes the employment link alone [S112].

**A farmhand in 1870.** According to Diana Elder’s discussion, a farmhand entry gives a lead to farm work and leaves the worksite open [S230†], [S231]. Preserve the census distinction between farmers and farm laborers [S66]. Keep continued work on a former plantation and cultivation of a family plot open [S112], [S233]. Use a dated contract or testimony to place the person on a specific farm.

- **Cohabitation registers of 1866.** Search the registers made when Virginia and North Carolina legalized the unions of formerly enslaved couples in 1866 [S64], [S65]. Virginia's registers of colored persons cohabiting together as husband and wife on 27 February 1866 usually name former enslavers, residences and birthplaces, and a separate register lists children whose parents had ceased to cohabit [S64]. North Carolina's cohabitation bonds, filed with the county register of deeds under the March 1866 act, typically give the man's and the woman's names and ages and how long they had been married; some counties add the enslaver or the number of children [S65]. The FamilyTreeDNA guide uses these records to find a wife's maiden surname, and treats couples who registered on the same day as possibly related or enslaved in the same household [S60]. A RootsTech 2025 session description also pairs them with probate, Freedmen's Bureau records and DNA for the years before 1870 [S61].

**Status stated in a cohabitation entry.** Renate Yarborough Sanders points to wording that describes the spouses’ former status [S18]. Copy the words and record exactly whom they describe. When the entry explicitly calls the couple lately enslaved and now emancipated, use it as evidence of prior enslavement for the people it identifies. An entry that records only the union leaves individual status open [S270].

**North Carolina county holdings.** Renate Yarborough Sanders suggests checking the State Archives as well as local records for a county’s cohabitation entries [S18 @2026-12-12]. Use the State Archives of North Carolina’s county box lists to identify transferred cohabitation records. Look for the cohabitation series under the county’s marriage records before logging a miss [S271 @2026-12-12].

**Bureau marriage records.** Record the date of ceremony or registration and the earlier start or stated duration of cohabitation in separate fields. Read the whole certificate or register entry, including remarks, for children of the current union and any previous unions of either spouse. Copy any details stated about former spouses, why a union ended and which children survived. Assign children or child counts to a union only where the entry identifies it [S103], [S107], [S113].

In Virginia cohabitation registers with separate last-owner columns, copy the name and locality for each spouse independently. If the federal marriage entry gives only the couple, check the locality’s cohabitation register as well as the Bureau field-office series. Search Goochland’s 1866 Register of Marriages in M1913, roll 89, volume 236, under the initial of the husband’s surname [S109], [S111].

**Enslaver names in federal mortality schedules.** According to the speaker’s account, an enslaver’s name appeared beside a decedent’s given name [S289†]. Read the full entry in the 1850 or 1860 schedule and copy any wording identifying an enslaver separately from the decedent’s name [S296], [S297]. When the entry names only an enslaver, leave the decedent unnamed [S296]. Use a name explicitly identified as the enslaver to start the property-record search. Read the recorded status from its own column [S91].

- **Virginia death registers, 1853–1865.** Read the county or city register’s date, place and enslaver columns for a death before emancipation [S68]. Where the place describes a plantation, trace the named enslaver in tax and land records to locate it [S62]. Check which years survive. Even a surviving register can omit a death, so a missing entry cannot establish that the person was still alive [S62].

  The Library of Virginia reports no statewide index to the 1853–1896 death registers, only indexes that some county clerks made, so look for a county index or read the register [S68 @2026-11-12].

**Virginia births under slavery, 1853–1865.** According to Just Genealogy, search the lettered volumes of the *Virginia Slave Births Index* by the informant’s surname and given name [S147†]. Copy the infant’s and mother’s names, date and place of birth, and the named informant [S148]. Keep the informant’s role open until you read the register’s relationship field. An overseer, employer or enslaver can appear in the index’s informant position [S150].

According to Just Genealogy, use volume 6, the *Geographic Supplement*, to find an informant surname under a county or city [S147†]. The surname or corporate name occurs once per locality regardless of how many births it leads to [S149]. Keep similarly named cities and counties separate [S148]. Use the lettered volume for the informant’s full name and birth date. When it gives two localities, start with the first named locality’s register for that year [S149].

According to Just Genealogy, use the published entry to locate the underlying birth register [S147† @2026-11-22]. To check the intermediate WPA transcription, use Library of Virginia birth-index reel 1A or Alexandria Library’s *Birth Index of Slaves, 1853–1866 (VA)*, reel 00079 [S151 @2026-11-22], [S152 @2026-11-22]. Keep the local birth register, the WPA index and Alexandria’s published transcription distinct in the log [S148 @2026-11-22]. Take the year and locality to the Library of Virginia’s microfilm guide for the register itself [S150 @2026-11-22].

According to Just Genealogy, researchers should account for counties that became part of West Virginia when using the Virginia index [S147† @2026-11-22]. After a miss, search the county registers directly. For 1853–1862, check the Library of Virginia’s county-specific holdings. Check the West Virginia Archives and History guide for that county’s separate birth records as well [S153 @2026-11-22], [S154 @2026-11-22].

Read the expense clauses in a sharecropping agreement alongside the promised fraction. Record which costs come out before division when the agreement specifies deductions, and leave the actual payout open until an accounting or receipt shows it [S89], [S92]. Check what labor the agreement assigns to each household member, including domestic work, even when only one person is named as the farmer [S89], [S92], [S93].

- **Crop liens and chattel mortgages.** After 1865, search the county's recorded crop liens, chattel mortgages and trust deeds for a freedman who farmed as a sharecropper or tenant. A lien can place him on a named landlord's farm in a given year [S71]. In Tennessee, look in books titled Deeds of Trust or Trust Deeds; elsewhere the books are often titled Crop Liens [S71]. The FamilyTreeDNA guide reports that farmers who signed one lien together shared the risk and were typically a parent and an adult son or son-in-law, or siblings and brothers-in-law [S59]. Record a co-signer as a candidate relative until a record states the relationship.

  The same guide reports that most of FamilySearch's crop liens and chattel mortgages are not indexed but can be reached through Full Text Search [S59 @2026-11-12].

Search American Ancestors’ 10 Million Names databases for people enslaved in what became the United States. Include the collections about free and freed people and their communities when tracing a person across emancipation [S94 @2026-11-18], [S95 @2026-11-18].

According to Lindsay Fulton, the flagship pages are a way to identify relevant collections and check whether they can be searched [S115† @2026-11-21]. Open 10 Million Names’ Five Flagships page, choose the theme that fits the question and check its Completed and Upcoming database lists before logging search coverage [S116 @2026-11-21], [S117 @2026-11-21], [S118 @2026-11-21]. For freedom suits, Underground Railroad testimony and mariners, start with Journeys to Liberation. For New Bedford, check the coastal-town biographical entries and the offshore whaling crew and voyage lists [S117 @2026-11-21].

Use the project search for broad coverage and open the individual database when the ancestor’s historical place points to a specific collection [S119 @2026-11-21]. According to Lindsay Fulton, a given-name search is useful for records of enslavement [S115† @2026-11-21]. When the form permits it, leave the surname blank and narrow by the known historical place.

**Plantation and estate volumes.** According to the American Ancestors book-launch discussion, 10 Million Names includes plantation records [S244† @2026-12-12]. When a plantation or estate is known, open the *Making America* flagship and follow its *North America: Records of Enslaved People from Plantations and Estates* listing [S97 @2026-12-12]. For Cedar Grove Plantation in Huntersville, Mecklenburg County, look for the *North Carolina: Cedar Grove* volume [S245 @2026-12-12]. The volume also draws on postwar sources, including the 1870 census [S245 @2026-12-12]. Check the date and source of each entry before using it to place someone at the plantation during enslavement.

For a promising 10 Million Names hit, check the collection description for a named contributor. Use the contributor’s own site for the historical context and related records. For example, the project credits the Newport Historical Society for its Newport database, and the society describes the primary sources it used [S94 @2026-11-18], [S97 @2026-11-18], [S98 @2026-11-18].

**Search Enslaved.org by place and project.** According to Shamele Jordon, search by place as well as by historical name [S139† @2026-11-22]. In Advanced Search, use Place Name for the state and run separate county searches. Run Person Name separately from the place query when either field may be missing, because combined fields require a match on each [S140 @2026-11-22]. Browse People and use the Projects filter to narrow results to a contributing dataset [S141 @2026-11-22].

According to Shamele Jordon’s 2023 demonstration, a search for Florida returned people with that given name, so check in your own results that the linked place refers to the target locality and use the contributing project to narrow ambiguous hits [S139†].

According to Shamele Jordon, a name miss is a reason to browse the contributing projects and try known places [S139† @2026-11-22]. Use Enslaved.org’s Data page to find projects by title, keyword and date [S142 @2026-11-22]. Read the project description or its *Journal of Slavery and Data Preservation* data article for localities, years and record types before logging what the search covered [S144 @2026-11-22].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The historical person’s sex, age range, ethnodescriptor, occupation or status goes to the Enslaved project’s Advanced Search. Keep living people’s details out of the query.

**Search without a name.** Diana Elder suggests narrowing results by known details [S199 @2026-12-11]. In Enslaved.org’s Advanced Search, try a supported Person field such as Sex, Age Range, Ethnodescriptor, Occupation or Person Status. Add fields one at a time because records must match every field supplied [S140 @2026-12-11].

**Enslaved.org’s 1900 census contribution.** Diana Elder points to the 1900 census dataset as another way to look for people born in the slavery era [S199 @2026-12-11]. Use the journal’s data article to locate the published file and check its coverage [S203 @2026-12-11]. Look for the historical surname in the file. Follow a matching row’s FamilySearch record link to reach the census and read the complete household [S201 @2026-12-11].

**Family Tree links in the 1900 dataset.** According to the Family Locket discussion, the project also points to Family Tree records [S230† @2026-12-12], [S231 @2026-12-12], [S200 @2026-12-12]. If a row in the published file includes a Family Tree Person ID, open that profile and follow its attached sources for earlier records [S201 @2026-12-12]. Verify the person’s identity in each record before using it to extend the line.

According to Shamele Jordon, Enslaved.org brings together leads from different kinds of documents [S139† @2026-11-22]. In People results, use the document-type filter to find bills of sale or probate records for a transfer, runaway advertisements for an escape, and freedom or emancipation certificates for a change in status. In emancipation documents, copy any relationships the record states before comparing family groups [S141 @2026-11-22].

According to Shamele Jordon, biographies can supply leads for free people as well as enslaved people [S139† @2026-11-22]. Filter People to **Biographies of the Enslaved Era** or browse **Stories** for the narratives based on the Hutchins Center’s biographical dictionaries. Follow each narrative’s bibliography for records that support the reported status or relationship [S141 @2026-11-22], [S143 @2026-11-22].

According to Shamele Jordon, Enslaved.org can help trace people sold by James Monroe from Virginia to Florida [S139† @2026-11-22]. For the 1828 sale from Highland to Joseph White’s Casa Bianca plantation, use the contributing dataset and its article, *Take Them in Families: The Enslaved People of Casa Bianca Plantation, Florida*, in volume 1, issue 2 of the *Journal of Slavery and Data Preservation* [S145 @2026-11-22], [S146 @2026-11-22].

For someone who escaped enslavement, search contemporary newspaper reward advertisements placed by enslavers, including issues from before 1850. Use terms such as “ran away” and “reward” with the person’s name or the place [S87], [S88].

A flight advertisement records an enslaver seeking someone; it does not establish where that person went. Include southern towns, wilderness refuges and Native communities among routes to test rather than assuming every escape went north. Surviving reports often reflect discovery or suppression, so an undiscovered refuge can leave little official documentation; preserve the destination as unknown unless evidence identifies it. [S75], [S76], [S77]

**Reconstruct a possible escape route from its starting point.** Start with the documented place of enslavement in the period of the possible escape. Treat that location as a candidate departure point until a record puts the person there at departure. Leave the starting point open if the person’s location in that period is uncertain. The National Park Service describes escape routes following waterways, coastal routes, ferries, roads and trails, with ports and boundaries shaping some choices [S306]. For each proposed leg, check period maps and local records for usable crossings or routes at the relevant date. Keep any station and means of travel as possibilities until a record connects the person to that leg.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Historical names of the person under study and candidate enslavers go to Ancestry’s Articles of Enslavement search. Keep living people’s details out of the query.

**Articles of Enslavement.** According to Judy Russell, Ancestry’s collection offers newspaper leads on forced movement and efforts to seek freedom [S237† @2026-12-12]. Search the free collection under the historical person’s name and any candidate enslaver’s name [S238 @2026-12-12]. Use sale and flight notices to recover stated kinship and place leads. Follow the notice’s reported roles before assigning a named person as an enslaver [S238 @2026-12-12].

**Newspaper jail notices.** For a jail notice like the one reported by Judy Russell [S237†], use the stated date and jail location for the reported confinement [S241]. Record the newspaper issue date separately in the locator. Leave continued custody open unless another record shows it.

**Letters under a later name.** According to Genealogy Just Ask, look for correspondence written or received under the freedom seeker’s documented later name [S211†]. Record the names as signed or addressed and attribute any earlier name supplied by the catalogue to the cataloguer [S83]. Extract self-descriptions, correspondents, places and ties to people left behind. Use those details to look for records in the earlier locality that can test the identity or relationship [S216].

For Confederate forced labour, inspect the RG 109 Confederate Quartermaster and Corps of Engineer payrolls through the National Archives catalogue and its available indexes. Extract the labourer, enslaver, occupation, work period and payee as separate roles. NARA describes postwar arrangement and indexing, so do not label the entire series unindexed or mistake a later compilation date for the labour date. Some payrolls include free Black or white employees; determine each person’s status from the entry rather than the series title. [S78], [S79]

## 3. Generate and eliminate candidate enslavers

- **Collect candidates.** Draw them from the 1870 household (older generations living there), neighbors, shared given names between Black and white families, slave schedules and county slaveholder lists [S10], [S13]. Include the children’s middle names when generating surname leads, then test each candidate in ownership records [S18].
- **Locate the voter before selecting counties.** Check the 1867 registration or oath book when one survives. Washington McGriff’s recorded birthplace and later tax records pointed to Thomas County, but his 1867 voter oath was in Decatur County, Georgia, election district 8, no. 37, p. 318 [S33]. Include both counties in the candidate search.
- **Rank by schedule entries.** For a surname shared by several owners, compare each owner's 1850/1860 slave-schedule entries. Look for an enslaved person of the expected age and sex, and investigate the owners with a fit first [S18]. An owner with no fitting entry moves down the ranking but is not excluded: schedule ages may be estimates, so keep the mismatch unresolved unless independent evidence excludes that owner. Record the mismatch and its year in the candidate register.
- **Keep the surname as a set of hypotheses.** Possible explanations:
  - the last enslaver;
  - an earlier, first, favorite or longest enslaver [S25];
  - a parent's or grandparent's enslaver [S25];
  - a surname the person carried from owner to owner [S25];
  - no connection at all.

  Compare the surname with earlier holders as well as the last one. In a Liberty County example the adopted surname led back to an earlier enslaver [S12].

- **Do not read "Mulatto" as a sign of an enslaver father.** The 1870 and 1880 enumerator instructions call the word generic: it includes quadroons, octoroons and all persons having "any perceptible trace of African blood" [S66], [S67]. The entry therefore says nothing about how recent the white ancestry was, and the FamilyTreeDNA guide warns that it does not imply the person was the child of an enslaver [S59]. Do not add a candidate enslaver to the register on the strength of the color entry.

**Family Tree enslavement leads.** On an already identified FamilySearch Family Tree profile for the freedperson, open **Details > Other Relationships** [S286 @2026-12-12]. If an **Enslavement** link is present, identify the person shown in the enslaver role [S285 @2026-12-12] and use the relationship’s pencil icon to inspect its sources [S286 @2026-12-12]. Keep the enslaver provisional until a record supports the association.

Nicole Elder Dyer suggests using the plantation owner’s identity to investigate the freedperson’s surname after emancipation and whom they married [S284]. Browse cohabitation and marriage records in the documented locality. Where a cohabitation register has a last-owner column, look there for the enslaver’s name with the freedperson’s surname still open. Compare each candidate’s given name, age and residence before using the entry for the recorded surname and spouse [S287]. Keep the surname’s origin open until a source explains how the person came to use it [S288].

**A surname from a father’s name.** Include a form based on the father’s given name among the surname hypotheses [S218]. When a family account calls a son by his father’s nickname followed by “son,” use the joined form as a candidate surname in the son’s records. Attribute the proposed origin to the account and seek separate evidence of the relationship [S217].

**A separated parent’s surname.** Renate Yarborough Sanders suggests testing a documented surname used by a parent before emancipation [S18]. Compare it with the freedperson’s later surname and use both in the search for separated relatives [S267]. Keep parent–child and sibling hypotheses open across surnames. In a Fairfax chancery complaint, the Washington siblings named Dennis Comer as their father and attributed Comer to his mother [S278].

**Different surnames within the same family.** When records identify a person who enslaved the mother and a father with a different surname, carry both surnames as candidates in searches for the children and their immediate relatives, following the advice reported in the transcript excerpt [S289†]. Keep the mother’s own documented names in the search. Use records such as pension testimony to establish who used each surname and when [S288].

**Surnames chosen after freedom.** Renate Yarborough Sanders suggests considering whether a surname honors someone in the community [S18]. Keep an honor name as a hypothesis alongside a former enslaver’s name [S218]. Test a name such as Freeman against the earliest dated use and a record of the person’s status. Bett adopted Freeman after winning her freedom suit [S276]. A receipt endorsement names John Freeman while he was still enslaved [S277].

Date a slave-schedule association to the census year and leave earlier ownership open. In 1850, the instructions treated the person for whom the enslaved person was found working as the owner. The 1860 instructions called for identifying the actual proprietor and the employer separately when someone returned people owned by others. Extract those roles as written and verify ownership in a separate record [S89], [S90], [S91].

**Escape clues on slave schedules.** According to Genealogy Just Ask, check column 6 on an 1850 or 1860 slave schedule when testing an escape [S251†]. The instructions called for recording people reported to have escaped within the preceding year who had not been returned. In 1850 they specified a count opposite the slaveholder. In 1860 they called for a mark or number and a description [S90], [S91]. Record the mark or count with its locator. Leave the person and destination unresolved until other records establish them.

**Compare the household member by member.** Compare each person in the named postwar household with the age and sex of unnamed entries under each candidate enslaver. Keep every plausible assignment if several entries fit the same person, and keep each assignment provisional [S199], [S122]. Test both whether the proposed couple lived together before emancipation and whether they lived on separate holdings and formed a household afterward. Use marriage and cohabitation evidence to check when they lived together and which enslaver is named for each spouse [S199], [S204], [S64].

**A father missing from the 1860 listing.** When independent evidence shows the father was alive on the census date, read the complete listing for the child’s enslaver, following the comparison reported in the transcript excerpt [S282†]. The 1860 instructions allowed a person in charge to return people owned by someone else [S91]. If the listing has no compatible adult male entry, log the mismatch for that listing and leave the father’s whereabouts open.

**Check how a census neighbor connects.** When a 1870 neighbor links the freed household to a same-surname candidate enslaver, look for a marriage record linking the neighbor’s household to the candidate’s. Use a documented marriage to prioritize those households’ property and probate records. Keep the claim about who enslaved the person open [S199], [S205].

**Start from the enslaver’s 1870 entry too.** According to Judy Russell’s example, the surrounding population-schedule entries may contain candidates for people counted under that enslaver in 1860 [S209†]. Compare their ages and sexes and use the reported 1870 birthplaces as leads to earlier localities [S122]. Record consecutive dwelling numbers as the order of the enumerator’s visits [S66]. Require separate evidence that the households moved together and that the people chose to move.

**Test a shared move against birthplaces.** According to Diana Elder’s example, compare the 1870 household’s birthplaces with a candidate enslaver’s migration [S230†], [S231]. Put the adults’ reported birthplaces and the children’s birthplaces and estimated birth years beside the candidate’s dated residences [S66]. If the proposed parents and children were living together, use a change between the children’s birthplaces to bracket a possible move [S232]. Seek separate records placing the family with the candidate before accepting a shared move.

**Halifax County, Virginia, forced-labor requisition.** Roberta Estes suggests using the 1862 draft for the defense of Richmond to find candidate enslavers [S206 @2026-12-11]. Use the Library of Virginia’s Halifax County Court Records finding aid, barcode 1156113, to locate the requisition [S207 @2026-12-11]. Use the names of people ordered to furnish labor as surname leads. Record the quota and any revision separately from evidence that anyone was sent. Estes’s account of the volunteer transcription gives Minute Book 20, page 169 [S206 @2026-12-11]. Start with Minute Book 19 for 1862 and check the reported locator in Book 20 on the same reel, 74, before citing it as the original entry [S208 @2026-12-11].

**WikiTree categories by locality.** Connie Davis suggests starting with the state categories to see where volunteers have contributed profiles [S190 @2026-12-11]. Use the state links in Black Pearls of Genealogy’s U.S. Black Heritage Project guide and browse both county categories where listed, one for enslaved people and one for enslavers [S191 @2026-12-11]. Follow candidate profiles to the records they cite. Log a miss against the volunteer category and keep the county in the record search [S192 @2026-12-11].

**Local compilations of enslaver names.** According to the speaker, use Cyndi’s List to find compilations for the target locality [S289† @2026-12-12]. Browse **African-American > Slavery > Locality Specific** [S298 @2026-12-12]. For each linked project, check its geographic and date coverage and whether it names enslaved people as well as enslavers. Use an entry to locate its underlying record.

## 4. Follow the personal-property chain, not land

Enslaved people appear in records of the enslaver's personal property: sale notices, business records and probate [S1]. For each candidate in the register, best fits first:

- When a published enslaver-family history names a mother and gives a count of unnamed children, retain the count as a report and search for the family group. The cited article reports four children for Edie in the Flake family history. Compare the original narrative and dated records for each child’s identity, parentage and holder. Leave any unconfirmed child or relationship open. [S308]

- **Get the full probate file**, not just the will: inventory, appraisals, accountings and distributions [S10], [S2], and the estate sale record. An estate settled without a will can hold the same papers, and its sale record can name the buyers [S34]. An enslaved person sold at the estate sale passed to the buyer, so follow the buyer as well as the heirs. Then retrieve the later wills of heirs, widows and administrators.
- **Retrieve the other property records:** deeds of sale or gift, mortgages and plantation papers [S15], [S16].
- **Search civil suits over a sale.** Search buyer and seller in the court files and inspect the depositions. In a 1715 Suffolk County suit, the buyer identified the boy, his age, the ship and the island from which he had been brought, and the ship’s captain gave separate testimony [S35]. Record which witness supplied each detail.
- **Read the enslaver family's published genealogies and memoirs.** They can name enslaved people whom the early federal censuses only count. Take each name to vital, census and probate records, and treat the writer's guesses about a person's origin or kin as hypotheses [S27].
- **Follow the chain through purchase, marriage and inheritance.** Work backward from the inventory through mortgages, appraisals, sales and wills [S15]. Record each named person, place, date and party before comparing the next transaction.

- When an account of hiring out enslaved people says they were inherited from a parent, use that lead to locate the parent’s probate file. Compare the hire evidence with the will and any estate distribution. Keep the match provisional until the records establish that both entries refer to the same person. The source description is based on the available excerpt. [S315]

- If a person named in a deed disappears from later records, check whether the last documented holder died during the gap. Look for the person in the estate inventory and accounts, then check the division or sale for a named recipient. If relatives went to different buyers, record each person’s buyer with the sale entry that pairs them. Leave the recipient open if you find only an appraisal or a group result. Follow each documented recipient and use a later record to date the person’s residence. The source description is based on the available excerpt. [S312] [S313] [S314]

- The Fossett timeline in *Encyclopedia Virginia* reports that Edith Fossett and seven of her children were sold to at least five buyers at the January 1827 Monticello dispersal sale. The timeline leaves the individual buyer assignments open. [S314]

  A will and appraisal can list similar names in different generations. In the El Destino research, a proposed link from Amy in an 1820 appraisal to Amy in a 1786 will remained a hypothesis [S15].
- **Search every place the enslaver lived.** Trace the candidate's own moves and search bills of sale and probate in every county and state where he lived. Enslaved people could reach him by bequest from a relative in another state, or move to another state with a widow after her husband's death [S18].
- **Full Text Search.** Put the enslaver's name in quotes in the name field. Add the given name and status keywords using the + prefix for required terms, then filter by place. Quoted phrases, + for required terms and place filters are documented tool behavior. The presenter's grouped form +(negro slave), which she says matches either word, comes only from her demonstration [S2]. Test it, and if it fails, run separate +negro and +slave searches. Also try +emancipate [S2].
  - Also search under the plantation, overseer and executor names [S3], [S6].
  - AI transcripts can drop commas between names, so read the original image [S6].
  - Re-run the searches every week or two, because processed coverage keeps growing [S3].

**Guardian’s sale notices.** In a notice like the one reported by Judy Russell [S237†], record the stated relationships, including to unnamed children [S239]. Enter the sale as planned or postponed according to the notice. Assign a transfer only after a sale record identifies it [S240].

**Plantation and shared-history projects.** When a plantation or shared event is known, look for a WikiTree project page that groups people by that connection, as described by Connie Davis [S190 @2026-12-11]. Browse the plantation categories by state [S191 @2026-12-11]. Use the group listing to find records that name the person. For the GU272, Black Pearls of Genealogy’s guide to Jesuit enslavement points to the WikiTree group [S193 @2026-12-11]. Compare candidate names in the Georgetown Slavery Archive’s pre-sale census, bills of sale and ship manifest. Record the plantation, sale and shipment from the records that establish each [S194 @2026-12-11].

**Work setting on a farm.** Once another record places the person on a farm in the period under study, use its 1860 [agricultural schedule](us-census-practical-workflows.md#10-follow-a-farm-lead-into-an-agricultural-schedule) for context, following the example reported in the transcript excerpt [S282†]. Match the operator and locality to the documented farm. Use the reported acreage, livestock and crops to describe the farm’s operations [S283]. Leave the person’s duties open until a record describes their work.

When a purchase names an estate as the seller, pull that estate’s probate file under the decedent’s name. Check its inventory and distributions for the person and any relatives named there. Follow the seller’s file even when a buyer purchased from an in-law’s estate [S84], [S85].

For antebellum estate and private sale records, start at the county level under the candidate enslaver or decedent. Check state and local catalogues for probate, court order and deed books. The National Archives holds federal records, so a miss there leaves the local search open [S114 @2026-11-21], [S85 @2026-11-21].

**County deed indexes.** According to Genealogy Just Ask, when a deed index misses the enslaved person, search the grantor and grantee indexes under the parties’ names and use their entries to find other transactions [S181†]. Follow a possible marriage transfer under the recipient’s married surname as well as the donor’s surname [S174], [S182]. Include deeds of trust and marriage settlements when the jurisdiction recorded them [S183]. Check the index’s scope. If it covers real estate only, browse the relevant deed books for personal-property instruments [S183].

When a Georgia estate division identifies an heir, check county marriage records for the heir. Record both spouses’ names, the county and the marriage date, then use those names in the couple’s property records. When the trail under an enslaving family’s surname ends, trace marriage connections through daughters, wives, widows, sisters and mothers. Check the grantor and grantee indexes under the documented surnames. Date a transfer from a record identifying the person and the parties, and establish later residence separately. The source description is based on the available excerpt. [S316] [S312] [S317]

**Dates on a bill of sale.** Record the reported sale date from the instrument and the signing and registration dates from their own clauses. Keep the names exactly as written. Look for the registration date in the clerk’s endorsement [S260], [S263].

**A child’s age across transfers.** Work back from the age the witness gives at the later event to a birth window, then estimate the child’s age at the earlier sale. Use that window and any stated kinship to test who could appear in the earlier instrument. Keep each match tentative when the bill supplies only names [S260], [S264].

**Deeds of trust.** Read the borrower’s list of pledged property in the county deed book. According to Judy Russell’s example, a collateral clause can name an enslaved person and give an estimated age [S209†], [S210]. Record the pledge date and look for a separate sale record before assigning a transfer to the trustee or a buyer [S210].

**People Not Property: Slave Deeds.** According to Genealogy Just Ask, this Digital Library on American Slavery project is a route into bills of sale, deeds of trust and property divisions [S181† @2026-12-11]. Check Included Locations for the county or district and which books are covered [S185 @2026-12-11]. Search the covered records by name and keyword, including the names of the transaction parties. Carry the book and page to the deed when the project entry supplies an abstract alone. Record names and ages as stated and keep unnamed counts in the register [S184 @2026-12-11], [S185 @2026-12-11].

**North Carolina transfer and hire records.** According to Genealogy Just Ask, check the Records of Enslaved People finding aid, PC.1629, for transfers and hire [S181† @2026-12-11]. Use the item-level references for original bills of sale, deeds of gift and the hire account. For copied court papers, petitions and letters, trace any stated original series [S83 @2026-12-11].

**North Carolina digital finding aids and private papers.** According to Genealogy Just Ask, check *Records of Enslaved People in Private Collections* and *Slave Collection, 1748–1856* [S181† @2026-12-11]. Search the private-collections selection under the enslaving family’s surname for deeds, correspondence and receipts, and log any miss against that selection [S186 @2026-12-11]. Also read any family-held Bibles and account books already available to you [S188 @2026-12-11]. Use *Slave Collection, 1748–1856* as a legacy finding aid to identify records to look for [S187 @2026-12-11].

**Follow the people named around the enslaver.** According to Genealogy Just Ask, start with deed witnesses, estate appraisers and administrators, fellow congregants, and people who dealt with the heirs [S211†]. Record each associate’s role and date. Read the associates’ own correspondence, account books and legal papers for entries naming members of the enslaved family [S215].

**Track each person’s moves.** According to Genealogy Just Ask, build a dated timeline for each enslaved person and continue in the localities where that person appears [S170†], [S171†]. Record the evidence of departure, arrival or residence and the associated household for each move. Treat an account of intended travel as a lead until a dated record places the person at the destination. Check the person’s status at the time before describing the move as voluntary. Accounts of the Flake household place Lizzy in California and Green in Utah at the same time [S172], [S174].

According to Lindsay Fulton, an unnamed estate entry gives a lead to other records of the same holder [S115†]. Search under that holder in personal-property tax lists, deeds and family papers in university special collections. Compare the tax counts and look for names in transactions, account books and other papers tied to the holder [S122], [S92].

- **Search heirs’ chancery suits.** Inspect the pleadings, exhibits and disposition when an inventory or will omits a person, including children born after the will was written. William Kee’s heirs disputed who inherited Tissa but agreed that she was Hannah’s daughter [S59]. Record what the parties agreed on separately from what they contested. Search the county equity court and any state appeal. Virginia chancery exhibits can give names, ages and relationships [S72]. To locate the file, use [court case file recovery](court-case-file-recovery.md).

**Hiring during a freedom suit.** When a court orders a complainant hired out during a freedom suit, read the order, the hirer’s bond and the clerk’s hire return together. Record who took custody, the term and the amount as each paper gives them [S260], [S261]. Look for an accounting or receipt before assigning a payment to the complainant [S261].

**Wage claims after a private emancipation agreement.** Look for the agreement under each surname documented for the complainant. Match it to the suit by the date, parties and claim it names. If the agreement calls for dropping a wage claim, check later supplemental pleadings and bonds for that same claim. Take the court’s disposition and any actual payment from separate records [S260].

**Residence in a freedom suit.** Record an allegation of ownership or custody separately from an allegation of residence [S260]. If a pronoun leaves the resident unclear, keep both readings and check the named households and their proximity in the population schedule [S260], [S90]. Compare the reported holders and ages in the suit with age, sex and recorded color on the corresponding slave schedule. Keep each compatible row provisional when several fit [S260], [S90].

**Gifts and later estate divisions.** In chancery testimony, record the reported lifetime gift, physical possession or return, and post-death division as separate events. Attribute each to its witness or filing. Check the later allocation before continuing under the recipient of the earlier gift [S260], [S262].

**Coastwise shipments from Maryland to New Orleans.** According to Just Genealogy, Ralph Clayton’s *Cash for Blood* offers both an inward manifest index and a vessel index [S155†]. Use the inward index for 1818–1856 arrivals from Baltimore and other Maryland ports. Use the vessel index when the ship is known, and the appendices for the largest shipments or for Baltimore wharves and docks [S156], [S157]. Carry the vessel and arrival date to the inward manifests in M1895 for the actual entry. Search M1895 directly for New Orleans voyages within its 1807–1860 span that fall outside Clayton’s inward index [S158].

**Harford County, Maryland, 1814.** According to Just Genealogy, Peden’s compilation combines the county’s 1814 property-tax assessments with later records [S159†]. Search *Slaves and Slave Owners, Harford County, Maryland, 1814* alphabetically under the enslaver’s name. Log the assessment separately from any later manumission, sale or runaway notice cited for that person [S160].

**Insurance records.** Renate Yarborough Sanders suggests looking for policies on enslaved people [S18 @2026-12-12]. Browse both name lists in California’s Slavery Era Insurance Registry [S268 @2026-12-12]. Copy the insured person and their locality separately from the other party’s stated role and locality. Keep the policy number, insurer and any descriptors given [S274 @2026-12-12], [S275 @2026-12-12]. Limit a miss to the submitted records [S268 @2026-12-12]. For a Nautilus policy reported by New York Life, use the policy number with the Schomburg Center’s Nautilus Insurance Company ledgers finding aid, Sc MG 715, to identify the relevant volume [S269 @2026-12-12].

## 5. Build a per-document register of named enslaved people

Make one row per person per document with these fields:

- date;
- document and locator;
- holder and recipient;
- literal name and descriptor (age, size, color term);
- alternative readings;
- grouping type.

Read the whole Maryland probate inventory for entries naming enslaved people, including the lines around livestock and other appraised goods [S163], [S164].

Rules for reading the register:

- **Same name in one document.** Create distinct rows for same-name entries and seek a later accounting that supplies ages or relationships. An 1857 inventory listed two Elijahs whom a later accounting distinguished as father and son, aged 43 and 22 [S2].
- **Names across documents.** Link variants such as Jim/James or Nan/Fanny/Nanny only as candidates [S25]. An exact same-spelling match is a candidate too: several enslaved people in one area could share a name [S36]. A link to the same holder or household [S36], or a repeated distinctive descriptor within the same family or neighborhood [S25], strengthens it.
- **Descriptors across documents.** Record descriptions and appraised values with their dates. Appraisals can vary with age, health and skills. Similar prices provide little identification on their own. A vital entry describing a woman named Pegge as “negro” did not settle whether she was the “Indian girl” in an earlier inventory [S36]. Test the holder, date and household against independent evidence.
- **Unnamed entries.** Record the count, holder, recipient and date on a separate row. A later deed naming Pegge did not establish that she was among eight people recorded without names in the earlier purchase [S36]. Preserve the proposed link as a hypothesis.
- **Grouping type.** Mark a grouping **explicit** when the document states the relationship, even if some members appear only as “her three children” [S2], [S6]. Mark a grouping suggested by sequence **order-inferred** and test it against another record. Appraisal order can put unrelated people together [S15], [S16].
- **Bequests of a woman's increase.** Read "her increase" or "all her issue" in a will as a gift of the enslaved woman's children, not as boilerplate: usually those born later, and those already born too when the clause says so. Record the clause as an explicit grouping of the woman and the children it covers, still unnamed, and look for those children in the legatee's later records. Read every bequest clause in full: wills can name enslaved people in the same sentence as bedding, silverware and livestock, and use the livestock term "increase" for enslaved women's children (sale advertisements also use "breeding") [S37].

- **Age words and values.** Use descriptors and appraised values to bracket an age, not to fix one. "Old" and "young", like "big" and "little", may only tell apart two people with the same name, and do not show that they were related [S59], [S69]. Read "boy" and "girl" by that appraiser's own usage, not as children under ten: one 1843 Maryland appraiser counted "boys" as 17 and under [S69]. Prices were highest for healthy young adult men, then for women of childbearing age, and low for young children and for old or infirm people [S70], [S69]. A low value can therefore mean a child or an old person, so compare values only within one document and beside their descriptors.

In a plantation list with explicit mother–child groups, look for daughters listed elsewhere in the same record as mothers. Record each stated relationship on its own, and keep the link between the two entries tentative until their details agree [S84], [S86].

**Roles in a will.** According to Shari Rabin’s examples, a will can direct both manumission and transfers of enslaved people [S299†]. For each clause, record who is to pass to another holder, who is to be freed and who is to receive a bequest [S300], [S301]. Enter each role with its clause and any stated date or condition. When a will directs a transfer before the same person’s future manumission, enter both provisions [S301].

**Surnames in enslavers’ records.** Renate Yarborough Sanders suggests treating a written surname as a clue to where an enslaved person came from [S18]. Record it as the writer’s wording and carry it into the transfer search. Leave the person’s everyday use of that name open [S265].

**Possible mother’s name in a list.** Renate Yarborough Sanders suggests checking whether a repeated surname-like element on children’s entries is their mother’s given name [S18]. In the 1843 Somerset Place list, compare the entry forms and their bracketed expansions in the transcription. Use a separate record to test the relationship before entering it as stated kinship [S266].

When an inventory gives ages and sex without names, carry those descriptors and the count into the next search under the same holder. According to Lindsay Fulton, these details can suggest a family group [S115†]. Test the grouping against other records and keep kinship tentative until a record identifies the relationship [S97].

If a pre-emancipation entry names the person and the 1870 census search misses, keep the earlier name and locator in the register. According to Lindsay Fulton, a different name is one possible explanation [S115†]. Search the 1870 census again by given name, approximate age and locality, with the surname open, and leave the link unresolved if the evidence still falls short [S122].

Keep an honorific separate from a relationship. The Natchez Trace history describes aunt and uncle as respectful forms of address for older Black people. A person called Uncle in a narrative is therefore a candidate relative only when other evidence supplies the kinship; copy the wording without manufacturing a parent-sibling connection. [S80], [S81]

For North Carolina emancipation research, search county court records and the State Archives’ Records of Enslaved People collection, PC.1629, alongside Quaker meeting papers. Read the collection guide’s provenance notes: it combines originals and copies, and some selected copies have uncertain provenance. Identify the actual document and originating county or collection before treating a finding-aid entry as a complete county search. [S82], [S83]

According to Just Genealogy, *In Full Force and Virtue: North Carolina Emancipation Records, 1713–1860* is a lead for manumission [S123†]. Search Byrd’s index and use both “emancipation” and “manumission” in the underlying record series. Check whether the document records a petition or a grant of freedom before assigning a status or date [S128], [S131].

According to Just Genealogy, Byrd’s *North Carolina General Assembly Sessions Records: Slaves and Free Persons of Color, 1709–1789* is a starting point for colonial and early state legislative activity [S123† @2026-11-21]. Use its entries to identify the session and look for the petition, bill or other session paper in the State Archives’ North Carolina Digital Collections [S128 @2026-11-21], [S129 @2026-11-21].

## 6. Check segregated series before calling a search negative

- **Registers.** Search the separate colored register, the back of the register and the regular or white register. Clerks differed, and entries in a colored register may not state race [S5].
- **Other separated series.** Check Black churches, separate obituary sections, separate cemeteries or sections, segregated military units and prison records [S4].
- **Catholic registers.** Check how the particular parish or diocese organized its sacramental records. Combined Baltimore registers can put a person’s status in the margin and name an enslaver in the entry [S19]. Read the margins and transcribe each observation separately.

**Antebellum Methodist membership.** According to Genealogy Just Ask, read surviving circuit and quarterly conference minutes and local membership rolls for the person’s given name alone as well as any documented full name [S211†], [S213]. Compare ages, dates and household associations in unnamed or partly identified church entries with probate, deed, census and family records. Keep plausible matches as candidates [S214]. If the surviving entries name the enslaver alone, log the series and years actually read and leave the enslaved person’s attendance and membership open [S213].

**Missionary diaries and baptisms.** According to Genealogy Just Ask, read dated entries for given names and ties to the enslaving household when a name index or later pioneer history misses an enslaved person [S170†], [S171†]. The National Park Service’s extended Green Flake profile cites John Brown’s published journal for the 7 April 1844 entry [S189]. For the manuscript locator, use *In My Father’s House Are Many Mansions*, which quotes the entry and cites Church History Library MS 1636, page 27 [S172]. Assign baptisms and ordinations to the names in their own clauses. Use a joint baptism to place both people at that event. Record “belonging to” as Brown’s reported association. Search under the named household in deeds, probate, court and tax records. Keep residence, kinship, legal status and later membership open until supported by separate evidence.

**Mississippi Latter-day Saint branches.** According to Genealogy Just Ask, check nearby branch records and conference minutes as well as missionary records [S171†]. The 1844 mission report places Running Water Branch in Noxubee County and the Pleasant Spring branch in Kemper County [S177]. The April 1844 conference minutes list Running Water and Running Tiger separately [S178]. Use the branch names to locate surviving baptism and membership entries. Carry the names of John Brown and Benjamin L. Clapp into searches for their journals and papers.

**Nauvoo leads.** According to Genealogy Just Ask, when a family account places an enslaved person in Nauvoo, look for a dated entry in church or city records that names that person [S171† @2026-12-11]. Check the membership, city and property sources in the Church History Library’s research guide [S179 @2026-12-11]. Also check tithing records and related temple or Nauvoo House accounts under the person’s name and the associated household. Read what the entry actually credits and to whom before assigning it to the person [S180 @2026-12-11].

Search for both Black and white names in Byrd and Smith’s North Carolina county volumes. According to the Just Genealogy livestream excerpt, names of white people appear in these sources too [S99†]. The Mecklenburg, Gaston and Union volume has a full name index and a table of civil and criminal cases [S102].

According to Just Genealogy, the county compilations include both stand-alone and combined titles [S123†]. Choose the volume for the historical county. Look under combined titles for Burke, Lincoln and Rowan, for Hyde and Beaufort, for Mecklenburg, Gaston and Union, and for Stokes and Yadkin [S124]. Perquimans, Pasquotank, Iredell and McDowell have separate titles [S124]. Check both Chowan volumes [S125], [S126].

According to Just Genealogy, the case tables are a route to civil and criminal proceedings [S123†]. Use the table as well as the name index in both Chowan volumes and Pasquotank. Check the pertinent petitions, actions and miscellaneous sections, and log a miss against the volume and coverage you actually checked [S125], [S126], [S127].

Keep a coverage log of every series checked.

## 7. Keep narratives and DNA as separate tests

- **WPA narratives.** The Federal Writers' Project interviews (1936–1938) hold more than 2,300 first-person accounts by former slaves. A narrative from the same birthplace or birth year gives locality context. It is not evidence about the ancestor. Note the narratives' limits: memories more than 60 years old, uneven transcription and reduced candor with white interviewers [S7].
- **Handed-down accounts.** A family's account of an enslaved ancestor may not be a first-person narrative. It can be an oral history handed down over generations [S38]. Record its chain of tellers as [family interviews and oral tradition](family-interviews-and-oral-tradition.md) describes, and treat what it says as a hypothesis to test, not as the ancestor's own testimony.
- **DNA.** DNA matches to descendants of a proposed sibling test one hypothesis [S15]. A Y-DNA surname mismatch is another. Neither proves who the enslaver or the father was. Route them to [Y-DNA interpretation](ydna-mtdna-interpretation.md) and [evidence/proof judgment](evidence-proof-judgment.md).

- Record each headcount or list of names in a family history beside the specific departure, arrival or household episode it describes. Compare dated records to see when each person appears with the household and to look for people the narrative omitted. The source description is based on the available excerpt. [S310]

**Published accounts of escape.** Renate Yarborough Sanders suggests looking for published firsthand accounts when testing an Underground Railroad lead [S18]. Read the narrator’s own account for named people and places tied to the escape, as in Henry Box Brown’s 1851 narrative. Attribute the lead to the narrator and seek a record connecting the person under study to it [S273].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A public listing name, state or town entered in Network to Freedom goes to the National Park Service’s listing search. Clear the [privacy gate](../SKILL.md#privacy-gate) for the actual terms and destination before submitting a query. Keep family details and unpublished case notes local.

**Locate a reported Underground Railroad site.** Search the National Park Service’s **Network to Freedom** table by public listing name, state or town. The listings page describes a search bar and headings that sort and filter the table [S307 @2026-12-20]. Use any description or reference it supplies to identify historical records for the reported site and event. A miss leaves site coverage open.

**Trace a commemorated escape to period evidence.** Record the event, people and places named by the site or commemoration. Check for letters, court testimony or newspaper reports about that specific episode, sources the National Park Service identifies for verifying local Underground Railroad history [S306]. Record what each period source establishes. Keep the commemoration as a lead if no underlying evidence can be read.

**Assigned birthdays.** When a compiled family history derives an exact birth date from a childhood nickname, record the assigned day with its stated basis and leave the actual day open unless separate evidence establishes it. In Rainer Dörry’s example, record 14 February as Frederick Douglass’s chosen birthday [S248], [S249] and February 1818 as the birth month and year listed in Aaron Anthony’s ledger [S250].

**DNA matches with different surnames.** Keep existing DNA matches with different surnames on the candidate list when tracing a formerly enslaved family [S242]. Allow for surnames used privately during enslavement or retained from enslavers [S243], as well as names adopted at emancipation or changed again later [S218].

**Enslaver names in family accounts.** When an account gives only the enslaving family’s surname, browse published manuscript finding aids under that name for papers created by the family. If the account gives a full name, check papers filed under the individual’s name as well [S219]. Use the account’s place and period to choose papers to read for evidence of enslavement. Keep a surname-only lead at family level until a record identifies the individual enslaver.

For a Lowcountry Pinckney lead, check both South Carolina Historical Society finding aids for *Pinckney family papers*. Look in 037/038 for plantation correspondence and estate papers [S220 @2026-12-11] and in 495.00 for a separate set of family correspondence and legal papers [S221 @2026-12-11].

**DNA leads to a shared plantation.** Use DNA matches and their documented lines already available in the case to select other families to check for a shared plantation [S219]. Compare firsthand accounts in their Civil War pension files, including those of U.S. Colored Troops veterans and their dependents [S222]. Record who testified, whom they named, which plantation they described and what period they knew. Require records that place each ancestor on the plantation before accepting the shared location.

According to Lindsay Fulton, the Remembering Slavery flagship points to Fisk and WPA interviews and other oral histories [S115† @2026-11-21]. Use the page to choose a testimony source, and check the completed list before counting the WPA index as searched [S118 @2026-11-21].

For WPA testimony, go directly to the Library of Congress’s *Born in Slavery* collection and browse by interview state [S120 @2026-11-21], [S132 @2026-11-21]. According to Lindsay Fulton, interviews can supply names, relationships, enslavers and places [S115† @2026-11-21]. Extract each detail with its speaker, volume and page.

**WikiTree profiles of WPA interviewees.** Connie Davis points to the U.S. Black Heritage Project’s work on interviewee profiles [S190 @2026-12-11]. Browse WikiTree’s *Freedmen Narratives* list by interview state, or look across the list for the interviewee’s name if the state is unknown. Compare the place of enslavement where the row supplies one, since it can differ from the state heading. Follow the profile link where present and read the interview in the linked Library of Congress volume even if the profile field is blank [S195 @2026-12-11].

According to Genealogy Just Ask, Project Gutenberg eBook 35381 is a way into the Texas WPA interviews in volume XVI, part 4 [S165† @2026-12-11]. Search its HTML text for an interviewee or place [S166 @2026-12-11]. Verify the passage and printed page in the Library of Congress scan. For interviewees outside the Sanco–Young surname range, look in the other Texas parts [S167 @2026-12-11].

## Outputs

Return:

- the status-hypothesis table;
- the candidate-enslaver register with the basis for each candidate, any recorded mismatch and any exclusion with its independent evidence;
- the per-document register of named enslaved people;
- the segregated-series coverage log;
- candidate identity links, each with the record that would settle it.

Leave identity and kinship rulings to the researcher.

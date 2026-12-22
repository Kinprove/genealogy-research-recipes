---
id: "tax-roll-observation-workflow"
title: "Read tax rolls as a liability-bounded annual series"
summary: "Read town, township or county tax lists as a liability-bounded annual series for each jurisdiction and tax type."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "TAX-ROLL-OBSERVATION-WORKFLOW-01", "text": "Check each year against the liability rules in force then, and record every change as a bounded interval."}]
handoff: []
checked: "2026-10-21"
checked_basis: "checked on 2026-10-21"
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": ["contact"]}
router: {"section": "Records by type", "group": "Land, tax, probate and directories", "order": 3780}
---

# Read tax rolls as a liability-bounded annual series

Use this when a person turns up in, or goes missing from, annual town, township or county tax lists, and someone wants to read a first appearance, last appearance or gap as a birth, coming of age, move or death. Read the lists as a series for each jurisdiction and each tax type. Check each year against the liability rules in force then, and record every change as a bounded interval. For the general rule that absence is not proof, use the [negative-evidence gate](evidence-proof-judgment.md). That recipe also covers Jr./Sr. namesake separation and every proof ruling. For judging directory gaps against a list's inclusion rule, use the [city-directory workflow](city-directory-observation-workflow.md). For using local lists to bridge 1890, use [census workflows](us-census-practical-workflows.md). For AI abstracts that call amounts "wealth", use [AI for documentary records](ai-for-documentary-records.md).

## Contents

- 1\. Build the series register before reading any entry
- 2\. Record the liability scope for each year before interpreting
- 3\. Search each tax series separately
- 4\. Learn how the volume is arranged before browsing
- 5\. Extract one row per entry
- 6\. Turn appearances into intervals, then test them
- 7\. Close with a tax-series packet

## 1. Build the series register before reading any entry

Make one row for each combination of jurisdiction (town, township or county), tax type (land, personal property, poll/tithable, other) and year. Give every cell one status:

- **inspected – hit**
- **inspected – no hit**
- **no list made**
- **list not surviving**
- **not inspected**

For Virginia's 1808 personal-property tax year, record **no list made**. The General Assembly suspended collection for that year [S288], [S291]. For other gaps, limit an inspected miss to the districts and readable pages actually searched.

Compare the years in the online set with the archive's series guide. A search in New Garden, Chester County, jumped from 1838 to 1875 [S15]. Mark 1839–1874 uninspected in that set. The county archive's digital guide lists provincial taxes as early as 1715 and includes 1871–1900 under County Taxes, RG2040.003 [S60]. Check the township in those additional rolls before logging a miss. Even an inspected tax list covers only the people liable in that place and year [S9].

When county tax rolls were destroyed, check the state archives for copies filed with the state [S370]. The Texas State Library's county records guide identifies the former requirement to file a copy of the annual county roll with the state comptroller [S371]. Match the county, year and levy in any surviving copy before marking the series inspected.

When tracing someone backward from their first documented census appearance in a county, prioritize the surviving tax rolls from the preceding local census search through the first census hit [S332]. If those years are missing, check the closest available rolls on either side. Leave earlier residence open on the census miss.

A name index is also a finding aid, not an inspection. FamilySearch's "Texas, County Tax Rolls, 1837–1910" indexes only selected years: the first year before 1845, then 1845, 1855, 1865, 1875, 1885, 1890, 1895 and 1905. It covers 231 of 254 counties and is about 13% complete. A miss in an index like that is "not inspected" for the year and county concerned. It becomes "inspected – no hit" only after you have read the images. Treat a list you find through a county guide or an abstract card the same way: record it as a finding aid, not as the inspected list [S16].

For a Dallas County, Texas, household missing from the 1870 census, follow Elder's suggestion and read the tax roll for the expected taxpayer, such as the documented father of the child being traced [S380 @2026-12-12]. If the target precinct has no separate listing, use **Dallas county** in FamilySearch's image browse list to look for the 1870 return [S381 @2026-12-12]. If the return is unavailable there, look for it on Dallas Public Library reel 105701 (1846–1877) [S382 @2026-12-12]. Verify the year and coverage from the roll headings and leave the household's residence open on the tax entry alone.

For early Navarro County, Texas, poll and property entries, use **Navarro county** in FamilySearch's *Texas, County Tax Rolls, 1837–1910* image browse list and look for the 1847–1849 returns [S411 @2026-12-12], [S381 @2026-12-12]. If the needed return is unavailable there, use reel 117501 (1846–1879) in the Texas State Library and Archives Commission's Navarro County guide [S415 @2026-12-12]. Verify each year from the return heading and keep any year you cannot read uninspected.

For a Texas county tax roll missing online, follow the state-archive lead reported in Elder's episode excerpt [S245† @2026-12-11], [S246 @2026-12-11]. Check the county and year in the Texas State Library and Archives Commission's guide, including the counties omitted from Series 4 (1948–1959) [S39 @2026-12-11]. Use the Commission's reading room to inspect and copy its tax-roll microfilm [S39 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: contact --> The researcher gives Texas State Library and Archives Commission reference staff the county and tax year, plus their own name and reply details if needed. Keep taxpayer names and parcel details local.

Ask the Commission's reference staff to confirm the county and year for miscellaneous rolls from 1960 onward [S39 @2026-12-11]. Keep the year uninspected until you read the applicable roll.

Use MyHeritage's *England and Wales, Hearth Tax, 1662–1674* index for household-head names and residence dates and places [S47 @2026-11-18], [S49 @2026-11-18]. Check the collection's county list before searching. Pembrokeshire is the only Welsh county listed [S49 @2026-11-18].

Check Hearth Tax survival by parish and collection term. The National Archives' E 179 duplicate assessments and returns are concentrated in Michaelmas 1662–Lady Day 1666 and Michaelmas 1669–Lady Day 1674 [S278 @2026-12-12], [S279 @2026-12-12]. Check for local copies outside those spans. The Story, Durham, lists Tudhoe duplicate returns and exemption certificates under D/Sa/E 882–890, including 1667 and 1675 [S280 @2026-12-12].

Use MyHeritage's Chester County septennial census index for name and residence leads from 1793 to 1863 [S50 @2026-11-18], [S52 @2026-11-18]. Consult the Chester County Archives' missing-township list for the target township and enumeration year before interpreting an index miss [S51 @2026-11-18], [S58 @2026-11-18].

If MyHeritage's *Pennsylvania, Chester County Tax Registrations, 1715–1890* opens in the user's account, use it for the name, year, place and property size when indexed [S70 @2026-11-21]. Check the township and year against the county's tax series. Use the Chester County Archives' 18th-century tax indexes and 19th-century assessment guide as alternate routes [S71 @2026-11-21], [S72 @2026-11-21]. Keep this search separate from the septennial census and leave gaps open until the underlying rolls are inspected.

For a deceased person in Finland, search the matching MyHeritage *Finland, Population Tax Lists* collection for 1890 [S78 @2026-11-21], 1900 [S79 @2026-11-21] or 1910 [S80 @2026-11-21]. Record the name, birth year, household relationships and residence when given [S77 @2026-11-21], [S78 @2026-11-21], [S79 @2026-11-21], [S80 @2026-11-21]. For intervening years or a missed index entry, look up the *henkikirjat* by province and year in the National Archives of Finland's Astia catalogue [S81 @2026-11-21]. Leave the interval open until the relevant annual rolls have been inspected.

For a deceased person in Finland, also check the user's MyHeritage account for *Finland, Population Tax Lists, 1870* and *Finland, Population Tax Lists, 1880* [S102 @2026-11-22], [S103 @2026-11-22]. Record the name, birth year, stated household relationships and residence when indexed. Check the image for any household charges. Use the annual Astia route above if the collection or image does not open.

Search MyHeritage's *Hungary, Property Tax Census, 1828 From JewishGen* by given name, surname and place [S64 @2026-11-20]. Search with the 1828 Hungarian place names and record both town and county from the hit [S63 @2026-11-20], [S64 @2026-11-20].

Leave residence unresolved after a miss in this index. JewishGen extracted entries identified as Jewish or judged likely to be Jewish from a census limited to people with taxable property [S65]. Use the town and county to locate the original return. For a JewishGen hit, use its microfilm and entry numbers to find the census line [S65].

For a deceased person in Boston, use MyHeritage's *Massachusetts, Suffolk, Boston Tax Registrations, 1822–1918* for a name, year and place lead [S104 @2026-11-22], [S105 @2026-11-22]. Use the matching FamilySearch collection to inspect the Boston City Archives tax books, transfers or assessors' lists [S106 @2026-11-22]. Record the source book and year before using the residence lead.

For 1654 Bohemia, search the *berní rula* by historical region. The Czech National Archives identifies the survey as *Popis Čech 1654* and lists regional editions [S99 @2026-11-22], [S101 @2026-11-22]. Use fonds 0053 to check the records for the target locality and year. The fonds' dates extend beyond the 1654 survey, so check what each volume covers [S100 @2026-11-22].

For the Bielsk Land poll tax, find *Księgi grodzkie brańskie*, fonds 87, unit 52, in Warsaw's Central Archives of Historical Records. Browse folios 2–340 for 1692 and 341–434 for 1712 [S119 @2026-11-22]. For Klepacze, use Paczkowski's transcriptions to locate the village section in each year [S118 @2026-11-22].

For a place now in Highland County, Virginia, identify which county covered it before Highland was formed in 1847, then search the personal-property tax lists for Pendleton (now in West Virginia) or Bath accordingly [S69].

For Highland County's 1847–1850 personal-property tax lists, open FamilySearch Catalog entry 776302 (film 2024589, DGS 8707155) [S67 @2026-11-20]. Check **Film/Digital Notes** in the user's signed-in account and use the camera if it opens the images [S66 @2026-11-20], [S67 @2026-11-20]. If the images are unavailable, use Library of Virginia reel 177 for those years [S68 @2026-11-20].

Treat 1850 as the end of that catalog entry and continue with the Library of Virginia's Highland County microfilm, starting with reel 574 for 1851–1854 [S67 @2026-11-20], [S68 @2026-11-20].

### Izard County, Arkansas, tax rolls

For early Izard County taxpayers, follow the compilation lead reported in Elder's episode excerpt [S236†], [S237]. Look for Desmond Walls Allen's *Izard County, Arkansas Tax Records, 1829–1866* [S238], [S239]. Cite a hit from Allen as a derivative and use its year to find the return.

When Allen's compilation [S238] names the taxpayer but the household is missing from the census, follow Elder's suggestion and search the compilation for the surnames of relatives and associates identified in other records [S276]. Leave co-residence unresolved on the tax entries alone.

When a wife's maiden surname is known, use the county and years in her husband's tax entries to look for people bearing that surname in the rolls already obtained [S276], [S277]. Record plausible parents and siblings as candidates and leave kinship open on the shared surname and locality alone.

For the state copies, use the statewide FamilySearch catalog title *Arkansas Tax Records, 1821–1884* that Elder cites [S239]. Try film 1955278 (DGS 8343034) and check the year heading if the image opens [S240]. Baker's archival citation gives Arkansas History Commission county microfilm 16-002395 [S241]. Mark the year inspected only after reading the return or its image.

### Pulaski County, Arkansas, tax rolls

For the 1843 Pulaski County return, continue on Family History Library film 2322550, the film used for the 1841 return [S411], [S324]. Check the year heading, then read the poll and land columns separately [S412]. Add an inspected result for 1843 only after reading that year's return.

### Tennessee county tax books

For an early nineteenth-century arrival in Greene County, use the county trustee's tax books on Tennessee State Library and Archives reel 377 (1809–1817 and 1828–1847) or reel 378 (1848–1862) for the applicable year [S331 @2026-12-12]. If the proposed arrival falls in 1818–1827, log a gap in the filmed trustee series and leave arrival open after misses in the years on either side [S330 @2026-12-12], [S331 @2026-12-12].

For a search back from the 1850 census in Grainger County, check the county trustee's tax books on Tennessee State Library and Archives reel 55, starting with the 1851–1859 run [S333 @2026-12-12]. Keep 1840–1850 open in this filmed series and verify the year and district from each list's heading.

### Somerset County, Maryland, poll-tax lists

For Somerset County, Maryland, open the Maryland State Archives' *Court (Tax List)* series C1812, 1723–1759, and follow the transcript link for the target year [S202 @2026-12-11]. Check Russo's coverage tables for that year and hundred [S203 @2026-12-11]. Record transcript inspection separately from original-roll inspection and leave missing or damaged portions open.

### Early Surry County, North Carolina

Start with volume 1 (1771–1777) of William Perry Johnson's *Surry and Wilkes Cos., N.C. Taxables, 1771–1800* [S173], [S174]. Use the 1771 and 1772 clerk's copies and the 1774 collector lists, checking the coverage of each return [S175], [S176]. Leave 1773 and 1776 open as gaps in the compilation [S173], [S176]. For 1775 and 1777 limit a miss to the districts inspected [S173], [S175], [S176], [S177]. For 1777 also check the Hardgrave and Herndon district returns that Duncan identifies in the Lenoir papers [S177].

### The 1787 Census of Virginia: index to tax lists

Use volume 3 of *The 1787 Census of Virginia* as the index to the compiled personal-property tax lists [S82], [S83]. For a search in one county, look for its separately published edition, including under the county's historical Virginia name if it is now in West Virginia [S82], [S84]. Cite the underlying personal-property tax list and its actual year. Read the county edition's introduction and headings before assigning a year. The Monongalia County edition contains lists for 1786 and 1788 alongside a partial 1787 list [S84]. Keep each list in its own year in the series register.

For Loudoun County, check the separately published editions for 1787, 1788 and 1789 [S82 @2026-11-21], [S85 @2026-11-21], [S98 @2026-11-21]. For the original rolls for all three years, use Library of Virginia reel 208 (1787–1797) [S86 @2026-11-21].

### Virginia county land and personal-property compilations

For early census research in Halifax County, Virginia, use the Library of Virginia's personal-property tax reel 147 to locate the 1782 list [S191 @2026-12-11], [S192 @2026-12-11]. Log the tax entries under their own year and record type, separately from the county's 1782 heads-of-households return [S193 @2026-12-11].

For Franklin County's 1788 personal-property returns, try FamilySearch DGS 007849115 at image 80, the starting point Russell cites [S26 @2026-12-12]. Use Library of Virginia reel 120 for the same year [S299 @2026-12-12]. Match the year and commissioner on each return before reading the age columns.

For Dunmore County, now Shenandoah County, use the Library of Virginia's copies of the 1774–1776 rent rolls, barcode 1156712 or Miscellaneous Reel 4624 [S229 @2026-12-11].

For a locality question around a marriage, check the Dunmore rent roll for the marriage year and the rolls on either side, as Estes suggests [S228]. Read the alphabetical Northern Neck quit-rent entries and the separate tenant lists that follow each year [S229]. Record the capacity given in the relevant section and leave residence open on the roll alone.

After a surname miss on a 1774–1776 Dunmore rent roll, look in the relevant section for a household independently documented in the same locality and year with a comparable grant or tenancy [S247], [S229]. If that household also has no entry, recheck the locality and tenure covered by the section. Keep the target's absence uninformative until both are established. Leave the district unidentified if the roll gives no basis for assigning one.

For Shenandoah County's 1782 personal-property list, use Library of Virginia reel 315 [S307 @2026-12-12], [S308 @2026-12-12]. Check the year heading before extracting the poll and livestock fields.

For Hardy County, now in West Virginia, use Thomas Allen Lahman III's *Personal Property Tax Lists, 1786–1795, Quick Reference List*, volume 1 [S111], [S112]. Search given names and surnames separately. Log the year and list for each candidate, then scan that list before interpreting a miss.

For Loudoun County land tax, use Patricia Duncan's 1782–1802 and 1803–1817 indexes to locate candidate entries [S113 @2026-11-22], [S114 @2026-11-22], [S115 @2026-11-22], [S116 @2026-11-22]. Check the underlying land lists on Library of Virginia reels 169 (1782–1799), 170 (1800–1815) and 171 (1816–1823) [S117 @2026-11-22]. Keep personal property and tithables in their own series.

For Essex County land tax, start with Wesley E. Pippenger's 1782–1814 volume. For 1783–1786, check the prior list and carry forward entries the alterations leave in place [S107], [S108]. For 1814–1850 use his continuation, which groups annual abstracts under each owner or taxpayer. Check its separate town-lot appendix for Tappahannock and Laytons, 1782–1850 [S107], [S109]. Verify wording and layout in the underlying list.

Leave an Essex County land-tax miss unresolved where it depends on the damaged part of an 1827 list [S107], [S109]. Record which part you could inspect.

Use Library of Virginia reels 89 (1782–1805), 90 (1806–1828) and 91 (1829–1850) to find the Essex land lists [S110 @2026-11-22]. For the 1844 list, check page 16 in the original at the Library of Virginia. The publisher records that the page is missing from the film and the compiler used the original [S107 @2026-11-22], [S109 @2026-11-22].

For Northampton County personal-property tax, look for Allen B. Hamilton's *Northampton County, Virginia Personal Property Tax Lists, 1851–1862* [S147], [S148]. Treat the title's date range as a locator and record which years actually supply named entries.

Use the Northampton County entry in the Library of Virginia's personal-property tax microfilm guide to check for the underlying roll for the target year [S149 @2026-12-11].

For a Goochland County will that may have been recorded in 1755–1759, check the index to Deed Book No. 7 on Library of Virginia reel 3. The catalogue gives those years as the volume’s span and lists wills among its contents. Read the recorded will and any probate endorsement before reporting a witness or the date and place of signing or probate. [S442 @2026-12-20]

### Pennsylvania county and state tax lists

For a Pennsylvania county return, search the FamilySearch Catalog by county under **Place**. Open **Taxation** and look for the target township and year in the listed volumes [S309 @2026-12-12], [S310 @2026-12-12]. Keep the year uninspected until you read the applicable return.

In Ancestry's *Pennsylvania, U.S., Tax and Exoneration, 1768–1801*, browse by county and township. Date the entry from the list's own heading or dated pages in the same return [S309 @2026-12-12], [S311 @2026-12-12]. If the images leave the year open, compare the county, township and tax type against the Pennsylvania State Archives' container list for RG 4, series 4.61. The source series is catalogued as 1762–1794 [S311 @2026-12-12], [S312 @2026-12-12]. Leave the year open if the match is ambiguous.

**Privacy gate:** <!-- privacy-gate: contact --> The researcher gives the Pennsylvania Historical & Museum Commission's archival reference staff the county, township, tax type and public list locator, plus their own name and reply details if needed. Keep taxpayer names and family details local.

If the year is still unresolved, ask Pennsylvania State Archives reference staff to date the original return from that locator [S309 @2026-12-12], [S312 @2026-12-12], [S313 @2026-12-12].

To find an entry in *Pennsylvania Archives*, Third Series, tax-list volumes 11–22, choose the surname range in the general index in volumes 27–30. Use volume 30 for the final range and omitted-name errata [S309], [S314], [S315]. Check the cited volume and page for the county, township, levy and year. Limit a miss to the returns printed for the target locality and year.

### New Hampshire town rates

For the Dover and New Castle lists below, use volume 1 of *The New Hampshire Genealogical Record*, including in the Heritage Books reprint that pairs volumes 1 and 2 [S136], [S137]. Log the journal pages as transcriptions and keep the original-list inspection status separate.

For Dover's town rate of 19 October 1648, turn to volume 1, pages 177–178 [S138].

For New Castle's 1720 town tax, open the New Castle records in volume 1, pages 21–28 [S139]. Find the Island Side list under *Town Tax 1720*. Limit any miss there to the Island Side and keep the separate Sandy Beach Side list open [S140].

### Spanish Fork, Utah, property assessments

For historical valuations of a Spanish Fork parcel, follow the assessor lead in Elder's post into the filmed Utah County Assessor *Assessment rolls, 1865–1915*, starting with Family History Library film 164645 as the series locator [S224], [S225]. Match the legal description across years and record real-estate and improvement values separately wherever the roll itemizes them [S226].

Keep the Spanish Fork city assessments in a separate series. Use the Utah State Archives' container list for series 30451 to identify the years to inspect. The inventory skips 1892 [S227 @2026-12-11]. Keep that year open in the city search and check the county rolls. Record a combined real- and personal-property valuation as a total and leave the value of the building open [S227 @2026-12-11].

### Wesel property-tax rolls

In the CompGen search-result excerpt, Junkers gives ISBN 978-3-924380-96-0 for the Wesel property-tax DVD [S222†].

**Privacy gate:** <!-- privacy-gate: contact --> The researcher sends the publication title and volume number and their own name and reply details to Stadtarchiv Wesel. Keep taxpayer names and parcel details out of the inquiry.

Ask Stadtarchiv Wesel how to obtain *Grundsteuermutterrollen der Stadt Wesel 1865–1942*, listed as a DVD under Repertorien volume 12 in its publications catalogue [S223 @2026-12-11]. Keep the year uninspected until you read the applicable roll.

## 2. Record the liability scope for each year before interpreting

For each jurisdiction and year, write down who was liable and for what:

- the tax types
- the age band
- sex, race or status categories
- property thresholds
- named exemptions (for example ministers, or men above an upper age limit)

Take this from, in order of preference:

1. the list's preamble or column headings, which can state who and what was taxed and the age range [S1]
2. the session statutes in force for that place and year, for taxable ages, taxable property, exemptions and form layout [S2], [S3]
3. a published tax-law summary for that jurisdiction, used to identify the legislation for the list's year [S3]
4. an archivist at the state archives [S6]

If the statute book gives no assessment rate, search contemporary newspapers for it [S2]. When columns or check marks have no headings, do not guess what they taxed. Find the governing law first [S3].

Before dating an acquisition from the first appearance of a possession, compare the assessment headings and property rules for both years [S288]. Virginia's 1815 levy added items such as chests of drawers, assessed by wood type [S291], [S295]. Leave the acquisition date open if the previous levy did not cover the item.

Read a church-support assessment against the law for its place and year. Virginia's October 1748 act based the levy for Anglican ministers' salaries on tithable status in the parish [S141], [S142], [S143]. In colonial Connecticut and Massachusetts Bay, assessments for the established Congregational ministry could reach dissenters [S141], [S144], [S145], [S146]. Check the applicable exemptions and record the liability. Look for an admission entry or another explicit membership record before assigning the taxpayer to a congregation.

To test whether a Virginia county taxed males aged 16–21 after 1783, do not stop at the state statutes: read that county court's order books, where county levies can appear [S26], [S32]. Section IX of the May 1783 act left county courts free to list free male tithables of those ages and tax them for county or parish levies, but it does not require a specific order, and clerks varied [S26], [S33]. Use a levy order to document authorization and the return to see how the commissioner counted tithables. If no order turns up, leave the levy authorization open [S26], [S33].

For the 1788 Franklin County levy, follow Russell's suggestion and look for the court's authorization from the start of the county through the 1788 collection [S26 @2026-12-12]. Franklin took effect on 1 January 1786 under the 1785 act [S297 @2026-12-12]. Start with the 1786–1789 county order book on Library of Virginia reel 27 [S298 @2026-12-12]. If the book yields no order, check the earlier levy orders in the applicable parent county, Bedford or Henry. Treat any earlier practice as a lead to test for continuity in Franklin [S26 @2026-12-12], [S297 @2026-12-12].

Verify the poll-tax age for the jurisdiction, period and person's category [S6]. The State Library of North Carolina's table lists free men aged 21 and over in 1784, 21–50 in 1801 and 21–45 in 1817 [S61]. Section 8 of the Republic of Texas act of 12 June 1837 specified white males aged 21 to 55 [S62]. Cite the applicable rule, or mark the age range **not determined**.

For a Swedish *mantalslängd*, use the chronology in Magnus Bäckmark's *Mantalsforska* to locate the applicable ordinance or notice, following the suggestion reported in the ArkivDigital excerpt [S340†], [S343]. For a woman's tobacco entry around 1771, start with the 31 January 1771 reply listed in Växjö City Library's *Acta publica* inventory. The inventory describes it as clarifying that the tobacco-fee ordinance did not apply to women [S344]. Check the rule for the roll year before interpreting a blank.

For the Somerset County poll lists, start with the 1715 Maryland act's minimum age of 16 for male residents and enslaved women. Check its exemptions for beneficed Church of England clergy, people receiving county alms and enslaved people whom the court judged past labor [S205]. For rolls after the 1725 act, also check its liability categories for free Black women and mixed-race women born to white mothers [S206].

For Virginia colonial tithables, do not assume a minimum age of 21 or a white-male-only rule: the March 1642/3 law set 16 for youths and also named Black women at 16, and 16 continued for white males through the October 1748 act [S26], [S27], [S28]. Virginia was levying a state poll tax above age 21 by October 1777 [S30].

When a Virginia entry falls under the free-male state poll charge in the November 1781 or October 1782 act, use it as evidence that the man was above age 21 at assessment. Both acts applied that age rule to free male citizens of Virginia and allowed county courts to grant exemptions for age or infirmity [S26], [S29], [S296]. Identify the state poll category before applying the age bound. A name elsewhere on the personal-property return leaves that bound open.

Do not read homestead land as permanently exempt, as one community post implies [S43]. Land entered under the federal land laws could not be taxed by the state or county until the entrant had a perfect equity, at final proof and payment, or until the patent issued, so a homestead or other unpatented entry can be missing from the county land roll for years after settlement [S42]. In *Duncan v. Newcomer* (1896), the South Dakota Supreme Court held a homestead untaxable until the settler's final proof, and cited the rule that land became taxable after entry, payment and final certificate, before the patent [S42]. Check the land-office entry, final-proof and patent dates before you read a settler's absence from the land roll.

For a settler in the Chickasaw Nation before Oklahoma statehood, test for occupancy under a lease or improvement contract [S155]. Section 3 of the 1898 Curtis Act gave certain noncitizens a defense in possession suits if their agreements were executed before 1 January 1898 [S162]. Verify the basis of occupancy and the tax rule for the place and year before using a land-tax gap as evidence of absence or exemption.

For a household missing from a hearth-tax payment list, test whether it was exempt [S47]. Look for a non-chargeable entry or an exemption certificate for the place and term. Check the grounds in force, including whether the householder was excused from church and poor rates because of limited means or met the applicable rent and property limits [S48].

For a free Black woman on a colonial Virginia tithables list, check the law in force before assigning liability. The Just Genealogy presenter reports that free women of color could be liable in Virginia [S53]. The September 1668 act confirmed that Black women who had been freed remained liable [S56].

For the change in Helsinki's municipal tax coverage, use 1875, when the city adopted unified taxation [S165]. In the city's 1911 collection, read the consolidated decree of 8 December 1873 [S120], [S122]. Section 7 extended duties formerly borne by burghers or house owners to municipal members, subject to protected privileges [S122]. Read § 55 for the basis of assessment and § 56 for access to the assessment list [S120], [S122]. Before weighing a miss on either side of the change, establish who was liable for that levy and year. Leave residence open if liability is unclear.

### Jewish wax assessments in the Prince-Bishopric of Speyer

Use the assessment categories to infer an age band, following Calzareth's reading reported in the lecture excerpt [S416†]. For a 1734 Jewish wax assessment from the Prince-Bishopric of Speyer, check the header against the 1732 levy. The schedule gives two pounds of wax for the married category and one for a widow or widower. It gives ¾ pound for the unmarried category over age 12 and ½ pound for ages 7–12, including servants in the applicable categories [S417], [S418]. Keep the recorded weight unit. Use the assessment's age reference date to bound a birth in the 7–12 band, or give a birth-year range if you have only the assessment year. Allow for children under seven when reconstructing the household from the assessment [S417], [S418].

### Leningrad taxpayer-list coverage and exemptions

Before interpreting a miss in a 1924 Leningrad apartment list, read the form heading for its age cutoff and reference date. According to the community post, the March form listed people aged 18 or older living at the address by 1 March and organizations occupying residential premises [S386†], [S388]. Verify the date on the return in hand. A later form transcribed by Valieva gives 20 September or 20 March [S389]. Leave residence open if the heading or the person's eligibility is unresolved.

Read a student certificate or unemployment document as support for a possible exemption and check the financial inspector's exemption column for the recorded decision [S388]. For the March 1924 state income-and-property tax, check Article 2 of the 12 November 1923 regulation. The student exemption applied to students at state institutions subject to the income-category exceptions in the article's note. The unemployment exemption required labour-exchange registration, eligibility for benefits and no other source of income [S390]. Keep the exemption decision open when the attachment is the only evidence.

### English poll taxes, subsidies and Window Tax

For the late-medieval English lay poll taxes, check the grant's age cutoff and poverty exemption before weighing a missed name. The 1380–81 levy set a minimum age of 15 and exempted the poor. The 1379 levy used a higher age cutoff [S278], [S284].

If a fifteenth-and-tenth return gives only a township total, log it as aggregate coverage. For individual names, look for a nominal return such as an early collection under the 1523 Tudor subsidy. The old fifteenth continued alongside the Tudor subsidy, so identify the levy before deciding what names to expect [S278], [S285]. In a named subsidy return, check the age and means qualifications for the assessment category and collection. The early collections under the 1523 grant could assess wages as well as goods or income from land [S285].

If church property is missing from the 1334 lay subsidy, check the 1291 ecclesiastical assessment. Clerical property covered by that assessment was exempt from the 1334 levy [S278], [S285].

For a missing household in an English Window Tax assessment, check the threshold for that year. At its introduction in 1696, houses with fewer than ten windows fell below the window charge, though the separate house duty could still apply. The Window Tax rules changed over time [S278], [S281].

### Virginia Specific Tax: identify the act before reading a payment

Use the list heading, levy year and payment terms to identify the act. For a Virginia payment dated 1782, check whether it belongs with the November 1781 commodity levy, a land assessment or a personal-property assessment [S88], [S94], [S96], [S97]. The personal-property tax could also be paid with receipts for specified commodities, including tobacco, hemp or flour. The land tax had its own payment terms [S96]. Keep each payment with the assessment named in the record.

Under the May 1779 act, check liability for men over 16 and enslaved women over 16. Look for a county court discharge from the levy or a tax commissioner's finding of incapacity for work due to age or infirmity [S88], [S89]. Read the payment alternatives per taxable person as 1 bushel of wheat, 2 bushels of Indian corn, rye or barley, 10 pecks of oats, 15 pounds of hemp, or transfer notes for 28 pounds of inspected tobacco. Check the deficiency account for shortfalls charged in money [S89].

Separate the original schedule, March 1780 and the four succeeding years, from the date of a receipt [S89]. Keep the 1779 tax in scope after 31 December 1780. The October 1780 act expressly spared the specific taxes from the discontinuance [S88], [S90].

For a late payment under the May 1779 act, check the extensions for delinquents to 1 October 1780 and then 1 March 1781 [S88], [S91], [S92]. In counties with grain still uncollected, check the further extension to 1 August 1781. The May 1781 act treated militia service as a cause of delayed collection [S87], [S93]. For a taxpayer away on military service, check the applicable act for an extension or exemption before treating the absence as a change in liability [S87], [S93].

For the November 1781 levy, check the grain charge on free men over 21 and enslaved people over 16, with county court exemptions for age or infirmity. Check the bacon clause separately for free persons over 21 and enslaved people over 16 [S88], [S94]. The act calls for 2 pounds of bacon plus one of the listed grain options. Use ½ bushel of wheat, 1 bushel of Indian corn, rye or barley, or 5 pecks of oats. The optional coin rates were 3 shillings per bushel of wheat and 6 pence per pound of bacon [S94].

Distinguish the November 1781 act's collection and reporting dates. Commissioners were to list deficiencies on 1 May 1782 and report to the executive by 1 June. May 1782 legislation then allowed payment in commodities before 1 September [S88], [S94], [S95]. Apply the separate extension to 1 April 1782 to sheriffs' and collectors' accounts for taxes already due for 1781 [S94]. Keep the levy and the payment or return date in separate fields.

For a Virginia Specific Tax search by county, start with the Auditor of Public Accounts papers, *Provision Law and Specific Tax*, APA 640, and use the county inventory to choose the return [S126 @2026-11-22], [S127 @2026-11-22]. Record the county, levy year, commissioner, named payer and each item and quantity credited. Keep delinquents and other returns separate. Use the roster only for the people and liabilities covered by that return.

Check the *Magazine of Virginia Genealogy* for a transcription by county. For Chesterfield's 1782 Specific Tax, look for Minor T. Weisiger's transcription of Matthew Branch's list in volume 48, issue 2 (2010), pages 89–93. Use its underlying return and levy heading when citing a payment [S126], [S127].

For a DAR patriotic-service question, verify that the entry records payment of a qualifying supply tax. Check the act and the return's headings, and distinguish a payment from a name on an assessment, deficiency or delinquent list. DAR recognizes supply-tax payments as patriotic service [S126 @2026-11-22], [S127 @2026-11-22], [S128 @2026-11-22].

### Danish levy terms and exemptions in court books

Record the charge, unit and time limit, and identify whether the wording sets a ceiling, a fixed rate or a rate until further notice. In the Voer abstract of 10 July 1685, the July-quarter *matrikelskat* is capped at one rigsort per tønde hartkorn. The Rye abstract of 16 July gives that figure for a contribution until further notice and says *soldaterpenge* and *rostjeneste* are to cease. Check the orders and later notices before carrying either rate forward. Use the assessment for the individual charge. For payment, find a receipt, a collection entry or an explicit paid notation. [S419] [S420]

Keep the original assessment, proposed alternatives, operative terms and performance separate. Compare the rejected counterproposal on grain and pork in Jerslev on 10 November 1653 with the cash ruling for overdue tithe at Vrensted on 12 July 1666, at two rigsdaler for rye, ten mark for barley and five mark for oats, each per tønde [S421]. The 28 October 1686 Rye notice lets the Crown farmers it describes as *beholdne* settle that year's *skattekorn* in grain or cash at the county office. Check delivery or receipt evidence for the option used [S420]. The 4 September 1668 Voer instruction pairs relief from *arbejdspenge* with castle work for *inderster*, *husmænd* and *boelsmænd*. Check a labour account for work actually performed [S419].

Match an exemption to the person, charge, place and term. Record the ground claimed, evidence submitted and ground accepted by the court. Compare the 1654 Randers citizenship-year claim with the ruling's reference to a native burgher's son [S426]. Check the beneficiary and woodland charge under Tammestrupgård's reported lifetime grant [S419]. In the Pirup abstract, check the stated cottager status against the underlying roll and verify return of the goods separately from the order [S425]. In the 8 March 1671 Framlev case, keep the Skivholme tithe demand and the Herskind farmholding exclusion under their own places [S422]. In the Snedsted review, separate the Ørum rolls offered from the estate and service evidence accepted. In the Hillerslev review, copy the signed half-rigsdaler assessment used by the court and leave earlier Crown-tax payment and holding class unresolved [S427].

If a charge includes other holdings' shares, trace it from the cited order to the actual allocation. In the 9 January 1672 Børglum reading of the 30 November 1671 letter or the 1667 Eltang dispute, check which holdings carried shares from deserted property [S423] [S424]. For two occupants of one holding, give the total, the person first pursued and the share assigned their own fields. In the 11 March 1675 Agdrup case, the abstract gives an order to share the debt and execution costs and leaves the fraction unstated [S421].

## 3. Search each tax series separately

For a U.S. locality, search for the town or city, county, state and federal levies that applied in the target year [S370]. Check who assessed each levy before deciding what rolls to look for. The Census Bureau's digest of the 1912 system describes Massachusetts town and city assessors apportioning charges for municipal, county and state purposes [S372]. When one roll gives charges for several authorities, record each charge under its own heading and cite the same roll for each.

Search the land series and the personal-property or poll series separately, and keep a separate register for each. A man without land can still appear on a personal-property list as a single taxable poll or because of a taxable item such as a horse or a watch [S5]. On Virginia lists, horses were taxed from 1782 and watches had their own columns in the 1850s.

Search the federal internal revenue assessment lists as a series of their own. The National Archives' filmed lists (Record Group 58) are mostly for 1862–1866; only Arizona, Arkansas, Colorado, Idaho, Montana, New Mexico, Oregon and Wyoming have later years, up to 1874 or beyond [S36 @2026-11-14]. Ancestry titles its collection "U.S. IRS Tax Assessment Lists, 1862-1918", so do not take the title as its coverage; the National Archives names Ancestry, by subscription or free at its own facilities, and FamilySearch, free, as hosts of the filmed lists [S36 @2026-11-14], [S37 @2026-11-14], [S38 @2026-11-14]. The lists are arranged by state, collection district and division, and a division generally corresponds to a county, so find where the person lived first [S37 @2026-11-14]. Lists from 1867 on are at the National Archives facility that holds the state's federal records; some states, such as Ohio, Wisconsin and Massachusetts, were never filmed, and their 1862–1866 lists are at the National Archives at Kansas City [S37 @2026-11-14]. Mark a year or place outside the filmed coverage "not inspected", not "inspected – no hit".

For a Civil War gap in the Milam County, Texas, tax rolls, search the Confederate tax-in-kind records as a separate series [S150 @2026-12-11]. In the Texas Adjutant General's Civil War records, look for the August 1864 report of articles received for Depot No. 4, Second Congressional District, and the county's 1 January 1865 report of delinquent taxpayers [S151 @2026-12-11], [S152 @2026-12-11]. Record deliveries and delinquent balances in separate rows with the dates given [S153 @2026-12-11]. Use the entries as dated leads to local activity and leave the county-roll gap open.

Look for Lynna Kay Shuffield's *Milam County, Texas: Index to the Tax-in-Kind, 1864–1865* by title [S216]. Follow the FamilySearch Books link in Dyer's note 15. If the copy opens, turn to printed page 34 for the August receipts and page 7 for the January delinquency report [S151]. Check the report headings on the images before marking either report inspected.

For omitted property in early Love County, Oklahoma, look for the tax ferret roll alongside the regular books [S155]. Record the year the property was alleged to have been omitted and any subsequent assessment or payment evidence separately. Under section 7449 of the Revised Laws of Oklahoma of 1910, a discovery could lead to a separate assessment proceeding [S161]. A listing alone leaves the assessment outcome and payment open.

On Virginia personal-property lists, enslaved people were taxed under the enslaver. The presenter describes them as listed by first name, in age groups that varied by county [S5]. The Library of Virginia's guide narrows this. Names appear only on the 1782–1786 lists, and later lists give counts. The age categories (above or below 16, with a 12–16 band in later years) were set by state statute and changed over time; they did not vary by county. Do not expect names on lists after 1786. Record the counts and age categories exactly as the list in hand gives them.

In seventeenth- and eighteenth-century Virginia records, read "tithable" as a person who paid one of the taxes imposed by the General Assembly, or for whom someone else paid it, and do not assume each tithable paid personally; enslavers, for example, paid the taxes levied on their enslaved workers and servants [S26], [S34], [S35]. The tax was laid by law, so do not read a tithable as a voluntary church tithe-payer [S34].

For colonial Virginia, look for enslaved men and women by name under the person responsible for the levy in county tithable lists [S243], [S244], [S57]. Check the law in force for the year. For returns governed by the October 1748 act, start with age 16 and check the applicable exceptions [S57]. Give a missing name no weight as evidence of absence when the return records only a count for that category.

In Pennsylvania township lists, "inmates" are renters or lodgers on someone else's land who were taxed on personal property. They are not prisoners. Exact definitions vary by county and period [S4], so record which section of the list each entry is in. The same presenter says Pennsylvania taxed some personal property, such as cattle and horses, up to the 1840s. Livestock appears on county lists from the 1780s and 1790s. For later years, take livestock liability from the list's column headings or the assessment law for that year, not from the 1840s date [S4].

For Chester County, compare the index's *Property holder type* with the original roll. Under the county archive's 18th-century categories, *Landholder* includes people holding land by lease or deed, *Inmate* denotes a landless contract laborer who was married or widowed, and *Nonresident Landowner* points to unoccupied land [S70], [S71]. Check for a lease before inferring deed ownership, and keep the parcel's location separate from the owner's residence. An early inmate can be listed among landholders, so check the roll's grouping before assigning a status [S71].

For a Chester County entry labelled *Freeman*, check the year and heading before inferring age or marital status. The county guide defines the 18th-century category, from 1718, as single free men at least 21 who had been out of servitude or apprenticeship for at least six months [S70], [S71]. Check the roll for the category before interpreting a miss. Assessment of freemen was uneven, and later 19th-century rolls replaced *Freeman* and *Inmate* with broader divisions [S71], [S72].

For a proprietary Pennsylvania warrant, use the named holder and tract to trace any quit rent [S247 @2026-12-11]. Read the warrant as authorizing or accepting a survey and the patent as conveying title. Check the tract's terms before assuming quit rent was due [S250 @2026-12-11]. In the Pennsylvania State Archives' Receiver General *Day Books*, RG 17.348, check the date, town and account credited. Log any quit-rent payment separately from county tax assessments [S251 @2026-12-11].

Read a proprietary Pennsylvania quit rent as a ground rent owed to the Penn family. Check the tract's terms for the charge on purchased or rented land [S309], [S316]. A missing entry leaves ownership and payment open. The rent rolls have incomplete entries, and collection was uneven [S316]. Check the warrant and patent for the tract's status.

Open FamilySearch Catalog entry 23383, *Rent rolls, 1703–1744*. In **Film/Digital Notes**, use DGS 8140136 for rolls 1–9 or DGS 8140135 for rolls 10–12 and quit-rent book A [S309 @2026-12-12], [S318 @2026-12-12]. For the Pennsylvania State Archives route, use RG 17, series 17.269, *Rent Rolls, 1683–1776*, which incorporates the former series 17.272 [S316 @2026-12-12], [S317 @2026-12-12]. Check the county and township in the volume and use its surname index where present [S316 @2026-12-12].

A land-tax entry in a person's own name shows that the person had a taxable interest in land there; it does not show that they lived there [S41]. An entry that names someone as agent, guardian or administrator records that capacity for another's land, not that person's own interest: record the capacity and keep the representative apart from the assessed owner, as in the McClure entries in section 5. Many rolls listed non-residents' land separately: Texas county rolls often carry a heading for property in the county owned by non-residents, and Mississippi kept non-resident land tax lists from 1844 to 1895 [S39], [S40]. Record which section an entry is in. For an owner who may not have lived there, test the alternatives Genealogy Tip of the Day names, land speculation, a former residence, inherited land and military bounty land, before you place them in the county [S41].

When an early Georgia tax digest lists land outside the county of assessment, record both counties and use the tract county to search deeds and plats [S268], [S269]. Match the acreage and watercourse. Record the adjoining owner and original grantee in separate fields when given [S270]. Verify the dates of the adjoining holdings before treating the people named as neighbours.

Read a Pennsylvania septennial census as a seven-year enumeration of taxable inhabitants first authorized in 1779 [S50], [S51]. Look for the person's name, township and occupation in the return [S51], [S59]. Treat an absence as a residence clue only after verifying that the inclusion rule for that enumeration covered the person [S51].

### Danish court books and tax exhibits

After a miss in a Crown tax book, check district court proceedings for a supplementary return for the same levy and place. At marker (176) in the 1639 Jerslev edition, Laurs Sørensen filed a list of men and farms omitted from the tax book. The entry attributes the omission to the list going unread at the Åstrup gathering. Compare the filing with the tax book before adding names. Where the abstract signals a list without transcribing it, seek the original entry or exhibit for its names. [S428]

For the original Jerslev court book, select 1639 in the Rigsarkivet catalogue under Jerslev Herredsfoged, *Justitsprotokol* [S429 @2026-12-19].

For a holding omitted from a tax or tenancy register, check the corresponding fiscal account's fines section. In the 1638–1639 Hads *Sagefald* extract, start with Hans Rasmussen, the Svinballe holding reportedly leased by his son and the unspecified span of unpaid years. Trace the holding in the tax and tenancy books before assigning a payer or dates. [S430]

Give each exhibit its own date, levy, period, locality and sitting. Keep a production order, later exhibit and record of handover separate. Compare the Kolding order of 11 January 1671, the 1656 union-tax *mandtal* produced on 22 November 1671 and the copper-tax roll handed over on 25 August 1675 [S432] [S433]. For Skanderup, keep the memorial of 23 October 1680 and testimony of 19 November apart from the hartkorn slip and ox-and-pork register [S434].

For an arrears entry, record the court-book edition, the cited extract and its underlying roll separately. If you have read only the edition, mark the extract and roll as uninspected, including the years named in the edition. In Kolding on 21 January 1674, follow the 1656 union-tax, boatmen's-tax and musketeers'-tax extracts into their own series [S432]. The Skanderup entry of 8 April 1681 names 1670, 1671, 1673 and 1675–1677. Leave intervening years uninspected [S434]. At Serridslevgård, separate *landgilde* and loan grain in the 17 September 1686 schedule from the tax and Crown-contribution claim of 4 December 1685. Use the *jordebog* to trace the rent or other charge referred to in the Voer notice of 21 June 1667 [S419].

Use an appointment or declaration notice to locate the return it calls for. At Hids on 5 June 1661, follow the two enumerators appointed per parish and limit the count to livestock subject to *græspenge* [S431]. At Voer on 11 January 1678, follow the county-office declaration for *rytterbønder* keeping other people's cattle at pasture. Record the keeper and any expressly named owner separately, and check collection evidence for payment [S419].

Use Nygård's slips as locator aids and record whether you read an index, a slip or the original roll. Winther cites folio 58 of the Aalborghus and associated counties consumption-tax roll dated 1 January 1700 for Chr. Stub's reported widower status [S435]. For Christen Berregaard's reported spouse, keep the Kampmann narrative's 1699 and note 43's reference to folio 59 of the 1 January 1700 roll separate. Check the original heading and entry before resolving the date and status [S436].

## 4. Learn how the volume is arranged before browsing

Use the volume's headings and a contemporary township/range map to find the sequence before browsing. Chester Ward's 1845 Genesee County, Michigan, entry was in section 2, township 8, range 7 [S2]. Check the next headings to establish which direction this particular roll runs. For a Pennsylvania list arranged by township, locate the family's land first [S16].

For Kentucky county rolls around emancipation, verify from the headings and entries that the county recorded Black taxpayers by name in the year sought, following the warning reported in the community transcript excerpt [S406†]. Check the main listing and any separate book or column [S407]. In a bound return, look after the main listing for a separate list headed *Colored* or similar [S408]. Leave residence open on an omission when the applicable list was uninspected or named coverage is uncertain.

Treat names next to each other as neighbour candidates only if you have shown the list follows a geographic or assessor-visit order. Alphabetical, letter-grouped or recopied lists say nothing about who lived next to whom. In a letter-grouped list, read the whole letter block before you record "inspected – no hit". Write the arrangement you found into the register.

Treat an alphabetical list as a probable recopy. Some tax lists were rewritten in alphabetical order, which loses the original order [S38], and Genealogy Tip of the Day warns that copying a list into alphabetical order could introduce transcription errors [S44]. Look for the earlier list in its original order, or a duplicate, and check doubtful entries against it.

On a letter-grouped or alphabetical Virginia personal-property list, copy the dates alongside the entries. The October 1786 act's form records when the commissioner received each list [S289]. Compare these dates within a single commissioner's district to choose entries for a locality check [S288], [S289]. Use dated tract or residence evidence to establish proximity and leave co-residence open on the receipt dates alone.

When two taxpayers share a name, use a candidate's position near a known relative on a procession-order roll to prioritize the comparison. Look in other rolls for annotations that name a relative or give a locality for either candidate. Keep both identities open when the only clue is proximity [S191].

When a county has several assessors' lists for a year, track each namesake by assessor or district across consecutive years, following the comparison Elder reported in the episode [S264†], [S265]. Extract the surname from every list for each year. Where the list order supports proximity, compare which taxpayer repeatedly appears beside each candidate.

### Davidson County, Tennessee, 1805 tax list

For a doubtful Ancestry index spelling, compare the 1805 roll image with Betsy F. West's transcription in *Ansearchin' News* 26(2) [S383], [S384]. Start at printed page 80 and use the dated opening return if a continuation heading reads 1804 [S384]. Align the row by the names above and below it and the figures in both poll columns, then compare the doubtful initial with clear examples in the same hand. Record the index spelling and transcription separately. Leave the image reading open if the letter remains ambiguous.

If the roll image is unavailable, use the Tennessee State Library and Archives' *Early Tennessee Tax Lists*, reel 3, for the 1805 return [S385 @2026-12-12]. Keep the roll uninspected while you have only the transcription.

### Love County, Oklahoma, tax books

**Privacy gate:** <!-- privacy-gate: contact --> The researcher gives Love County Treasurer's staff the years, townships and tax types, plus the researcher's own name and reply details if needed. Keep taxpayer names out of the inquiry.

Ask the Love County Treasurer's office which historical tax books cover the target years and how to inspect them [S155 @2026-12-11], [S156 @2026-12-11], [S157 @2026-12-11].

For 1908, start with the countywide volume and open the relevant named township section [S155], [S156]. For 1920, locate both the Marietta and Washington volume and the companion volume with Burney [S155], [S156]. Use the reported Burney and Hickory pairing as a lead to the Hickory section and verify the actual grouping from the headings [S155]. After a miss in the volume suggested by the previous census, inspect the other volume for the same year before logging a countywide miss.

Check internal year headings in nearby volumes even when the wrappers show a single year [S155]. If the tax books are shelved out of order, photograph the volume labels where permitted and keep the photos local [S155], [S156]. Use them to prioritize the books still to inspect. Take coverage from the internal headings and pages you have inspected.

In the personal-property or poll series, choose the named township and then check the surname sequence [S155], [S156]. In the 1920 land books, use township, range and section under a *Lands* tab, such as *Washington Lands* [S155], [S156]. Use lot and block for a town parcel, including under *Marietta City* for Marietta lots [S155], [S156]. Check which system the parcel description uses before choosing a tab.

### McDonald County, Missouri, 1861 taxpayer list

In the 1861 McDonald County taxpayer list reproduced in Goodspeed's county history, read the *C* reported in Elder's episode as a designation of Confederate Army service [S260†], [S261]. Copy the mark as written. Langley's edition spells out *Confederate* and attributes the troop identifications chiefly to the recollections of Abram Price and others [S262]. Cite the edition and record the designation separately from the tax assessment. Treat either form of the mark as a service lead and leave service open when the entry is unmarked. Test the lead against Missouri's compiled Confederate service records, microfilm publication M322 [S263].

### Chelyabinsk real-estate assessments

For Chelyabinsk real-estate assessments, use the Chelyabinsk Oblast archive's city administration fond И-3, opis 1. Look for file 152 (1881) under *оценочная ведомость* or file 698 (1902) under *раскладочная ведомость* [S167 @2026-12-11], [S168 @2026-12-11].

For 1881, start with published extracts under the historical street name. Check the Bolshaya Street extract [S169] or the Ivanovskaya Street extract, which cites folio 79 verso [S170]. Use any cited folio to find the original entry and keep the roll marked uninspected until you read it.

Inventory each assessed plot by street and named owner. Copy the building material, storeys, room counts and outbuildings as given, following the examples from the available excerpt [S166] and the published extracts [S169], [S170]. Record each structure under the year it appears and leave the owner's residence unresolved on the assessment alone.

### Leningrad taxpayer lists by street and building

For 1924 Leningrad taxpayer lists, use the Central State Archive of Saint Petersburg (ЦГА СПб), fond Р-1963, opis 180-1 [S387 @2026-12-12]. Match the historical street and house number against the public catalogue titles, then find the apartment on the return [S387 @2026-12-12], [S388 @2026-12-12]. Use the date on the return when the catalogue file spans more than one year.

### Swedish mantalslängder: enter by parish and year

When a parish is known from church records but the tax archive uses unfamiliar administrative divisions, look for a parish/year contents index rather than guessing the tax district. ArkivDigital's 7 February 2024 demonstration used *Innehållsförteckningar till mantalslängder* to reach the parish's section of the original roll [S25]. This is a contents index, not a person index.

1. Fix the parish and bounded years from the household research. In the demonstrated route, choose the tax-roll contents index under register search, enter the parish and year range, and inspect the returned roll references. Locate the corresponding finding aid in the current service; the demonstration does not guarantee today's menu or coverage.
2. List every roll returned for the same parish and year. An ArkivDigital contents search yielded two rolls for a single year [S25]. Keep the archive, volume, stated year and parish-section locator for each until its images establish what it covers.
3. Follow the image link to the original roll and verify its parish heading and year. Then locate the recorded farm or residence within that section. The contents hit establishes a browsing entry point; it does not establish that the household is present.
4. Check the first page for the original column key before interpreting ticks or counts [S25]. Record the heading and its locator with that year's entries. Where a label stays unreadable, leave the column unresolved.
5. Repeat for the next inspected year, retaining the same farm/residence clue alongside the names, household categories and counts actually recorded. Recheck headings and liability rules rather than carrying a column meaning or age threshold across years automatically.
6. Apply the interval and competing-explanation checks below. The presenter describes annual farm tracking and warns that a child's appearance can reflect the applicable taxable age, while an adult's disappearance can reflect exemption from tax [S25]. Neither change dates a birth or death. A missing or uninspected roll remains a gap in the chain.

On an older Swedish *mantalslängd*, scan the farm entries for the household head's name where given [S273], [S275]. When another household member appears only as a slash in a poll-tax column, copy the mark and its heading. Record an unnamed person under the stated category and leave their identity open [S273], [S274], [S275].

Read a mark under a general tobacco-use heading as a declaration for the levy. In the case reported in the ArkivDigital excerpt, the mark gives no mode of use [S340†]. Allow for smoking or chewing [S341] and leave the mode open unless the entry specifies it. If only one line is marked, record one declaration on that roll and leave actual use on the unmarked lines open.

For charges on possessions or activities, check the exact heading in every year's roll. The examples reported in the ArkivDigital excerpt include cards, dogs and shutters [S340†]. Record an assessment for the right to play cards as such, and keep dog categories as written [S341], [S342]. Where the heading counts windows, leave the shutter count open [S342]. Treat a missing column as unrecorded for that year.

Compare same-named entries side by side by farm, parish and roll year. When the entries name household heads, treat repeated overlap on different farms in different parishes as a clue to two people, following the hypothesis reported in the episode excerpt [S232†], [S233]. Keep one owner assessed in both parishes as a competing explanation. Check the headings and entry wording to distinguish household headship on a personal-tax roll from a holding on a land assessment [S234], [S235].

For Kågeröd and Norra Vram when household examinations are missing, use the annual farm comparison reported in Shirley's post excerpt [S398† @2026-12-12]. For early rolls, look under the Malmöhus County chamber-archive copies catalogued for 1658–1764 by ArkivDigital [S399 @2026-12-12]. Verify each parish and year in the volumes before assigning coverage.

If a gap interrupts a Swedish farm sequence, browse church books for the candidate parishes during the missing years, following the comparison reported in Shirley's post excerpt [S398†], [S233]. Use the farm recorded as the person's or family's residence in a dated baptism or burial entry to test which household was there at the time [S400]. Keep residence open for dates the entries do not cover.

**Return:** a parish/year-to-roll crosswalk with one row per candidate volume, the verified parish-section and farm locators, the heading reference, inspection status and linked annual observations. Keep an unresolved tax district or column meaning explicit. This route does not establish a universal Swedish tax age, exemption rule, complete household roster or survival of the requested years.

### Swedish Älvsborg ransom tax rolls

For the second Älvsborg ransom, follow the Riksarkivet lead reported in the ArkivDigital excerpt [S340† @2026-12-12]. Choose *Älvsborgs lösen 1613* and look up the historical province, duchy or county. For the 1613–1618 levy, choose the volume for the relevant year and browse to the parish and farm [S345 @2026-12-12], [S346 @2026-12-12]. Copy the name and residence when given, and record any silver or other assessed property separately from the charge or payment. Keep the roll year and the collection year separate when both are given [S345 @2026-12-12], [S346 @2026-12-12].

### Stockholm mantalsregister: match the index to the annual roll

Use MyHeritage's *Sweden, Stockholm Census Registers, 1800–1884* for a name and residence lead [S70 @2026-11-21], [S73 @2026-11-21]. For a man in 1909, use *Sweden, Stockholm Census Register of Males, 1909* and record the birth date when given along with the residence [S70 @2026-11-21], [S74 @2026-11-21]. For a female target in 1909, go directly to the annual roll. Find the property in the *mantalslängd*, series G 1 BA, through the Stockholm City Archives' guide to Riksarkivet's *Mantals- och kronotaxeringslängder Stockholm stad* search [S76 @2026-11-21].

Keep the year on the household declaration (*mantalsuppgift*) separate from the year of the roll. Household heads submitted declarations to the tax authority, and Stockholm's Governor's Office used them to compile the following year's roll [S70], [S75]. Read the property entry for the household members actually listed, including people other than the declarant [S76]. Keep a person-index miss open until the roll and its inclusion rules have been checked.

When a Stockholm parish moving-in entry names a servant and an employer, carry both names into the target year's roll, following the comparison reported in Kyläkoski's blog excerpt [S363†]. Read the whole property entry. Compare the servant's stated role and the employer's name and occupation where given, retaining each record's spelling. Copy the block (*kvarter*) and date the household association to the roll [S364]. Leave continuous service open between the two entries.

For a mid-eighteenth-century Stockholm address or trade question, compare the *mantalslängder* (G 1 BA) with the *kronotaxeringslängder* (G 1 AA), as in Kyläkoski's comparison [S401], [S402]. Date each block, address and occupational title to the roll that gives it. Keep the two series separate in the register.

In a 1760 Stockholm *mantalslängd*, record wording such as *brukar puder* as a statement of powder use for the luxury levy [S401], [S403], [S404]. Keep the notation separate from the occupation and leave payment open unless the record shows it.

When a Stockholm tax roll gives *grosshandlare*, keep the original title and gloss it as “wholesale merchant” [S401], [S405]. Leave the kind and scale of trade actually conducted open on the title alone.

In Stockholm's 1820 *mantalslängd*, read separately headed charges for coffee or tea and for wearing silk as luxury taxes [S365], [S366]. Keep them separate from the poll and any levy on silk furnishings. In the case reported in Kyläkoski's blog excerpt, the luxury charges applied to a servant [S363†]. Record the person assessed and any stated payer separately. Leave the payer open if the entry gives only the assessment.

### Swedish printed tax calendars

For an early twentieth-century assessment of a deceased person in a Swedish city, look for a printed *taxeringskalender* by city and edition year, following the lead in Kyläkoski's search-result excerpt [S300† @2026-12-12]. Use Umeå University Library's *Sveriges taxeringskalender* for the 1915 edition [S305 @2026-12-12]. Check the assessment year and the edition's inclusion cutoff before weighing a miss. The Riksdag's 1945 debate describes different cutoffs in the 1940 and 1944 editions [S306 @2026-12-12].

### Finnish settlement lists in Astia

To trace a Finnish holding, search Astia for *asutuksen yleisluettelo* and the historical parish. Choose the *Suomen asutuksen yleisluettelo* (SAY) unit whose dates cover the target year. Use its village index to locate the page before browsing to the holding [S129 @2026-11-23], [S130 @2026-11-23].

If Astia marks a parent entry as undigitized or shows child links with the same place name, open the child entries in the user's Astia view. Confirm the full date range on each destination page and check for images there [S129], [S131]. An April 2025 account describes finding image links in the 1634–1653 and 1654–1673 child entries below the undigitized notice at *266 Kokemäki (1634–1673)* [S129], [S131].

### Helsinki municipal tax ledgers and newspaper lists

For a deceased Helsinki taxpayer, open *Rahatoimisto kunnallisverojen kantokirjat* (1875–1915) through Helsinki City Archives' digitized holdings guide. Browse pre-1886 volumes by place. From 1886 use the alphabetical *kunnallisverojen rekisteri*. Follow district and page references in 1886–1890 or the taxpayer number in 1891–1915. Record the full ledger locator and address as written [S120 @2026-11-22], [S121 @2026-11-22], [S125 @2026-11-22].

In the geographically arranged Helsinki books, check each known address where the person held property or did business. Keep separate hits until the entries show whether they refer to the same assessment, and verify the home address separately [S120], [S122].

Use the issue-by-year leads in the Helsinki newspaper survey [S123]. Record the assessment year separately from the issue date. Read the published minimum in tax units or assessed income before logging a miss, and try another newspaper covering the same Helsinki assessment year with a lower minimum. A keyword miss leaves publication coverage open [S123].

For a Helsinki assessment before the 1875 municipal reform, identify the specific levy and the taxpayer group liable for it before using the assessed *äyri* to estimate the charge [S326], [S165]. Find the rate for that levy and year. Use the collection entry or receipt to establish payment.

For Helsinki's 1842 municipal revenue, use the *Stadens inkomster 1842* table on printed pages 40–41 of Gyldén's *Historiska och statistiska anteckningar om städerna i Finland* [S326], [S327]. Use the headings to distinguish receipts such as street-lighting charges, harbor and bridge dues, and rents [S327]. Leave individual liability and payment open on these city totals.

When an 1863 Helsinki assessment gives the heading *Näringsafgifter betalande*, record the named party under the business levy [S326]. The decree of 12 December 1859 allowed the magistrate to grant permission for certain trades subject to an annual charge [S328]. Use the assessment as a lead to the trade permission and require a grant of *burskap* before recording burgher status.

For an 1863 Helsinki entry headed *Sjelfförsörjare*, check the self-support permission under the decree of 12 December 1859 and the governor's applicable fee schedule [S326], [S328]. For the decree, start with *Samling af placater*, volume 17 (1858–1859), pages 725–730 [S329]. Look for the permission in the magistrate minutes. Use the schedule in force for the assessment year to interpret liability and keep the entry's stated amount.

For a deceased Helsinki taxpayer, follow the 1929 print-calendar lead in Kyläkoski's search-result excerpt [S300† @2026-12-12]. Look up *Helsingin kaupungin kunnallis-verotus kalenteri* or *Helsingfors stads kommunala taxeringskalender* under ISSN 0357-7414 in Finna [S301 @2026-12-12]. Use the Mannerheim Museum's library inventory for the 1929 volume [S302 @2026-12-12]. Take the assessment year and inclusion rule from the volume in hand.

For 1870s Helsinki, compare a person's published *veroäyri* with other entries for the same assessment year and taxpayer group [S163]. Report the person's standing among the published assessments and leave their prosperity relative to all Helsinki residents undetermined [S165]. Check successive years for a similar level only after confirming that the tax unit and the rules for assigning it are comparable [S163], [S164].

When a bankruptcy notice falls between Helsinki tax-calendar entries, record the assessed amount under each assessment year and put the petition on its own date in the timeline [S220]. Check the town court's bankruptcy papers for the outcome and leave financial recovery open on the later tax figure alone [S220], [S221].

If the Helsinki newspaper search misses the list, search for the assessment-inspection announcement. Section 56 required 14 days of access to the list at the town hall or another suitable place and a notice in the local newspaper where there was one [S120], [S122]. Use the notice to date and locate the list. Log the notice separately and mark the newspaper assessment inspected only when you have read the printed entries.

### Viipuri municipal tax calendar

For Viipuri in 1931, follow the tax-calendar lead in Kyläkoski's search-result excerpt [S300†]. Look for the full title *Viipurin kaupungin kunnallisverotuskalenteri 1931* [S303]. The 1931–1933 publication gap applies to the general municipal calendar, *Wiipurin kaupungin kunnalliskalenteri* [S304].

### Helsinki population tax rolls by property

For a nineteenth-century Helsinki property known by a field or villa name, check each recorded name in a contemporary address directory. Browse the corresponding *henkikirja* by the district, block and lot used at the time. For a site outside the city plan of that year, check the villas, islands and other places section near the end of the roll. When an entry groups several villas, record the owners against the group until another record ties an owner to a particular building [S133], [S134], [S135].

## 5. Extract one row per entry

Name every column from its heading before you read its values: a sum of money, arrears, an age, a household or list number, a count of polls or animals. A number beside a name is not an age until a heading says it is one, and a column without a heading stays unread until the list's preamble or the governing law explains it (step 2). Keep the literal heading with the values. If a column gives ages, take the date they are reckoned from out of its heading, not from the year on the volume's label; if the heading leaves that date open, record no birth year from those ages.

When a Virginia personal-property entry names a woman as household head and gives zero taxable persons, record the zero under the taxable-person heading and read across the property columns. Record the assessed items and any stated charge even when the taxable-person count is zero [S265], [S266].

For a 1924 Leningrad apartment entry, copy each resident's full name, apartment number, workplace, wage, union membership and room charge with its payment period, where given [S388]. According to the community post, entries can cite an employment certificate or pay book [S386†], [S388], [S391]. Copy the cited document type and number where given. Check any surviving employment certificate for the workplace and monthly wage. Keep the wage, room charge and assessed tax in separate fields [S388].

When a 1924 Leningrad entry records that a resident was supported by someone else, look among the file's attachments for a house-administration certificate (удостоверение домоуправления) [S388]. Compare whom the entry and certificate name as providing support. Copy any stated relationship and leave the supporter's identity open if the records give only a relationship.

In a 1782 Virginia personal-property return that names a taxpayer and records livestock alongside a zero poll, log an inspected hit. Keep the dated property assessment in the timeline as a locality lead. Verify residence separately and leave the reason for the zero open unless the records give it [S307], [S29].

On the 1839 Claiborne County, Tennessee, list, compare any *school land* figure with entries under the same heading elsewhere in the district [S214]. The Tennessee State Library and Archives describes school lands as land appropriated for schools [S215]. Check the heading and assessment rule for the figure's unit and leave its meaning open if those sources do not resolve it. Require separate evidence to place a school building on the tract.

When a long run or multiple land lines make a single research-log results cell hard to use, set up a dedicated local tax worksheet. Reuse matching roll headings as fields across years and keep each entry line in its own row with the year and entry locator. Group by taxpayer candidate and sort by year or parcel to compare holdings. Keep separate candidates for unresolved namesakes [S194].

When one taxpayer has several separately described tracts on a roll, keep one row per tract even when the taxpayer name repeats [S373]. Match the original grantee and watercourse together across years to follow each holding. Check acreage and any survey or abstract number where several tracts share those labels [S374].

For the original-purchaser lead reported in the episode excerpt [S392†], read the actual land-tax headings. On an early Kentucky return with separate entry, survey and patent columns, record the name from each column in its stated role [S395]. Use the names to locate the corresponding entries, surveys and grants, then check the tract descriptions against the roll [S397].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Entering tax rows sends names, assessment details, any candidate associations and record locators for the taxpayers and others named to Airtable and the selected base's audience. Clear the gate for the exact rows and fields before entry.

If the user keeps their research log in Airtable, create a dedicated tax table in that base and enter only the cleared tax rows [S194 @2026-12-11], [S195 @2026-12-11]. Group the grid by the taxpayer candidate field and sort the rows by year or parcel [S196 @2026-12-11].

In that tax table, use **Number** for acreage and livestock counts and **Currency** for dollar amounts. Use **Single select** for original grantee and watercourse where a parcel has one recorded value for the field, retaining the recorded spellings [S373 @2026-12-12], [S375 @2026-12-12]. Reserve a **Long text** field for one-off headings and their literal values [S373 @2026-12-12], [S375 @2026-12-12].

Group the Airtable grid by watercourse to find candidate tracts in the same general area or by original grantee to compare entries under the same recorded grantee [S373 @2026-12-12], [S376 @2026-12-12]. Verify tract locations before inferring adjacency.

To find the largest assessed parcels on a year's roll, sort that year's parcel rows by numeric acreage from largest to smallest [S373 @2026-12-12], [S377 @2026-12-12]. To rank taxpayers by assessed acreage, sum the acreage of distinct, nonoverlapping tracts for each taxpayer in that year.

To compare selected taxpayer candidates over time, duplicate the full Airtable grid view within the same table for the same cleared audience [S373 @2026-12-12], [S378 @2026-12-12]. Filter the duplicate by taxpayer candidate to show the people being compared, then sort by roll year [S379 @2026-12-12], [S377 @2026-12-12].

For Somerset County, group local worksheet rows by year, hundred and household. Keep each person's literal name, head or dependent status, and entry locator. Record whether the head was taxed when indicated. Include the names of enslaved people when given and preserve a count when the list gives only a tally [S201], [S204], [S208]. Use the transcriber's household number within its year and hundred. Establish links across years from the recorded people and locality [S203].

For a Somerset namesake comparison, use the hundred, the county subdivision named on the list, to group the entries by locality [S203]. Collect every entry for the surname in the inspected returns, following the comparison reported in the episode excerpt [S392†]. If two people with the same name share a year, hundred and household number, compare their head or dependent status and retain both entry locators [S393], [S394].

When the return gives a household tally of adult men, copy the exact heading and count [S395]. Test for adult sons, boarders and apprentices, possibilities reported in the episode excerpt [S392†]. Leave their names and relationships open until other dated records identify them.

When a Kentucky tax form counts school-age children, copy the tally with the age band and eligibility rule [S395], [S396]. Use a household-level tally to test how many children in that household fit the rule, following the advice reported in the episode excerpt [S392†]. Leave each child's name and school attendance open on the tally alone.

On a 1768 Rowan County list, read two polls as two taxable persons counted under the entry [S173], [S175], [S178]. The tally can include enslaved people. Use the entry wording and the liability rule before identifying the people counted [S175], [S178].

In a Surry collector's list such as Hudspeth's 1775 return, copy both names under a shared poll tally and preserve any wording that describes who was listed for whom [S173], [S175], [S176]. Test shared residence as one explanation for the grouping. Require residence wording or another record before placing the two families together.

On the 1787 Virginia personal-property form, match the name charged to the separate column naming white male tithables over 21. When the charged person is the sole name there, record one named tithable and leave co-residence open [S288], [S289]. Read the heading anew on the 1788 return. Virginia repealed the statewide over-21 poll tax in the October 1787 session [S290].

For 1787 Fauquier County personal-property returns, match the person to the local age category before applying the standard Virginia form [S289], [S322]. In List B, use the 16–21 annotation to identify named younger tithables [S322]. When the entry establishes a minimum age of 16, record 1771 or earlier at year precision [S321], [S322]. If the age reference date is documented, subtract 16 years from that date for the latest possible birth date. Leave the age bound open for a person listed only as chargeable for property [S322].

In an 1880 Finnish population tax list, record each relative, farmhand or domestic worker under the role the image actually gives. Leave the relationship open if a person appears in the group without a relationship label [S102].

In a Love County personal-property book, copy the taxpayer's stated place and the book's township heading into separate fields [S155], [S156]. Copy any stated school-district charge under its own heading alongside the other amounts [S155].

For Love County's 1920 personal-property valuations, start at page 7 of the 28 May *Marietta Monitor* and check the following page [S155 @2026-12-11], [S156 @2026-12-11], [S158 @2026-12-11]. Copy the heading with each entry. Use Burney, Washington, Hickory and Marietta to orient the search [S156 @2026-12-11], [S159 @2026-12-11].

Record the newspaper figure as a published valuation. Oklahoma's 1919 publication law put personal-property assessments in the newspaper before equalization [S160]. Log the corresponding tax-book search separately and leave payment and delinquency unresolved unless an entry establishes the status [S155], [S156].

One taxpayer with a published 1920 valuation was missing from both courthouse volumes in the search reported in the episode and companion article [S154†], [S155], [S156].

For Klepacze in 1692, verify the figures against the original list and record them as poll counts where the entries support that reading. Look to other records for women's given names where the tax list supplies only counts. In 1712, record stated wives, daughters and sisters even if unnamed, distinguish a farmhand from a relative, and read separately numbered entries for co-residence wording [S118].

Read assessed income in the Helsinki collection book as the board's annual estimate under § 55 [S122]. Record the amounts for city or district property, local trade or business, and wages, pension or other income assessed on the basis of a home in the municipality [S120], [S122]. Keep the estimate separate from the taxpayer's own declaration and independently verified earnings [S122], [S123]. Check the payment and arrears columns separately [S122].

Before converting *veroäyri* to assessed income under the 1883 municipal amendment, find the rate in force for the assessment year in the general municipal meeting's decisions. Multiply the units by that locally fixed mark value and label the result as an assessment equivalent. Section 54 allowed 200–400 marks per unit, so leave the exact conversion open if the year's local rate is unverified [S122], [S123].

For Helsinki assessments from 1885 through 1904, use table 244 in the 1904 municipal report. It gives 400 marks of annual assessed income per *veroäyri* and a separate standard municipal charge per payable unit for each year [S123], [S350]. Where the standard rate applies, multiply the payable units by that year's charge per unit. Check for exemptions or reductions before using the assessed count as the payable count [S122]. Record any church charges separately [S122], [S123].

For the formal local rate decision under the 15 August 1883 amendment, start with the preceding December general municipal meeting (*raastuvankokous*) and look back for a decision covering the assessment year. Sections 16 and 54 put the rate on the December agenda and made it effective for three to five years at a time [S122 @2026-12-12]. Use the Helsinki magistrate's minutes and attachments, series Ca, to look for the meeting's decision [S123 @2026-12-12], [S351 @2026-12-12].

Read *chimney money* in England and Wales as the hearth tax introduced in 1662 and assessed per hearth or stove [S47], [S48]. Its two equal installments fell due at Lady Day (25 March) and Michaelmas (29 September) [S47], [S48]. Record the stated collection term as well as the year and keep the two terms separate in the series register.

On a hearth-tax return, copy the recorded hearth count and the householder's chargeable or exempt status separately [S248], [S249]. An exempt entry can still record hearths [S249]. Check whether the return names exempt householders before using a miss, and limit it to the place, collection term and categories actually listed [S249].

When a Hearth Tax entry gives an amount without a count, derive the chargeable count only from a full assessment for one dwelling. Use one shilling per hearth for one term, or divide a full year's shillings by two when both terms cover the same count [S278], [S279]. Label the result inferred and leave it unknown if the amount includes arrears or the term is unclear.

On an English Window Tax return, copy the assessed window count if given. If only a charge is given, separate the house duty and apply the window bands for that year. Record the band if the charge leaves the exact count open [S278], [S281]. Allow for blocked openings before using the assessed count to reconstruct the house [S278], [S282].

In an English Land Tax assessment, copy the recorded roles, any property description and the amount assessed. Keep the owner and tenant fields separate and leave ownership open if the heading or wording is ambiguous [S278], [S283]. The assessments under the 1798 Land Tax Perpetuation Act (IR 23) generally list owners and main tenants and omit subtenants and holdings valued below 20 shillings [S283]. A miss there leaves both occupancy and small holdings open. Check the qualification for the return in hand before carrying the threshold to another year.

For the 1783 Westmoreland County property return, start with the Rostraver Township headings in *Pennsylvania Archives*, Third Series, volume 22. Under *Inhabitants*, record the separate counts under *White* and *Black* as listed [S255]. Compare the counts with the children's independently documented ages and whereabouts to test who might still be at home [S247]. Keep unnamed people unidentified until another record places them in the household.

Transcribe *LF* before expanding the abbreviation. In the 1813 Charlotte County, Virginia, transcription, Peggy Bird's entry includes an explicit gloss of *Lf* as *levy free* [S54]. Where an exemption could be granted individually, check the county order book [S53]. The St. Peter's Parish vestry recorded Peter Maye presenting a court order for levy-free status [S55]. Cite the minute as evidence he produced it, and look for the order itself to establish its date and scope.

For initials that may distinguish same-named taxpayers, copy the initials as written and look for comparable designations spelled out elsewhere on the same list. Record the expansion with those locators. If the comparison leaves more than one reading, leave the expansion open [S191].

If a Virginia tithables list names an overseer, record that capacity alongside the enslaved people listed and the person charged with the levy. The Just Genealogy presenter reports that an overseer could be involved in the levy [S53]. Under Virginia's October 1748 act, an overseer could file the list for an absent or nonresident owner, who still owed the levy on tithables the overseer failed to list [S57].

For each entry, keep:

- the literal name form and any Jr./Sr. designation, as written; it describes the entry and is not a parent–child link [S14]
- the capacity, exactly as written: *agent for*, *guardian for heirs of*, *administrator of*, *estate of*, *widow* [S12], [S7], [S11]
- the parcel details: acreage, section/range or location, valuation, and any named original grantee or owner [S12], [S14]
- any paid or delinquent mark, plus the list section (land, personal, inmates, poll)
- the image or volume locator

For land assessed on the 1843 Pulaski County roll, copy the acreage, valuation, section, township, range and the stated part of the section [S411], [S412]. Use the legal description to check the federal tract book and patents, and check the county deed indexes for conveyances [S413]. Record the assessment as dated evidence of the tract being listed and leave title open until an instrument establishes it.

When a roll itemizes land and livestock, record assessed acreage, land valuation, total assessed value and livestock counts by species as distinct fields [S151], [S217]. Compare the same fields across successive years to see which livestock holdings remain on the roll as assessed acreage falls. Leave the livestock count unknown when a blank or omitted column gives no count.

For a mid-nineteenth-century Georgia digest, line up acreage, land value, the count and valuation of enslaved people, money or debts due, and taxable totals across comparable years [S348], [S349]. Elder's search-result excerpt reports an isolated acreage discrepancy in the Burke County run [S347†]. If acreage jumps for one year while the tract and valuation appear unchanged, check the original entry, other copies and deeds before treating it as a change in holdings. Preserve the recorded acreage and label any proposed correction as provisional.

Read Virginia vehicle counts under their original headings. The 1815 act taxed two-wheeled riding carriages separately from phaetons and stage wagons [S295]. Copy riding chairs as recorded and check the applicable act before including work wagons in a carriage count [S288], [S295].

When comparing Antrim Township assessments around a documented land sale, line up the comparable returns before and after the deed date [S247]. Give acreage recorded as cleared or improved its own field and retain the roll's wording. Keep it separate from assessed tract acreage and livestock counts [S247], [S254]. If the land drops from the entry and livestock remains, record the continuing livestock assessment and leave residence open on that entry alone [S247].

When several sales may explain changes in assessed acreage, match each dated deed to the assessed tract and record its stated consideration. Based on the available excerpt, the Harris account reports 115 assessed acres in 1874–1876 and 157 in 1877, and estimates about $2,900 in sales from 1873 to 1878 [S443]. Check the deeds for that total. Leave the amount actually received and how it was used open until payment or account records establish them.

To test a farming hypothesis, compare the taxpayer's assessed acreage with comparable holdings of documented neighbors on the same roll and check the recorded occupation in the contemporary population census [S197], [S198]. For 1860, check the agricultural schedule for a corresponding operator and acreage. A small assessment and a trade entry leave farm operation unresolved. Check the schedule's inclusion rule before weighing a miss [S199].

When a roll gives a miscellaneous-property total without itemizing it, compare it with the occupation recorded in the same year's population census [S198]. Use the trade to suggest what to look for, such as a blacksmith's tools [S334]. Keep the total under its original heading and leave its contents open until an itemized record identifies them.

Trace changes in capacity on the same tract back from the last identified taxpayer. In Rusk County, Texas, the 400-acre tract links entries under different names [S12]. Read the following observations in date order and keep years without an inspected roll open.

- In 1850–1852 James McClure was taxed on 400 acres. The 1850 entry names James as original owner, while 1851–1852 name James M. Johnson [S12].
- In 1853 Susan McClure appears with matching property. In 1854 S. W. McClure, administrator of “J.” McClure, appears below F. M. McClure [S12].
- In 1855 F. M. McClure is guardian for the heirs of McClure. The 1859 roll identifies Francis M. McClure as an agent and the 1860 entry names F. M. McClure [S12]. Check probate and deeds before equating the taxpayers, the decedent or their relationships.

Link the years through the repeated tract description, because the name and capacity change from year to year. Then trace an unusual acreage in deeds, where a nominal sale price is a lead and not proof of kinship [S14].

When a tract has a named taxpayer and a documented occupant, record both roles with their dated sources [S184], [S186]. Match the tract across rolls and bound the change in the name charged between the inspected entries. Use occupancy evidence to date any change of resident [S184].

When matching a Love County land-tax entry to a deed, check whether a stated acreage exclusion accounts for the difference after comparing the legal descriptions [S155], [S156]. Keep the tract match provisional if the acreage cannot be reconciled. Record the payer and payment date as stated in the roll.

Check the end of each roll for a delinquent addendum, and check contemporary newspapers for published delinquent lists. If you find nothing there, record it as an inspected result. It is not proof of payment.

### Pennsylvania, 1798 federal direct tax

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The index search sends the deceased taxpayer's name and the locality used in the search to Ancestry. Keep other family details local.

Search Ancestry's *Pennsylvania, U.S., U.S. Direct Tax Lists, 1798* for the deceased taxpayer and open the underlying image [S309 @2026-12-12], [S319 @2026-12-12]. If the name search misses or the name needs to stay local, browse by county and use the National Archives' M372 roll table to check the division and district [S319 @2026-12-12], [S320 @2026-12-12]. Keep the federal list in its own series in the register.

In a Pennsylvania dwelling entry for the 1798 federal direct tax, read *lights* as panes of window glass. Record both the number of windows and the number of panes in separate fields [S247], [S256], [S257].

### Wilkes County, North Carolina, 1798 federal direct tax

For the 1798 federal direct tax in Wilkes County, North Carolina, use Jason Duncan's *1798 Wilkes County, NC, Tax List* and log it in its own series [S173], [S181], [S182]. Record acreage, watercourse and adjoining owners where given. Check the land and dwelling entries for each tract and copy the recorded dimensions and valuations at the level given, whether for one building or several together [S173], [S182], [S183]. Copy construction material and roof covering as separate fields when given [S187], [S182]. Read *out houses* as outbuildings and leave their use unspecified unless the description supplies it [S173], [S182], [S183].

Use the *Lenoir Family Papers*, no. 426, at UNC–Chapel Hill's Wilson Library, to locate the underlying assessment. Start with Duncan's reference to subseries 6.1.2, folders 672–674 [S182 @2026-12-11], [S185 @2026-12-11].

After a miss under the person's name, search other taxpayers' tract descriptions for that name. Copy the relationship as written, such as adjoining a tract or across a road [S187], [S186]. Use a road reference to propose a location for an unplaced dwelling tract. Check the road's route and the candidate tracts before placing the dwelling. Leave title and residence open on the boundary description alone [S187], [S186].

Take names from the adjoining grants Duncan has placed on his Wilkes land-grant map and look them up in the 1798 assessment [S187 @2026-12-11], [S190 @2026-12-11]. Match each tax tract by watercourse and adjoining names. Check dates before treating the grantees as contemporaneous neighbors.

For a Wilkes County tract with less acreage in the 1798 assessment than in the grant, check the match against the grant's boundaries and the assessment's watercourse and adjoining owners. Use the acreage difference as a lead to one or more conveyances between the grant and the assessment. Leave any disposal unresolved until the deed descriptions reconcile the difference [S173], [S182].

If the conveyances are already documented, subtract the acreage conveyed from the original grant to estimate the remainder. Check the watercourse and mapped position before accepting an assessment with the expected acreage [S187], [S188].

If the known grant issued after the assessment, check its survey date separately. Compare the tax entry's watercourse and adjoining names with the grant survey and any earlier candidate tract before assigning the assessment to either [S187], [S189].

If a deed identifies a home tract that may be part of a larger assessment, compare the acreage and boundaries and look for the deed's dwelling in both the land and dwelling entries. If neither describes it, keep the proposed inclusion open until the tract descriptions or conveyances resolve it [S187], [S182], [S183].

Use a named dwelling, barn, mill or shop as a lead to the tract's use at the assessment date [S187], [S182]. Verify the resident, builder or operator from a separate record before assigning any of those roles to the person assessed or a previous owner. If an expected barn or stable is missing, check land and dwelling entries for the taxpayer's other tracts. Keep an incomplete description and activity on another tract open [S187], [S183].

For a stillhouse comparison, extract all recorded stillhouses in the part of the list inspected. Compare dimensions and assessed values separately and keep unstated dimensions marked as unknown. Leave income open on the assessment alone [S187], [S183]. To measure how often a stillhouse was recorded per taxpayer, count distinct taxpayers with a stillhouse and use as the denominator all distinct taxpayers in the inspected entries with comparable building coverage [S187], [S183].

When comparing taxpayers, sum only nonoverlapping assessed values for comparable property. Check whether a tract total already includes its buildings [S187], [S182], [S186]. To compare land assessments by location, divide the land valuation by the assessed acreage where the land and improvement values can be separated. Report the resulting assessed values and leave total wealth and land productivity open [S187], [S186].

### Danish tax disputes and payment records

Record the assessment period, acknowledgment or hearing, adjournment, deadline and performance separately. Keep the feast-day bounds of the Voer account, Philippi Jacobi 1665 through its anniversary in 1666, distinct from the hearing of 11 May 1666 and its 14-day adjournment [S419]. In the Århus acknowledgments of 30 November 1671, keep the charge period and Michaelmas deadline separate. For the Badstuegade pledge, distinguish the pledged property, its stated occupant and the debtor's adjoining dwelling [S437].

Compare conflicting returns person by person, keeping the parish, compiler, year and levy for each version. The 1675 Sjelle Skovgård exhibits distinguish the pastor's, estate's and servant returns for Sjelle or Skørring. Record the award of eight skilling per omitted person on 30 June separately from the 22 September late-filing fine of 300 rigsdaler and unpaid tax on two workers [S422]. At Serridslevgård, distinguish double tax for late filing on 30 October 1685 from the 5 February 1686 finding of one concealment after two were alleged [S419]. Give each person and allegation its own disposition. The 26 February 1674 Kornumgård ruling concerns one person and adjourns the cases of the others [S421].

Match the opening demand, lawful summons, levy, personal quota, response, exhibits and disposition. Identify the parties still subject to the ruling. Record promises, claimed payment, acquittal, orders to account, payment orders and added costs separately. The Århus abstract of 24 April 1673 distinguishes payment orders, acquittals and orders to account [S437]. The April 1654 Randers exhibit distinguishes seven days claimed paid, fourteen days of guard service assessed and an order to pay the remainder. For the double award recited in Randers on 25 January 1686, retain the Christmas Eve deadline and each charge, *jordskyld* and eel tax. For the 27 April 1698 judgment, use the *mandtal* for what the magistrate owed and the assessors' *ligning* for the other parties [S426]. In Kolding on 21 January 1674, the order is limited to the lawfully summoned and their quotas [S432]. For the 21 June 1699 judgments, compare the town servants' charge and its exemptions with the separate church servants' salary charge [S433].

Record who appointed the collector, the charge and year, and any separate order and deadline for collection, forwarding or execution. Use the 9 April 1685 Århus sitting for the appointment to collect the 1684 *kobyg* [S438]. In Kolding on 2, 8 and 15 November 1671, keep the demand, accounting order and later summons as distinct steps. On 8 November, distinguish what taxmasters could obtain in 1669, what the treasurer had received and who imposed or carried out execution. Match taxpayers' declarations and signed receipts to the forwarding account and any accounting order, as in Jerslev on 4 March 1675 and Kolding on 8 November 1671 [S421] [S432].

Match the payer, assessed person, recipient, charge, period and amount across slips, tokens, receipts, testimony and the account. Distinguish tender, acceptance, posting, offset and refused credit. The 1654 Randers *jordskyld* testimony recites a payment slip the treasurer refused to sign [S426]. In Hads on 3 July 1665, witnesses describe individual payments while the collector says he accepted payment by village [S439]. For a consolidated receipt, check the testimony for earlier itemization, as in the Åkær May-quarter dispute of August 1667. If a slip and arrears list give the same amount, check the account posting, as in the 2 November 1667 Skanderup testimony [S434].

Check authority and posting before crediting a delivery. For the Voer instruction read on 4 September 1668, match the farmer's signed slip or own book entry to the corresponding counterbook. The 3 April 1668 instruction says grain delivered to Korfits Trolle's servants would receive no credit [S419]. When a receipt names a third-party payer, keep the payer, assessed person, stated relationship, charge and credit separate. According to the court-book edition, on 9 November 1676 the Århus court credited one rigsdaler that a sister paid toward her brother's poll tax. The original receipt's wording remains to be checked. Keep his claimed Norway payment attributed and trace the balance to the named *mandtal* [S437].

Match each award and execution record to its own charge, amount, item and party. Compare the claimed cash, amount supported by the roll and evidence for beer and bread in the Kolding *brandskat* case of 1 March 1671 [S432]. In Skanderup, keep the 42-rigsdaler receipt for 1677–1678 apart from the half share of the 1679 *krigsstyr* awarded on the basis of inheritance [S434]. For the 8 April 1697 Århus judgment, match the 1693–1695 Skarresø and Lime receipts to the extra nine rigsdaler collected by execution and the court's order to repay it plus costs. Seek the rolls for the underlying assessment [S438]. In Voer, distinguish the failed attempt to find goods in April 1666 from the 14 March 1668 recital of a note directing sale of the Ejer rye and a ruling ordering return of the seized clothes. Seek an officer's account for completed sale, return or redemption [S419]. If the case went to appeal, match each lower judgment and the action to the named person. In the November 1638 Horsens review, the earlier judgment concerns a different debtor and the review sends the matter back to the town court [S440].

## 6. Turn appearances into intervals, then test them

Record each change for one series as **last year present → first year absent**, or **last year absent → first year present**. A single date is not an observation. Then classify each non-appearance:

- **not liable** (outside the documented scope that year)
- **scope not determined**
- **no list made, list missing or not inspected**
- **candidate move, death or exemption**

Moving away, death and ageing out of liability are competing explanations for someone dropping off a run of lists [S17], [S7], [S11], [S23]. Not appearing does not show that the person had left the area or was avoiding the tax. He may simply have met an exemption [S1], [S6], [S9].

Read a named poll charge on the 1841 Pulaski County, Arkansas, roll as a dated lead to county residence [S323]. Start near image 606 on Family History Library film 2322550 and verify the year and poll heading on the return [S323], [S324]. Arkansas's 1836 constitution limited poll taxes to county purposes [S325]. Verify a county-residence requirement in the applicable law or levy order before using the charge to place the taxpayer there.

On a 1773 Fincastle County delinquent return, log a named entry marked *not found* as a hit on the collector's return [S272]. Look for the name, tally and precinct on the corresponding tithable list [S57]. Treat prior residence and a possible move as leads, following the inference Estes drew from a delinquent entry [S271]. Leave residence and departure dates open on the delinquent entry alone.

To test an upper-age exemption, check the taxpayer's district in the censuses before and after the omission [S218]. Use the documented cutoff to work out what birth dates would put the person within the age band at the last poll assessment and above it at the first inspected miss. Compare that range with the ranges implied by the recorded census ages on their official reference dates [S219]. Keep ageing out provisional when the dates fit, and leave the reason for the omission open when the ranges disagree or the cutoff is unverified.

For an older or infirm taxpayer missing from an early Tennessee roll, test personal exemption before dating a departure, as Estes suggests [S337]. Tennessee's act of 23 October 1799 let the county court exempt a resident from their own poll tax on testimony that they could no longer work. Check whether the law applied in the levy year and look in the first session's minutes for the recorded decision [S339]. Check property assessments separately and leave exemption open if the evidence shows only age or infirmity.

When someone else appears on a land entry for an owner with no poll charge, record who listed the land and record a payer only if the return or a receipt shows payment [S330]. Check each person's age and exemptions against the year's poll rule, including any residence requirement [S61]. If a local resident in the owner's circumstances would have owed a poll, use the missing charge and the representative's entry to test a move against dated evidence of residence elsewhere [S330].

When a poll charge reappears after a gap on a line entered under another person's name, leave the assessed person's survival and whereabouts open [S334]. Look for a receipt or collection entry and record the levy year and payment date separately [S335]. Compare those dates with independent death evidence to test possible payment of arrears after death [S334]. Test wartime absence against dated service evidence [S334], [S336].

When the same pair of names appears on successive land assessments, compare the poll fields and preserve a blank and a recorded zero as distinct observations [S334]. Match the tract descriptions before carrying a holding from one year to the next [S210], [S335]. If the poll charge drops out while a land assessment continues, check whose poll was charged and who was liable in each year. Keep death and removal open [S334].

When a Revolutionary-era Virginia county court discharges a taxpayer from future levies without stating a reason, keep age and infirmity open [S307], [S94]. Compare the order date with independently dated family records to test a proposed age. Leave the birth year open on the discharge alone.

To test a move from the Jersey Settlement, search its Rowan County poll lists and the first Surry County return of 1771 [S173], [S176], [S179], [S180]. Surry was created from Rowan in 1771, and the Jersey Settlement stayed in Rowan [S179], [S180]. Test a Surry hit against the person's prior locality and place the later district or tract on the dated boundary before inferring a move into the part of Surry that became Wilkes [S173], [S179]. Use the first record placing the person at the new residence to bound the latest date of the move.

For the King George–Westmoreland boundary exchange, compare the 1782 Virginia personal-property tax returns for both counties. Use Library of Virginia reel 196 for King George [S358 @2026-12-12] and reel 344 for Westmoreland [S359 @2026-12-12].

Place the documented tract against the line in the 1777 act, which exchanged territory effective 20 March 1778 [S357]. Test whether the boundary change explains a first entry in the receiving county before inferring a move. In later rolls, look for the taxpayer, an entry for the estate and an entry under the possible widow's own name, as in the comparison reported in the Family Locket episode excerpt [S355†], [S356†]. Compare assessed property under equivalent headings and use probate to test whether the entries trace the same household.

To follow an early Pulaski County tract into Lonoke County, match the section, township, range and part of section across the rolls [S411], [S412]. Plot the tract against the boundaries for the assessment years. Check whether it fell into Prairie County when Prairie was formed from Pulaski in 1846 or when Prairie gained more Pulaski territory in 1848. Lonoke was formed from parts of Prairie and Pulaski in 1873 [S414]. Use the tract's jurisdiction for each year to choose the roll and keep residence open on the change of county alone.

For a move out of a federal land-entry tract, use the last date a case-file affidavit puts the claimant in residence there. Keep that date separate from the signing and patent dates [S258], [S259]. Use the first assessment found in the destination county as a lead. Use its date as the latest bound on the move only if the entry or its liability rule puts the taxpayer in residence there [S258].

After finding assessments in a possible destination county, check later returns in the original county and record the beat or district as written. The account reports assessments for J. B. Harris in San Saba County in the early 1880s and later listings in Milam County’s Beat 4 in 1887 and 1890. This guidance is based on the available excerpt. [S443] Use the renewed listing to test a possible return. Check the underlying rolls for the taxpayer match and look for dated residence evidence in both counties before assigning either move.

For an eighteenth-century Antrim Township gap, start with the Cumberland County Archives' *Tax Rates Books* inventory [S252 @2026-12-11]. It identifies the earliest volume as a later transcription and flags the spine label's 1753 as a possible 1758 [S252 @2026-12-11]. Check the internal dates and township headings before assigning a year or logging a miss.

Once the surviving Antrim returns are accounted for, compare any missed years with dated local evidence of wartime displacement, such as the September 1756 petitions and testimony about the upper Cumberland frontier [S247], [S253]. Keep temporary evacuation open alongside permanent departure. Look for an independent record placing the household away or back before dating either event.

When a taxed head disappears and adult children begin appearing on separate lines, compare the earlier head's poll count with each child's later count on comparable returns [S173], [S178]. If the named or otherwise identified polls account for the later total, test whether the former head would still have been liable before discounting residence with a child. Check marriage dates independently before tying separate assessment to a new household. Keep death and co-residence open across any gap in the lists [S173].

For a widow missing from the 1798 Wilkes assessment, check for women assessed on comparable property in the same return and look for the widow in both owner and occupant entries [S173], [S183]. Check whether she still held taxable property. Use marriages, deeds and probate to test remarriage, transfer and death before treating the absence under her prior name as evidence that she died [S173], [S183].

When a widow disappears from a Virginia personal-property series, check what put her on the previous return. Compare the liable polls and property categories for both years [S288], [S292]. A widow listed only for a taxable horse could stay in place after losing her basis for assessment. Leave both residence and ownership of particular goods open on the omission alone.

When a man disappears and a same-surname woman first appears beside the same continuing taxpayer on geographically ordered rolls, compare the property in their entries [S265], [S266]. Test his possible death and her possible widowhood against probate, deeds and other household records. Keep a different same-surname household open as an explanation.

When a colonial Maryland quit-rent entry names the remainderman of a tract, match the tract name and acreage to the will and identify the terms of the life estate [S286]. The proprietary rent rolls tracked possession and quit rent and omitted inheritances [S287]. If the named person could have occupied the tract or paid quit rent before the remainder took effect, leave the life tenant's survival open [S286], [S287].

According to the Family Locket episode excerpt, the names of enslaved people listed with Somerset households can help distinguish same-named people in wills [S200†], [S201]. Compare the tax names with the will clauses naming each recipient. Test the link against the hundred and the sequence of entries around probate. Keep a shared given name as a provisional match [S203], [S207].

When the rolls give counts of enslaved people, compare those counts across years for each same-named taxpayer, following the advice reported in the episode excerpt [S392†]. Compare totals with totals and match age bands before comparing counts from narrower columns [S396]. Use recurring differences to prioritize which tracts or households to check against deeds or probate. Leave identities open on the counts alone.

To link a will to one of several same-named taxpayers, look for the will witnesses in tax lists near the signing date and compare their documented locality with each candidate's district or tract [S265], [S267]. Use a matching group to prioritize a candidate. Test the identification against the will's land description or another independent locator.

When a will identifies a spouse who later heads a Somerset tax household, follow her entries in the same hundred [S201]. If she drops out and a son heads a household there, check his earlier entries and whether identifiable people from her tax household appear with him [S201], [S204]. Use the first inspected absence as a possible upper bound for death only if she was still expected to be listed and the household evidence supports the transition.

When a Somerset tax-list gap points to a possible death, prioritize probate entries near the first expected appearance that is missing. Include the last year listed and extend through later filings. Check inventories and administration accounts even when no will turns up [S201], [S207].

For a gap in Helsinki municipal tax, compare the assessment period and the population covered with the corresponding *henkikirja* before inferring a move or nonpayment. Check whether the taxpayer had a property or business basis for the assessment and verify where the person was registered [S122], [S123].

When declarations were voluntary, keep undeclared earnings open after a miss in the Helsinki municipal roll [S123]. Use the reporting rules in force for the assessment year. For compulsory municipal income declarations, start with the act of 9 April 1919 (43/1919) and check which provisions applied that year [S352].

To test the reach of the Helsinki municipal assessment series, compare the assessed headcount with the city population in table 221, page 276, of the 1905 statistical yearbook (1885–1905). Use the result to scope the list, then check the individual against the liability rule [S123], [S124].

Test the candidates against other records:

- If the family stays on the roll on the same land, favour death in place over removal [S13]. A later *widow* entry [S11], an *estate of* entry [S7], or the tract passing to an administrator or heir, as in the Rusk County sequence, strengthens that reading.
- Probate, court, jury and deed activity: buying or selling land after the gap rules out death in the gap [S7].
- Census presence [S13].
- The next jurisdiction, for a candidate move [S20], [S19].

When a presumed death rests on a census miss, compare the pre-gap tax entries with later runs in the same county, as in the Izard County comparison reported in Dyer's episode [S360†], [S361]. Check for other bearers of the surname in the years inspected and use the tract description or other identifying details to match the taxpayer to a later deed. Keep a rare-surname match provisional until those details agree. To test survival, use the date the person personally signed or acknowledged the deed. An Arkansas deed can be recorded or re-recorded years after signing [S362].

If the tax trail ends and the local probate search yields no record, keep death in place and removal open [S334], [S209]. Record which probate indexes and court series you searched and the years they cover [S209], [S211].

When an undated Virginia personal-property entry still names the former head near the time of probate, use the dated entries in that commissioner's return to bound the possible assessment period. Compare that span with the probate evidence and any documented military-service and discharge dates before assigning the unnamed polls [S288], [S294]. Check the liability rule before excluding someone who was away on service.

When a widow's tax receipt appears in a probate packet, record the levy years, the stated payment date and the submission date in separate fields. Check the roll for who was assessed and leave an unstated payment date open. Allow for payment in arrears before using the receipt to narrow the death interval [S242].

When a taxpayer drops off the roll after a documented land sale, check later court cases in the same jurisdiction before dating a departure [S230]. Date each court action separately from the last tax listing. Use the minutes and case papers to verify any in-person appearance [S231]. Leave residence open on the court entry alone.

When a tax-list gap suggests a move and a court in the proposed destination calls the taxpayer as a witness, copy the witness's stated locality separately from the issuing court's venue [S337]. Check whether the paper calls for an appearance or commissions a deposition elsewhere. North Carolina's 1777 court act provided for taking depositions from witnesses who lived out of state [S338]. Compare any dated service or deposition with records from both places before bounding a move.

When a historical tax trail ends and you have a candidate destination, browse that county's court minutes for road-commissioner orders, following the comparison reported in Elder's post excerpt [S367†] and research report [S368]. Copy the road or precinct and look for the commissioners' report. Date any documented local service separately from the appointment and filing dates [S369]. Compare the last tax listing in the departure county with the earliest documented service in the destination. Use either date as a bound on the move only if the levy rule, the road record or corroborating evidence places the taxpayer in residence there at that date. Look for separate evidence that the household moved too.

When a parent's last tax listing and first record in another jurisdiction leave a gap, compare the children's reported birthplaces and estimated birth years with that interval [S353]. On an 1850 U.S. census return, pair the age in column 4 with the birthplace in column 9 on the child's own line [S354]. Use a birth that falls within the gap to prioritize records in the reported state. Keep the county and the parent's whereabouts open until dated evidence places the parent.

When a mid-nineteenth-century Georgia census gives one of two same-named men a real-estate value, compare both men in the intervening tax digests. Elder's search-result excerpt reports a Burke County comparison that distinguished the man assessed for land from his son, who initially had a poll-only entry [S347†], [S348]. Read the land and poll columns separately and check the capacity in which the tract was returned [S349]. Follow the tract in deeds or probate to resolve ownership.

When a roll names one person *per* another, match the tract by original grantee and other parcel details before linking it to an earlier assessment [S209], [S210]. In the next roll, search under both names and check whether the tract appears under a new name. If both names and the tract are absent from the complete roll, log the first inspected absence after the last listing and leave the disposition open. Check deeds for a transfer and probate final accounts or distribution orders for evidence of settlement [S211].

If an entry suggests that someone acted for the taxpayer and leaves the role unstated, date any proposed in-law connection from a marriage record and check whether dated residence records place the families nearby before the entry [S334], [S210], [S198]. Use that chronology to assess whether the person could have acted for the taxpayer. Leave the role open until a record states it [S334].

When a land entry made on someone else's behalf has a doubtful kinship note, compare the acreage, watercourse and parties with the earlier deed for the tract [S409], [S330]. The readings of the 1819 Lincoln County note differ [S409], [S410]. Keep the literal transcription and the proposed reading separate. Use the deed to test the tract match and leave the relationship open unless the wording or independent evidence establishes it.

To test a same-surname landowner's link to a documented family, compare assessed acreage and watercourses across the same run of rolls, and take post-office areas from contemporary census headings where given [S209], [S210], [S212], [S213]. Check deeds and probate for transfers between known relatives and note who repeatedly acts as administrator, guardian or agent in their tax entries. Look for those same links for the candidate [S209], [S210], [S211]. Weigh separate localities and missing dealings against the proposed link only if the relevant records were inspected and the relationship would make those dealings likely.

When a family account puts a deceased child's birth in Marietta, check a parent's entry in the Love County personal-property roll nearest the birth year. Use the place written beside the taxpayer to test a rural alternative such as Pike [S171], [S156]. Locate both places on the Gainesville sheet [S172]. Use the taxpayer's dated locality to choose which birth or baptism records to search and keep the child's birthplace open on the tax entry alone.

Bound a change by the last inspected roll on one side and the first inspected roll on the other [S18], [S20]. Two consecutive inspected annual rolls give an interval of about a year. Missing or uninspected years widen it. A Rhode Island-to-New York move was reportedly narrowed using monthly town lists [S20]. Use a month-level interval only if your series register identifies the two inspected monthly rolls and their actual dates.

If the SAY shows a change of head, record separate runs of headship by year and follow the same holding into the next volume to check whether the former head returns [S132]. Read the year in the column heading. Use the ink colour as a lead to the source series and consult the volume's colour key where available. Verify each change in the underlying annual return and mark uninspected years in the series register [S130].

A son's first entry as a separate taxpayer is a bounded clue to his coming of age or to a separate household [S18]. It is not an exact birthday. If you estimate a birth year from a liability age, give a range and cite the specific rule you used [S8]. Without a documented age band, give no estimate. Same-surname men taxed next to an older householder are only candidate sons. Send them, and every identity question, to [evidence/proof judgment](evidence-proof-judgment.md).

In the Somerset lists, a young man's first listing as a dependent under a continuing head may mark the minimum taxable age [S201], [S205]. Compare the same household in the preceding complete return. Test arrival from another household and earlier omission [S203]. If reaching the threshold explains the change, subtract the applicable age from both enumeration dates to bound the birth.

When a dated Somerset entry establishes the person's liability, carry its minimum age forward to the later date, following the advice reported in the episode excerpt [S392†], [S205]. Add the elapsed whole years between the two dates. If either date is known only by year, carry forward the latest possible birth year and leave the exact age open.

When a tithable count rises across Virginia's 1808 gap, compare the same household in the last comparable return before the gap. Washington County's 1809 abstracts give the male tithable threshold as 16 [S31], [S292]. If the increase reflects someone reaching that threshold, subtract 16 years from both assessment dates to bound the birth. Use year-level bounds if either date is unstated. Keep 1808 inside the possible qualification interval [S288], [S291].

When more than one son could explain the rise in tithables, compare each candidate's documented birth range with the range implied by the tax cutoff [S288]. Use an intervening census's age bands as constraints, as in the 1810 federal schedule [S293]. Require independent household evidence to assign the poll to a son and separate evidence to date a death.

Before treating a county hit in *The 1787 Census of Virginia* as the only candidate, use volume 3 to collect same-name entries across the compilation [S83], [S87]. Compare their county, actual roll year and entry fields. Limit any uniqueness conclusion to the lists the compilation covers.

Where a list names a head of household and counts the taxables under him, track the count as well as the names. On Virginia and North Carolina tithable lists, the person responsible for a family's tax was listed with the names or the number of the taxable persons for whom he paid, sons over 16 among them, while a free male of 21 or over was responsible for his own tax and should be listed separately [S45]. A rise in the head's count is therefore a second bounded clue that a son may have reached the lower taxable age, before his own entry appears [S43], [S45]. Record both changes as intervals against the age band documented for that place and year.

When a man's first separate line coincides with a drop of one in the taxable-person count under a nearby same-surname head, test whether the man was counted there earlier [S265], [S266]. Check that the columns cover the same liability and test whether someone else left the tally. If the evidence ties an earlier rise in that count to this man reaching the documented age threshold, use that earlier interval to bound his birth. Keep the relationship to the head provisional.

To find candidate fathers for a man whose parents are unknown, list every taxpayer with his surname or a variant in the place where he came of age, over a run of years around his first appearance [S38]. On Kentucky lists, a son who had turned 21 was usually listed with his father [S46]. Treat each older same-surname man only as a candidate, and test him in other records.

On Virginia personal-property lists from the May 1783 act (in force 1 July 1783) to the 1793 change, do not read a first listing as age 21 without checking that county's practice, because county courts could still list free male tithables aged 16–21 for county or parish levies [S26], [S33]. The Library of Virginia gives 21 as the taxable age for 1782–1787, with counties able to tax everyone over 16, and 16 as the taxable age statewide from 1793, so from that year test a first listing against 16, with no county-by-county inquiry [S31].

### Danish tax gaps, possession and presence

Use dated testimony to distinguish vacancy, nonuse, occupied hardship and a separate liability rule. Match the holding, any share, the current or former occupier and the charge. The Jerslev abstracts distinguish the Bondesholt fire and Rosbak livestock loss from Stenum's vacant and impoverished occupied shares and Hellumlund's reported vacancy [S428] [S421]. In Sabro on 19 September 1661, separate the reported district oat shortfall from the farms reported vacant [S441]. In Voer on 11 and 18 April 1656, distinguish reported vacancies, farms keeping riders and farms serving Serridslevgård [S419]. Keep a mill's cited period of disuse and tax gap separate from the farmer's circumstances, as at Loverstrup. At Kirkekrogen, compare the witness's earlier term as churchwarden and report of continuing nonuse with the half-tønde hartkorn assessment and reported absence of church revenue. Leave precise changes in occupancy and formal relief open pending separate evidence [S439] [S421].

For a harvest adjustment, match the inspection to the *jordebog* by holding. The 1661 Rye determination distinguishes the assessment at that date from other arrears the commissioners said should be excused [S420]. For successive occupiers, compare the dates of possession, charge period and prior judgment or payment. In the Ballebo abstract of 14 March 1668, the defendant dated the charge before his use of his father's farm and the court ordered the balance paid for lack of proof of payment on the earlier judgment. In the 4 December 1685 Serridslevgård case the predecessor's share was asserted and the order calls for receipts and reconciliation [S419].

Attribute presence or absence to the speaker and the stated time span. On 22 March 1677 in Århus, Peder Nielsen Brandt claimed that his brother Jens had had no abode there for a year and a half [S437]. In the September 1684 Rye testimony, keep the twins separate, preserve the relative timing and the father's reported departure with Jens, and follow the six-week adjournment before dating a move [S420]. For the Ørum travel-money proceeding on 13 September 1666, find the assessments for the Copenhagen journey and use a journey or expense record to identify whoever went. Keep the 6 September enforcement reference to the 1662 action separate [S421].

## 7. Close with a tax-series packet

Return:

- the series register (jurisdiction × tax type × year × status), with the arrangement you found and any index coverage limits
- the cited liability scope for each year, or "not determined"
- the per-entry rows with literal fields and capacity notations
- the interval list, with competing explanations and the records that test them
- neighbour or relative candidates, labelled with the list order they rest on
- follow-up leads: deeds, probate, delinquent lists, uninspected years, the next jurisdiction

Do not turn an interval into a death date, move date or birth date in the packet.

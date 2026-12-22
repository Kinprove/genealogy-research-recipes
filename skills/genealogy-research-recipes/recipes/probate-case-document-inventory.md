---
id: "probate-case-document-inventory"
title: "Inventory the documents of a probate case"
summary: "Recover every document behind a probate index, will or bond and list them as a case inventory with open leads."
kind: "records"
scope: {"platforms": [], "tasks": ["probate record series, references to other documents, later actions, non-will proceedings, Swedish court-copy versus heirs-original and poverty-certificate checks, reverse searches from a guardian to wards, or an estate search that stopped at the first useful document."]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "PROBATE-CASE-DOCUMENT-INVENTORY-01", "text": "Keep a case inventory and a queue of unresolved references, so finding one useful document does not silently finish the estate search."}]
handoff: ["court-case-file-recovery", "evidence-proof-judgment", "land-index-book-series-recovery"]
checked: null
checked_basis: null
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "request"], "contact": ["contact"]}
router: {"section": "Records by type", "group": "Land, tax, probate and directories", "order": 3770}
---

# Recipe: Inventory the documents of a probate case

## Contents

- Goal
- Before starting
- 1\. Establish the case and its record-series scope
- 2\. Resolve every discovered reference into its own inventory row
- 3\. Search for later and non-will parts of the proceeding
- 4\. Reconcile retrieval coverage and hand off interpretation
- Optional: recover a reported opinion about the estate
- Optional: recover copied proceedings from an appeal
- Prompt pattern

## Goal

Recover the available documents behind a probate index, will or administrator's bond.
Keep a case inventory and a queue of unresolved references, so finding one useful document
does not silently finish the estate search.

## Before starting

Record the deceased person's supported names, approximate death date, residences and known
property locations. Keep competing same-named people separate. Determine the relevant court,
record series and present custodian from the historical locality's descriptions or finding aids;
do not assume that a death location, an heir's residence or today's court name decides jurisdiction.

Use the existing platform workflow for opening an image-only volume and distinguishing printed
pages from viewer image numbers. This recipe manages the documents and references across volumes.

## 1. Establish the case and its record-series scope

1. Save the locator and image of the starting index, will, bond or estate entry.
2. Record the name and identifying context, the court/jurisdiction stated, the case or estate
   number when supplied, and the document and recording dates actually present.
3. List the probate-related series available for that court and period. A surviving will book,
   administration docket, probate journal and loose case file are different retrieval targets.
4. Identify the present custodian for each relevant series. Records may have moved from their
   original court to an archive or another repository.
5. If the person owned property elsewhere, inspect that locality's probate descriptions for a
   related proceeding. Add a candidate case only with its own locator and identity check;
   do not presume an ancillary proceeding must exist. [S1, S2]

**Artifact:** A case register: case ID, deceased name, identifying context, court/time,
case number, candidate related cases, relevant series, coverage and present custodian.

**Check:** A collection title or same name is not a case link. Record the stated connection
between a related proceeding and the principal case, or leave that connection unresolved.

Do not expect a pre-1900 U.S. probate file to give the death date: the court needed to know that the person was dead, not when, so the record may give no date or only "on or about" a date [S68]. Probate records are inconsistent about death dates, and an index can carry a date that the record itself lacks [S69]. Enter a stated date with its wording. Otherwise bound the death by the earliest court action that requires it, such as the petition to open the estate or the will's proving, and not by the witnesses' testimony, which in some areas was taken when the will was written [S69].

When an Ancestry index labels a date as probate, check it against the will's signing date and the court's proof entry before using it as a death bound. Estes reports a Berkeley County entry that gave the signing date in the probate field [S384].

For an older Tasmanian estate, search the Tasmanian Names Index for the will or administration and check the post-1989 AD960 finding aids for later wills [S144 @2026-11-22]. If MyHeritage’s *Australia, Tasmania Wills and Letters of Administration* gives an implied death year, record it as the indexer’s inference from the will date [S143 @2026-11-22]. Record the name and indexed year. Open the linked image and identify which date is the will’s signing and which is its proving or other recorded action.

When a War of 1812 bounty-land warrant is followed by census misses, search for the veteran’s estate in the last supported residence and other independently supported venues. Look for heirs and an executor or administrator [S127]. Check the warrant application for who applied and where. Widows and heirs could apply, so keep the warrant date and census misses as search leads and establish any death bounds from other evidence [S128].

When a colonial Maryland will gives both dates, use the signing date as the lower bound and the date the will was proved as the upper bound, as the presenter demonstrates in the only available excerpt on those dates [S100], [S101]. Record the interval as on or after signing and on or before probate. Keep any independently supported tighter bound.

When two colonial Maryland wills were proved on the same day, give each testator a separate death interval [S311] [S312]. If a deed places either testator alive after signing the will, use the deed's execution date as that person's later lower bound. Record the clerk's recording date separately [S314]. Leave the order of deaths open when the intervals overlap and no independent evidence establishes the order.

When a colonial Maryland will names the testator's wife as executor, record the nomination at the will date [S311] [S312]. Check the proving entry and look for the executor's oath or letters testamentary [S313]. Use a dated act she performed to establish survival to that date. Leave her survival to probate open if the will merely names her.

Read *nunc.* in the *Maryland Calendar of Wills* as a label for a spoken will [S253] [S254]. Retrieve the recorded declaration and look for the witnesses' account of when it was spoken. Use any stated declaration date as the lower bound for death and record the proving date separately [S255]. Leave the lower bound open when the declaration date is unknown.

If the expected court yields no case, do not report "no probate". Widen the search as a logged
set of candidate courts and years. Include the residence and place-of-death courts when they
differ, adjoining counties, and a court where heirs lived. Extend the years well past the death,
because heirs might not file until something later, such as a land sale, required it. Each venue
is only a search target. A hit there still needs its own locator and identity check, and none of
these places establishes jurisdiction. The
[Tanner probate-finding segment](https://www.youtube.com/watch?v=oZiYbKNvxJY) and
[later talks](https://www.youtube.com/watch?v=Yt91gmZt8sE) motivate this list. They supply no
jurisdiction rule or fixed time span for any state or period. [S1, S14]

**Privacy gate:** <!-- privacy-gate: contact --> The email gives Love County Court Clerk staff the historical decedent's name, death year and search range plus the researcher's reply address. Apply the privacy gate in `SKILL.md` before sending.

For an early twentieth-century Love County, Oklahoma, estate, email the Court Clerk before visiting [S331 @2026-12-12]. Ask whether staff can check the historical will and probate indexes from the decedent's death year through a stated end year [S330 @2026-12-12]. Log the name, indexes and years staff actually checked.

**Privacy gate:** <!-- privacy-gate: contact --> The follow-up gives Love County Court Clerk staff the deceased spouse's name, death year and search range plus the researcher's reply address. Apply the privacy gate in `SKILL.md` before sending.

If the search misses and the surviving spouse is known to be deceased, ask for a separate search under the spouse's name from that spouse's own death year through a stated end year [S330]. Log the scope and outcome separately.

For a mid-nineteenth-century Dallas County, Texas, landowner, browse the filmed probate packet index listed by the Dallas Genealogical Society. Use the packet number from the index and the society's reel list to locate a hit [S245 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The full-text query sends the decedent's name and any entered place or date filters to FamilySearch. Use only the historical subject's details and apply the privacy gate in `SKILL.md` before submitting.

Run a FamilySearch Full-Text Search in available Dallas County probate and court records for the decedent when the packet index misses [S244 @2026-12-11] [S246 @2026-12-11] [S247 @2026-12-11]. Browse relevant court volumes outside the tool's coverage and record the series and years searched.

Browse Dallas County's grantor and grantee deed indexes from the earliest plausible year of death into later years [S244 @2026-12-11] [S248 @2026-12-11]. Follow any entry tied to the estate to the recorded deed and log the deed search separately from the court search.

Search a former county when a deed, lawsuit or other record places an unresolved asset there. In one case a Maryland estate opened ten years after the man died in Ohio to receive a court settlement [S94]. A proceeding for assets outside the state of domicile may be an ancillary administration [S95]. Enter it as a separate case with its own court, locator and identity check.

Before reporting a woman's death or estate record missing, look for a late last marriage and search under that husband's surname as well as the name she had with her children's father. Neill calls the last husband's surname crucial to finding a woman's death and estate settlement [S88]; widowed and divorced women often kept a prior husband's surname unless they remarried [S89].

Treat names on a case wrapper as a finding aid, not an exhaustive person index. When
independently supported locality, family and time context justifies inspecting that case,
define the internal packet scope rather than restricting it to wrapper-name matches.
Inspect the available documents within that scope, recording the actual person/event
each concerns and the extent still uninspected. [Historical demonstration](https://www.youtube.com/watch?v=1FEjeMA41eg).

When a historical decedent usually appears with initials, inspect the estate packet’s folder cover if it was imaged [S277] [S278] [S279]. Record any spelled-out middle name with the cover’s image locator. Browse the local deed indexes and read matching deeds for an independently recorded full name [S277]. Check the deed’s dates, locality and other identifiers before accepting the expansion.

Before treating a digitized folder or first volume as the whole case, find out how that court
filed estate papers. It may have kept one file per estate, split papers by party or claimant
under a case number, or recorded documents chronologically into general books as they arrived.
In split or chronological systems, take the docket or register's document list as targets and
search later volumes across the case's active years.
[Tanner's filing-system discussion](https://www.youtube.com/watch?v=FB2SNEW3hC0) and
[court-records example](https://www.youtube.com/watch?v=JrcVzlwtnuQ) motivate this step. The
system must be established for each court and period; neither source documents the filing system
of a specific court. [S5]

Browse the county will book even when the person died intestate: in some U.S. areas, particularly before the Civil War, it also recorded inventories, appointments of administrators and executors, sale accounts and lists of disbursements [S84], [S86].

For a Virginia estate, search the Library of Virginia’s Wills and Estate Records Index. It covers 1633–1800 for fifty-one counties and cities, including wills, inventories, sales and some order-book entries [S86 @2026-11-14]. Then check the county court’s order or minute books, where orders may preserve information from lost loose papers [S87 @2026-11-14]. For an eighteenth-century will, use the book and folio to locate related orders and establish which loose papers actually survive before reporting a missing case file [S85 @2026-11-14].

For a will filed in Berkeley County while it was part of Virginia [S387 @2026-12-12], look under West Virginia in Ancestry's statewide wills and probate collection [S384 @2026-12-12] [S386 @2026-12-12]. Check which Berkeley County will books your account lists and choose by recording date. For a late eighteenth-century search on microfilm, the Library of Virginia lists Will Books 1 and 2 (1772–1796) on reel 55 [S385 @2026-12-12]. Keep the historical filing jurisdiction in the inventory.

For a Westmoreland County, Virginia, inventory or settlement recorded in 1776–1790, browse *Records & Inventories* No. 6 on Library of Virginia reel 34 [S358 @2026-12-12]. Use Family History Library film `34263` as a second locator [S357 @2026-12-12]. If you encounter the *Deeds and Wills* label reported in the supplied interview excerpt [S356† @2026-12-12], confirm the volume from its filmed title page. Browse the entries if the volume index misses [S357 @2026-12-12].

For a Prince George County, Virginia, will admitted to probate in 1724–1728, start in the mixed deed and will records [S325 @2026-12-12] [S327 @2026-12-12]. Use FamilySearch Image Group `007645713` as the digital locator [S325 @2026-12-12] [S328 @2026-12-12]. For microfilm, use the Library of Virginia’s *Deeds, Etc., 1713–1728*, part 3, pp. 721–1116, on reel 2 [S326 @2026-12-12].

For a Highland County, Virginia, estate from 1847 through 1858, look for wills in Inventories and Appraisements 1, 1847–1858, on reel 4. Browse beyond its incomplete index. Will Book 2 begins in 1859, the boundary noted within the available excerpt [S122 @2026-11-20]. Search County Court Order Book 1, 1847–1858, on reel 6 for related orders [S123 @2026-11-20].

For an Ohio estate, search the county Court of Common Pleas series before the 1851–1852 transition and the county Probate Court series after it [S110], [S112]. Search both around the transition. The 1851 Ohio Constitution provided for the existing probate papers and proceedings to pass from Common Pleas to the new Probate Courts [S111]. Use the county archival inventory to locate each series by its original court and dates.

For an Ohio will or estate through 1850, use Carol Willsey Bell’s *Ohio Wills and Estates to 1850: An Index*, reprinted by Clearfield in 2012 [S110], [S115]. Record the entry’s year, county, record type and original source, then queue that source. Use the index’s county holdings notes to assess a miss.

For digitized Ohio records, browse FamilySearch’s *Ohio, Probate Records, 1789–1996* and its county catalog listings for will books, estate journals and guardianship records [S110 @2026-11-20], [S113 @2026-11-20]. Check Ancestry Library Edition’s *Ohio, U.S., Wills and Probate Records, 1786–1998* as a second route [S114 @2026-11-20]. Record the county, series and years actually searched on each platform. A statewide title’s dates do not establish coverage of an individual county or series.

In Stark County, Ohio, if you find a hit in MyHeritage’s *Ohio, Stark County Probate Court Registrations*, retain the parties, residence, dates and case details actually given as index leads [S145 @2026-11-22]. For an early case, search the county’s Administration Records Index from 1809 and its Common Pleas journals through 1852. Search the Probate Court journals from 1852 [S147 @2026-11-22]. Keep the court named in the original entry with the case row.

For a historical Casey County, Kentucky, estate, check the Kentucky Department for Libraries and Archives’ county holdings list for Casey before selecting a will, inventory or guardianship series [S148 @2026-11-22] [S149 @2026-11-22]. Keep the county court file and the state archive’s microfilm coverage as separate retrieval targets.

For an early Davidson County, Tennessee, estate, browse Davidson in FamilySearch’s *Tennessee, Probate Court Books, 1795–1927* [S370 @2026-12-12]. Check the index of each will book covering the relevant years [S367 @2026-12-12] [S368 @2026-12-12]. For microfilm, use the Tennessee State Library and Archives probate listing. Volumes 1–4 (1784–1816) are on roll `427`, volume 7 (1816–1821) on roll `428`, volumes 8–9 (1821–1832) on roll `429`, and volumes 10–11 (1832–1840) on roll `430` [S369 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Davidson County query sends the historical decedent’s name and any entered place or date filters to Ancestry. Apply the privacy gate in `SKILL.md` before submitting.

Run a Davidson County name search for the historical decedent in Ancestry’s *Tennessee, Wills and Probate Records, 1779–2008* if you have access [S367 @2026-12-12] [S372 @2026-12-12]. Log this search separately from the will-book index searches.

Browse Davidson separately in FamilySearch’s *Tennessee, Probate Court Files, 1795–1955* [S371 @2026-12-12]. Where the will files are grouped by surname range, select each range covering a supported surname and log the images actually inspected [S367 @2026-12-12] [S368 @2026-12-12]. A will-book index miss leaves the file images unsearched.

For a death in England or Wales from 1858 onward, use GOV.UK’s probate search [S116 @2026-11-20], [S117 @2026-11-20]. For the older calendars (1858–1996), look under the year of the grant and check later years when the death-year search misses. Search for administration grants as well as probate grants when a will is missing. Record the grant type as given and distinguish an administration with will annexed from an administration grant without a will.

When an England or Wales will names an executor who may be living, follow the [Living people rule](../SKILL.md#living-people) and work from the user’s supplied materials. Record the nomination and any kinship the will states [S339]. If an address is needed for the family-history question, record it as a dated statement from the will [S338]. Leave present whereabouts and unstated kinship unresolved.

**Privacy gate:** <!-- privacy-gate: contact --> The inquiry gives the filing court’s registry staff the historical decedent’s name, death date and locality, any known case number and the researcher’s reply address. Apply the privacy gate in `SKILL.md` before sending. Keep relatives’ details out of the initial inquiry.

To locate an early twentieth-century judicial estate inventory (*inventário*) in the interior of São Paulo, start from the civil death entry if available, following the advice reported in the supplied transcript [S340† @2026-12-12]. Use it to identify the decedent and date the search. Contact the filing court’s registry (*cartório judicial*) to confirm who holds the file [S341 @2026-12-12]. In the same inquiry, ask whether an inventory list covers the court and years and whether the file can be consulted at the counter. Record any case number or transfer reference the registry supplies.

For Taubaté, use the municipal archive’s *Índice de Inventários e Testamentos* for the relevant *Ofício* [S342 @2026-12-12]. Check which edition you have. The online revised edition covers the *2º Ofício* from 1649 to 1799 [S343 @2026-12-12]. Use a matching entry’s date and locator to identify the file in the corresponding fonds. Confirm survival separately.

For files still in the São Paulo courts, check the consultation status before arranging a visit. Article 157 permits public counter inspection of files free of judicial secrecy [S344 @2026-12-12]. Article 158 governs temporary withdrawal for copying by eligible lawyers and law interns [S344 @2026-12-12]. If the file is under *segredo de justiça*, log the stated restriction and leave retrieval pending until eligibility is confirmed.

For images of a Sumter, South Carolina, estate, look for Sumter Estate Records, 1784–1960, within Ancestry’s statewide South Carolina, U.S., Wills and Probate Records, 1670–1980 [S98 @2026-11-18], [S99 @2026-11-18]. Use the county series and any known bundle or package to locate the papers. Use the county series dates when reporting coverage.

For a death in Russia in the late Soviet period or later, search the public notarial
inheritance-case registry by full name. Enter each hit as a candidate case row: death date, case
number and year, the opening notary or state notary office, and the notarial chamber named for
further enquiry. Keep same-name hits as separate candidates. An entry may give no birth date or
only an uncertain one, so confirm identity from independent sources before linking it. Examples in
a [descendant-search thread](https://rodgersforum.borda.ru/?1-2-0-00001643-000-0-0-1734245901=)
and a [wartime-relatives thread](https://rodgersforum.borda.ru/?1-23-0-00000042-000-0-0-1730531911=)
motivate this. An entry does not name heirs or show the file's contents. Neither thread shows the
file being opened, the registry's starting year, or what a missing entry means. [S16]

For a Dutch will whose notary or date is unknown, Hoitink describes a historical Central Last
Wills Register filed by the testator's birth year. Where the inventory confirms that register
and arrangement, take a matching entry's notary, notary's place, will date and number to the
notarial series. She also describes a death-duty file as a will locator, reached where applicable
through its contemporary `table V-bis`; follow the will's notary/date/place reference actually
given in that file. [S19]

For a Pennsylvania estate, search two sets of county series, even after a will is found. Wills, administration papers, will books, administration dockets and their indexes belong to the Register of Wills; real-estate divisions, the audit of accounts and the property and care of minor heirs belong to the Orphans' Court, which also appointed guardians and oversaw partition and distribution [S21 @2026-11-12], [S39 @2026-11-12]. In the State Archives' microfilm list, a county's will books, estate indexes and Orphans' Court dockets can sit under one office heading, the Register of Wills and Clerk of the Orphans' Court, and state law lets smaller counties consolidate these elected offices [S40 @2026-11-12]. One office can therefore hold both sets; search each series' own index or docket instead of treating the will index as covering the Orphans' Court.

When a Pennsylvania index entry gives only a book and page, take them to FamilySearch's Pennsylvania, Probate Records, 1683-1994, which is browsed by county and volume through waypoints rather than searched by name [S41 @2026-11-12], [S42 @2026-11-12]. Open the named volume, go to the cited page, and record the image number separately [S21 @2026-11-12]. Do not stop at an index entry in Ancestry's Pennsylvania, U.S., Wills and Probate Records, 1683-1993, and do not read a missing image there as a lost record: that collection has searchable indexes, and not every entry has an image [S21 @2026-11-12], [S42 @2026-11-12].

When no will survives for a colonial Maryland ancestor, search the court records [S56], and route them by date. Orphans' courts, each served by a register of wills, were first created under the Acts of 1777, so do not look for one earlier [S59]. The Provincial Court heard testamentary and guardianship cases until the Prerogative Court was established and guardianship passed to the county courts [S57]. From 1692 a deputy commissary in each county took probate, recorded each will, inventory and account in his own books and sent the papers to the Prerogative Office to be recorded again [S58].

For an item in the parallel colonial Maryland probate series, check the surviving county and central books separately. Maryland State Archives’ SE4 description notes that an instrument may appear in only one set. Its description of duplication excepts Anne Arundel County probate records and the Prerogative Court Proceedings. For either exception, verify the appropriate series and coverage separately [S413 @2026-12-20].

### Follow a county-stamped Maryland probate citation

Start with the colonial records on the Maryland State Archives’ main probate page. For an Index 1 card stamped “county,” match the county, record type and year in the *Pre-1778 County Records* guide and follow the citation in the listed series. For Anne Arundel County, follow the referral to the Prerogative Court under *1777 and Earlier*. If the guide omits the county, check *Counties: Important Dates* for documented losses and leave the survival of the specific book and any provincial copy open. [S414 @2026-12-21]

Check access for the specific series. The guide lists Baltimore County wills, 1666–1777 (CM188), on Archives searchroom computers and Cecil County wills, 1675–1777, series C646, for consultation through the circulation desk. [S414 @2026-12-21]

**Privacy gate:** <!-- privacy-gate: contact --> The inquiry gives the Maryland archive’s circulation-desk archivists only the county, record type and year range. Confirm the destination, access and that the reply is limited to series coverage. Keep names and other personal details local. Clear all identifying data before disclosure and separately obtain permission from any living person whose information would be shared. Keep the work local if the destination, reply scope, access or permissions cannot be verified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

If the record remains unlocated, after obtaining the user’s approval for the exact inquiry and clearing the checkpoint, ask the Maryland State Archives’ circulation-desk archivists which series cover the county, record type and years sought. [S414 @2026-12-21]

Route a Maryland will by its probate date, as the presenter suggests in the only available excerpt on the transition [S100]. Search the Prerogative Court’s will series and the relevant surviving county series for probate before the 1777 transfer. Search the county Register of Wills series for probate after the transfer. Search both if the probate date is uncertain around the transition [S101].

For a Maryland Prerogative Court will cited by liber and page, use the page range in the Maryland State Archives’ S538 catalogue to select the part. For liber 29, choose S538-42 for pp. 1–276 and S538-43 for pp. 277–562. Open the cited page, verify the entry, and cite it as a recorded copy [S412].

Check the Maryland State Archives’ online Huntington Collection microfilm (TE1) for the cited Prerogative Court series and volume. Coverage varies by series. If you cannot locate the volume there, check its series catalogue for a direct image link. Verify access, the volume heading and the cited page before resolving the reference. [S101 @2026-12-20]

Record the exact S538 item and its catalogue description. The Archives describes the first two volumes as wills transcribed from other sources. Use the volume heading and entry to identify the version you consulted. Record the will date separately from any documented recording or transcription date, and leave the copy date open if the entry gives none. [S412]

For a Prerogative Court inventory, choose the series first with [Find a recorded Prerogative Court inventory](#find-a-recorded-prerogative-court-inventory). For a citation in the S534 *Inventories* series, match both book and page to the S534 catalogue row. For book 60, use S534-60 for pp. 1–376 and S534-61 for pp. 377–744. For book 40, p. 221, inspect both pages labelled 221 in S534-40. Match the estate and record the page label and image locator separately. Leave the reference open if you cannot inspect the relevant pages. [S415 @2026-12-20]

For a Maryland estate after the transfer, use the Register of Wills series for the filing county or Baltimore City, even when the matter went before the Orphans’ Court (the courthouse lead from the available excerpt [S129 @2026-11-21]). The Register keeps the proceedings as clerk to the Orphans’ Court, which decides probate disputes [S130 @2026-11-21]. For historical records, use the Maryland State Archives’ county probate guide to check the series, years and access location [S131 @2026-11-21].

### Other jurisdiction and court searches

For a New Hampshire estate before 1771, search the provincial probate records, not a county court. Probate from 1636 to 1771 was filed at Exeter and Portsmouth, and the colonial probate files are now at the New Hampshire State Archives [S60 @2026-11-14], [S61 @2026-11-14]. Counties were created in 1769, but the provincial probate period runs to 1771 [S61 @2026-11-14]. For a town near the Massachusetts border, also search the Massachusetts county probate records [S61 @2026-11-14].

For a Middlesex County, Massachusetts, estate or guardianship in the First Series (1648–1871), browse American Ancestors’ *Middlesex County, MA: Probate File Papers, 1648–1871* [S346 @2026-12-12] [S347 @2026-12-12]. Use the case number to choose the volume whose range contains it and give each appointment, bond, appraisal or settlement paper found its own inventory row [S25 @2026-12-12]. Keep the county index and the docket and record books as separate retrieval targets [S346 @2026-12-12].

For Connecticut, search by probate district, not by town or county [S60 @2026-11-14]. Look the town up in the Connecticut State Library's Probate Districts by Town guide, which gives the district or districts the town belonged to at different times [S62 @2026-11-14]. A district created later out of another does not hold the earlier estates: Colchester's district was created in 1832 out of East Haddam, so an earlier Colchester estate is in the East Haddam district [S63 @2026-11-14]. Repeat the check for the parent district's own creation date. Connecticut probate courts also handled guardianships, adoptions and conservatorships, so search the same district for them [S62 @2026-11-14].

For Connecticut estate papers, use the two index routes from the available excerpt [S118 @2026-11-20]. Check the district and years in the State Library’s Probate Estate Papers Index coverage list. Use the surname-arranged cards to identify the district and listed packet contents, and check the Godard Digest by district and name for papers in that inventory [S119 @2026-11-20]. If a district or year falls outside the index, check the district finding aid and the successor probate court’s holdings before calling the papers missing [S62 @2026-11-20], [S120 @2026-11-20].

Search Connecticut’s estate papers and probate record volumes separately, following the distinction from the available excerpt [S118]. Check the volume’s own index and browse by court date for orders when the loose papers are incomplete [S62]. Inventory any order with no corresponding loose paper as a record-volume entry. Check the packet for supporting papers when the volume gives only the court’s record of the proceeding.

For a historical Danbury District estate, check for the district’s loose probate packets in Ancestry’s *Connecticut, U.S., Wills and Probate Records, 1609–1999* [S298 @2026-12-12] [S299 @2026-12-12]. Open the will image in the matching packet and record which children it names. Use the packet series and years browsed when reporting coverage. If the packet is unavailable online, check Rutgers University Libraries’ Danbury packet microfilms, listed alphabetically for 1756–1880 under `ALEX M/FILM 2677` [S300 @2026-12-12].

For an original Connecticut will that was filed but never admitted to probate, check the holdings of the probate court serving the district and the Probate Records Center. The transfer rule for files closed before July 1976 excludes such originals from State Library transfers and allows transfer to the Probate Records Center [S120 @2026-11-20]. A search of the transferred estate papers alone leaves that original unresolved.

For a Connecticut estate before the separate probate courts were established in 1698, check the court that served the locality at the time. Where the County Court handled probate, use the State Archives’ Record Group 003 finding aid to locate the county’s bound proceedings and files. Search for orders on administration, guardianship and distribution even when no will turns up. Follow references to separately recorded wills and inventories into the probate volumes and check Record Group 004 for those records [S121 @2026-11-20]. The County Court and probate-volume search comes from the available excerpt on early court records [S118 @2026-11-20].

For a Helsinki estate, use the City Archives’ alphabetical inventory index for 1809–1898 and take the number from the name entry [S180 @2026-11-22]. For deaths in the 1890s, use the cross-archive lookup from the available excerpt in each article [S178 @2026-11-22] [S179 @2026-11-22]. For inventories from 1679–1762 or 1764–1880, start with the City Archives. For inventories from 1881, start in the National Archives’ *Helsingin raastuvanoikeus*, series **E Saapuneet asiakirjat → Ec Perukirjat** in Astia. When the city index misses or falls outside the period, check Ao diaries and lists for 1808–1929 or the Ap card index for 1929–1960 [S180 @2026-11-22] [S181 @2026-11-22]. For 1679–1808, use Birger Åkerman’s printed *Bouppteckningar i Helsingfors stad 1679–1808* [S180 @2026-11-22]. Keep its entry number with any heir’s stated age, occupation or residence, following the example from the available excerpt, and trace it to the archive record [S189 @2026-11-22].

When a nineteenth-century Helsinki inventory remains missing after checking the relevant series and years, look for a contemporary newspaper report that an inventory was deemed unnecessary or was never made [S345] [S180]. Record any explicit statement as the newspaper's account with its issue date and locator. Leave production unresolved when the evidence consists only of unsuccessful searches.

When the filing court for an early twentieth-century Helsinki inventory is uncertain, browse Digihakemisto for archive names beginning with `Helsingin` and open the candidate *perukirjat* series [S195 @2026-11-23] [S196 @2026-11-23]. Keep *Helsingin raastuvanoikeus* (`Ec`) and *Helsingin tuomiokunta* (`Ec1 Helsingin käräjäkunnan perukirjat`) as separate candidates [S181 @2026-11-23] [S197 @2026-11-23]. Use the deceased's last historical home locality to check the court's jurisdiction, then verify the creator, series and inventory year in Astia before selecting a volume [S198 @2026-11-23].

For a historical Loviisa city-court inventory, browse *Loviisan raastuvanoikeuden arkisto* in Digihakemisto and choose the volume by year under `L`, *Loviisan raastuvanoikeuden digitoidut perukirjat* [S382 @2026-12-12]. Look for the decedent in the volume's contributed image descriptions (*Kuvaus*) [S381 @2026-12-12] [S383 @2026-12-12]. Take a matching entry's segment number (*Jakso*) through the volume's Astia link and verify the inventory on the image [S382 @2026-12-12] [S383 @2026-12-12]. Browse the volume's images if the descriptions are blank or omit the name.

For a Finnish noble estate before 1868, check the court of appeal that served the decedent’s last residence [S198 @2026-12-12]. For an 1806 inventory filed at Turku, open the Finna record for *Turun hovioikeuden arkisto*, `Ecm:1 Aatelin perukirjat`, catalogued as 1774–1828 [S379 @2026-12-12] [S380 @2026-12-12]. Check the inventory heading and date, and record its image or segment locator. Use the catalogue date span to select the volume and verify coverage for the particular year.

### Swedish absent probate: separate production from surviving copies

When an expected *bouppteckning* is absent, carry the supported name forms, death date,
residence and verified court coverage into the existing case register. Keep four questions
separate: was an inventory made, was a court copy filed, does a copy survive, and does the
searched index or image set expose it? A legal expectation alone answers none of them. [S24]

For a mid-nineteenth-century Swedish estate, start by looking for an inventory made within three months of death, following the advice reported in the supplied transcript [S350†]. Under chapter 9 of the 1734 Inheritance Code, the judge could set a later date if the estate could not be inventoried in time and the matter was brought before the court [S351]. Continue the filing search into later court volumes, including the next sitting of the rural district court (*häradsrätt*) after the inventory was made [S351] [S352]. Record the inventory and filing dates separately. Leave a postponement unconfirmed until a court record establishes it.

- **Index and filing date:** search beyond the death year under supported name variants. Use wildcards if available, log the years and court covered, and retrieve the document for each candidate. An ArkivDigital presenter reported an inventory appearing 70 years after death [S24]. For the National Archives search, record the name, birth and death dates, and registered residence at death [S109].
- **Court copy and heirs' original:** the presenter distinguishes the copy filed with the
  court from the inventory delivered to heirs. If the court copy cannot be found, queue an
  heir-held original only when a family-paper inventory, citation or other evidence gives
  a specific lead. Record its private custody and provenance separately; if both versions
  are recovered, compare their text. A court-series miss does not locate a private original.
- **Poverty certificate:** for an urban case with evidence suggesting this route, ask the
  relevant custodian whether a priest's *fattigbevis* survives for that person and period,
  and obtain its actual filing reference before requesting it. Record what an inspected
  certificate says and its date; an empty probate search does not establish poverty or
  prove that no inventory was made.
- **Lifetime transfer:** if a dated instrument or reference supports a distribution during
  life, retrieve it through [land-record recovery](land-index-book-series-recovery.md)
  where applicable and link it to the estate question. Preserve the transferred property,
  parties and date. Do not infer an empty estate or nonproduction from a later probate miss.
  Poverty and lifetime distribution are possibilities mentioned in the talk, not diagnoses
  for an unlocated estate. [S24]

When a nineteenth-century Swedish inventory remains missing and both spouses are known to have died, browse the court volumes for the other spouse's estate using that spouse's own death date, following the alternative reported in the supplied transcript [S350†]. Record the named decedent and check the inventory for references to the missing estate or its assets [S353]. Keep the missing inventory open as a separate target.

For a Stockholm district-court estate lead, search MyHeritage’s *Sweden, Stockholm, District Court Deceased Estate Registers* by the deceased’s name and use the death-date field when supported [S145 @2026-11-22] [S146 @2026-11-22]. Queue the underlying document separately and use the City Archives’ inventory and register routes for coverage outside that index [S186 @2026-11-22].

When a Stockholm probate name search misses, look up *Stockholms rådhusrätt 1:a avdelning* in ArkivDigital and check the separately catalogued registers against the inventory volumes [S187 @2026-11-22] [S186 @2026-11-22]. In one 2023 lookup the register volumes appeared after the inventories and out of date order [S185 @2026-11-22]. Check the actual volume dates in the account before marking a period missing. Follow a *se* cross-reference to the named register entry, then use its year and locator to retrieve the inventory [S185 @2026-11-22].

**Artifact:** for each branch, add its actual evidence, target/custodian, covered dates,
retrieval result and remaining production or survival question to the case register.

**Check:** enter an index miss, an unavailable court copy, an inspected private original or a dated poverty certificate as its own outcome. Keep the cause of any missing inventory unresolved unless a record establishes it.

## 2. Resolve every discovered reference into its own inventory row

**Privacy gate:** <!-- privacy-gate: request --> The order sends the deceased person's name and required dates or registry details to HM Courts & Tribunals Service, along with the researcher's contact and payment details as required. Apply the privacy gate in `SKILL.md` before submitting.

Use the deceased person's name and grant year from the National Probate Calendar to locate the matching grant in GOV.UK's probate search and order a copy [S389 @2026-12-12] [S117 @2026-12-12]. Check the grant date and registry against the calendar entry where given. Give the calendar, grant and any accompanying will separate inventory rows. Keep the grant and will pending until you inspect the copies.

When a society or other institution's annual report describes a historical bequest, give the report its own inventory row. Record any reported signing date separately from the report date and use it with the reported dispositions to identify the will in the estate records [S362]. Check the report's appendices for a printed copy [S363]. Give any copy its own locator and keep the signed will open as a separate target until you inspect it.

**Wills and testamentary powers in colonial Chile.** Search under both instrument types when an account gives several years without assigning a type to each. In Cofré’s account of María de Lepe, the leads are 1656, 1657 and 1661 [S396]. From each recovered act, record who made the declaration and in what capacity. When the instrument grants a power, identify the person it authorizes.

**Check José Pavez Cornejo’s own authority.** Cofré reports that Pavez made a testamentary declaration in 1721 concerning his deceased wife and their children [S397]. Retrieve that declaration and any instrument it cites as authority. Record the capacity and the family statements from their own clauses. If the declaration gives no authority locator, leave the authority unresolved.

**Keep testamentary statements tied to the instrument.** Cofré reports that an April 1621 power cites an impending absence and risk of death, counts five living children and separately mentions Juana de Céspedes’s pregnancy. Record the reasons, count and pregnancy as dated declarations. Check the death and pregnancy outcome in later evidence. Cofré also describes different ancestry wording across Juana’s reported wills and codicils. Retrieve each act and record its relationships and any omission from the full text before comparing generations [S398].

**Separate a set-aside, the residue and named roles.** In Cofré’s account of Francisco Jerez’s 1761 will, a fifth was set aside for his soul and the residue was to be divided equally among children of his second marriage. Record the fraction, purpose and beneficiary class. Enter his son José as the reported *albacea* and his second wife as *tenedora de bienes*, using the appointment wording. Use later records to verify who carried out each task [S399].

**Treat a requested burial place as a search lead.** Cofré reports a request in a 1633 codicil for burial at San Agustín in Santiago [S400]. In the account of Melchora de los Reyes y Dinamarca’s 1723 will, the San Francisco church held the sacred image named as heir and was also the requested burial place. Record the image, church, burial request and named executor by their respective roles. Check a burial record for actual interment [S401].

**Follow a reported neighboring act.** Cofré places the inventory of Elvira Casas Cordero immediately after a 1690 Pichilemu surety involving Nicolás Pavez. Use the surety to locate the sequence, read the next heading, and give any matching inventory its own locator and case row [S397].

**Trace a cited inheritance release on its own date.** In Brejl’s Lerbæk no. 687, the 30 June 1732 probate points to a release dated 4 July 1730 by Anne Hansdatter and others [S402]. Search from the release date and record its parties and representatives separately. For the 21 September 1754 Merring release, no. 525 points to another recording at fol. 31. Compare the scope, parties and source inheritance in both entries and keep both locators when they record one release [S403].

**Follow personal papers listed among the effects.** Brejl’s 1805 Viborg abstract no. 1850 lists a marriage paper issued by the 6th Hussar Regiment at Ribe on 15 May 1794, a discharge paper from Jægersborg in 1798 and the wife’s *skudsmål*. Give each paper its own row with the issuer, date and place where given. Use those details to look for the paper or a corresponding marriage or service record. Cite Brejl’s abstract no. 1850 for each lead. Save the estate-register folios as retrieval targets and cite the manuscript separately once inspected [S404].

When a colonial Salem County, New Jersey, account abstract says no will was on file, check the *Calendar of New Jersey Wills* under each surname supported by the estate or a published cross-reference [S223] [S224] [S225]. In the Penn’s Neck case, Craig links the Unson will in *Salem Wills* 2:16–17 to the Johnson account indexed as `503Q` [S226] [S227]. Queue the will book and the account file separately and compare the named executors and heirs before linking the documents.

For a colonial Maryland will whose probate year is unknown, start with Magruder’s alphabetical Index of Maryland Colonial Wills, 1634–1777, as the presenter suggests in the only available excerpt on the lookup [S100]. Record the probate year, county, will book and page from the entry [S102]. Use the year and book to choose the relevant volumes of the 16-volume Maryland Calendar of Wills. Use each volume’s name index to find the abstract and read every page listed for the name. Record the role given in each abstract, including witness and heir [S103], [S104]. Use the will book and page to retrieve the recorded will and preserve its locator separately from the abstract page [S102].

Look up the decedent in a local copy of the Maryland State Archives’ colonial probate Index 1, series S1393. For an account, also check under the executor’s or administrator’s name. Copy the date, county, record type and citation. Use the type and citation to select the underlying series, then verify the estate on the cited entry. [S416]

When looking for the estate of a relative in colonial Maryland, browse the will-book entries immediately before and after the known will for another will proved on the same day [S312] [S314]. Verify the kinship from the wills or independent records before linking the cases.

For a colonial Maryland probate lead from 1657–1777, check the Maryland State Archives' *Testamentary Proceedings, Index* (MSA S1394, Index 2) separately from the will indexes [S256 @2026-12-11]. Use each card's county and year to check the match and its liber and folio to locate the entry in *Testamentary Proceedings* (MSA S529) [S253 @2026-12-11] [S257 @2026-12-11]. Queue each distinct folio under the name and verify its connection to the target estate.

For a Frederick County, Maryland, estate, use Susanne Files Flowers’s *Frederick County, Maryland Will Index, 1744–1946*, or the Maryland State Archives’ Campbell Index, CE351, 1748–1946 [S164 @2026-11-22] [S165 @2026-11-22]. Take the liber and folio to the will book. Check for an independently indexed codicil, the search lead from the available excerpt on the Flowers volume, and give any codicil its own inventory row [S163 @2026-11-22].

For Maryland Register of Wills images, open FamilySearch’s *Maryland, Register of Wills Records, 1629–1999*, the collection from the available excerpt [S172 @2026-11-22]. Browse the filing county and matching series and volume when a name search misses [S173 @2026-11-22]. Use the separate Maryland Register of Wills site for a remote index search and carry any locator into the image or holdings search [S174 @2026-11-22].

For a New Hampshire provincial will from 1718 through 1740, search the full-name index in *Probate Records of the Province of New Hampshire*, volume 2 of the probate series and volume 32 of the State Papers (the volume from the available excerpt [S134]) [S137], [S138]. Keep the published will transcript or other probate abstract as a finding aid to the provincial record, with its own citation [S138].

For early Rockingham County, New Hampshire, use Helen F. Evans’s two-volume *Abstracts of the Probate Records of Rockingham County*, 1771–1799, the set from the available excerpt [S169 @2026-11-22]. Browse the alphabetical entries under the spellings recorded in the documents. Check estates, guardianships, accounts and titles, and read wills and divisions for references to enslaved people. Include Rockingham for Grafton or Strafford locations before their separate probate records begin in 1773 [S170 @2026-11-22]. Use the identified county, record type and any book and page in FamilySearch’s county probate inventory to locate the underlying record [S171 @2026-11-22].

For Essex County, Virginia, start with Wesley E. Pippenger’s *Consolidated Index to Wills and Fiduciary Accounts, Etc., 1692–1903* (the finding aid from the available excerpt [S134 @2026-11-21]). Use this expanded index for wills and administrations from 1692 through 1716 as well as the later entries. Search alphabetically by surname. Record the document type under *Instrument* and the book and page or other source code. Note any named spouse, bonded party, administrator or executor [S135 @2026-11-21]. Use the locator to select the underlying series in the Library of Virginia’s Essex County microfilm list [S136 @2026-11-21].

In the Essex County consolidated index, record *Date of Instrument* as the creation date and *Date of Recordation* as the recording date. For a January–March date before 1753, check the underlying record for the date as written. Preserve both forms if the index’s calendar adjustment changed the date [S135].

For Mecklenburg County, Virginia, start with the *General Index to Wills, and Lists of Heirs, Decedents*, 1765–1948, on Library of Virginia reel 33 [S217 @2026-12-11]. When testing a child’s link to a historical couple, use each proposed parent’s reported death place and date as search leads and look up each spouse separately, including the wife [S216 @2026-12-11]. Use each entry’s book and page to retrieve the recorded will even when the volume dates are later than the will’s signing. Will Book 8 (1813–1819) is on reel 25, and Will Book 12 (1829–1832) is on reel 27 [S217 @2026-12-11].

For a Fairfax County, Virginia, will recorded from 1767 through 19 May 1794, choose the volume of Ruth and Sam Sparacio’s *Will Book Abstracts* by court term. The volumes through 1791 are the lead from the available excerpt [S202 @2026-12-11]. Look up the set in Fairfax County Public Library’s Virginia Room under `VREF 929.3755 FAIR` [S209 @2026-12-11]. The Book E abstracts run from 19 April 1784 to 18 January 1791 [S203 @2026-12-11]. For court terms from 21 February 1791 through 19 May 1794, use the Book F abstracts [S204 @2026-12-11], the volume from the available excerpt [S215 @2026-12-11]. Search both E and F when you have only the recording year 1791. Take the book and page to the Library of Virginia’s Fairfax County microfilm list. Books E-1 and F-1 are both on reel 28 [S205 @2026-12-11].

For Alexandria city or county probate entries from 1800 to 1870, search the index to Patrick G. Wardell’s *Alexandria City and County, Virginia Wills, Administrations, and Guardian Bonds, 1800–1870* [S211 @2026-12-11] [S212 @2026-12-11], the will-book extract from the available excerpt [S210 @2026-12-11]. Take any book and page to the court volume and record the court named in the entry. The Library of Virginia lists Alexandria County’s 1800–1867 will books under Alexandria City on reels 38–41 [S213 @2026-12-11]. For later county entries, check Will Book 9 on reel 6 under Arlington County [S214 @2026-12-11]. For a county guardian bond from 1848–1850, also check the separate Guardian’s Bond Book on reel 49 [S214 @2026-12-11]. Keep the extract and the court entry in separate inventory rows.

When a Virginia court record is missing and there is a Revolutionary War veteran or claimant lead, check Margie G. Brown’s *Genealogical Abstracts, Revolutionary War Veterans Scrip Act 1852* for a will or court record submitted with the claim [S151 @2026-11-22]. Use the burned-county search lead from the available excerpt in each talk [S150 @2026-11-22] [S153 @2026-11-22]. Record the claimant, veteran and any instrument reference, and use the abstract’s file identifiers to trace the supporting document in Record Group 49 [S152 @2026-11-22]. Keep the abstract and any filed copy as separate rows.

For a Virginia estate through 1800, use Clayton Torrence’s *Virginia Wills and Administrations, 1632–1800* as an additional surname index, including for inventories of intestate estates [S154 @2026-11-22]. Preserve the county, year, instrument type and any book-and-page reference. Check the Library of Virginia’s estate index for added or corrected entries and fuller locators [S155 @2026-11-22]. Use Torrence as a finding aid from the available excerpt [S153 @2026-11-22]. An inventory example from the available excerpt points to the first Frederick County will book [S175 @2026-11-22]. Open Frederick County Will Book 1, 1743–1751, on reel 50 in the Library of Virginia’s microfilm list [S176 @2026-11-22].

For Virginia estates in 1800–1865, select the county or city volume of Wesley E. Pippenger’s *Index to Virginia Estates*, the set from the available excerpt [S153]. Search by surname, record the jurisdiction, year, instrument type and locator for each entry, then take those details to the county’s own series. Include non-will instruments such as bonds, inventories, sales and accounts [S156]. Check volume 10 for corrections, additions and the addendum of wills identified in chancery suits [S157].

If a Virginia county will book misses, check the separately published sources from the available excerpt [S153]. Wesley E. Pippenger’s *Virginia’s Lost Wills: An Index* includes wills from burned counties, wills found away from their original courts and wills abstracted in publications [S158]. For a burned county, also check William Lindsay Hopkins’s *Some Wills from the Burned Counties of Virginia* [S159]. For Norfolk County, check *Collection of Unrecorded Wills, Norfolk County, Virginia, 1711–1800* [S160]. Queue the repository, series and locator given by the entry. Keep an abstract or transcript in its own row.

For a Loudoun County, Virginia, will, search Louisa Skinner Hutchison’s *Index to Loudoun County, Virginia Wills, 1757–1850*, the index from the available excerpt [S161 @2026-11-22] [S153 @2026-11-22]. Use its book and page to find the recorded will. Check the county’s general will index for later years and its separate *Partially Proven Wills and Deeds* index when the recorded-will search misses [S162 @2026-11-22].

For a county now in West Virginia, check its volume in Wesley E. Pippenger’s two-volume *Index to West Virginia Estates Before 1866*, the set from the available excerpt [S175]. Use it to queue related bonds, inventories, sales and settlements alongside wills [S177].

For Stafford County, Virginia, look up the estate in *Stafford County, Virginia Estate Accounts, 1764–1822*, the volume from the available excerpt [S166 @2026-11-22]. Use the names index to find the transcribed entries [S167 @2026-11-22]. Follow any cited book and page into the Library of Virginia’s Stafford County fiduciary or will records and keep the printed transcription distinct from the image of the court record [S168 @2026-11-22].

For Belmont County, Ohio, use Lorraine Indermill Quillon’s *Abstracts of Early Probate Records* for 1802–1827 (the early volume from the available excerpt [S139]). Check it for administration and guardianship bonds as well as wills [S141]. For lettered will books, use her *Will Abstracts* for A–C (1810–1827), D–F (1827–1839), G–H (1839–1856), or I and K (1856–1872) [S140]. Search both sets when their dates overlap and follow the abstract’s locator to the original record. For 1856–1872, continue directly from I to K, the next volume in the will-book sequence [S142].

For a Hancock County, Indiana, estate, use Sue Baker’s *Hancock County, Indiana Court Records*, the lead from the available excerpt [S206 @2026-12-11]. Search its will indexes for 1828–1950 and its probate indexes for 1828–1948 [S207 @2026-12-11]. Log the two searches separately and carry each hit’s locator into the corresponding court series. If the year falls outside the relevant index or the search misses, use the Indiana State Library’s Hancock County microfilm list to choose the wills, probate order books, probate complete records or general probate index by series and date [S208 @2026-12-11].

Check whose estate a Piteå index hit names before adding a case. In one reported search, a husband was indexed in his wife’s inventory and the full locator, 1790 F II:1 30, led from the ArkivDigital index to Riksarkivet [S190]. The later 1794 F II:1 77 entry supplied evidence that one son died before his father [S190]. When the indexed platform lacks the image, carry the full year, series, volume and page to the alternate repository. Compare the spouse’s and later inventories and record the date and role attached to each person.

In the Stockholm city court’s first-division *F1A* inventories, read past the opening heir list into the narrative and appended papers. Check for a copied will, accounts and relationship statements elsewhere in the inventory [S191]. Record the relationship as stated and keep any inference about biological parentage separate from a stated adoption [S191]. A reported series of Stockholm inventories omitted children born outside marriage from one estate and named a half-brother as a caregiver outside another estate’s heir list [S192]. Copy each person’s role and distinguish a stated locality, expressly unknown whereabouts and silence about location [S192].

If the packet has a coded document key, locate the collection's actual master legend before
decoding it. Keep both locators and compare the listed components with inspected documents;
distinguish listed-but-unseen parts from inspected parts absent from the key. The
[probate-key example](https://familylocket.com/part-6-pennsylvania-germans-probate-records/)
illustrates this check. A contents key does not certify complete survival or inspection.

For a Russian notarial inheritance case handled under the filing rules in force in 2019, use the internal document inventory (*внутренняя опись*) to find papers submitted by heirs and other applicants, following the advice reported in the supplied passages [S284†]. Use the listed titles, dates and folios to locate each paper and identify its submitter from the paper itself [S285]. Record the inventory's date or the transfer it accompanied. Check for supplements at the end of a reopened file and leave later filings open when you have an earlier list [S285].

Before browsing an unindexed will register or a run of original wills, record how it is actually
arranged. A series described as alphabetical may be grouped only by the first letter of the
surname and then by probate date, or by month with blank leaves between months. Scan the whole
letter group for the relevant period, and open both films when a month or letter continues onto
the next one. Record whether the filmed series includes administrations as well as wills. The
[Part 2](https://www.youtube.com/watch?v=ckpu7brPLnI) and
[Part 3](https://www.youtube.com/watch?v=Gwcf300h1sA) England and Wales examples motivate this
check. The arrangement varies by collection and county, so a reel lacking a grant is not
evidence that no grant exists. [S13]

For Davidson County Will Books 3–4, match the index images to the volume they cover before logging a miss [S367] [S368]. Record the first surname letter shown in the Book 3 index. If the target letter falls outside the index coverage, browse that volume’s entries for the relevant years and log the index gap.

1. Read the starting record for references to another volume, page, docket, journal or file.
2. Enter each reference in a queue exactly as written, including the record series and book number.
3. Open the referenced series and volume; locate the printed page using the viewer's available
   navigation. Save the image locator separately.
4. Confirm that the retrieved document concerns the intended case. Inspect its continuation,
   and record any further references it supplies.
5. Link the resolved row back to the document that cited it. If you cannot retrieve it, record
   the specific outcome: locator unreadable, series not held, access restricted, page not found,
   or request pending. Keep a tentative reading visibly tentative.
6. Continue until every discovered reference has a recorded result or an explicit next action.
   [S2]

**Artifact:** A reference queue plus document inventory:

| Field | Preserve |
| --- | --- |
| Document ID and case ID | Distinguish the document from the case and from its images |
| Type and creator | Will, bond, docket entry, appraisal, account, settlement or actual description |
| Dates | Document/action date and recording date, separately when given |
| Locator | Court, series, case/file number or book/page, repository and image link |
| Image extent | Start/end and continuation images inspected |
| Reference relationship | Referring document ID and wording; newly discovered targets |
| Retrieval result | Found and checked, uncertain target, unavailable or next action |

**Check:** A will can be indexed while a referenced docket or journal is not. A link to an
index entry is not a completed retrieval of the document it points to.

When an index or database abstract lists a will's heirs or beneficiaries, record that list as the
indexer's derived data, separate from the will row. Read the will image itself and compare the two
name by name. Mark any name that appears in only one of them as a discrepancy. Do not count an
index-only name as a separate person, and do not drop a will-named child because the index uses a
different name. Hand the reconciliation, for example against a household census entry, to the evidence
workflow. A [will-versus-index comparison](https://forum.ahnenforschung.net/forum/thread/2999515/)
motivates this check. It does not explain why the index differs, and it does not show that the
will is complete. [S15]

For a Buchanan County, Missouri, will recorded in Book B, use *Wills and Bonds*, vol. B, 1849–1857, on Missouri State Archives reel `C 1015` [S243 @2026-12-11]. Match the series as well as the volume letter. The separate *Probate Records*, vol. B, covers 1851–1857 on reel `C 1000` [S243 @2026-12-11].

For a Hardin County, Kentucky, settlement within the County Clerk's listed span of 1821–1964, browse the settlement index books in the clerk's Archival Record Search [S330 @2026-12-12] [S332 @2026-12-12]. Use a book-and-page locator for the recorded settlement and a settlement or box number for the loose papers if the index gives one [S333 @2026-12-12]. Use the specific locator to plan what to retrieve at the Kentucky Department for Libraries and Archives.

For a Hardin County settlement recorded before the County Clerk's separately listed Settlement Books begin in 1821, check the early will books for recorded settlements [S332 @2026-12-12] [S330 @2026-12-12] [S334 @2026-12-12]. Choose the volume by the likely recording date.

Before classifying a will image, page back to the volume’s title and date range. Compare the handwriting and entry sequence with the surrounding pages and look for fastenings such as pins or ribbons that could identify an inserted paper. In Buchanan County’s Will Book B, the entries surrounding the purported original were dated two years after the testator’s death [S29]. Seek the loose instrument or an independently identified copy when the format remains uncertain.

When two images carry the same will text in different hands, trace each to its own series and check the witnesses’ signatures or marks and their placement. In Edward Rott’s original (PROB 10/980), they appear at the foot of the will. The registered copy (PROB 11/317/402) lists them in the body. Leave the form unresolved if the signatures and filing context are inconclusive. The registered copy leaves the witnesses’ handwriting, literacy and authorship open. [S417]

Inventory a loose original and a clerk's recorded copy as separate rows with separate locators,
and record which form each image shows. A will in a will book is usually the court's recorded
copy rather than the document the testator signed. Consecutive entries in one hand indicate
copying, and signatures, marks and seals there are the copyist's renderings; do not infer the testator's
signature, literacy or handwriting from them. Where loose
originals were kept, queue the original as a separate target and record differences, such as a
clause present only on the registered copy. If a wrapper or docket points to a recorded volume
and page because the originals are missing, retrieve that copy, but do not report the original as
found. The [Maryland seal example](https://www.youtube.com/watch?v=Yt91gmZt8sE),
[Middlesex docket example](https://www.youtube.com/watch?v=1oNhIhwKA6U),
[Tanner's source-evaluation example](https://www.youtube.com/watch?v=iLEqf98ks9M),
[consecutive-handwriting check](https://www.youtube.com/watch?v=FB2SNEW3hC0) and
[Maris registered/original comparison](https://www.youtube.com/watch?v=Gwcf300h1sA) motivate
this. None of these
examples establishes routine recording or the survival of originals. [S6]

Compare the original or its filmed image with the recorded will, transcribing every heir’s name and clause from each version [S30], [S31]. In a Sumner County, Tennessee, will the book named a child Pleasant, while the filmed original named Jarratt; a Pleasant Taylor also lived in the county [S32]. Keep both readings with their locators and look for records that identify the intended heir.

To locate the original behind a will-book entry, queue any dedicated original-will series and the court’s probate case files or estate papers [S32] [S377]. Check the courthouse’s finding aids for transfers and browse relevant local, regional and state archive catalogues, including those of local genealogical and historical societies [S32] [S77]. A miss in one series leaves the other search open.

For a Berkeley County will-book entry within the span of *Probate Loose Papers, 1772–1885*, browse the loose series for the signed will and a separate estate inventory [S384 @2026-12-12]. In Ancestry's West Virginia probate collection, check for the loose papers in the Berkeley County browse list [S384 @2026-12-12] [S386 @2026-12-12]. On microfilm, select the surname range from Library of Virginia reels 63–68 [S385 @2026-12-12]. Give each paper its own row and keep the loose-paper search open after a will-book hit or a name-index miss.

Inspect both sides of a signed loose will for the clerk's endorsement, including any panel that would have faced out when folded [S384]. Record any proof, recording, examination or certificate issued to the executors as acts separate from signing. Check the corners for a book and folio, then use a tentative reading to locate the recorded copy. Confirm the match from the will's text and parties before resolving the reference.

When a recorded will survives and the original is missing, check the court’s retention and custody history for the series and period [S32] [S376] [S377]. If originals were disposed of after filming, queue the film of the signed will. If the file identifies a recipient to whom the original was returned, look for it in that recipient’s surviving papers. Leave disposition unresolved after a search miss alone.

For a historical Smith County, Tennessee, will, keep the will-book locator for the recorded copy [S32 @2026-12-12]. Use the loose-will index for 1803–1955 on Tennessee State Library and Archives reel `B-2064` to locate the original. The same reel covers loose wills for 1803–1870. For 1871–1955, use the county inventory to select the later reel by date [S373 @2026-12-12].

For a historical Sumner County, Tennessee, will, browse the county’s *All Name Index Loose Wills* and take the will number into the Sumner County Archives’ loose records collection [S374 @2026-12-12] [S375 @2026-12-12]. Keep the will number and the recorded book and page as separate locators [S32 @2026-12-12].

When a finding aid identifies parallel county books [S358], queue each copy of the will with its own book and page. Compare the children named in each and flag any name that appears in only one copy, as reported in the supplied interview excerpt [S356†]. Record an omission against the copy where it occurs and leave the copying order open unless the records establish it.

When a historical Dutch notarial will expressly revokes an earlier instrument, use the date and testator stated in the clause to queue that instrument [S391]. Compare the date and any named notary with the earlier act even if the wills use different languages or name forms, as in the comparison reported in the supplied lecture transcript [S390†]. Keep both wills in the inventory and record which instrument the clause identifies.

When a decree sets out a missing will, label the text as the court's reconstruction. Compare each disputed provision with the depositions and any exceptions filed against the decree. Attribute the reconstructed wording to the decree. Leave the signed will's exact wording and any disputed conditions unresolved where witnesses paraphrase or disagree [S23].

For each deposition about a missing will, record whether the witness saw the signing or acknowledgment, handled the paper, or read the disputed provision. If the witness heard the will read aloud, record which parts they heard and where the reading stopped. Require testimony about the provision itself before treating the witness as a source for its contents [S23].

Read the questions as well as the answers to establish which provisions the testimony addresses. When testimony concerns a particular clause and says nothing about a spouse, leave open whether the missing will named that spouse [S23].

If the decree directs transmission of the reconstructed will, queue the receiving court's will book and minutes from the date of the order forward. Record the order and any county entry separately. Leave recording open until an entry confirms it [S23].

For an early 1850s transmission to Claiborne County, Tennessee, start with *Wills*, vol. C (February 1848–December 1854), on Tennessee State Library and Archives reel `A-4931` and the County Clerk's minutes for April 1843–December 1859 on reel `11` [S359 @2026-12-12].

When testing contact between two historical families before a marriage, compare the will’s witness list with the record of its proving. Record who witnessed the signing and who proved the will, with the date and locator for each act [S272]. If people from both families witnessed and proved the same will before the marriage, carry that dated association into the [evidence workflow](evidence-proof-judgment.md). Leave acquaintance and kinship open [S271].

If an index, docket or wrapper gives a packet or file number that the filmed or digitized
collection lacks, record the result as "not in this copy" rather than a missing document, and log
a pending request to the present custodian for that number
([Huron County packet example](https://www.youtube.com/watch?v=D5weC7CmDlo)); this does not
establish that any court still holds or will retrieve an unfilmed packet. [S7]

When children appear in different clauses, copy each group with the widow’s name and any statement of earlier provision. A North Carolina will grouped children in a way that suggested two mothers [S33]. Test the proposed relationships against marriages, death dates, family Bibles or other independent records before assigning a parent.

Record a token bequest with its recipient and clause locator. Molyneux reports that Matthew Rowsham left his son John one shilling. Look for separate evidence of lifetime provision or of any proposed motive. Leave the reason open if the gift is your only evidence. [S418]

When a will gives land to named recipients and leaves the residue to a class of children, record the recipients of each clause separately [S269] [S270]. Copy the words that define who qualifies, including any date at which the children must qualify. Record any age or marriage condition for division separately from those eligibility terms [S269] [S270].

In an eighteenth-century Carolina will, check for prayers and gifts to named synagogues of the kind reported in the supplied lecture transcript [S394†]. Record any prayer, scriptural passage or requested rite with its clause locator and use any named synagogue as a lead to its records [S395]. Leave personal observance and congregation membership open unless other records establish them.

Read a historical will’s land devise for any statement of how the testator acquired the tract. If the testator names his father as the previous giver, record the stated parentage and the earlier transfer separately from the gift to the new recipients [S273] [S274] [S275]. Use the tract description to queue a search for the earlier transfer in the father’s estate papers or the deeds. Keep the means of transfer open if the will gives none.

When a historical will says the testator bought a tract from a sibling, queue the parent's will and the sibling's deed [S384] [S388]. Compare any adjoining parcels in the parent's bequests with the tract descriptions in the later will and deed. Record each transfer separately and leave the extent of the later holding open until you identify the parcels.

When a historical will directs a sale of leased land, read the sale and lease clauses together. Record the stated lease expiry and the earliest date the will allows the buyer to take possession [S384]. Keep those dates separate from any sale date. Leave the parcel scope open if the wording could refer to one tract or several.

Do not read "my now wife" in a will as evidence of an earlier marriage. Neill reads the phrase as naming the wife at the time the will was written, to make clear who takes a bequest, as in a farm left to "my now wife" and after her death to "our children" [S67]. Test an earlier marriage in other records.

When testing a father’s earlier marriage, queue a daughter’s own estate inventory and check whether it distinguishes full and half siblings, as reported in the forum account Kyläkoski cites [S296†] [S297]. Record any stated shared parent and use the groups to target marriage and birth records before assigning children to either marriage.

Treat a bequest to grandchildren as a lead that their parent died before the will, not as proof: a will can leave property directly to grandchildren whose parent is alive, as current North Carolina law states [S55]. A grandchild with another surname suggests a daughter's child, and one with the testator's surname a son's child [S51], but an unmarried daughter's child can carry the testator's surname. Establish the grandchildren's parent, and whether that parent had died, from other records before placing them.

When a will gives a named child’s portion to that child’s children, enter the portion once as a shared bequest under the named parent’s branch [S216]. Preserve the will’s collective description when it leaves the grandchildren unnamed. Record individual shares only where the will specifies them.

When a colonial Maryland will names a grandson and identifies him as the son of a named son, record both stated links through that parent, each tied to the same clause [S101]. If a clause redirects land should a son die without issue, record the condition and alternate recipient. Leave his parenthood at signing unresolved [S105]. The presenter points to both clause types within the available portion of the transcript [S100].

## 3. Search for later and non-will parts of the proceeding

1. Review the inventory for administration, guardianship, appraisal, accounts and settlement
   material relevant to the case. Search the series actually held; not every case has every type.
2. Try supported abbreviations and administrator or executor names when the deceased's full
   name does not recover the relevant entry. Verify each candidate from its document.
3. Do not restrict every search to the death year. Use dates already found in bonds, accounts,
   dockets or settlements to extend a bounded search into later years.
4. If a deceased person appears in a land document as a boundary reference, record that role
   separately. Follow a relevant administrator/executor deed into a probate search; do not turn
   an ordinary neighbor reference into evidence of another estate proceeding.
5. Preserve an inventory of estate documents even when no will is located. An administration
   account or appraisal remains a document to retrieve and examine, rather than a failed will
   search. Do not declare intestacy solely because a will search failed. [S1, S3]

**Artifact:** Additional document rows and a search log specifying series, names, date bounds,
results and reasons for each extension.

**Check:** A later recording date is not a later death date. Finding a settlement several years
after death demonstrates the need for that case's wider search; it supplies no universal deadline.

Check the court’s finding aids for separate indexes to bonds, intestate administrations, lists of heirs and fiduciary accounts (the series checklist from the available excerpt [S129]). Search the available inventories too, even after a will-index miss [S132], [S133]. When a relationship is at issue, retrieve any list of heirs and record the relationships it actually states [S132].

Based on the available excerpt, for a Washington County, Virginia, guardian, administrator or executor bond from 1870–1901, check Jack Hockett’s published bonds volume if you can consult it. The announcement credits Donald Helton with arranging and indexing the volume. Check which roles and years the index actually covers and use any locator it supplies to verify the bond in the court records. This guidance is based on the available excerpt. [S419]

For an England or Wales probate from 1858 onward, queue any referenced inventory, estate account, renunciation or supporting affidavit separately from the grant and will [S301 @2026-12-12] [S302 @2026-12-12]. Check the Ministry of Justice’s *Probate Registries* retention schedule by document type [S303 @2026-12-12] [S304 @2026-12-12]. Record the schedule’s disposition separately from the retrieval result.

Identify the first filing in a Russian notarial case handled under the rules in force in 2019 [S285]. Check for the death certificate copy and any filed death statement or notice, following the suggestions reported in the supplied passages [S284†]. The case could open before death registration evidence arrived [S289]. Give each death document its own row and compare the issuer, death date and civil act number where given [S287].

For a Moscow inheritance file, check for the heir's passport and copies of birth or marriage certificates. Look for a house-book extract (*выписка из домовой книги*) or a residence certificate listing people recorded with the deceased at death [S285] [S286]. Use the civil records to test relationship and the residence papers to identify co-registrants as of the date stated. Keep kinship open where the residence record gives only names.

To identify people beyond the recipients named in a Russian inheritance certificate, look for copies of notices to other heirs in the notary's correspondence and for filed statements renouncing the inheritance [S285] [S288] [S289]. Record who was notified, who renounced and any beneficiary named in a renunciation. A notice leaves acceptance open. Require an explicit renunciation before recording one.

To trace assets in a Russian notarial file, check for the property inventory (*опись наследственного имущества*), title and technical papers for real estate, vehicle documents, and any bank or securities records filed in support of ownership [S285] [S286] [S289] [S290]. Use the property inventory for the assets inspected at its stated place and date. Read the filed ownership evidence and any replies to the notary's inquiries for assets outside that inventory.

When a will is missing, check any inheritance-tax series that covers the decedent’s locality and estate years [S116 @2026-11-20]. In Union County, Ohio, start with the Archives’ *Inheritance Tax Records, 1904–1962* listing and check each volume’s dates. Use a matching entry’s administrator and filing dates to queue a search of the corresponding probate docket [S112 @2026-11-20]. Keep a tax entry as its own record and leave the existence of a will unresolved.

Search for a final settlement or partition in both probate and land records beyond the death year. A widow’s life estate, whether from a will or an applicable dower right, could postpone possession, and heirs sometimes waited for the youngest to reach majority [S82], [S80], [S83]. Identify the actual interest and the local majority rule, including any effect of marriage. In Bourbon County, Kentucky, a man who died in 1815 had his land partitioned in 1831 [S81]. Use those events to extend the search and confirm the reason for a delay from the papers.

When a court orders an estate settled, record the order date and the people assigned to settle it [S260]. Queue the account and any court approval as separate documents [S239]. If the packet and minutes give only the order, report settlement ordered and leave the completion date and accounting unresolved.

For a 1790s Iredell County, North Carolina, estate, check the Court of Pleas and Quarter Sessions minute docket and the loose Estate Records separately [S261 @2026-12-11] [S262 @2026-12-11]. If those yield only the settlement order, check the separate *Index to Final Accounts* for a locator and verify the referenced volume's dates before treating a search as a miss [S261 @2026-12-11].

When a historical dower petition names the petitioner as the decedent's widow, record the stated relationship and use the filing date as a death-by lead [S260] [S264]. Attribute any death date in the petition to the petitioner. Follow the petition to the order and any return that identifies the land actually allotted [S264].

When testing whether debts delayed a historical settlement, compare the expected and actual
settlement dates, as in the estate analysis reported by Romano [S241†]. Take the proposed date
from the notice or other dated case paper and the approval date from the court's order [S239].
Check which claims were still outstanding at the proposed date. Attribute the delay to a debt
only when the case papers tie it to the postponement.

For a colonial Maryland estate, use Vernon L. Skinner Jr.’s administration account and balance book abstracts as leads to separate Prerogative Court series. Match the volume to the estate dates and queue the underlying records [S106]. If tracing estate land, use Skinner’s Provincial Land Office debt book abstracts by county and year [S107]. Record those entries as land and quit-rent evidence [S108]. The presenter points to these series in the only available excerpt on Skinner’s work [S100].

When a colonial Maryland estate has a proved will and the inventory search comes up empty, leave the inventory's creation, recording and survival open [S314 @2026-12-12]. Check the county's surviving inventory records and the Prerogative Court's loose *Testamentary Papers* (MSA S541) for an inventory [S101 @2026-12-12] [S324 @2026-12-12]. Check *Testamentary Proceedings* for a return that mentions the inventory [S101 @2026-12-12].

### Find a recorded Prerogative Court inventory

Use *Inventories and Accounts*, series S536 for the listed span 1674–1718 and the separate *Inventories* books, series S534 for 1718–1777. For S534, look for a citation in a local copy of the *Inventories Index*, series S535 or colonial probate Index 1, series S1393. Check both book series for 1718 if the citation leaves the series unclear. Confirm the estate and document type on the cited page. An account leaves the inventory search open. [S415 @2026-12-20] [S258 @2026-12-20]

Follow an explicit *Testamentary Proceedings* citation to S529 even when the date also fits S536. John Earickson’s Kent County index card gives 1674 and liber 6, with the folio transcribed as `?18`. Preserve the legible liber and flag the uncertain folio. Recheck the card or browse that liber for the named inventory before resolving the reference. [S415] [S420] [S258]

### Further estate checks

For an 1875 Loviisa estate, check the inventories and lists under *Loviisan raastuvanoikeuden arkisto*, archival unit 679. Kyläkoski’s case links to a separate division image in the same unit [S182] [S183] [S184]. Check for the division and give it its own inventory row even when the inventory and division share a catalogue record. Where the entry lists grandchildren under a named parent, preserve each stated parent link and any explicit minority or earlier death along with the division’s locator [S182].

When an heir in a nineteenth-century Helsinki estate was under guardianship, compare the estate division papers with contemporary guardianship notices for that heir [S345] [S181]. Take the division date from the division papers and record it separately from the death date. Use the release date stated in the notice or court ruling to test whether division followed release. Record the newspaper's issue date as publication. Leave the reason for any delay open unless the case papers state it.

When the first spouse’s inventory leaves distribution open, search for a mutual will and check the surviving spouse’s estate for the eventual division. In a reported Göteborg case, the estate was divided after the widow died, so the first spouse’s probate did not capture the division [S188]. For an early nineteenth-century Göteborg estate with these leads, check *Inrikes Tidningar* for the mutual-will notice, *Götheborgs Allehanda* and *Aftonbladet* for the division notice, and the municipal court’s *Göteborgs Rådhusrätt och Magistrat* series EIIIa for the sale record [S188]. Give each target its own row.

When a historical Stockholm will leaves the entire estate to the surviving spouse, queue the later probate inventory under the survivor's own estate to trace the next succession [S336]. Record the first inventory's listed heirs, the will's beneficiary and the survivor's heirs with their respective document locators [S336] [S337].

When a colonial Virginia will gives the widow land with a power of disposal, record the clause and when it says she may exercise the power [S366]. To trace the tract, queue a deed search under her name and a search for her own will or intestate proceedings. If she remarried, extend the searches under her later surname and leave any change in title open until the land or estate records establish it.

Do not record the administrator of an intestate estate as the spouse or a child by default. The spouse and heirs usually had priority, but a spouse could refuse and children could decline, so another heir or a creditor could take the office [S96]; current North Carolina law, for example, ranks the spouse, then heirs, next of kin and creditors, and lets a person with priority renounce [S97]. Record the person in the role of administrator only, and research an unfamiliar administrator's relationship to the deceased, if any, in other records.

When a widow presents a historical will for probate, record her as the presenter and leave her service open until a court record shows who qualified [S325]. Check the probate order, oath, bond or grant for the name and capacity of the serving representative. Record any explicit refusal to serve and the qualification of another representative as separate dated events [S325] [S329].

When looking for the signature of a historical executor, queue the signed executor's bond [S384]. Record who signed and in what capacity, including a widow who signed as executor. Give the bond its own date and locator apart from the nomination in the will.

When adjacent administration orders share a date and wording but give different decedents' names, keep both as candidate cases. Compare the grants and record who acted as administrator and who stood as surety in each. Check the appraisal and sale returns under each decedent before deciding whether the clerk entered two estates or repeated one [S315].

When tracing connections across related historical households, queue each estate’s administration bond [S364] [S365]. Record the sureties with the principal, bond date and locator. Verify a recurring surety’s identity before using the repeat appearances as dated links between the households. Leave kinship open until separate evidence supports it.

For Washington County, Virginia, administration orders from 1838, check Minute Book 3 on Library of Virginia reel 23 and look for the related appraisals and sale returns under each estate in Will Books 7 and 8 on reel 17 [S315 @2026-12-12] [S316 @2026-12-12]. Check both will books for that year.

An administrator *de bonis non* was appointed to finish an administration that the earlier administrator could no longer complete [S91], [S92]. Queue the earlier appointment as its own row and look in the court's orders for why it ended; the court may state a reason or may simply relieve the earlier administrator [S91].

Search the probate index even when the person left no known property. Check the proceeding type on the docket or file cover. In some Minnesota counties, commitment and estate files were numbered together, and a person could have several indexed proceedings [S77], [S76]. Record each case separately and take a commitment file to [institutional patient records](institutional-patient-record-recovery.md).

For a historical estate with evidence of debt and little or no known property, check for
separate creditor-claim dockets and insolvent-estate records [S237] [S238] [S239]. Search
those series even after a will-index miss or when the packet has no claim papers. Use the
estate name, case number or court date from a claim entry to queue the related court orders
and accounts. Leave insolvency unresolved unless the court's record establishes it.

Read a historical estate claim for the claimant and the transaction behind the debt. Record
any stated dates, goods or services as leads to business and personal dealings [S237] [S240].
Keep the amount claimed, the amount allowed and the amount paid in separate fields. Cite the
claim, court ruling and account or receipt that support those amounts [S239] [S240].

To look for care in a historical decedent's last illness, check the estate account for a nursing charge explicitly tied to that illness [S315]. Follow any voucher reference for the caregiver's name and dates of service [S319]. Record the charge as evidence of reported care before death and leave the diagnosis and duration open if the records do not specify them.

When reconstructing business contacts from a historical estate, record debtors, collection agents and receipt witnesses with the date and transaction each appears in [S22] [S283]. If a debt receipt refers to a land purchase, queue the corresponding land instrument using the parties, place and tract details. Keep payment and transfer open when the receipt describes a conditional payment order [S22].

When another historical estate’s inventory lists a note on a person you are tracing, record the name, any stated due date and the inventory’s county and locator [S367] [S368]. Queue the underlying note to test the identification. Keep the due date separate from the date the note was made, and leave the debtor’s residence and kinship open until supported by other evidence.

When a bill or other estate claim describes a dated transaction, record the transaction date separately from the claim's filing date [S260] [S240]. Use the transaction date as a lower bound for death only when the evidence places the decedent personally in the transaction on that date. Check whether a date belongs to the underlying act or to a later billing or endorsement.

When looking for the decedent's signature, check the original promissory notes filed with estate claims [S260] [S263]. Record the note's date and locator and verify whose hand signed it. A name in a copied note or on a filing endorsement leaves the decedent's signature unresolved.

When a colonial Maryland estate account credits a debt payment under a name shared with someone who died before the account date, record the name as written and separate any stated debt and payment dates from the account date [S253] [S259]. Check the debt instrument and receipt for the original debtor and the actual payer. Leave the payer unassigned while both an earlier transaction and a namesake fit the entry.

If an inspected estate instrument defers distribution or control until a condition is met,
retain its literal terms and locator. When independent records support a potential triggering
event and date, such as a specified beneficiary's later death, add a bounded search for later
estate action to the queue. Record the condition, event evidence, selected court/series and
date bounds; verify any returned case link separately. Keep an uncertain condition or trigger
unresolved, and do not assume a universal age or automatic reopening. Judy Russell's dated
late-estate example motivates this search input without verifying the narrated case or its
governing law. [S17]

If an account or receipt describes an administrator's journey, retain the actor, role,
date, destination and stated purpose. Use that purpose to nominate a bounded related court,
land-office or transaction-record question in the existing queue, even without a book/page
citation; establish the actual series and custodian before retrieval. The [administrator-itinerary example](https://dna-explained.com/2023/07/16/new-information-about-philip-jacob-miller-c1726-1799-and-magdalena-possibly-rochette-c1730-1800-1808-52-ancestors-404/)
motivates the lead. The administrator's destination does not establish the deceased person's
residence, property, service or another estate proceeding.

When selecting pages from a packet, include vouchers and receipts, not only the will, inventory
and account summaries, and inventory each as its own row. Record each signer or payee, the share
or item receipted, and any statement that one person signs for another, such as a husband for his
wife's share. Mark payments worded as a distributive share separately from creditor payments,
especially when no final distribution survives. If a share is assigned to a deceased heir's
estate, queue that estate as a candidate related case with its own court, date bounds and
identity check. The [Broglin probate interview](https://www.youtube.com/watch?v=PzZ4fwSbjq8) and
[Abbott estate walkthrough](https://www.youtube.com/watch?v=880wgUzrmhQ) motivate this. Wording
and proxy-signing rules vary by place and period. A receipt is an heir lead for the evidence
workflow, not proof of kinship. A receipt without share wording does not prove a creditor. Do not
presume the deceased heir's case exists or was filed in the same court. [S8, S9]

On a historical receipt, record the payee, the witness and the person who made the mark in their stated roles. When an X falls between a given name and surname and is labelled “his mark” or “her mark,” assign it to the person whose name surrounds it [S22] [S282]. Leave attribution open if the layout or labels are unclear.

Enter a receipt worded “part of my legacy” as a partial payment [S22] [S282]. Compare other receipts for the same share and leave the total legacy open until a distribution record or final account establishes it.

Read the explanation and any supporting voucher for each credit the administrator claims. Record the actual payee and name both parties to any stated relationship [S22] [S281]. If the entry identifies the payee as the administrator's relative, attach the relationship to the administrator. Leave the payee's relationship to the decedent open unless the records establish it.

Inventory the final settlement or final account as its own row, and compare its heirs with those first named in the will, petition or early accounts. Heirs who died during the settlement can be replaced there by others who were not listed at first [S90]; settlement records also show heirs who died and women who married before the final settlement [S83]. Record each change as a dated event on the heir, and pass the division of the money to the evidence workflow as a clue to each heir's relationship [S90].

Attribute an opening petition’s heir list to the petitioner and preserve any limits in its wording. In *Leighton v. Hallstrom*, the appellate opinion quotes the petition’s list of known heirs on the decedent’s father’s side. Keep the maternal side open. Check any omitted candidate against later filings and the operative settlement or heirship order, and leave the relationship open if the disposition leaves it undecided. [S421]

When the *Maryland Calendar of Wills* lists a legatee and the estate account shows no corresponding payment, compare the recorded bequest with the inventory and any distribution entry or receipt [S253] [S254] [S258]. Keep delivery in kind as a possibility. Use the inventory to identify candidate property and a distribution or receipt to establish what the legatee received.

When tracing relatives outside the decedent's locality in a historical U.S. estate, read the distribution papers, including any final decree, even if an earlier filing lists the heirs [S251] [S252]. With the document date and locator, record each recipient's stated relationship to the decedent and any address given [S251] [S252]. Use the addresses as dated locality leads and leave unstated relationships open.

For an Anderson District, South Carolina, estate case, look up *Estate papers*, 1828–1915, under Anderson County in the South Carolina Department of Archives and History's guide (series `L 04128`) [S293 @2026-12-12].

To trace a party named as absent in an Anderson District estate proceeding, check the estate packet for the notice to absent defendants and any separate sworn statement of nonresidence [S291] [S292] [S294]. Check for a separate list of absent legatees as well, including when browsing the packet images on FamilySearch [S295]. Record the exact residence wording from the document that supplies it. Give any later notation its own date if stated and use the place it names as a search lead. Leave the destination open if the papers only place the party outside South Carolina.

In a historical South Carolina probate affidavit that says a party resides “without” the state, read “without” as “outside” [S292] [S294] [S360]. Record the affiant, the oath date and the people the clause actually names. Attribute the out-of-state residence to the affiant and leave the destination open unless a record names it.

When a dated estate affidavit or distribution notice identifies a woman as a named man's wife, record the statement with its date and locator [S292]. Use the date of the relationship statement as an inclusive upper bound for the marriage search. Leave the wedding date and place open until other evidence supplies them.

To establish when a widow received money from a historical estate, compare dated allowance
payments with any advances to other heirs, as in the comparison reported by Romano [S241†].
Use the accounts and vouchers to record each payment's date, recipient, amount and stated
purpose. Check the final account for any credit against a share [S239] [S242]. Record the
allowance ordered, the amounts actually paid and the final shares separately.

If a historical will gives a widow a fraction of the personal-property sale proceeds, check which proceeds the clause covers. Include her purchases of covered goods in that total before calculating her share. Estimate the balance under an assumed offset by subtracting her purchase charges from the calculated share [S315]. Check the final account and vouchers to determine whether the purchases were paid separately or charged against her share [S315] [S317].

When a historical Dutch estate division charges a debt against an heir's share, queue the cited obligation and match its date, parties and amount to the deduction, following the comparison reported in the supplied lecture transcript [S390†]. Record the stated fraction, the amount charged and the net allotment separately [S392] [S393]. If the division only specifies the allotment, look for a receipt or acknowledgment before recording what the heir received [S393].

When a historical will directs a sale and gives the widow a share of the money left after debts, use the clause to identify which funds count, including any cash on hand, sums due and specified sale proceeds [S348]. Check the account for collections and debts paid before estimating her share [S258]. Use the sale bill to identify goods she bought and keep any stated occupancy or maintenance rights separate from the cash calculation [S348].

When a will states a child count but names fewer children, retrieve the final account and reconcile its filial portions with the stated count and named children [S223] [S224] [S225]. When reading a filial-portion payment, record both the payee and the person whose share the account credits. A husband may receive his wife’s share, and a remarried couple may receive the former husband’s share. Preserve any stated spousal relationship or married name and leave an unnamed child unresolved.

When a will names an heir whose later identity is uncertain, check subsequent estate papers for
the heir's stated county and post office. Record each as written with the document date and
compare them with the proposed adult census locality [S220]. In Alabama proceedings under the
1876 Code, look for heirs' or devisees' stated residences in petitions to sell estate land for
debts or distribution [S221]. Use the Post Office Department's site reports to place a named U.S.
post office at the document date [S222]. Use nearby localities to guide the next search and keep
the identification open until independent evidence links the heir to the census household.

For a relative who vanished, list the relatives who died after the disappearance and from whom that person stood to inherit, such as a sibling who died without children or a will, and search their estate files. To settle such an estate the court had to deal with the absent heir, and its file can record when the heir was last seen, testimony about the search, a court declaration that the heir was dead, or the heir's reappearance [S64], [S65]. A probate court can declare an heir missing for years dead for probate purposes and distribute the share to that heir's own heirs [S66]. Record such a declaration as a legal finding for that estate, not as a date or place of death.

When a historical estate inventory and an allotment of the widow’s share both omit a missing sibling, check the purpose of each document [S379]. Ask whether either would have named the person if alive or mentioned a known death. Leave the sibling’s fate open when neither document had reason to address it.

In a historical Québec notarial estate inventory, match each signature or mark to the capacity stated in the opening and closing clauses [S305] [S306]. Whether one spouse signs or both do, look for wording that identifies who attested the inventory, who acted for someone else and whether anyone acknowledged a share [S305] [S306]. Leave unstated roles open. If the act only inventories the property, look for a separate division to establish the shares [S307].

When parish entries leave a proposed daughter unconfirmed, check the proposed father's estate inventory for entries and signatures naming her and her husband [S361]. Use any explicit relationship in the inventory to corroborate her place in the family [S307]. Leave parentage open when the signatures supply only names.

When tracing an heir who moved away, check the original estate division for the heir's signature [S361] [S309]. Read the execution clause for the place and date of that person's signing and verify that the heir signed in person. Record a documented appearance as presence on that date and leave residence open.

If the signer list omits a known child or descendant, check dated baptisms, marriages and burials in the family's known parishes for evidence that the person was alive on the inventory date [S305] [S308]. Keep documented branches in the family reconstruction and leave their shares open until the estate records establish them [S306] [S307].

When a Québec notarial estate inventory appears to show a mark, compare it with the same person's earlier parish entries [S305] [S308]. Verify that each mark or signature is attributable to that person and comes from the original record [S309]. Keep both entries with their dates and locators, and leave the reason for the difference open unless a record explains it [S308] [S309].

When a historical Québec estate inventory lists books, record the entries and any stated titles as evidence of access to reading material [S305] [S310]. Check dated parish entries for the decedent's own signature. Use a verified signature to establish that they could sign at that date and require separate evidence of personal reading [S308] [S310].

Before using a historical household inventory to characterize the decedent's wealth, compare its goods with debts due to the estate and land shown in the distribution records [S22] [S281]. Use the accounts to check which debts were collected. Check the date and parties on the acquisition record before counting a distributed tract among the decedent's holdings at death [S22].

Before using a historical appraisal total as the value of the estate, check whether it covers personal property, real estate or both. If the total excludes land, queue any separate appraisal or division that values it [S25] [S258]. Record the value of distributed land from the division and any settlement invoice under the service it charges for [S25]. Confirm payment from the account or a receipt [S258].

**Read a creditor appraisal’s stated scope.** In the December 1638 Århus abstract, the valuers for the cathedral chapter say they valued the goods shown to them. The edition also describes a separate valuation for the byfoged. Record each appraisal’s creditor and scope and look for the general inventory before treating an omitted item as absent from the estate [S408].

**Link a prior inheritance entered as a later liability.** The 1638 Århus abstract of Christen Jacobsen’s division lists paternal portions due to two children of Birgitte Mouritsdatter from their father Jens Mouritsen’s estate. Keep the debt rows in the later case and follow the earlier estate for their source. Keep those children separate from the child group named in the later division [S408].

**Search a deceased guardian’s estate for ward claims.** In the 1673 Horslev mark abstract, representatives claim earlier inheritance shares from Tomas Laursen’s estate. In the 1678 Abildskov abstract, the wards’ funds appear among the debts of their paternal uncle’s estate and the entry cites a writing from 18 June 1662. Record each ward, representative and source estate when stated. Queue the earlier paper separately and use the guardian’s heir roster for that case’s heirs [S410] [S411].

**Keep a debt endorsement and an allotment distinct.** The 5 August 1697 Århus court abstract reports Peder Basballe’s obligation for 100 rigsdaler, a partial-payment endorsement dated April 1697 with the day unstated, and an allotment and ruling for 63 rigsdaler. Enter each figure with its own source. The abstract gives 5 February 1680 for the obligation in the exhibit recital and 5 February 1690 in the ruling. Retain both readings until the instrument and ruling can be compared [S409].

When a memoir describes a historical Helsinki business owner's standing, check the estate inventory for stated liabilities and itemized household furnishings [S335] [S180]. Record what those entries show about the estate at the inventory date. Leave the business's profitability open unless records establish its earnings and costs.

When an item in an estate appraisal is illegible, read it against its neighbors. Appraisers usually walked the property, often room by room, so an appraisal tends to group items by place or purpose, and some name the room [S78], [S79]. Ask where the surrounding items stood (kitchen, barn, field) and what the unclear word could be in that group, then record the reading as an inference with that reasoning, not as a transcription. Grouping is less likely in a list of items sold than in the appraisal [S78].

Read the items a historical will leaves to heirs for trade clues even when the will gives no occupation [S273] [S274]. If the bequest suggests a trade, retrieve any surviving estate inventory and compare its itemized tools and equipment with the bequest [S273] [S274] [S276]. Record the proposed trade as an inference tied to the items and their locators.

For the earliest Helsinki inventories, use the City Archives’ *Ec:1 Perukirjat* unit, 1679–1748 [S219 @2026-12-11]. When tracing a possession, check the inventory for a statement that the deceased pledged it [S218 @2026-12-11]. Record any pledge with the item and its inventory locator.

In a historical Helsinki contractor's inventory, distinguish materials listed at a worksite from industrial buildings listed as assets [S265]. Use the worksite name to find the building-project records and check the decedent's role [S266]. Use the village or parcel name attached to an asset to check period maps and local title records [S267] [S268]. Leave ownership of the ground open when the inventory lists only materials or buildings.

Read the movable-property list even when the inventory shows little of value. If an artwork entry names a maker and an exhibition, record both with the inventory locator and check whether the maker and the deceased worked on a project for that exhibition [S249]. Use a documented collaboration as a lead to the artwork's subject. Leave the subject open until the work itself or an independent description identifies it [S250].

Inventory the estate sale bill as a separate record. Look in the packet, with the inventory and in sales books. List every buyer with the item and price. Give repeat buyers, the administrator and the purchaser of a personal keepsake priority for a kinship check [S44]. In an Ohio estate, a family Bible buyer and the administrator were identified as sons through other records [S43]. Record the purchase and the relationship evidence separately.

When an appraised inventory survives and the will leaves the personal estate to the widow, check the court orders for a proposed sale and the accounts for proceeds or delivery in kind [S366] [S86]. Leave the occurrence of a sale open when the appraisal is the only item list.

When compiling a historical widow's purchases, check the sale bill under her personal name and under a designation such as “the widow” [S348]. Confirm that both labels identify the same buyer before combining purchases. Keep the label and locator on each purchase row.

On a historical estate sale return, distinguish the date of the auction from the appraisal and court filing dates. Date the purchase to the auction [S315]. Use that date as a lower bound for the buyer's death only if the evidence identifies the buyer and shows personal participation. Check for bidding by an agent [S317]. If a later will names only the buyer's children, look for a statement of the buyer's death or an independent death record before setting an upper bound [S315].

If the year of a historical estate sale is illegible, preserve the legible month and day and mark the sale year unresolved [S348]. Record the clerk's filing date separately. Leave the interval from death open until the sale year is established.

To trace goods from a historical estate sale, compare the buyer's purchases with descriptions and quantities in later inventories and sale returns. Keep matches on generic labels as leads [S315]. If dated residence evidence places relatives in the same household, compare their separate inventories for complementary goods, such as tableware in one and cookware in another. Attribute each entry to its own estate and leave the full contents of the home open [S315] [S318].

To trace goods after the first spouse’s death, compare descriptions and quantities in both spouses’ inventories even when no sale bill links them [S364] [S365]. Check distinctive matches against any intervening sale or distribution. Keep matches on generic descriptions as leads and leave continued possession open until the evidence identifies the goods.

In a historical U.S. appraisal or sale bill with textile equipment, read *hackle* as a comb for preparing flax [S315] [S320]. Read *counting reel* as equipment for winding spun yarn into measured skeins [S315] [S321] [S322]. Read *cards* next to wool shears or spinning gear as carding tools and use the surrounding entries to identify the likely fiber [S315] [S321]. Preserve the recorded terms with their locators.

Group a historical estate sale's purchases by buyer when testing for household work. Use sheep bought together with cards, spinning wheels and a loom as a lead to wool preparation, spinning and weaving [S315] [S321]. Use cows bought with butter churns as a lead to household dairying [S315] [S323]. Leave the operator and any trade or occupation open until another record establishes them.

If the estate sale bill omits an item you are tracing, check itemized creditor bills for orders or purchases made during the decedent's lifetime [S260] [S239]. Record what each bill charges for and use an inventory entry or delivery record to check whether the goods reached the household. Leave delivery and possession open if the bill records only an order.

When a historical sale bill omits ordinary belongings such as clothing or bedding, record that the goods are unaccounted for in the sale [S348] [S101]. Check the appraisal and any separate distribution before drawing conclusions about what the household owned.

In an eighteenth-century American estate sale bill, read *cotton wheel* and *linen wheel* as spinning wheels and preserve each label with its own price [S228] [S229].

When a sale bill lists a *bed* without describing its parts, check the appraisal for its filling, bedstead and bedding [S228] [S229]. A *bed* could include the bedstead and bedding. Leave the filling and frame unresolved when the records give only the bare label.

Do not skip guardianship or orphans' court entries because a parent survived: if minors may have
inherited land or other property, search them in the estate's county and where the widow and
children are later found ([guardianship tip](https://www.youtube.com/watch?v=CjjD9mI_dY8),
[Pennsylvania orphans' court remarks](https://www.youtube.com/watch?v=QTASkh59sEU)). Requirements
varied by place and period; a failed guardianship search carries evidentiary weight only after
establishing the applicable requirement, the expected recording and adequate surviving coverage, and
a guardianship alone does not establish the father's death. [S10]

Read a minor's guardian in an estate as the manager of the child's property, not as the child's household. Guardianship had little to do with physical custody; its main purpose was to manage and preserve the orphan's inherited estate [S52], and the children could stay with their mother while the guardian handled their inheritances [S51]. Do not move the children into the guardian's household or infer the mother's death from the appointment. An estate guardian shows the child had property to manage, since orphans who inherited nothing did not need one [S52]. If a guardian was appointed while a parent was alive, look for that property's source, such as a grandparent's estate or a land transfer: a guardian could be appointed even when a parent was alive if the minor personally owned property [S54], and Neill asks whether such an appointment kept a parent from spending an inheritance [S53].

For a bounded ancestor, locality and period, reverse the guardianship question: look for wards
for whom that person acted, not only guardians of their own children. Inspect which roles the
actual guardianship index names. If it omits guardians, a name-search miss is not a test of
the register; inspect a bounded relevant register range where its arrangement and available
extent allow, or leave the lookup unresolved. Keep guardian, ward and parent as separate
roles, and queue each located proceeding with its own locator. Hoitink suggests this reverse
search; guardianship alone establishes no kinship. [S18]

Inventory the court’s appointment and the minor’s later nomination as separate events, even when both name the same guardian. In William Wheeler’s Massachusetts papers, the initial appointment described him as under fourteen; the later one said he was above fourteen and had chosen the same guardian [S25]. Copy each phrase and date, then check the law in that jurisdiction before deriving an age range. If a guardian’s surname suggests the mother’s family, test the link in probate and vital records.

Read the narrative above the figures in a guardian’s annual report. Extract any placement, school, relative, consent to marriage or change of surname. A receipt attached to a Louisa County report gave the day the ward said he had turned 21 [S26]. If a receipt says only that a ward reached majority, apply the rule for the person’s place, date, sex and marital status. In Iowa under the 1897 Code, majority came at 21 for males, 18 for females, or earlier upon marriage [S27], [S28].

When a historical will directs that children be taught, record who was to arrange instruction, which funds were to pay for it and which subjects were specified for each group of children [S384]. Check estate accounts for payments. Leave actual attendance and attainment open until other records establish them.

If land passed jointly to several heirs, or the estate papers or deeds point to a suit, add a
bounded search of the court's civil or equity series for a partition, sale or title suit. An
heir, another household member or the administrator may have brought it. Recover a U.S. suit file
through [court case files](court-case-file-recovery.md), and inventory it as a related case with
its own locator and stated link to the estate; record each heir's name and residence as stated,
including married names. Such suits could be the legal route to settlement or
clear title, so a family-versus-family caption is not evidence of a feud. The
[Family History Fanatics example](https://www.youtube.com/watch?v=CjjD9mI_dY8) and
[court-records remark](https://www.youtube.com/watch?v=KjWd4X-7o_k) motivate this lead without
supplying local law. Not every jurisdiction required such a suit; establish the period's procedure before
interpreting a suit. [S11]

For Illinois land inherited by minors, search for a court order, notice and representation when a guardian sold the land or sought partition. An 1877 decision voided a guardian’s sale decree for lack of notice to the heirs, and the partition decision in *Roodhouse* illustrates the need to represent minor parties [S34], [S35], [S36]. A party’s allegations in an 1880 McHenry County dower bill establish what the party claimed [S37]. Read the decree and applicable law before calling the proceeding mandatory or inferring a family dispute.

Search for a will contest outside the probate series as well as in it. A separate suit over a will may be filed with the non-probate court records of the county where the estate was administered [S45]. Which court heard a contest depends on the place and period: in Tennessee a contested probate could be filed in the chancery or circuit court [S47]; Maryland's 1777 act let the parties in contested cases file in the general court, the chancery court or the county court [S59]; in England and Wales before 1858 disputes could go to the church courts or to secular courts, most often Chancery, and from 1858 went first to the new Court of Probate, though Chancery could still hear them [S46]. Recover a U.S. suit file through [court case files](court-case-file-recovery.md). Read the probate packet even for an intestate estate: it can hold a copy of a will the court refused to probate, which still carries family clues [S45].

When a historical will or estate was contested, check the suit’s exhibits for the signed will [S32] [S378]. Follow any reference to an exhibit filed separately. Give the exhibit its own locator and record whether it contains the signed instrument or a copy.

When a historical estate has no entry in the will book or county court minutes searched for the relevant years, search later civil or equity cases for a dispute over a will allegedly withheld from probate or an estate allegedly divided in private. Use the pleadings and decree to distinguish allegations from findings. Leave the reason for the missing estate entries open if those searches also miss [S23].

When a child seems to be omitted from a will, collect every probate record of the settlement, not only the will [S48], [S49]. Look for settlement deeds for property the will does not mention and note whether every heir signed, since an omitted child may still be an heir [S48]; look in the land records for a transfer between the deceased and that child [S49]; and search for a suit over the will's validity as above [S48]. Whether an omitted child took a share depends on the law of the place and date: at common law the omission was presumed deliberate, while pretermitted-heir statutes give an unintentionally omitted child the intestate share, in some states only a child born after the will [S50].

Date the parental will's list of named children to its signing. When years elapsed before death, check for births in that interval [S348]. Queue a later will of a known or candidate child and record any siblings it names, including married names as stated [S348]. If an intervening census gives only household tallies, compare the candidates with the relevant age and sex counts. Leave names unassigned to tallies until separate evidence supports the match [S349].

When a will or a set of deeds appears to leave out a child, read the depositions in any related challenge for evidence of other children and for the decedent’s reported reasons for leaving them out [S230] [S231] [S232]. Attribute the statements to the witness, preserve any collective reference to unnamed children, and check a reported plan to transfer land against the executed deeds.

In a historical estate suit, read the administrator’s statements for loans made from the estate, the named borrowers and any assessment of their finances or ability to repay [S230] [S233]. Check the loan instrument and the estate accounts for the advance and actual repayments. Record any reported bankruptcy as a lead to a separate proceeding.

Do not read the lack of a recorded lease as evidence that land had no tenants: a rental agreement generally did not have to be recorded [S73]. Look for leases and tenants in estate and court files. A lease in force at a death can be filed in the probate case, and a dispute can bring a copy of the lease or its terms into a court case [S72]; tenants can be named in an estate partition suit because they had an interest in the land, and a landlord-tenant suit can give lease terms [S70]. For a rural renter, read the probate and estate records for leases and rented property that place the family [S71], [S74]. A lease described as recorded in a case file was filed there as evidence, not recorded like a deed [S72], but still search the county's deed and lease books: Hamilton County, Ohio, recorded leases in its deed books from 1794 to 1848 and in separate lease books from 1848 [S75].

When the court file is lost or a packet is missing, search the county or regional newspaper's
legal notices for the estate. Look for claim or creditor notices, petitions to sell land to pay
debts (which may name heirs and describe the land), estate-sale notices and final-account hearing
notices. Enter each as a dated case-event row with its newspaper locator, linked to the case, and
queue the proceeding it points to. The
[legal-notice examples](https://www.youtube.com/watch?v=Mr03rzuk2gA) motivate this substitute. A
notice shows only what was published, such as alleged heirs or a scheduled hearing. It does not
give the will's contents, the court's decision or a complete heir list. [S12]

**Separate the Danish court notice from the estate meeting.** The 19 February 1673 Kolding notice schedules several estates, including Jørgen Junghans’s on 21 February [S406]. Use each estate’s appointment to look for the actual division. In the Randers entry of 11 January 1664, Peder Pedersen Vissing’s summons calls his deceased wife’s heirs for 15 January 1664 and names representatives for two heirs [S405]. Keep each representative with the person represented. The Bastrupdal summons appears in the 12 March 1663 entry and gives 1 April 1663 as the appointment [S407]. In both cases, keep the relative timing (*30.dagen*) with the appointment date. Verify the death date and the actual meeting separately [S405] [S407].

**Read who was called and what they were to bring.** Record the issue and reading dates when given, the estate and meeting place, who filed the notice and in what capacity, and the attendees called. In the Århus abstract, the notice dated 15 June 1682 for Gertrud Bartolomeusdatter calls for claims and proof. In the Poul Brundt case the edition repeats the notice on 10 November 1698 with the same 21 November appointment. Keep each publication locator and link them to the one announced proceeding. Check the estate record for whether it occurred [S409].

For a Russian Empire estate search in printed court notices, look up *Сенатские объявления*, the supplement to *Сенатские ведомости*. Follow the section record for the year you need. The Russian State Library links sections I–II (1841–1917, `004912030`), section III (1883–1917, `004912031`) and section IV (1889–1915, `004912033`) [S199 @2026-12-06].

For sections I–II, start with the separately catalogued *Алфавитный указатель* for 1877–1917 (`004907657`). For earlier years, check the St Petersburg and Moscow first-publication index, catalogued as 1846–1876 (`004907658`). To trace a related summons, check the separate 1864–1900 index of persons summoned to court (`004907656`) [S200 @2026-12-06].

For sections III–IV, look for the alphabetical index by year and quarter. The National Library of Russia's Vivaldi card `pn000010182` identifies the 22-page April–June 1907 index. The card limits viewing to the first page and offers a whole-document download [S201 @2026-12-06]. Verify an index lead in the corresponding issue and record the notice's section, issue date and page in the case inventory.

For a historical Swedish estate, check *Svenska tidningar* for inventory and will notices [S194 @2026-11-22]. Use an inventory notice that identifies the deceased as a death-by bound and record the issue date as publication. Continue into later issues for a separately announced will. In one reported *Inrikes Tidningar* case, the inventory notice appeared in 1797 and the will-related notice in 1802 [S193 @2026-11-22].

When an eighteenth-century newspaper reports a Malmö will, use the decedent’s name and the dates stated in the report to look for the estate inventory in the Malmö City Archives’ city court records [S234 @2026-12-11] [S235 @2026-12-11]. For inventories from 1782–1785, check *Rådhusrätten i Malmö*, *Bouppteckningar* `F2A:69` [S236 @2026-12-11]. Record the notice and inventory separately and check how the inventory describes any beneficiaries named in the notice.

Search contemporary newspapers even when the probate packet survives. One report about a missing lockbox of estate papers also mentioned a prior wife and her children [S93]. Record the newspaper item and its date, then look for independent evidence of the marriage and children.

Search the local newspaper near the opening of a probate term for its printed docket. Record the case, the representative’s stated role and the scheduled hearing date, then check the court minutes for the outcome. The *Advertiser Courier* of Hermann, Missouri, 4 August 1876, p. 4, col. 3, is a published locator for a docket naming administrators and guardians [S38].

For a Loudoun County, Virginia, estate, use Patricia B. Duncan’s *Genealogical Abstracts from the Mirror* for 1880–1890 or 1891–1899 [S125 @2026-11-20]. When October is the relevant court term, look for reports like those from the available excerpt: wills admitted to probate, administrators appointed and estates committed to the sheriff [S124 @2026-11-20]. Use the issue date to locate the original on Thomas Balch Library’s *Mirror (Leesburg)* microfilm [S126 @2026-11-20]. Use the decedent, court month and reported action to locate the court’s own entry.

## 4. Reconcile retrieval coverage and hand off interpretation

1. Sort document rows by the dates of the recorded actions while preserving the original
   image order and locators.
2. Check that each image belongs to the intended document and case. Separate a different
   person's entry sharing the same page.
3. Compare the reference queue with the inventory. Mark resolved references and retain any
   missing documents or unsearched relevant series.
4. Report what was retrieved, the holdings/series searched, and the limits of the search.
   Completion means the recorded queue was handled within that scope; it does not certify
   that every historical case document survives or has been found.
5. Hand the source-linked documents to the evidence/proof workflow for identity, kinship and
   conflicts. Keep transcript uncertainty and proposed relationships separate from retrieval
   status. [S1, S2, S3]

If the starting material is a selected transcript, household inventory or bill list, compare it with the surviving estate packet. Match numbered receipts and vouchers by their document numbers and log the transcript pages separately [S22] [S280]. Inventory supporting papers omitted from the excerpt, including transactions outside the family distributions. For a gap in the numbering, check the settlement for a reference and keep the result open if the number alone is all you have.

If a published probate summary gives a selected list of books, record the editor’s stated limit with the list’s locator [S354]. Report a missing title only as absent from that selection. Check the underlying inventory for entries omitted in print, and leave the household’s full holdings and their total open when the inventory itself is selective [S355].

**Artifact:** A case-document packet, resolved/unresolved reference list and retrieval-coverage note.

**Check:** “Will found,” “document packet retrieved” and “relationship established” describe
different outcomes. State only the outcome the packet supports.

## Optional: recover a reported opinion about the estate

1. When a search or secondary account supplies an estate-related opinion lead, save the exact
   query or source locator and the context that surfaced it. Copy the case name and citation
   as supplied, preserving the stated jurisdiction, reporter, volume and page. Leave missing
   citation components unresolved.
2. Use those citation components to locate the full opinion in an available reporter or
   legal-text collection. Save its locator and the pages actually inspected. Record whether
   you have only an article, a citation/listing, a headnote/summary, or the full opinion text;
   if the full text is unavailable, retain the citation and a specific next action.
3. Read the retrieved opinion for references to wills, deeds or other estate instruments.
   Enter each reference in the existing §2 queue as a separate, initially uninspected target,
   linked to the citing opinion and its wording. Retrieve and check each instrument separately;
   discussion of a deed or will in an opinion does not retrieve that instrument. Use the
   [land-record recovery workflow](land-index-book-series-recovery.md) for queued deeds.
4. Preserve the opinion's stated court separately from the estate-record court; one does not
   establish the other. Keep the opinion-to-estate/person link and each instrument's identity
   state separate from retrieval status. Reconcile the added rows through §4 and send unresolved
   identity links to the [evidence/proof workflow](evidence-proof-judgment.md). [S4]

**Artifact:** An opinion-lead record with literal search/source context, the supplied citation,
full-text retrieval/inspection status, and separate linked instrument targets in the existing queue.

**Check:** An article, search listing, headnote or AI explanation is not inspected opinion text.
Do not fill an unseen opinion or instrument with facts from a summary.

## Optional: recover copied proceedings from an appeal

When a relevant lower-court file is missing and an appeal is evidenced, check the described
appellate archival packet as a separate target from the published opinion. Its catalogue may
use a next friend, administrator or another litigant. Inventory transmitted pleadings,
depositions or a judicially reconstructed will with their own locators and record forms;
keep them distinct from the absent original. The [Dobkins appeal-copy example](https://dna-explained.com/2022/09/26/why-was-old-man-jacob-dobkins-will-fraudulently-secreted-concealed-and-destroyed-52-ancestors-375/)
motivates this fallback, without establishing current custody, a complete packet or the
participants' final outcome after appeal or remand.

## Prompt pattern

> Using these probate images and record-series descriptions, build the case register,
> reference queue and document inventory. Preserve exact book/page and file references,
> distinguish document/action dates from recording dates, and follow every supplied reference.
> Propose bounded searches for relevant later or non-will documents. Mark missing series,
> uncertain locators and access limits. Do not infer intestacy, kinship or exhaustive survival.

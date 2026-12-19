---
id: "finnish-henkikirja-record-recovery"
title: "Recover Finnish henkikirja entries from provincial accounts"
summary: "Find a Finnish henkikirja by historical parish, district, year and volume signum, and distinguish index gaps from missing roll entries."
kind: "records"
scope: {"platforms": [], "tasks": ["henkikirjamikrofilmien käyttökopiot", "Suomen asutuksen yleisluettelo", "SAY"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "FINNISH-HENKIKIRJA-RECORD-RECOVERY-01", "text": "Treat the guide’s page as the start of the district."}]
handoff: ["tax-roll-observation-workflow", "scandinavian-parish-record-recovery"]
checked: null
checked_basis: null
capabilities: {"browse": ["Finnish National Archives catalogues and historical register images", "historical probate inventories", "historical passport and naturalization records", "MyHeritage’s 1920 Finnish population tax index"], "local_script": [], "extensions": [], "data_transfer": ["publish", "third-party-tool"], "contact": []}
router: {"section": "Nordic countries", "group": "Finland: archives, parishes and population", "order": 2080}
---

# Recover Finnish henkikirja entries from provincial accounts

Use this recipe for a historical Finnish household or farm when you have a place and year but lack the fiscal register entry.

## Contents

- Resolve the parish to a volume and folio
- Check contributed finding aids against the roll
- Check the compiled list against the original
- Check city declarations against the completed roll
- Read absences against the roll’s coverage
- Test roles and household membership
- Trace wives and widows across rolls
- Read trade titles alongside municipal service
- Handoffs

## Resolve the parish to a volume and folio

In the 1634–1808 microfilm guide, use the back index to identify the parish’s district (*kihlakunta*) and then open the relevant province’s tables. For each target year, take the volume signum and starting folio from the district row. Treat the guide’s page as the start of the district. Confirm the parish heading and browse until you reach its entry. Keep the folio and digital image number in separate fields [S1], [S2], [S3].

In Astia, match the signum with its provincial accounts series, volume title and year. For Porvoon kihlakunta in 1710, use *Uudenmaan ja Hämeen läänin tilejä*, *Tositekirja* 8123 and folio 472 as the district locator. If a detail search returns no result, go back to the series and signum [S1 @2026-11-22], [S2 @2026-11-22], [S3 @2026-11-22].

When a scan sequence gives no usable index entry, use the folio numbers visible on the openings to bracket the district’s starting folio. Check how many numbered pages an image shows before estimating how far to jump. Narrow the image range until you see the target folio [S1]. Verify the folio on the scan even if the image list gives a page number [S38].

For 1634, start with the bailiffs’ accounts (*voudintilit*). For 1635–1808, follow the provincial accounts (*läänintilit*) and check its voucher books (*tositekirjat*) or separately bound rolls as appropriate to the year. For later rolls, browse the province’s henkikirja series in Astia [S2 @2026-11-22].

### Search the 1920 name index

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The historical subject’s name and any birth year or residence entered as filters go to MyHeritage [S61 @2026-12-19]. Clear the gate before submitting the query. Keep living relatives’ details and private notes local.

For a household in the 1920 *henkikirja*, have the user search by name in MyHeritage’s *Finland, Population Tax Lists, 1920* (collection 20962) [S60 @2026-12-19], [S61 @2026-12-19]. On a hit, record any indexed birth year, listed household relatives and 1920 residence as leads [S60 @2026-12-19], [S61 @2026-12-19]. Use the residence to locate the roll and keep the indexed relationships provisional.

On a hit, have the user open the associated scan when available and check the household’s tax entries. MyHeritage describes the scans as National Archives of Finland images that may carry household tax details [S60 @2026-12-19], [S61 @2026-12-19]. Leave the tax details open until the roll supplies them.

If the name search misses or the scan is unavailable, use the historical province’s *henkikirja* series in Astia to browse the 1920 roll for the municipality [S2 @2026-12-19]. Leave the household’s presence in the roll open after a name-index miss.

For Tuusula in 1920, the contributed Digihakemisto contents list places the municipal heading at image 145 of *Uudenmaan läänin henkikirjat*, volume U:387 [S62 @2026-12-19]. Use 145 as the image number and confirm the heading on the scan.

## Check contributed finding aids against the roll

Kyläkoski reports using contributed Digihakemisto entries in 2023 to jump to property sections for selected years. Check whether the target volume has a contributed contents entry for the place. When a year or place is missing from the index, open the volume in Astia and browse the images for that year [S5].

Look for *digitoimatta* notes of the kind reported in Kyläkoski’s Digihakemisto example [S9†]. Check each flagged opening against the same roll’s image sequence in Astia [S10]. If the opening stays uninspected, leave the household’s presence there unresolved.

**Privacy gate:** <!-- privacy-gate: publish --> Send only the historical locality heading and opening image locator to Digihakemisto’s public index [S37 @2026-12-12], [S38 @2026-12-12]. Keep household names, living people’s details and private research notes local. Clear the gate and get the user’s authorization before posting.

When you recover a locality section for a year missing from the index, add a locality entry to that year’s Digihakemisto contents list, as Kyläkoski suggests [S5 @2026-12-12], [S37 @2026-12-12]. Use the roll’s locality heading and attach it to the section’s opening image [S38 @2026-12-12].

## Check the compiled list against the original

Open *Suomen asutuksen yleisluettelo* (SAY) by parish. Read the individual volumes’ dates before ruling in or out a year. Within the volume go from village to farm, record the source indicated by the colour key, and retrieve the cited roll or other source. Prefer the colour images for decoding the key. When the volumes skip the target years, resume with the provincial accounts [S1 @2026-11-22], [S4 @2026-11-22].

## Check city declarations against the completed roll

For a city enumeration under the 1894 decree, match the declaration’s locality and property number to the completed *henkikirja*. Use its district and block headings where given [S12]. The Viipuri column reported in Kyläkoski’s post depicts a clerk taking a list from another locality during the call and a person bringing someone else’s papers [S47†]. Identify the household named on the declaration. Leave the submitter’s residence open until a record places them there. The decree allowed declarations through representatives [S12].

If nobody answers the call for a property, check the completed roll at that property before recording an omission [S12]. The clerk sends for the missing list in the Viipuri column, as reported in Kyläkoski’s post [S47†].

If a named person’s birth year is blank in the declaration, check the completed roll and look up the person in the parish books. The 1894 decree called for parish books to be used to verify declarations [S12]. The Viipuri column reported in Kyläkoski’s post depicts the clerk sending an incomplete list back for birth details [S47†].

When a respondent mentions former maids in answer to a question about current servants, as reported in Kyläkoski’s reproduction of the Viipuri column [S47†], use the earlier service as a lead. Compare the property in that year’s roll and in preceding years. Keep the reporting day separate from the date each roll describes before using a change in the entries to bound a departure [S12].

## Read absences against the roll’s coverage

Check whom the roll was meant to include that year. For a village in a seventeenth-century roll, inspect the rest of the parish before treating a missing farm as an omission. Farms from the same village can appear in different parts of the parish list [S2].

For a gap in an eighteenth-century *henkikirja*, keep deliberate avoidance of enumeration open [S45]. If a separate record points to punishment at Turku Castle for avoiding enumeration, check the monthly prisoner returns in *Justitiekanslern*, EIIIcc [S44], [S46]. Compare the person’s name, locality and the stated grounds for custody before linking the entry to the omission.

If a *Kohtalona Neuvostoliitto* card points to Russia in 1917 and the household is missing under the expected farm, use the Finnish municipality of registration to select the 1917 roll [S22], [S23], [S24]. Look beyond the farm entries for a separate list of people staying in Russia on passports. Start near the end of the municipality’s section and confirm the heading on the image [S25], [S26]. Log a farm-only miss as a partial check of the roll.

Before using a gap in nineteenth-century Helsinki *henkikirjat* to date a Russian household’s arrival, establish when the rolls began listing people with the household’s citizenship or passport status who were exempt from poll tax [S14], [S15]. If coverage is unclear, leave the arrival date open. Record any earlier address a newspaper notice gives for the person it names and seek separate evidence for the rest of the household [S13].

When a foreigner is missing from a nineteenth-century *henkikirja* or parish book, keep a temporary stay in Finland possible. In the account Kyläkoski quotes, Leitzinger describes usual registration for permanent settlers who had acquired Finnish citizenship and had to belong to a parish [S48]. Coverage of foreign residents varied across the two record types. Check contemporary passports or residence permits before using either gap to date arrival [S49].

For early to mid-nineteenth-century rural rolls, allow for the household head to have reported for the people under his legal protection. Require separate evidence before placing another listed household member at the enumeration in person [S6], [S7].

### Test citizenship against passport and naturalization records

When a foreign-born person appears in a nineteenth-century *henkikirja*, compare the entry with any internal passport record for the same year [S50]. Use an explicit citizenship statement in the passport papers to test an inference of Finnish citizenship. In the 1828 Sakkola case Kyläkoski relays, a person listed in the roll was identified as a Swiss citizen in that year’s internal passport record [S48].

If the roll explicitly lists the person as paying *henkivero*, treat the entry as a lead to possible naturalization, as Kyläkoski suggests [S48]. Leave citizenship open on the tax entry alone.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Clear the gate before sending the named person’s recorded name to the Migration Institute of Finland’s Siirtolaisrekisteri [S51 @2026-12-12], [S52 @2026-12-12]. Keep private notes and other people’s details local.

For a possible grant dated 1832–1946, search for the person’s recorded name in Leitzinger’s *Kansalaistamiset Suomessa 1832–1946* in the Migration Institute of Finland’s Siirtolaisrekisteri [S51 @2026-12-12], [S52 @2026-12-12].

Use an index hit to locate the citizenship decision. If the search returns no match or the possible grant falls outside the index’s dates, leave citizenship open and look for the application register or decision for the period [S49].

### Test poll-tax exemptions

For the exemption from all personal taxes under the royal population ordinance of 8 March 1770, start with the *Yhteenweto* passage reported in Kyläkoski’s post [S53†] and the ordinance text quoted in the Riksdag proceedings [S54]. For a farm operator or a crofter whose holding was assessed for tax, check that four children were entered in the *mantal* register and still lived at home or on the parents’ holding [S55]. For the separate clause covering groups such as artisans, town fishers and soldiers, check that at least four children were alive and the youngest was under eight at the date the roll describes [S54], [S55]. Use the test for the household’s recorded status and check the roll for the exemption actually recorded.

For an exemption from *henkiraha* under the rules summarized in 1847, use *Asianajaja, eli Lain-opillinen käsi-kirja Suomen kansalle* (Digi binding 2106933) and the exemption passage Kyläkoski reproduces [S27], [S28].

When testing the handbook's age exemptions, check whether a child was under 15 or an older peasant had reached 63 [S27], [S29]. Check whether the older person still headed the farm, since farm heads remained liable past the usual age limit [S29]. For rolls governed by the poll-tax decree effective from 1865, use ages 16 through 63 at the start of the tax year [S30]. Check the roll's exempt entries and unnamed totals before inferring household absence, departure or death from the taxable entries. If the roll gives only an exempt tally, leave the person's inclusion open [S29].

When a 1916–1918 Helsinki *henkikirja* gives *yli* as the reason for exemption, read it as exemption from *henkiraha* for being over the taxable age, as in the entries Kyläkoski transcribes [S36]. Record the exemption separately from the birth year given in the roll [S2].

For a *talonmies* or Crown-tax croft holder, check for four children entered among those charged when testing the 1847 handbook's exemption [S27]. For a crofter or comparable household with an apparent four-child exemption, leave the children's ages open until local evidence shows which test was used. The handbook extract names the oldest child for its under-eight test [S27]. The 1858 *Suometar* correspondent describes officials using the youngest child, with some in Häme requiring all four to be minors and some in Turku province accepting three adult children of the applicant [S27].

When investigating financial circumstances in an early nineteenth-century *henkikirja*, check the margins and remarks for an explicit poverty entry [S59]. If you find a description of destitution like the one reported in Kyläkoski’s Tohmajärvi example [S58†], copy the roll’s wording and record it as an observation for that year. Leave the person’s assets and income open on the label alone.

For a mid-century exemption on grounds of poverty or incapacity, check the recorded basis and the proof accepted locally. The 1858 *Suometar* account contrasts officials who required a physician's certificate plus the governor's letter with officials who accepted testimony from a priest or another credible person when no physician was available. It also contrasts exemptions based on inability to earn a living despite existing assets with exemptions requiring lack of other support. Leave the person's means open on the exemption alone [S27].

For a poor crofter or landless resident in a rural roll governed by the 1865 poll-tax decree, check the children's ages and the certification of means under §§ 3–4 [S30]. Section 39(f) of the rural municipal decree called for committee members to attend the enumeration [S31]. If the committee sought relief, check the roll for the official's decision [S27].

For a household on a new Crown holding (*kruunun uudistalo*), check for a dated grant of poll-tax exemption and compare its term with the roll year. Section 8 of the 1865 decree preserved earlier grants for their specified term [S27], [S30].

Where a mid-nineteenth-century rural return records *käräjäkapat* for court costs, check that household levy independently of each occupant's *henkiraha* status [S32]. The 1869 Kuortane account describes a household on municipal poor relief whose over-age occupants were refused levy relief [S27].

### Read legal-protection labels

Read *kulkulainen* in the 1847 handbook as a classification for someone without legal protection. Treat *löysäläinen* and *irtain väki* in the mid-century discussion as clues to that status [S6]. Copy the roll's own label and keep any formal finding of vagrancy open until a record establishes it [S8].

Use the 1847 *Asianajaja, eli Lain-opillinen käsi-kirja Suomen kansalle* (Digi binding 2106933) to locate the servant regulation of 15 May 1805 and the imperial decree of 18 March 1829 [S6].

Under the 1805 regulation, check whether a person aged 15 or older had a lawful livelihood, such as farming, mining or trade, or qualified for an exemption before concluding that they needed annual service to avoid classification as *kulkulainen*. For the rural marriage provision, check registration and settled residence where the person earned a living. Check the provision for women caring for infants or infirm parents [S6], [S7], [S8].

For a *leipä-* or *riista-torppari* cottager or a summer servant, check whether they owed a full year of service with the employer. The handbook's extract from the 1829 decree classifies these workers as *kulkulaiset* without that obligation [S6]. A cotter's title alone leaves legal protection open [S7].

If a person exempt from poll tax for incapacity is entered under another person's name, verify their employment and occupation separately. The 1858 *Suometar* account describes registration under another person's legal protection without continuous employment and says a disabled person could still do work within their abilities [S27].

For a *löysä* (*lösdrifvare*) entry in a *manttaaliluettelo* dated from 1 November 1865 through 30 June 1883, apply § 1 of the decree of 23 January 1865 [S17], [S18]. Keep the legal classification open until records establish both the lack of qualifying work, service or support and the required adverse testimony from the municipality or its representatives about conduct and efforts to earn a living [S17]. According to the passage Kyläkoski quotes, the *Hämäläinen* editors disputed whether people entered under that label met § 1 [S16†].

### Follow omissions in mid-nineteenth-century rolls

For a missing person without legal protection, look for the *löysäinkirja*, called the *musta kirja* in the 1859 discussion. Check the end of the parish's roll as Kyläkoski suggests, and read the heading before identifying a list as the one described [S6]. Leave workhouse placement open until a record documents it [S8].

If the person lacked legal protection at home and was away at enumeration, check both the home parish and the known place of stay. The 1859 *Suometar* review describes some enumerators listing the person as *löysäläinen* and others omitting them on the assumption they had protection elsewhere. It also describes people in some parishes leaving temporarily to avoid both registers. If neither roll lists the person, leave residence and any deliberate avoidance unresolved [S6].

For a person legally attached to the parish who is missing from the roll, compare the parish books and leave the reason for the gap open. The 1859 *Suometar* exchange objected that rolls could omit parishioners without recording a reason for exemption [S6].

## Test roles and household membership

When an entry leaves an occupant’s role unclear, read each available annual *henkikirja* for the same property in the period under study, as Kyläkoski suggests in the search-result excerpt [S39†]. Use a roll that gives an occupation or identifies whose servant a person was to test the sparse entry. Keep each stated role tied to the year that records it [S2].

When separate lines at one address leave the household grouping unclear, inspect a deceased resident’s probate inventory (*perukirja*) for a copy of a mutual will [S40], [S41]. Check the will for statements of shared residence and terms linking service to inheritance, the clues reported in Kyläkoski’s account [S39†]. Leave the grouping open if the records establish only a shared address.

When a mutual will places two residents in the same household, compare both probate inventories for shared secondary beneficiaries, following the cross-check reported in Kyläkoski’s account [S39†]. Use the overlap as a lead to a possible family connection [S40]. Keep the relationship open until separate evidence identifies the connection [S42].

## Trace wives and widows across rolls

When tracing a household backward through early Vaasa *henkikirjat*, leave the marriage’s duration open if the rolls omit wives’ names, as in the example reported in Kyläkoski’s post [S19†]. Keep the wife’s identity open in each year that gives only her role [S20].

Track the merchant’s entry through successive Vaasa rolls, as in the sequence reported in Kyläkoski’s post [S19†]. If a named woman takes his place and a later roll calls her an alderman’s widow, match the surname and office in the widow label to the merchant before recording him as her probable husband. Keep her birth surname open until a separate record identifies it [S21].

To bound a remarriage after a spouse’s death, compare the communion-book household with the following *henkikirjat*, as in the comparison reported in Kyläkoski’s post [S33†], [S34]. Check which date the roll describes [S35]. If the roll identifies the later couple as spouses, use the earliest such enumeration as the upper bound for the remarriage. Keep the wedding date open until a record dates it.

When a communion-book wife label appears to date a marriage, compare it with the surrounding annual *henkikirjat* and any dated notice of a petition to dissolve the couple’s betrothal [S56]. An intervening bachelor entry followed by a roll naming the woman as his wife puts the earlier dating in doubt [S56]. Record the notice as evidence of the petition and look for the decision and the wedding entry separately [S57].

When dated notices describe two departures by the same spouse from the household, check the intervening *henkikirjat* for that spouse’s *henkiraha* [S43], [S2]. Put each charge on the timeline under its tax year and each documented payment under the date the source gives. Check what period the roll describes and leave any return date and co-residence open on the tax entry alone [S35].

## Read trade titles alongside municipal service

Record *suutari* (shoemaker) as the trade entered for the roll year [S11], [S12]. When a local newspaper identifies the same person as holding a municipal post such as *rumpali* (town drummer), compare the reported term of service with the roll year before inferring a change of trade. Keep both roles with their sources if the dates overlap, and leave the hours worked open unless a source states them [S11].

## Handoffs

- [Read dated tax-roll observations and omissions](tax-roll-observation-workflow.md)
- [Reconstruct the parish household](scandinavian-parish-record-recovery.md)

---
id: "german-military-record-period-routing"
title: "Route a German soldier to the military series that survive for his period, army and rank"
summary: "Route a German soldier to the surviving series for his period, army and rank, including hospital books."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "GERMAN-MILITARY-RECORD-PERIOD-ROUTING-01", "text": "A regimental canton, a gazette notice or a casualty-list line is a lead with limits. None of them is a birthplace, a death date or an identity."}]
handoff: ["galicia-bukovina-habsburg-record-routing", "polish-wwii-army-ussr-record-recovery"]
checked: "2026-11-06"
checked_basis: "checked 2026-11-06"
capabilities: {"browse": ["record catalogues and original images"], "local_script": ["filter the downloaded CompGen casualty-list data"], "extensions": [], "data_transfer": ["request", "third-party-tool"], "contact": []}
router: {"section": "Western Europe", "group": "Germany", "order": 1280}
---

# Route a German soldier to the military series that survive for his period, army and rank

Use this recipe before you send anyone to look for a German soldier's personnel file. It applies when a church entry, address book, gazette, casualty list, memorial or grave register calls an ancestor a soldier, NCO or officer, or a family account calls him a "Hessian" of the American Revolution. First classify the man by period, army and rank class. Then search only the series that survive for that combination. A regimental canton, a gazette notice or a casualty-list line is a lead with limits. None of them is a birthplace, a death date or an identity.

For using address books to bound a death window, use [city-directory observation workflow](city-directory-observation-workflow.md). For keeping loss, burial and administrative dates as separate episodes, the closest model is [Russian military and repression record episodes](russian-military-repression-record-episodes.md). For any ruling that two entries are or are not the same man, use [evidence/proof judgment](evidence-proof-judgment.md).

## Contents

- 1\. Classify the man before choosing a series
- 2\. Old-Prussian army (1714–1806): check surviving rolls, church books and the canton
- 3\. Imperial officers, active or retired: gazette, chronicle, then a death window
- 4\. First World War casualty lists and memorials: check for a namesake, then check the script
- 5\. Wehrmacht: personnel and loss documents first, then unit records
- 6\. German auxiliaries in the American Revolution (1776–1783): establish the contingent, then search HETRINA
- Output

## 1. Classify the man before choosing a series

Record three things, each with the document that supports it:

- **Period:** Old-Prussian army (1714–1806), Imperial army in peacetime (before 1914, including retired officers), First World War, or Wehrmacht.
- **Rank class:** enlisted or NCO, or officer. The surviving series differ sharply between the two. Do not merge the routes.
- **Army or state:** Prussian, another German state, Austro-Hungarian and so on. Take the regiment's name and number exactly as the entry gives them, for example "Kürassier-Regiment Nr. 10 (Gensdarmes)" [S2].

A further period is German auxiliary troops in British service in America (1776–1783). For Prussian volunteer service in 1813–1815, use the *Nachweisung* route below.

**Route a conscription clue by residence and year.** Establish which state governed the man's residence in the likely call-up year and check the conscription law that applied there [S38]. For a North German Confederation case under the 1867 law, § 17 uses residence at draft age and accounts for a move before the final decision on active service [S39]. For a Bavarian case in 1869, start with Bavaria's 1868 *Wehrverfassung*. The North German law took effect in Bavaria on 1 January 1872, with reservations [S40]. Use the applicable rule to select the draft district and cohort. Require a record of actual service before assigning a unit.

A retired officer who died before or during the First World War belongs in the Imperial-officer route [S1]. If he could have been alive in August 1914, also open a casualty-list row until service evidence settles whether he was reactivated. If the period or rank class is uncertain, open one row for each possibility. Do not pick one.

**Scope of this recipe.** The routes below cover ten combinations:

- Saxon regimental muster lists
- Old-Prussian enlisted men and NCOs
- Prussian volunteers of 1813–1815 (§ 1)
- Imperial Prussian officers, active or retired
- Baden and Württemberg military personnel records, including peacetime rolls and officer files (§ 1)
- First World War casualty-list, memorial and captivity entries, including civilian internment (§ 4)
- First World War hospital-book episodes where the selected holding confirms coverage
- Wehrmacht soldiers
- Prussian military church books for all ranks (§§ 1–2)
- Hesse-Cassel, Hesse-Hanau and Waldeck soldiers in America, 1776–1783 (§ 6)

There is no route here for:

- Old-Prussian officers
- Imperial enlisted men in peacetime outside the Baden and Württemberg route
- full routes for personnel records of armies other than the Prussian one (for selected Baden and Württemberg personnel records, Saxon muster lists and First World War rolls, see below; for the American Revolution, § 6 covers only the three contingents named above)

Do not reuse the Prussian loss findings for those armies. Give each such man a row marked *route not covered here*. Find out which archive holds that state's records before you record any series as destroyed or searched. For Austro-Hungarian service of men from Galicia and Bukovina, see [Route a Galician or Bukovinian record by date, confession and custodian](galicia-bukovina-habsburg-record-routing.md), steps 5 to 8.

**Check Prussian military church books across periods.** The Geheimes Staatsarchiv Preußischer Kulturbesitz in Berlin holds Prussian military church books from about 1666 to 1944 in *VIII. HA, MKB* [S94 @2026-12-12], [S95 @2026-12-12]. Use the regiment or garrison to locate the book, then check its event types and years for the entry you need.

**Browse Saxon muster lists by year and regiment.** For a Saxon muster from 1681 through 1867, start with fonds 11241, *Musterungslisten*, at the Hauptstaatsarchiv Dresden [S80 @2026-12-11]. Select the year in the finding aid and look for the regiment in the item descriptions [S80 @2026-12-11], [S81 @2026-12-11]. Open the item's *Digitalisat* tab where available and browse the regiment's pages for the soldier [S79 @2026-12-11], [S81 @2026-12-11]. If the item has no image tab, record its call number and mark the images unchecked.

**Check the Bamberg company’s campaign register.** For a baptism, marriage or death connected to the Bamberg company of the Franconian Circle Infantry Regiment von Varell, consult *AEB Rep. 90/02 Nr. 1*. The register covers 1757–1762 and 1790–1796. Use the digital copy in the reading room of the Archiv des Erzbistums Bamberg [S77 @2026-09-11], [S78 @2026-09-11].

**Route military subject records by the creating force or agency.** For service from 1867 onward, check the Bundesarchiv’s Militärarchiv in Freiburg for subject files (*Sachakten*), maps, technical plans and photographs [S61 @2026-12-11], [S62 @2026-12-11]. The surviving holdings include records of the Prussian-German army, Imperial Navy, Schutztruppen, Freikorps, Reichswehr, Wehrmacht, and the GDR’s National People’s Army and Border Troops. For Federal Republic records, use the holdings of the Federal Ministry of Defence or the subordinate military or civilian body that created the records [S62 @2026-12-11].

In invenio, browse the holdings tree by period and force or search for the unit or office by its documented name [S63 @2026-12-11]. For First World War hospital books and Wehrmacht personnel files, follow the person-specific routes in §§ 4–5.

**First World War soldier of a non-Prussian army.** Write to the archive that holds that state's army records:

- **Bavaria:** Bayerisches Hauptstaatsarchiv, Abteilung IV Kriegsarchiv, Munich [S9]. Its Kriegsstammrollen (wartime muster rolls) of 1914–1918 are on Ancestry as "Bavaria, Germany, World War I Personnel Rosters, 1914-1918" [S10].
- **Württemberg:** Hauptstaatsarchiv Stuttgart [S9]. The Kriegsstammrollen are filed by unit, for example M 493 for the Landsturm infantry battalions, and some volumes are online [S11].
- **Baden:** Generallandesarchiv Karlsruhe [S9]. The Kriegsstammrollen of 1914–1918 are in 456 C and the Kriegsranglisten in 456 D [S11].
- **Saxony:** Hauptstaatsarchiv Dresden [S9]. Personnel lists of 1914–1918 survive in at least some units' files, so ask for the unit's finding aid [S13].

- **Start with the personal fields in the Bavarian wartime roll.** A search-result snippet from the archival catalogue identifies the birth date, birthplace, residence and occupation among the left-page personal fields [S129†]. If the spread places them on the left page, read that page first and leave unclear service abbreviations open. Check the headings on the roll image and record any birth date, birthplace, *Wohnort* (residence) and occupation. Record the parents’ names and residence under their own heading. Keep birthplace, the soldier’s residence and the parents’ residence as separate observations even when they all give the same place. Use the names and places to choose the parish or civil registers to inspect. This guidance is based on the available excerpt. [S130]

- Check column 7 on the roll image for the wife’s given names and surname or an explicit *ledig* (unmarried) notation. Use a spouse’s name as a lead to the marriage entry. Treat *ledig* as the status reported in the roll and leave any later marriage open. Record an explicit *Zahl der Kinder* (number of children) separately. Leave blank fields open, and leave the children’s names unresolved until a record names them and connects them to the soldier. Compare birth dates and towns across plausible entries before assigning a count. A transfer can produce another unit entry, and the rosters described include a separate register for soldiers who died. [S131]

For Baden or Württemberg, identify the regiment or equivalent unit, then the company or squadron. Browse the matching rolls in the Landesarchiv’s online finding aid. The archive describes digitized Baden rolls for 1914–1918 in Karlsruhe’s 456 C and digitized Württemberg rolls from the nineteenth and twentieth centuries in Stuttgart. Check the volume’s own name register when present, including after a name-only catalogue miss [S53 @2026-12-08].

Most Prussian army files burned at Potsdam in 1945 [S9]. For a Prussian soldier, use the casualty lists and the hospital books (§ 4) instead.

### Baden and Württemberg personnel records

**Choose the file or roll by rank and service years.** For Imperial-era enlisted men and NCOs, select the unit’s peacetime or wartime *Stammrolle* [S53 @2026-12-11], [S85 @2026-12-11]. For Baden officers, browse the *Personalakten* finding aid for Karlsruhe’s 456 E [S53 @2026-12-11]. For Württemberg officers, start with Stuttgart’s M 430/1–4 for the *Personalbogen* introduced in 1874 [S86 @2026-12-11].

**Use the personnel entry to fill civilian gaps.** In nineteenth- and early twentieth-century rolls and personnel files, record any stated birthplace or other place of origin, marital status and occupation alongside the dates of service [S84], [S85]. Keep each place under its recorded label and use the civil details to choose the next parish or civil register to inspect.

### Prussian volunteers of 1813–1815

**Check the 1863 *Nachweisung der freiwilligen Jäger und Volontairs*.** Use it to trace Prussian Jäger, Volontairs and other volunteers who served in 1813–1815 [S125], [S126]. According to CompGen’s project announcement, the compilation can fill gaps left by lost unit records [S124†], [S31].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The volunteer-list query sends the historical volunteer’s surname or reported 1862 residence to CompGen. Omit living people’s details and clear the gate in `SKILL.md` before submitting it.

**Search the Prussian volunteer index in DES.** The AMF and CompGen transcription is complete [S125 @2026-12-12], [S128 @2026-12-12]. Use the historical volunteer’s surname or the *Wohnort 1862* field in the [*Freiwillige Jäger und Volontairs* search form](https://des.genealogy.net/jaeger/search) [S127 @2026-12-12].

**Browse the printed volume by branch and unit.** The print edition has neither a name nor a place index [S125]. If a targeted name or place lookup in print misses, leave the presence of an entry unresolved and browse the pages for the documented branch and unit [S126].

**Keep service open after a miss in the volume.** The compilation covers respondents to the 1862 appeal who were reported alive on 15 December 1862 [S125], [S126].

**Date residence and social standing to 1862.** Record any birth date, campaign years, battle counts, decorations and wounds given. Use 15 December 1862 for the reported residence and occupational or social status. Record service separately under the campaign years given in the entry [S125], [S126].

## 2. Old-Prussian army (1714–1806): check surviving rolls, church books and the canton

- **Check the unit against the surviving muster rolls.** Most Prussian Stammrollen were destroyed in 1945. For a pre-1806/07 regiment start in GStA PK, IV. HA Rep. 11. The archive also identifies cabinet holdings I. HA Rep. 96 and 96 A and an inventory for eighteenth-century rolls preserved in civil files [S31 @2026-11-19]. A published extract for Regiment Prinz Heinrich (1777/78) cites *Rep. 92 B V.1* [S6 @2026-11-19]. Verify that older reference against the catalogue. Record the result for the specific unit and year.

- **Search military church books by regiment and garrison.** Check the GStA PK finding aid *VIII. HA, MKB* for the congregation, register type and years [S32 @2026-11-19]. Try the Berlin and military church-book scans identified in the forum [S2 @2026-11-19]. A published extract places Regiment des Königs Nr. 18 under Wehrkreis-Pfarramt Spandau [S6 @2026-11-19]. For Regiment Prinz Heinrich, look for Friedrich Bengs’s extracts from the marriage registers for 1756–1806 in *Familiengeschichtliche Blätter* (1934–36) [S5 @2026-11-19].

- **Search the local parish as well as the military congregation.** A Brandenburg database led a researcher to the NCO’s 1718 marriage in the rural parish of Satzkorn on Archion, where neither parents nor birthplace were recorded [S2]. Carry the spouses’ names to their children’s baptisms.
- **For a marriage entry, record its type.** The published extract from the regiment's marriage registers lists entries as "banns or marriage consent" (Aufgebot oder Konsenserteilung), with origin and confession as stated [S5]. Record which type the entry is, or record that the publication does not say. A consent date is not a wedding date.
- **Use the canton as a ranked list of places to search, not as a birthplace.** Look up the regiment in Lyncker, *Die altpreußische Armee 1714–1806*:
  - For Kürassier-Regiment Nr. 10, a participant cited vol. I, p. 169 for the districts Halberstadt, Jerichow and Prignitz [S2]. Verify that page and the extent of the canton for the relevant period before assigning a place. A reported 1755 baptism under a rare surname in Halberstadt’s Reformed congregation supplies a parish to check for relatives [S2].
  - Two finding aids are worth knowing. A participant pointed to a FamilySearch catalogue item titled *Die altpreußische Armee 1714–1806 und ihre Militärkirchenbücher* [S2]. Wolfgang Eger's *Verzeichnis der Militärkirchenbücher in der Bundesrepublik Deutschland* (Neustadt/Aisch; vol. 1 1993; vol. 2 1996, covering the new federal states and the Roman Catholic church) indexes military church books by holding [S7]. Check the holdings either one lists before you rely on it.
- **Test a later civil occupation against the family as well as the surname.** A participant linked an NCO to a 1748 house grant in Dahme to the widow of an armoury clerk who shared his rare surname [S2]. Retrieve the grant, identify the widow and compare the marriage and burial entries in Dahme before joining the two careers.

### Glatz (Kłodzko) garrison church books

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Glatz DES name query sends the historical subject’s name to CompGen. Omit living people’s details and clear the gate in `SKILL.md` before submitting it.

**Search the Glatz military church-book index in DES.** In *Kirchenbücher Garnison Glatz*, look for baptisms, marriages, *Dimittierungen* and deaths from *Infanterie-Regiment Nr. 33-1* (1741–1791) [S64 @2026-12-11], [S65 @2026-12-11], [S66 @2026-12-11]. The project coordinators suggest using the asterisk (`*`) wildcard in the name search because they indexed spellings as written [S64 @2026-12-11], [S67 @2026-12-11].

**Check the dates for the event type.** Matricula lists baptisms for 1741–1772, marriages for 1741–1777 and deaths for 1747–1791 within volume 33-1. For later baptisms or marriages, check the relevant dates in volume 33-2 [S66 @2026-12-11]. Use the volume and page from a DES hit to locate the entry in Matricula [S70 @2026-12-11].

**Select the death book by regiment and year.** Extend the Glatz DES search to death books 33-3 and 33-4 (1795–1809) or 47-1 through 47-4 (1782–1809). Take the volume and page to the corresponding register image in Matricula’s GStA PK collection *Garnisons-Kirchenbücher Glatz* [S73 @2026-09-11], [S66 @2026-09-11], [S74 @2026-09-11]. For a baptism or marriage in Regiment No. 47, select the book by event and year from volumes 47-5 through 47-7 in the same collection. Browse the relevant volume after a DES miss [S66 @2026-09-11], [S75 @2026-09-11].

**Check volume 33-1 for Infantry Regiment No. 49 (Füsiliere).** Include the volume’s baptism entries in the search and take the regiment from the entry itself [S73], [S66]. If the record names the chief as *Seehrs*, compare the name with Philipp Loth von Sers [S73], [S76].

**Search for Glatz civilians among the baptismal sponsors.** Include sponsor hits (*Paten*) in the Glatz DES name search even when the subject has no known military connection [S64 @2026-12-11], [S68 @2026-12-11].

**Read the baptism entry for places and roles.** Record the birth and baptism places separately when stated. The Glatz book includes birth or baptism places outside the garrison [S64]. Read the sponsor label *Alumni Jesuit* as pupils of the Jesuit college [S64], [S69].

**Extract origins from marriages and permissions.** In both types of entry, look for the soldier’s and bride’s places of origin and the bride’s father’s occupation [S64], [S70]. If an origin reads *Böheim*, preserve that wording and use Bohemia (*Böhmen*) as the region to search [S64], [S71].

**Follow a *Dimittierung* to the wedding parish.** Record it as permission for a wedding elsewhere and keep its date separate from the wedding date [S64], [S72]. Look for the wedding in the parish named as the destination in the permission. If the permission gives no destination, start with the parish where the bride lived [S64]. If the local register is lost, look for the permission in the military church book and follow any origin and family details it gives. Leave the wedding unresolved until another record establishes it [S64].

## 3. Imperial officers, active or retired: gazette, chronicle, then a death window

- **Militär-Wochenblatt.** Distinguish the periodical, which began in 1816, from its *Beiheft* (1843–1926) when choosing a catalogue entry [S33], [S34]. Consult the half-year volume’s contents under *Biographisches* for promotions, transfers and deaths [S1]. For a missing issue, check the Deutsche Digitale Bibliothek, the Elbląg library, UB Potsdam and the Internet Archive. Record the library, volume and pages actually inspected.
- **Regimental chronicle and Ehrentafel.** Check each regiment’s chronicle for promotion, transfer and retirement dates, then verify notices by date. A 1910 chronicle recorded an officer’s China campaign of 1900/01, before he joined that regiment [S1]. Record which years and personnel the roll of the fallen covers before interpreting a miss. Use the regiment’s GenWiki bibliography to locate editions.
- **Reichsanzeiger.** Look up each dated transfer or promotion in Mannheim University Library’s digitised *Reichsanzeiger* or the Deutsches Zeitungsportal [S1], [S35]. Cite the newspaper issue, date and page.
- **Bound the death search.** Use a dated event that establishes the officer was alive, such as his retirement, as a starting point. Check both name and street sections of the [city directory](city-directory-observation-workflow.md). One retired captain appeared as *Hauptm. a.D.* in 1912 and disappeared from both sections in 1913. A researcher subsequently found a death notice in the *Norddeutsche Allgemeine Zeitung* [S1]. Search beyond the first missing year in the Deutsches Zeitungsportal or ZEFYS, and take an upper bound from a dated death or widowhood record.
- **Keep reactivation open after a casualty-list miss.** Seek a dated service or discharge record and check the coverage of any separate lists of deceased active and retired officers. Record the specific lists and years searched. The forum did not establish how far those officers’ lists continued into the war [S1].
- **Civil death registers.**
  - A death is registered at the registry office for the place where it happened (§ 28 PStG). A death while travelling or at a spa is therefore registered there, not at the home address. [S14] A participant made the same point [S1].
  - For a fallen soldier, also search the registers of his birthplace and last residence; the same participant said such deaths are often registered there instead [S1].
  - The continuation period for death registers is 30 years (§ 5(5) PStG); after it ends, § 7(3) requires the records to be offered to the responsible public archive under its archival rules. Confirm the actual custodian rather than assuming a transfer is complete. Access during the continuation period follows § 62 PStG; establish which applicant category applies before requesting an entry. The Sonderstandesamt Bad Arolsen death-register continuation period is 80 years. [S14]
  - Search the widow’s remarriage file and the offices where the banns were posted. One surviving file contained only the banns certificate and supplied no proof of the first husband’s death [S1].

## 4. First World War casualty lists and memorials: check for a namesake, then check the script

Search the German casualty lists in CompGen's free name index of the *Deutsche Verlustlisten* 1914–1919 at des.genealogy.net. Volunteers entered over 8.5 million entries from the printed lists, recording the name and the birthplace [S16 @2026-11-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The German casualty-list query sends the historical soldier’s surname to CompGen. Omit living people’s details and clear the gate in `SKILL.md` before submitting it.

**Start with the soldier’s surname in CompGen DES.** Follow the advice from the available excerpt of Mosolf’s post [S113 @2026-12-12]. In the [German casualty-list search form](https://des.genealogy.net/eingabe-verlustlisten/search?lang=de), fill in *Nachname* and leave *Vorname* blank for the first pass [S114 @2026-12-12], [S115 @2026-12-12].

Each result names the list it came from, for example "Preußen 665" or "Bayern 427", and gives a status such as *gefangen* (captured), the list date and a link to the scanned page [S17 @2026-11-12], [S18 @2026-11-12], [S19 @2026-11-12]. It gives the regiment only where the printed list did: from 1916 until the end of the war the lists omitted it [S20 @2026-11-12]. Open the scan before you record the entry.

Expect several entries for one man. A later list can print his name again under *Berichtigung früherer Angaben* (correction of earlier information) with a new status [S18]. The researchers of a study built on this index used machine learning to merge possible repeat entries for the same person, CompGen reports [S15]. Collect every entry under his name and place, and record each list number, date and status as a separate episode before you call him wounded, captured or fallen. Treat the place as a lead to the birth register, not as his birthplace.

**Read the casualty status in German.** Read *gefallen*, the wording in Russell’s example from the available excerpt [S119], as “reported killed in action” [S122]. Record *gestorben an seinen Wunden* as “reported dead of wounds” [S123].

**Search the CompGen transcription locally.** Download [*Deutsche Verlustlisten des Ersten Weltkriegs – Datensammlung*](https://doi.org/10.5281/zenodo.18330751) from Zenodo [S92 @2026-12-12], [S93 @2026-12-12]. Filter by name, then compare the recorded place and any recorded birthday [S92 @2026-12-12]. Keep candidates with missing birth details. When a row in the download and a hit in DES point to the same printed entry, count the entry once.

Use MyHeritage’s *Germany, World War I Casualty Lists, 1914-1919* as a second index when a CompGen entry leaves a namesake unresolved or a name search comes up empty [S55 @2026-12-11]. According to the collection announcement and catalogue, an index entry can give a rank, casualty status, birth date, residence and death date [S54† @2026-12-11], [S55 @2026-12-11]. Check the place wording on the printed page before treating the indexed place as residence. Leave the birth year blank if the list gives only a day and month, and record any explicitly stated death date separately from the list’s publication date [S56 @2026-12-11].

Based on the available excerpt, verify the indexed casualty status on the printed entry. Record whether it reports death, wounds, missing status, capture or release. Log release separately from capture, and preserve any later correction as its own report. Assign an event date only when the evidence supplies one. Leave the soldier’s fate open after a missing report. This guidance is based on the available excerpt. [S132]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Ancestry name search sends the historical soldier’s name to Ancestry. Omit living people’s details and clear the gate in `SKILL.md` before submitting it.

**Open the numbered casualty list on Ancestry.** Use Ancestry’s *Germany, World War I Casualty Lists, 1914-1919* when following an older citation to *World War I Casualty Lists, 1914-1917* [S82 @2026-12-11], [S83 @2026-12-11]. If you have the issue number, browse to it directly. Otherwise search for the soldier by name [S83 @2026-12-11]. Open the issue image and record its number and publication date [S82 @2026-12-11].

For a man who served in the Imperial Protection Force (*Kaiserliche Schutztruppe*), search CompGen’s separately numbered Schutztruppe issues and its list of released exchange prisoners [S57 @2026-12-11]. MyHeritage describes its index as covering the Prussian, Bavarian, Saxon and Württemberg armies and the Imperial Navy, with the Schutztruppe excluded [S55 @2026-12-11]. Treat a MyHeritage miss as a limit of that index and leave the soldier’s wartime fate open.

- **Test both given names in the local family books and original registers.** Search the birth village and the wife’s village around both reported years, and record where a namesake could still be missing. In a Vaskút case, a wounded man in the 1915 list had the documented given name but a different birth year and the wife’s village, while the 1916 death list and the memorial used another given name in German and Hungarian [S3].
- Inspect the original handwriting for an abbreviation such as *Jos.* or *Joh.* before treating Josef and Johann as different men. A participant proposed this misreading in the Vaskút case. Check the memorial’s language as well as its spelling [S3].
- A one-year difference in birth year, or a mismatch between birthplace and residence, ranks a candidate lower but never excludes it. Record the wounding and the death as separate episodes ([episode discipline](russian-military-repression-record-episodes.md)).
- Give the inference and its limits, including the family books, indexes, original registers and years searched for namesakes. Use the original entries to resolve disagreements among the compiled family books [S3]. Leave the identity ruling to [evidence/proof judgment](evidence-proof-judgment.md).

**Use dated unit engagements to narrow the death search.** If the personnel file is missing, use the regiment and division documented for the casualty window, following Russell’s example from the available excerpt [S119]. Compare the dates and places in the regimental battle calendar (*Gefechtskalender*) or divisional history with the independently established casualty window [S120]. Use overlapping engagement locations as search leads. Require a record naming the soldier before assigning a place of death.

Look for the regiment’s history under *Bücher und Broschüren* in the Württembergische Landesbibliothek’s *Themenportal Erster Weltkrieg* [S121 @2026-12-12]. For a divisional history (*Divisionsgeschichte*), search the Bundesarchiv’s Freiburg library catalogue by unit [S110 @2026-12-12] [S111 @2026-12-12].

### When a German soldier was reported captured or a civilian interned

For a German soldier reported captured or a German civilian reported interned in 1914–1918, search MyHeritage’s *Germany, World War I Prisoners of War and Internees, 1914-1918* [S58 @2026-12-11], [S59 @2026-12-11]. Compare the indexed birth date, birthplace and residence to distinguish namesakes. Record any capture or internment date, camp location, rank and stated status [S59 @2026-12-11]. A camp name alone leaves civilian or military status open.

Use the index as a lead to the International Committee of the Red Cross (ICRC) records it draws on [S59 @2026-12-11]. Search the ICRC catalogues by name. Check both military and civilian catalogues if status is unclear, and follow each card reference to its list image [S60 @2026-12-11]. Record the list reference and the event it documents. A family inquiry card or a search miss leaves captivity unresolved [S60 @2026-12-11].

### When a First World War personnel file is missing: seek a hospital-book episode

A lost personnel file need not end a service inquiry. The 2022 Bundesarchiv presentation
describes surviving Krankenbuchlager material and *Lazarettbücher* that can document
particular hospital stays [S8]. Select this route for the period and holding actually
confirmed by the custodian; it does not extend the Prussian loss findings to other armies.

The surviving books of the Krankenbuchlager Berlin, which held the hospital books of
Prussian soldiers, are in the Bundesarchiv [S12 @2026-12-12]. Address a hospital-book enquiry
to the Abteilung Deutsches Reich at Berlin-Tegel. It took over person-related enquiries about
military personnel up to 1945 from Freiburg on 1 September 2025. The archive lists the Prussian
army's hospital books (PH 22-II) among the holdings scheduled to move from Freiburg to Tegel
from March 2026 [S21 @2026-12-12]. The depots for the other armies in Dresden, Stuttgart and Munich were
destroyed in the Second World War, but the same older page says the books of later depots in
Kassel and Munich were brought together at the Krankenbuchlager Berlin in 1964
[S12 @2026-12-12]. For a Bavarian soldier, ask the Bundesarchiv whether a hospital book
survives before you record the route as destroyed.

1. Give the archive the independently supported name, birth details and any hospital,
   unit or date clues you have. Ask which surviving hospital book or associated finding
   reference could cover that episode, who now holds it and what the current request
   terms require. Preserve the reply and book/entry reference separately from the
   missing personnel-file result.
2. Request the identified entry. The presentation describes collective pages containing
   several patients, with scans sometimes masking other people's entries [S8]. Ask for
   the relevant entry under the custodian's reproduction conditions; a collective page
   is not automatically available in full.
3. Extract the fields actually present: identity or identification-tag detail, incoming
   unit, admission date, hospital, diagnoses, named relatives and discharge or transfer
   destination. Keep a return-to-duty entry and its named unit as a separate dated
   observation. The presentation describes these possible fields, not a standard form
   or a promise that every entry contains them [S8].
4. Use an actual transfer, hospital or unit reference to select the next record to ask
   about. Compare the person across the linked entries before joining the episodes;
   preserve conflicting dates and unresolved names. A relative named in the book is
   a recorded relationship claim to test, not an identity ruling.
5. Return the book/entry locator, inspected extract, dated admission/discharge/transfer
   observations and remaining gaps. A hospital stay establishes only the episode the
   record documents, not continuous service or a complete military history.

## 5. Wehrmacht: personnel and loss documents first, then unit records

**Privacy gate:** <!-- privacy-gate: request --> A request for a Wehrmacht soldier's personnel documents sends his identity and any required proof of your kinship to the Bundesarchiv. The same applies to a Waffen-SS personnel request. Clear the privacy gate in `SKILL.md` before sending either request. The subject or relatives named in the file may be living.

**Request the man's documents from the Bundesarchiv.** Use its guide *Personenbezogene Unterlagen militärischer Herkunft* [S105 @2026-12-12], [S21 @2026-12-12]. Direct personnel inquiries about Wehrmacht Army or Luftwaffe service, or Navy service below admiral rank, to the Abteilung Deutsches Reich at Berlin-Tegel [S21 @2026-12-12]. Direct Waffen-SS personnel inquiries to the same department at Berlin-Lichterfelde [S21 @2026-12-12].

If a source also points to service in a Polish unit under British command, [check the change of forces](polish-wwii-army-ussr-record-recovery.md#check-a-possible-change-from-the-wehrmacht-to-polish-service).

**Include the WASt central personnel card in the Berlin-Tegel inquiry.** Specify *Zentrale Personenkartei*, B 563-1 KARTEI [S109 @2026-12-12], [S21 @2026-12-12]. Read both sides and any continuation cards. Record each stated place and wound with the date, event and report type given [S108 @2026-12-12], [S109 @2026-12-12]. Leave postings between reported events open.

- **Ask which surviving WASt records give a birthplace, division or regiment.** Use those records for the Wehrmacht inquiry [S4]. Log the request separately from the Volksbund inquiry.
- **Ask what supplied the Volksbund birthplace.** Save the grave entry’s spelling and the date and outcome of any source inquiry. If a reply is pending, keep the birthplace provisional and search personnel and civil records independently [S4].
- **Use the unit to select the files.** NARA identifies *Records of German Field Commands: Divisions* as microfilm publication T315 [S36]. Use the division guide to find dated files and any regimental daily orders (*Tagesbefehle*) [S4]. Keep unit events separate from dated appearances of the individual.
- **Compare loss and grave cards from the same company and date.** Search Ancestry’s *Deutschland, im Kampf gefallene Soldaten, 1939–1948*, and cite each card’s BArch B 563-2 KARTEI reference. Record the original place wording, grave number and cause of death separately. In one search several cards placed men in the same numbered comrades’ grave, while a civil certificate repeated a reported place across the border [S7], [S37]. Check the historical map before identifying the locality. The cards rarely include 1945 graves and omit postwar reburials [S37].
- **Check the source of a postwar birthplace before choosing a parish.** A 1949 marriage extract gave *Josefsdorf* for the bride’s deceased father, while the grave index gave *Josefin* [S4]. Seek an independent mention. List each candidate, parish, year and register examined. The researcher reported misses in three West Prussian Josefsdorfs. Four Ukrainian candidates were proposed, but the reported check covered the 1902 Protestant baptism books of Roshischtsche and Luzk [S4]. Keep any unexamined jurisdiction or confession open.

**Reconstruct the division’s deployments from Freiburg records.** Take the documented division and dates to the Militärarchiv’s holdings in invenio. Look for its war diaries (*Kriegstagebücher*) and annexes under the operations section (*Ia*), and check for military situation maps (*Lagekarten*) among the annexes [S112 @2026-12-12], [S110 @2026-12-12]. Search the Freiburg library catalogue for a divisional chronicle (*Divisionsgeschichte*) [S108 @2026-12-12], [S111 @2026-12-12]. Use the diaries and maps to date the unit’s movements. Check a postwar chronicle against the surviving wartime files.

**Read the loss card for birth as well as death.** Record any birth date and birthplace stated on the card image alongside the death details [S106], [S107], [S37]. Use the birth details to identify the civil birth register to check.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Prague Wehrpass name query sends the subject’s name to the Central Military Archive in Prague. Keep living relatives’ details local and clear the privacy gate in `SKILL.md` before submitting it.

**Check Prague’s Wehrpass collection.** For a Second World War service lead, especially one pointing to the Waffen-SS, check the Vojenský ústřední archiv (Central Military Archive) in Prague alongside the personnel files [S101 @2026-12-12], [S102 @2026-12-12], [S103 @2026-12-12]. Look for the soldier by surname under [*Kartotéky*](https://www.vuapraha.cz/kartoteky/) [S102 @2026-12-12], [S104 @2026-12-12]. The published selection contains identity pages from about 1,160 passes, mostly for Waffen-SS members [S102 @2026-12-12]. Record a miss against this selection only.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The East Belgian loss-card lookup sends the deceased soldier’s name to Ancestry. Keep any survivors’ details local and clear the privacy gate in `SKILL.md` before submitting the query.

**Follow an East Belgian memorial card to the loss index.** If a Second World War memorial card (*Totenzettel*) from Belgium’s East Cantons points to Wehrmacht service, search for the soldier by name in Ancestry collection 61641, *Germany, Military Killed in Action, 1939–1948* [S98 @2026-12-12], [S99 @2026-12-12], [S100 @2026-12-12]. Compare the death details on the notice and the loss card before linking them.

### A Wehrmacht identity tag from a grave recovery

**Check whether the service branch can be searched.** The Bundesarchiv’s tag guidance lists Navy, Luftwaffe and SS requests for processing [S88 @2026-12-11]. Its temporary-closure notice lists the Wehrmacht tag registers in B 563 as unavailable for use [S91 @2026-12-11]. Keep an Army tag lookup pending until the relevant registers can be searched.

**Privacy gate:** <!-- privacy-gate: request --> The tag-holder request sends the former wearer’s tag inscription as a transcription or photo and the applicant’s details on the signed form to the Bundesarchiv. Omit living relatives’ details unless required and clear the privacy gate in `SKILL.md` before sending.

**Request a tag-holder lookup from Berlin-Tegel.** Send the Bundesarchiv a completed, signed *Benutzungsantrag* with the tag’s unit lettering and personal number together. A photo can supply the inscription if it is legible [S88 @2026-12-11].

**Use the dated personnel report for the posting.** Record the unit lettering under the tag inscription. Follow the *Veränderungsmeldungen* (personnel movement reports) to the latest dated entry for the identified soldier [S89], [S90]. Assign the unit named in that entry to its documented date and leave the unit at death open unless a record establishes it. In the published grave identification, the last report named a different unit from the one stamped on the tag [S87], [S90].

### When a wartime notice reports the soldier missing

Record the last known letter to the family as dated contact and the commander’s *Vermisstenmeldung* as a dated notice [S108], [S49]. Use the engagement and captivity reports to add separately dated events to the timeline wherever the sources supply dates. Keep the disappearance date open unless a source places the loss on a particular date [S108], [S49]. Preserve a report’s uncertainty about how capture happened. Attribute any sighting of the soldier dead in captivity to the prisoner who reported it, and record the sighting date separately from any stated death date [S108], [S49].

### When a DRK tracing letter still lists the soldier as missing

Record the letter date and any last sighting or loss date it gives. Keep *missing* as an unresolved tracing status and leave the soldier's fate open [S49]. Compare the reported loss date or window with independent entries for the same man. Check hospital admission or discharge [S12], files for injured veterans (*Versorgungsakten*) [S50], civil registration [S51], and employment periods on social insurance records [S52]. Match the identity details and record each event date separately from its filing date. If an entry places him alive after the reported loss, record the event and its locator as evidence of survival to that date.

In one published family account, a tracing reply still listed the soldier as missing despite his reported postwar registrations [S48].

### A possible Stalingrad posting or loss

Check the personnel and loss records above for the soldier's last documented unit and status [S41 @2026-11-22]. If his fate is unknown, browse the DRK-Suchdienst *Vermisstenbildlisten* by field-post number, unit address or unit location, or use the number or location of a known POW camp. Scan the resulting list for the soldier's name. The lists document tracing inquiries, so a miss leaves the soldier's fate open [S42 @2026-11-22].

If the service evidence points to the 6th Army, use *Armeeoberkommando 6* and the relevant dates to find unit records in NARA's catalogue, RG 242, microfilm T312 [S36 @2026-11-22], [S43 @2026-11-22]. Compare the Bundesarchiv's RH 20-6, starting with RH 20-6/216 for the advance on Stalingrad through October 1942. Distinguish the army that fought at Stalingrad from the 6th Army re-formed in 1943 [S44 @2026-11-22]. Use each unit record for the dates it covers and require a named record to place the individual there.

## 6. German auxiliaries in the American Revolution (1776–1783): establish the contingent, then search HETRINA

Use this route when a family account or a later record calls a man a “Hessian” who served with the British in America. Record the claimed regiment, capture and American place separately. The surviving monthly lists and the prisoner route can test a family’s Virginia connection once the man and his contingent are identified [S22], [S26].

- **Establish the contingent first.** Six principalities supplied troops to Britain: Hesse-Cassel, Brunswick-Wolfenbüttel, Hesse-Hanau, Ansbach-Bayreuth, Waldeck and Anhalt-Zerbst. Their men were all called Hessians, whatever their state of origin [S25]. Take the contingent from a record that names his regiment, not from the family's label. If no record names it, open one row per possible contingent (§ 1).

- **Search HETRINA for Hesse-Cassel, Hesse-Hanau and Waldeck men.** HETRINA (*HEssische TRuppen IN Amerika*) records the men of those three contingents by name, with biographical and source details for each. It is searchable online as a module of the Landesgeschichtliches Informationssystem Hessen (LAGIS), linked from the Hessisches Landesarchiv's genealogy pages [S23 @2026-11-16]. The module holds records on about 30,000 soldiers who served in America in 1776–1783 [S24 @2026-11-16]. Its printed edition is the series *Hessische Truppen im amerikanischen Unabhängigkeitskrieg* [S26 @2026-11-16]. Record each entry with the source references it gives.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The HETRINA surname query sends the historical soldier’s surname to LAGIS. Omit living people’s details and clear the gate in `SKILL.md` before submitting it.

**Start with the soldier’s surname in HETRINA.** Use the surname-first search shown by the presenters [S22 @2026-12-12]. In [HETRINA’s *Erweiterte Suche*](https://lagis.hessen.de/de/personen/hessische-truppen-in-amerika/erweiterte-suche?trunkieren=1), enter the surname in *Name* under *Zur Person* and leave *Vorname* blank for the first pass [S96 @2026-12-12]. Use the cited records to establish service and identity.

- **Read a HETRINA miss narrowly.**
  - HETRINA does not cover Brunswick, Ansbach-Bayreuth or Anhalt-Zerbst men. Give such a man a row marked *route not covered here*. The FamilySearch Wiki article on Hessian soldiers lists separate name lists for those contingents and calls the Anhalt-Zerbst list incomplete [S25 @2026-11-16].

  - HETRINA was cut down to what fitted an 80-column punch card, mostly from the regiments' monthly lists (*Monatliche Listen*) [S26]. A miss is a miss in that compressed index, not in the rolls.

  - Search surname forms attested in America alongside German forms supported by family records. The lecturer’s unsuccessful search under the American name left a possible name change unresolved [S22]. Record the forms and contingent searched before interpreting a miss.

- **After a hit, open the monthly lists.** For each man whose status changed since the previous month's report, the monthly lists give the complete date where HETRINA gives month and year, and they hold detail HETRINA left out. The Johannes Schwalm Historical Association's scans of the Hesse-Cassel, Hesse-Hanau and Waldeck lists are PDFs on Kutztown University's "Schwalm Marburg Files" page, listed by unit and Marburg file number [S26 @2026-11-16]. Record the file number and each dated event as its own episode.

**Use Arcinsys to locate the archival file.** When a HETRINA hit gives a Marburg reference, follow its link to Arcinsys and open the scan if offered [S118 @2026-12-12]. If you have the regiment but no name hit, open the [*Hessische Truppen* catalogue search in Arcinsys Hessen](https://arcinsys.hessen.de/arcinsys/einfachsuchen.action?__checkbox_rechercheBean.hasdigi=true&methodName=einfach&pageName=einfachesuche&rechercheBean.bis=&rechercheBean.defaultfield=&rechercheBean.defaultfield_widget=hessische+truppen&rechercheBean.einfacheSucheRadioName=alle&rechercheBean.von=) that CompGen points to [S116 @2026-12-12]. Its results span several periods, so use the regiment and campaign dates to select file descriptions [S117 @2026-12-12]. Log which files the catalogue leads to and require a record naming the soldier to establish his service.

**Follow up a Marburg miss.** Take the suggestion from the available excerpt of Just Genealogy [S45] and look up the man in Clifford Neal Smith's indexed *Muster Rolls and Prisoner-of-War Lists in American Archival Collections* (German-American Genealogical Research Monograph no. 3, FHL 973 W2smn no. 3) [S46]. Check which lists cover the man's regiment and dates, then follow any hit to the original roll or prisoner list named in the compilation [S47]. Limit a miss to the lists you checked.

- **Treat the Schwalm collection and compiled lists as secondary.**
  - Franklin & Marshall College in Lancaster, Pennsylvania, holds the association's research collection. It no longer answers genealogical inquiries by email, phone or mail, and it does no research on specific soldiers; researchers use the collection in person by appointment. The college calls the collection secondary and limited on specific soldiers, often holding little beyond the association's online registry and journal profiles, and warns against a long trip just to use it. Check the inventory and the journal name index linked from its collection page before anyone plans a visit, and do not draft a research question to the college [S27 @2026-11-16].

  - For a man said to have stayed in America, check John Merz's "Hessians remaining in America" listing on the AMREV-HESSIAN RootsWeb site. Its introduction says each entry codes events such as discharge, desertion, marriage, a land grant or petition and a Quebec census listing against numbered sources; it calls the list by no means complete, and the page was last updated in 2006. The live site refused automated access, so the introduction was read in an Internet Archive capture [S28 @2026-11-16]. Follow each numbered source to the record it names. An absence from the list proves nothing.

  - The presenters point to AMREV-HESSIAN for further leads [S22 @2026-12-12]. For a Waldeck soldier with a Gulf Coast clue, use the browser’s Find on Merz’s [*Waldeck Deserters in Louisiana*](https://www.amrevhessian.org/wd.htm). The list covers reported desertions and deaths on the Gulf Coast [S97 @2026-12-12]. Use a reported place and date to look for the corresponding military record.

- **Test a family placement against his capture.** Take the capture from his own service entries, then compare the camp sequence.
  - Saratoga (1777), the Convention Army: held near Boston, then from January 1779 at the Albemarle Barracks about five miles northwest of Charlottesville, Virginia. The Hessian prisoners stayed there until February 1781 and were then sent north, first to Winchester and then on to Maryland [S29].
  - Yorktown (1781): the prisoners, who included German auxiliaries of the Bayreuth Regiment, passed through Williamsburg on the march north and were split between a camp outside Winchester, Virginia, and Fort Frederick, Maryland, whose group was moved on to the town of Frederick. From January 1782 the prisoners at Frederick and Winchester were moved to Lancaster, Pennsylvania, and some were held at York. Many deserted to settle in Virginia, Maryland and Pennsylvania [S30].
  - A Bayreuth man taken at Yorktown falls outside HETRINA. A later home near a camp fits that capture but does not prove it.

## Output

1. **Routing table:** one row per period, army and rank-class route. For each series give its status: *destroyed*, *surviving and searched*, *surviving but not online*, *not yet asked*, or *route not covered here*, with the locator or URL used.
2. **Canton list:** the districts and towns from Lyncker with volume and page, ranked, each labelled as a search area.
3. **Notices:** Militär-Wochenblatt year, half-year, page and the digital library used; chronicle title, edition and page; Reichsanzeiger issue and date.
4. **Death window:** earliest bound (leaving the army), the last address-book listing and the first inspected absence, any latest bound with the dated death or widowhood evidence behind it, and the newspapers and registers searched, with each register's place of death and access status.
5. **Casualty-list identity notes:** the namesake search (books, indexes, years), any script or language confusion considered, and the inference as worded.
6. **WWII leads:** Bundesarchiv request log (department addressed and date), Volksbund query and reply status, regiment and division, and NARA unit-record leads (microfilm series and unit). Keep these separate from personal documents.
7. **Hospital episodes:** custodian reply and current request terms, hospital-book and entry references, inspected or restricted reproduction, actual admission/discharge/unit/transfer fields, and unresolved links between episodes.

8. **Revolutionary War auxiliaries:** the contingent and the record that names it (or one row per possible contingent), each HETRINA name form searched with its result and source references, the monthly-list file numbers and dated events opened, Schwalm-collection and Merz leads labelled secondary, and the capture event compared with the family's placement.

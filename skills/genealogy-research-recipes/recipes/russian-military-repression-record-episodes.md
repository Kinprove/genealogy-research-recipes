---
id: "russian-military-repression-record-episodes"
title: "Recover separate military and Soviet-repression record episodes"
summary: "Read Russian WWI, Soviet WWII and repression records as separate dated episodes before merging them into one life."
kind: "records"
scope: {"platforms": [], "tasks": ["awards versus loss reports, repeated arrests or copied regional entries, GWAR and OBD Memorial queries, Russian-front WWI prisoners of war, WWII Soviet prisoners of war and occupation victims."]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "RUSSIAN-MILITARY-REPRESSION-RECORD-EPISODES-01", "text": "an award order after a missing report does not, by itself, establish survival between those dates. Obtain an event-specific source before extending a life or death interval."}]
handoff: ["chechen-ingush-1944-deportation-records", "evidence-proof-judgment", "galicia-bukovina-habsburg-record-routing", "research-documentation"]
checked: "2026-10-18"
checked_basis: "opened 18 October 2026"
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["request", "third-party-tool", "export"], "contact": ["contact"]}
router: {"section": "Central and Eastern Europe", "group": "Muscovy, Russian Empire and Soviet Union", "order": 1010}
---

# Recipe: Recover separate military and Soviet-repression record episodes

## Contents

- Goal
- Start from the event and source scope
- Preserve date roles and successive episodes
- Recover the next document before combining the biography
- Sources

## Goal

Move from WWI/WWII or Soviet-repression name hits to source-linked episodes without merging
different people, different arrests or different record types into one apparent final fate.
Use [evidence/proof judgment](evidence-proof-judgment.md) for the identity ruling; this recipe
organizes the records and retrieval gaps that the ruling needs.

## Start from the event and source scope

For each result, record the portal, original contributing collection, record ID, document type,
archive/file/page locator and whether its image was actually read. Two portals reproducing one
document are two access routes, not two independent observations.

OBD Memorial describes a bank centered on deaths, missing persons and other irreversible losses,
including primary burial locations. That remit does not make every hit a death certificate or
make the bank a complete service roster. Its own account identifies material still needing
recovery/digitization. Keep coverage conclusions at the level actually documented. [H1]

OBD Memorial's search is not deaths-only. Its advanced search has loss groups (Сведения о
потерях, including POW documents and striking-off orders), Book of Memory groups (Книги Памяти)
and personnel groups (Сведения о личном составе). The personnel groups hold conscription and
demobilisation lists, transit-point and reserve-regiment lists, unit name lists, the officer
service-card file and the sailors' card file, so they include men who came home. Choose the
groups for the question and record which were enabled. A miss shows neither non-service, nor
death, nor survival. [H23]

For a WWII servicemember who may have returned to Bashkortostan, use Russian State Library catalogue
record 01000853663 to choose the district or city volume of «Они вернулись с победой» (Kitap,
Ufa, from 2001). The series lists servicemembers who returned alive. After checking the
locality's volume, look in vol. 14 for additions to vols. 1–12 and in the supplemental
vol. 15. Vol. 12 also covers Bashkortostan MVD and FSB staff. [H173 @2026-12-06]

For Bashkortostan home-front labour, use Russian State Library catalogue record 01004498865
to choose the district or city volume of «Герои тыла» (Kitap, Ufa, from 2009). The series
lists recipients of the medal «За доблестный труд в Великой Отечественной войне 1941–1945 гг.».
Check vol. 17 for the republic's MVD and the 2010 supplementary lists for Ufa's Kirovsky,
Ordzhonikidzevsky and Sovetsky districts. [H174 @2026-12-06]

For a WWI lead, check the portal's present collection/search scopes, including any separate
document catalogue, before describing what a name search covered. An empty hero-name search cannot establish that an
individual never served; neither does it prove that a particular unindexed file exists. For
Austro-Hungarian army service for men from Galicia and Bukovina, see
[Route a Galician or Bukovinian record by date, confession and custodian](galicia-bukovina-habsburg-record-routing.md).

On GWAR (gwar.mil.ru, «Памяти героев Великой войны 1914–1918», In memory of the heroes of the
Great War 1914–1918), read a card's place as the residence or call-up place. As read in a 2025
archived capture of the form and in the site's own text seen in search-engine extracts on
2 November 2026 (the live site failed TLS), the person search puts its place fields (Губерния,
Уезд, Волость, Населённый пункт: province, district, rural district, settlement) under 'Место
жительства / место призыва на военную службу' (residence / place of call-up), and the form has no
separate birthplace group. Take a birthplace only from the underlying document, and use the
card's area only as a search area for the baptismal parish. [H16], [H17]

GWAR's sources are selected separately, among them name lists of losses, the award card file,
the prisoner-of-war card file, burial passports and service records (послужные списки). Record
which sources a search included. A miss in loss material says nothing about the POW card file,
burial passports or service records, and a tool or API that queries only some card types does
not cover the rest. A card count is not a people count: the site's own figures give about 6.8
million POW-file cards for about 3.5 million lower-rank records, so a result set is not a roster
of soldiers, residents or families. Do not name the archive behind the POW card file until a card
or the site states it. [H17], [H18]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A WWI loss or POW query sends the
deceased servicemember's name and any unit or locality entered to GWAR. Leave living relatives'
details off the query and clear the privacy gate in `SKILL.md` before using data about anyone
who may be living.

Repeat a GWAR surname search when the loss lists or POW card file you need have gained new
entries. [S128 @2026-12-12] According to the Dzen author, wartime surname searches are worth
repeating as records are added. [S127† @2026-12-12] Keep the date and source groups for each
pass so an earlier miss stays tied to the records searchable then.

For a Russian WWI wound or disappearance, search GWAR's lower-rank loss lists from RGVIA
f. 16196. Include the POW card file for a missing soldier and look for a later hospital entry.
[S21 @2026-12-11] The Dzen author reports following a loss entry into POW hospital records.
[S19† @2026-12-11] Copy the casualty status, incident date and reported locality from the
list where supplied.

For a WWI wound, search the Bureau of Loss Accounting card file («Бюро учёта потерь») listed
in RGVIA's GWAR guidance, separately from the lower-rank loss lists in f. 16196.
[S21 @2026-12-12] According to the Dzen account, use RGVIA for wound records. [S160† @2026-12-12]

According to the Dzen guide, GWAR's operation, burial and army-structure sections extend the
participant search. [S1† @2026-12-11] Use «Хроника событий» for the operation or date,
«Структура армии» for the recorded unit number or name, and «Захоронения» to browse the area
on the burial map. [S2 @2026-12-11], [S4 @2026-12-11] Use these results to locate records.
Leave individual participation or burial unresolved until a record places the person there.

Among GWAR's wound material, a genealogist found the notification of a wounded man's admission to a
lazaret or hospital (отчетно-осведомительная карточка) the most informative card: it gives religion
and nationality (народность), age or sometimes the birth year, residence, marital status, occupation
before the war and literacy. Cards on arrival, white for officers and blue for lower ranks, give the
illness or wound and the place of treatment, and name lists of the wounded give the place of call-up
or birth, religion and the place of the battle. [H144] Open every card type a search returns for the
man, not only the first. To find relatives, search the surname with the guberniya, uezd or volost of
residence or call-up and vary the combinations; a guide advises adding the patronymic and the volost
for a common surname, and warns that each added field can lose a record whose name or place was
written wrongly [H145]. Use a namesake from the same place as a parish or household-record search lead. Establish the relationship there [H144].

When a WWI hospital admission notice gives the soldier's age at admission, pair it with the
admission date on the notice. [S162] The Dzen author reports using a dated casualty-card age
to find a birth entry. [S161†] For an age in completed years, subtract the age from the
admission year and include the preceding year in the parish birth search. Keep both years
as search estimates until the soldier's birth entry is identified.

To test a family account of Jewish origins, check the hospital admission notice as the Dzen
author suggests. [H144†] Transcribe the recorded confession and «народность» separately. Use
them to guide the community-record search and establish the family link from those records. [S17]

According to the Dzen excerpt, check the GWAR card for birth and residence details. [S16†]
On an original admission notice («Уведомление о приёме») with both «Место родины» and «Место
жительства перед войной», record the place of origin and prewar residence separately. [S17]
On a blue lower-rank arrival card, record «подробный адрес лазарета» as the reporting hospital's
address, using its stamp when present. [S17], [S18]

According to the Dzen account, check nominal WWI casualty lists for identifying details and the
reason for removal from service. [H144†] Copy the full name, confession, marital status, province,
district and settlement, and keep the unit, event date and wound details where given. Keep killed,
died of wounds, left on the battlefield and missing as separate statuses. Leave the death date
open when the recorded status is only left on the battlefield or missing. [S113]

For a St George Cross or Medal, read the GWAR award entry as the Dzen author suggests. [H144†]
Copy the recipient's name, decoration and degree. Take a birthplace from the award record where
it states one. Preserve the award number and the number of the list or order in separate fields.
[S116], [S117]

When a GWAR lower-rank award entry cites RGVIA f. 970, use any opis, delo and document number
it gives to locate the award list in the Military Field Chancellery fond. [S21 @2026-12-12], [S116 @2026-12-12]
For other entries, use the custodian named in the document's own locator.

Beyond GWAR, search two name lists for lower ranks and award holders, which a 2023 Dzen guide lists
among its WWI sites. [H122 @2026-11-15] The СВРТ database (1914.svrt.ru) is built from the published
alphabetical lists of lower-rank losses held in the Russian State Library; on 2026-11-15 it held
1,337,430 records, searched by surname and by given name and patronymic, with guberniya, uezd and
settlement filters. [H119 @2026-11-15], [H120 @2026-11-15] For a St George Cross, numismat.ru
publishes S. B. Patrikeev's consolidated lists of the cross's holders for 1914–1922, more than
900,000 names, as PDF volumes by class and cross number; its own name search for WWI covers only
six regiments, so read the volumes for the class and number range. [H121 @2026-11-15]

For a WWI St George award, consult the archived pages of Rosarkhiv's «Георгиевские кавалеры
Великой войны 1914–1918». The 25 June 2024 capture of the About page describes an index of the
Order of St George, St George Cross and St George Weapon, compiled from sources including
РГВИА, РГИА and РГАВМФ. Follow the archival reference to the document it identifies, such as a
service record or award sheet. For an Order or Weapon award date, check the source for that
award, such as the 1914–1917 imperial orders. Use РГИА, ф. 496, оп. 3 for the alphabetical
lists that supply the Cross numbers. [H170]

On the holder card preserved in the 25 March 2023 capture, take the Cross number from
«Номер награды» and the file and folio reference from «Поисковые данные». Card 11831 gives
Cross no. 414 and РГИА. Ф.496. Оп.3. Д.902. Л.25. Keep the date range [1913-1917] as
written until a source establishes a more precise date. [H171]

Read the alphabetical list in the 16 April 2024 capture by award. An Order and a Weapon
entry can link to the same holder card. Different Cross grades can link to separate cards
under variant given names. Keep the awards separate and check the holder's identity across
cards before combining them. [H172]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> MyHeritage searches send the servicemember's name to MyHeritage,
along with any dates, places or father's name entered. Clear the privacy gate in `SKILL.md` before
submitting data about anyone who may be living.

Search MyHeritage's **Former Russian Empire, World War I Casualties** (20771) for military events
dated 1913–1921. Record the residence, event type, date and place, and any separately recorded
death date. The index also covers wounds, disappearances and awards. Check the event type before
using the military event date as a death date. [H154 @2026-11-22], [H155 @2026-11-22]

For a woman who may have nursed in WWI, read the Russian Red Cross Society's printed list of sisters
of mercy assigned to Red Cross, military, public and private hospitals (Petrograd, 1915; 924 pages),
compiled from the Main Directorate's records as of 1 August 1915 and open in the Russian State
Library's digital library. [H123 @2026-11-15] A nurse first assigned after 1 August 1915 cannot
be in it, so a miss says nothing about later service.

For a Red Army man killed or lost in the Civil War, read the «Именной список потерь на фронтах в
личном составе рабоче-крестьянской Красной армии за время гражданской войны» (Moscow, Main
Directorate of the Red Army, 1926, 635 pages), open as a page-by-page scan in the electronic library
of the State Public Historical Library (ГПИБ). [H147 @2026-11-15] A genealogist reads its entries
for the full name, the locality the man was a native of («какой местности уроженец», which can be
his residence or his birthplace), the date and reason he left the unit, and the locality's name as
of 1 January 1926; the date of leaving the unit is most often the date of death. [H146 @2026-11-15]
Record the locality as residence or birthplace, unresolved, and the date of leaving as written, not
as a proven death date.

OBD Memorial returns only records that meet the condition in every filled field, so changing one
name part at a time misses a card with two variant parts. Test chosen combinations instead, for
example Георгиевич, Егорович and Юрьевич as father's-name lanes; they are search lanes, not proof
that the forms name one man. Use the trailing `*` wildcard on uncertain endings (the help documents
it for single-line and full-text queries); е and ё are treated alike. Only one field must be
filled, so when the surname may be unrecognisable, search given name and patronymic with a year
or place and no surname, then filter locally. Flag hits on commonly confused names for an
identity check. Use the same tactics on GWAR or memory books only after reading their own search
help. [H24]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A WWII casualty retry sends the
servicemember's name variants and any birth year or historical locality entered to OBD Memorial.
Leave relatives' details off the query and clear the privacy gate in `SKILL.md` before submitting
data about anyone who may be living.

Run separate OBD Memorial searches after a full-name miss. According to the Dzen guide, try
surname with birth year, surname and given name with place of call-up, and surname with
birthplace. [S173† @2026-12-12] Use the corresponding fields where the selected document
groups expose them. [S174 @2026-12-12] According to the same guide, reports can disagree on the
birth year. [S173† @2026-12-12] Keep each recorded year with its report and use each year in
its own surname-and-year pass. [S174 @2026-12-12]

Repeat an OBD Memorial surname search if it predates additions to the casualty group you need.
[S129 @2026-12-12]

Retry the OBD Memorial loss-report search with both documented patronymics when the call-up
and marriage entries differ. Run each form separately and keep it with its own record. If
neither finds the report, test reversed name roles in the separate fields, using the given-name
form of the patronymic in «Имя» and the patronymic formed from the given name in «Отчество».
[H150 @2026-12-12] If the birth village yields no hit, run a pass without it and another with
the historical village-soviet name as a possible settlement term in the full-text search.
[H150 @2026-12-12] The Dzen author reports a different patronymic at call-up and a loss report
that reversed the two name roles and gave the village-soviet name as a village.
[S76† @2026-12-12], [S77 @2026-12-12]

For a suspected Soviet WWII casualty, search OBD Memorial directly. If the user has already
searched MyHeritage for the serviceman, check the user's own MyHeritage Search Alert emails even
if the first search yielded nothing useful. [H151 @2026-11-20], [H152 @2026-11-20] Use any name
variant, birth year, unit or loss date in an alert to locate the underlying report in OBD Memorial
or the repository named in the result. Keep the alert as a lead until the report supports the
identification.

Search MyHeritage's **Soviet Union, World War II Jewish Casualties** (20285) for Jewish soldiers
of the former Soviet Union killed or missing at the front, chiefly in 1941–1945. Compare the birth
year and father's name across hits, and check any reported death year against the attached scan
when one is available. [H156 @2026-11-22], [H157 @2026-11-22]

Search MyHeritage's **Ukraine, World War II Casualties** (20302) for memorial entries for Ukrainian
soldiers killed or missing who fought in or alongside the Red Army, Soviet resistance or other
independent organizations. Compare the birth date and place, enlistment year and father's name.
Read the notes for service and burial details. For either MyHeritage WWII casualty collection,
check the individual outcome before recording a death. Keep a disappearance as missing and
seek a record that establishes any later death. [H156 @2026-11-22], [H157 @2026-11-22], [H158 @2026-11-22]

Use the Pamyat Naroda participant search when the question concerns possible wartime
participation. [S172 @2026-12-12] According to the Dzen author, skip that search for the
person's biography once nonparticipation is established. [S171† @2026-12-12]

Search Pamyat Naroda (pamyat-naroda.ru) using Cyrillic name variants. In a dated FamilySearch demonstration, Иванов returned matches where the Latin spelling Ivanov returned none [H75 @2026-11-12]. Include the following record types:
it also holds conscription and demobilisation records from enlistment offices, navy and officer
card files, burial details and loss and POW documents [H76 @2026-11-12], and Vera Miller reports added card
indexes of partisan-movement participants, seamen's card files, burial lists and funeral notices
(2023) and injury records (2025). [H78 @2026-11-12], [H79 @2026-11-12] When name searches fail, search the place of birth
alone, as Miller does, and filter the results locally, as for OBD Memorial above. [H79 @2026-11-12] Enter the
raion or oblast rather than the village, because the search handles place names poorly [H77 @2026-11-12], and
expect the village to be spelled several ways and placed under more than one raion. [H79 @2026-11-12] New
documents are loaded periodically, so repeat a failed search after an update. [H77 @2026-11-12] Search women
and people who were teenagers during the war as well, as Miller advises. [H80 @2026-11-12]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A source-filtered WWII search sends
the servicemember's name and any birth details, unit or locality entered to Pamyat Naroda.
Clear the privacy gate in `SKILL.md` before submitting data about anyone who may be living.

Run the same separate combinations in Pamyat Naroda under «Уточнить». Use the distinct
birthplace and call-up fields. Select «Не учитывать основную поисковую строку» if an earlier
search is still in the main line so it does not constrain the new pass. [S86 @2026-12-12]

According to the Dzen account, read the separate record groups within Pamyat Naroda. [S85† @2026-12-12]
On a candidate's participant page, open «Документы» and read the award documents, award
registration cards and jubilee cards as separate entries. [S86 @2026-12-12], [S87 @2026-12-12]
Keep the jubilee award in its own dated episode. Compare record identifiers before combining
names or dates shown together in the profile summary.

According to the Dzen account, the portal groups personnel and loss entries separately.
[S85† @2026-12-12] Set the source filters in «Источники информации» for the question. For
service, include call-up and demobilisation lists, transit-point and reserve-regiment lists,
nominal unit rolls, and the personal-file, officer or sailor card index that fits the service.
For a casualty, check irrecoverable-loss reports, hospital and medical battalion records,
later loss clarifications, named burial lists, POW documents and striking-off orders. Select
«В Книгах Памяти» separately to check the memory books. Record which sources were enabled before
logging a miss. [S86 @2026-12-12]

After a WWII loss-report hit, look in the personnel results for a transit-point
registration card («регистрационная карточка»). One Dzen author reports finding both records.
[S146†] According to a second Dzen account, the card is a lead to relatives. [S147†] Copy the
call-up place and civilian specialty where given. Read the family field for the relative's
name, relationship and address and for any children's names and ages. Keep the family
address separate from the servicemember's pre-call-up residence. [S148]

According to the Dzen author, check «Дорога памяти» for a portrait. [S85† @2026-12-12]
Use the «Дорога памяти» gallery filter under «Дополнительные источники» to look for a
memorial entry from the same Pamyat Naroda search. [S86 @2026-12-12] Carry the entry's
portrait credit and stated source into the log as a memorial lead.

After a Pamyat Naroda records update, reopen previously identified participants from their saved
locators and compare the attached records with your research log. [S2 @2026-12-12] The Dzen
author reports finding additional documents and a photograph for a serviceman already found.
[S72† @2026-12-12] Verify the attribution of any newly listed document or photograph.

The Dzen author reports using Pamyat Naroda's officer service-card index for birth details.
[S43† @2026-12-11] For a birth-record search, read the «Учетно-послужная картотека» (УПК)
entry within the participant's results. Copy its birth date at the precision given and its birthplace down to
the smallest named locality. [S44 @2026-12-11] Use those fields to choose a register and search
window. Keep conflicting birth details with their own entries until you find the birth record.

Record the УПК's service-entry date at the precision given and keep it separate from the
first documented front service. [S44] On the underlying card, check schooling, party status,
social position and family origin, as reported in the Dzen excerpt. [S132†] Copy the civilian
school and any completion year from «Образование». In «Партийность», keep a candidacy date
separate from any date of admission to full membership. Transcribe the recorded position and
origin separately under «Социальное положение и происхождение». [S133]

The Dzen author reports recovering civilian details and a birth year from Pamyat Naroda documents.
[S83†] When a result includes a military ID registration card («Учётная карточка к военному
билету»), copy the birth date or year as recorded. Read the education, civilian specialty and
workplace fields, and keep the civilian and military specialties separate. [S84] If you have only
the birth year and an independently established death year, record the possible completed ages at
death as the difference between the years and one year less.

According to the Dzen guide, check Pamyat Naroda for operations and military burials as well as
participant documents. [S1† @2026-12-11] Use «Боевые операции» to follow the recorded unit and
date into operational maps and unit-document references. [S2 @2026-12-11] For a burial lead,
search «Воинские захоронения» by locality and inspect the initial and current burial results
separately. Read the burial card's named list before assigning a grave. [S2 @2026-12-11], [S3 @2026-12-11]

According to the Dzen account, the recorded rifle division and front give a lead to a unit
route in Pamyat Naroda. [S26† @2026-12-11] In «Воинские части», look up the division by its
designation and select the formation that matches the documented date and front. Open
«Боевой путь части» and use any mapped stops to find dated entries in the unit's journals.
[S27 @2026-12-11], [S28 @2026-12-11] Keep those stops in the unit's chronology until a
record places the soldier there.

When a Soviet WWII service record identifies a rifle division and leaves the subunit open,
read «Подчиненные воинские части» on the division's Pamyat Naroda page. Keep the units whose
subordination dates overlap the documented posting. [S155 @2026-12-12] The Dzen author reports
using the list to identify candidates. [S153† @2026-12-12] Check the candidates' nominal rolls
or enrolment orders to establish the subunit. [S13 @2026-12-12]

According to the Dzen account, the proposed search area depended on the soldier still
serving with the division when he went missing. [S153†] Use the division's documented
positions during the plausible loss window to choose localities to check for loss records
if the posting continued. [S156] When the last confirmed assignment predates the window,
check for a wound, hospital stay or reassignment in the gap. [S13] Require a named record to
place the servicemember in the search area.

According to Serafima Velkovich, use combat journals for Berling's Army unit history.
[S91† @2026-12-12] For a First Polish Army lead, look up the documented formation in
Pamyat Naroda's «Воинские части». Use «Журналы боевых действий» and follow the dated
higher-unit links for the period you need. [S92 @2026-12-12] Check the First Belorussian
Front's journal when it covers the unit and date, as in the September 1944 excerpt on the
First Polish Army in TsAMO f. 233, op. 2356, d. 319, ff. 190–192.
[S93 @2026-12-12] Use named personnel documents to establish the person's assignment.

On the Pamyat Naroda participant page, open «Боевой путь» if the profile offers a route.
[S35 @2026-08-27] The Dzen author reports using a screenshot of the displayed route in a
biography. [S34† @2026-08-27] Save a local screenshot with the profile locator, access
date and displayed unit. Check each segment against the dated records of the person's assignments.
The map can plot a unit's movements across a gap in the person's documented service.
[S35 @2026-08-27]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> An inscription search sends the deceased
servicemember candidate's name and any birth year entered to Pamyat Naroda. Leave other people's
details off the query and clear the privacy gate in `SKILL.md` before using data about anyone who may be living.

Use the deceased person's name from the inscription to find candidate entries in Pamyat Naroda,
a route the Dzen author reports using to find awards and additional portraits. [S5† @2026-12-11]
Compare any birth year on the stone with the records behind the candidate card. Read the award
documents and retain any portrait with its stated attribution. [S2 @2026-12-11], [S6 @2026-12-11]
Establish the match from the documentary identifiers and exclude facial resemblance from the evidence.

According to the Dzen account, a VGD transcription lists Mountain Altai conscripts on the
Kholmishche train. [S110†] For a Mountain Altai conscript who may have been on the 23rd Reserve
Rifle Brigade train attacked near Kholmishche on 27 September 1941, read the *Novosti Gornogo
Altaya* roster under the recruiting office. Copy the rank, birthplace and family details where
given. The roster includes men who survived the attack. Use any cited Book of Memory entry or
archival reference to check the individual outcome. [S111], [S112]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The album form sends the selected
servicemember's profile reference and the requester's email address and any required requester details
to Pamyat Naroda. Clear the privacy gate in `SKILL.md` before submitting it.

**Privacy gate:** <!-- privacy-gate: export --> The album download copies the selected
servicemember's details and any other people named in the PDF from Pamyat Naroda to the user's
device. Clear the privacy gate in `SKILL.md` and keep the file on that device.

According to the Dzen guide, the participant page is the starting point for an album.
[S31† @2026-08-27] After identifying the servicemember, open «Сформировать альбом» if offered.
Submit the album form with the user's email address, then save the PDF locally from the
delivery link. [S32 @2026-08-27] Use the album as a list of document leads and check each
episode in its underlying record.

According to the Dzen guide, check an album entry without a scan for an archive reference.
[S31†] Copy the archive and any fond, cabinet or box number it gives. Where it names only
a contributing institution, record it as the source of the entry and check the participant's
document page for a locator. [S33]

For a Stalingrad lead, take the unit and event date from the Red Army missing-person or casualty
report. Use them to find orders and operational reports in the Presidential Library's **World War II
in Archival Documents** project. Compare the unit's dated location with the servicemember's record
before assigning the person to the battle. If the documents place only the unit there, leave the
individual's participation unresolved. [H159 @2026-11-22], [H160 @2026-11-22], [H161 @2026-11-22]

If the remembered birthplace yields no match, search by name and birth year alone. A serviceman remembered as born in Pereslavl-Zalessky gave Gorodishche in its district as his birthplace. The researcher found his birth in the village’s metrical books [H124]. Copy the place from the original record, then search for other natives of that village and raion. In a Tula-region search the starting place was Kobylinka, named in a woman’s 1944–1945 award papers [H125]. Use a shared village and surname as leads to parish or household records that can establish kinship.

Also search «Дорога памяти» (1418museum.ru), the database of the museum complex of that name: on
2026-11-15 its home page counted 36,031,044 participant cards, and its search returned cards with
name variants, birth date, rank, birthplace and call-up date and a field for the death date. The
site says that information sent by users is checked before publication and that new cards come
only through its «Сохранить участника ВОВ» form [H126 @2026-11-15]. Compare a memorial card’s death year with a captioned but undated funeral photograph. One family used the card to assign a year to the picture [H127 @2026-11-15]. Grade a death date or photograph there as family-supplied unless
the card names a document, and bound a photograph's date as in
[family-photograph attribution and dating](family-photograph-attribution-and-dating.md#turn-every-other-date-clue-into-a-bound).

For a partisan in Belarus, search the portal «Партизаны Беларуси» (partizany.by), a project of the
publishing house Belarus Segodnya and the National Archive of the Republic of Belarus. [H81 @2026-11-12] Its
cards come from the personnel documents of the Belarusian Staff of the Partisan Movement (National
Archive fond 1450), starting with award documents. Each card gives basic biographical data with
attached copies of the documents, and the search covers name, nationality, birth year, birthplace,
brigade, detachment, position and awards. No registration is needed. Cards existed for more than
185,000 partisans in January 2022 and the base is still being filled [H82 @2026-11-12], so a miss is not a
negative; Vera Miller described it in 2023. [H83 @2026-11-12]

For Navy, border-troop or internal-troop service, or for a partisan commander, identify the custodian
archive first. The Russian State Archive of the Navy (РГАВМФ) holds material from 1696 to 1940 and
says that Navy documents from January 1941 are kept in the Navy Archive, a branch of the Ministry of
Defence Central Archive, in Gatchina. [H113 @2026-11-13] The federal archives' reference centre names
the FSB's Central Border Archive for service in the border troops, the Russian State Military Archive
(РГВА) for service in institutions of the border and internal troops of the VChK–OGPU–NKVD–MVD (a
period it prints as 1918–2001), and the Central Archive of Rosgvardiya for internal troops stationed in
Russia from 1961. [H114 @2026-11-13] For a partisan commander, RGASPI f. 69 (Central Staff of the
Partisan Movement), op. 4 holds 5,607 personal files of the command personnel of partisan detachments
for 1942–1944. [H115 @2026-11-13]

For a soldier or civilian named in the wartime press, search «Страницы Победы» in Yandex's
«Поиск по архивам»: more than 200,000 pages of central, regional, front-line and partisan
newspapers of 1941–1945 from the National Electronic Library, the Russian State Library and other
libraries and archives. [H84 @2026-11-12], [H85 @2026-11-12] Search in Russian, across the whole collection and one paper
at a time. [H86 @2026-11-12] The text was recognised by neural networks [H84 @2026-11-12], so try the spelling variants of
the name and place, and treat a miss as no recognised hit, not as absence from the papers.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Dresden POW index query sends the
servicemember's surname and any other identifying details entered to the Dokumentationsstelle
Dresden. Clear the privacy gate in `SKILL.md` before submitting data about anyone who may be living.

Search the Dokumentationsstelle Dresden's Russian-language Soviet POW index when German captivity
is plausible, even if the outcome is unknown. According to the Dzen guide, start with the surname.
[S173† @2026-12-12] The alphabetical list includes entries with a blank death date. Copy the
identification number for each plausible hit and leave the fate open when the date is blank.
[S176 @2026-12-12] The entries can give the first name, father's name, birth and death dates,
birthplace and nationality. The online archive lists Soviet citizens who died in Saxony in a
separate section. [H59 @2026-12-12]
The foundation's 2009 announcement described about 700,000 POW records with basic details from
an international research project begun in 2000. [H60 @2026-12-12] Before counting a Dresden
entry and an OBD Memorial POW card as two sources, check each one's stated archival origin. If both
reproduce the same German registration card, count one document.

Search MyHeritage's **Soviet Prisoners of World War II Held in Germany** (20309) for a Soviet
servicemember possibly captured by German forces, even if no death in captivity is known. Compare
the birth date and place and father's name. The collection credits the Saxon Memorial Foundation.
Check the underlying record before counting a MyHeritage match and a Dresden match as independent
evidence or assigning a camp. [H159 @2026-11-22], [H162 @2026-11-22]

According to the Dzen account, a Soviet POW's route may include a transit camp and a
longer-term camp. [S61†] In German WWII POW records, read Dulag («Дулаг», Durchgangslager)
as a transit camp and Stalag («Шталаг», Mannschaftsstammlager) as a main camp for enlisted
personnel. [S62] Require a named camp or transfer record to place the prisoner at either stage.

For a Soviet WWII prisoner from Altai Krai, browse the State Archive of Altai Krai's fond
catalogue and check veterans' personal fonds for written accounts of captivity.
[S164 @2026-12-12], [S165 @2026-12-12] The Dzen author reports that a veteran wrote about his
time in captivity. [S163† @2026-12-12] Record camp names and dates as the veteran's recollections
and use them to choose camp or transfer records to check. [S166 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: request --> A Dresden or Bundesarchiv enquiry transmits
personal and family details; answer the privacy gate in `SKILL.md` before sending either form
or supporting documents, including details about third persons.

Choose the enquiry destination separately from the Dresden index hit. The Dokumentationsstelle's
enquiry page limits its certificates, since 1 January 2017, to Red Army prisoners and civilians
held in camps or buried in the area it describes as Wehrkreis IV/Saxony, and directs enquiries
outside Saxony to the Bundesarchiv [H134 @2026-11-16]. Do not infer a camp's historical jurisdiction
from today's boundary or assume an index entry establishes the centre's enquiry remit; clarify
a borderline location with the institution.

For a Soviet POW held in a camp or work detachment in the former German Reich, the Bundesarchiv
describes a database enquiry using two forms: its Soviet-POW database form, which may be completed
in Russian, and the signed German Benutzungsantrag. Send both by the email or postal route on
that page; it names Abteilung Deutsches Reich, while Dresden prints a different department
[H135 @2026-11-16], [H134 @2026-11-16]. Use the Bundesarchiv's own current contact instructions.
This POW form does not establish a route for civilian records. Preserve the reply and any
document reference, and apply the same origin check as for Dresden and OBD: another institution's
database reply is not automatically independent evidence.

For a Red Army prisoner who passed through a concentration camp, search the Arolsen Archives'
camp lists on Ancestry as well as in Arolsen's own online archive. Arolsen announced on 26 January
2026 that more than eight million names from concentration-camp lists had been fully indexed with
Ancestry and were free at ancestry.com/alwaysremember with no paid subscription, and that the data
would join its own online archive by 2027. [H128 @2026-11-15] Camp clerks often wrote names by ear,
so one man's documents can carry several spellings. [H129 @2026-11-15] Search every form, and put
Ancestry's wildcards where German clerks varied the spelling: a question mark stands for one
character and an asterisk for several [H130 @2026-11-15], but Ancestry's own help pages state
different limits, one allowing an asterisk only zero to five characters, so follow the conservative
rules in [Ancestry record search recovery, step 8](ancestry-record-search-recovery.md#8-use-wildcards-for-a-specific-spelling-uncertainty). In one Buchenwald file search, Wasil/Wasilij and seven surname spellings included the variants Bel-/Bjel- and -zk-/-ck-/-tz-. The camp card gave Belolipetskoye (Belolipki) where the Soviet record gave Tula, and the researcher located the parents in the Romanovo parish books [H131 @2026-11-15]. Open the camp-card image for the actual birthplace before choosing a parish.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Winter War surname query sends the
servicemember's surname to Petrozavodsk State University's project. Leave other people's names
out and clear the privacy gate in `SKILL.md` before submitting data about anyone who may be living.

Repeat a Winter War surname search in Petrozavodsk State University's «Зимняя война» database
if the earlier search stopped at the printed Book of Memory. [S130 @2026-12-12] Use the
«Фамилия» field. [S131 @2026-12-12] The online edition corrects surname spellings and adds
Red Army servicemembers who died in Finnish captivity. [S130 @2026-12-12] A miss leaves
the servicemember's participation and fate open.

For Red Army service in 1918–1940, start with the Russian State Military Archive (РГВА) in
Moscow. Include its holdings for the 1939–1940 Soviet–Finnish War when the service dates fit.
[S142 @2026-12-12] Use that route for the earlier episode even when the same person also has
WWII records at TsAMO. [S138 @2026-12-12], [S142 @2026-12-12]

For a Soviet prisoner who died in Finnish captivity, do not send the user to the National Archives
of Finland's former online database: the archive's Arkistojen Portti page says the database closed
in spring 2024 and that its data are openly available on Zenodo. [H61 @2026-11-08] The Zenodo
record 'Suomi, sotavangit ja ihmisluovutukset 1939-1955 -tietokanta' (one XLSX file, CC BY 4.0)
covers about 23,000 people who died in Finland during the Second World War: prisoners of war and
people who died in civilian camps. [H62 @2026-11-08] It lists deaths only, so a miss says nothing
about a prisoner who survived and was handed back.

For a civilian killed on German-occupied Soviet territory, or held there in a camp, ghetto or
other place of forced detention, search the records of the Extraordinary State Commission (ЧГК).
Its central fond is GARF f. R-7021, arranged by republic and oblast, and EHRI's description lists
victim name lists among its contents [H63 @2026-11-08]; Yad Vashem holds copies of its material
relating to Jews as collection M.33 [H64 @2026-11-08]. Also check regional archives' inventories
for oblast and district commission files. Do not expect a name list for every locality: an act can
give only totals. Treat a published document volume, such as the six Belarusian oblast volumes of
«Без срока давности» [H66 @2026-11-08], as a selection: record each document's archival cipher,
and do not read absence from the book as absence from the commission's lists. A list copied from a
ЧГК act, including a copy in another archive's collection, is that act reached again, not a second
source.

For a camp or detention place, start from Rosarkhiv's reference to where documents on Nazi camps,
ghettos and other places of forced detention are kept. Its camp lists for occupied Soviet territory,
by republic and region, give the kinds of surviving documents and the archive holding them; the
text, as reproduced on tkrfkod.ru, carries amendments of 1 January 1997, so confirm each holder's
present name and custody. [H65 @2026-11-08]

For a Ukrainian who was deported to forced labour or lived under German occupation, search
FamilySearch's «Ukraine, Soviet Population Filtration Records, 1943-1991». The filtration files on
returning Soviet citizens hold biographical details, family relations, oral testimonies, affidavits
and photographs, written in Ukrainian. On 12 November 2026 the collection had 271,153 records from
the Poltava, Kyiv, Khmelnytskyi and Kropyvnytskyi regional archives, with files from other archives
still to be added. [H87 @2026-11-12] For a person from another region, a miss there is a coverage
gap, not a negative [H88 @2026-11-12]. To ask that region's state archive for the filtration
file, use the request in step 2 of
[Recover the next document before combining the biography](#recover-the-next-document-before-combining-the-biography),
under that step's privacy gate.

For a Ukrainian who worked in Germany, also check TsDAVO f. 3206 (Reichskommissariat Ukraine, Rivne,
1941–1945). The annotation of its op. 6 (labour department) describes lists, certificates,
questionnaires and personal and court files of Russians and Ukrainians who worked in Germany, and an
alphabetical card index of them; that of op. 2 covers the forced mobilisation of the local population
for work in Germany. [H116 @2026-11-13], [H117 @2026-11-13], [H118 @2026-11-13] These are inventory
annotations, not file titles: find the file in the inventory before you cite it.

Record each repression list’s inclusion rule and the territory searched. The reported Magadan list covers a second conviction in the camps followed by execution there [H6-addition-1]. After a miss, check the republic where the case was tried. A discussion identifies a possible candidate under a different given name in the Stalin lists and a Ukrainian index [H3-addition-1]. Compare identifiers and case details before linking the entries. Search the regional rehabilitation volumes as well as the online list. Contributors reported differences between them and later file transfers [H13]. Use the volume’s archival reference to inquire about the file’s present holder.

For Soviet Ukraine, the trial republic's own database is the State Archival Service's «Український
мартиролог ХХ століття» (Ukrainian Martyrology of the 20th Century), on the Service's portal. It
covers victims of political repression of the 1920s–1950s. A card gives a photograph where one
exists, the name with a short note of occupation, life dates, rehabilitation details and the archive
that holds the investigation file; the sources are the central and oblast state archives and the
sectoral archives of the SBU and the interior ministry. [H89 @2026-11-12] It is a card index, not a set of
scanned files. To obtain the investigation file from the archive the card names, use the request in
step 2 of [Recover the next document before combining the biography](#recover-the-next-document-before-combining-the-biography),
under that step's privacy gate. It is filled archive by archive,
from almost 57,000 people at its launch in November 2020 [H89 @2026-11-12] to 111,731 after an April 2023
addition from the Zhytomyr, Poltava, Sumy and Cherkasy oblast archives [H90 @2026-11-12], so a miss is absence
from the cards loaded so far. Vera Miller pointed to it in 2023. [H91 @2026-11-12], [H92 @2026-11-12]

A family memory that a relative 'was imprisoned under Stalin' is a lead to a conviction, not
evidence of a political case. The sentence could rest on a decree outside the political articles,
such as that of 7 August 1932 on protecting state, collective-farm and cooperative property [H67],
that of 26 June 1940, which made leaving a job without permission punishable by two to four
months' imprisonment [H68], or that of 4 June 1947 on theft of state and public property [H69].
Law 1761-1 defines political repression as coercive measures the state applied for political
motives (art. 1) [H70], and Open List states its scope as people repressed for political motives
[H71]. A person convicted under such a decree may therefore be absent from political-repression
databases although the conviction happened.

To learn whether there was a conviction, use the information-centre request in step 2 of
[Recover the next document before combining the biography](#recover-the-next-document-before-combining-the-biography),
under that step's privacy gate: a non-political conviction record of a person who may be living needs the same care as
a repression file. According to Meduza's 2018 report of an interior-ministry reply, cards of people convicted of state
crimes in the Soviet period, rehabilitated people included, stay permanently in the paper card index, while other
cards are removed from it and kept in electronic form. [H72 @2026-11-08]

Memorial's database «Жертвы политического террора в СССР» (base.memo.ru; its last published
version dates from December 2017) and the Stalin execution lists (stalin.memo.ru) were offline on
7 November 2026: their domain names no longer resolved, and the newest web-archive captures date from
March 2026. Russia's Supreme Court ordered the International Memorial society liquidated on
28 December 2021 and, on 9 April 2026, declared the international public movement Memorial
extremist; Zona.media reported that Memorial's online archives were then taken offline. [H53],
[H54], [H55], [H56], [H57] Cite an earlier search with its site and date, or use a web-archive
capture and say so. Open List (ru.openlist.wiki) is a separate database built on Memorial's and
extended by its users, not a copy of it. [H2], [H58] A portal page that times out, fails its
certificate check or shows a robot check has not been searched: record an access failure, not a
negative result.

The Perm Memorial martyrology states its own inclusion rule. It lists only people repressed on
political grounds by judicial and extrajudicial bodies in Perm krai and since rehabilitated,
compiled from investigation files in ПермГАНИ (Perm State Archive of Recent History). It does not
cover prisoners of ITL (corrective labour camps) and filtration camps, exiles or special settlers;
the site calls collecting them a separate, larger task. So a special settler's absence there says
nothing. [H37]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A PermGASPI search sends the subject's
name and any birth, locality or repression details entered to the Perm State Archive of
Socio-Political History. Clear the privacy gate in `SKILL.md` before submitting data about
anyone who may be living.

For a Perm Krai repression lead, search PermGASPI's «Реабилитированные жертвы политических
репрессий». The archive reports that the index covers rehabilitated people who were born in
the region or lived there before arrest, for repression in 1918 through the 1980s.
[S119† @2026-12-12] The Habr author points to the index as a route to the case file.
[S118 @2026-12-12] Copy the archive, fond, opis and delo where given. Use the reference to
identify the investigation file. Keep an index miss within that coverage.
[S120 @2026-12-12], [S121 @2026-12-12]

For a Yurla uprising lead, read the accusation wording on PermGASPI hits for the relevant
villages in Yurla District. The Habr author reports the wording «участник Юрлинского
кулацкого восстания 1918 года». [S118] Keep it as an attributed allegation and use the
uprising name to find event records. The Komi-Permyak District Archive's guide lists
memoirs under both «О Юрлинском кулацком восстании» and «О Юрлинском восстании», in
f. R-136, op. 1. [S123]

раскулаченные.рф is a joint project of Sverdlovsk oblast archives, the oblast state archive (ГАСО)
among them, on people dekulakised in the Ural oblast in the 1920s–30s. Its cards give residence,
the basis document and the archive cipher down to the leaf, and, where known, the family members
with kinship and ages. A card can name other household members by their relationship to its head,
so record whose card it is and the target's role on it before attaching a hit. Memsearch aggregates Memorial and other
memory-project databases, regional ones included; record which source database each hit came
from. [H38], [H39], [H40]

**Dekulakisation lists sit in local government fonds.** Under the instruction on the confiscation of
property and the eviction and resettlement of kulaks, approved by the Presidium of the USSR Central
Executive Committee on 4 February 1930, raion executive committees drew up the lists of households to
be evicted from decisions of meetings of kolkhoz members and of batraks and poor peasants, and okrug
executive committees approved them. Special plenipotentiaries of the raion executive committees
confiscated the property with the participation of village soviets, among others, and the village
soviets kept it safe; the OGPU organised the delivery to remote regions of the USSR, and krai or
oblast executive committees the eviction to remote districts of their own krai. [H109], [H110] Look for
the lists, meeting minutes and property records in the fonds of village soviets and of raion and
okrug executive committees, for an eviction within the krai also in the krai or oblast executive
committee's fond, and look for the family's special-settlement file separately. Exile and special
settlement imposed by administrative order are grounds for rehabilitation in their own right
(Law 1761-1, art. 3, point «в») [H100], so a missing investigation file does not rule out repression.

According to the Dzen author, use repression records to reconstruct families removed together.
[S58†] For a dekulakisation eviction, read the household's entry in the eviction list. Copy each
listed person's name, relationship to the head and age where given. Keep each age with the list
date. A list headed «подлежащих выселению» records who was slated for eviction. [S59] Require
a separate record of removal or special settlement before recording who actually went. [S60]

**Labour army (трудармия).** Search the archives of the region where the person's column or camp
worked. The Chelyabinsk oblast archive (ОГАЧО) holds a card file of people mobilised into the
Bakalstroy–Chelyabmetallurgstroy corrective labour camp, with a database searchable by full name, and
says that documents on service in the labour army are also held by the Information Centre of the
Interior Ministry's Chelyabinsk oblast directorate. [H111 @2026-11-13]

Do not rule out the labour army because the person was Russian. Besides Soviet Germans and other
nationalities, ethnic Russians, Ukrainians and Belarusians were mobilised into labour battalions,
most of them young people who had lived under occupation and were considered unreliable, and freed
Soviet prisoners of war and Ostarbeiter of call-up age who were found fit for military service were
also sent to the labour army. [H142] A genealogist's post on wartime labour likewise names returned
prisoners and Ostarbeiter. [H141] The term «трудовая армия» does not appear in official wartime
documents, which speak of labour duty and labour reserves [H142], so search for the column, camp,
construction project or enterprise and the period, not for the word.

Last Address (Последний адрес, poslednyadres.ru) records give the residence, occupation and the
dates of arrest, execution and rehabilitation. Its search, by surname, given name, birth year,
city, street and house, covers only records of people sentenced to death, about 400,000 of more than
3,000,000 entries in its source databases, and many records have no residence. Its lists by name
and by address cover only the plaques actually installed. [H93 @2026-11-12] So a
miss there says nothing about a person who was imprisoned or exiled rather than shot. Vera Miller
recommends it for last addresses, jobs and education. [H94 @2026-11-12]

Бессмертный барак (bessmertnybarak.com) covers people repressed by the state from October 1917 to
1991, about 2.86 million names, and its «Книги памяти» section lists memory books for Russia,
Ukraine, Belarus, Kazakhstan, Poland, Finland, Latvia, Lithuania, Moldova, Crimea and the
Solovetsky Islands, with echelon lists and the Stalin execution lists. Users add photos, documents
and stories; the site says its materials come from various sources, often family memories, and
calls itself a test version. [H95 @2026-11-12], [H96 @2026-11-12] Vera Miller describes victim
pages that can give birthplace, residence, arrest date, charge and sentence, rehabilitation date
and the source of the information. [H97 @2026-11-12] Record the source each page names. A page
copied from a memory book or another database is that source reached again, and a page without a
named source is unattributed information to verify.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A repression index query sends the
subject's name and any birth details, historical locality or case details entered to the National
Library of Russia or the Sakharov Center. Clear the privacy gate in `SKILL.md` before submitting
data about anyone who may be living.

According to the Dzen guide, search the National Library of Russia's «Возвращённые имена» for a
repression lead. [S45†] For Northwest Russia, use the project's annotated bibliography to
locate a relevant regional Book of Memory after an index miss or access failure. The project
combined electronic books for Northwest Russia and separately catalogued memory books from a
wider area. [S46]

According to the Dzen guide, search the Sakharov Center's martyrology for a shooting and burial in
Moscow or Moscow Oblast. [S45† @2026-12-11] Use it for events from 1918–1953. On a match, copy the
sentence and execution dates separately, and record the burial place and any case number and file
location. [S47 @2026-12-11]

According to the Dzen guide, browse collections at the place of exile or special settlement.
[S45†] For a Yugra lead from the 1920s–1950s, look for the Museum of Nature and Man's virtual
exhibition «История ссылки и спецпереселений». Its 2023 report describes digitized documents,
letters and photographs and sections for political, peasant and ethnic exile. Browse the relevant
section by the known settlement and period when the exhibition opens. [S48]

**Privacy gate:** <!-- privacy-gate: request --> A query through IPN's form sends details of a
repressed person and the asking family, who may be living; answer the privacy gate in `SKILL.md`
before sending it.

For a person from Poland's pre-war eastern territories (Kresy) deported or imprisoned under
Soviet rule, search IPN's Indeks Represjonowanych (indeksrepresjonowanych.pl). It covers people
who came under Soviet occupation after 17 September 1939 and were repressed in prisons, camps and
exile. About 316,000 records are public out of about 1.2 million in IPN's internal database
(counts as of 2 November 2026). IPN staff search the internal database when answering queries
sent through the site's 'Prześlij zapytanie' (send a query) form, so a miss in the public index
calls for a query, not a negative. The index is built from questionnaires from victims and their
families, Polish archives and institutions, and post-Soviet archival data obtained through
Memorial (Moscow); Ośrodek KARTA published 21 volumes from it in 1995–2013. Check each card's
provenance before treating it as an archival record. [H41]

According to Serafima Velkovich, copies of some Soviet criminal cases are at the United
States Holocaust Memorial Museum. [S91† @2026-12-12] Its Ukrainian archival copying
programme gives another place to look for a case. [S95 @2026-12-12] For a Polish Jewish
refugee with an NKVD criminal-case lead in the Lviv region, use the museum's collection
of selected Lviv criminal cases for Jewish residents and refugees as a copy lead.
[S94 @2026-12-12] Check the State Archive of Lviv Oblast's fond R-3258, opis 1 (1939–1950)
for the corresponding original case. [S96 @2026-12-12], [S97 @2026-12-12] Match the original case reference
across copies. Keep a deportation with no evidence of prosecution open in the deportation
records even if the criminal-case search yields nothing.

For a prosecution tied to the postwar Jewish escape movement with a Latvian SSR case
lead, consult Latvian State Archives fond 1986, the Latvian SSR security service's criminal
case files, and start with its card index of the accused if the case number is unknown.
[S98 @2026-12-12], [S99 @2026-12-12], [S100 @2026-12-12] According to the lecture excerpt,
Velkovich shows an arrest warrant from a Latvian trial file. [S91† @2026-12-12] Look for
the warrant and record the issuing agency and order date. Recover the actual arrest date
and the outcome from their own records.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> An index query sends the subject's name
and any pseudonym or birth year entered to the Lithuanian Special Archives. An EAIS lookup sends
the subject's file locator to the Electronic Archives Information System. Clear the privacy gate in
`SKILL.md` before submitting data about anyone who may be living.

For a Soviet surveillance or prosecution lead in Lithuania, use the Lithuanian Special Archives'
**Electronic Surname Archive** (*Elektroninis pavardžių archyvas*). The archive holds Lithuanian
SSR security-police files on dissidents and political cases. [H165 @2026-11-23], [H166 @2026-11-23]
Use this general name index for Jewish subjects with the same kind of lead. Search by surname and
given name, try Lithuanian and Russian-derived spellings, and use a known pseudonym or birth year
to narrow results. Record the indexed name, birth year if shown, and the fond, inventory and file
numbers for each plausible hit. Check why the person was named in the underlying file. An index
miss leaves the archive's holdings untested. [H167 @2026-11-23], [H168 @2026-11-23]

Check the EAIS digital reading room for a scan of the cited file. [H167 @2026-11-23]

**Privacy gate:** <!-- privacy-gate: request --> A KGB file order sends the subject's file locator
to the Lithuanian Special Archives, and registration supplies the reader's identifying details
to the same archive. Clear the privacy gate in `SKILL.md` before submitting either form.

If a scan is unavailable, register as a reader and order the KGB file for the archive's KGB
documents reading room. Put the fond, inventory and file numbers and the requested consultation
date on the document order form. [H165 @2026-11-23], [H169 @2026-11-23]

For Western-Ukrainian deportation and repression in 1944–1953, search published documentary
series as well as databases. 'Літопис УПА. Нова серія' (Chronicle of the UPA, New Series)
publishes documents from ЦДАГОУ and ЦДАВОУ (the central state archives of public
organisations and of the supreme bodies of power), the SBU archive and West-Ukrainian oblast
archives [H33]. Its reported start in 1995 comes only from a search-engine extract of an unread
page and remains unconfirmed [H32]. A search-engine extract also reports a three-volume series,
'Депортації. Західні землі України
кінця 30-х – початку 50-х рр.' (Deportations: the western lands of Ukraine, late 1930s to early
1950s; ed. Yu. Slyvka, Lviv, 1996–2002; vol. 3 is memoirs). The PDF itself could not be fetched,
so these edition details remain unconfirmed [H34]. Read each volume's contents
before claiming it holds a family list. Cite series, volume and page, and copy only the target
family's entry, since the lists name other private families. Record a compiling body's label such
as 'пособник' (accomplice) as the regime's label, not as fact.

For the 1944 Chechen and Ingush deportation and special-settlement files, see
[Trace a Chechen or Ingush family through the 1944 deportation and special settlement](chechen-ingush-1944-deportation-records.md).

## Preserve date roles and successive episodes

Use the following extraction structure; the table is a research worksheet, not a promise that
every collection supplies every field:

| Document or entry | Extract separately | Do not substitute |
| --- | --- | --- |
| Award material | Action/service dates, recommendation, higher commanders' conclusions, award ordered, order or decree title and date, recipient descriptors, any posthumous wording | Order date for a dated observation of life; the recommended award for the award ordered |
| Loss or missing report | Event/status as written, last contact/event date, report date, unit, informant | “Missing” for a demonstrated death date |
| Military-registration (военкомат) entry | Office, kind of registration, call-up date and 'дата выбытия' (date of leaving the register) exactly as written | 'Выбытие' for a death date or an upper bound on life; a commissariat away from the family's residence for a proven move |
| Hospital or prisoner record | Admission/capture/registration event, place/unit/camp, identifier and recorded outcome | Arrival for discharge, recovery or death |
| Burial entry | Original burial, later reburial if stated, dates and supporting document | Original site for verified present grave location |
| Repression entry | Arrest, allegation/code, deciding body, decision, punishment, later rehabilitation | Allegation for factual guilt; sentence for demonstrated execution |

The date cautions are inferences about what a document actually asserts. In particular, an
award order after a missing report does not, by itself, establish survival between those dates.
Obtain an event-specific source before extending a life or death interval.

For a soldier who may have died or been buried in Elenovka (Оленівка), Mariupol district, in
1919, check the deaths part of the Pokrovska parish register listed under Donetsk Oblast
State Archive fond 292, op. 1. [S144 @2026-12-12] Use the entry to record death and burial
dates separately, any stated rank or unit and the cause as recorded. If the entry names a
group as responsible for the death, retain it as the register's attribution. Leave control
of the locality open until a separate dated source establishes it. [S138 @2026-12-12]

According to the Dzen account, check whether a Soviet WWII call-up came before or after
occupation. [S34†] Compare the documented call-up date with the occupation and liberation dates
of the locality tied to the call-up. The order of 15 October 1943 also addresses call-up in
areas being liberated. [S36] Record the sequence only as precisely as the dates allow. Require
a separate record to place the servicemember in the locality during occupation.

Before assigning a WWI wound to an engagement, put the recorded wound date and the campaign
chronology on the same calendar, then compare the unit and locality. Near Baranowicze,
Russian movements peaked on 12–14 July 1916 during preparations for another offensive, and the
German counterattack at Skrobowa began on 14 July. A wound date in that interval alone cannot
distinguish preparations from fighting.
Leave the engagement unresolved until a dated unit record places the unit at the relevant action.
[H163], [H164]

Look in GWAR's document catalogue for the recorded regiment's «журнал военных действий»
covering the month of the wound or loss. [S21 @2026-12-11] The Dzen author reports using
these journals to check the regiment's activity around casualty dates. [S19† @2026-12-11]
Check the file's date range before using its entries to place the regiment.

Keep competing wound localities attached to their own medical cards. [S20] The Dzen author reports
different wound places across cards and a gap in a regimental journal. [S19†] Compare
each candidate locality, including villages with the same name, with the regiment's position on
the casualty date. If the journal skips the date, read the entries on either side and preserve
the wound date from the card. Use another dated record to establish the regiment's activity
on the skipped day. [S22]

On matching Russian WWI medical cards, record the wound date, hospital admission date and
transfer date separately. If «Откуда поступил» names a distribution hospital, record it as
the sending institution and follow the receiving hospital named on the card. Keep a transfer to
a convalescent detachment distinct from a return to duty. [S20] The Dzen author reports finding
paired admission and transfer cards. [S19†]

Keep each rank or service designation with its medical card and date. The Dzen author reports
different designations on cards from different years. [S19†] Check which field gives rank and
which records service status, such as militia or reserve. Establish any change of rank from a
dated service record or order. [S20]

Use a WWI admission to a Tiflis lazaret as a lead to the Caucasus Front, the connection the Dzen
guide draws from an illness card. [H122†] The wartime newspaper *Kavkaz* lists sick and wounded
officers evacuated from that front to Tiflis lazarets. [S15] Record the infirmary as the treatment
location. Follow the card's unit or stated evacuation origin into dated military records. Require
evidence placing the serviceman there before recording front service or participation in a battle.

If the WWI medical card gives a company number and the regiment was reorganised, use the number
to check the divisional and regimental orders for the companies and battalions actually assigned
to the new regiment. The Dzen author reports using a company number to propose a successor
regiment. [S19†] Check any renumbering and look for a named transfer or a later record placing
the soldier in the new unit. [S22]

Before you read a WWII loss document's dates, open its first page and tell a front-line loss report
from a post-war household-survey sheet. The district military commissariats compiled the sheets
after the war, as name lists of servicemen whose families had lost contact with them. Instead of a
date, place and circumstances of death they give what reached the family: the month of the last
letter, when contact broke off, when a death notice came, and sometimes the last letter's field-post
number, which can identify the last unit; more often only an approximate period while the man was
still in touch [H132]. A loss report gives the last letter as 4 November 1941 and the missing date as January 1942 [H133]. Enter the letter as last known contact. Seek a separate record for when and where the loss occurred.

The Dzen author reports a commissariat's missing month and attributes it to a relative's
account of the last letter. [S153†] When the record establishes that basis, enter the missing month
as an administrative estimate. Keep the reported last letter and its informant separate, and
leave the date of the actual loss open. Check the survey and any later accounting annotation
for the basis of the estimate before interpreting the month. [S154]

For a Soviet WWII army loss report with an attached unit list, record the report's compilation
date from the cover or signature, the period from the unit list's heading and the soldier's
loss date from his row. [S77], [S13] Use the reported event date for the episode and keep the
compilation date and list period with their respective documents.

Read the call-up office on the Soviet WWII document image. The Dzen author reports a
crossed-out office and its replacement in the same entry. [S173†] When the substitution is
clear, transcribe the first office as struck out if legible and the replacement as the
document's corrected reading. [S175] Record one amended entry. Require separate dated evidence
before adding a second call-up to the service chronology.

The Dzen author reports a Soviet WWII missing entry followed by a transit-point record. [S146†]
Keep the missing status with the date it describes and log the report date separately. [S13]
On the transit card, read the arrival and departure fields and keep any registration date
separate. Use a later dated movement to extend the service timeline once the records identify
the same servicemember. Keep the final fate open until a record establishes it. [S148]

When a postwar household survey names the servicemember's wife as the source, attribute the
military details to her. The Dzen author reports finding surveys based on the wife's statements.
[S72†] Compare the reported posting with the unit's own roll. Count a loss card compiled from
the survey as the same account. [S73]

The Dzen author reports a postwar household survey based on relatives' statements. [S80†]
If a commissariat extract records «пропал без вести» and cites such a survey, record the
status as based on the relatives' statements. Include the survey reference and any named
informant in the extract's citation. Count details carried over from the survey as one account. [S81]

When a Soviet WWII call-up entry gives a disputed birthplace, test whether the locality was
the servicemember's residence just before call-up. The Dzen author reports using rural household
books to place the servicemember in the village entered as his birthplace. [S53†] Copy the
original field label and any named informant. Commissariat lists can give birthplace, residence
or a separate family address. [S54] Read the available village-soviet household books
(похозяйственные книги) for the call-up period and record the dated residence or absence as
entered. [S55]
Keep the competing birth localities in the register search until a birth record settles the conflict.

Check a Soviet WWII commissariat reply against the children's available birth entries. The Dzen
author reports a birth-year discrepancy and a misspelled wife's name in the reply. [S72†]
Compare the parents' recorded names and any ages or birth dates. [S74] Where a birth entry gives
only an age, use it to test a birth-year range and keep any unresolved conflict in the log.

If a Soviet wartime death record gives a village home address, compare it with the household
books covering that village and year. The Dzen author reports finding no entry for the family
at the village named in a wartime death record. [S53†] Copy whose address the form records,
keeping it separate from the place of death or burial. [S13] If the family is missing, verify
the books' coverage and check earlier entries for a departure note. [S55] Compare the last
documented village residence with the first dated record at any known destination to test
whether the family had moved by the date of the military record. Leave the move undated when
the only evidence is a missing entry. For household-book access, see
[Soviet personal-file recovery](soviet-personal-file-recovery.md#3-route-each-institution-to-its-series-and-present-custodian).

For a Red Army service certificate supplied with a family benefit application, record the opening
designation separately from the duty position. In the wording reported by the Dzen author,
«по должности курсанта» gives the cadet position. [S9†], [S10] Copy the stated service start
(«состоит с»), issue date and valid-through date («действительно по») into separate fields.
[S11], [S12] Require dated evidence of continued service before extending it to the expiry date.

For a Soviet WWII junior-lieutenant course, compare the entry and transfer dates with the
schedule for that intake and keep the rank on the transfer record. According to the Dzen
author, a short stay and continued sergeant rank suggest interrupted training. [S61†] Look for a
graduation entry and a separate rank order. Under the decree of 24 July 1943, commanders of
fronts, armies and military districts conferred the rank on graduates of short courses by
order. [S63] Leave the outcome unresolved if the transfer is the last course record.

Read «199-й азсп» as the 199th Army Reserve Rifle Regiment. The Dzen author reports
leaving the later combat assignment unresolved. [S61†] The regiment supplied replacements to the
31st Army in a documented 1944 case. [S64] Record the reserve posting as its own episode and
check dated records for its parent army. Trace the next assignment through the named dispatch
list or the receiving unit's order adding the soldier to its rolls. [S13]

In a Red Army service booklet, keep the rifle division and the numbered hospital in an
entry worded «… сд через госпиталь №…». The Dzen author reports that wording in a dated
entry and attributes the booklet's issue to the same episode. [S61†] Use the division to
look for the personnel entry and the hospital to trace the medical route. The 1944 accounting
instructions sent the booklet along with the medical papers during evacuation. [S13] Compare
the first-page date with the dated unit and hospital entries. A booklet can have an issue
date later than the call-up date. [S70] Consider reissue if service predates the booklet.
Look for a reissue note or other record before assigning a reason for issue.

When a Soviet WWII casualty-accounting report and a unit certificate give different ranks, record
each rank with its document date and issuer. If the family application bears a dated resolution
(резолюция) like the one reported in the Dzen account, record when it was written and the rank it
directs officials to enter. [S9†] Look for a later accounting entry that carries out the instruction.
[S14] Use a dated unit personnel entry or rank order to establish rank at the event. [S13]

Test a Soviet wartime death notice (похоронка) against any postwar letter attributed to the
servicemember, a conflict reported in a Dzen story. [S7†] Check who wrote the letter and when.
If it conflicts with the reported death date, retain both records and resolve whether they refer
to the same person before dating the death. The Volgodonsk museum holds a wartime death notice
that the servicemember named in it donated after the war. [S8]

When a family account reports a Soviet WWII servicemember's death, compare its date with wound
dates in award sheets and the dates of any surviving letters from the servicemember. [S107], [S108]
Verify the identity in the wound entry and the authorship and date of the letter. A matching
later event puts the family date in doubt. Establish the actual death date separately.

Use the unit and loss date in a Soviet wartime death notice to look for the matching entry in
an irrecoverable-loss report. [S77], [S79] Compare names and birthplaces. If they conflict,
check the wife named in the loss report against the independently documented spouse and the
notice's addressee. Keep any corrected particulars with the notice and retain the original
readings in the report. [S77], [S13] Follow any cited report number to establish what the
notice drew on. Count any details copied from the report as a single account.

According to the Dzen account, two Soviet WWII loss reports with the same full name agreed
on the wife's village. [S169†] When comparing such reports, set the wife's recorded village
alongside the reported birth year, birth village and district, recruiting office and loss
status for each entry. [S170] If the wife's village agrees while the other details conflict,
keep both namesakes and recording errors as possible explanations.

Read «грабарь» in a Soviet wartime road-construction battalion record as a specialty in
earthwork. [S77], [S78] Require a dated record to establish which road work the soldier performed.

If a family assumes a missing WWII relative died when their hometown was destroyed, keep that
place of death unconfirmed. When Soviet military service is plausible, look for a field-hospital
episode even when the family has no hospital lead. Follow any admission to a documented outcome.
[H149]

In OBD Memorial's advanced search, include the hospital and medical-battalion documents and leave
the presumed place of death out of the query. If a hospital record gives a death locality, check
the named burial lists for that locality. Record the death and burial places as distinct fields.
[H150 @2026-11-18]

In a Soviet WWII wound entry, record the date given for arrival as the hospital admission.
The Dzen author reports proposing an injury window from the unit's operations. [S61†]
Check the unit's dated wound list or personnel order for the injury itself. [S13] Use the
unit chronology to test a proposed action and leave the injury date and circumstances open
when only the admission is dated.

Use the hospital type and number as separate identifiers. The Dzen author reports finding
a numbered АГЛР. [S61†] Read «АГЛР» as «армейский госпиталь для легкораненых», an army hospital for
the lightly wounded. The following number identifies the hospital. [S67]

Check the location of a numbered Red Army hospital for each admission date. According to the
Dzen account, two admissions under the same hospital number occurred in different towns. [S61† @2026-12-11]
Search the Red Army hospital deployment directory by institution number and type and compare
the dated results with each admission. [S68 @2026-12-11] Read the notes for entries that give
only a month or year. [S69 @2026-12-11] Require evidence for each location before carrying a
place from one admission to another.

**Privacy gate:** <!-- privacy-gate: request --> A hospital or wound request asks for
military-medical records about a serviceman who may still be living; answer the privacy gate in
`SKILL.md` first.

For a WWII hospital or wound question, send the archive request to the TsAMO branch for
military-medical documents (филиал ЦАМО РФ военно-медицинских документов, Lazaretny per. 2,
St Petersburg). The Military Medical Museum has not answered archive requests since 2012 and
redirects them to that branch. [H48]

For a WWI prisoner taken on the Russian front, check the ICRC Geneva archive's coverage before
using a database miss. The ICRC's FAQ says that its documents come mainly from the Western Front,
Romania and Serbia, that lists from the Russian front were not sent to Geneva but collected by the
Danish Red Cross in Copenhagen, and that the archive has little information about Russian prisoners.
[H19 @2026-11-12] So a Geneva miss is not a negative. The database can be searched only by name,
and its cards are filed by country and by military or civilian status in 29 separate catalogues.
[H19 @2026-11-12], [H20 @2026-11-12] The Copenhagen material is now at Rigsarkivet (Dansk Røde
Kors, Krigsfangeafdelingen). Only samples survive: two selected boxes of the card index of Russian
prisoners in Germany (c. 1915–1918) and one random sample bundle of lists (1917–1918), listed for
ordering, with no online images found. [H21 @2026-11-12], [H22 @2026-11-12] A miss there is not a
negative either.

When reading a Russian WWI POW card, copy the age or birth year where stated. According to the
Dzen account, the reverse can hold additional details. [H144†] If a nominal card recording
capture directs you to the reverse, read that side too. Keep this card and any camp card under
their own locators. [S114], [S115]

For a WWI soldier reported missing, a later POW hospital admission that identifies the same man
places him alive in captivity on the admission date. The Dzen author reports a sequence of
hospital records with the same injury. [S19†] Order matching cards by event date and compare the
hospital, wound and recorded destination. Use the sequence to propose a route and require a
record linking the institutions to establish a transfer. [S23]

According to the Dzen author, a camp search is the next step after the last hospital card.
[S19† @2026-12-11]
Use a documented camp name or destination to choose the catalogue. For a camp in present-day
Austria, check the relevant provincial archive for camp administration files. For a Russian POW
known to have died in captivity, check Vienna's Kriegsarchiv for the fragmentary Russian POW
death card index. Route a named camp outside present-day Austria by its own locality. Leave
the onward destination open until a record places the prisoner there. [S24 @2026-12-11]

A missing award sheet is not by itself a gap. The portal project's own description, quoted in an
[award-archive discussion](https://forum.j-roots.info/viewtopic.php?f=36&t=4542), says that from
the 10 November 1942 decree, commanders of armies, corps, divisions, brigades and regiments could
also issue award orders. No award sheet was foreseen for these unit orders; the deed is described
in the recipient's row of the award list. Read that row and record the order's issuing level. The
same description says some awards have only a short name entry with no deed text, so a row without
a description does not prove that a sheet was lost. This is the project's account, not a check of
any particular order.

According to the Dzen guide, «Подвиг народа» is a route to Great Patriotic War award records.
[S1† @2026-12-11] When an order or decree reference survives separately from a person entry, use
«Наградные документы» in «Подвиг народа» to look for the document itself. «Память народа» combines
the earlier award and loss banks, so compare archival locators before counting an award record from
each portal as corroboration. [S2 @2026-12-11]

Use the issuing formation, order number and date from the award reference, the three
identifiers reported in the Dzen account. [S26† @2026-12-11] In «Наградные документы»,
use the formation in «Автор» and the order number in «Номер документа», and narrow the
search by the order year. [S29 @2026-12-11], [S30 @2026-12-11] Match the issuer, full
number and exact date on the first page of the order, then check the soldier's entry on the
corresponding award-list page. [S30 @2026-12-11]

Read every side of a WWII award sheet (наградной лист) image and find the conclusions of the
higher commanders and the military council member wherever the form puts them. Those conclusions
could approve, lower or at times raise the recommended award, so a change from the recommendation
is recorded there, not in the proposal. [H25], [H26] On Pamyat Naroda, open every document in the man's
record group, not only the first hit.

According to the Dzen author, check award documents for recorded nationality when a birth or
marriage record is missing. [S149†] For Soviet WWII service, copy «Национальность» from the
original award nomination and record the sheet's date. Use the entry as a lead to records
that can link the generations. [S150]

On a Soviet WWII award sheet, record each wound's date and severity when given. Read the
merits narrative as well as the position heading. Give any dated reassignment its own service
episode and record the duties credited in the narrative. [S107], [S108]

For an evacuation-hospital award sheet, record any specialist care and hospital management
duties the commander credits, such as oversight of transfusions. [S168] Include organizing blood
donation when credited, as reported in the Dzen excerpt. [S167†] Keep
explicitly concurrent duties in the same service episode as the stated post.

The Dzen author reports successive dated actions in a Soviet WWII award-sheet narrative.
[S124†] Give each reported action its own chronology entry with the date, locality and the
part the sheet credits to the servicemember. Keep the date at the precision given and leave
days without a stated action blank. [S108]

Read «С какого времени в Красной Армии» as the start of Red Army service. Keep any separately
stated start of front service or dispatch date distinct, and record the commissariat under its
stated role. [S107], [S108] Test a family account of direct dispatch to the front against the
nominal dispatch list or the receiving unit's enrolment order. [S13]

After a documented Soviet WWII captivity episode, revisit Pamyat Naroda hits with a matching
full name, birth year and rank that you set aside because of a different call-up office.
The Dzen author reports retrieving a dated return to service and a unit from an award record
after reopening such hits. [S61†] Read the award sheet's call-up office, service dates and unit
alongside its narrative. [S65] Former POWs could be sent back to the army through a military
commissariat. [S66] Test whether the other office belongs to a later call-up and require a
documentary link across the two episodes before merging the hits.

The Dzen author reports estimating time in captivity from capture and return to service. [S61†]
For the same identified soldier, use documented post-captivity service as the latest possible
end of captivity and keep the capture date at its stated precision. Capture, liberation and
post-screening assignment can be recorded separately in filtration material. [S66] Leave the
release date and captivity duration open until a record dates release, escape or liberation.

Use a documented return to the Red Army after captivity as a lead to a filtration episode.
According to the Dzen author, return to service suggests the servicemember passed a SMERSH
check. [S61†] The archive's account describes return to the army as one disposition after
screening and identifies cards documenting the check. [S66] Record the screening agency,
place and outcome only if a record names them.

Read the party-membership field (партийность) of an award sheet. The standard form has it beside the
year of birth and nationality, with entries such as «член ВКП(б) с 1940 г.», «кандидат ВКП(б)», «чл.
ВЛКСМ» or «беспартийный» («б/п»), though some sheets lack it [H140]. Use the exact affiliation and any admission date to search party records even when family papers contain no membership card [H139]. See [Soviet personal-file recovery](soviet-personal-file-recovery.md#3-route-each-institution-to-its-series-and-present-custodian).

**Privacy gate:** <!-- privacy-gate: request --> A TsAMO request for a document known only by its
locator asks for a serviceman's records and names the family asking; answer the privacy gate in
`SKILL.md` first.

When a record card or unit list gives only «место хранения», copy its archive, fond, opis and delo for a request or later image check. Researchers describe this for political workers’ and officers’ cards and a unit list held at TsAMO [H137], [H136]. Keep dates tied to documents. One unit list gave «выбыл из части» on 19 October 1942, while other records gave August [H136]. A removal from the unit’s strength does not date a death.

If the portal gives a locator and no image, check whether you can obtain the document
from TsAMO. A May 2026 article describes a request form and charges for the result.
[H138 @2026-11-16] With the user's go-ahead, request the document from TsAMO by its locator.

The Dzen author reports that a TsAMO certificate cites a different archival reference from
the one requested. [S153†] Compare the fond, opis, file and folio in the request with the
references printed in the certificate. [S157] Keep the requested locator and the certificate's
cited locator separately. If they differ, leave the requested document's inspection status
open until you establish what the archive examined.

**Privacy gate:** <!-- privacy-gate: request --> An officer-file access or copy request sends the
officer's necessary service and birth details or page references, the requester's details
and any required ID or kinship proof naming relatives who may be living to TsAMO. Clear the
privacy gate in `SKILL.md` before submitting or presenting these details.

For a Soviet WWII officer found in Pamyat Naroda, request the personal file and the
service-record card («учётно-послужная карточка», УПК) separately at TsAMO.
[S138 @2026-12-12], [S139 @2026-12-12], [S140 @2026-12-12] Keep both searches open if the
officer went missing or the division's files were destroyed. [S138 @2026-12-12], [S145 @2026-12-12]
Build the request from the records behind the portal hit. Give the officer's full name, birth
year and place, rank and post where documented. Confirm reading-room admission with the
archive before planning a visit. If it requires proof of kinship, use the birth and marriage
records that establish the link across surname changes.
[S138 @2026-12-12], [S139 @2026-12-12]

Use the officer's service-record card to build the sequence from the earliest service it
records. Enter promotions and changes of posting as separate dated events and carry the
issuing authority, order number and date into the search for the underlying orders. [S138], [S141]

If the reading room accepts a copy order for the inspected officer records, request the
selected folios and confirm the available format and delivery arrangements before planning
a collection visit. [S138], [S139]

For a Red Army private or sergeant, start with the documented regiment's unit files at TsAMO.
[S138 @2026-12-12], [S142 @2026-12-12] For records kept under the 1944 personnel instructions,
look up the name in the alphabetic book (form 4/УП) and use its page reference to find the
entry in the personnel book (form 2/УР). [S13 @2026-12-12] For division-level events, use the
division's combat journal for the relevant dates. Establish the individual's posting from the
named personnel entry. [S143 @2026-12-12]

From 4 June 1944 to 14 September 1957, the Order of the Red Star, the Order of the Red Banner and
the Order of Lenin were also awarded for long service: the Red Star at 15 years, the Red Banner at
20 and again at 30, Lenin at 25. The Medal 'For Battle Merit' was awarded at 10 years. The Navy
followed from 25 September 1944. Awards were timed to 1 May and 7 November, and in practice Army
and Navy awards stopped in 1956. [H27], [H28], [H29] A decree or order titled 'за выслугу лет'
(for long service) marks these awards. [H28] Before writing a combat narrative for such an award
to a career serviceman, find the title and date of the awarding decree or order.

Identify who supplied the next-of-kin entry and when, if the loss report says. One report named a father who had died before the call-up. A contributor also describes evacuation addresses in that column [H12]. Record the literal entry and check civil records for the relative’s life dates and prewar records for residence.

If a WWII loss report names a deceased mother, take her recorded name and any locality in the
relatives column as leads to her own burial. [H151], [H153] Mark her role in reporting or receiving
notice as unknown unless the report specifies it. Search cemetery registers or grave inscriptions
for her in that locality, then under any later documented surname or residence. Verify the grave
against her life dates or family details and record it separately from the serviceman's burial.

If family memory leaves two brothers as possible Soviet WWII casualties, read the «Ближайшие
родственники» column in the underlying loss report. [S13] The Dzen author reports using the
mother's given name and patronymic when the serviceman's surname and birthplace differed from
family information. [S71†] Use that comparison to test the family link and the serviceman's
own given name and other individual identifiers to distinguish the brothers.

A casualty compilation can list the wounded beside the dead, and a database built from it
can enter the out-of-action date in a field labelled as death. Record the compilation's own
event class and date separately from the database label before treating the date as a death.
The [Russo-Japanese War casualty-book discussion](https://forum.j-roots.info/viewtopic.php?f=181&t=2248)
motivates this check; it does not establish any particular person's fate.

Keep repeated arrests as separate episodes even if the identity is established. OpenList's own
description explains that people can occur in several regional Books of Memory, can have been
persecuted more than once, and can acquire OCR or field-placement errors during compilation.
Thus different dates can describe successive events, duplicates or a collision of identities;
the date difference alone does not select among them. [H2]

To test a family account of reprisals at Yurla, compare the uprising date with the arrest,
sentence and execution dates in the later case, as in the Habr account. [S118] Date the Yurla
uprising to January 1919 and preserve any different year in the accusation as written. [S122]
Keep an arrest or execution dated 1937 in the later case even if the accusation invokes the
uprising. Look for evidence of a death during the suppression in the event records.

The Dzen author reports an acquittal and release without recovery of seized property. [S134†]
Date the acquittal and release from their own records. For the property, read any petition for
return and the decision on it. Record what was actually returned only when the confiscation
papers or a later record establish it. [S136]

According to the Dzen and blog accounts, neighbors continued making accusations after the
acquittal. [S134†], [S135†] Read written statements alongside the dated proceedings. [S137]
Enter each post-release accusation on the timeline by its own filing date when given and
attribute it to its writer in the case notes. Keep the acquittal under the deciding body and
its own date. Record a change of outcome only from a later decision.

Keep a death certificate issued to relatives separate from the sentence, custody and execution records. Record its issue date, issuer, stated cause and date of death, and any later correction. Accounts cited for executions in 1937–38 [H3] and Moscow in 1950–53 [H4] report certificates with false particulars. Establish the individual’s fate from the case and corroborating records. An unsuccessful inquiry about relatives does not date a death. A reported release after a case was terminated shows why the termination alone does not settle the person’s fate [H3].

A KGB note to the CPSU Central Committee of 25 December 1962 (No. 3265-с) documents the
false-certificate practice described above for one group. Under KGB instruction No. 108сс of 1955,
issued with the agreement of the USSR Prosecutor's Office, relatives of people shot by decision of
non-judicial bodies (the OGPU Collegium, troikas, the Commission of the NKVD and the USSR Prosecutor)
were told that the person had been sentenced to ten years in a corrective labour camp and had died
there. Where needed, the death was registered at ZAGS with a date within ten years of the arrest and an
invented cause. For people shot by court sentence, the note says that the Military Collegium of the
USSR Supreme Court and military tribunals registered the death with the execution date and no cause.
It proposes to tell the relatives of the non-judicial cases the real circumstances orally and to
register those deaths in the same way, but it does not show that the proposal was adopted. [H98],
[H99] So for a non-judicial death sentence, do not take the date or cause on a post-1955 certificate as
established; compare them with the sentence and any execution record.

According to the Dzen account, relatives attributed an apparent reappearance after a reported death
to a missing exile using a passport in the relative's name. [S56†] If family testimony names a
second identity, keep the claim attributed and compare the exile's last dated settlement entry with
the other person's reported death and the first later record under that name. A 1953 MGB review
describes special settlers using passports in other names. [S57] Keep the two identities separate
until independent evidence identifies the passport user as the missing exile.

Record each review of a case as its own dated episode, with the deciding body and exact wording.
A Khrushchev-era review may annul a sentence for lack of evidence or of a crime without using the
word 'rehabilitated'. A 1990s decision may then rehabilitate formally; in other files the
Khrushchev-era review stood alone, with no later formal rehabilitation. Do not date exoneration by
the only document that uses the word, and do not call a review a rehabilitation unless its wording
sets the sentence aside. The [repression-records discussion](https://forum.j-roots.info/viewtopic.php?f=64&t=561)
reports both patterns from files posters read. It gives no rule for deciding which pattern applies
to a particular case.

## Recover the next document before combining the biography

According to the Dzen author, look in personnel cards for a WWII portrait. [S85†] Inspect
the available scans of the participant's political-worker card or officer's service card.
[S88], [S89] The author reports seeing the edge of a stamp on a portrait displayed with
a service record. [S85†], [S101] Use a partial stamp to look for
the full page that carries the photograph. [S90] Record the document type and locator once
the page establishes the source. Keep a loose crop's source open if the full page is missing.
Exclude facial resemblance from the identification and record a person's recognition as
their attributed claim.

To follow a Russian WWI soldier after the war, check any surviving family lists (посемейные
списки) for his home village. Start with the village and volost executive committee fonds where
the local finding aids identify those series. [S25] The Dzen author reports later family-list
entries recording missing or living status. [S19†] Date a missing notation as the status recorded
by that list. Use an entry attesting that the identified soldier was alive to extend his life
interval and leave his date of return unresolved unless a record gives it.

Early in a WWII search, check family-contributed memorial pages: Бессмертный полк (Immortal
Regiment, moypolk.ru) story pages, where families upload photos, and the Moscow electronic memory
book «Бессмертный полк. Москва» (polk.mos.ru), which holds relatives' scanned photos and wartime
letters on pages that registered relatives can edit. [H30], [H31] Such scans can be missing from
state databases. Search moypolk.ru with its own search, not a web search engine
([research documentation](research-documentation.md#research-log)). Grade the page text and each posted scan
separately with [evidence/proof judgment](evidence-proof-judgment.md), then seek the original.
Use only the documents and text on these pages: never compare faces or identify anyone in their photos. The
pages can name living relatives; keep their details out of shared output.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> An Immortal Regiment advanced search
sends the servicemember's name and any birth date, birthplace or place of call-up entered to
moypolk.ru. Clear the privacy gate in `SKILL.md` before submitting data about anyone who may be living.

Open «РАСШИРЕННЫЙ ПОИСК» in Immortal Regiment's veteran-story search when your WWII lead
gives a name plus a date or locality. Try the surname with the birth date or birthplace, or
the given name and surname with the place of call-up. Run the combinations separately.
[S159 @2026-12-12] According to the Dzen author, use combinations of the clues already known.
[S158† @2026-12-12]

**Privacy gate:** <!-- privacy-gate: contact --> A message to the keeper of another serviceman's
memorial page reaches a living person and says which soldier and family you research; answer the
privacy gate in `SKILL.md` first.

Search memorial pages for identified members of the same unit (однополчане). A fellow soldier’s descendants may hold photographs or documents naming others who served with him [H143], [H148].
Contact a page's keeper only when the user asks, and only through the portal's own contact route, as
in [repository photograph collection search](repository-photograph-collection-search.md).

1. Copy the compilation's original source citation and archival locator. For a name collision,
   compare locality, occupation, relatives, unit/camp, case number and event dates. Keep missing
   descriptors unknown. A birth-year tolerance may widen retrieval; it is not an identity rule.
2. **Privacy gate:** <!-- privacy-gate: request --> The custody and exile requests below ask for
   files on a repressed person and family members who may be living; answer the privacy gate in
   `SKILL.md` before sending them.
   For a repression lead, separate the investigation/decision record from custody, transfer,
   settlement and rehabilitation records. Preserve the exact legal code, jurisdiction and date;
   do not guess a missing subarticle or transfer another republic's numbering automatically.
   A sentence handed down between 26 May 1947 and the entry into force of the decree of
   12 January 1950 (effective on publication) cannot have been a death sentence. The Presidium
   decree of 26 May 1947 abolished capital punishment in peacetime, replacing it with 25 years in
   corrective labour camps, and commuted death sentences not yet carried out; the 1950 decree, as
   an exception to it, allowed the death penalty again for traitors, spies and
   saboteur-diversionists. [H35], [H36] So do not infer execution in that window, and check the
   exact decision date, not the offence date. When a mass eviction is framed as a reprisal for a
   village event, tie the family to the operation, not to the event, unless the document links
   them.
   Treat each file class as its own retrieval target. Posters in a [repression-records discussion](https://forum.j-roots.info/viewtopic.php?f=64&t=561)
   report that the investigation file stays where the case was heard. It holds interrogations,
   the decision and rehabilitation papers, not confinement details. A prisoner's personal file
   stayed where the sentence was served, and a transfer could start a second file. For custody,
   ask the interior-ministry information centre of the region of last confinement for a
   registration card, which may carry a file number or a destruction note. For exile, ask the
   place of exile. A [regulation extract](https://forum.j-roots.info/viewtopic.php?f=64&t=564)
   adds exile/special-settlement files and filtration-check files after capture. It also says
   only the requested person's portion of a group case is supplied. The survival and retention
   claims are unverified, and a destruction note is not a negative search of other series. A
   standard certificate gives only core fields, so request family composition explicitly.
   Record whether you received a certificate, selected copied pages or the file read in person
   ([archive-access guide](https://forum.j-roots.info/viewtopic.php?f=64&t=5700)); cite a
   certificate as the certificate, not the inspected file, and treat an omitted fact such as
   relatives as unchecked rather than absent.
   In Russia, the file of a rehabilitated person is open to relatives who show identity and
   kinship and either the person's written consent or proof of death. Other people need the
   written consent of the rehabilitated person or, after death, of the heirs until 75 years after
   the documents were created (joint order of the Ministry of Culture, MVD and FSB No. 375/584/352
   of 25 July 2006; Law 1761-1, art. 11; Federal Law 125-FZ, art. 25 part 3). [H49], [H50], [H51]
   Reports since 2025 say some state archives refuse researchers access to rehabilitated victims'
   files without proof of kinship, citing Rosarkhiv order No. 38 of 2025. [H52] The 2006 order does
   not govern files of people refused rehabilitation or whose cases were not reviewed; for a file
   with a negative rehabilitation finding, the archive gives a certificate of the review result.
   [H49] Any user can get a rehabilitated person's basic biographical data and the review result
   without consent: that is the short certificate. So ask for the file itself, state the kinship
   and attach its proof, and ask for the time and cause of death and the burial place, which the
   archive must give for a rehabilitated person if it holds them. [H49], [H50]
3. Identify the present custodian from a current official finding aid or archive response for
   the particular file/series. A broad Imperial/Soviet/WWII year division is only a starting
   clue; branch, record creator and later transfers can matter. For example, in Ukraine the SBU
   sectoral state archive (ГДА СБУ) and the Sectoral State Archive of the Ukrainian Institute of
   National Memory (ГДА УІНП) are separate custodians. The final provisions of Law No. 316-VIII
   of 9 April 2015, read in the reproduction on kodeksy.com.ua because the official
   zakon.rada.gov.ua page could not be opened, mandated transfer of the repressive organs'
   1917–1991 records to ГДА УІНП within two years [H42]. This was a reading of the reproduction,
   not a check against the official text. The transfer has not been shown complete: ГДА УІНП's
   2025 report lists no SBU accession, and ГДА
   СБУ still cited its own fonds in 2026. Confirm the holder of the specific file and do not assume
   either. [H43], [H44] Apart from the Russian access rule in step 2, this recipe
   supplies no fixed archive boundary, access entitlement or response-time promise.
4. Record what was delivered: pages/images inspected, stated omissions and any unavailable,
   withheld or redacted material. An inaccessible image is not a negative name search. Do not
   recover deliberately withheld content through alternate image leakage.
5. **Privacy gate:** <!-- privacy-gate: request --> A follow-up archive inquiry asks again about
   a person who may be living; answer the privacy gate in `SKILL.md` before sending it.
   When an archive says “no information,” preserve the repository, series or search scope it
   actually checked. Ask about a documented transfer or another specific creator when relevant;
   do not translate a local reply into proof of universal loss or launch an endless archive sweep.

**Privacy gate:** <!-- privacy-gate: request --> A Belorussian Military District request sends the
servicemember's name and necessary unit and service dates, the requester's details and any required
proof that names living relatives to the Russian or Belarusian military archive holding the series.
Clear the privacy gate in `SKILL.md` before sending it.

According to the webinar presenter, Russian military archives are a lead for Soviet records
concerning Belarus. [S125†] For a WWII service lead tied to the Belorussian Military District,
check for records transferred to the Central Archive of the Russian Ministry of Defence (TsAMO)
in Podolsk and for records retained by the Belarusian defence archive. Use the unit and dates to
verify the holder and access rule for the series. Direct the service-record request to the
confirmed holder. [S126]

**Privacy gate:** <!-- privacy-gate: request --> A repression-record request sends the subject's
name and relevant historical places and dates, the requester's details and any required kinship
proof to the archive, FSB or interior-ministry information centre holding the records. The request
and proof can name people who may be living. Answer the privacy gate in `SKILL.md` before sending.

According to the Dzen guide, a repression index hit supplies leads for a records request.
[S45†] When no entry turns up, use the subject's known name, birth year and residence at the time
to prepare a request for the relevant series. Attribute an unconfirmed event to the family
account in the draft. [S49], [S51]

According to the Dzen guide, use the year and localities of the recorded events to plan requests.
[S45†] For a Russian administrative exile or deportation, direct the inquiry about the removal
and its destination to the interior-ministry information centre for the residence at the time.
Use the place of investigation for the case file and the place of confinement or settlement for
custody, release or a reported death there. Send separate requests when these leads point to
different records and holders. [S50]

For a repression episode with a known file holder, specify which documents you need. According to
the Dzen guide, useful targets include a certificate of the repression event, the personal file,
the sentence and the arrestee questionnaire with any photograph. [S45†] Ask for an archival certificate when you need
official confirmation of the event. Under the applicable access rules, request the personal file
for the episode or specify the pages you need, such as the sentence or decision and the arrestee
questionnaire with any accompanying photograph. [S50], [S51]
Use family details from the questionnaire as leads to the records that establish the relationships.

According to the Dzen author, a repression file can help when a birth or marriage record is
missing. [S149†] Read the arrestee questionnaire for «Национальность» and record any citizenship
entry separately. [S151] If you have a prisoner's registration card from the custody records,
check it for those fields too. [S152] Attribute each value to its dated document and use it to
guide the search for records linking the generations.

If the reply declines access, check whether it cites secrecy, missing proof of authority or
another ground. According to the Dzen guide, clarify the reason before drawing a conclusion about
the file. [S45†] Under the follow-up privacy gate in step 5, ask the responding archive for the
reason in writing if it gave none. Record any stated restriction and whether the reply reports a
search of the requested series. [S52]

**Privacy gate:** <!-- privacy-gate: request --> A rehabilitation application or certificate request
names the repressed person and can name family members who may be living; answer the privacy gate in
`SKILL.md` before sending it.

**Rehabilitation certificates.** For people repressed by administrative order (exile, banishment,
special settlement or forced labour under restricted freedom, including in "NKVD labour columns";
Law 1761-1, art. 3, point «в») [H100], apply to the internal-affairs bodies; for the other categories,
apply to the prosecutor's office. The repressed person, any other person or a public organisation may
apply where the body that decided the repression was located or where the applicant lives, and the
review may take up to three months (art. 6). [H101] Internal-affairs bodies issue a rehabilitation
certificate or a refusal, which can be appealed in court (art. 7); prosecutors review court and
non-judicial decisions and issue certificates or, where they find no grounds for rehabilitation, send
the case with their conclusion to court (art. 8). [H102], [H103] Rehabilitation documents issued in a
former Soviet republic or by a former USSR body are valid in Russia (art. 11). [H104]

The federal archives' reference centre recommends the Interior Ministry's Main Information and
Analytical Centre (ГИАЦ МВД) for certificates on repression, sentences served and rehabilitation, and
the State Archive of the Russian Federation for residents of Moscow and Moscow oblast repressed in the
1920s–1950s. [H105 @2026-11-13]

**Family members have their own status.** Children who were with repressed parents, or with those
who replaced the parents, in imprisonment, exile, banishment or special settlement, and children left
as minors without the care of both parents or one of them because of unfounded repression, are
themselves recognised as repressed and rehabilitated (art. 1.1). The children, spouse and parents of
a person who was shot or died in custody and was rehabilitated posthumously are recognised as victims
(пострадавшие) (art. 2.1). [H106], [H107] So a child, spouse or parent can hold a certificate of their
own, apart from the repressed person's file; compare the places and dates each gives.

**Copies and withheld pages.** Step 2 above says who may read a rehabilitated person's file. Under
the 2006 order, archives copy documents from terminated criminal and administrative files and from
filtration files free of charge at the request of the rehabilitated, of people who had a filtration
file, and of their relatives and heirs (p. 15). Pages with third persons' personal data can be
withheld, sealed in envelopes, or copied with those data removed (pp. 9, 14). A relative of a person
who had a filtration file needs a notarised power of attorney from that person or the heirs (p. 6).
[H108 @2026-11-13] The rehabilitated person and the heirs may also receive the manuscripts, photographs and other
personal documents kept in the file (Law 1761-1, art. 11). [H104 @2026-11-13]

A target can also appear in someone else's case. A sentence 'as ЧСИР' (member of a
traitor-to-the-motherland's family) points to a relative's own entry and case number. That
relative was not always a husband, and a shared surname does not identify them. A person with no
file of his own may appear as a witness, or be mentioned, in the investigation files of
relatives, in-laws or colleagues. Record the interrogation date and his self-reported statements
from that file. Keep each person's arrest, deciding body, sentence and rehabilitation as separate
episodes. The [camp-relatives discussion](https://forum.j-roots.info/viewtopic.php?f=64&t=7064),
a [witness-interrogation example](https://rodgersforum.borda.ru/?1-29-0-00001498-000-0-0-1668855363=)
and a [relative's-case suggestion](https://rodgersforum.borda.ru/?1-29-0-00000128-000-0-0-1768448567=)
motivate this. Absence from repression lists does not show that a person was never repressed or
died naturally. None of these sources establishes a later fate, or a relative's identity without
documented descriptors.

Check records created by the children for dated statements about a parent. A son’s wartime next-of-kin entry can give a family address after a reported 1933 family exile. Seek the exile order before reconstructing any move [H15]. A daughter’s personnel-file autobiography at a district education office gave her father’s occupation and a death year of 1938, without mentioning his arrest [H3-addition-4]. Record the daughter as the informant and seek the arrest, decision and death records separately. Neither entry dates the family’s departure from exile.

When a report wrapper explicitly describes attached family correspondence, continue to the
actual letter and envelope within the available unit. Keep their separate locators, writer,
soldier and addressee roles, date and literal return/delivery address. Use that dated address
for a specific locality-list search; a later list's different date, address and member roles
remain a separate episode. The [attached-letter example](https://forum.j-roots.info/viewtopic.php?f=197&t=1199)
motivates this handoff. Unnamed children in a letter do not establish a named parent's edge,
and a reported attachment remains uninspected until its actual pages are examined.

Read an obtained investigation file for its embedded documents, not only the accusation. The
arrestee questionnaire or interrogation record may name the spouse, children, siblings and
parents. Copied identity papers may cite issuing offices and children's birth-certificate
numbers. A later prosecution's file may hold a petition from an earlier case. Give each item its
own page locator, date and author, and keep earlier-case papers in their first episode. Treat
family answers as the arrestee's own statements: they are leads to civil-registry (ZAGS) or
village-soviet records, not proof of kinship. If two documents list different children, keep both
versions. The [questionnaire](https://forum.j-roots.info/viewtopic.php?f=64&t=561),
[interrogation-record](https://forum.j-roots.info/viewtopic.php?f=64&t=558),
[copied-passport](https://rodgersforum.borda.ru/?1-16-0-00001211-000-0-0-1779216842=) and
[repeat-prosecution](https://rodgersforum.borda.ru/?1-14-0-00000057-000-0-0-1768992933=) reports
each describe particular files. They do not show that every file holds such material, or that an
earlier case file is lost.

In a confiscation interrogation like the one reported by the Dzen author [S134†], attribute
a relayed account of the house search to the neighbor through the person questioned. Attribute
the recalled belongings and the account of items taken directly from the speaker to the
speaker. Keep each statement with its informant in the case notes. [S136]

For a supported conscription-office/date lead, check confirmed surviving series for the
conscription-registration entry and its dispatch/command identifier, and separately the
register of incoming front notifications. Carry actual entry and notification locators into
the next retrieval step. Compare available departure, receiving/training and later-unit
records before treating a former unit's missing report as final fate. Dispatch or a hospital
destination does not demonstrate arrival or death. The [soldiers' records discussion](https://forum.j-roots.info/viewtopic.php?f=36&t=1813)
motivates these complementary series checks without establishing survival or current custody.

When a 1940–1941 Taganrog call-up entry gives only a team or echelon number of the kind
reported by the Dzen author, transcribe it exactly as a dispatch identifier. [S177†], [S178]
Leave the destination open until a separate record names it. [S103], [S13]

**Privacy gate:** <!-- privacy-gate: request --> A dispatch-list request sends the servicemember's
name and necessary dispatch date or group number, the requester's details and any required proof
naming relatives who may be living to the sending commissariat or the archive holding its records.
Clear the privacy gate in `SKILL.md` before sending it.

According to the Dzen account, dispatch and unit assignment were separate steps. [S102†] If the
call-up book gives «номер команды», use it with the sending office and dispatch date to identify the
group's nominal dispatch list («именной список на призывную команду»). [S103], [S104] For a
dispatch under the 1944 personnel-accounting instructions, request the sending office's
returned copy of the nominal dispatch list if it survives. Read the receiving unit's signed
acknowledgment and any notes about men who fell behind, were taken off the train or died en
route. Use the named receiving unit to locate the soldier's enrolment order. [S13]

Record a Taganrog aeroclub graduate's Air Force school candidacy as its own status when a
fragment gives the commission's finding reported by the Dzen author. [S177†] Check the named
1941 Yeysk selection list before recording the graduate as selected for dispatch there.
[S178], [S180] If the name is absent, check the aeroclub book for another date or school and
look for the matching named dispatch list. For a May 1941 Stalingrad flight-school lead, look
for the separate list Emelyanov reports finding. [S179]

**Privacy gate:** <!-- privacy-gate: request --> A wartime death-notice request sends the
servicemember's name and necessary call-up or notice details, the requester's details and any
required proof naming relatives who may be living to the military commissariat or the archive
holding its records. Clear the privacy gate in `SKILL.md` before sending it.

Request a copy of the WWII death notice (извещение, or похоронка) in writing. Include any
reference from the incoming-notice register. According to the Dzen author, name the conscript
list and the notice separately when both are needed. [S80† @2026-12-12] Address the request to the
holder of the notice series. A regional archive may hold transferred notices alongside the
registers. [S82 @2026-12-12] Use a paper letter if the commissariat has no accepted electronic
route. [S81 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: request --> A missing-person list request sends the
servicemember's name and necessary survey or list references, the requester's details and any
required proof naming relatives who may be living to the commissariat or the archive holding
its records. Clear the privacy gate in `SKILL.md` before sending it.

Use the addressee on a postwar household survey's covering letter to identify the recipient,
following the lead reported in the Dzen account. [S102†] Request the servicemember's entry in the
commissariat's missing-person list and any covering letter or reply it references. [S104] When
a reply from the Loss Accounting Directorate gives the month and year from which the person was
listed as missing, record it as the effective date of that status. Keep it separate from the
reply date and the family's last contact. [S106]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A fellow-servicemember query sends
the servicemember's name and any birth year or historical unit details entered to OBD Memorial.
Clear the privacy gate in `SKILL.md` before submitting data about anyone who may be living.

When a Soviet WWII unit roll gives the last known posting, check it for fellow servicemen in
the same dated dispatch. According to the Dzen author, their later postings can suggest where
to look for the missing man. [S72† @2026-12-12] Search OBD Memorial's personnel lists for those
men. [S75 @2026-12-12] Use their documented destinations to choose a receiving unit's rolls or
enrolment orders. Require a record naming the missing servicemember before extending his
service chronology. [S13 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: request --> A postwar veteran-record request sends the
veteran's name and necessary historical residence, return year or award details, the requester's
details and any required proof naming relatives who may be living to the military commissariat
or the archive holding its records. Answer the privacy gate in `SKILL.md` before sending it.

According to the Dzen account, the commissariat kept a separate register for demobilised
servicemembers. [S102†] For a veteran who returned after WWII, use the place where the veteran
settled to identify the relevant commissariat and request the entry in its demobilisation
register («книга учёта демобилизованных»). [S104] Where the headings supply them, copy the full
name, birth year, rank, registration group, military specialty code (ВУС) and historical
residence. Record «дата прибытия» as the date of arrival and establish the date of discharge
from a service record. [S105]

For a Pamyat Naroda entry for the 1985 jubilee Order of the Patriotic War, use the veteran's
documented residence at the time of the award to identify the district or city military
commissariat (военкомат). Request the veteran's row in the local nomination list even if the
portal entry names TsAMO. The Dzen author reports finding a local list for such an entry.
[S37† @2026-12-11] District and city commissariats drew up the nomination lists. [S38 @2026-12-11]
Check whether the office kept its records or transferred them to an archive before sending
the request. [S39 @2026-12-11]

Request both sides of the postwar Great Patriotic War participant card (учётная карточка
участника Великой Отечественной войны). [S39], [S40] The Dzen author reports finding a card
without surviving call-up papers or a military ID. [S37†] Follow the card and award-list leads
even when routine post-demobilisation registration is undocumented. Read both sides of the
card for the unit or place of service and any service dates. [S40]

Read the nomination-list entry for the place of service and any documents it cites as the
basis. According to the Dzen account, the cited certificates had been handed out. [S37†]
If the list cites certificates, ask the record holder whether the commissariat returned the
originals and whether copies survive. Check the inventory for supporting certificates filed
separately from the award list. [S41] When a certificate is unavailable, carry its reference
from the list into the research log and mark the certificate as uninspected.

Read the writing on Soviet WWII family-album photographs for a unit designation. The Dzen
author reports reading a unit abbreviation in an album scan. [S37†] Transcribe the designation
as written, including any abbreviation and date. [S42] Use it to choose a candidate unit and
check the assignment and dates against the veteran's card or nomination-list entry.

If a source names the target's commander or another documented officer associate, retain
the event date and exact name/role. Seek that officer's service record for the relevant date,
then use a supported unit reference to choose documents that might name the target. Do not
carry a unit known in a later year back to an earlier event. The same discussion motivates
this associate-to-unit lead; shared service, the target's presence and fate need their own records.

Before looking for a Red Army unit's war diary, orders or loss reports, establish what the unit was
subordinated to on that date from a dated order of battle, not from a unit web page or a memoir. The
General Staff reference «Боевой состав Советской Армии» gives the composition of fronts and armies
as of 22 June 1941 and the first of each later month, down to divisions, brigades and separate
(non-divisional) units, but not a division's own regiments, as its Part I preface states. [H73]
The General Staff's numbered lists (Перечни) set the periods that
formations and units spent in the field army (Действующая армия); Перечень № 5, for rifle and
similar divisions, is an annex to a 1956 General Staff directive. [H74] Take a regiment's division
from the unit's own documents, and treat online compilations of these references as finding aids:
cite the printed edition and confirm the link in the unit's documents.

Read a wartime letter's address by its form and date. Order No. 0105 of the Deputy People's Commissar
of Defence of 6 February 1943 gave every unit and formation a field-post number as its official name
for correspondence with civilians and its permanent address, replacing the earlier addresses made of a
field-post-station number and a conditional unit number. The change took effect on 1 April 1943, mail
addressed in the old way was still accepted until 15 May 1943, and permanently stationed rear
institutions in the military districts got no field-post number. [H112] Identify the system from the
written address and the letter's date, match the number with a reference for that system and period,
and confirm the unit from its own documents.

Leave the unit's location open when a Red Army letter omits it. The 9 March 1944 postal order
treated disclosure of unit locations in personal letters as a breach of secrecy. [S107], [S109]
Use dated unit records to locate the unit and a named service record to place the servicemember there.

**Stop condition:** finish the bounded source/episode inventory, state the remaining identity or
fate question, and name the document that could distinguish the alternatives. A further inquiry
needs an identifiable input/custodian and a result that can change the decision. Sending a request
or seeking rehabilitation is a separate action requiring the user's scope and current rules.

## Sources

[Primary-source checks and withheld claims](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/russian-military-repression-record-episodes.md).

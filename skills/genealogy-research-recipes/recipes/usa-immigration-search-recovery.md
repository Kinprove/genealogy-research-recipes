---
id: "usa-immigration-search-recovery"
title: "Recover U.S. immigration and naturalization records"
summary: "Trace U.S. immigration and naturalization by sea, air or land border, and read manifests, verification marks and federal files."
kind: "records"
scope: {"platforms": [], "tasks": ["ship and aircraft passenger lists, Canada/Mexico crossing records, naturalization minute books, C-files, A-files and AR-2 records."]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "USA-IMMIGRATION-SEARCH-RECOVERY-01", "text": "The recurring mistake is treating a search miss as a missing ancestor when the failure lies in the selected port, date, recorded name, image, citizenship history or custodian."}]
handoff: ["land-index-book-series-recovery", "russian-empire-jewish-identity-attribution"]
checked: "2026-10-26"
checked_basis: "checked 26 October 2026"
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["request", "third-party-tool"], "contact": []}
router: {"section": "United States", "group": "People, vital and church records", "order": 2550}
---

# Recover U.S. immigration and naturalization records

## Contents

- Goal
- Recovery workflows
- Prompt-craft

## Goal

Recover the record behind a failed name-and-year search. The recurring mistake
is treating a search miss as a missing ancestor when the failure lies in the
selected port, date, recorded name, image, citizenship history or custodian.
Immigration and naturalization are separate events and produce different
records.[3]

This recipe complements `russian-empire-emigrant-origin-recovery`: use that skill
to reconstruct the origin locality, scripts and Eastern European archive
jurisdiction. Here, recover the U.S. arrival and citizenship record packet.
For vendor controls, use the Ancestry or MyHeritage search-recovery recipes;
for an identity conclusion, use `evidence-proof-judgment`.

Keep three small working sheets:

- **Journey table:** record date, event date, original name, supported travel mode,
  departure, arrival, destination, companions, citizenship/traveler category and locator.
- **Coverage table:** repository, collection/series, mode, port/airport or district,
  dates, traveler categories, index versus images, access and gaps.
- **Recovery queue:** failed query or image, proposed repair, exact locator,
  result and next stopping condition.

## Recovery workflows

### 1. Replace one immigration year with a journey sequence

**Trigger:** censuses disagree, a family story supplies one year, or a later
arrival is being treated as the first arrival.

1. Transcribe immigration and citizenship entries from each available census
   image separately; keep their record dates and reported values. Do not average
   them into a new year.[5]
2. Add naturalization arrival statements, dated residences, border entries and
   other documented trips. Separate departure, U.S. arrival and residence.
3. Search distinct arrival windows, including a return trip where the evidence
   permits it. An AR-2 form can distinguish first arrival from most recent
   arrival; extract both fields when present.

**Output:** competing journey rows with a search window for each. **Check:**
every window states which record supports it. Stop treating the years as a
contradiction once they demonstrably describe different journeys.
[NARA AR-2 guide](https://www.archives.gov/research/immigration/alien-registration-ar-2)

Read the reported immigration year in each available 1900, 1910, 1920 and 1930
U.S. population schedule. Carry the birthplace and an estimated birth year into
the passenger search. In 1920, also copy any reported year of naturalization
into the court-search table. Use the voyage date on the identified manifest for
that journey and keep the census answers as separate reports. [N73] [N152] [N156] [N165]

When census birthplace labels differ, check whether the same birthplace fits
both dated jurisdictions, following the hosts' suggestion
from the available excerpt [N372] [N251]. Check each year's instructions
before attributing the change to a border shift. The 1880 instructions called
for the German state, such as Prussia. [N373] The 1900 instructions specified
Germany in place of Prussia or Saxony. [N374] Keep both literal entries when
comparing birthplace evidence with a passenger row.

When a 1915 New York State census row for a foreign-born person gives years
in the United States, preserve that duration and subtract it from 1915 to
set an approximate arrival window. Keep the estimate separate from the
voyage date. [N275] Widen the window if it yields no matching passenger,
following Childs's advice from the available excerpt. [N273]

When reported arrival years conflict, allow for an estimate from someone other
than the immigrant. Leave the informant unidentified unless the schedule
identifies one. [N73] [N251] On the 1940 schedule, identify the informant
before weighing the reported citizenship. Mark arrival year as unasked on that
return. [N252]

If two earlier census returns give the same arrival year and a later return
differs, check the repeated year first when no stronger journey evidence sets
the order. Confirm the date on the matched manifest and keep the other year
open for a separate voyage or a reporting error. [N225]

If dated births place the same household first abroad and then in the United
States, search the interval between them first. Verify whose location each
record fixes before using it to bound another family member's arrival. Keep
separate arrivals and return trips open. [N156] [N157]

When a compiled account assigns a colonial landholder to a similarly named
passenger, compare the earliest documented land transaction with the proposed
arrival. For a Pennsylvania warrant, record the warrant date and look for a
separate record that places the landholder locally. If documented presence
predates the voyage, use that appearance as the latest possible first arrival
date and keep the later voyage open as a possible return. [N262] [N263]

If an Irish marriage entry places the same immigrant in Ireland after a dated
U.S. census residence, start a separate U.S. return search at the marriage
date. If a later U.S. census reports a child born in Ireland after the wedding,
check the Catholic baptism for the date, parents and any stated residence.
Check the intervening U.S. census for evidence of residence. Tighten each
person's search window only with evidence that places that person. Leave
residence open after a missed census or baptism search. [N251] [N255]

Treat the ship and arrival date on an AR-2 as the registrant's own statement, not a verified
locator. Record them as an attributed journey claim, and confirm that the named ship made that
voyage and that the person appears on its manifest before treating it as an established journey.
If the claim conflicts with a manifest already found, record the conflict rather than inventing a
second trip. One AR-2 gave 4 July 1910 for a New York arrival; the named ship made no such voyage, while the passenger had been found on a manifest for 20 June 1907 [N13].

When an immigrant-community church admission or transfer entry names a previous parish,
retain that literal field, date and locator as a separate journey clue. It may identify a
transit or port parish rather than birthplace. Compare independent birthplace evidence and
collateral relatives' stated localities before choosing a natal family. The
[Scandinavian-immigrant example](https://familylocket.com/rlp-202-researching-scandinavian-immigrants-with-jenny-hansen/)
motivates this place-role check without guaranteeing a field or identifying the family.

Read the United Kingdom and British North America categories in Hersch's
1899–1924 U.S. Jewish immigration table as countries of last residence.
[N348] Use Soyer's transit clue from the available excerpt [N347] to keep
an earlier Eastern European leg open when a Jewish immigrant's last
residence is recorded in Britain or Canada. [N349] Use the person's own
records to establish birthplace and how long any stay lasted.

For a return leg through Britain, search British inbound passenger lists and verify their route and
year coverage before recording a gap; a missing list is not evidence the person stayed. In the
[return-voyage discussion](https://forum.ahnenforschung.net/forum/thread/185403/),
a forum participant states this for an interwar return without citing a source. It does not
establish coverage by year or route, or what records the home locality kept, so check the finding
aid of the collection you choose.

For a Polish Jewish survivor, keep a possible Soviet stay open when a late-1940s
U.S. immigration record omits it. Follow Velkovich’s caution from the available excerpt [N223].
Check the case narrative for dated stays and movements before
treating the country of last residence as a wartime itinerary. In a 1949
status-adjustment proceeding, the INS named Poland as the last country of
residence and recorded forced stays in Siberia and elsewhere in the Soviet
Union [N224].

### 2. Diagnose the collection before expanding the query

**Trigger:** a New York or Ellis Island search fails, or a portal's name is
being used as proof of arrival place.

1. Read the selected collection's description. Record its actual ports or airports,
   dates, series and traveler categories in the coverage table.
2. Rank other entry points from evidence: destination, a documented ship,
   relatives' routes, a citizenship file or a border entry. Residence in New
   York does not establish arrival there.[1,5]
3. Search the matching port/series directly. If the relevant period has
   incomplete passenger records, choose another record type rather than
   repeating an unsupported exact-name search.

Before 1 January 1820 there was no federal rule requiring shipmasters to submit passenger
lists. [N88] For earlier arrivals, start with published passenger-list compilations and
surviving port series such as Philadelphia (1800–1819) and New Orleans (1813–1819).
Allow for a list never having been created. Venezia raises that possibility
in his advice from the available excerpt. [N87] [N88]

For a manifest required by the 1819 Steerage Act, check every passenger
section, including cabin passengers where listed separately. The filing
requirement covered passengers taken aboard at foreign ports regardless of
accommodation. [N356] [N357]

If an early customs list is missing, identify the customs district that
handled the arrival. The 1819 act sent the shipmaster's list to the district
collector, who forwarded quarterly copies to the Secretary of State.
[N356 @2026-12-12] [N357 @2026-12-12] Use the port-and-date table for
microfilm M575 to look for copies or abstracts at the ports it covers in
1820–1873. When an abstract gives only a quarter, keep the exact arrival
date open. [N358 @2026-12-12]

Use Filby’s *Passenger and Immigration Lists Index* as a finding aid for early arrivals.
Copy its source code and page number and retrieve the cited record. Its dates
and places can come from a naturalization or another record, so establish the
event type before adding an arrival to the journey table. [N167] [N168] [N146]

When a printed Filby entry is a cross-reference, follow it to the main entry
and read the accompanying names and any stated relationships. If you start
with the main entry, check identified companions under their own names. Use
the source code and page to check whether the entries describe one traveling
party. [N366] [N367]

For a Filby miss, log the edition and supplements searched. Check the base
set and any supplements outside that edition's documented coverage, using
a cumulated volume for the years it covers. Mark unexamined supplements as
coverage gaps and limit the negative result to the volumes searched.
[N366] [N367] [N88] [N368]

If the print 2022 Filby supplement is needed, use the Mount Prospect Public
Library acquisitions list's call number `GS-R 929.373 PAS 2022 SUPP` as a
locator. Confirm the exact volume in the library's catalogue before planning
to consult it. [N366 @2026-12-12] [N369 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Boston index query sends the passenger's name and any birth, residence or travel details entered to MyHeritage. Apply the privacy gate in `SKILL.md` first.

For Boston arrivals in 1848–1891, search the [MyHeritage Boston manifest index](https://www.myheritage.com/research/collection-20681/massachusetts-boston-passenger-manifests-1848-1891).
Use its ship and arrival date to locate the original list. Keep any indexed age, birthplace,
residence and destination as leads until you read the corresponding fields on the image.
[N89 @2026-11-18] [N90 @2026-11-18]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A regional passenger or crew query sends the traveler's name and any entered birth or voyage details to MyHeritage. Apply the privacy gate in `SKILL.md` first.

For a ship lead at Fall River, New London or a listed Rhode Island port, search MyHeritage's
[New England passenger and crew collection](https://www.myheritage.com/research/collection-20348/new-england-passenger-crew-lists).
Record the ship and arrival date from the index, then check the image for the
recorded birthplace and departure. Check coverage by port and series before
using the site's 1829–1957 label to interpret a miss. The archive dates A3468
to August 1918–November 1954 and lists later series separately.
[N149 @2026-11-21] [N150 @2026-11-21] [N108 @2026-11-21]

For a Wilmington or Morehead City ship lead in 1908–1958, search MyHeritage's
North Carolina, Passenger and Crew Lists from its [collection guide](https://www.myheritage.com/wiki/North_Carolina_passenger_lists_index).
Use the ship and arrival date to match the indexed entry to the manifest, then
read the birth and departure fields there. If the site query misses, use the
archive's port listing to locate the 1908–1958 series by port and date.
[N149 @2026-11-21] [N151 @2026-11-21] [N108 @2026-11-21]

Use MyHeritage’s Louisiana, New Orleans, Passenger Lists for a New Orleans ship
lead in 1901–1960. Match the index hit to the manifest by ship and arrival date,
then copy the recorded embarkation and any birthplace or named relatives.
Keep New Orleans in the arrival-port field and copy the stated final destination
separately. [N186 @2026-11-22] [N187 @2026-11-22]

Use MyHeritage’s California, San Diego Passenger Lists (20779) for a San Diego
arrival from 1904. Match the ship and arrival details to the manifest, then
check any indexed birth details against the image. When the viewer presents a
joined manifest, inspect both halves and match the line across them. [N188 @2026-11-22] [N189 @2026-11-22]

If the evidence supports a flight, search the airport's passenger-arrival series,
not only ship lists for the nearest seaport. Keep any supplied airport, airline
and flight details with the date and traveler category. NARA lists airplane and
vessel series separately, sometimes with different date ranges and indexes;
check the selected series' description and access before inspecting its manifest.
A ship-list miss does not test the airplane series. The Cuban-research article
names plane manifests as a possible hometown source; it establishes neither a
particular person's route nor that a manifest supplies a birthplace.[33,34]

For a late-1950s or early-1960s New York flight, check A3998 for arrivals from
1 December 1957 and A3665 for passenger manifests from 1 May 1959. A3665
includes departures too, so confirm the direction on the document. [N108 @2026-11-22] Copy
the route and date from the form. If the image shows only an aircraft itinerary,
crew list or health declaration, find a passenger row before identifying the
traveler as a passenger. [N178 @2026-11-22]

**Output:** a coverage-backed route shortlist. **Check:** a negative result
applies only to the searched series and window. The Foundation's current
Arrival Records Collection includes entry points beyond New York; check the
selected series rather than copying old New-York-only coverage claims.
[Foundation collection guide](https://www.statueofliberty.org/discover/heritagesearch/)

Use Soyer's New York lead from the available excerpt [N347] to put the
Port of New York first in the coverage table for an Eastern European
Jewish immigrant arriving in 1881–1924 when no stronger route clue points
elsewhere. [N349] [N350] Use the arrival date and the station chronology
below to evaluate Castle Garden, the Barge Office and Ellis Island.

For a New York arrival, set the station from the arrival date before you name it or choose a
station-named index. From 1820 ship captains gave passenger lists to customs officials.[N61]
Before 1855 there was no immigration station, and the lists were collected at whatever pier the
ship docked.[N62] Castle Garden was the port's immigration station from 1855 to 1890. The Barge
Office in the Battery was used while Ellis Island was built, and Ellis Island received
immigrants from 1 January 1892. After the June 1897 fire the Barge Office was used again until
the new main building opened on 17 December 1900.[N63] Do not write "came through Ellis Island"
for an arrival before 1892 or between June 1897 and December 1900. Do not report a list for an
arrival before June 1897 as lost in the fire: the fire burned the immigration manifests for those
entries, but the customs lists remain.[N63]

For a New York arrival near the station handover, use 3 August 1855 as Castle
Garden's opening date and 19 April 1890 as the start of federal processing at the
Barge Office. Check the arrival and inspection dates separately if they straddle
the change. Keep the New York passenger-list search open across the handover.
[N152] [N153] [N154]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A broad New York passenger or crew query sends the traveler's name and any entered birth or voyage details to MyHeritage. Apply the privacy gate in `SKILL.md` first.

Search MyHeritage's [Ellis Island and Other New York Passenger Lists, 1820–1957](https://www.myheritage.com/research/collection-10512/ellis-island-other-new-york-passenger-lists-1820-1957)
for New York arrivals across the Castle Garden, Barge Office and Ellis Island
eras. The collection draws on M237 and T715. Save the ship, arrival date and
numbered line from the manifest. [N166 @2026-11-21] Use the collection dates to
choose where to search and the station chronology to describe the arrival.
[N152 @2026-11-21] [N155 @2026-11-21]

When a trip abroad is documented, include U.S.-born travelers in the arrival
search, following Lee's advice from the available excerpt. [N280] For a
1920s return, check the same voyage's *List of United States Citizens* when
the series includes it. [N282] [N284] Log the voyage as a return.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A New York citizen passenger query sends the traveler's name and any entered birth or voyage details to Ancestry. Apply the privacy gate in `SKILL.md` first.

For a New York return, search the Ancestry collection linked under T715 in
the National Archives port guide. Use the ship and arrival date to find
the citizen list if the name search misses. [N108 @2026-12-11] [N283 @2026-12-11]

For a Swedish migrant with a lead through Britain, test Liverpool as the
Atlantic embarkation port. If that lead fails, broaden the search without an
embarkation constraint. Keep the Swedish departure port and Atlantic
embarkation in separate journey fields. [N152] [N158]

For early New York customs lists, look first for the name, age, origin and any occupation
in the columns actually provided. Expect fewer details than on later immigration forms.
Kathryn Marks points to that difference in her advice from the available excerpt. [N91]
Use the form heading and date to judge whether a missing detail was ever asked. [N92]

For a New York arrival, record the port and leave the inspection site open until a
source identifies it. This follows Marks's advice from the available excerpt. [N91]
Most arrivals after mid-1924 did not go to Ellis Island. If the question is whether
someone went ashore there, look for a detention or other record that places them on
the island. [N92]

For an 1880s New York arrival, check passenger class before assigning an
inspection site. The commissioners' 1883 report distinguishes shipboard
checks from the examination of steerage passengers at Castle Garden. [N305]
According to a travel letter excerpted by Kyläkoski, first- and second-class
passengers completed formalities aboard ship on one April 1883 arrival,
while third-class passengers completed them at Castle Garden. [N304†]

If the person may have worked aboard a ship, check the crew schedule for the known
voyage. Looking for crew manifests is part of Marks's advice from the available excerpt. [N91]
For New York vessel arrivals in 1897–1957, use the T715 ship and date locator to find
the crew list. Keep employment aboard separate from immigrant passenger status. [N94]

For nineteenth-century arrivals that fit the Balch Institute's passenger data,
check the Russian, German, Italian or New York Irish Famine series in NARA's
[electronic-records guide](https://www.archives.gov/research/genealogy/electronic-records).
[N102 @2026-11-18] Reuse the manifest ID to match the passenger and vessel files and
retrieve the original by ship, port and date. Series labels do not restrict every
passenger to the named nationality [N103 @2026-11-18]. The account from the available excerpt identifies all four series [N101 @2026-11-18].

Use the port encoded in the Balch manifest ID to choose the arrival series.
Read the ship, departure port and arrival date in the linked header and use
them with the decoded arrival port to retrieve the original list. [N103]
The Just Genealogy example from the available excerpt illustrates the
passenger-to-header lookup. [N183]

For an 1846–1851 New York lead, check the Irish Famine series even if the
traveler's origin was elsewhere. Use the dates listed for each of the German,
Italian and Russian series when searching those files. The Irish Famine window
applies to that series. [N152] [N102]

For a Spanish cigar worker who settled in Tampa around the turn of the twentieth
century, include sailings from Cuba when browsing the Tampa arrival lists (M1844).
Use the recorded embarkation port to test for a separate Spain-to-Cuba leg.
[N135] [N136] [N108]

For a Spanish immigrant linked to a Hawaiʻi sugar plantation, start with the
1907–1913 window in the Honolulu vessel manifests (A3422 or A4156).
For the 1907 S.S. Heliopolis sailing from Málaga, use the separate Hawaiʻi State
Archives passenger index and MFL 50, reel 17. For other sailings, use the
ship and date to browse; the state archive's general 1900–1921 index is to ships.
[N135] [N137] [N108]

For a Chinese traveler under the exclusion laws, a passenger-list search is not the only arrival
route. Check the exclusion registers kept at the port of entry for the recorded status category
(for example laborer, merchant or son of a native) and the admission result. Then look for the
person's exclusion or immigration case file. These files can include departure statements,
photographs, signatures, letters and witness interview transcripts. Treat status claims and
testimony as statements made to win admission, not as independent proof of kinship. The
[My China Roots demonstration](https://www.youtube.com/watch?v=x5P9fKp25lw) shows these record
types through one vendor's images. Confirm the custodian and the file locator separately.

For a San Francisco arrival, require a record that places the traveler at
Angel Island before naming the station. In late 1940, look for the inspection
site and any detention or transfer date in the case file. The administration
building burned on 12 August 1940 and the station moved to mainland San Francisco
on 5 November. A detainee's file can span both sites. [N169] [N170]

For a Chinese arrival at San Francisco, use M1414 (1882–1914) to check the
separate Chinese passenger lists and M1476 (1903–1947) for the admission or
denial in the indexed registers. For a returning Chinese laborer in 1882–1888,
use M1413 to connect the recorded departure and return ships and dates and to
look for the stated original arrival. [N169] [N171]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Chinese arrival index query sends the traveler's name and any entered birth or arrival details to Ancestry. Apply the privacy gate in `SKILL.md` first.

For the San Francisco arrival lead from the available excerpt, search Ancestry's Chinese Arrival Case Files Index (1884–1940). [N120 @2026-11-20]
Record the indexed name, age, gender, birth date and place, arrival date and ship
where supplied. Save the case and box numbers for the corresponding San Francisco
investigation file, NAID 296445 (1884–1944). The index dates extend beyond Angel
Island's 1910–1940 station years. [N121 @2026-11-20] [N122 @2026-11-20]

**Privacy gate:** <!-- privacy-gate: request --> An arrival case-file request sends the traveler's name and case locator to NARA at San Francisco. Apply the privacy gate in `SKILL.md` first.

Request the original investigation file by case number from NARA at San Francisco
in San Bruno. If the index misses, use the San Francisco vessel manifest M1410
to reconstruct the case locator from the ship's arrival number and the ticket
number or, after 1910, the manifest page and line. [N121 @2026-11-20] [N122 @2026-11-20]

For a return through San Francisco, rebuild the case locator from that
arrival’s manifest and retain it beside the earlier locator. [N169] If the
arrival leads to a file gap, check the series for the most recent port or the
INS office near the last documented residence for a consolidated case. [N172]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Riverside catalog query sends the traveler’s name and any entered travel details to NARA. Apply the privacy gate in `SKILL.md` first.

Search the Riverside series in the NARA Catalog for a Chinese exclusion case
with a Los Angeles, Calexico, Nogales or San Diego office lead. Use the office
series and retain its case locator. [N172 @2026-11-22] The digitization project covers a
subset, so keep the underlying office series in the recovery queue after an
online miss. [N185 @2026-11-22] The Genealogy Gems discussion
from the available excerpt points to this release. [N184 @2026-11-22]

### 3. Recover the recorded name without inventing a renaming event

**Trigger:** the U.S. name is absent from the arrival index.

1. Build a compact variant list from earlier records, original-language given
   names, initials and recognizable handwriting alternatives. Routine renaming
   by Ellis Island inspectors is a misleading search premise.[8]
2. Remove the first name or exact-age restriction; test one variant at a time.
   Add one discriminating attribute such as companion, residence or ship.[10]
3. Search an accompanying child or spouse when the adult's entry remains
   elusive, then read the surrounding party in the image.[7]

**Output:** a query ladder and candidate manifest rows. **Check:** preserve the
indexed spelling and the image reading separately. A spelling resemblance
retrieves a candidate; companions and destination details must connect it to
the researched person.

On an English-language passenger manifest or naturalization paper, check names
and places of origin for forms in the original language. [N351] [N352] [N353]
Keep the recorded text in the extract and put any English equivalent in a
separate field. Use the recorded place as the starting point for
[historical place-name resolution](historical-place-name-resolution.md).

When several same-name passengers fit the known dates and places, take a named
associate from the immigrant's U.S. census household, such as a fellow boarder.
On an 1850 return, check dwelling and family numbers to verify the household.
[N253] Look for the associate on each candidate sailing. Save both passenger
rows in their original line order. Treat nearby unmarked rows as an association
lead when the census also places the two candidates in the same household.
Keep identity and kinship provisional. Elder's boarding-house example
from the available excerpt illustrates the comparison. [N250] [N251]

For a sea arrival under the 1893 act, treat the original manifest name as the
name recorded at embarkation. Compare it with the forms in birth, predeparture
and later U.S. records. Date any documented change and retain the literal
spellings from each record. [N225] [N226]

On an Ellis Island manifest, preserve the departure entry and any name added
above or beside it. Copy any date or file number tied to the amendment. Use a
passenger's correction request or an error documented during inspection as a
lead. Assign the amendment to inspection only when the evidence dates it there.
[N292] [N293] [N294] [N295]

When a U.S.-bound passenger's travel papers and original manifest differ,
test a translated given name or a transliterated spelling as a possible
rendering made when the carrier prepared the list. Keep both literal readings
and use the voyage and traveling party to test the match. [N292] [N296]

For a Scandinavian immigrant, list English and original-language equivalents
for the given name and patronymic separately. Put Johan and John on the
given-name list. For Johnson, include Norwegian candidates such as Johnsen,
Johansen and Johannesen. Require a voyage or family link before assigning two
forms to the same person. [N225] [N227] [N228]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Foundation search sends the passenger's name and any birth, residence or arrival details entered to the Statue of Liberty & Ellis Island Foundation. Apply the privacy gate in `SKILL.md` first.

In the Foundation's [Arrival Search](https://www.statueofliberty.org/arrival-search/),
start with the surname and leave Exact Match off when the spelling is uncertain.
If the results are crowded, add Arrival Location or one supported field under
Advanced Search. Use a range around an estimated Birth Year or Arrival Year.
Keep Last Residence separate from birthplace. [N93 @2026-11-18]
Marks's advice from the available excerpt is to narrow crowded results with
known details and allow a couple of years on either side. [N91 @2026-11-18]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A One-Step query sends the passenger's and any companion's names and the town or voyage details entered to Stephen P. Morse's One-Step tool. Apply the privacy gate in `SKILL.md` first.

If the Ellis Island name search is empty and the town is known, try the One-Step enhanced Ellis Island form.
Search by Town Name with the surname blank, then narrow a crowded result by
First Name of Companion or another supported attribute. Confirm which place
the original manifest field records. [N113 @2026-11-20] [N114 @2026-11-20]

If you need to choose a One-Step tool, open Morse's [About this Website and how to use it guide](https://stevemorse.org/onestep/onestep3.htm).
Use the Ellis Island section to choose a passenger-name search, a ship-arrival
search or a direct lookup by roll and frame, according to the locator you have.
[N147 @2026-11-21] [N148 @2026-11-21]

When building the query ladder, give children traveling with an Italian mother
variants under both her birth surname and the father's surname. For a Jewish
emigrant, include Yiddish forms of the given
name when the person's records or family context support them. For earlier
New York lists, include an abbreviated given name such as `Wm` for William.
For a married woman, include her husband's surname on its own and inspect
candidate entries headed `Mrs.` These variants come from the available excerpt
of Marks's interview and from Cooke's interview notes. [N91] [N98] Use the
surrounding rows and independent records to confirm the person and relationship.

In the Statue of Liberty–Ellis Island database, the
[Genealogy Gems interview](https://www.youtube.com/watch?v=4xyd2c5Cv1Q) recommends not using the
search filters for arrivals outside 1892–1924. It says many post-1924 records were added later,
indexed only by year with a 1 January placeholder date, so a month-and-day search returns
nothing. Never record an indexed 1 January as the arrival date until the manifest image confirms
it. An empty exact-date search does not show absence. This describes the indexing in 2023;
re-check current behaviour.

When the U.S. surname differs from earlier records, look for a record that states the change.
Naturalization papers can ask what name the applicant will use, a pension file may give an
alias, a passport application may explain a difference from the father's name, and courts or
newspapers may record a legal change. Log each earlier name with its source and date. Allow for
parallel use too: a congregation's register may keep the birth name while newspapers or work
records use an anglicized form. For Italian emigrants, also search a married woman under her
birth surname. Children listed beside an adult with another surname may be travelling with their
mother. [Castillo's talk](https://www.youtube.com/watch?v=qDW8dEp5mN0),
[Lisson's discussion](https://www.youtube.com/watch?v=dcx-iIn1TzE) and the
[Italian-records discussion](https://www.youtube.com/watch?v=UC1J5HuNYns) motivate these checks.
They do not show that a given file states a change or how a clerk recorded a surname, so confirm
relationships from other records.

After a search yields no court order or name-change form, keep informal
post-arrival surname adoption open. Use dated U.S. records linked to the
same immigrant to establish when the later surname was already in use.
Leave the adoption date open unless a record establishes it. [N292] [N296]

If a child’s historical birth entry already in hand names the immigrant as a parent, copy the parent’s surname as written. Seattle’s 1890–1891 register entries include both parents’ names. Check the form for the child’s jurisdiction and year. Compare the surname with the embarkation entry and any dated naturalization papers for the same person. If registration was delayed, use the date the surname was recorded to test how early the document attests to that spelling. Leave the time and place of adoption open. [S1]

If the manifest and later U.S. records give different surnames, check dated
U.S. records from the first five years after arrival for the later form.
Widen the search beyond that window if it yields no dated match. [N301] [N302]

### 4. Split a Canadian or Mexican route into its actual legs

**Trigger:** an ancestor is present in the U.S. but no plausible U.S. sea
arrival appears, or records mention Canada or Mexico.

1. Search the possible arrival into the neighboring country separately from
   the subsequent U.S. land entry. Do not force both events into one year.
2. Check U.S. border series for the crossing period and traveler category,
   including people whose nationality differs from the neighboring country.[N9]
3. Read the recorded crossing station and destination. The St. Albans district
   collection name does not establish a crossing at St. Albans, Vermont.[N40] Open
   the card's reverse or second page: it can record a medical examination, the
   admission decision with its reason, and where the person left the United
   States. Add that exit as its own journey row.[N9]
4. For a double surname, search each component and the combined form; preserve
   the actual image spelling. Tabulate repeated crossings as separate events.[N9]

**Output:** a linked route with documented and missing legs. **Check:** each leg
has its own locator; an unavailable early series is a coverage gap.
[NARA series by port of entry](https://www.archives.gov/research/immigration/ports),
[Mexican border crossing series and coverage](https://www.archives.gov/research/immigration/border-mexico),
[Canadian-border district explanation](https://www.archives.gov/publications/prologue/2000/fall/us-canada-immigration-records-1.html)

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Canadian route index query sends the traveler's name and any entered birth, residence or journey details to the selected provider, FamilySearch or Ancestry. Apply the privacy gate in `SKILL.md` first.

For a crossing station lead, use the Canada-to-U.S. indexes on FamilySearch and Ancestry
(collection 1803785, labelled 1895–1956, and collection 1075, labelled 1895–1960).
Use the Research Wiki series table on the FamilySearch collection page to choose
the microfilm and determine whether a second manifest is expected. For the
St. Albans district, use FamilySearch collection 2185163 (1895–1954), which
includes Soundex indexes M1461 and M1463 and manifests M1464 and M1465.
Read the crossing station on the card or manifest. [N109 @2026-11-20] [N110 @2026-11-20]
A record filed under St. Albans places the crossing at Sault Ste-Marie,
Michigan, in the example from the available excerpt. [N107 @2026-11-20]

For a Canadian pre-examination lead, follow the Ancestry link for A3451
(Winnipeg, 1922–1954) or A3463 (Halifax, 1923–1933) in the National Archives
[digitization table](https://www.archives.gov/digitization/digitized-by-partners).
[N329 @2026-12-12] Amit suggests the search from the available excerpt
[N328 @2026-12-12]. Record the examination separately and
look for an admission record at the U.S. crossing station.

For a Detroit lead from the available excerpt, search Ancestry's Detroit border crossing and passenger collection (1070). [N107 @2026-11-20]
Use the record type and year to choose the series. For example, NARA lists
Detroit entry cards as M1478 (1906–1954), vessel passenger and alien crew
lists as M1479 (1946–1957), and a later vessel and airplane series as A3728
(1957–1981). Use each series' own span when judging a miss. [N111 @2026-11-20] [N108 @2026-11-20]

For a Detroit land crossing, search FamilySearch collection 1916040 for
M1478 entry cards. [N364 @2026-12-12] [N365 @2026-12-12] Use the card
series' 1906–1954 span to judge a miss. [N108 @2026-12-12] Treat 1956 on
FamilySearch and 1963 on Ancestry as collection title dates. [N365 @2026-12-12]

For a Canada-to-Michigan lead outside Detroit, follow the Ancestry link
where listed for the relevant series in the digitization table. Use A3429
for the listed ports including Sault Sainte Marie, or A3441 for Port
Huron. For a Lake Michigan lead at Grand Haven, Manistee, Muskegon or
South Haven, A3433 covers vessel crews from May 1948 through December
1956. If only a crew list covers the port and dates, leave passenger
coverage open. [N329 @2026-12-12]
Amit suggests checking Michigan arrival lists from the available excerpt.
[N328 @2026-12-12]

For the Canadian seaport lead from the available excerpt, search Ancestry's U.S.-bound vessel collection
(60501) for passenger and crew entries in 1912–1939 or 1953–1962. [N107 @2026-11-20]
Use the port and vessel to retrieve that arrival leg, then check for a separate
U.S. land entry. [N112 @2026-11-20] [N108 @2026-11-20]

On a land-border form, copy any prior U.S. visits, companions and named contacts
at either end as separate clues. Treat the recorded relationship as a lead.
On Form 1-Canada, use the earlier Canadian port, date and ship to retrieve
the overseas leg. For someone whose destination at that time was Canada,
browse the Canadian passenger list even if the U.S. list made at the Canadian
seaport omits the traveler. [N132] [N134]

If the Canada-to-U.S. manifest gives a last residence without dates, copy the
place into the journey table and leave the start and duration open. Use dated
arrival or residence records to bound the stay. [N134] [N261] Amit's example
from the available excerpt gives a previous residence without a duration. [N328]

On the Canadian side, Library and Archives Canada staff said in a
[2017 interview](https://www.youtube.com/watch?v=Dqa7RGnfDOk) that no Canadian government
border-entry records exist before 1908, and that Canada recorded entries, not departures. Treat
this as the speakers' description: unless a repository finding aid shows otherwise, do not expect
pre-1908 Canadian land-border lists, and do not treat a missing Canadian exit record as negative
evidence. Census and city-directory entries can bracket otherwise undocumented
crossings. Verify current LAC coverage. Before treating an early Canadian arrival list as a full
roster, check which passengers it itemizes. Some earlier lists left out personal details for
wives, minor children, labourer groups and cabin passengers, so a spouse or child who seems to
be missing stays an open question. The
[Scottish-migration lecture](https://www.youtube.com/watch?v=aZgUeKOaLtY) does not identify which
years or ports are affected.

A crossing record from Canada is not by itself an immigration event. MyHeritage's guide to its
*United States, Border Crossings from Canada, 1895–1956* collection says it also records American
citizens visiting Canada, tourists and people on work trips,[N64 @2026-11-12] and the collection's
2021 release notice says many of its records concern U.S. or Canadian citizens crossing for work
or travel.[N65 @2026-11-12] Search it for an ancestor who never emigrated as well. Read the
recorded citizenship, residence and destination before adding a migration row, and log a return
from a visit as a trip in the journey table.

For a Mexican crossing, keep the provider's date range separate from the underlying port
series. FamilySearch labels its index *United States, Border Crossings from Mexico to United
States, 1903–1957*; it includes aliens and citizens at various ports, not every crossing.
For a year outside that span, return to the port-series coverage and another provider rather
than extending the index's negative result. [N68 @2026-11-16] [N69 @2026-11-16]

For a Canadian route before 1895, do not expect a U.S. Canadian-border entry from the St. Albans
series described by NARA. Search the arrival into Canada and dated residence evidence instead;
a Canadian ship arrival and the later land crossing remain separate events. [N70], [N71]

For an early crossing from Mexico, use the start date of the individual port
series. For Laredo, check M2008 for rail and footbridge arrivals from July 1903
through June 1907, including years before general land-border reporting began
in 1906. Mark August 1904 through April 1905 as a gap in that roll. [N9] [N307]

If the port series yield no entry and dated records place the traveler on both
sides of the border, keep a crossing outside an official checkpoint possible.
Use those dates to bracket the crossing and leave inspection status open.
[N9] [N306] [N310]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Mexico-to-U.S. border query sends the traveler's name or name variants and any entered birth, port or crossing date to the selected provider, FamilySearch or Ancestry. Apply the privacy gate in `SKILL.md` first.

For a Mexico-to-U.S. image lead, start with the FamilySearch index (1803932).
[N69 @2026-12-12] Carry the indexed port and date to [Ancestry collection 1082](https://www.ancestry.com/search/collections/1082?redirectFor=db.aspx)
and open the matching image. If the record link fails, browse by description
and NARA roll number. [N306 @2026-12-12] [N308 @2026-12-12]

Read the form number before deciding what a Mexican-border image can tell you.
In the Nogales M1769 series, use the arrival date and the serial number near
the sex field on Form Spl. 259 to retrieve the longer Form 548. Read Form
Spl. 442 as a nonstatistical crossing record and copy any cash carried
directly from that card. [N9] [N309]

Try spaced, joined and particle-free surname forms in the Mexican-border
index, such as *De La Cruz*, *DeLaCruz* and *Cruz*. When browsing an
alphabetically filed port series, start under the core surname. Preserve
the spelling and spacing on the image. [N9] [N306] [N69]

### 5. Recover an arrival through the departure list

**Trigger:** the arrival transcription is confusing, or the departure port
and sailing are known.

1. Locate the departure collection and any separate handwritten index.
   Search surname alone if the full-name query fails.
2. Compare departure and arrival images using sailing, age, party members
   and destination; differences become questions to resolve.
3. Distinguish the passenger's intended final destination from the ship's
   arrival port and intermediate calls. Preserve those fields separately.[7]

**Output:** a paired departure/arrival extract with unresolved differences.
**Check:** confirm the same person and journey before combining the entries.
Two websites reproducing one manifest are alternate access paths to that
record, not two independent attestations.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A British outward-list query sends the passenger’s name and any entered residence or voyage details to FamilySearch. Apply the privacy gate in `SKILL.md` first.

If a U.S. arrival search stalls and the route may have crossed Britain,
test the Atlantic leg from Liverpool even for a traveler with a non-British
nationality. Treat a Hull lead as a possible transfer into Britain. [N176 @2026-11-22]
For an 1890–1960 lead, search the BT 27 outward passenger lists through
FamilySearch’s *United Kingdom, Outgoing Passenger Lists*. Keep the original
embarkation leg separate from the Atlantic sailing you recover. [N177 @2026-11-22]

For a Swedish arrival in 1820–1850, look up Nils William Olsson and Erik Wikén's
*Swedish Passenger Arrivals in the United States, 1820–1850* through the
[Library of Congress passenger-list guide](https://guides.loc.gov/nordic-scandinavian-emigration/passenger-lists).
Use the U.S.-wide volume when the port is unknown. Follow any listed ship and
date back to the original list. [N145 @2026-11-21] [N146 @2026-11-21]

Departure lists survive unevenly. Choose the series from the manifest's port of
embarkation and record that series' surviving span in the coverage table before
searching:

- **Hamburg:** the Staatsarchiv Hamburg holds 555 volumes of emigrant lists,
  1850–1934, also searchable on Ancestry.[49]
- **Bremen:** most original lists were destroyed. About 3,000 survive for
  1920–1939, and copies made for statistics survive for 1907/08 (only about 16%
  of those lists) and 1913/14.[50,55]
- **Rotterdam:** the Stadsarchief Rotterdam holds the Holland America Line
  passenger lists with a name search. The index names only the person who made
  the booking, often with an initial for the first name, so search the person
  likely to have made the booking, and do not expect other party members to be
  named.[51]

A published passenger compilation is a derivative, so read its introduction. Some departure-port
compilations, such as a Bremen-to-New York set, were rebuilt from U.S. arrival manifests. Cite
such a compilation as derived from the arrival record, not as independent departure evidence,
and check each entry against the arrival image. For the 1727–1808 ship lists of German
passengers, which the speakers describe as held by the Pennsylvania State Archives (confirm the
holding before requesting), cite Strassburger and Hinke's German
Pioneers volumes as transcriptions. When the immigrant's signature or written name form matters,
ask the Pennsylvania State Archives for copies of the original ship lists. The
[German-origins lecture](https://www.youtube.com/watch?v=2PxBQeskcSI) and the
[State Archives staff account](https://www.youtube.com/watch?v=lZl4PtvBXIU) motivate this step.
They do not describe the compilers' extraction criteria or which lists carry signatures, and a
signature alone does not identify a person.

For the 1 August 1635 *Elizabeth de Lo* list in Tepper's *Passengers to
America*, use the contents to trace the excerpt to *The New England Historical
and Genealogical Register*, volume 4 (1850), p. 191. [N366] [N88] [N370]
Match the date, ship and master, Christopher Browne. Record Virginia as the
stated destination and leave actual landfall open. [N370]

The *Register*'s Master of the Rolls and New England conjectures introduce
the 15 May 1635 *Plaine Joan* list in volume 2 (1848), pp. 211–212. [N371]
For the *Elizabeth*, require evidence specific to that list for the original's
archival location or any onward route. [N366] [N370]

#### Recover a Philadelphia arrival from captain’s and oath lists

For a German arrival at Philadelphia, use the three-volume 1934 edition of
Strassburger and Hinke’s *Pennsylvania German Pioneers*. Start with the
Index of Pioneers in Volume III and follow its volume and printed page to
the list in Volume I (1727–1775) or III (1785–1808). Save the ship, arrival
date and list number. [N286] [N287] [N289]

Check the arrival year against the surviving intervals in the
[Pennsylvania State Archives guide](https://www.pa.gov/agencies/phmc/pa-state-archives/research-online/research-guides/ships-passenger-lists).
The ship-list series covers 1727–1744, 1746–1756, 1761, 1763–1775 and
1785–1808. Log a year outside those intervals as a coverage gap and keep
the arrival open. [N290 @2026-12-12]

If the captain’s list (A) is missing for a colonial sailing, check the
same sailing’s oath of allegiance (B) and oath of abjuration (C). Use an
identified signer’s entry as evidence of arrival on that sailing. Keep the
oath date separate from the arrival date. The oath lists generally record
males aged 16 or older, and some early lists omit men too ill to appear.
Leave an unlisted woman, child under 16 or ill passenger open as a
possible traveler. [N286] [N287] [N290]

For a named Pennsylvania oath taker in 1727–1775, use the printed surname
index in Egle’s [*Names of Foreigners Who Took the Oath of Allegiance*](https://libsysdigi.library.illinois.edu/oca/Books2008-07/namesofforeigner00egle/namesofforeigner00egle.pdf#page=11).
Follow the printed page number and read the list heading before recording
the person as an oath taker. The compilation also transcribes passenger
lists. [N311 @2026-12-12] [N317 @2026-12-12]

Check whom the captain’s list names before interpreting an omission.
Some lists name only men. Check whether entries are grouped by family
or split into categories such as men, women, boys and girls. Search
across the categories and pages for members of the same family. [N286] [N287]

When a woman or child is missing from a colonial Philadelphia captain's list,
look up the known head of household in the printed index. Read the matched
captain's list for unnamed family members or a household count. Keep the
missing person's passage tentative until a record identifies them. [N366] [N287]

For a 1727–1775 oath entry, match the vessel, date and list number and
letter to its facsimile in Volume II, where available. If the reading
hinges on a faint stroke, compare the archival image. The editor
strengthened faint lines and traced some names for the plates. [N286] [N288]

To find the archival image, browse the
[PA Digital Archives ship-list series](https://oa-psa.libnova.com/browse/collection/196?limit=10)
by sailing date and list number. A and B are on rolls 4229–4230 and C is
on roll 4231. [N291 @2026-12-12]

When a list heading gives “from Rotterdam” and “last from Cowes,” enter
Rotterdam as the named departure and Cowes as the last port named before
Philadelphia on the same sailing. Leave the passenger’s home locality
open. [N286] [N287]

#### Follow a known vessel into a bibliographic source

For an already supported ship and journey, search a vessel bibliography for references
to a log, voyage account, passenger or crew record. Preserve the cited title, volume/page
or manuscript description and follow it to the actual library or archival holding.
A bibliographic entry remains a lead until the cited material is retrieved and inspected.

Before attaching a reference or illustration to the journey, compare its dates and vessel
with the supported sailing: use vessel type, captain, tonnage or documented renaming when
available. Keep unresolved namesakes separate, including different voyages of the same
ship. Preserve an original spelling beside a proposed correction. A contemporary account
can supply voyage context without proving that the ancestor personally experienced each
event it describes. The ShipIndex interview illustrates this bibliography-to-holding route
and the risk of same-name vessels; it does not establish current holdings or access.[32]

For colonial Pennsylvania, keep a German passenger's arrival allegiance oath separate from a
naturalization proceeding. The province required foreign males aged 16 and over to swear
allegiance from 1727; that ship-list oath alone does not establish naturalization. Record the
document's actual title and date before assigning a citizenship event. [N81], [N82]

### 6. Reconstruct the whole manifest row

**Trigger:** an index exposes only a name and year, a relative is missing, or
the apparent destination does not fit.

1. Save the heading, ship, arrival date, list/page number and passenger line.
2. Inspect adjacent images for the continuation of the form. Match the list
   and line numbers across the two halves; the next displayed image alone is
   insufficient.
3. Extract each labeled place separately: birthplace, last residence,
   embarkation, intended destination, relative left behind and U.S. contact.
   Read companions' rows where they explain the party.[6,7]

**Output:** a full-row extract with both image locators and a contact queue.
**Check:** the headings govern the interpretation. A contact recorded as an
uncle, cousin or friend is a lead to investigate, including its address; it
does not establish that relationship without further records.[6,11]

On an early New York customs list, copy the reported country the passenger
belongs to from the individual row. Keep it separate from birthplace and the
ship's port of embarkation. If the row names Canada as the intended country of
settlement, enter New York as the arrival port and Canada as the destination
lead. Leave the onward crossing open until a separate record supports it.
[N254] [N251]

On a customs manifest with a shipmaster's declaration, turn back to that page
and record who swore to the list and which boarding ports it covers. Keep the
ports named for the list separate from the passenger's own boarding place.
On a form with the accommodation field required by the 1855 act, copy the
part of the vessel from the passenger's own row. [N356] [N360] [N361]

For a suspected death at sea, check the declaration and any voyage-death
entries on the customs list. Copy the reported count and any names and ages
given for the dead. Match a named entry to the passenger before recording
the death. A count alone leaves the passenger's fate open. [N356] [N360] [N361]

For a U.S. immigration-station registry entry under section 1 of the Act of
29 June 1906, copy the name, age, occupation, written physical description
and arrival date. Record birthplace, last residence and intended U.S.
residence separately. Include the vessel for a port entry. Section 31 made
the registry requirement effective at passage. [N375] [N376]

When a historical U.S. manifest gives an unexpected occupation, compare it
with any occupation in the emigration permission and in dated destination
records such as city directories. [N379] [N380] Keep the arrival candidate
when other identifiers such as origin, dates and companions still fit, as in
Garber's comparison from the available excerpt. [N378] Record each occupation
with its own date and leave the reason for the difference open.

In the Foundation’s Arrival Details, take the line number and image reference
to View Full Image. Read that row on the image. Use the text view as a
locator. [N182 @2026-11-22] Check adjacent images for a continuation, matching the
list and line numbers. Use the Foundation’s [Tips & Tricks guide](https://www.statueofliberty.org/wp-content/uploads/2026/04/Arrival-Records-Collection-Tips-Tricks-1.pdf)
for the carousel and list-number procedure. [N190 @2026-11-22] The Genealogy Gems tour
from the available excerpt demonstrates how to follow the line number. [N181 @2026-11-22]

In MyHeritage's New England and North Carolina passenger and crew collections,
check both halves when the viewer joins a two-page manifest. If the second half
is absent, locate the continuation by ship, list and line before marking the
entry read. [N149 @2026-11-21] [N150 @2026-11-21] [N151 @2026-11-21]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A New York passenger index query sends the passenger's name and any entered birth or voyage details to MyHeritage. Apply the privacy gate in `SKILL.md` first.

For 1890–1891 New York arrivals recorded with Austrian, Polish or Galician
citizenship, use the MyHeritage Austria, Poland and Galicia index from JewishGen.
Save the indexed name, ship, arrival date, roll and line reference. Use M237
rolls 543–580 to retrieve the manifest. If the line points to someone else,
check the vessel's other numbered lists. Read any age, occupation, marital status
and destination on the manifest, and keep the indexed citizenship separate
from birthplace. [N125 @2026-11-20] [N126 @2026-11-20] [N127 @2026-11-20]

For 1906–1942 ship arrivals, search MyHeritage's New York Passenger List Book Indexes
and use the indexed name, birth year, arrival year and ship to locate the row.
When the viewer shows a joined two-page manifest, inspect both halves of the
same image. Match line numbers before transcribing the continuation. [N128 @2026-11-20] [N131 @2026-11-20]

Date the manifest before treating a missing contact as an omission. On the
1907 two-page form, look for the nearest relative or friend in the country
the passenger came from and the separate U.S. relative-or-friend field.
Use the actual headings to determine which questions were asked. [N128] [N133] [N92]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A contact-name passenger search sends the relative's or friend's name and any entered voyage details to MyHeritage. Apply the privacy gate in `SKILL.md` first.

If the passenger's name search misses, query MyHeritage collection 10512 by
the name of a relative or friend the passenger may have named at either end
of the voyage.
The New York index includes names from both contact columns.
[N62 @2026-12-12] [N339 @2026-12-12] Open the passenger row and confirm
which field names the contact before assigning either person a voyage.

When passengers share a name and route, compare a parent named in the
relative-or-friend field with the independently documented parent, as in
Elder’s comparison from the available excerpt. [N259] [N260] On the February
1917–March 1924 alien-passenger form, check column 12 for that contact in the
country the passenger came from. Read the intended destination in column 13,
the person the passenger planned to join in column 19, and any answers about
return plans, length of stay and intent to become a U.S. citizen in column 20.
Record these as plans for the voyage. Date arrival from the matched manifest
heading and use later records to establish actual residence or citizenship. [N261]

Use the manifest's stated length of stay to set an initial window for the
next voyage. Compare the immigrant's dated city-directory entries with later
passenger or crew lists. Record each documented residence and voyage separately
in the journey table. Leave the departure date open if the directory is the
last evidence. [N261] [N375]

When a manifest names a relative the immigrant planned to join, compare the
relative's employer and occupation around the arrival with the immigrant's
later entries in dated city directories. [N363] Use a shared employer as a
lead to the firm's records even if the jobs differ, following the comparison
from the available excerpt. [N362] Require separate evidence before attributing
the hire to the relative.

For a Swedish immigrant in Worcester, Massachusetts, use Oscar G. Norseen's
study to compare the immigrant's home locality and trade with the settlement
patterns he describes. For a lead to a steel town in Värmland, check American
Steel and Wire Company as a possible employer and Quinsigamond as a possible
residence. Verify both in dated records naming the immigrant. [N375] [N377]

Read the question about earlier U.S. visits by heading. On the 1907
two-page form it is on the continuation. Copy the reported when and where into
a separate journey row and search that earlier arrival window. [N132] [N133]

Before recording a New York arrival as a move, test whether it was a family
visit. [N196] On the March 1924–June 1948 alien-passenger form, copy the reported
purpose and intended length of stay from the continuation. Keep the stated
intent separate from evidence of settlement. [N197]

On a citizen list with an `Address in United States` column, copy the address
with its literal heading. [N284] Keep both a destination and a residence open
when the column gives only a U.S. address. Use a dated local
record to establish residence. When other passengers give the same street
address, compare their names with independently documented relatives to
test the passenger's identity. Lee's example from the available excerpt
uses the shared address to find candidate relatives. [N280] [N281]

When a companion is missing from one list for a 1920s New York arrival,
match the ship and arrival date on the U.S. citizen and alien passenger lists.
[N298] Compare the U.S. street addresses recorded on the two lists and save
each field's heading. Use a shared address to flag a possible companion and
keep the relationship open. [N297]

If the birth record is missing, use the date and place on the citizen list
as a later statement about the birth. Follow Lee's advice from the available excerpt. [N280]
Record any passport number as a locator. [N282]
If the application is available, check its birth statement and any supporting
papers before attributing the manifest's birth details to it. [N285]

If an early manifest gives only a country or region of origin, leave the
birth town open. For a known later crossing, check a manifest with a
birthplace field and copy any town as written. Follow Lee's advice
from the available excerpt. [N280] The T715 guide identifies birthplace
as a field on later New York immigration manifests. [N283]

Copy any brackets grouping passengers and preserve the adjacent relationship
labels with their row numbers. For each family member still missing, search for
a separate arrival and compare the order, companions and named contacts across
journeys. Check a stated relationship against household and vital records,
including a witness or informant role that links the same people. [N132]

When a marriage bond leads to a bondsman’s wife who shares the bride’s
maiden surname, compare both women’s names and ages on candidate New
Orleans customs lists. If one sailing lists both women and an older woman
of the same surname, test the older woman as a possible mother. Where the
list gives no relationships, record the shared sailing and leave kinship open.
[N256] [N257] [N258]

When a child's age on a historical manifest falls below 12 and earlier birth
evidence places the child at 12 or older on the sailing date, check the
carrier's fare table for that route, date and class. [N381] Compare any
surviving ticket or passage contract with the manifest. [N382] Consider a
discount as a possible explanation if only the reported age qualified,
following the speakers' suggestion from the available excerpt. [N378] Keep
both ages and leave the reason for the discrepancy open.

When the form records who paid the passage and how much cash the passenger
carried, extract those fields separately and read them with the traveling party.
Use them to identify leads about who helped fund the trip. Leave the passenger's
means and motives open. If an earlier-arriving spouse lived elsewhere, compare
the intended destination with the spouse's dated residence before drawing
conclusions about where the traveler settled. [N85] [N86] [N88]

When a passage-payment answer gives only a relationship, record it as a lead
and leave the payer unnamed. Garber's discussion from the available excerpt
points to the separate ticket-ledger search. [N342] Keep the payer and the
person the passenger planned to join as separate roles until a record
connects them. [N226]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Philadelphia passage-order index query sends the passenger's or possible purchaser's name to JewishGen. Apply the privacy gate in `SKILL.md` first.

For a Philadelphia ticket-agent lead, search the passenger in JewishGen's
Blitzstein, Lipshutz and Rosenbaum passage-order indexes. Try the purchaser's
name in the Rosenbaum index if known. [N345 @2026-12-12] [N346 @2026-12-12]
Follow Garber's ledger lead from the available excerpt [N342 @2026-12-12].
Take the bank and any volume, page or order number to Temple University
Libraries' *Steamship Ticket Purchase Ledgers* (HIAS Pennsylvania, SCRC 94,
series 1). Read the names and itinerary in the matching entry and keep the
purchase date separate from the voyage. For Lipshutz & Wurzel and People's
Bank ledgers from October 1906 to May 1923, keep an offline recovery lead
when the volume is absent online. [N344 @2026-12-12] [N346 @2026-12-12]

When early twentieth-century records disagree about an Eastern European
emigrant's details, allow for the person who bought the ticket to have supplied
the shipping company with the manifest particulars. Keep the informant open
unless a record identifies them. [N343]

Use the list identifier and line number on a surviving landing tag to find
the passenger's manifest row for that sailing. For a family tag, check which
passenger the cited line names before linking the other travelers. The 1893
act allowed a tag to be issued to the head of a family. [N226] Garber's account
from the available excerpt describes its use at inspection. [N342]

If a manifest labels a passenger `Hebrew` in the historical race-or-people
column, retain the label verbatim as the clerk's recorded classification for
Jewish origin. Keep nationality, birthplace and language in their own fields. Marks
points to the label in her advice from the available excerpt. [N91] [N97]

A clerk may have filled a column such as nationality or residence once and drawn a ditto line
down the page. When a filter on an attribute you know is correct returns nothing, rerun the
search without it. Read a dittoed value as the page's default, not as that passenger's own
statement. A New York page carried “Sweden” down from the first entry, hiding a German family from a German-nationality search [N22]. Also do not assume a
family appears together on one list. Follow annotations that point to another page and line. In
later periods, search the same voyage's U.S.-citizen list for a naturalized relative who may
have gone back to bring them over [N23].
When separate citizen lists existed depends on the period and port, and neither source shows how
widespread these practices were.

When possible companions may be on other pages, inventory the available passenger rows
for one defined sailing. Record its date/ship and page extent; retain each row's page and
image locator, literal name and place-field heading/value. Mark missing pages or rows rather
than calling an incomplete extract the whole sailing. Sort complete rows together by the
recorded place field and name, preserving the original text and checking any split names.
Compare candidates with a source-linked census or tax neighborhood from a stated later
date, then inspect the passenger images and keep proposed cross-record identities separate.
This can expose a possible companion several pages away. Sharing a sailing or neighborhood
does not establish kinship or identity, and finding no overlap does not disprove the voyage.
The [passenger-inventory demonstration](https://www.youtube.com/watch?v=xm7HHLneP-E)
supplies this method; no particular export control or complete index is assumed.[31]

When party markings are absent, prioritize fellow passengers who share both the
recorded town and the intended destination. Carry both literal fields and each
row locator into the companion comparison. [N156]

### 7. Turn a detention mark into an outcome search

**Trigger:** the row contains detention or special-inquiry markings, a
crossing-out, or an unexplained alteration.

1. Preserve the original and amended readings. Identify the mark using a
   manifest-annotation guide rather than guessing from its appearance.
2. Inspect appended detention and special-inquiry pages for that sailing.
   Match the manifest list/line reference as well as the name.
3. Record the release, exclusion or other outcome actually documented, and
   search the resulting destination/contact when useful.[10,11]

**Output:** an arrival-to-outcome chain or an explicitly missing outcome.
**Check:** detention alone does not say that the passenger was deported;
crossing-out alone does not settle whether the person traveled. Do not count
meals as days without understanding the form's accounting.
[JewishGen left-margin guide](https://jewishgen.org/infofiles/manifests/left/)

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A San Francisco detainee index query sends the traveler's name and any entered arrival year or ship to MyHeritage. Apply the privacy gate in `SKILL.md` first.

For a possible San Francisco special inquiry in 1910–1941, search the MyHeritage San Francisco special-inquiry index.
Use the name, arrival year and ship to match the detention register image to
the traveler. The San Francisco registers of persons held for inquiry
(February 1910–May 1941, NAID 4468084) are a separate route when the vessel's
images lack the appended sheets. Check the recorded disposition before assigning
an admission or exclusion outcome. [N128 @2026-11-20] [N129 @2026-11-20] [N130 @2026-11-20]

For a San Francisco inquiry, browse FamilySearch’s *Immigration Office Special
Inquiry Records* (collection 2299374, M1388) by date and ship if the name index
misses or the vessel images omit the inquiry. [N173 @2026-11-22] For a Japanese, Filipino
or Hawaiian inquiry in 1928–1942, also check the separate registers for those
held for inquiry (NAID 4497860). These are inquiry registers, so keep a
separate passenger-arrival search open. [N169 @2026-11-22] [N172 @2026-11-22]

For a Philadelphia special-inquiry lead from 1893–1909, open the digitized
*Decisions of the Board of Special Inquiry* for District 4, Philadelphia,
in the National Archives Catalog by NAID 567441 (RG 85, microfilm M1500).
[N191 @2026-12-06]

A Winter 2015 National Archives account describes the Philadelphia volumes in
hearing-date order and reports a volunteer-made index at the National Archives
at Philadelphia. Start browsing near the manifest’s arrival date and match the
ship and arrival date in the hearing report. [N192]

For a sea arrival governed by section 8 of the 1891 Immigration Act, read
the vessel's report of alien immigrants as a report made before landing.
Inspectors could examine passengers aboard or temporarily take them ashore
for examination. Establish the inspection site, any individual medical
finding and the admission decision from entries that document each one.
[N356] [N359]

Read a left-margin `X` as a detention lead and `S.I.` as a special-inquiry lead.
Browse the sailing's appended sheets, starting at the end of its image sequence,
and copy the stated cause, disposition and discharge date. Expand `LPC` as
“likely to become a public charge.” Use dated detention and discharge entries
to establish the interval and keep meal counts as a cross-check. A count alone
does not fix the number of days. [N95] [N96] [N99] Marks's advice
from the available excerpt is to follow the margin marks to the detention
pages and check the meal columns. [N91]

For a historical passenger listed as 16 or 17 who appears to have traveled
without a parent, calculate age at arrival from earlier birth evidence.
Compare the traveling party and the named U.S. contact with documented
parents. Section 3 of the 1917 Immigration Act set a separate admission
rule for children under 16 traveling without a parent or without plans to
join one. It allowed discretionary admission for otherwise eligible children
deemed unlikely to become a public charge. [N383] If the provision governed
the entry and the birth evidence places the passenger under 16, check any
matching special inquiry for the age considered, the stated ground and the
disposition. [N384] Consider whether the admission rule accounts for the
higher manifest age, following the speakers' suggestion from the available excerpt.
[N378] Preserve both ages and leave intent open.

Treat polygamy and anarchism entries on forms used under the 1907 Immigration
Act as answers to admission screening questions. Use the separate inquiry or
disposition record to establish whether officials refused admission. [N104]
Marks's explanation from the available excerpt points to the screening purpose. [N91]

When an Ellis Island record points to an exclusion or appeal, follow the action
date to a separate case file. For an action before 1 April 1944, check the INS
Subject and Policy Files (NAID 559947), especially if the case was appealed.
For actions on or after that date, start with the A-File route in workflow 11.
If a later appeal still points to the Subject and Policy Files, check both
series. Keep the manifest and any inquiry sheet as their own sources. A routine
arrival or an unappealed exclusion may have no surviving case packet.
[N159 @2026-11-21] [N160 @2026-11-21]

**Privacy gate:** <!-- privacy-gate: request --> A special-inquiry index request sends the immigrant's name and any supplied birth, arrival or case details to the USCIS Genealogy Program. Apply the privacy gate in `SKILL.md` first.

For a supported pre-April 1944 special-inquiry lead without a file number,
request a USCIS Genealogy Program name-index search for the Subject and Policy
Files. Carry the returned number into the archival recovery queue.
[N130 @2026-11-21]

### 8. Separate the voyage from later verification on the same image

**Trigger:** marginal dates or numbers appear decades after the sailing, or
an annotation is being treated as another arrival.

1. Copy the mark, its column and any date exactly, keeping uncertainty visible.
2. Consult the guide for that position. Inspection marks and later
   naturalization-verification marks serve different purposes.
3. Add the later administrative event to a separate timeline row. For an
   occupation-column verification, interpret the district using the key for
   the annotation's date: districts were renumbered. Use that geographic lead
   to choose courts. The verification application number cannot locate
   naturalization records; it is not a court petition or citizenship-certificate
   number. Follow other references only after identifying their record type.

**Output:** an annotation ledger and targeted court/file leads. **Check:**
never replace the manifest's voyage date with a later verification date, or
turn a verification reference into proof that citizenship was granted.
[JewishGen verification-annotation guide](https://jewishgen.org/InfoFiles/Manifests/occ/)

### 9. Follow naturalization across courts and record forms

**Trigger:** a census suggests citizenship or first papers, but the familiar
naturalization database has no result.

1. Build a residence-by-year court table covering relevant municipal,
   county, state and federal jurisdictions. Federal standardization in 1906
   did not end local-court naturalizations.
2. Search declarations and petitions independently; they can be in different
   courts. Follow an index reference to the volume/page or petition itself.[4]
3. Search court minutes and related local holdings when a dedicated
   naturalization series is absent. Look for declarations, admission/oath
   entries and attachments, not only a certificate.[12]
4. Follow the located proceeding through available continuances to its final
   admission, dismissal or other order; retain the order's locator and date.
   Report that proceeding's outcome separately from filing or hearing notices.
   A dismissed petition still has a useful packet; leave later or other
   proceedings unresolved. The [final-order example](https://familylocket.com/back-to-the-basics-with-naturalization-records-part-3/)
   motivates this check without adopting its inconsistent dates or ultimate status narrative.

Based on the available excerpt, when a declaration of intention and a naturalization entry give few identifying details, test whether the two filings concern the same person and whether either filing identifies the person you seek. Keep each link tentative until its own evidence supports it. This guidance is based on the available excerpt. [S2]

Fill gaps between census years in the court table with dated residences from
city directories and newspaper notices. Match each address to the courts that
served it in the filing period. For an early- or mid-twentieth-century filing
from 27 September 1906 onward with no more specific court lead, start with the
federal courts and continue through eligible state and local courts after a
miss. [N267] [N118]

If residence or property evidence supplies a federal homestead-entry lead, add its
[separate land-entry file](land-index-book-series-recovery.md#5-carry-a-us-federal-patent-lead-into-its-separate-entry-file)
to the recovery queue. The [NARA records interview](https://www.youtube.com/watch?v=T9iEw4Zhb7M)
identifies such packets as a possible location of naturalization papers. Preserve any
paper's actual title, date and supplied court/reference with its locator inside the land
file; follow a supplied court lead to the corresponding proceeding. A paper found in a
land packet does not mean the court file has been inspected. This retrieval lead supplies
no universal eligibility rule, citizenship conclusion or expected packet size.[29]

**Output:** a court packet, or a court-by-court recovery queue. **Check:** first
papers are not completed naturalization. NARA generally holds declarations
and petitions rather than the citizenship certificate.
[NARA naturalization guide](https://www.archives.gov/research/immigration/naturalization)

Before reporting a declaration or petition as lost, or blaming a court not yet searched, check
whether the paper was required at all. Read the act cited on any petition you find, and check
the exemptions in force for the dates. A declarant's widow and minor children might need only
the oath. An honorably discharged soldier might petition without a declaration. Some states gave
voting or land rights on a declaration alone, so a petition may never have been filed. Extend
the search window through the person's whole life, since naturalization could come decades after
arrival. The [naturalization introduction](https://www.youtube.com/watch?v=2K4FYUhoNbc) and
[Tanner's lecture](https://www.youtube.com/watch?v=8d_4x7YTNQA) motivate this check but do not
give each act's exact terms. Verify the law that applied.

For an admission under the 1790 act, look for the court’s recorded
application and oath or affirmation after two years of U.S. residence,
including at least one year in the state where the court sat. The act did
not require separate first papers. [N311] [N314] For a case under the 1795
act, test five years of U.S. residence and a declaration at least three
years before admission. Check the act’s exception for aliens already
resident when it passed before treating a declaration as missing.
[N315] [N316]

If a naturalization record from before 27 September 1906 gives only one
surname, keep a possible earlier surname open. Federal naturalization rules
did not yet require documentation of a name change. [N301] [N302] For a
change made during naturalization under section 6 of the 1906 act, look for
the court's decree and compare the surname on the certificate. [N303] [N119]

Read the printed instruction beside the signature before comparing a
naturalization autograph with signatures on other records. If the form
calls for an unabbreviated signature, allow for the form to explain the
added letters. [N324] The example from the available excerpt also flags
the printed instruction. [N323]

In a naturalization file, check adjacent images for a certificate of arrival. Use its port,
date, ship and arrival name to retrieve the manifest image, then compare the petitioner's own
statements with that row. A certificate points to a manifest entry; it does not automatically
identify the petitioner. Matching file numbers link papers to each other, but a petitioner who
is absent from the cited manifest and gives a different arrival year may have used someone
else's arrival. The [Lil Dicky tree example](https://www.youtube.com/watch?v=SKDoU7MJkds) and
[Mayhem on a Manifest](https://www.youtube.com/watch?v=ZgyxRZdHgcw) motivate this; neither shows
how common borrowed certificates were.

For a claimed naturalization, compare the person's 1900–1940 census status entries across
years before accepting a same-name court hint elsewhere. Use changes from alien to first
papers to naturalized to rank the court-search window and residences. Keep each census answer
as an informant's report: an inconsistent answer does not by itself exclude a court record.
[N72], [N73]

For a foreign-born person on the 1892 New York State census, carry the
reported citizen or alien answer into the court-search table. [N274]
Follow Childs's advice from the available excerpt and use a citizen entry to
prioritize a search for earlier naturalization evidence. [N273] Check the
actual basis of citizenship before assigning a filing to the person.

If a census says naturalized and a later newspaper covers the 1918 German
enemy-alien registration, check whether it names the person as presenting for
registration. Use a named appearance as a dated lead to noncitizenship and
use workflow 11 to locate the registration entry. Keep the census answer,
the registration evidence and each court disposition separate. [N267] [N269]

When a newspaper lists a pending naturalization petition, copy the court and
scheduled hearing date or term. Start with the petition volumes for that court
and search back from the hearing window for the filing. If the only locator is
an index card's denial date, use it as an upper bound and establish the actual
filing date from the petition. [N267] [N79]

When a naturalized voter’s court is unknown, read the historical voter
registration for the documented jurisdiction. Read the naturalization date
and court where supplied, and use them to locate the proceeding. [N174]
In California, check the Great Register and use the underlying registration
affidavit when a later printed index omits naturalization particulars. Treat
the voter registration as a lead to the court record. [N175]

For a foreign-born man aged 21 or older in 1870, read column 19 of the
population schedule as a reported citizenship clue and seek the underlying
proof. If the person later applied for a U.S. passport, extract any court and
naturalization date from the application and search that proceeding. Record
the census and passport statements with their own dates and sources.
[N115] [N116] [N117]

When an index says “first papers,” retrieve the declaration of intention
and check its birth and arrival fields. For “second papers,” retrieve the
petition for naturalization. [N115] [N118] Some finding aids also call the
petition “final papers.” Confirm the document heading and use the court's
order to establish the outcome. [N267] [N268] On a petition with family fields,
copy the reported spouse and children with any birth dates, and the date and
place of marriage when supplied. Use the forms' actual fields and keep the
reported relationships provisional. [N119] [N132]

On a petition using the 1906 form, record each child's birthplace and the
residence reported at filing in separate fields. Use each child's own entry
to place them in the family timeline. [N267] [N79]

For a petition under the 1906 act that cites an earlier declaration, copy
the declaration's filing date and court. Check the whole packet for the
declaration, including when it was filed in another court. If it is absent,
use those locators in the declaring court's series. Date the U.S. address on
the declaration to that filing and enter it separately from the address on
the petition. [N267] [N79]

Copy the occupation reported on a historical petition and date it to the
filing. Compare it with other dated occupation records when distinguishing
same-name candidates. Record any citizenship reported for a spouse as its own
statement, with the date it describes when supplied. [N232] [N233]

When an arrival search stalls, use the voyage or arrival year stated in
the petition to rerun the manifest search, even if the packet has no certificate
of arrival. Check the stated port and ship against the voyage itself before
replacing any established journey date. [N132] [N118]

When the granted court packet lacks the certificate, check family papers
for the original. Copy the name, certificate date and any issuing court or
number. Before 27 September 1906, courts did not keep backup copies of these
certificates; check the court's admission order if the family copy is missing.
For a grant from 27 September 1906 through 31 March 1956, follow the C-File
route for the federal duplicate. [N115] [N119]

For an Ohio federal-court lead, use the NARA Chicago inventory to identify the
district and city, then check dates separately for the petition index,
declarations and petitions. Keep plausible Ohio local courts in the court
table on both sides of the 1906 change. Treat the listed spans as ranges that
can contain gaps. [N123 @2026-11-20] [N124 @2026-11-20] [N118 @2026-11-20]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Chicago Division petition query sends the petitioner's name and any entered birth, filing or other identifying details to FamilySearch. Apply the privacy gate in `SKILL.md` first.

For a Chicago Division petition lead in the Northern District of Illinois,
search [FamilySearch collection 2212212](https://www.familysearch.org/en/search/collection/2212212),
linked to NAID 593882. [N299 @2026-12-12] Confirm the filing by court and
petition number. Copy any naturalization certificate number as a separate
locator. [N297 @2026-12-12] After an online miss, check the court's petition
books in the National Archives at Chicago finding aid. [N300 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Georgia federal naturalization query sends the applicant's name and any entered birth or filing details to FamilySearch. Apply the privacy gate in `SKILL.md` first.

For a Georgia federal filing, search [FamilySearch collection 5000217](https://www.familysearch.org/en/search/collection/5000217),
*Georgia, Naturalization Records, 1790–1940*, associated with M1547.
Open the filing image when available and record its court and document type
so a declaration stays distinct from a grant. [N277 @2026-12-11] The
Hellenic Genealogy Geek lead comes from the available excerpt.
[N276 @2026-12-11] If the search misses, check the specific federal court's
series at the National Archives at Atlanta in Morrow, Georgia, and keep
eligible state and local courts in the search. [N278 @2026-12-11] [N279 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Northern California naturalization query sends the applicant’s name and any entered birth or naturalization details to MyHeritage. Apply the privacy gate in `SKILL.md` first.

For a Northern California federal court lead in 1852–1989, search MyHeritage’s
[US Naturalization Records, Northern California](https://www.myheritage.com/research/collection-10695/us-naturalization-records-northern-california)
(collection 10695, NARA M1744). [N201 @2026-12-11] [N202 @2026-12-11]
The cards cover specified federal district and circuit courts. Use the court
and any petition number from the card to locate the underlying court record.
Keep plausible county and other local courts in the recovery queue after a miss.
[N203 @2026-12-11]

Use the series search from the available excerpt of Just Genealogy's catalog
demonstration. [N161 @2026-11-21] Search the NARA Catalog for
`petitions for naturalization` plus the court or place. Open the series description for the
court, dates and holdings location, then check the partner list and the
applicable name index. A series description can exist without a linked petition
image. [N162 @2026-11-21] [N144 @2026-11-21]

In the FamilySearch Catalog, use Keywords for the record type, court, city
and state, such as `district court St. Joseph Missouri naturalization`.
Choose the entry by its named court and the dates of the individual volume.
[N267 @2026-12-11] [N237 @2026-12-11]

For the U.S. District Court at St. Joseph, use FamilySearch Catalog 3328317
from the National Archives partner list. Match the needed record to the
series and volume dates. The National Archives at Kansas City lists petitions
(NAID 784032) and declarations (784034), both 1907–1976, and lists certificate
stubs and court orders separately. [N267 @2026-12-11] [N144 @2026-12-11] [N271 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Western District index query sends the petitioner's name to Ancestry. Apply the privacy gate in `SKILL.md` first.

For a possible filing in Missouri, Kansas or Oklahoma, search the Western District
Naturalization Index through the Ancestry link for NAID 572253 in the National
Archives partner list using the petitioner's name. Read the court and locality
on the card and follow that court's own records. [N267 @2026-12-11] [N144 @2026-12-11]

Read both sides of a Western District index card. If “Denial” replaces a
printed “Naturalization” label, record the denial as the index's description
and copy any reason from the reverse. Expand `Non. Pros.` as *non prosequitur*,
a disposition for failure to pursue the case. Check the court order before
assigning a specific reason. Read `U.S. D.C.` in the court field as U.S.
District Court and carry its city and state into the volume search.
[N267] [N270] [N271]

If the index card gives a composite reference, preserve it in full. Compare
its components with the labeled petition number in the court volume's own
index. Confirm the match by applicant, court and filing window before using
the volume's page locator to read the full packet. [N267] [N272]

For U.S. District Court petitions from the Southern District of New York,
start with M1972 (1897–1944). Use the roll list with the volume and page or
petition number from your locator. Check the separate M1676 petition index
for its own 1824–1941 range. M1879 covers Eastern District petitions.
[N163 @2026-11-21] [N164 @2026-11-21]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Westchester collection query sends the applicant’s name and any entered naturalization year, place or gender to MyHeritage. Apply the privacy gate in `SKILL.md` first.

For a Westchester County, New York, lead in 1827–1970, search MyHeritage’s
[*New York, Westchester County Naturalizations*](https://www.myheritage.com/research/collection/new-york-westchester-county-naturalizations/colid-20848).
Use the indexed name and year to locate the filing. Read the underlying
document type before using the year to date citizenship. The collection
includes declarations and petitions as well as admission records.
[N204 @2026-12-11] [N207 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A county index query sends the applicant’s entered name or record year to the Westchester County Archives. Apply the privacy gate in `SKILL.md` first.

If the Westchester collection misses, search the county archives’
[Naturalization Records Index](https://recordcenter.westchestergov.com/NaturalizationsSearch.aspx)
by first name, last name or record year. Keep the two index searches separate
in the coverage table. [N208 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Queens or Bronx naturalization query sends the applicant's name and any entered origin, arrival or filing details to the NY Naturalizations portal. Apply the privacy gate in `SKILL.md` first.

For the Queens and Bronx lead from the available excerpt, search the NY Naturalizations portal. [N138 @2026-11-20]
Use the filing county and number to match the documents. The clerk ranges are
1795–1952 for Queens and 1914–1952 for the Bronx. Check the available
declaration, petition or arrival certificate for birthplace and port. A
declaration-only Bronx filing can be absent from the online search. Keep the
clerk's declaration series in the recovery queue for that case.
[N139 @2026-11-20] [N140 @2026-11-20] [N141 @2026-11-20] [N142 @2026-11-20]

For the Waterbury court lead from the available excerpt, use the NARA partner
list to locate the separate FamilySearch volumes for the District Court at
Waterbury, New Haven County. [N143 @2026-11-20]
Check Adults (NAID 4522153), Minors (4522170) and “Under 18” (6920294),
each 1885–1906, and “Second Papers” (6920472), 1885–1903. Match the actual
volume title before recording which series a search tested. [N144 @2026-11-20]

A missing earlier declaration can be legitimate under the minor-alien exception used in
1824–1906. Check the actual proceeding and applicable law: the 1824 act concerned applicants
aged at least 21 who had lived in the United States for the three years before turning 21 and
five years in total, within its historical eligibility restrictions. Do not apply it to every
person who arrived under 21, or equate it with derivative citizenship through a parent.
[N74], [N75]

Copy what each naturalization witness actually attested, including the period of acquaintance
or residence. Under the 1906 act the qualifying witnesses were U.S. citizens and testified about
residence and character; use a foreign-born witness's own citizenship history as another search
lead. A witness signature does not prove lawful qualification, kinship, or acquaintance in the
old country. Use the residence requirement of the act actually applied to look for earlier U.S.
residence, allowing for the act's exceptions. [N76], [N77], [N78], [N79]

Compare the petitioner's claimed start of continuous U.S. residence with the
period each witness says they knew the petitioner to reside there. Record
each statement under its own speaker. If a witness only attests to a shorter
period within the petitioner's claimed residence, keep the earlier period
open for other evidence. [N267] [N79]

For ordinary naturalization under the Revised Statutes, compare the reported
arrival with the petition date and test the five-year U.S. residence requirement
against dated residence evidence. If the interval looks too short, check for an
earlier arrival, a date taken from a different stage of the case, or an applicable
exception. [N225] [N229]

When the 1906 act's ordinary five-year residence requirement applies, start
the petition search around five years after the estimated start of qualifying
U.S. residence. Search earlier years too if the first documented address may
be later than the start of residence or an exception may apply. [N267] [N79]

When a historical naturalization filing implies uninterrupted U.S. presence
since arrival, check the Finnish candidate's parish book for dated communion
attendance within that interval. Compare the parishioner's birth details and
other identifiers with the applicant's. A parish listing alone leaves attendance
open. [N265] A supported match places the applicant abroad on the attendance
dates and contradicts uninterrupted U.S. presence. Put the dates in the journey
table and use them to test for a departure and return. [N264]

Assess any absence under the residence law in force for the case. The act of
26 June 1848 repealed the 1813 clause that forbade any absence from the United
States in the five years before admission to citizenship. [N266]

The 1906 declaration and petition forms supplied birth fields; the act qualified the petition's
date and place of birth with "if possible". Extract the birth particulars actually recorded,
earlier names and arrival details, then compare them with the origin records. A blank field is
not proof the record is from before 1906. These are the applicant's statements, not an automatic
identity bridge across the Atlantic.
[N80], [N79]

Read the 1906 Declaration of Intention for the physical-description fields,
including distinctive marks. Transcribe the stated place of departure and last
foreign residence separately. [N225] [N230]

For declarations filed or naturalization certificates issued under the
change effective 1 July 1929, check the person's copy and the federal duplicate
for a portrait. Use the document to attribute the portrait and link the person
through the record's identifiers. [N225] [N231]

For an exact hometown, start with the relevant passenger manifest when it has
town-level fields. If the manifest stops at a country, check the declaration
and petition for the named place of birth. Pre-1906 courts used their own
forms and only some give a precise birthplace. If the court papers stop at a
country or an allegiance, look for the town in vital records. [N92] [N100]
The sequence follows Rich Venezia's advice from the available excerpt. [N87]

If the immigrant's own records stop at a country, pick a named travel companion,
census neighbor or marriage or baptism witness with a documented tie to the
immigrant. Trace the associate's locality in their own historical records and
test that locality for the immigrant. Require a record that places the immigrant
there before assigning the locality to them. [N225]

After a court search, leave open the possibility that the person never began
naturalization. Becoming a U.S. citizen was voluntary. Record the court and
date coverage of the search and keep citizenship unresolved unless other
evidence establishes it. [N100] Non-filing is a possibility in Venezia's advice
from the available excerpt. [N87]

#### Pennsylvania provincial, state and federal courts

For an entry under the 1740 Plantation Act, test at least seven years of
residence in the British American colonies and check for any single absence
longer than two months in that period. Look for the prescribed oaths and
declaration, or the applicable affirmation, in the court record. Check the
provincial secretary’s register if the court entry is missing. The two-shilling
charge applied at each registry. [N311] [N312] [N313]

Copy the sacrament date and the court sitting date separately when a
Pennsylvania provincial entry records both. Under the original act the
certificate documented communion within the three months before the court
oaths and declaration. Check the applicable exemption before treating a
missing certificate as a gap. The original act exempted qualifying Quakers
and Jewish applicants. [N311] [N312] [N313]

For a Philadelphia filing lead in 1789–1880 with the court unknown, use
Filby's printed *Philadelphia Naturalization Records* at the American Ancestors
Research Library (CS68 .P47 1982). [N354 @2026-12-12] [N355 @2026-12-12]
Use the indexed court and date to locate the underlying declaration or oath.
For an Eastern District entry, match the date and document type to the
Pennsylvania State Archives' court guide. [N319 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Pennsylvania naturalization query sends the applicant’s name and any entered birth, arrival or filing details to Ancestry. Apply the privacy gate in `SKILL.md` first.

For a 1740–1773 Pennsylvania provincial filing, search [Ancestry collection 4259](https://www.ancestry.com/search/collections/4259?redirectFor=db.aspx).
Use the indexed date and place to locate the entry in *Pennsylvania Archives*,
Second Series, volume 2. Read the court heading and save the printed page.
For the archival list, browse RG-021-10, roll 599, by sitting date.
[N311 @2026-12-12] [N313 @2026-12-12] [N318 @2026-12-12] [N322 @2026-12-12]

For a Pennsylvania Supreme Court Eastern District filing, use the Ancestry
link under *Naturalization Papers* in the [Pennsylvania State Archives court guide](https://www.pa.gov/agencies/phmc/pa-state-archives/research-online/research-guides/naturalization-records).
That row links to collection 2393 for papers from 1794–1819 and 1821–1868.
Check the guide’s separate declaration dockets and paper index for a miss
in the linked series. [N311 @2026-12-12] [N319 @2026-12-12]

For a Pennsylvania federal filing, search [Ancestry collection 2717](https://www.ancestry.fr/search/collections/2717),
*Pennsylvania, U.S., Federal Naturalization Records, 1795–1945*. Check the
specific court and filing type in the [National Archives at Philadelphia series table](https://www.archives.gov/philadelphia/digitized-genealogical-records)
before treating a collection miss as a court-series search.
[N311 @2026-12-12] [N320 @2026-12-12] [N321 @2026-12-12]

#### Utah Territory and Utah County

For a Utah Territory filing before the Poland Act of 23 June 1874, start
with the county probate minutes and read the civil business for naturalization
entries. Keep the territorial district court in the search for that period
too. For filings after the change, start with the territorial district court.
[N12] [N234] [N235] [N236]

Identify the district that served the county in the filing year. Read the
records for other counties then served by that district, including the county
where the court sat. Recheck the district for each filing date across a
boundary change. [N12] [N235] [N241]

In the FamilySearch Catalog, use the Utah county as the Place and open
*Naturalization and citizenship*. Use the individual volume listings to
choose a date range and check image access. [N12 @2026-12-11] [N237 @2026-12-11] [N238 @2026-12-11]

For Utah County, open catalog 2334095 for declarations of intention.
Its declaration volumes span 1859–1929, extending past the title's end year.
For admission minutes, check the dedicated 1873–1880 *Minute Book of
Naturalization* in *Utah, Utah County Records*, collection 2257542.
[N12 @2026-12-11] [N238 @2026-12-11] [N239 @2026-12-11]

Browse Utah County's general district court minutes (1852–1966) for
naturalizations entered among other court business, including years outside
the dedicated minute book. Use film 482920 to find the series in the
FamilySearch Catalog and choose the volume by court and filing year.
[N12 @2026-12-11] [N236 @2026-12-11] [N237 @2026-12-11]

Browse the Utah County *Naturalization Index* for Utah, Juab, Millard and
Emery counties. Use the 1860–1940 and 1940–1989 divisions as the search
window warrants. Locate them by films 1643939 (item 2) and 1643989.
Follow the locator to the actual district court minutes, petition book or
probate minutes. [N12] [N236]

Use the separate Utah County volumes after a miss in FamilySearch's
*Utah, State Archives, Records* (2001084). That collection's published
county coverage omits Utah County. For the originals, use the Utah County
Records Center in Spanish Fork as the custody lead. The catalog identifies
the County Recorder in its digitization note.
[N12 @2026-12-11] [N238 @2026-12-11] [N239 @2026-12-11] [N240 @2026-12-11]

Read back to the term heading above a Utah County admission. Record the
court, presiding judge and opening date of the term. Date the individual
admission from its own entry or sitting heading. If only the term is dated,
record the term and leave the admission day unresolved. [N12]

If other records point to plural marriage and a territorial Utah applicant
has no recorded grant, look for the application and any denial. Some judges
considered plural marriage in deciding admission. Record the ground the
court gives. If a brief minute records admission without describing an
objection, leave the court's consideration of plural marriage unresolved.
[N12] [N243] [N244]

For a later Utah filing, use the Utah State Archives' *Naturalization and
Citizenship* guide to check custody by court and year. Keep the issuing court
in the search and use workflow 11 to check the federal duplicate-file route.
For the Fourth
District Court in Utah County from about 1939, check the National Archives at
Denver as a lead and establish the series and dates before closing that search.
[N12 @2026-12-11] [N241 @2026-12-11] [N242 @2026-12-11]

#### Read a modern USCIS naturalization packet

In a completed Form N-400 already in hand, read the reported legal and earlier
names, birth date and country, and date permanent residence began. Compare the
A-number with the card if available. Preserve the literal numbers and account
for leading zeros on the application before flagging a mismatch.
[N209] [N213] [N214]

Use the completed N-400’s own question labels to find any answers about participation in a military or police unit and about crimes or offenses. Attribute each answer to the applicant. Use separate records to establish service or a court disposition. [N209]

For an N-400 filed on the basis of marriage to a U.S. citizen, check the
attachments for the marriage certificate, its certified English translation
where applicable, and records ending any prior marriages of either spouse.
Check this packet even if the couple supplied the papers at the permanent
residence stage. [N209] [N213] [N214]

With both filed exhibit sets in hand, compare the marriage certificate translation and any divorce papers document by document. Record each confirmed match with a locator in each packet. Leave a match open if either copy is unavailable. [N209]

Use the N-400 employment, school and travel tables to extend the residence
and journey timelines. For the 20 January 2025 edition, check the filing
basis before interpreting the window: the general provision asks for five
years, and the ordinary spouse provision asks for three. Match the reported
trips to dated stamps in a passport already in hand. A foreign entry stamp
dates entry there. Find a separate stamp or record for the U.S. return before
confirming its date. [N209] [N213] [N214]

Use the N-400 receipt notice (Form I-797) to date receipt and the interview
notice to date the scheduled interview. Record the card extension separately.
The 24-month extension in the December 2022 policy runs from the expiration
date printed on the card. Use the actual interview record to establish when
the interview took place. [N209] [N215] [N216]

When a case filed before 12 December 2025 has a receipt but no biometrics
appointment in the packet, look for a separate reuse notice before inferring
a missed appointment. For N-400 cases filed on or after that date, look for
the new photo collection under the revised USCIS policy.
[N209] [N215] [N217]

If the interview records civics testing and omits the English test, check
the age and years of U.S. residence as a lawful permanent resident at filing.
The 50/20 and 55/15 English exceptions pair an age of at least 50 or 55 with
at least 20 or 15 qualifying years respectively. Civics testing still applies
under those exceptions. [N209] [N214] [N218]

Follow an interview recommendation or scheduled oath to evidence that the
ceremony took place. Use the Certificate of Naturalization to establish
completion. If the original permanent resident card is missing from the
person’s papers, allow for its surrender at ceremony check-in. [N209] [N215]

### 10. Replace a missing woman's or child's petition with a status timeline

**Trigger:** a woman or child is described as a citizen, yet no individual
naturalization petition is found.

1. Tabulate birth, arrival, marriages, spouses' or parents' citizenship events,
   residence and the child's age at each relevant event.
2. Check the historical rule applicable to those dates and circumstances.
   Use [NARA's women's naturalization history](https://www.archives.gov/publications/prologue/1998/summer/women-and-naturalization-1.html)
   for marriage-related changes. The [State Department FAM link](https://fam.state.gov/FAM/08FAM/08FAM030109.html)
   is a lead for historical derivative-citizenship charts for a child whose status may follow a
   parent's naturalization: the source fetch failed with a certificate error on 3 November 2026,
   so the page's title and contents were not confirmed (sources, item 46). Obtain a readable
   authoritative rule before using it to infer citizenship. Select the
   period and check its conditions before predicting a record category; do not
   apply the modern rule across all periods.
3. Search the spouse's/parents' court papers, derivative citizenship
   documentation, or a woman's repatriation oath and related file where the
   timeline warrants it. Citizenship might have arisen without the person's
   own petition, and later documentation was not always obtained.[2]

**Output:** a status hypothesis linked to specific record searches. **Check:**
absence of a personal petition does not establish noncitizenship; the
supporting family events and historical rule must be checked separately.

When a naturalization paper names a former sovereign or an "alien parent," copy
that clause literally with the named person, the paper's date and its locator.
Keep it as the applicant's nationality statement and a separate parent/origin
lead, including an unfamiliar name form. Compare the parent's dated records
before choosing an origin jurisdiction. Do not replace the stated allegiance
with the present-day country of the petitioner's birthplace, or infer inherited
citizenship from a parent’s birthplace. One reported petition named a Danish sovereign and called the applicant’s father his “alien parent” [N35]. The article gives no precise locator for the original court paper.

Check how the citizenship rules in force on the marriage date applied to each spouse [N45]. A 1910 marriage appears on a Minnesota-born woman’s later oath application, helping explain the alien designation in her census entry [N25]. Search her own name. After 1922, check adjacent filings in the same series for a separate petition by the spouse or another relative, then verify each filing’s own date and identity [N25].

For a foreign-born child in the United States with no individual petition,
test INA section 320 for qualifying events on or after 27 February 2001.
Compare the parent’s citizenship date with the child’s birth date and
evidence of lawful permanent residence and U.S. residence in that parent’s
legal and physical custody. Check when all conditions first overlapped before
age 18. A parent’s ceremony supplies one date in that timeline. [N209] [N220]

When a U.S. oath contains renunciation language, check the other country’s
citizenship rules on the date of U.S. naturalization before recording a loss.
For Norway, use the rule applicable to the documented acquisition date.
Norway has allowed its citizens to acquire another citizenship without losing
Norwegian citizenship on that ground since 1 January 2020. [N209] [N219]

### 11. Route federal records by type and actual custody

**Trigger:** a court packet is incomplete, an A-number appears, or the
research has stalled at a generic USCIS request.

**Privacy gate:** <!-- privacy-gate: request --> An A-File request to the USCIS
Genealogy Program, or by FOIA for a higher-numbered file (step 2), sends the
identifiers of a person who may be living; answer the privacy gate in `SKILL.md`
first.

1. Name the desired object: naturalization C-File, Alien File (A-File), or
   Alien Registration form (AR-2). These are different objects. NARA's overview
   places C-File naturalizations from 27 September 1906 through 31 March 1956;
   subsequent naturalization records were filed in A-Files.
2. For an A-File, inspect NARA's catalog entry and Contact(s). Save the name,
   NAID and A-number. NARA receives A-Files 100 years after the person's birth
   year. Transfer eligibility by age does not prove transfer. In August 2025
   the National Archives at Kansas City held more than 1.5 million A-Files,
   from across the United States. The National Archives at San Francisco (San
   Bruno) held more than 300,000, from the San Francisco, Honolulu, Reno and
   Guam offices. Check both. The Catalog lists the name of everyone in NARA's
   A-File holdings, so search it by name.[47] A file not yet transferred stays
   with USCIS. Its Genealogy Program accepts only A-Files numbered below 8
   million; a higher number needs a FOIA request.[56]
3. **Privacy gate:** <!-- privacy-gate: request --> An AR-2 or C-File request
   sends the identifiers of a registrant or naturalized person, who may be
   living, to NARA or USCIS; answer the privacy gate in `SKILL.md` first.
   For AR-2, check the Flexoline Index's current coverage, then follow NARA's
   AR-2 instructions. USCIS does not process AR-2 requests received on or after
   17 May 2024; the forms are now requested from NARA.[36,57] An indexed number
   can lack a corresponding form image; the form may have moved into an A-File.
4. For C-Files, use the USCIS Genealogy Program: a known valid certificate/file number allows a [Genealogy Records Request (G-1041A)](https://www.uscis.gov/sites/default/files/document/forms/g-1041ainstr.pdf); without that number, an Index Search Request (G-1041) may be needed first.
   Under the fee rule in force since 1 April 2024, each request costs $30 online
   or $80 on paper (fee schedule G-1055, read 2026-11-07).[58,59] When USCIS
   already holds a record in digital form, it sends the electronic copy with the
   index search result at no extra fee. A record kept only on paper or microfilm
   still needs a G-1041A.[59] USCIS says most C-Files exist only on microfilm,
   so expect that second step for a C-File.[60]
   For other records outside the located NARA holdings, consult current USCIS instructions for the identified record type and available identifiers.

**Privacy gate:** <!-- privacy-gate: request --> A G-1566 filing sends the subject's identifiers and any required death or consent documentation to USCIS. Apply the privacy gate in `SKILL.md` first.

Request the USCIS Certificate of Non-Existence on Form G-1566 when a
heritage citizenship case calls for a formal no-record response. The
advice from the available excerpt points to this response [N325 @2026-12-12].
The certificate covers the requested record type in the USCIS search.
For naturalizations before 27 September 1906, search the relevant court
records. A National Archives negative search letter covers the specified
federal court indexes searched. [N326 @2026-12-12] [N327 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> An A-File Catalog query sends the subject's name or aliases to NARA. Apply the privacy gate in `SKILL.md` first.

Search the A-File series in the National Archives Catalog with the full name
in double quotation marks, following Amit's advice from the available excerpt.
[N328 @2026-12-12] If the exact phrase misses, try the surname alone and
supported name variants. [N335 @2026-12-12] [N336 @2026-12-12]

For same-name A-File entries, compare the reported country of birth, entry
port and date, and any naturalization court, place and date. Use the
A-number to check whether multiple hits describe one file. Verify the
naturalization date's meaning in the underlying proceeding. [N337]
Amit's comparison from the available excerpt shows the identifying details
a catalog record can supply. [N328]

**Privacy gate:** <!-- privacy-gate: request --> An A-File copy request sends the subject's name, aliases, identifiers and any supplied birth or entry details to the NARA office named in the catalog. Apply the privacy gate in `SKILL.md` first.

Request a copy of the matched A-File from the office listed in Contact(s)
by email, letter or fax. Include the complete name, any known aliases, the
NAID and A-number. Add birth or entry details only as needed to confirm the
match. [N335 @2026-12-12] The request example from the available excerpt
suggests supplying identifiers and corroborating details. [N328 @2026-12-12]

Use the C-number to plan the records request in step 4. For regular C-Files
from C-6500000 through the end of the series, start with the paper file.
[N246 @2026-12-11] Below C-6500000, check for paper if the file was unavailable
when INS filmed the series. [N246 @2026-12-11]

For a C-File below C-6500000 reopened after filming, use the microfilm or its
scan for the earlier contents. [N246 @2026-12-11] Follow Russell's lead
from the available excerpt and check for later additions in the paper portion.
[N245 @2026-12-11] Check the USCIS index reply's file references even if the
reply includes a scan. Request any paper portion identified in the index
reply through step 4. [N247 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: request --> A Registry File request sends the immigrant's name, birth details, R-number and any required proof of death to USCIS. Apply the privacy gate in `SKILL.md` first.

When USCIS holds the standalone Registry File, use the index hit as a
locator for the paper file. [N248 @2026-12-11] Enter the returned R-number on
Form G-1041A to request the copy. [N249 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Flexoline index query sends the registrant’s name and any entered birth, arrival or registration details to MyHeritage. Apply the privacy gate in `SKILL.md` first.

For an alien registration lead, search MyHeritage’s *United States, Flexoline
Alien Registrations 1940–1954* (collection 20924). [N193 @2026-12-11] [N194 @2026-12-11]

For a Flexoline hit, record the A-number and country of birth where supplied.
Read Format A for the birth year and coded registration place. Read Formats B
and C for the full birth date and date and port of entry where supplied. Keep
the registration place separate from the port of entry. Use the indexed entry
date and port as leads to the arrival record. [N195]

Alongside an A-file lead, search supported spouses, former spouses, siblings or travel
companions as separate file candidates in the catalogues or collections actually available.
Retain each candidate's own name, identifiers and Contact(s), and compare its identifying
details before using the file. A related person's file is a possible source about the
target, not the target's file or proof of the relationship. The
[related-file search account](https://lostrussianfamily.wordpress.com/2026/09/26/nara-quietly-expands-two-databases-of-its-most-valuable-immigration-collections-to-2-5-million-files/)
supplies this extension; the existing type and custody checks still apply.[30]

Do not read a miss in FamilySearch's *United States, Index to Alien Case Files, 1940-2003* as
evidence that no A-File exists. FamilySearch describes it as an index to the A-Files at the
National Archives at Kansas City and warns that files from the Guam, Honolulu, Reno and San
Francisco districts, held at San Bruno, may not be included.[N66 @2026-11-12] A 2025 post on
NARA's own A-File databases calls the FamilySearch index incomplete and not up to
date.[N67 @2026-11-12] Run the Catalog name search in step 2 whatever this index returns.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> An alien case-file index query sends the immigrant’s name and any entered birth, arrival or parents’ details to MyHeritage. Apply the privacy gate in `SKILL.md` first.

For an A-File lead, search MyHeritage’s [*United States, Alien Immigration Case Files*](https://www.myheritage.com/research/collection/united-states-alien-immigration-case-files/colid-20706).
Use the indexed parents’ names, birth date and country, and entry date and
port where supplied to distinguish candidates. Use an indexed naturalization
date as a lead to the completion record. Follow step 2 for the underlying
file. The series began in 1944 and can contain earlier records, so keep an
earlier arrival in the search. [N204 @2026-12-11] [N205 @2026-12-11] [N206 @2026-12-11]

To follow a lead cited to *United States, Alien Case Files* (20124), use that
title’s Search link in the MyHeritage [Citizenship, Passport and Naturalization catalog](https://www.myheritage.com/research/records-catalog/citizenship-passport-naturalization/catid-4020).
Log 20124 separately from 20706 in the coverage table. Compare any A-number
with the National Archives Catalog entry in step 2 before counting two index
hits as separate files. [N221 @2026-12-11] [N222 @2026-12-11]

In immigration papers already in hand, check Form I-751 and its exhibits for
shared residence and joint financial records after a marriage-based grant of
conditional residence. Look for a joint lease or mortgage and joint bank
records where supplied. Treat these as dated evidence of the household.
[N209] [N210]

For a ten-year permanent resident card, record the expiration as a date on
the card and look for a later Form I-90 renewal in the papers. To date the
start of permanent residence, use the record of that grant instead of the
renewal. [N209] [N211] [N212]

**Output:** a request-ready locator packet and named custodian. **Check:** an
A-number alone proves neither A-File custody nor AR-2 image availability. A
catalog miss leaves custody unresolved.
[NARA naturalization](https://www.archives.gov/research/immigration/naturalization),
[A-Files](https://www.archives.gov/research/immigration/aliens),
[AR-2](https://www.archives.gov/research/immigration/alien-registration-ar-2)

**Privacy gate:** <!-- privacy-gate: request --> A USCIS index search, a visa-file request or an
alien-registration request names an immigrant who may be living, and the files can name family
members; answer the privacy gate in `SKILL.md` before sending any of them.

Use the 1924 change discussed in the advice from the available excerpt
[N325] [N328]. For an arrival before 1 July 1924, leave the 1924 Act's
immigrant Visa File out of the recovery queue. An earlier passport visa
can still be a lead. [N330]

If a stateless traveler reportedly had no passport, check the traveler's
admission category and keep the visa search open, following the advice
from the available excerpt. [N325] Under Executive Order 4476, effective
1 August 1926, check for an immigrant visa for a covered immigrant
admission and for consular-visaed identity papers for a stateless
nonimmigrant. [N331]

For an intended journey under the Immigration Act of 1924, distinguish
a visa issued abroad, inspection at the U.S. port and the admission decision.
If the visa survives, check the inspection endorsement for the arrival date,
port and means of transport. Use these details to find the manifest
and any separate disposition. Visa issuance alone leaves entry unresolved.
If a quota might explain a missing journey, check the applicable category and
year before attributing the gap to the law. [N179] [N180]

Keep the visa number printed on the manifest separate from the INS Visa File number. INS assigned its own number and indexed by name, birth date and birthplace [N105]. If the file number is unknown and USCIS holds the series, request a USCIS index search for the arrival first to get the file number, then make a separate records request.

Check the current custodian and whether the visa papers were placed in a later A-File or C-File [N106 @2026-11-19].

When a visa application raised a public-charge concern, check the visa
packet for a financial sponsorship affidavit. Follow Amit's advice
from the available excerpt [N328]. Record the sponsor and any stated relationship
if the affidavit survives. [N332] Use the Visa File route for immigrant
visas filed from 1 July 1924 through 31 March 1944. The INS filed new
immigrant visas in A-Files from 1 April 1944. [N106]

**Privacy gate:** <!-- privacy-gate: request --> Submitting proof of death with G-1041A sends the deceased subject's document and any personal details it contains about living relatives to USCIS. Apply the privacy gate in `SKILL.md` first.

For a deceased person's Visa File or eligible A-File held by USCIS, use
Form G-1041A online or on paper. [N338 @2026-12-12] Attach a copy of proof
of death when required. Under 8 CFR 103.40(f), USCIS presumes death when
the date of birth is more than 100 years before the request.
[N333 @2026-12-12] [N334 @2026-12-12] Amit's advice from the available excerpt
flags the need to prepare the evidence before filing. [N328 @2026-12-12]

For the entry itself, look for supporting vital records, certificates, addresses and photographs. One forum search using a manifest visa-number lead ended without a result [N28]. Record where the search stopped; it does not establish that a file never existed.

For an H-1B lead, look for the visa in passports already in hand. [N198 @2026-12-11] [N199 @2026-12-11]
State Department records of visa issuance or refusal are confidential. [N200 @2026-12-11]
The historical USCIS Visa Files cover immigrant visas from 1 July 1924 through
31 March 1944. [N106 @2026-12-11] Record any employer petition approval and the
visa issuance as separate events. Date the U.S. arrival from a matching
port-of-entry admission stamp or the Form I-94 for that entry. [N199 @2026-12-11]

Alien registration was not only the 1940 AR-2. For WWI enemy-alien registrations and state-run
registrations, ask both the state archives and the NARA regional facility with jurisdiction over
that state. Log which level and which series were checked. Many of these series are browse-only
or missing from the major search engines. The speaker's examples include Minnesota 1918 and
North Carolina 1927–1940, and a German registrant's papers can name family in Germany. The
[Lisa Lisson interview](https://www.youtube.com/watch?v=4d43ZFUIzbs) and
[Miles Meyer](https://www.youtube.com/watch?v=tBweLebo7TA) motivate this; verify each series'
existence, eligibility and survival.

For a WWI enemy-alien registration lead, establish the person's residence during the applicable
registration period, then use NARA's survival guide to choose the actual series.
No master list of registrations, permits or arrests survives. The surviving material is
incomplete and also exists outside NARA. Registration was administered by U.S. Marshals;
the guide identifies only selected district courts with registration records, so a generic
court search is not a substitute for its series list. [N83 @2026-11-16] [N84 @2026-11-16]

Keep an internment inquiry separate from registration. The DOJ *Alien Enemy Index, 1917–1919*
(NAID 602456) gives a related file number; a `9` points to *Class 9 (European War Matters)
Litigation Case Files and Enclosures* (NAID 599528). Follow that reference and record the actual
arrest-to-release or deportation material returned, without inferring an outcome from the index.
For Swiss diplomatic assistance, also search the State Department's *Name Index, 1910–1973*
(NAID 581008) and retain any correspondence file reference. A registration does not establish
internment, and a name-index hit does not guarantee the underlying file survives.
[N83 @2026-11-16] [N84 @2026-11-16]

### 12. Repair an image failure with an archival locator

**Trigger:** an index points to a wrong image, a page is missing, or the
expected entry cannot be reached in the viewer.

1. Save the failed link and the index's ship/date, list/line, roll/frame or
   court volume/page reference. Distinguish printed page numbers from viewer
   image numbers.
2. Browse from the ship/date or nearby valid frames; try another provider of
   the same series. For court volumes, inspect page-number continuity and
   the volume's internal index.[12]
3. **Privacy gate:** <!-- privacy-gate: request --> A targeted request names the
   researched person, who may be living; answer the privacy gate in `SKILL.md`
   first. If the digitized sequence skips the referenced page, prepare a targeted
   request to the holding archive with the volume, page, person and date;
   include the observed image gap.

**Output:** a recovered image or a reproducible gap report. **Check:** stop
repeating name queries once the failure is demonstrably in the image link or
digitization. A missing online page does not establish that the archival entry
is missing.
[Morse image and browse FAQ](https://stevemorse.org/ellis2/faq.htm)

For New York arrivals, browse the NARA microfilm by roll when the index fails
or a name was never indexed. M237 covers 1820–1897 (675 rolls) and T715 covers
1897–1957 (8,892 rolls); the two series meet in June 1897.[52] Find the roll
for the ship and arrival date and read it image by image. Single reels are also
on the Internet Archive, one item per reel with the reel's date span in the
description (item IDs such as `passengerlistsoo0148unix` for M237 and
`passengercrewlis4247unit` for T715).[53]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A FamilySearch New York passenger query sends the traveler's name and any entered birth or voyage details to FamilySearch. Apply the privacy gate in `SKILL.md` first.

If a New York manifest image is missing at one provider, use the FamilySearch
image route Junkers points to. [N339 @2026-12-12] Try 1849782 for M237 arrivals
in 1820–1891 [N54 @2026-12-12], 1368704 for the 1892–1897 rolls of M237 and
the early T715 rolls [N340 @2026-12-12], or 1923888 for 1925–1957 T715
arrivals. [N341 @2026-12-12] Use each collection's described roll coverage
and match the ship and arrival date when opening the image.

## Prompt-craft

“Recover the historical U.S. records for this person. Start with the failed
query and known locators. Choose the relevant workflow, list ordered actions,
and produce the journey table, coverage row and recovery queue. Preserve
original names, event dates, list/line and volume/page references. Explain
exactly which image or court entry supports each recovered statement. Keep
unreadable text, untested searches, absent online images and unresolved custody
distinct. Do not infer citizenship, kinship or port from a search result label.”

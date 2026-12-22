---
id: "us-census-practical-workflows"
title: "Practical U.S. census workflows"
summary: "Find and read U.S. census households: missing entries, district browsing, the 1890 gap, special schedules and changed surnames."
kind: "records"
scope: {"platforms": [], "tasks": ["a missing census household, an address without a name hit, sheet 71, tick-mark counts, substitute censuses, sample lines, marriage/children fields, competing child rosters, mortality reporting windows, or formerly enslaved families under different surnames."]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "US-CENSUS-PRACTICAL-WORKFLOWS-01", "text": "Preserve the original census locator and keep literal observations separate from calculations and proposed identities."}]
handoff: ["evidence-proof-judgment", "land-index-book-series-recovery", "us-military-pension-file-recovery"]
checked: "2026-10-20"
checked_basis: "checked 2026-10-20"
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["export", "publish", "third-party-tool", "request"], "contact": []}
router: {"section": "United States", "group": "People, vital and church records", "order": 2530}
---

# Practical U.S. census workflows

Use these procedures to recover households, browse a bounded district, extract year-specific
fields, or produce a comparison artifact. Preserve the original census locator and keep
literal observations separate from calculations and proposed identities.

Keep a wider research plan, query log and report alongside these census working records.
Use [Ancestry search recovery](ancestry-record-search-recovery.md)
or [MyHeritage record search](myheritage-historical-record-search.md)
for provider-specific search controls. This recipe supplies the census working records.
Route identity, kinship and negative-evidence rulings to
[evidence and proof judgment](evidence-proof-judgment.md).

## Contents

- Preserve the output schema
- Choose a recipe
- 1\. Recover a missing household by changing the search anchor
- 2\. Turn an address into an enumeration-district search
- 3\. Recover a 1950 household from the revisit sheets
- 4\. Use pre-1850 age bins as constraints on candidate households
- 5\. Bridge the 1890 gap with a coverage table and dated timeline
- 6\. Extract the informant, supplementary answers and enumerator notes
- 7\. Turn census marriage and child fields into targeted searches
- 8\. Use mortality schedules with the correct death window
- 9\. Track a formerly enslaved family through changing surnames
- 10\. Follow a farm lead into an agricultural schedule
- 11\. Locate manufacturing, business and other nonpopulation schedules

## Preserve the output schema

Each procedure below produces the corresponding table. These column orders are this
recipe's proposed packaging of the source methods; the sources do not prescribe these exact
schemas. Keep a literal value alongside any interpretation. An unavailable value stays
unknown rather than becoming zero, false, or a guessed name.

Every `source_locator` or entry locator carries:
`census_year, schedule_type, state, county_as_recorded, locality_as_recorded,
enumeration_district_if_present, printed_sheet_or_page, line_numbers,
viewer_image_number, record_url_or_repository_locator, accessed_at`.
Keep fields unavailable on that schedule explicitly unknown. A viewer counter and a
printed sheet/page number are separate fields.

A schedule page, especially an early one, can carry more than one set of page numbers, such as a stamped number and a handwritten one [S99], [S101]. Write in `printed_sheet_or_page` which set you used and how it appears, as in `p. 792 (stamped at top right)` [S101]; Evidence Explained advises a parenthetical word or two for the same reason [S100]. Record the other sets too, each with its form and position on the page.

If the page numbers are ambiguous, record the film roll or digital film group, the viewer image number, and the page's position within that image, such as `top page`. Give the household line on that page, and label a line you counted yourself as such. Keep any visible page numbers in their own field. [S345] [S346]

Before 1880 there is no enumeration district number to record. Early censuses were taken by the marshal's subdivision, and the term changed to enumeration district only with the 1880 census [S90]. For 1790 to 1870, leave `enumeration_district_if_present` unknown, and reject a citation template, including an AI-drafted one, that asks for an ED [S89]. Record the district, town or city named in the page heading as `locality_as_recorded`, even when the heading gives a district number [S91]. From 1850, the dwelling and family numbers, which run in the order of visitation, identify the household on the page [S91]. For Recipe 2 before 1880, look for a description of the subdivision instead: NARA's T1224 reproduces descriptions of subdivisions from 1830 on [S90].

| Procedure | Fixed column order |
| --- | --- |
| 1: query log | `search_id, census_year, collection, member_anchor, query_text, filters, searched_at, result_status, candidate_locator, image_reading, identity_conflicts, next_action` |
| 2: location and browse log | `location_id, target_year, observed_address_or_property, observation_date, location_source_locator, historical_jurisdiction, target_year_ed, map_or_description_locator, boundary_reason, browse_image_range, browse_sheet_range, gaps, outcome` |
| 3: revisit link | `district, original_locator, original_line, reference_literal, revisit_locator, revisit_line, link_evidence, result_status` |
| 4: literal counts | `candidate_id, census_year, census_reference_date, source_locator, column_label, lower_age, upper_age, upper_bound_inclusive, recorded_count, classification_literal, overlap_note` |
| 4: proposed assignments | `candidate_id, census_year, proposed_person_id, compatible_column, birth_interval, independent_person_evidence, assignment_status, conflict, next_record` |
| 5: coverage | `record_type, jurisdiction, actual_years, repository_locator, access_status, search_performed, searched_at, result, remaining_gap` |
| 5: timeline | `person_or_household, observation_date, locality_as_recorded, event_or_residence_literal, source_locator, jurisdiction_change_note, unresolved_link` |
| 6: supplement or note | `person_as_recorded, source_locator, person_line, question_heading, field_status, answer_literal, supplement_line_or_note_reference, interpretation, unresolved_subject` |
| 7: event lead | `person_as_recorded, census_year, source_locator, field_heading, reported_value, calculation, derived_search_window, proposed_event, conflict, corroborating_locator, next_search` |
| 8: mortality entry | `person_as_recorded, source_locator, death_month_literal, stated_reporting_window, inferred_death_year, inference_basis, household_reference_literal, population_locator, identity_comparison, conflict` |
| 9: identity chain | `candidate_link_id, earlier_person_literal, earlier_locator, later_person_literal, later_locator, surname_observations, household_comparison, corroborating_document_locator, enslavement_evidence_status, link_status, next_record` |
| 10: agricultural entry | `candidate_id, census_year, source_locator, operator_literal, population_candidate_locator, identity_link_basis, printed_line_and_continuation, column_heading, answer_literal, unit, land_record_question, unresolved_conflict` |
| 11: nonpopulation entry | `record_type, jurisdiction, actual_year, source_locator, subject_as_recorded, population_candidate_locator, match_basis, unresolved_conflict` |

For search and coverage outcomes distinguish `not_searched`, `searched_no_candidate`,
`candidate_found`, `inaccessible`, `incomplete`, and `illegible`.
For extracted answers distinguish `answered`, `explicit_no`, `blank`, `not_asked`, and
`unreadable`. A blank is not an explicit negative.

Before expanding an abbreviation, interpreting a blank or category, or turning a field into a
search target, read that census year's enumerator instructions and apply the definitions then
in force ([Genealogy Gems](https://www.youtube.com/watch?v=0XVhB44U7aA),
[Lisa Lisson](https://www.youtube.com/watch?v=ZlTq5IxHCuM)). In the 1950 instructions as read by
[Family History Fanatics](https://www.youtube.com/watch?v=GNX7J94oEIE) and
[Genealogy Gems](https://www.youtube.com/watch?v=TEwTGVS88Oo), an out-of-state hospital birth is
entered under the family's state, common-law unions as married, and anyone 14 or under as never
married. A relationship entry of 'partner' is paraphrased as unrelated people sharing a
dwelling, not its modern sense ([Blandón Traiman](https://www.youtube.com/watch?v=dkkYqyBWIXc),
[earlier version](https://www.youtube.com/watch?v=HC5z95y_5ic)). Read a changed race or a health
term the same way and record it literally ([FHF 2020](https://www.youtube.com/watch?v=b6jSyhjEwuk),
[Crow](https://www.youtube.com/watch?v=D5weC7CmDlo)). Instructions show intended procedure, not
what an enumerator did. Keep the literal entry beside the interpretation, and do not reuse one
year's definitions for another.

When a written occupation is hard to read, look for a code added to the entry. In Morse, Weintraub and Kehs's One-Step guide, choose the occupation table for 1930, 1940 or 1950. Use the separate 1920 occupation guide for a code in the right margin or in column 29, which is headed for the farm schedule number. Keep the written occupation and the code separately, and use the decoded occupation as a reading aid. [S13 @2026-12-12] [S457 @2026-12-12] [S458 @2026-12-12]

If the year's instructions leave a mark unexplained, compare marked and unmarked lines on several pages by the same enumerator. Check which literal answers consistently accompany the mark. Extend the comparison through that enumerator's section if the first pages give mixed results [S389] [S390]. For an anomalous early tally, follow the comparison from the available excerpt [S399]. Check the column alignment before transferring any tick to a different category. The 1820 return used forms with different column layouts [S402]. Keep the mark in its recorded column and log any proposed reading separately.

In column 6, Color, of the 1850 and 1860 free-population schedules, preserve `M` as written and read it as the historical classification `mulatto` [S315] [S91] [S316]. The 1860 instructions paired that classification with the historical phrase “mixed blood” [S316] [S506]. Leave ancestry proportions unresolved. Check the column heading and census year before expanding the mark. On the 1870 population schedule, column 6 uses `M` for the same classification [S496] [S455]. Column 5 uses `M` for male [S455]. Keep a blank in the 1870 Color column unresolved [S405]. On the 1880 population form, column 4 specifies `Mu` for that classification and column 5 uses `M` for male [S317].

In column 5, Color or Race, of the 1900 general population schedule, preserve `W` or `B` as written and read them as the recorded classifications White and Black, respectively [S108] [S506]. Use the printed heading to locate the field on a cropped image. Apply the 1900 code list, which omits `Mu` [S108].

When later census entries record members of a family branch as White, check the race or color entries for earlier documented generations before carrying that classification backward [S315]. Compare each proposed sibling's color entry in the parents' household with that sibling's entry in a later household [S506]. Keep the identity and sibling links open when the color entries alone disagree across years or branches [S506] [S234]. Tie each classification to its own person and return. Leave the reason for any difference and the person's self-identification unresolved [S234].

Expand a place abbreviation by the usage of the record's own date, not by today's postal code. The Post Office's 1831 list abbreviated Indiana as `Ia.` and had no entry for Iowa; its 1874 list used `Ind.` and `Iowa` [S113]. Read an 1850 `Ia.` for a person living in Indiana as Indiana unless other records point to Iowa [S112], [S114]. The same tip reports `Ca.` for both Canada and California in some census records [S112]. Test the reading against the household's residence and the other members' birthplaces before you search that state's records.

For an early census, look for enumeration and column rules in the act authorizing that year's count. Start with sections 1 and 5 of the 1790 act for the categories and usual-abode rule, and sections 3 and 5 of the 1830 act for the returns and usual-abode rule. [S213] [S222]

Record each census's official reference date as `census_reference_date`, separate from the visit date written on the sheet. The Census Bureau gives these national dates: the first Monday in August for 1790 to 1820 (2 August 1790, 4 August 1800, 6 August 1810, 7 August 1820), 1 June for 1830 to 1880 and for 1900, 15 April for 1910, 1 January for 1920 and 1 April from 1930 [S96]. Where a jurisdiction had its own date, record that date instead: Alaska's 1930 census was taken as of 1 October 1929 [S155]. For 1890 it gives 2 June, but the 1890 instructions list everyone whose usual home was in the district on 1 June 1890 [S96], [S127]; record 1 June and note the conflict when an age or a birth near that date matters. The person who answered may have described the household on the day of the visit instead, or mixed up the two dates [S95].

When a dated birth, death, marriage or move appears to conflict with a federal census entry, compare the event date with the reference date and the actual visit date. If the event falls between them, work out what the roster, marital status or residence would show on each date [S286]. Use that year's instructions for the field to determine which answer was expected [S287]. Log which date fits the recorded answer and keep that fit as a possible explanation for the discrepancy [S288]. If the visit date is unknown, leave the timing test unresolved.

For a whole-year age in column 4 of the 1850 free-population schedule, base the birth interval on the last birthday before 1 June 1850 [S91]. Record the visit date from the heading separately [S91] [S332]. If a known birthday falls on or after 1 June and by the visit, test the reported age against both dates.

For a whole-year age, subtract the reported age from the census year to get `Y`. The 1860 and 1880 population schedules use the last birthday before 1 June [S316] [S317]. If the age is accurate, the inclusive birth interval runs from 1 June of `Y - 1` through 31 May of `Y`, as in Russell's calculation [S469]. For 1870, the instructions give age at last birthday [S405], and the National Archives reads it as of 1 June [S207]. On that basis, use 2 June of `Y - 1` through 1 June of `Y`, inclusive. Preserve each return's reported age and flag birth intervals that do not overlap.

When reported ages give conflicting birth estimates for an earlier search, put one row per enumeration in chronological order. Record the name as written, census year, locator, residence, reported age, calculated birth interval and reported birthplace. Use the census reference date for each estimate [S207]. Use Elder's table layout from the available excerpt [S517] and her worked comparison [S518] [S337]. Carry conflicting intervals into the search unless other evidence supports narrowing them.

For an infant in column 4 of the 1850 free-population schedule, read `n/12` as `n` months and count back from 1 June 1850 for an approximate birth month and year [S91]. If dated birth evidence conflicts with that estimate, test a second estimate using the recorded visit date [S429]. Keep the literal age and label each estimate with the date used.

Before you read a blank occupation as 'did not work', check whom that year's question covered, and record a blank outside it as `not_asked`. The 1850 instructions asked an occupation only for each male over 15 [S106]; 1860 asked it of each person over 15 [S107]; 1870 entered women keeping house for their own families as `keeping house` [S131]; 1880 asked it of each person, male or female [S103], and of a child of any age who earned money regularly [S104]; 1900 covered people 10 and older who did gainful work during the census year or usually did such work but could not find any that year [S377]; 1940 and 1950 only of persons 14 and over [S109], [S110]. Price Genealogy's list of these scopes [S105] dates the inclusion of women to 1880; follow the instructions instead.

For 1880, record months unemployed during the census year and sickness on the day of the enumerator’s visit as separate answers [S103]. Nine months without work and shortness of breath on the visit day do not establish that illness caused all nine months of unemployment [S102]. A child may report both school attendance and an occupation during the census year [S103], [S104].

In the 1870 occupation column, preserve `housekeeper` for work reported as paid and `keeping house` for a woman keeping her own or her family's home without another gainful occupation. Keep the labels distinct when testing an employer or household lead. [S131]

**Date 1870 occupation and property clues before comparing a later tax entry.** On the population schedule, transcribe the profession, occupation or trade from the person’s line. Keep the values of real estate and personal estate in separate fields [S188]. If a later tax entry supplies a different work or property clue, record its assessment date and the field or tax category that supplies the clue. Link the person across the two records before comparing the dated observations. Leave the discrepancy open if the tax date, field or identity cannot be verified.

Use the enumerator's instructions to interpret race, sex and marital status on a 1950 return filled out by an enumerator. Enumerators assumed that relatives in the household had the respondent's race unless told otherwise, and asked it only for unrelated people such as lodgers and employees. A person of mixed white and nonwhite parentage was entered with the nonwhite parent's race, and a mixture of nonwhite races with the father's race, subject to the exceptions the instructions name. The sex of a person absent at the interview was taken from name and relationship. `Sep` covered a legal separation or a parting through marital discord; couples apart for work or military service were entered as married; and a person whose only marriage had been annulled was entered `Nev` [S110]. So `Nev` does not rule out an annulled marriage. Price Genealogy's summary [S111] narrows 'separated' to legal separation and applies the father's-race rule to all mixed parentage; follow the instructions.

Before calculating a birth-year range, check the age unit. An entry such as 10/12 represents ten months. If a years-only formula rejects it, keep the literal age, unit, person and locator and leave the calculation unresolved [S71].

When testing a proposed photograph date for a child on a 1940 schedule with the 1 April
reference date, calculate the age from a documented birth date at 12:01 a.m. on 1 April 1940.
Compare completed years with column 11 for a child aged one or older. For a younger child,
use the schedule’s completed-months table. Keep the reported age, the birth record and the
calculation separately cited. Compare the documented birth date with independent evidence for
the proposed photograph date even when the census age agrees. Keep the identification provisional
until other evidence supports it. [S109] [S552]

## Choose a recipe

| Problem | Recipe | Deliverable |
| --- | --- | --- |
| A household disappears from name searches | 1. Change the search anchor | Query log and candidate households |
| You know a location but cannot find the family | 2. Address to enumeration district | Map-backed district list and browse log |
| A 1950 entry says nobody was home | 3. Follow the revisit reference | Linked original and revisit entries |
| Most household members are unnamed | 4. Reconstruct age-bin constraints | Household matrix with explicit hypotheses |
| The 1890 gap interrupts the family, or a state census could fill another gap | 5. Build a substitute-record timeline | Coverage table and dated residence timeline |
| An index omits extra census information | 6. Read supplements and notes | Person-linked supplementary extraction |
| You need missing children or a marriage period | 7. Extract family-event leads | Event hypotheses and targeted record searches |
| Someone may have died before enumeration | 8. Search mortality schedules | Death-window and household correlation |
| A formerly enslaved family changes surnames | 9. Track the family group | Candidate identity chain across censuses |
| A population entry or other evidence suggests a farm | 10. Follow agricultural schedules | Linked entry, literal quantities and land-record question |
| A business or an institutional lead needs a separate return | 11. Locate nonpopulation schedules | Coverage and candidate entry |

## 1. Recover a missing household by changing the search anchor

**Use when:** Searching the expected surname or head of household produces no plausible result.

**Inputs:** A household roster from another record; first and middle names; approximate ages; birthplaces; and independently supported locations.

Check the public release date before running a name search. Named decennial population returns follow a 72-year release interval, and the Census Bureau lists April 2032 for the 1960 returns. Record a year still closed to public access as a coverage limit in the query log. [S229 @2026-11-22] [S230 @2026-11-22] [S231 @2026-11-22]

Use the 2023 guide’s FamilySearch listings, which include leads for 1790 and 1950, as a starting point for finding a federal population census collection. Check the selected year’s description for the target locality, index and image availability, and access terms. For 1890, check surviving population fragments and the veterans schedule separately using Recipe 5. [S556]

1. List every expected member. Mark which names, ages, and birthplaces are best supported. Include children: their entries may be easier to recognize than the adults' entries.
2. Search each member separately in the target census. Then remove the surname from a distinctive member's query, keeping given name, age range, birthplace, and a supported search area. [S1]
3. Try a short name fragment or wildcard where the platform permits it. Change one constraint at a time and record the actual query. An unsuccessful surname search is a failed query, not evidence that the household was absent.
4. Extend the locality using siblings’ and other relatives’ marriages, residences, or other dated evidence. Do not restrict a missing household to the location where it appeared ten years earlier. [S1]
   Check the census reference date, visit date and usual-residence rules. A person alive on the reference date could die before the visit and still belong on the sheet, while a child born after it falls outside that count [S32], [S33]. In 1950, college students living away counted where they stayed for college, while pupils away at regular schools below college level counted at home [S110]. Check the instructions for temporary visitors, institutions, people stationed elsewhere and people abroad before choosing the next schedule. The 1950 overseas returns and reservation supplements had different coverage and survival [S118]. Use a dated record to test where a missing person actually was.
5. Open candidate images. Compare the whole roster, ages, birthplaces, and local associates. Record indexed spelling and the image reading separately. Search the apparent alternative surname locally before dismissing it as a transcription error.
   At a page edge, read the preceding or following image and record its locator, even if the index omits the family connection [S38], [S39]. Check the page sequence and look for torn or illegible lines. Try a spouse’s or stepfather’s surname and check for travel at enumeration time [S40], [S193]. A family whose surname was crossed out on the 1930 sheet was indexed under the preceding household’s surname [S41]. Search that name and verify each proposed link on the images.
   If an entry is hard to read, try an available image of the same entry on another host
   and the adjustment controls actually offered there. Match the schedule, printed page
   and household or line before comparing readings; viewer image numbers can differ.
   Record the host, image locator and reading in `image_reading`. A clearer presentation
   is another copy of the same record, not independent corroboration. If no usable copy
   is available, retain the legibility gap [S69].
6. If name searches remain unproductive, use Recipe 2. A second platform can expose a different index, but two indexes of the same census entry remain one underlying record.
7. Test possible duplicate entries at home and at the person’s school, workplace or new address. Keep both locators and visit dates. A researcher identified a possible duplicate for a servant listed with an employer on 4 May 1910 and with her family on 9 May [S36]. Compare rosters and independent dated records before assigning residence or splitting a person [S34], [S35], [S37], [S192].

When Ancestry and FamilySearch agree on a 1900 reading, compare both with the same line on the schedule. The providers agreed in 2008 to merge their indexes for the 1900–1930 censuses. Check the credits or version notes for the indexes behind the two hits. Leave the independence of the readings open if their origins are unclear. [S557]

When testing an adult's link to a child on an earlier census, treat a reported state of birth as a statewide birthplace lead. Keep same-named children of a compatible age in other counties on the candidate list [S445] [S446]. Read the enumeration locality and the child's reported birthplace as separate fields [S410]. Keep candidates enumerated in another state when dated evidence points there [S447]. The podcast hosts describe replacing a childhood match that had the expected name, age and birth state [S445] [S446] [S447].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The woman's historical given names, any supported surname, and any age, birthplace or locality filters go to the census search provider.

Rerun the 1850 childhood search under the given name in the woman's marriage record, later household returns or family Bible when her child's death certificate gives a different name. Do this even if the certificate's name led to a plausible household [S461]. Compare the candidate rosters, reported ages and birthplaces [S91] [S234]. Test whether the other children in either roster can be placed in the woman's later locality. Keep both names under their own citations and require evidence before combining them into one given name. [S461]

For a missing 1870 household, prioritize a county where several adult children lived near the census date and the parents have earlier ties. Include adjoining counties in the search area and keep a return move provisional [S413] [S234]. In the surname-free pass, judge how distinctive a given name is from the hits for that year and locality. If the results are crowded, switch to another household member, including a younger child. Open results with a plausible age and a matching middle initial even when the surname differs. [S413]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The deceased child's and possible mother's given names, historical county and any historical race filter go to FamilySearch's 1870 census search.

When a surname miss leaves an 1870 household unresolved, choose a child on the known 1880 roster who could have been alive in 1870. Pair the child's distinctive given name with the possible mother's given name [S421 @2026-12-12]. Search FamilySearch's *United States, Census, 1870* by the child's given name and supported county. Put the possible mother's given name under **Other Person** and leave both surnames blank [S422 @2026-12-12] [S423 @2026-12-12]. If you narrow by **Race**, try plausible historical classifications in separate passes and repeat with that filter cleared [S421 @2026-12-12] [S422 @2026-12-12]. Check whether both names appear under the same family number on the schedule. Keep the relationship open.

**Compare the index and schedule surname on the same line.** After matching the household and the exact schedule line, compare the index with the legible surname on that line. If they agree on an unexpected spelling, use that written form as a separate variant in your local search plan. If they differ, retain both readings and mark a possible transcription mismatch. An unexpected spelling on the image can occur alongside a separate index error. Leave the comparison unresolved if the original spelling is unreadable or no corresponding index entry can be matched [S234].

If an unexpected surname is written on an 1870 schedule, compare the same household in a separately made copy if one survives. The instructions called for copies to be made from the completed sheets [S405]. Keep each reading with its own locator. Leave mishearing and copying error as possible explanations while the records leave the cause unresolved. [S413] [S234]

When a candidate for a blended household appears in a different county and some surnames have changed, check whether two uncommon given names recur together on the roster [S429]. Test the match against each traced person's age progression. Keep the candidate provisional even when both names recur.

When comparing same-named couples across returns, subtract the reported ages in the same order each time, following Elder's comparison from the available excerpt [S432]. Record who is older and by how many years. A similar gap with the same spouse older is a clue to weigh alongside each person's age progression and the rest of the roster [S207]. Keep the link provisional if the gap is the only distinguishing clue.

When a single household lists two people by the same name at different ages, keep both roster entries with their own ages and line locators [S454] [S455]. In the next census, compare the age progression for both entries before assigning a same-name hit. If the two entries are in 1870 and a match turns up in 1880, read the relationship in column 8 to see how the later candidate was listed under that head. Compare the names and ages of the other children across the two rosters [S456] [S544]. Keep the other person's whereabouts open.

When two same-named people in the 1870 census could be siblings, compare the younger-to-older order of their recorded ages with the independently documented birth order. Compare each written middle initial with the one in the later marriage record. Use Scott's comparison from the available excerpt [S512] with the names and ages on each census line [S455] [S207]. Keep the identification provisional when the recorded ages conflict with the other evidence.

When a 1940 name-and-age match turns up in an unexpected locality, check columns 18–19 on the candidate's line. If they give a county and state, compare them with dated evidence of the missing person's residence around 1 April 1935 [S109]. Use a matching prior locality to prioritize the candidate even when the 1940 household has no known relatives or associates [S526]. Keep the identity provisional while namesakes remain plausible.

After the online name indexes miss, check the target census year and county or state in library catalogues for a printed name index. Also check the USGenWeb Census Project's state listing for a transcription of that county and year. Use the search fallbacks from the available excerpt [S399 @2026-12-11] [S400 @2026-12-11] [S401 @2026-12-11]. Use each candidate's page or locality to return to the schedule. Log a county and year with no listed transcription as a coverage gap.

When two 1880 returns from different precincts list much of the same family, compare the full rosters as possible duplicate enumerations. Keep each return's locator, visit date and literal answers [H4]. If the returns differ on a child, compare the age, given name, surname and relationship side by side [H3]. Use the mother's earlier marriage and evidence of the child's birth to test the identity. A stepchild may be listed as a daughter under the stepfather's surname in one return and under a different given name and the birth surname with a blank relationship in the other [S293].

If a woman is known only by her husband's name, locate his household in the first available post-marriage census that can name her. Use her recorded name and details as leads into the next enumeration or an available birth record for a child. [S195]

If a post-marriage census candidate appears under the woman's birth surname and is recorded as single, compare her age and birthplace with the entries under her married name. Compare the work described across records even when the job titles differ, using Scott's comparison from the available excerpt [S512]. For 1910 and 1930, read occupation and industry separately [S85] [H1]. Keep both the identification and the meaning of the recorded status open while the evidence only suggests a match.

Use a documented marriage before the 1850 census as a lead to a separate household [S487, example from the available excerpt]. If dated evidence places the woman's usual residence elsewhere on 1 June 1850 [S91], give her absence by name from the proposed father's roster no weight against paternity.

If a woman is absent from the expected household, search the next census through a relative identified in the earlier roster, such as an adult child. Read that relative's whole household for her entry. Before concluding that she died in the interval, look for dated mentions of her in directories, newspaper announcements and state censuses between the two enumerations. [S195]

If a daughter is missing from her father's 1870 household, test marriage and live-in work as possible explanations [S450]. Browse rosters in the supported localities and check the occupation of each plausible candidate for domestic service [S405]. Compare her recorded age and birthplace with the earlier household. Leave marital status open if the evidence shows only that she was absent from her father's roster.

When an older adult cannot be found in one census, check the following available return in the households of documented adult children, including children enumerated separately from the parent in the last located return [S313]. Use a supported later identification to test survival and leave the missing year's whereabouts open.

After a county census search misses a household, keep each person's death date open. Check later county tax rolls and deeds for evidence that a specific person was still alive [S498] [S499] [S500]. Use the date and role shown in each record to test survival for that person. Leave the other household members' survival and the missing year's residence open.

When a land purchase predates a missing census and a voter registration follows it, enter both observations in the timeline from Recipe 5 [S544]. Keep the deed's tract location separate from any residence it states for the buyer [S547]. Record the registration date and any stated residence for the voter [S546]. Leave the rest of the household and the residence on census day unresolved.

After a parent's death, search each child separately without requiring a known relative as household head. Extend the search across state lines where there is a dated lead, and record who headed each candidate household. In one 1860 case, siblings were found in different states, including a child with no known tie to the household. [S247]

When a child's given name is unclear or appears only as an initial in 1860 or 1870, check the 1880 household of a documented child of the proposed parents, including a daughter under her married name. Compare a candidate's full name and age with the earlier entries [S358]. Read column 8 against the listed head before using a relationship entry to support the sibling link [S317]. Keep the earlier readings and the proposed parentage open.

If an infant is missing from the father's 1900 household after the mother's death, check the household of the person an existing family account identifies as having nursed the infant. If a candidate there bears the birth surname of the head's wife, keep that name as a search variant and leave who supplied it unknown [S303]. Compare the candidate's given name and age with the child's possible entry in the father's next household. Compare the father's birthplace reported on the child's 1900 line with the proposed father's documented birthplace [S304]. Record the miss in the earlier paternal roster and keep the link provisional [S303].

If that account names the caregiver by a nickname, compare her reported 1900 birth month, year and birthplace with the proposed relative's age and birthplace in 1870 [S480] [S481]. Compare the marriage window from her 1900 duration in column 10 with the 1880 roster for her and the proposed husband [S411] [S480] [S481]. Use the earlier co-entry as a check on the identification and leave the marriage date and her kinship to the child open.

If a remarriage points to a new surname for a missing mother, search the next census for her children under the previous husband's surname, following advice from the available excerpt [S262]. Check their whole household for her under the new surname. Compare the resulting candidate with the marriage record and earlier roster. [S195]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The deceased subject's historical name and any birth year or birthplace entered go to the FamilySearch Census Tree search.

When a surname change obscures an earlier entry in the Census Tree project's 1850–1940 range [S323 @2026-12-11], search FamilySearch's Census Tree for the deceased person under the name on the known return [S321 @2026-12-11] [S322 @2026-12-11]. Use a supported birth year or birthplace to narrow the results. Follow candidate links back to both census schedules. [S322 @2026-12-11]

Treat a Census Tree link as a proposed identity. The project draws on FamilySearch user attachments and hints, machine learning, the Census Linking Project and the IPUMS Multigenerational Longitudinal Panel [S324]. Compare the birth details and household rosters on the linked schedules, and resolve conflicts with independent records before accepting the match.

If a family moved in 1950 and the destination search fails, search each family member separately at other dated residences. Record a match for the person named and leave other family members' locations open. If a young child is missing from the parents' household, check the maternal grandparents' household. If the child is there, check where each missing parent lived or whether they died before the census. [S201]

If a child and one parent reportedly moved in with relatives after a separation, include those relatives in the search plan, even if they were the child’s great-grandparents. Check the reported address against evidence close to the 1950 count, then use Recipe 2 to browse the district and read the relatives’ full roster for the child and accompanying parent. Follow a separate dated residence lead for the other parent. A publisher search-result snippet from a pre-release 2022 article reports such a residence lead [S558†]. Verify the household in the actual schedule.

When testing whether a 1950 move preceded Easter [S490, example from the available excerpt], put 9 April in the timeline as the holiday date [S491]. Record the destination sheet's visit date separately from the 1 April census reference date. Paragraph 72 allowed enumeration at the destination for permanent arrivals after 1 April who had yet to be counted at the origin [S172]. If the visit was on or after Easter or its date is unknown, require separate dated evidence of residence at the destination before concluding the move preceded Easter.

For a 1920 census miss, compare the manifest's dated arrival with the 1 January 1920 census reference date [S370]. Check for a reported prior U.S. stay where the manifest asks about one, and keep earlier residence open if the voyage could be a return trip [S371]. If the evidence places the person's first U.S. arrival after the reference date, log the timing as the reason to stop the destination census search [S368, method from the available excerpt] [S369]. Browse the destination's historical city directories for the interval after arrival and before the next census, and log any dated residence you find [S369] [S372].

If a mobile worker's whereabouts fall in a gap between federal returns, keep the worker on the candidate list and use dated work or lodging evidence to narrow the locations [S470]. For the 1920 count, use evidence near 1 January to choose which boarding-house rosters to browse. Check the lodging place if it was the worker's usual residence or if the worker had no usual residence elsewhere. For a temporary stay away from a known home, check the home first [S219]. Leave the dates of any stay open until dated records bound it.

For a child missing from the expected household, check the households of aunts and uncles afresh in each census year [S226, advice from the available excerpt]. Before assigning a same-surname child to a couple as their son or daughter, test whether the adults were the child's aunt and uncle. Compare the parents named on any available death certificate with attributed family statements already preserved in other records. [S227]

Before reading an early-census miss as absence from a state, check that the state's schedules survive. The Georgia Archives says the first three census schedules for Georgia, 1790 to 1810, are missing, lists an 1800 Oglethorpe County return among its state census reports, and names tax digests as the substitute [S93 @2026-11-12]. Diana Elder's Georgia case treats Oglethorpe as the only county with an extant 1800 census [S92 @2026-11-12]. Log a lost year as a coverage gap, not as `searched_no_candidate`, and search the substitute.

Check every early state and year the same way. NARA knows of no 1790 schedules for Delaware, Georgia, Kentucky, New Jersey, Tennessee or Virginia and says they were apparently destroyed in the British attack on Washington in the War of 1812 [S121 @2026-11-14]. For 1810, FamilySearch lists losses for the District of Columbia, Georgia, Mississippi, New Jersey, Ohio, most of Tennessee, and the Illinois, Indiana and Michigan territories [S120 @2026-11-14]. Do not blame every loss on the war: FamilySearch gives no cause for these 1810 losses [S120 @2026-11-14]. Search tax lists as the substitute [S115 @2026-11-14], [S120 @2026-11-14]; FamilySearch also names voter registrations [S120 @2026-11-14]. The 1820 census is a starting point for a man thought to be in Ohio around the War of 1812 [S119 @2026-11-14]. Check the exceptions below first.

For early Ohio, check Washington County's surviving schedules before skipping 1800 and 1810 [S196 @2026-11-20]. Use microfilm M1804 for the 1800 return under the Territory Northwest of the River Ohio and keep the separately dated 1803 Washington County return on the same film distinct [S197 @2026-11-20]. Use M1803 for the county's 1810 return [S198 @2026-11-20], even if the general 1810 coverage guide shows Ohio as missing [S204 @2026-11-20]. For 1820, log Franklin and Wood counties as coverage gaps [S199 @2026-11-20].

For 1820 in East Tennessee, check the county against the National Archives' list of missing population schedules. Log Greene County as a coverage gap [S199 @2026-12-12]. Use Greene County tax lists to test how long a documented resident stayed [S475 @2026-12-12]. The Tennessee State Library and Archives lists microfilmed rolls for 1809–1817 and 1828–1862 on either side of the gap [S477 @2026-12-12]. Log 1818–1827 as a gap in that microfilm listing. Carry any dated tax entries into the timeline and leave residence in the unrepresented years open.

For the 1810 Washington County, Mississippi Territory return reported in Russell's citation [S471† @2026-12-12], open the county's 1810 image list in series 0486 at the Mississippi Department of Archives and History [S472 @2026-12-12]. Use roll 17792 when working from microfilm [S473 @2026-12-12]. Record the territorial return separately from the federal coverage gap [S474 @2026-12-12].

If the locality was in the Northwest Territory in 1790, record it as outside that census's coverage and move to dated substitutes for the locality. Distinguish it in the coverage log from a place whose returns were taken and later lost. [S212] [S215]

After an 1870 name-search miss, check the locality in the National Archives coverage list, following Koch's advice from the available excerpt [S296 @2026-12-11] [S297 @2026-12-11]. Browse any surviving second enumeration or supplemental return and log it separately from the first count. For a Minnesota county absent from M593, browse the state copy of the federal return on T132 before recording a coverage gap. [S297 @2026-12-11] [S298 @2026-12-11]

For Philadelphia in 1870, browse both the June first enumeration and the November second enumeration in M593 [S297]. Log the two searches separately. If both miss, use the directory fallback from the available excerpt [S537]. Check the alphabetical city directories around 1870 for the named person's address. Date the address to the period the directory describes and leave the census roster unresolved [S538].

After browsing the applicable 1870 returns for a Southern locality, keep omission among the possible explanations for a missing household, following the suggestion from the available excerpt [S342]. The Census Bureau discusses a regional undercount estimate [S344]. Record the local browse result and use dated substitutes to test the family's whereabouts. Leave the reason for the miss unresolved.

If the household is still missing after an early census browse, check county tax lists on either side of the census date, following the approach from the available excerpt [S342]. Record each named taxpayer, tax type, jurisdiction and date as a separate observation [S343]. Apply the [tax-roll workflow](tax-roll-observation-workflow.md) to check liability and interpret the entries. Leave census-day residence and the rest of the household roster open.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The subject's historical name, locality and year filters go to Ancestry's reconstructed census search.

For a colonial or Revolutionary-era locality, check which original enumerations survive [S270 @2026-12-11]. Search Ancestry's *U.S., Census Reconstructed Records, 1660-1820* by locality and approximate year if the collection lists the relevant state. Census Publishing compiled it from records including tax lists and petitions, with partial coverage within states. Log the compilation as a substitute and carry the underlying document's own type, date and locality into the timeline. [S271 @2026-12-11]

For the missing 1790 Virginia return, start with Netti Schreiner-Yantis and Florene S. Love's *The 1787 Census of Virginia*. Use the personal property tax list for the county as it existed in 1787 [S224, advice from the available excerpt] [S225]. Cite the tax list under its own year and jurisdiction and carry the location forward as a lead for 1790.

If you have a Binns Genealogy *1790 Virginia Tax List Census* entry, carry its recorded name and any supported variants into the county's personal property tax lists [S332]. The compilation can include later tax years [S333]. Use the year on the underlying list in the timeline and leave it unknown if only the compilation title is available.

For a Shenandoah County entry labeled 1790, check whether it comes from the Virginia volume of *Heads of Families*. The volume groups Shenandoah County lists under 1783 and 1785 [S489]. Compare the named head and the count under its printed heading with the earlier entry [S488] [S489]. If both entries trace to the same list, put one observation in the timeline under the list's actual year and leave 1790 residence open.

Use the Library of Virginia's personal property tax microfilm guide to select the county reel for the listed year. If the index entry lacks a year or the index is unavailable, check 1790 and the adjacent tax years. For Westmoreland County, start with reel 344, listed for 1782–1815. [S334 @2026-12-11] [S335 @2026-12-11]

For Washington County, Virginia, log the 1790 and 1800 federal returns as coverage gaps [S436 @2026-12-12]. Use the county's personal property tax reel 340 for those years [S437 @2026-12-12]. To locate a relevant will, start with the index to Will Books 1–13 on reel 21 [S438 @2026-12-12]. Find the 1810 population return on M252, roll 71 [S121 @2026-12-12].

For that gap, put the dated tax entries and the names stated in the will alongside the 1810 household in Recipe 4 [S435]. Use the tax entries as dated observations of the named taxpayer and apply the age-bin test to proposed household members.

For the 1790 Washington County, Virginia, gap, add land surveys and grants to the dated timeline [S484 @2026-12-12]. Start with the county's 1781–1797 Surveyors Records on reel 34 [S438 @2026-12-12]. Use the tract description to match a survey to an issued grant in the Library of Virginia's Land Office records [S485 @2026-12-12]. Record the survey and grant dates separately. Leave census-day residence open unless another record or a statement in one of the instruments places the person there.

Do not read a Native person's absence from an early census as absence from the place. The Constitution excluded "Indians not taxed" from the count, and in 1790 most Indians were not counted [S116]. The 1800 and 1810 schedules counted "all other free persons, except Indians, not taxed" [S137], [S120], and Price Genealogy notes that the 1790–1840 censuses are of little help for Native ancestors who did not pay taxes [S115]. For 1950, a person living on a reservation may also appear on Form P8, the Indian Reservation Schedule, which repeats the P1 name and adds other names, tribe, clan, degree of Indian blood, languages and participation in ceremonies in 1949; people on reservations in Alaska and Oklahoma, and those off reservations, are on P1 only [S117], [S118], [S154]. The form's heading names the reservation [S111]. Copy the P8 entries literally and take the tribe and any other name to [tribal enrollment records](us-tribal-enrollment-record-recovery.md).

For an 1880 Native household in the surviving special enumeration, select the roll of M1791 by agency, reservation and tribe. The roll list covers the Tulalip and Yakama agencies, Standing Rock and Round Valley, including some people off reservations. Use 1 October 1880 as the reference date for this schedule. Preserve the recorded Native name, any translated name and any other name used as separate search leads. [S229 @2026-11-22] [S233 @2026-11-22]

In a household on or near Cherokee land before removal, do not read a missing wife or child as proof that there was none. The Constitution left "Indians not taxed" out of the count, and the 1860 instructions told enumerators not to enumerate them [S87]. Roberta Estes notes that a white man's Native wife or children would therefore not appear with him [S86]. Search the tribe's own enumerations, such as the 1835 Henderson Roll (NARA T496), which lists Cherokee heads of household in Alabama, Georgia and Tennessee with information on each family and its property [S88].

Search a middle name as a surname and try the head’s given name in the family-surname field. Hinrich Jacobs Fecht was reported as Henry Jacobs in 1870 [S97]. A separate 1900 account describes the whole family under the head’s given name [S98]. Check the image against another record before accepting either reading.

When a census entry gives the conventional long form of a name the person used, compare the entry with the birth record and test the link against the roster, age and birthplace [S234]. Keep both names under their own locators. Use the birth-record form for the name at birth, even if it looks like a nickname [S339].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Clear each exact identifying name form and destination under the [privacy gate](../SKILL.md#privacy-gate) before entering it in the MyHeritage 1950 census search. Verify collection scope and access and any living-person permission. Keep unapproved details local. The researcher performs the site search and comparison manually. Keep MyHeritage site content out of external AI processing.

Use dated records to decide which name the person was using in 1950. Have the researcher manually search MyHeritage’s 1950 census index under the name supported for that year, running a separate query for each documented form if the change date is unclear. The researcher manually compares the candidate’s written name, age and roster with independently supported details and keeps each name with its own citation. External AI comparisons use only permitted independent records and notes free of MyHeritage content. [S210] [S559]

If a person cannot be found in any record before their own marriage and their mother remarried during their childhood, find her later marriage. Then search the stepfather's households, from that marriage to the person's own, for a child of the right age under his surname [S122], [S123]. Enumerators often entered all the children under the head's surname [S125], and someone else may have supplied the child's name to the enumerator, so the marriage record may be the first in which the person gave their own name [S122]. Keep the stepfather's surname as a search name for those years even after you have proved the birth surname, and expect the birth surname to turn up occasionally after the marriage [S123]. A child listed under a stepfather's surname was not thereby adopted: formal adoption was uncommon in the 19th century, and neither a later record calling the child his nor a guardianship proves an adoption [S124]. Name the stepfather an adoptive father only on evidence of an adoption made in the form the law of that place and time required, which need not be a court record. In Texas from 1850 until the act of 1931, an adoption was made by a written instrument like a deed, acknowledged and filed with the county clerk, and the filing was the act of adoption; from 1931 only a court could make one [S156]. Search the deed records as well as the court records.

When a man is missing from his family's household, also search the jails and prisons of the area: the 1890 and 1950 instructions entered prisoners and other inmates at the institution, and in 1950 every jail prisoner however short the stay [S127], [S110], and a prison term can explain the absence [S126]. Follow such a lead with [criminal court and prison records](criminal-court-prison-record-recovery.md). The tip adds that a divorce over the imprisonment can leave court records of its own [S126].

When a 1930 household entry and a jail entry might name the same person, compare both locators and visit dates with any documented admission and release dates and the 1 April reference date [S548]. The instructions counted jail prisoners at the jail even for short sentences [H1]. If confinement overlaps the reference date, keep a second person and a household report made in the prisoner's absence as separate hypotheses. Treat the household line as a report of residence unless other evidence places the person there.

For a 1950 absence, also check the other forms. Transients at some hotels, YMCAs and other paid lodgings were counted on 'T-Night' by special enumerators [S110], [S111]. Form P2, the Individual Census Report, was used for military personnel in barracks on U.S. soil and for travelers at hotels, YMCAs and campgrounds, and Form P4 for the crews of U.S.-flag vessels in U.S. and territorial ports; both were usually copied onto Form P1, so search P1 first [S118]. Do not expect a return for an American abroad: information on most overseas personnel was not retained, though schedules survive for military personnel stationed in the territories [S118].

If an earlier census shows the person owning a home or land and the next finds the household elsewhere or not at all, compare the two places of residence and search the earlier county's deed indexes for the years between to date the sale and the move [S129], [S130]; use [land-record recovery](land-index-book-series-recovery.md) for the indexes. Treat a real-estate value that later goes blank as the same lead [S128], not as a sale: the 1850 and 1860 values covered real estate wherever it lay [S106], [S107], and in 1870 personal estate under $100 was not entered [S131]. Legacy Tree warns that a Pennsylvania deed could be recorded years after the transaction, and advises searching the indexes long after the person left [S130].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The registration subject's historical name and any birth-year or residence filters go to MyHeritage's collection search.

Search MyHeritage's Minnesota, Alien Registrations, 1918 to locate a missing person who may have been living in Minnesota as a noncitizen in February 1918. Use the indexed residence, age and birth year as leads [S263 @2026-11-23] [S264 @2026-11-23]. If the filing place is unclear, check the Minnesota Historical Society's name index, SAM 169-I. Use the county and filing locality to select the form reel for SAM 169 in the finding aid. Compare the index hit with the registration form when available. Cite the form and reel and carry the registrant's dated address into the census search. Keep the filing locality separate from the reported residence. [S265 @2026-11-23]

Read the declaration's real and personal property answers separately. Record the location and any reported sale or transfer, including holdings outside Minnesota. Use reported real property to choose a deed jurisdiction and use reported naturalization progress to look for the corresponding citizenship record. Treat both as the registrant's account. [S265]

Start with the official 1950 Census website for population schedules. The National Archives charges no fee for searching or downloading them. [S170 @2026-11-18] [S171 @2026-11-18] [S118 @2026-11-18]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The query sends the target household head's recorded name and historical location filters to the National Archives search portal. [S171 @2026-11-18]

On the official 1950 Census website, start a full-name query with the household head. The schedule usually gives a surname only for the head or when it changes from the preceding line. Add the supported state and county or city, and the enumeration district when known. If the head search fails, try a distinctive given name with the location or browse the district. [S170 @2026-11-18] [S171 @2026-11-18] [S118 @2026-11-18]

After a browse of the suggested 1950 district misses the household, repeat the name search across the supported county with the district filter cleared [S357 @2026-12-11]. Compare the street and house number on each plausible schedule with the dated address, even for a hit outside the suggested district. In the case from the available excerpt, the expected address appeared in a different district. [S356 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The historical name and location search terms for the census subject go to MyHeritage's collection search.

Try the MyHeritage 1950 United States Federal Census index as a second name search. The catalog lists it as free. The release expanded beyond the April index for Wyoming and Delaware to cover the other states and territories in the collection. Open the candidate's schedule image and compare the printed sheet and line with any locator already recorded. Count a match in both indexes as one census entry. [S208 @2026-11-21] [S209 @2026-11-21] [S210 @2026-11-21] [S211 @2026-11-21]

If the target was born after the 1 April 1950 reference date, use a parent already living in the United States on that date as the 1950 search anchor [S172]. Search the same index under the parent's name and read the full roster for candidate grandparents, following the example from the available excerpt [S272].

Compare the documented birth date with the census cutoff. A child born after 12:01 a.m. on 1 April 1940 fell outside that count. Log the cutoff and test the child’s eligibility for 1950 using its residence and coverage rules. For a birth after the 1950 reference date, test eligibility for 1960 and apply the public-release check before searching. [S109]

**Privacy gate:** <!-- privacy-gate: publish --> The transcribed name of the person on the selected line and the sheet and line reference go to the National Archives' public index. The submitter's e-mail goes to the National Archives for verification. [S173 @2026-11-18] [S174 @2026-11-18]

Submit a name transcription through **Help Us Transcribe Names** on the identified 1950 schedule image. Match the transcription to its printed line and verify your e-mail address as prompted before submitting. Preserve the original index spelling and your reading in the query log. The submission can make the line easier to find through the index. [S170 @2026-11-18] [S173 @2026-11-18] [S174 @2026-11-18]

For a 1950 search outside the continental United States, establish the person's station or residence before treating an index miss as meaningful. The National Archives lists surviving military schedules for Alaska, Hawaii, American Samoa, Guam, the Panama Canal Zone, Puerto Rico and the U.S. Virgin Islands, and paper schedules for personnel on Canton, Johnston, Midway and Wake Islands. Most other overseas returns for U.S. personnel and dependents were collected for statistical purposes and were discarded. [S170 @2026-11-18] [S118 @2026-11-18]

**Output:** A query log containing census year, collection, query, filters, result, candidate image citation, and identity conflicts.

**Checkpoint:** Retain a candidate only after household-level comparison. A matching child or unusual first name nominates a household; it does not establish everyone's identity or relationships.

**Example prompt:** “Using this known household roster, propose an ordered census search matrix. Include searches through children, surname-free searches, and locations supported by the attached records. Keep candidate identities separate from confirmed identities.”

## 2. Turn an address into an enumeration-district search

**Use when:** The index fails, or you want to inspect the actual neighborhood.

**Inputs:** Census year; a dated address or rural location; the historical jurisdiction; and nearby streets, landmarks, or property descriptions.

1. Assemble location evidence close to the census date: city directories, draft registrations, letters, school records, vital records, or other dated documents. Keep an address from a different year as a lead until supported for the target year.
2. Identify the county and locality as they existed in that year. Check boundary changes before interpreting a different county name as a move.
   Apply the same check at state or territory level: a later state may have been enumerated under an earlier territory, as with present-day Wisconsin residents under Michigan Territory in 1820 and 1830 ([Brady](https://www.youtube.com/watch?v=kFxsAw8HHAs)). Check territorial dates against a boundary reference; a failed modern-state search is a failed query, not absence.
3. Locate enumeration-district maps and descriptions for the target census. Family Locket demonstrates using Steve Morse's One-Step resources to reach archival maps. Compare the address or property with streets and landmarks; retain every district consistent with the evidence.
4. Browse the district's population-schedule images. Record image numbers and the sheet/page numbers printed on the schedules separately. Inspect continuation pages and later sections, following any cross-references.
   Record the margin street name and the house-number column separately from dwelling, family or visitation numbers. Do not search directories by a visitation number ([Grant](https://www.youtube.com/watch?v=6aZsWQpatYA), [Genealogy Gems](https://www.youtube.com/watch?v=RIz4bAPdmWM)). A ruled line or a new street name can end a street mid-page ([Genealogy Gems](https://www.youtube.com/watch?v=RIz4bAPdmWM)). Read the prescribed urban or rural route ([Lisson](https://www.youtube.com/watch?v=tnaXso4LSCE)) and the pages before and after. Check for breaks where enumeration resumed later; in rural areas, 'next door' may mean the next farm ([Tanner](https://www.youtube.com/watch?v=UwXwt3lcp9s)). Some early lists were alphabetized ([FHF](https://www.youtube.com/watch?v=CjjD9mI_dY8), [Lisson 1790](https://www.youtube.com/watch?v=QAidkkT515s), [tips](https://www.youtube.com/watch?v=c1FM5Se8zYY)), so establish the arrangement from the pages. A new family number without a new dwelling number marks a second family in one dwelling ([Potter](https://www.youtube.com/watch?v=CXe0BbBtKME)). Page adjacency establishes neither neighbours nor kinship.
5. Keep a browse log: district, range inspected, street or landmark encountered, candidate households, and gaps. If the location lies near a district boundary, inspect the plausible neighboring district too.
6. Save the map or description citation alongside the census citation so another researcher can reproduce why this district was selected.

When testing ties among same-surname households, browse the surviving returns within each census year's county boundaries. Include subdivisions beyond the one where the target household appears. Make a local list of every recorded occurrence of the surname by household and year, with locators and coverage gaps [S531] [S532]. Compare the rosters or tallies across censuses and keep kinship open where the evidence is limited to a shared surname.

**Privacy gate:** <!-- privacy-gate: request --> A divorce record request sends the spouses' names and available filing date or case number to the court or archive holding the file. Follow the [Record requests rule](../SKILL.md#record-requests) if the papers may name anyone still living.

When a divorce was filed or finalized shortly before the 1950 census, use the case to choose where to look for each spouse [S319]. Keep the reported filing county, marriage place and any locality recalled in a family account as separate observations. Locate the case in the reported filing county through [court case file recovery](court-case-file-recovery.md). If inspection is unavailable, request the specific filing or decree needed to test the residence lead. Carry each spouse's stated residence and its date into the district search for 1 April 1950 [S320]. Leave census-day residence open until dated evidence supports it.

**Privacy gate:** <!-- privacy-gate: request --> The marriage application request sends the applicants' names and available marriage date and place to the Cook County Clerk. Follow the [Record requests rule](../SKILL.md#record-requests) if the application may name anyone still living.

For a Cook County marriage shortly before the 1950 census, use the marriage application as a possible source for the applicants' addresses [S354 @2026-12-11]. Request the marriage license application by mail from the Cook County Clerk. Specify the application in the request. The clerk's genealogy guidance covers applications at least 50 years old and says pre-1968 applications give an address for one or both applicants [S355 @2026-12-11]. Enter each address under the applicant and application date it describes, then test it against evidence for 1 April 1950.

When a census heading names a civil township, record it with the county and use both to select the district maps or descriptions. Verify the township's boundaries for the target year before using a present-day town name to narrow the search. [S202] [S203]

If an 1850 Texas citation says “Milam and Williamson,” or the expected Milam County browse misses, check the census catalogue under both counties. Browse plausible subdivisions and record the heading, page, dwelling and family numbers for each candidate. Use the combined label to find images and leave the household’s jurisdiction open if the heading and other evidence do not resolve it. [S560] [S452]

If an 1860 name search misses a household and a burial shortly after the count gives a locality lead, use the cemetery-map browse from the available excerpt [S522] and Elder's report [S523]. Locate the cemetery on a county cemetery map or a dated topographic map [S524]. Identify the township containing the cemetery and nearby townships using the boundaries in 1860. Browse their free-population schedules page by page and check the subdivision in each schedule heading [S525]. Use the burial to prioritize the browse and leave census-day residence open.

For a locality in present-day Garvin County, Oklahoma, look under Chickasaw Nation, Indian Territory, in the 1900 federal census [S429]. Garvin County was organized at statehood in 1907 [S430]. Use the 1900 enumeration district for the locality to choose the T623 roll in the Indian Territory listing [S431]. Record the jurisdiction from the schedule heading in the census locator.

For the part of Indian Territory that became Love County, Oklahoma, use Chickasaw Nation as the jurisdiction when locating the 1900 population schedule [S452] [S453]. Use the district for the historical locality to select the T623 roll [S431]. Record the jurisdiction printed on the return and keep Love County as a modern place reference.

Use the ward in each page heading to compare a marriage bondsman and the couple in the 1860 New Orleans free-population schedules [S366] [S367]. Record a shared ward as a locality match even if the entries are several pages apart [S364] [S365]. Leave the distance between households and any relationship unresolved.

Use the prior-residence lead from the available excerpt [S347] in the 1940 population schedule. For a person aged five or older, put the answer from columns 17–20 in the timeline under 1 April 1935. `Same house` points to the same building on the two reference dates. `Same place` points to a different dwelling in the same locality, so look for a separate historical address. Read `R` as rural and use the recorded county and state to focus the search. Leave the exact move date and any intermediate addresses open. [S109]

On the general 1900 population schedule, read `O` in column 25 on the head’s line as reported
ownership for that census family. A qualifying interest could be held by another family member
and could include partial title, a life estate or a contract for a deed. A boarder’s interest did
not qualify. Use the mark to start a [land-record search](land-index-book-series-recovery.md)
under plausible family members’ names in the recording jurisdiction supported by the evidence.
Keep the titleholder and nature of the interest open until a deed or other title record identifies
them. [S108]

Follow the housing comparison from the available excerpt [S347] by reading tenure and amount together on the head's line. Use columns 7–8 in 1930 and 4–5 in 1940. An amount beside `O` gives reported home value and an amount beside `R` gives reported monthly rent or its estimate. Read the separate farm-residence answer in column 10 or 6, respectively. In 1930 a farm family's column 8 was to be left blank. Check dated addresses and deeds for any proposed move or purchase and leave ownership by a particular household member open. [H1] [S109]

When an `R` appears beside a 1930 housing amount, resolve it by the printed heading, as in the example from the available excerpt [S512]. An `R` in column 9 reports that someone in the household had a radio set. Read an `R` in column 7 as rented. [H1]

When a reported value for an owned home in 1940 column 5 stands out, compare it with values for similar owned dwellings in the same neighborhood [S109]. Use Scott's comparison from the available excerpt [S512] to flag a possible extra zero. Keep the amount written on the schedule and any proposed correction in separate fields. Leave the actual value open.

If a woman's 1940 entry leaves a relative unlocated, use an address from her earlier marriage record to test for a second entry in that same census, following Scott's comparison from the available excerpt [S512]. Locate the historical address on the 1940 district map and browse the corresponding schedule [S521]. Check for the woman under her later surname, then read the full roster for the relative. Keep each candidate's sheet, line and visit date, and test usual residence before merging the entries [S406].

When consecutive 1850 dwellings suggest neighbors along a river, keep the dwelling numbers as visitation order [S91]. Check a period survey for plausible sites around a bend or on either bank [S314]. Use dated location evidence to place each dwelling and leave the bank and distance unresolved where the evidence gives only the sequence.

When comparing two households across pre-1850 returns, locate each by its named head. Where the pages preserve a continuous visitation sequence, count the intervening head entries separately for each year [S494]. Record both endpoint locators. Use recurring households as leads for checking locations or relationships [S234]. Leave physical distance open.

If the expected historical house number misses or looks wrong, anchor the district browse on the census entry of an independently documented next-door resident. Read the surrounding entries on that street to locate the target block [S462]. Compare the neighbor's recorded address across two returns, using columns 1 and 2 in 1920 and 1930 [S219] [S463]. If the same number recurs and conflicts with a separately documented number for the building, keep both renumbering and an enumeration mix-up open [S462]. Use dated maps or address records to match numbers to buildings. Leave the target house number open if only the block is supported. [S302]

For an 1870 name-search miss, try the 1880 address as a lead, following Koch's advice from the available excerpt [S296]. Take the street and house number from the 1880 city schedule's first two columns [H4]. For New York County or Philadelphia, browse for the street and number in the second enumeration [S299]. Compare the earlier occupants with the later household and use period records to test whether the same number still referred to the same building. Where the 1870 schedule gives only visitation numbers, use the address evidence to narrow the subdivision and browse its rosters.

For a 1920 name-search miss, use dated addresses on both sides of the census from newspapers and city directories [S385]. Use the 1920 district boundaries to find the schedules covering each address [S386]. Browse those schedules page by page and log the people listed at each address with their locators. Use the street and house number in columns 1 and 2 [S219]. If both addresses list other occupants and a wider search still misses the household, leave its whereabouts open and keep an intervening move and a missed enumeration as possibilities [S385]. Apply the usual-residence rule when testing a move. The instructions included people temporarily away from their usual home [S219].

For a 1910 household located only by a road name in the margin, record the road as its approximate location. On a working map, highlight the full historically supported stretch within the district and label the dwelling location as unknown. Keep a proposed match to a modern road provisional when a period map only suggests it [S289]. Use dwelling numbers for visitation order and leave the distance between households unresolved [S290].

In a tenement or apartment house, expect one dwelling number with a family number for each occupied apartment: the 1910 instructions counted such a building as one dwelling and each occupied apartment as a separate family [S85]. For an immigrant family, read every family under that dwelling number, and log those born in the same country or speaking the same language as associate (FAN) leads [S84]. A shared building is a lead to test, not kinship.

When several households share a 1940 street address, check for an apartment building, as in Atwan's case from the available excerpt [S300]. Use a period fire-insurance map to check the building's use [S302]. In column 2 the instructions put the house number on the first household's line. Carry it forward only while the sheet supports a shared address and preserve any `rear` designation. Each separately occupied apartment was counted as a household. Use the column 3 household numbers to keep the rosters separate. [S301]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The historic street and locality associated with the target household go to Morse and Weintraub's ED Finder. Keep personal names and current addresses out of the query.

Enter the historical locality and street in the Unified Census ED Finder with 1950 selected. For a listed city, use the two cross streets that bound the block to narrow multiple results. Where street-level coverage is unavailable, use the locality in the district descriptions. Place the house number and correct side of the street on a period map before choosing which returned districts to browse. [S170 @2026-11-18] [S175 @2026-11-18] [S176 @2026-11-18]

When a written 1950 district description omits the street you need, open the One-Step street lists for the candidate districts with street-list coverage. Compare the street and cross streets with each list, then use the period map to place the address if the street crosses a district line. Keep districts with missing street lists in play until the map or description resolves them. [S459 @2026-12-12] [S460 @2026-12-12] [S442 @2026-12-12]

If a One-Step result turns on a community name, use the film-to-map check from the available excerpt [S255 @2026-11-22]. Compare the filmed 1950 district description with the 1950 county map. The lookup can include names added from county maps or 1940 descriptions [S256 @2026-11-22]. Record which document actually places the community inside the district.

Read the 1950 county map's **Special Enumeration Areas** notes before selecting a district [S440] [S441]. If the location evidence points to a site named there, log the district number printed beside the site and browse its schedules [S441]. Follow any reference to a detailed town map. Where the notes say a town lacks a detailed map, use the county map with the written district descriptions and retain every district that still fits [S441] [S442].

On the official 1950 Census website, search by state, county or city, and district without a name. Choose **Population Schedules** on the district result and page through its images. Use **ED Maps** to test the boundary if more than one district fits. [S170 @2026-11-18] [S171 @2026-11-18] [S118 @2026-11-18]

When browsing a 1950 district, check the first image for the Portfolio Control Label. Record the enumerator named there and the label's image locator. Treat the label as the district's cover image and identify population sheet 1 by its printed sheet number. [S325] [S326] [S327]

**Privacy gate:** <!-- privacy-gate: export --> The selected schedule image, including other people on the sheet, comes from the National Archives to the user's own device. Keep the file local and apply the retention rule. [S118 @2026-11-18]

Save a local copy of the selected 1950 schedule page by opening **Population Schedules** for its result and choosing the needed resolution from the three-dot menu above the image. Check the printed sheet and line before saving. [S170 @2026-11-18] [S171 @2026-11-18] [S118 @2026-11-18]

In 1950, record item 3 as the district's serial number for the first visit to the dwelling or other living quarters. Vacant units and quarters occupied by nonresidents could also receive a number. Keep it separate from the item 2 address and from a count of occupied households. [S170] [S172]

**Output:** An address-evidence table, map-backed district list, and page-browse coverage log.

**Checkpoint:** Never carry an enumeration-district number into another census year without checking that year's map. Similar numbers do not establish identical boundaries. An image-only collection also needs a browse search; a name-search failure does not cover it.

**Example prompt:** “Given these dated addresses and this target-year district map, list all plausible districts and explain the boundary evidence. Produce a page-browse log template without assuming the family stayed at its earlier address.”

For a rural address, match the roads, waterways, railway and community on the target-year map. In Cassia County the Snake River, highway and railroad helped identify a candidate district before the 1950 schedules were released [S12]. Look for image-only map collections [S3] and recheck district boundaries for each census [S15].

## 3. Recover a 1950 household from the revisit sheets

**Use when:** A 1950 entry says nobody was home or directs you to another sheet.

**Inputs:** The original entry, district, printed sheet number, line number, and any handwritten cross-reference.

1. Read the entire entry, including the margin. Transcribe its sheet-and-line reference exactly.
2. Follow that reference within the same district. Amy Johnson Crow's demonstration follows an entry to sheet 71, line 12, even though the viewer contains only 24 images. The image counter and the printed sheet number use different numbering systems.
3. If no complete reference is visible, inspect the district's later sheets for the revisit section. The demonstrated revisit numbering begins at sheet 71 even when the regular sheets end near sheet 10; that jump is not a missing-page gap. Read the printed sheet number in the page's upper right corner rather than requesting viewer image 71.
4. Compare the revisit household's address, names, and other identifiers with the original entry. Save citations to both entries and explain the link.
5. If an image is blurred, covered, or folded, inspect nearby images for a repeated exposure before recording it as unreadable. Record an access or legibility gap if no usable exposure is found.

Read the 1950 Form P1 images as scans of the microfilm. The Census Bureau destroyed the paper population schedules after microfilming them. [S357 @2026-12-11]

If no available copy or retake gives a readable entry, log the affected lines as `illegible` and end the search for the paper sheet. [S18]

**Output:** A linked pair of citations and the completed household extraction.

**Checkpoint:** “Nobody home on the first visit” does not establish that the household was omitted. A later entry must still be linked by its reference or other identifying evidence.

**Example prompt:** “Transcribe this entry's revisit reference. Tell me which printed sheet and line to locate, distinguish them from the viewer image number, and list what must match before linking the two entries.”

**Method origin:** Amy Johnson Crow's worked example explains revisit sheet 71, the 24-image discrepancy, and looking for repeated photographic exposures. [S18](https://www.youtube.com/watch?v=4p_afzX34Uk)

## 4. Use pre-1850 age bins as constraints on candidate households

**Use when:** The relevant schedule names a household head but leaves most other people as counts in categories.

**Inputs:** Complete schedule images and headings; the census reference date; independently known family members; and all plausible heads with the same name.

For a pre-1850 population return, open the target year's FAQ in the National Archives census guide, following advice from the available excerpt [S266 @2026-12-11]. Use the FAQ to check who the return was meant to count and the microfilm catalog linked under that year to choose the locality's roll [S267 @2026-12-11].

1. Transcribe every relevant column from the image, including its exact age bounds and historical classification. Keep categories separate. Do not reconstruct the household from the indexed totals alone.
   For 1820–1840, open the facing second page or image as well as the tally page; it carries different columns. Count down to the same line, check the alignment against the totals, and cite both locators ([Lisson walkthrough](https://www.youtube.com/watch?v=7kVPg63qM2g), [pre-1850 tips](https://www.youtube.com/watch?v=c1FM5Se8zYY), [Smith](https://www.youtube.com/watch?v=Gr6ZqgpehE4)). The 1840 continuation names military pensioners with ages ([Wilcox](https://www.youtube.com/watch?v=HG6sY_S-Neg), [pensioner tip](https://www.youtube.com/watch?v=JOB67IJEfPU)). A pensioner may be a widow or another resident rather than the head. For a Revolutionary War veteran or widow, also check the 1840 pensioner listing and its 1841 compilation. Record pensioner, age and head of family separately, and search the population schedule under that head ([Strauss](https://www.youtube.com/watch?v=nJsQ9ftU9iM)). A pensioner entry is a lead to pension files, not proof of service or of the relationship to the head. An age-derived birth year is an estimate.
2. Build a matrix with one row per candidate household and one column per printed category. Read the headings afresh for each census year rather than reusing another year's bins.
3. Convert age categories into possible birth-date intervals. This calculation assumes the reported category is accurate. For an inclusive age range `a` through `b` at reference date `D`, the interval is `(D minus (b + 1) years, D minus a years]`. Interpret headings such as “under” or “of ... and under ...” literally.
4. Place independently known people into compatible bins as **hypotheses**. Preserve unmatched counts. Household membership does not automatically establish parentage, marriage, or sibling relationships.
   Use stable hypothesis IDs across census years. Within each mutually exclusive category,
   proposed assignments must not exceed its recorded count; preserve the unassigned remainder.
   Keep overlapping columns separate rather than treating them as independent capacity.
5. Compare candidate heads across adjacent censuses and other records. Track recurring associates and historical jurisdictions. Reject a candidate only for an evidenced conflict, not a surname preference.
6. Investigate a missing expected adult through alternate names, adjacent locations, property records, or another enumeration. Keep error, absence, and separate residence as distinct explanations.

For an open-ended age bin, subtract the minimum age from the census reference date to find the latest possible birth date. Leave the earliest date open. In Estes's 1810 example [S484], use the free white male category for age 45 and up [S486] and the 6 August 1810 reference date [S474]. The latest compatible birth date is 6 August 1765, inclusive. Keep 1765 in a year-only search.

On an 1810 return, if the named head fits the schedule's free white male classification and the row counts one man aged 26 to 44 with every other male in that classification under ten, provisionally assign the head to the sole adult tally [S486] [S542] [S543]. Use independently supported age evidence to test the assignment before carrying the inferred age into another record.

Check first which columns carry an age or a sex at all. The 1790 schedule counts free white females, the head of family included, with no age split, so a female tick does not show a wife or a daughter [S136], [S115]. The 1790 to 1810 schedules count "all other free persons" and slaves with no age or sex [S136], [S137], [S120]; age and sex categories for free people of color and the enslaved begin in 1820 [S138]. Do not put those people into age bins or relationships.

For the 1788 split of Iredell from Rowan County, North Carolina, compare any documented pre-split Rowan tax entry with the 1790 returns for both counties [S361] [S362]. Browse both county headings in M637, roll 7 [S121]. Keep the tax entry and each same-named census household under its own locator. Leave the links open when the name and proximity to the boundary are all that connect them.

When a documented tax-list neighborhood can distinguish same-named household heads, list the names in that neighborhood and compare them with the entries around each candidate. Carry the matching names back one census at a time and record which names recur beside each candidate, with their locators. Use recurrence to prioritize candidates and check the page order before treating nearby entries as geographic neighbors. [S382] [S383] [S234]

When 1840 returns list same-surname heads in different districts of the same county, keep each household in the kinship comparison [S529]. Use period maps and dated residence evidence to test whether the households could have lived near each other across a district line [S530]. If the evidence gives only the district labels, leave the distance unresolved.

When a pre-1850 census lists one unsuffixed head after earlier records used Jr. and Sr. to distinguish two namesakes, keep both candidates open. Compare intervening property tax lists and distinguish the person named for the property from the person who paid for it. In a deed naming either man, extract the party's stated residence and the deed date separately from the property's location. Use those observations with the census age bins to test which candidate fits. A tax payment made on another person's behalf leaves that person's residence open. [S475] [S476]

When a husband's parentage is unresolved, use the wife's documented father as a census anchor in the couple's place of origin. Check the entries around his household for the husband's surname and record matching households as leads for the husband's family [S414] [S234]. Check the page order before treating the households as neighbors.

After a possible remarriage shortly before the 1790 count, record the date of the bond or license separately from any documented ceremony date [S363]. Use the interval from the documented ceremony to the census reference date to test which independently dated births could have followed the remarriage [S136] [S361]. Test where the new spouse and any children from earlier marriages on either side could fit. Leave other counted residents unassigned and keep each child's parentage open.

When two same-named heads have different household totals in 1790, leave their relative ages open. The category for free white males aged 16 and up gives no upper bound [S136]. If using the number of children to compare the households, check whether possible adult sons were enumerated separately and whether any documented children died before the count. [S361]

When a later estate or guardianship record names children of a deceased head, carry their independently supported birth intervals back to the census reference date [S361] [S363]. Set aside children born after the count and compare the age-compatible children with each same-named head's tallies [S136]. Record where the household would need more places in a category, and test whether the children are independently placed together at the time. Keep both candidates in the comparison even if only one was enumerated in the county where the estate was opened.

When a deposition names daughters of a head in the 1800 census, test each named daughter's possible place in the applicable female age column on the census date [S541] [S534]. Attribute the list to the witness and use equal totals only as a check that the proposed roster could fit. Allow for other residents in the tallies and daughters living elsewhere.

When a will names children and a later census has unassigned child-age tallies, compare each tally's birth interval with the date the will was signed [S435] [S249]. Flag a birth interval wholly after signing as a lead to a possible later-born child. If it spans the signing date, also test whether a child already living was omitted from the will. Keep the number of documented children as a minimum, since a child born and deceased between the two observations could appear in neither. Leave each extra tally unassigned until other records support the relationship. [S435]

When a War of 1812 militia company's recruiting area is documented, use it to prioritize local 1790 households if that census falls in the soldier's childhood [S345]. Use the estimated birth interval to select the applicable census category [S136]. Rank a household with a compatible count ahead of one with a recorded zero in that category. Keep other localities open and seek separate evidence of childhood residence and parentage.

In a 1790 surname comparison, tally the entries in the head-of-family column separately from the people counted on those rows. Assign the surname only where written. Check that column for women entered as heads, including entries with a surname and `Widow` in place of a given name. The law counted people bound to service for a term of years among free persons. Keep indentured servants and other nonrelatives open when testing who contributed to the tallies. [S212] [S213] [S214]

If a daughter is missing under her birth surname in 1790, keep a marriage to an unidentified spouse open. Look for a marriage between her last documented appearance and the census [S338]. If a record identifies her husband, check for his household and test its tally. A compatible tally leaves her presence unresolved [S213].

For conflicting readings of an 1830 return, test copying error. Section 3 of the census act required two copies. If separately made returns survive, compare the same locality, head and tally column across them and cite each copy's own locator. Identify scans of the same manuscript by their common source. [S221] [S222]

If the household sheet in an 1830 or earlier return leaves the census taker unidentified, browse the locality's schedule images for a recapitulation or certification signed by the assistant marshal. Check that the signed page covers the locality of the household sheet and record the signed page's own locator. [S325] [S330] [S331]

To test whether same-named heads in successive censuses are one household, follow the oldest male, the oldest female and the children's tallies: each person counted should be about ten years older in the next census and sit in the category that fits that age, and the places should fit the other evidence [S132], [S133]. Ages that do not progress, or sexes that do not line up, usually mean a different family [S133]. A death, a remarriage, someone moving in or out, or a misstated age can also explain a single change [S132]; record which explanation you test.

For an unassigned 1830 or 1840 tally, use co-residents named with the earlier household head in the 1850 free-population schedule as candidates. Test each candidate's reported sex and age-derived birth interval against the earlier column [S91]. If two tallies could be a married couple, check whether the marriage preceded the earlier count and whether each spouse's age fits. Record age conflicts and keep each proposed assignment tentative. [S332]

For unmatched adults in an 1840 age-and-sex tally, keep extended family and live-in hired workers open as alternatives and leave the count unassigned until other evidence supports an identification. [S373] [S374]

For a proposed person-to-tally assignment across several returns, calculate the birth intervals separately, then use their intersection as a provisional search window [S348]. Compare it with the interval from a later named census age [S207] and any birth date inscribed on a gravestone [S348]. If there is no common interval or the inscription falls outside it, log the conflict and test each assignment.

When estimating a child's birth from successive tallies, use the other children's independently supported birth dates to test which places they could fill [S505]. Use the places left open to test whether the undated child fits the older or younger group. Intersect the birth intervals of compatible places across the returns for a provisional search window [S249]. If the known children could fill the tallies in more than one way, keep a separate window for each viable assignment.

When successive tallies could represent one boy or two, compare their birth intervals with a separate birth window from the first rise in the male tithable count under the same head [S435]. Use the [tax-roll workflow](tax-roll-observation-workflow.md) to check the applicable age threshold and the preceding comparable roll [S439]. Calculate the tax-based interval only as a test of the boy reaching that threshold. Check which year the roll actually assesses before counting back. If the year remains uncertain, keep any supported alternatives separate. Test whether one child fits all observations or whether two fit better. Allow for misstated census ages and keep the identity behind the tax tally open. [S435]

If the likely tally for a named head implies a birth interval incompatible with a documented marriage date for that person, flag the conflict and read the row and its headings again. Test an omitted tally, a copying error where another return survives, and a younger namesake. Keep the head's identification open while the conflict is unresolved. [S348] [S139]

When an adult cannot be found as a head before 1850, look for an extra tick in the right sex and age column in the households of relatives who were heads: a parent or step-parent, an older brother, a brother-in-law [S134]. A widowed mother, for example, may be only a tick in a married child's household [S135]. Record a compatible tick as a hypothesis; it does not name anyone.

If county tax entries bracket 1840 and a page-by-page browse turns up no separately headed household, check the 1840 returns for documented relatives and associates in that county [S416]. Test whether one household's tallies have room for the missing family members together after accounting for its known residents [S374]. Keep a compatible tally as a candidate and leave census-day residence open.

When a woman's birth surname and approximate birth interval are established, shortlist households with that surname in places independently tied to her. For 1820 and 1830, use her ages in later named returns to select the applicable female age categories, and include households headed by women in the same comparison [S535] [S139] [S140]. If testing paternity, check whether a proposed father was old enough, following the approach from the available excerpt [S403] [S404]. Keep a compatible tally as a reason to investigate the household. Leave the person behind the tally and the woman's parentage open.

If the proposed age bin for a same-surname 1840 head suggests they were too young at the target person's birth, give the parent hypothesis lower priority and keep the head as a possible relative [S529]. Keep that ranking provisional while the head's age rests on a household tally [S374].

When a female tally in 1820 or 1830 is the lead to a possible father, compare dated family Bible births and marriages with the ages and the recorded counts on each return [S464] [S465] [S466]. Test whether a documented daughter of the head accounts for the place proposed for the woman you seek. Set aside the proposed tally match if documented residents account for every compatible place. Keep the paternity question open. [S464]

If the proposed father could himself be an adult tally in his father's 1830 household, use the head's will to identify his named children [S492, method from the available excerpt] [S493]. Compare their independently supported ages with the schedule's age-and-sex tallies [S140]. Test whether the girl's tally could fit the proposed father's sister or his daughter and keep the assignments provisional. [S493]

If the tally proposed for a wife is too young at the next enumeration to represent the same woman, use the clue from the available excerpt to search for a marriage between the reference dates [S403] [S404]. Compare the named spouses and marriage date with the two households. Keep both proposed tally assignments open while the records leave the ages or relationships unresolved.

When an unnamed female tally could be the head's wife, compare the census reference date with the period of separation described in available divorce papers. Attribute and date each spouse's statement separately [S494]. For 1820, test their usual places of abode on the reference date under section 5 of the census act [S495]. If both accounts support separate residences on that date, give the wife assignment less weight and test other age-compatible residents. Leave the tally unnamed when the evidence only places the spouses apart.

When an expected son or daughter does not fit the parental tally, check for a separately headed household if a dated marriage or other record supports one. Test the applicable age-and-sex column in a relative's or possible live-in employer's household if other records point there. Record each as a possible residence and keep the person's placement unresolved. [S348] [S139]

When a 1790 or 1800 tally conflicts with a proposed child roster, apply the usual-residence rule. Both acts directed that temporarily absent people be counted at their usual residence [S213] [S534]. If dated evidence supports a visit around enumeration, compare the expected tally with the tally that would result if a child away was missed or a visiting grandchild from another household was included [S533]. Keep either scenario as a possible counting error and leave the child's placement open if the tally alone fits.

If a proposed daughter may have married and moved out before the 1840 count, test the proposed father's tallies with and without her. Follow the marriage and tax-list comparison from the available excerpt [S522] and Elder's report [S523]. Use a tax entry for the husband to choose a locality to check. If dated evidence places her usual residence elsewhere on 1 June 1840 [S374], give a missing tally no weight against paternity.

When testing whether a female-headed 1820 household contains a proposed widow and her children, compare the tallies with their independently supported ages [S527] [S139]. Keep each age-compatible assignment for the named head open. Record her headship separately and test widowhood against evidence of the marriage and the proposed spouse's death before the census.

When a household headed by a woman contains a young child's tally, test the child's possible birth interval against the head's independently supported age. If that timing conflicts with maternity, look for another age-compatible woman in the tally. Test whether the child could be a grandchild or another resident's child and leave maternity open. [S348] [S139]

When a child was born before the marriage of the couple who raised them, compare the household tallies for the parents of both adults in a census with a reference date between the birth and marriage [S291]. Use the child's applicable category, such as free white males under ten in 1820 [S292]. Log a recorded zero as a conflict with that assignment and keep a match to a positive tally provisional.

In 1820 and 1830, read the count of foreigners not naturalized [S139], [S140]. A tally there is a lead to passenger lists and naturalization records through [U.S. immigration search](usa-immigration-search-recovery.md) [S138], [S115]. It does not say which member of the household was the alien.

If one head's tallies hold more young men or children than a family plausibly contains,
especially near a college or academy, test a commercial or institutional household. Search
local newspapers for tavern, hotel, boarding-house or school notices that name the head,
including notices by later keepers that name him as a former proprietor. Record each notice's
date and locator, and compare the date with the census reference date, because a house can
change keepers. A notice offering student lodging at that house supports reading the excess
counts as boarders rather than the head's children. A young relative otherwise thought missed
may be one of those boarders. Keep that as a hypothesis: a compatible bin does not name him,
and it does not exclude another enumeration elsewhere. [S80]

To seek names behind household counts before 1850, consider the Pennsylvania account's reported
'Poor School Children' lists at the ends of township tax volumes. Confirm the locality, year and
surviving volume, then follow any county index to the original list. Record only the child names,
ages or family connections it states, with its date and inclusion limits; keep proposed census-bin
matches separate. Compatible ages alone do not identify an unnamed household member. [S79]

If headings are missing or unreadable, consult a legible blank form for the same census
year, jurisdiction and schedule. Compare its column sequence with the actual page's
remaining labels and layout before assigning a heading; an early handwritten schedule
need not follow the sample form's arrangement. Keep the form's locator and proposed
column interpretation separate from the literal image reading. If correspondence cannot
be established, leave the heading unresolved. The [blank-form demonstration](https://www.youtube.com/watch?v=1lrFNBWKwzo)
supplies the fallback; these alignment checks do not certify a particular original form.

**Output:** The literal count matrix, proposed person-to-bin assignments, conflicts, and next records needed to test each assignment.

**Checkpoint:** A compatible age bin supports a candidate household. It does not name the unnamed person. Check whether any columns overlap before summing totals.

**Example prompt:** “Create separate literal-count and hypothesis tables from these schedules. Use the printed age bounds, compare all same-name heads, and identify the documents needed to test each proposed assignment.”

If an expected person does not fit a household’s tally, search for a separate entry, including under another name. Compare all same-name heads, their associates and the original tick marks before assigning an unnamed person to a household [S4].

## 5. Bridge the 1890 gap with a coverage table and dated timeline

**Use when:** The missing 1890 schedules interrupt a family timeline, or you need a state census observation between federal counts.

**Inputs:** Federal census households on either side of the gap, intervening locations, historical county boundaries, and repository or collection descriptions.

1. Compare both households member by member. List people who disappeared, appeared, married, changed names, or changed recorded location. Keep each unexplained change as a separate research question.
2. Check whether surviving 1890 population fragments cover the locality. Check veterans' schedules separately when relevant; they have their own geographical and subject coverage.
   Before searching the 1890 Union veterans and widows schedules, check the state. The National Archives description quoted by [Genealogy Gems](https://www.youtube.com/watch?v=zRuGRGwNmf0) says they survive largely for Kentucky through Wyoming, with Alabama through Kansas only as miscellaneous returns. Search for widows as well as soldiers. For a veteran who died before 1890, the widow's entry may name both and give the unit and service dates ([Family History Fanatics](https://www.youtube.com/watch?v=cpulm6BuAJ8)). A widow listed under a surname different from her soldier's is a remarriage lead. Some Confederates were entered against instructions and some of those lines crossed out; record struck lines literally ([Cochran](https://www.youtube.com/watch?v=NmtuDJBE5eQ), [Lefler](https://www.youtube.com/watch?v=ygn9UBhamaI)). Coverage is fragmentary and inclusion inconsistent. An entry does not prove service, and a widow's entry must still be matched to the right soldier.

   For a relevant 1890 veterans-schedule entry, read both portions of the sheet. Use the printed line number and sheet context to match the upper service fields with the lower post-office-address, disability and remarks fields. Preserve multiple service rows and widow wording. A widow's post-office address is hers, not evidence of the deceased veteran's residence in 1890. Carry recorded unit and service dates as leads into the [pension-file workflow](us-military-pension-file-recovery.md). If the lower portion or its link is missing or illegible, record the gap instead of transferring a nearby row. [S76, H5, H6]

   Where an 1890 population fragment survives, read it as a family schedule: one sheet for each family, with each person's answers in a column rather than a row [S127], [S150]. It asks whether each person was a Civil War soldier, sailor or marine, Union or Confederate, or the widow of one, written as, for example, `Sol (U.S.)` or `W. Sol (Conf.)`; whether the person married during the census year; and, for each woman ever married, how many children she had borne and how many were living [S127]. Its race entries include mulatto, quadroon and octoroon [S127]. Record unfilled children-born and children-living fields as `blank`, including where other family members are named [S150].

   For Ohio in 1890, use M407 roll 3 for the surviving population fragments of Cincinnati, Hamilton County, and Wayne Township, Clinton County. For a Union veteran or widow, check the county's separate M123 entry even where the population schedules are missing. [S196 @2026-11-20] [S200 @2026-11-20]

3. Build a coverage table for state, territorial, local, and school censuses, directories, tax records, vital records, deeds, probate, newspapers, and other dated records. Record actual years and jurisdictions held rather than copying a broad database title.
   Where a census social schedule survives for the county and year, read it even though it names no one. It can list the taxes collected, the newspapers published and how often they appeared, and the churches counted by denomination. Turn these into coverage-table rows: tax series to request, newspaper titles to locate, and the congregations of the family's supported denomination whose records to seek. The [Curt Witcher interview](https://www.youtube.com/watch?v=uhOTAGepIms) motivates this step. It does not establish which years or places survive, where the schedules are held, or that a listed church's records still exist. A finite church count narrows the search; it does not identify the family's congregation.
4. Search for non-federal censuses between the two federal dates. If no state census is known, investigate municipal, township, county, or other local enumerations. Search library catalogs and finding aids when an online index is absent.
   For Colorado, Florida, Nebraska, New Mexico Territory and Dakota Territory, check the 1885 censuses, taken under an act of 3 March 1879 and paid for in part with federal funds. They are the closest in date to the lost 1890 population schedule. NARA holds Colorado (M158), Florida (M845), Nebraska (M352) and New Mexico Territory (M846). Dakota Territory's schedules were never transferred to NARA: they are at the North Dakota or South Dakota state archives, depending on the part of the territory ([NARA, the 1885 census](https://www.archives.gov/publications/prologue/2008/fall/1885-census.html); [NARA M846](https://www.archives.gov/files/research/census/nonpopulation/m846.pdf)). The State Historical Society of North Dakota holds the northern part ([State Historical Society of North Dakota, archived page](https://web.archive.org/web/20260113231006/https://www.history.nd.gov/archives/gencensus1800.html)).
   Record in each coverage row whom a list was meant to cover, not only its years. Some local lists covered only landowners, adult men for militia, citizens or school-age children. Crow describes Ohio's quadrennial county enumerations as permitted rather than required ([FHF with Amy Johnson Crow](https://www.youtube.com/watch?v=CjjD9mI_dY8)); verify the applicable law and surviving series for the county and year. For a voter list, establish who could register from the law in force at that place and date. Do not assume women were excluded before 1920 ([Lisson](https://www.youtube.com/watch?v=jgLVRtRRheM), [Cochran](https://www.youtube.com/watch?v=NmtuDJBE5eQ)). [Allen's Pennsylvania periods](https://www.youtube.com/watch?v=27z3ekBQ4qk) are not adopted as verified rules. Search registers or poll lists, which name individuals, not election returns, which name candidates, and log browses of unindexed county volumes ([Allen](https://www.youtube.com/watch?v=QSyyFuZWsA0), [California register](https://www.youtube.com/watch?v=uHn2P2ZmpyY), [Barker](https://www.youtube.com/watch?v=hWwgeBcsEQI)). A register's age, birthplace or description can separate same-named men. A 'Mrs. [husband]' entry does not say which wife. Assess each list's coverage before reading a missing name: it may fall outside the list's scope, or reflect omission or retrieval failure; it is not by itself evidence of absence.
5. Add dated residence observations to a timeline. Check whether changed county boundaries explain apparently different locations. Search married children separately under supported names.
6. Reconcile the timeline with the 1880 and 1900 households. Record searches that remain incomplete because records were inaccessible, unindexed, illegible, or outside the reviewed coverage.

   Read each state census at its own level of detail before you use it to bridge the gap or test a conflict. New Jersey took a census every ten years from 1855 to 1915; several counties are missing from 1855, 1865 and 1875, and 1855 names only heads of household [S160], [S164]. The 1885 and 1895 schedules name each person but give age only in four classes bounded at 5, 20 and 60, and birthplace only as native-born or foreign-born, with the foreign-born sorted into Irish, German and all other nationalities on the 1895 form; neither has a relationship column [S161], [S162], [S163]. MyHeritage's 2025 announcement of its 1885 index nevertheless lists place of birth and relatives in the household among its fields [S158]: treat an indexed birthplace there as the nativity class, and indexed relatives as co-residents, not stated relationships. Record both classes literally, take each class's bounds from the printed heading, and turn an age class into a birth interval with the Recipe 4 formula. Take a named person's birthplace from the 1880 or 1900 federal schedule, or from the 1905 or 1915 state census, which give each person's month and year of birth, birthplace and parents' birthplaces [S163], [S164]; MyHeritage's 2024 announcement of its 1915 index lists date and place of birth [S159].

   Wisconsin’s 1885 and 1895 population schedules name the household head and tally the other members [S165], [S166], [S167]. Their nativity columns include British America, Great Britain and Scandinavia [S168], [S169]. A published comparison assigned the British America and Great Britain tallies from two censuses to one named man, although the columns count whole households [S157]. Transcribe the counts separately. Attribute one to the head only if the household composition leaves no other possible person, and test a disputed birthplace in records that name him.

When building state census coverage, look for collections by state, historical county and year. Compare what Ancestry and FamilySearch list [S507 @2026-12-12] [S508 @2026-12-12]. If a catalog omits the target year or county, check the USGenWeb Census Project inventory and the relevant state or county affiliate for transcription leads [S507 @2026-12-12] [S509 @2026-12-12] [S510 @2026-12-12]. Record each copy's listed years and counties. Limit a catalog miss to that catalog.

For a hit in MyHeritage's 1915 New Jersey State Census, compare the indexed birth and residence details with the schedule. Treat the household relatives described in the collection announcement as leads [S159]. Use the dwelling and family numbers to check who was enumerated together [S164]. The 1915 schedule has no relationship column, so leave kinship open [S163] [S164].

When a suspected marriage falls in the 1890 gap and one spouse may have died before 1900, compare the marriage record with any gravestone inscription naming the other spouse [S480] [S481] [S482]. Enter the marriage date and the inscribed death date as separate observations. Leave the couple's 1890 residence open.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A deceased subject's historical name and any birth-year or locality filters go to FamilySearch's New York State Census search.

Search FamilySearch's New York State Census collections for a deceased subject in 1855, 1865, 1875, 1892, 1905, 1915 or 1925. Check the historical county for the target year before interpreting a miss [S389 @2026-12-11] [S390 @2026-12-11] [S391 @2026-12-11]. For 1825, 1835 and 1845, check survival of county copies and browse the available returns. Some pre-1855 returns are on FamilySearch. Where the online coverage fails, check county holdings and the New York State Library's microfilm listings [S392 @2026-12-11].

Use New York's 1892 state census to test residence in the gap between the 1880 and 1900 federal returns. Enter the observation under 16 February 1892. The return lists individuals without household numbers or relationships. Treat adjacent same-surname entries as leads and seek separate evidence of household membership or kinship. [S389] [S390] [S395]

On New York's 1855 schedule, take the county of birth for a New York-born person as a lead to records in that county. Use the reported time in the city or town to estimate an arrival window for each person. Compare those windows when testing a shared move, and leave the move date and kinship open until other records support them. [S389] [S390] [S393] [S394]

Use New York's 1865 population schedule for reported marital status, number of marriages and the mother's reported child count. Test the counts against dated marriages and documented children. Keep a woman's reported total separate from the children named in her 1865 household. [S389] [S390] [S394] [S396]

On the standard New York state schedules for 1905, 1915 and 1925, extract the relationship to the head, country of birth and citizenship entry for each person. Record marital status as `not_asked`. In 1925, use the separate when-and-where naturalized field to narrow a court-record search. Keep the citizenship answer and the naturalization lead separately. [S389] [S390] [S393] [S394]

For an Alabama county with an 1850 state return, compare it with the 1850 federal return for that county [S389] [S390] [S397]. Record each reference date and any visit date separately. The federal count refers to 1 June 1850 [S410]. If the state entry refers to an earlier date and the later federal browse misses the person, test a move as one explanation and keep omission open.

In the 1866 Alabama state household return, extract the named head and the counts under their printed categories [S398]. Leave the people in those categories unnamed. For competing same-name heads, compare the surrounding named entries with independently identified relatives of each candidate. Use the observed associates to prioritize candidates and verify the link with other records. [S389] [S390]

In the 1900 schedule, pair each child's reported birth month and year with the birthplace on the same line [S295]. When successive births suggest a change of place, use their dates to bracket a possible household move. Test that window against dated residence evidence from both places [S293].

If the parent's own roster gives no birth sequence, compare the birthplaces and dates of grandchildren in married children's separate 1900 households. Pair each reported birth date and place on the child's own line [S295]. Use the latest supported birth in the former locality and the earliest in the new locality to prioritize years in the destination's deed indexes and tax rolls. If the births come from different branches, test the parent's arrival separately and keep earlier years open until dated evidence places the parent. [S452]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Historical names and any birth-year or locality filters for the state census subject go to MyHeritage's collection search.

For a Kansas household, query the respective 1905, 1915 or 1925 Kansas State Census index on MyHeritage, using the collection names from the available excerpt [S273 @2026-12-11] and the provider's listing [S274 @2026-12-11]. Take age, birthplace and residence from the schedule. Treat the 1905 and 1915 family grouping as co-residence and leave kinship open. On the 1925 return, transcribe each stated relationship to the head separately from household membership. [S275 @2026-12-11]

On the 1905 Kansas schedule, transcribe `Where from to Kansas` under the person it describes and keep it separate from birthplace [S433]. Use Elder's comparison from the available excerpt [S432] to test whether that place agrees with the intended destination when the immigration record names one [S434]. If they agree at state level, use the state as a lead to dated evidence of residence. Leave the town and intervening stops open.

For a Massachusetts household in 1855, query MyHeritage's 1855 Massachusetts State Census, using the collection name from the available excerpt [S273 @2026-12-11] and the provider's catalog [S276 @2026-12-11]. Take age and birthplace from the schedule, and use the dwelling and family numbers to delimit the roster at the recorded locality. Keep the index's suggested relatives as co-residents pending kinship evidence. If the index fails, use the county and municipality to locate the register in series SC1/213X. [S277 @2026-12-11] [S278 @2026-12-11]

For a Massachusetts household between the 1860 and 1870 federal counts, search MyHeritage's 1865 Massachusetts State Census index [S280 @2026-12-11] [S281 @2026-12-11]. Use 1 May 1865 as the reference date. Take age, birthplace and residence from the schedule and trace co-residents by dwelling and family number. Leave the index's suggested relationships unconfirmed. [S282 @2026-12-11] If the index misses, locate the register by county and municipality in Massachusetts Archives series SC1/214X. [S278 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The deceased household member's historical name and any birth-year or locality filters go to Ancestry's state census search.

For a New York City household between federal counts, search Ancestry's New York State Census for 1905, 1915 or 1925 under a deceased household member's historical name, following the suggestion from the available excerpt [S378 @2026-12-11] [S379 @2026-12-11]. Log the street, house number, roster and each stated relationship to the head from the state schedule under its own reference date. [S379 @2026-12-11] [S380 @2026-12-11] [S381 @2026-12-11]

For 1905, log Queens and Richmond as outside Ancestry's collection coverage. Search the area that later became Bronx County under New York County. [S379 @2026-12-11]

For a deceased member of a Pennsylvania household, search Ancestry's *Pennsylvania, U.S., Septennial Census, 1779-1863*, following Childs's suggestion [S448 @2026-12-12] [S449 @2026-12-12]. If the search misses, check the target county and enumeration year in the Pennsylvania State Archives' RG-07 finding aid and look for a county-held copy [S449 @2026-12-12]. Few returns survive [S449 @2026-12-12]. Log a missing return as a coverage gap and leave the person's residence unresolved.

If the 1850 federal search misses a Texas family with school-age children, check the 1854–1855 scholastic returns for the county, following advice from the available excerpt [S252]. For Tarrant County, look for Gifford White's *Supplement to Texas Scholastics 1854–1855: Smith and Tarrant Counties*. Use the count's own locality and date, and keep the federal search outcome separate. [S253] [S254]

In Sonoma County, look up the surname in the alphabetical *Sonoma County, California Reconstructed 1890 Census*, the compilation identified from the available excerpt [S257] [S258]. Follow the entry's supporting record where identifiable. Add its actual date to the timeline and leave an undated entry as a lead.

In Harford County, Maryland, choose Henry C. Peden Jr.'s A–J or K–Z volume of *1890 Reconstructed Census of Harford County, Maryland* by the surname form being searched. Try known maiden and married forms, following advice from the available excerpt [S259], and use the directory to identify candidate churches or organizations. Trace each entry back to its own record before assigning a date or family link. [S260] [S261]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Any historical search terms entered for the 1890 census subject go to MyHeritage's collection search.

Search MyHeritage's Idaho, Reconstructed Census, 1890 for the household. Use its residence and spouse fields as leads. Follow the cited underlying record and put the date and place it actually records in the timeline. The reconstruction draws on records dated 1885–1894. Keep the original date unresolved when the cited record is unavailable. [S235 @2026-11-22] [S236 @2026-11-22]

Search MyHeritage's 1890 New York Police Census and check the address, name, age and sex against the municipal return. If a name search fails, use the known address to identify the assembly and election districts, then check whether that book survives before browsing it. Enter the result as an independent city enumeration taken in 1890. Record relationships as unresolved unless supported elsewhere. [S237 @2026-11-22] [S238 @2026-11-22] [S239 @2026-11-22] [S240 @2026-11-22]

For a locality in Oklahoma Territory, add MyHeritage's **1890 Oklahoma Territorial Census** to the coverage table as a separate enumeration. Use the index's name, age, birthplace and residence as leads to the corresponding schedule. Record National Archives microfilm publication M1811 as the original-series locator and take the locality from the schedule heading, which can leave the county blank. [S182 @2026-11-18] [S183 @2026-11-18] [S184 @2026-11-18]

**Output:** A table of record type, jurisdiction, actual years, repository, access status, search performed, and result; plus a dated family timeline.

**Checkpoint:** A missing federal census does not imply a record-free decade. A directory can provide residence evidence without listing every household member, and a veterans' schedule is not a replacement population census.

**Example prompt:** “Using these two households and collection descriptions, create an 1880–1900 coverage plan. Distinguish records searched, records known but inaccessible, and records whose survival has not been established.”

**Method origin:** Sara Cochran discusses fragments, veterans, school censuses, directories, family reconstruction, and boundary changes. James Tanner demonstrates state and local census discovery and library searches. [S20](https://www.youtube.com/watch?v=NmtuDJBE5eQ), [S21](https://www.youtube.com/watch?v=DYAVc-ih68g)

On the 1890 veterans schedule, the line number repeats on the lower half of the page [H5]. If the entry names a widow, the lower line gives her present post-office address. A veteran with several enlistments can occupy more than one space [H6], [S76].

If a veteran may have moved around 1890, compare the supported move window with 1 June 1890, the reference date for the special veterans count [S514 @2026-12-12]. Use the county check from the available excerpt [S512 @2026-12-12] to check M123 coverage for both the origin and destination counties [S513 @2026-12-12]. Log a missing schedule as a coverage gap. Keep both residences possible if the move window spans the reference date.

If the enlistment surname yields no 1890 veterans entry, check surviving local schedule images for the documented civilian surname, using Scott's comparison from the available excerpt [S512]. Check the remarks for an enlistment alias and compare unit and service dates with military records before linking the names. The instructions placed the veteran's lawful name before an enlistment alias [S515].

If the disability field on a linked 1890 veterans entry is blank, keep it blank. Use the discrepancy from the available excerpt [S512] to test an injury or disability discharge against available compiled service and pension records [S516]. Keep each statement with the record that supplies it.

## 6. Extract the informant, supplementary answers and enumerator notes

**Use when:** A standard index or household crop seems to contain too little information.

**Inputs:** The full population schedule sheet, household line numbers, and adjacent images where an entry continues.

1. Read the whole sheet, including the top, bottom, margins, and any continuation. Record the form and printed headings actually present.
   A surname may be copied from the head ([S61]). An alphabetical run under an institution heading suggests an official's list ([S27]). Compare the enumerator's letter forms before calling a spelling an error ([S59]). A 1950 transient marked REG was copied from a lodging register ([S29]).
2. For 1940, look for a circled X after a household member's name in column 7 ([S29], [S58], [S191], [S34]). The instructions identify that person as the household informant; information from someone outside the household should instead have that person's name in the left margin opposite the household. Preserve the actual mark or note and its locator, and record the marked person, or the written-in outside informant such as a neighbour, as the household informant. If neither is legible or present, leave the informant unknown rather than assume the household head. The mark identifies the informant; it does not establish who supplied every answer or whether they knew each fact firsthand. [S74, H2] Compare the stated relationship with the relationship to the head that the form asked for. A daughter answering for her mother may be describing their own relationship [S60].
3. For each household member, check whether the line is designated for supplementary questions. Match the person to the supplementary section by its printed line number.
4. Transcribe each answer with the question it answers. Do not apply a supplementary answer to every person in the household.
5. Resolve note numbers and written line references. A written reference such as “L 24” may have no number on the entry itself; a note number may sit over a caret beside the supplementary line, before a name, or inside the answer it qualifies, such as the age. Attach a note to the indicated entry or field. Notes can explain revisions, a doubted age and who gave it, employment details, visitors with no other residence whose lines belong after an earlier household, or why an entry was struck through, such as a death and its month [S8]. Keep a disputed answer beside the note's alternative.
6. Keep blanks, unreadable text, questions not asked, and explicit negative answers distinct. Record uncertainty about the note's subject instead of assigning it by proximity.

**Compare a disputed letter with the 1900 birth-month entry.** On the matched schedule line, look under the birth heading for the first division of column 7. The instructions put the month name or abbreviation in the first division and the year in the second [S555]. Use a legible month to test the disputed letter only when it was written in the same hand and supplies a comparable letter form. Record the sheet and line. Leave the proposed reading unresolved when the line, hand or letter cannot be matched.

In column 7 of the 1940 population schedule, read `Ab` after a name as a temporarily absent member counted at the usual residence, following the reading from the available excerpt [S399] [S406]. Keep the mark with that person's name. Leave the reason and the person's location during the absence unresolved.

When the 1940 schedule lists a widow as `Cousin` in column 8, preserve the relationship as reported to the head [S109]. Test the connection through her late spouse using the method from the available excerpt [S537]. Identify the spouse from available death and marriage records, then compare his family's documented relationships with the household head's. Leave the path and degree of cousinship open until supported by the records.

In column 30 of the 1910 population schedule, read `CA` as a reported Confederate Army survivor. Keep any added check mark separate from the letters and leave its purpose open unless a key or other evidence establishes it. [S389] [S390] [S407]

On a 1930 line marked `Yes` in column 30, use column 31 to select the conflict or expedition to investigate. Read `WW` as World War I, `Sp` as the Spanish-American War, `Civ` as the Civil War, `Phil` as the Philippine Insurrection, `Box` as the Boxer Rebellion and `Mex` as the Mexican Expedition. Keep the conflict unresolved when the code is missing. A `No` leaves peacetime service open. [S399, reading from the available excerpt] [S407] [S412]

On 1950 Form P1, look for notes just below the heading and just above the supplementary questions. Read both notes areas when both are present. [S8] [S340] [S172]

Follow the line named in a 1950 retirement note even when the occupation cell is blank. Record a future retirement as a reported plan and leave the actual retirement date open. [S8] [S340]

When a 1950 note says temporary visitors had no usual residence elsewhere, preserve that explanation and record the address as the place where they were counted. The instructions called for including those visitors with the household. Leave the length of their stay open. [S8] [S172]

To apply a 1950 placement note, find its marker beside the first name in the displaced block. Match the block's headcount to the note and compare its address with the address at the destination line. Use the dwelling serial when present to distinguish units at the same address. Keep the printed line locators and put the names in the indicated order in the reconstructed roster when the placement is supported. [S8] [S172]

To identify who took the census, read the heading on the actual household sheet [S325]. On 1950 Form P1, take the enumerator's name from item g at the upper right and attribute any `Checked by` signature in item h to the crew leader [S328] [S172]. On the 1940 population schedule, look for the `Enumerator` line by the enumeration date [S329]. Follow the labels on the year's own form when looking for an earlier signature.

On an 1850 free-population image, compare handwriting across sheets and check the dwelling and family numbering for signs that the roster follows the apparent visit sequence [S450] [S91]. Check the manuscript or film description to identify which return was imaged. The 1850 act required the original return to go to the county court clerk and two copies to go to the marshal [S451]. Leave the copy unidentified if the only clues are a matching hand and orderly numbering.

When evidence establishes that the 1850 enumerator visited the dwelling, record its observed location as firsthand information for the visit date [S450] [S451]. Record each named person's usual residence on 1 June as reported unless the evidence establishes firsthand knowledge for that person. The schedule included temporarily absent residents [S91].

On a 1950 Form P12A, P12B or P12C from a self-enumeration district in Ingham or Livingston County, Michigan, or Franklin County, Ohio, attribute the entries to a household member. Leave the writer's identity open unless the form identifies them. Check the district as well as the form number, because enumerators filled out household forms in other test districts in Michigan and Ohio. [S18] [S154]

For a pre-1940 return, leave the informant unknown unless the record identifies one. When an age, name or other detail conflicts with a signed or first-person source, keep an outside informant such as a neighbor open as a possible explanation. The head's name alone supplies no attribution. [S221] [S234]

If `No` in 1900 column 24 conflicts with independent evidence that the census interview was
conducted in English, check whether that evidence identifies who answered. For a boarder or
lodger, the instructions allowed the woman keeping the household to supply missing details on
a follow-up visit. Record proxy reporting as a possibility and keep the respondent and interview
language unresolved unless there is evidence for each. [S108]

When a 1920 boarder's recorded age or birthplace conflicts with other evidence, consider that the boarding-house keeper may have answered [S470]. The instructions allowed another person to supply an absent resident's details [S219]. Preserve the conflicting answers and test the match against a dated record in which the boarder supplied the information. Leave the census informant unknown unless identified.

For 1950 Form P1, use the person marked **Head** even when a husband is present elsewhere in the roster. The dwelling fields are usually entered on the head's line. Leave the informant unknown unless an entry identifies one. Read item 7 surname first, follow a surname dash to the preceding entry within the household, and use the form's listing order when the household continues over a page. Trace item 8 to the stated referent. A lodger's wife is related to the lodger, and an institutional label such as `Patient` describes the person's position at the institution. [S170] [S172]

**Read each 1950 relationship against its own referent.** When two Form P1 lines identify the head’s spouse and the head’s child, confirm that both item 8 answers refer to the same head and record each answer and line separately [S154]. Look for an independent record that identifies the spouse’s relationship to the child before assigning parentage. Preserve any different referent the schedule actually names.

In 1950 item 7, transcribe each initial where it appears. The instructions called for a full given name and a middle initial if the person had one, with a first initial and a spelled-out middle name when that was the person's usual form [S172]. Leave any unrecorded name component unresolved. [S279]

For a live-in employee on a 1950 roster, as in the example from the available excerpt [S272], preserve the person's reported role in item 8, such as `Maid`. Record a label such as `Maid's daughter` as a relationship to the employee. [S172]

Keep `Lodger` as written in item 8 and test whether the person is related to another resident, such as the head's son-in-law. The label describes the person's relationship to the head. [S201] [S110]

When a family appears among the lodgers at a 1950 apartment address [S210], follow item 3's dwelling serial within the district, including a repeated serial marked `Cont.` after intervening households. Keep distinct serials at that address as separate enumerated units. Leave the rental arrangement unresolved when item 8 supplies only `Lodger`. [S172]

Trace a recorded boarder, roomer or lodger through other households and records to test ties to the head as well as to other residents [S220, advice from the available excerpt]. A mother's sons from an earlier marriage can appear as boarders in her household. [S221]

If an 1850 boarding-house roster lists workers only as `laborer`, compare their answers with the occupations recorded elsewhere in the township [S91] [S519] [S520]. Where dated local evidence points to railroad work, follow it as an employment lead. Keep `laborer` as written and leave the employer open.

When a 1910 return records a person as a hired hand, preserve the label in the field where it appears [S467]. Read the relationship in column 4 with respect to the head [S468]. Test possible kinship with other residents as well as with the head. Compare the worker's name and age with the proposed relative's earlier family roster, and check where that family lived. Leave the kinship provisional while the two returns only suggest a match. [S467]

For a 1910 boarder, read occupation in column 18 and industry in column 19 [S428]. If the entries point to railroad work, use the boarding locality as a work lead even when the family appears in another town [S424] [S425]. On period maps, trace the rail lines and branches serving that locality to the mines, mills or other industrial sites they reached [S426] [S427]. Record each candidate railroad and site with the map's date. Check that the line was operating in 1910 and leave the employer and work location open until records tie the worker to them.

When an obituary names an employer for a person listed at a lodging address in 1940, compare the work described with the occupation and industry in columns 28 and 29 [S109] [S528]. Compare the period addresses of the lodging and workplace on a street or fire-insurance map to test whether a walk was plausible [S528] [S302]. Use agreement as an employment lead and leave the actual commute and the employer at the time of the census open until separately supported.

When a railroad worker in a 1910 family roster is also a candidate on a boarding roster in another town, compare occupation and industry on both lines [S478] [S428]. Weigh a matching combination alongside the ages, birthplaces and dated work evidence before splitting the entries into two people or accepting a duplicate enumeration.

Use the date of the enumerator's call to interpret the 1950 age in item 11. The heading dates the start of the sheet, which may cover more than one visit. For anyone at least a year old, read age in completed years. For an infant under one, transcribe the month as a birth month and retain any uncertainty about the year. [S170] [S172]

Keep `Ireland` and `Northern Ireland` distinct in 1950 item 13. In item 14 for the foreign-born, read `Yes` as reported citizenship through final papers or a parent's naturalization. `No` includes a person with first papers only and a person who never filed. Read `AP` as born to American parents abroad or at sea. Let the recorded answer guide the next search without assuming everyone marked `Yes` filed in their own name. [S170] [S172]

When comparing jobs in 1920 and 1930, extract occupation and industry separately. Read columns 26–27 in 1920 and 25–26 in 1930. If a trade stays the same but the industry changes, carry each work setting into the next search and leave the employer and exact change date open. A musician can keep that occupation and move from an orchestra to a theatre. [S241] [S148] [H1]

In 1930, record occupation in column 25 separately from the at-work answer in column 28. For a person with a reported occupation, read column 28 against the day before the enumerator's call or the last regular working day if that day was a holiday or day off. A worker could hold a job while temporarily absent, so keep job status open when column 28 says `No`. An occupation could be the usual trade or last regular job. [S13] [H1]

Record the reported occupation from 1900 column 19. Read column 20 as months or parts of months without any gainful work from 1 June 1899 through 31 May 1900. Read `12` as no gainful work that year, even when column 19 names a customary trade. Keep a blank distinct from a recorded zero [S377]. Leave the named job's start date and duration open when these columns are the only work evidence [S375, example from the available excerpt] [S377].

In 1940, read column 14 for the highest grade completed. Read `H-3` as the third year of high school completed. Keep column 13's attendance or enrollment at any point since 1 March 1940 separate [S376]. If the records supply only the grade and an occupation, leave the school-leaving date and the transition to work unresolved [S375, example from the available excerpt] [S376].

Column 13 of the 1860 free-population schedule covers free people over age 20 [S316]. For a person recorded as 20 or younger, mark a blank `not_asked` and leave reading and writing ability unknown. Check another return in which the person was eligible for the literacy inquiry [S501, advice from the available excerpt].

Compare reading and writing separately across returns for the same person. In 1870 columns 16–17 and 1880 columns 22–23, a mark records inability [S297] [S103]. In 1900, keep the reading and writing answers in columns 22–23 separate from the speaking answer in column 24. For someone aged ten or older, a `No` in column 24 records reported inability to speak English. A blank there for a child under ten is `not_asked` [S108]. For each skill, bracket a change in reported ability between the last comparable report of inability and the first subsequent report of ability [S349]. Keep a blank or out-of-scope answer out of the bounds and leave when or how the person learned unresolved.

For an own-account entry [S268, advice from the available excerpt], read `OA` in 1910 column 20 and 1920 column 28 and `O` in 1930 column 27 as self-employment without hired help in the reported business [S85] [S219] [H1]. Read `OA` in 1940 column 30 the same way, allowing for unpaid family help [S109]. In 1950, leave hiring unresolved when item 20c gives `O`, which also covers operators who hired workers [S172] [S269].

For 1950 items 15–20c, first check that the person was at least 14. Use the Sunday-through-Saturday calendar week before the week of the interview. In item 15, read `Wk` as qualifying paid work, work in one's own business or unpaid work in a relative's household business or farm. Read `H` as keeping one's own house, `U` as unable to work under the census definition, and `Ot` as other activity. An eligible institution resident marked `Inmate` skips the remaining employment items. After `H` or `Ot`, read item 16 for at least one hour of qualifying work, including unpaid family work. A `No` there leads to job-seeking in item 17. A `No` in item 17 leads to item 18, where `Yes` indicates a job or business despite no work that week. Record the hours in item 19 after `Wk` or `Yes` in item 16. Apply these conditions before assigning any blank. [S170] [S172]

Read 1950 items 20a–20c as the occupation, industry and class of a single job. Check items 15–18 to determine whether it was work done that week, a job held despite an absence or the last job of a job seeker. In 20c, `P` is private employment, `G` government employment, `O` one's own business or practice, and `NP` unpaid work in the operation of a relative's household farm or business. [S170] [S172]

For someone who worked multiple jobs in the 1950 reference week, read item 19 as hours across all jobs and items 20a–20c as the job with the most hours that week [S110]. Keep independently documented jobs alongside the reported occupation. If job or industry entries appear to be on the wrong spouse's line, preserve both lines as written and leave any reassignment of hours unresolved until evidence identifies whose hours they were. [S354]

For a 1950 hotel, YMCA, camp or similar entry, read heading e for the establishment's name, type and covered line range. Check that range against the person line. Special transient enumeration on 11 April covered places such as hotels, YMCAs and tourist courts, and the 13 April operation covered sites such as missions and cheap lodging houses. Test a guest's usual residence separately before using a lodging entry as residence evidence. [S170] [S172] [S177]

**Output:** A person-linked extraction containing question, literal answer, sheet/line, supplement or note reference, any identified informant with the mark/note locator, interpretation, and uncertainty.

**Checkpoint:** Read the sample marks printed on the actual sheet. A 1950 household member on line 4 had supplementary answers even though other versions of the schedule used different lines [S19], [S110]. Look for a linked note before interpreting a crossed-out entry [S8].

When an identified WPA or CCC connection accompanies a 1940 emergency-work entry,
follow it to civilian personnel or application records. Preserve the entry's reference
week; a generic yes or program names printed in the question do not identify a program.
[Family Locket's discussion](https://www.youtube.com/watch?v=YSF4GCv61kg) [S72] points to
WPA and CCC records at NARA in St. Louis. Use that historical pointer to find the identified
program's current series, custodian and request guide before requesting. Leave other or
unknown programs unresolved; no NYA route is supplied here. CCC files may name camps;
civilian service is not military service.

On either side of the standard 1940 population schedule, match the person's line to one of that side's two designated sample lines. Read the bottom section for that line, including any parental birthplace, veteran, Social Security or Railroad Retirement answers. Record a nonsample blank as `not_asked` and check the printed line numbers again on the reverse. [S231] [S232] [S246]

When looking for the fields named in the episode [S399, field list from the available excerpt], start with the 1940 sample lines. On a matched sample line, read parental birthplaces in columns 36–37, the reported childhood home language in column 38, and veteran or dependent information in columns 39–41. Read age at first marriage in column 49 for a sampled woman reported as married, widowed or divorced [S406]. For a reported immigration year, use an earlier return such as 1930 column 22. Keep that year separate from the 1940 citizenship answer [S406] [S351].

When the target is off the designated sample lines, follow the suggestion from the available excerpt [S347] and check those lines for a known relative or relevant associate on that sheet. In 1940, for example, a sampled sibling's parental birthplace answers can supply leads about a parent documented for both siblings [S245]. Cite the sibling's own line and keep the target's sample answers `not_asked`.

For a 1940 sample line marked `Yes` in column 39, establish whether the entry refers to the person as a veteran or to a wife, widow or child under 18 of a veteran. On the child's line, read column 40 for whether the veteran father was reported dead. Assign the column 41 service code to the identified veteran and read `R` as peacetime service only [S309]. Use the attributed code to choose a military-record search [S306].

In 1940, assign columns 32 and 33 to calendar year 1939. Keep the wage or salary amount separate from the yes-or-no answer about other income of at least $50. Record 1940 as the enumeration year and use 1939 when comparing reported earnings with other years. [S244] [S245] [S246]

In 1950, match each supplementary answer to its tier before you read a blank. Items 21 to 33, such as residence a year ago, parents' birthplaces, schooling and veteran status, were asked of the six people on each sheet's sample lines; items 34 to 38, including 'married more than once' and the number of children ever borne, only of the person on the last sample line [S110], [S154]. A blank for anyone else is `not_asked`. The children count leaves out stillbirths, adopted children and the woman's stepchildren, and includes children of earlier marriages, children who had died and children living elsewhere; the enumerator told her about adopted children only if she asked [S110], [S111]. The housing questions on the back of the sheets were not microfilmed, and the paper schedules were destroyed in 1961–1963, so no household's housing answers survive [S118], [S111].

For a 1950 sample line, read items 21–24 in order. A `Yes` for the same house in item 21 skips the farm and county questions, and can cover a move between apartments in the same building. A `No` opens both the farm question in 22 and the same-county question in 23. After `No` in 23, read 24a and 24b together for the prior county and state, or 24b alone for a foreign country. Use usual residence one year before the interview. For infants under one, expect the age notation in 24a and the neighboring residence fields blank. [S170] [S172]

In 1950, pair the highest grade attended in item 26 with the completion answer in item 27. Read `S12` in item 26 as twelfth grade or its high-school equivalent. The instructions also used `S12` for post-graduation high-school courses when the person had yet to attend regular college [S110]. Use Russell's example from the available excerpt [S536] to keep a `Yes` in item 27 as reported completion. When completion matters, check available school records for evidence of grade completion or graduation. Read a `Yes` in item 28 as regular-school attendance or enrollment since 1 February 1950. People aged 30 and over have an age-category box in place of the attendance response. [S170] [S172]

For 1950 sample items 29–33, check that the person was at least 14. Expect item 29 only after `Yes` in item 17 and read it as continuous weeks of job-seeking through the preceding Saturday. Item 30 covers weeks of qualifying work in calendar 1949, including weeks with any work or a paid absence. Extract 1949 income in 31a–31c as gross wages, net income from a business, farm or practice, and other money income. For a sampled family head, including a lodger with relatives in the household, item 32 gives the combined amounts for other relatives living there. Add the head's item 31 figures by category for a family total when the entries permit it. For item 33, check all three military-service responses for a sampled male at least 14 before interpreting a blank. [S170] [S172]

Use items 34–38 only for the last designated 1950 sample line and only when the person was at least 14. If item 30 records weeks worked in 1949 and item 20 is empty, use the check in item 34 to follow the occupation, industry and class of worker into 35a–35c. These describe the last job, which could have begun in 1950. [S170] [S172]

For 1950 housing context, use the Census Bureau's published aggregates. For a baby born during January–March 1950, look for the named entry on the population schedule because the separate Infant Card was destroyed. For a person who filled out an Individual Census Report, start with the population schedule where the answers were usually copied. Some individual reports survive among the population images. [S170 @2026-11-18] [S118 @2026-11-18] [S178 @2026-11-18] [S190 @2026-11-18]

For a 1950 Indian Reservation Schedule (Form P8) hit, read the image for the household fields highlighted in MyHeritage's announcement [S283] [S284]. Record the state, county, reservation, enumeration district, dwelling serial and agriculture questionnaire number as written. Take the dwelling's house and floor construction from items j and k of P8 itself. Use the state, county and district to locate Form P1, then follow each person's copied sheet and line. Retain both locators. Keep all six reading, writing and speaking responses separate, three for English and three for any other language. Distinguish attendance from participation in the 1949 ceremonies. [S285]

When a lettered **Leave Blank** column on the 1950 sheet contains a code, record it separately as a Bureau coding entry added after enumeration. Use it to clarify an unclear answer on the same line and retain the original wording or legibility gap. [S170] [S179]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Only the selected historical census code goes to the One-Step lookup. Keep the person's name, image and record locator local.

Enter only the needed code in the 1950 One-Step lookup that matches its lettered column. For column C, choose the separate occupation and industry decoder. Leave an unresolved code literal when the applicable table, such as the miscellaneous lookup's column H, supplies no key. [S170 @2026-11-18] [S180 @2026-11-18] [S181 @2026-11-18]

Read a territory's 1950 schedule by its own form. Alaska's omitted the sample lines and asked many of the sample questions of everyone; the forms for American Samoa and Guam were shorter and had no sample questions; the Virgin Islands schedule had none; and Puerto Rico's was printed in Spanish [S151], [S111]. On a form without sample questions, a missing sample answer is `not_asked`.

Read a 1950 Puerto Rico entry against the Spanish Form P93, `Censo de Población y Viviendas`. If a heading is unclear, match it to the same item in the English translation of P93 and retain the Spanish wording beside the reading. Use P93's numbering for the locator. [S242] [S243]

**Example prompt:** “Extract this household, its marked supplementary questions, and every linked note. Preserve the person-to-line mapping and distinguish blank, unreadable, not asked, and explicit no.”

Match the printed line numbers above and below the 1940 roster [S7]. On a 1950 sheet check for a note number beside the supplementary line, beside the name or inside a field such as age. A note can qualify that particular answer [S8].

For the 1940 informant, paragraph 446 specifies a circled X for a household respondent and a name in the left margin for someone outside the household [H2], [S74].

## 7. Turn census marriage and child fields into targeted searches

**Use when:** You need a birth or marriage period, missing children, or evidence that a household combines more than one family.

**Inputs:** Full household images from multiple censuses, literal relationship fields, reported marriage duration or status, and children-born/children-living fields where present. For 1880, retain the birth-month and recent-marriage fields. For 1930, retain each person's reported age and age at first marriage separately.

1. Extract the reported fields without normalizing discrepancies. Include relationships to the head exactly as recorded. A list of co-residents in an 1850 or 1860 population schedule does not supply the relationship column introduced in 1880.

   For 1880, preserve column 7's birth-month entry and column 12's marriage mark, alongside the person's marital-status fields. The census year ran from 1 June 1879 through 31 May 1880. If the entry follows those instructions, June–December birth months suggest 1879 and January–May suggest 1880. Treat an affirmative marriage mark as a lead to that window, not an exact date or an identified spouse. Column 12 applied to married, widowed or divorced people; do not assume the mark dates a first marriage or the union shown in the household. Keep derived leads separate from literal answers and investigate conflicts. A blank does not establish that the person never married. [S75, H3]

   Read the earlier fields the same way. The 1850 and 1860 schedules mark each person married within the year before 1 June, and the 1870 schedule gives the month of a birth or a marriage within the year [S106], [S107], [S142]. Use such a month as a dated lead where no vital record survives, not as a vital record [S141]. For an identified married couple, an unmarked 1850 marriage field can suggest a wedding before 1 June 1849 if the instruction was followed. An empty child roster does not narrow the interval to just before that date: children might have died or lived elsewhere [S143]. The 1900 schedule gives every person's month and year of birth [S108], [S105].

   Before 1880 the schedule states no relationships; the 1850 instructions listed the parents, then the children from the oldest at home to the youngest, then other inmates, lodgers, boarders, laborers and servants [S106]. Treat a person out of age order among the children, or an older one listed after them, as a lead to test in other records: a married child with a spouse, another relative, someone who had moved back or did not really live there, or an enumerator's error [S144].

   For a marriage search, take the census clues from the printed questions for that year [S502]. Mark general marital status `not_asked` on the 1870 population schedule, where column 14 covers only marriages within the year [S455]. In 1880, record relationship to the head from column 8 and marital status from columns 9–11 separately [S456]. On a surviving 1890 population return, use its printed headings to extract those two answers separately [S503].

2. Derive a marriage-period lead from reported duration. Compare multiple enumerations and retain disagreement. A subtraction such as census year minus reported married years is an approximate search lead, not an exact marriage date.
3. For 1930, use `1930 - (reported age - reported age at first marriage)` only as a first-marriage search lead for that person. Age refers to 1 April 1930; allow for birthday timing and uncertain reported ages. The estimate need not date the union shown in the household. Compare the spouses' leads ([Brady](https://www.youtube.com/watch?v=o6d7Z_W_qhg)): disagreement prompts prior-marriage or reporting-error checks, while agreement does not prove they first married each other. Column 15 applied only to people recorded as married in column 14, so a blank does not establish that the person never married. [S73, H1]
4. Inspect indications of previous marriages using the relevant form headings and instructions. Do not assume every duration or child count refers only to the couple shown together.
   Test the reported marriage duration, or the 1930 age at first marriage, against the known marriage date and the children's ages. A child born before the derived period, or a first-marriage age that predates the known wedding, is an earlier-marriage lead ([Grant 1930](https://www.youtube.com/watch?v=Dtl6pnXMiEY), [BYU 1900](https://www.youtube.com/watch?v=cZZ2IbQSyPc)). Read a 1910 code such as M2 as a second or later marriage, not necessarily the second ([Lisson](https://www.youtube.com/watch?v=7kVPg63qM2g)). Households can give stepchildren the current surname, so check birth registrations under that surname, then under the mother's earlier married surname ([Grant 1911](https://www.youtube.com/watch?v=S7NX-GnX4UU)). These are approximate leads. Ages and durations can be misreported, and parentage needs the registrations or other records.
5. Where both child counts are legible, calculate `reported children born minus reported children living`. Treat the result as a reported difference requiring investigation. Do not create named deceased children from it. A living child absent from the household may be living elsewhere.

   Adapt [Robyn N. Smith's child-count comparison](https://reclaimingkin.com/two-men-become-one-identity/)
   to test a one-child/two-child hypothesis: when two names may denote one child or two,
   build a separate child roster for each hypothesis. Record each documented child once
   per roster, its maternal-link evidence and whether it was alive on each census reference
   date; leave unknown links or survival unresolved. Compare each roster's required
   born/living totals with the mother's literal reported counts. Apply the
   [1900 question definitions, paragraphs 136–137](https://www.census.gov/programs-surveys/decennial-census/technical-documentation/questionnaires/1900/1900-instructions.html)
   and [1910 definitions, paragraphs 116–117](https://www.census.gov/programs-surveys/decennial-census/technical-documentation/questionnaires/1910/1910-instructions.html):
   these concern her own lifetime children, including living children elsewhere. Log the
   discrepancy and the maternal link, birth, death or census answer to check. Counts alone
   do not merge names or exclude a child; pass both hypotheses and linked observations to
   [evidence and proof judgment](evidence-proof-judgment.md). [S77, H7, H8]

   Record 'widowed' or 'single' as the reported status, not proof that a spouse died or never existed. A Census Bureau marriage-and-divorce report quoted by [S64] says divorced people often reported themselves as single or widowed. [S65] keeps divorce, desertion or bigamy open when there is no death record. Search for the spouse as a living person, including in that spouse's parents' household with any missing children, then for divorce records in the relevant jurisdiction. Do not derive a death date from the census year. Neither source shows how common misreporting was.
6. Search for missing people through surrounding households, marriages, deaths, cemetery records, probate, and other suitable records. Compare the resulting candidates with the original households.
7. Store literal statement, calculation, proposed event, and supporting record in separate fields. Keep immigration and naturalization statements as leads to the relevant documentary records rather than exact events established by the census alone.
   Extract the language or mother tongue separately from the stated country of birth. In a multinational state, a language such as Magyar can suggest further regions and record languages to investigate [S66], [S194], [S67]. Compare the community, religion and historical boundaries before proposing a birthplace.

In the 1900 Soundex key, `ML` means mother-in-law and `Sml` means stepmother-in-law. Keep the
card code separate from the wording in column 4 of the general population schedule. Read that
relationship from the perspective of the listed head. If the woman may be the mother or
stepmother of the head’s spouse, compare a record naming the spouse’s parents with records of
the relevant marriages before assigning the link. Include prior spouses in the check when the
head remarried. [S108] [S553]

**Read the 1900 head designation and marital status separately.** Identify the person marked `Head` in column 4. The instructions allow a widow or an unmarried person of either sex to be the head. On that same line, transcribe the reported marital condition from column 9 using the instructions’ codes, `S` for single, `M` for married, `Wd` for widowed and `D` for divorced [S555]. Leave either field unresolved if it cannot be read. Use other records to corroborate a relationship or reported status.

On an 1880 return with multiple `Wife` entries in one household, keep each designation on its own line [S415]. Read a bare `Daughter` in column 8 as a relationship to the head [S317]. Assign a daughter to a particular mother only when a record supports that link. Leave maternity open when the roster order supplies the only clue.

When a young person on an 1870 farm household roster is listed as a farm laborer, keep live-in employment among the explanations for co-residence [S455] [S544]. Treat the occupation as a work clue and leave both kinship and the employer open.

If a documented child is absent from the mother's 1900 household, check columns 11 and 12 on her line for children born and living [S295]. Use the comparison from the available excerpt [S540] when the return records `1` born and `0` living. If other records identify the child she bore and the total fits the known births, use the answer as evidence that the child died by the census date. Children living elsewhere still counted in column 12 [S295]. Keep the exact death date open.

If a couple's 1930 roster lists no children, check the later roster before dating the start of childbearing [S548]. Use the ages in 1940 column 11 to estimate birth intervals and flag any that could precede 1 April 1930 [S109] [H1]. Compare those estimates with available birth evidence and keep the birth and first-marriage estimates separate. A 1930 absence leaves both the child's existence at the time and the date of the couple's marriage open.

If a later return marks the same husband widowed, use the last record placing his identified wife alive and the later census reference date as the initial limits for a death search. Keep the upper bound provisional until evidence supports both widowhood and which wife died [S454] [S456]. An intervening birth can help prioritize dates if the wife is independently linked to the child. Require separate evidence before attributing her death to childbirth. [S454]

If no marriage record has been located, set a provisional search window from the last dated evidence that one partner was single to the first census supported as showing the two as spouses [S450]. A blank `Married within the year` field on an 1860 return leaves marital status unknown [S316]. Use the estimated birth year of the earliest known child linked to both partners to prioritize years within the window. Keep dates on both sides of that birth in play [S450].

When comparing birth estimates, transcribe the 1900 birth month and year in column 7 separately from the reported age in column 8 [S388] [S108]. Test whether the birth month and year fit the age on 1 June 1900. Keep both answers if they conflict, and log any birth intervals calculated from ages in other censuses as separate estimates. [S388] [S108]

In 1900, use column 10 as the reported duration of the current marriage for a person marked married in column 9. Subtract the duration from 1900 and search for that marriage around the resulting year [S399, method from the available excerpt] [S411]. A recorded `0` points to a marriage from 1 June 1899 through 31 May 1900. Treat a blank for a person outside the question's scope as `not_asked`. [S411]

In 1910, read column 8 on each spouse's line even when both spouses report the same duration [S293]. `M1` reports a first marriage and `M2` reports a second or later marriage. Read column 9 as completed years in that person's current marriage and use the duration to set a search window for that union [S294].

When 1900 and 1910 durations for the same marriage give different years, use both estimates to set an initial search window. If a widow's pension application is available, compare its stated marriage date and place with both estimates [S504]. Keep dates outside the initial window open. In Elder's example, the widow's application placed the marriage before both estimates [S502].

In the 1910 population schedule, column 9 applies only to people recorded as married in column 8 [S294]. If a line marked widowed has a number there, transcribe both entries and flag the conflict. Test the two readings from the available excerpt [S341] by comparing years since the wedding and years the marriage lasted against dated marriage and divorce or death evidence. Leave the figure's meaning unresolved if those records cannot distinguish the readings.

When a remarried father's 1910 roster may combine children of two marriages, compare each child's reported mother's birthplace in column 14 with the documented birthplaces of both women [S305]. Test each proposed maternal link against the child's age, the earlier wife's death date and the timing of the current marriage [S303]. Use the marriage window from column 9 in that comparison and keep maternity provisional until corroborated [S294].

If older children appear after younger children on a 1910 roster, preserve the order and read each person's relationship to the head from column 4. The instructions put children in age order before other residents [S483]. Children of an earlier marriage can appear at the end with labels identifying them as the head's sons and daughters [S480] [S481]. Leave maternity open on roster order alone.

When a widow married a relative of her first husband, keep the first husband as a candidate father even if the children share the later husband's surname [S313]. Compare each child's birth window with both marriage periods and check parentage in records that distinguish the two men.

In an 1850 household, flag children whose recorded surname differs from the married couple's and matches the wife's independently documented birth surname [S318]. Scan the same page for other people with that surname. Use the family numbers and the birthplaces in column 9 to compare the rosters [S91]. Order the children by estimated birth year and compare their birthplaces across households to test whether they fit the same family's movements. Follow a repeated pattern in the woman's and children's birthplaces as an associate lead. Keep parentage open while the pattern rests on the census alone. [S318]

If a newly listed taxpayer shares the subject's surname and you can place that taxpayer in an earlier census, compare the surnames around the taxpayer's earlier household with the proposed birth surname of the subject's wife [S479] [S234]. Log matching households as leads and keep both the proposed birth surname and the taxpayer's link to the subject open.

When nearby 1850 households could contain siblings, put their rosters in adjacent columns with the census locator above each. Use the layout from the available excerpt [S336] and enter each person's recorded name, age and birthplace in that order. Mark matching birthplaces across the rosters [S318] [S337]. Carry the marked entries forward as leads and leave sibling links open.

If column 9 of the 1850 free-population schedule gives a county of birth, transcribe it at the level recorded [S384]. The instructions asked for state, territory or country [S91]. Compare the county entries for co-residents and use a match as a shared-origin lead. Leave kinship open. [S384]

When an adult and child listed together in 1850 could be mother and child, subtract the child's reported age from the adult's to estimate her age at the birth [S359] [S360]. Use comparable age units and check both birth intervals if rounding would affect the assessment [S91]. Keep maternity open even if the ages fit.

When `Widowed` conflicts with other evidence, check the jurisdiction's divorce docket and court minute books for both spouses. Use an entered decree to date the end of the marriage. In one case, local circuit court minutes revealed a divorce despite the census reporting widowhood and the researcher failing to locate the former spouse in that census. [S221]

For an immigrant's origins, read the father's and mother's reported birthplaces separately in the 1880, 1900, 1910, 1920 or 1930 schedule. Compare both with the immigrant's own reported birthplace before narrowing the search for each generation. The 1870 marks indicate foreign birth without naming where. [S206] [S207]

If successive returns give different birthplace labels, test the border explanation from the available excerpt [S350] against the locality and each year's instructions. In 1920 the instructions asked for a province, region or town when the person named prewar Austria-Hungary, Germany, Russia or Turkey [S352]. In 1930 the instructions asked for the country that contained the birthplace at enumeration [S351]. Keep each literal label and check whether both fit the same locality before treating them as an identity conflict.

When an adult's census returns disagree on a parent's birthplace, keep each reported place under the parent it describes, with the return's locator [H3] [S295]. Carry those places as alternatives when testing parents in candidate childhood households. Use the adult's own reported birthplace separately when choosing where to look for those households [S293].

When testing a proposed parent named in the 1850 census, compare that person's birthplace in column 9 [S91] with the corresponding parent's birthplace in the proposed child's 1880 entry [H3]. Record any disagreement with both locators and keep the link open. Seek a record that independently identifies the parent or ties the two people together. [S359] [S360]

When a woman is named in an 1870 roster but missing from the linked 1880 household, compare her birthplace in 1870 column 10 with the mother's birthplace in 1880 column 26 on each proposed child's line [S455] [S545] [S544]. Keep each answer with its own locator and carry different places as separate clues. Leave maternity open unless other evidence links her to each child.

Use a reported duration in the United States to set a passenger-list search window [S306]. In 1900, column 17 gives completed years since arrival and includes a `0` for less than one year. Subtract the duration from 1900 and include the preceding calendar year in the search window. For each foreign-born person with both answers, check whether the year in column 16 falls in the window from that person’s column 17. Keep both readings and flag a conflict on the person’s line if they disagree [S108] [S304]. On a surviving 1890 population return, inquiry 13 asked the number of years of U.S. residence only of foreign-born males aged 21 or over. If the reported residence appears to date from arrival, use the subtraction as an approximate search lead [S307]. Carry the literal answers and estimates separately into [immigration record recovery](usa-immigration-search-recovery.md).

Compare these results across members of the 1900 household. Use agreement to prioritize an
arrival period and keep differing years as separate leads. To test whether they traveled
together, check whether arrival records identify each person on the same voyage. Record the
vessel, port, date and each person’s page and line where available. [S108] [S554]

Compare the 1900 immigration year and the window calculated from reported years in the United States [S304] with the interval suggested by the dates of successive births abroad and then in the United States [S497]. Use that interval as a provisional family arrival window. Check whom each birth places before applying the window to an individual. If the immigration year in 1910 column 15 is hard to read [S483], test each plausible reading against the 1900 answers, the immigration year in 1920 column 13 [S219], and the family arrival window [S497]. Use agreement to prioritize an arrival year for follow-up. Keep the alternatives with the 1910 locator while the image remains ambiguous.

Use the citizenship clues from the available excerpt [S350] with the scope for each year. In 1900, read the immigration year and duration in columns 16–17 for foreign-born people of any age, and read column 18 only for foreign-born men aged 21 or over [S108]. In 1910, read the first arrival year in column 15 for foreign-born people of any age, and apply the same age and sex restriction to column 16 [S85]. In both citizenship columns, read `Al` as alien without first papers, `Pa` as first papers filed, and `Na` as reported naturalized [S108] [S85]. Mark a citizenship blank outside the question's scope `not_asked`.

Column 18 of the 1900 federal census applied to foreign-born males aged 21 or older. For an eligible line marked Al, preserve the census answer and seek the same person's final naturalization record. Flag a conflict if final admission predates 1 June 1900. A declaration or unfinished petition leaves citizenship on that date open; a later grant alone cannot establish citizenship at the census date. [S555]

In 1920 column 14, keep `Al`, `Pa` and `Na` distinct. For a foreign-born man or unmarried woman aged 21 or over, `Al` reports no steps toward citizenship, `Pa` first papers, and `Na` citizenship through final papers or a parent's naturalization before the person turned 21. The instructions assigned a married woman her husband's status and generally assigned a foreign-born child under 21 the parents' status unless the child had filed first papers. Check whose papers the reported status points to before choosing a naturalization search. [S218] [S219]

If a 1920 transcription gives `A` in column 14, read it as alien when the transcription's key defines it that way [S385] [S387]. The enumerator instructions prescribed `Al`. Record the mark on the schedule image separately from the transcription's code [S219].

Read `P` as first papers in a 1920 transcription only when its key defines that code. IPUMS uses `P` for the schedule's `Pa`. Keep the derivative code and the as-written column 14 entry separately, and use first papers as a lead to a declaration of intention. [S389] [S390] [S387] [S219]

If the 1920 naturalization column shows `NR`, preserve the mark and leave citizenship unresolved. Read it as unreported status using the reading from the available excerpt [S350] and the county's census code guide [S353]. Check another return for a reported status.

For a 1920 line marked `Na` in column 14, record the reported year from column 15 as a court-search lead [S306]. The field called for the year of final papers or, where citizenship came through a parent, the year of that parent's naturalization. Use the year to narrow the search under the person whose papers it could date [S308].

For a foreign-born person in 1930, read column 22 as the reported first arrival year and column 23 as reported naturalization status [S351]. Read `Al` as alien without first papers, `Pa` as first papers filed and `Na` as reported naturalized. Apply column 23 to both sexes and all ages, using the codes from the available excerpt [S350] with the instructions for that year [S351].

In 1940, transcribe the reported birthplace in column 15 and the citizenship answer in column 16 separately for a person born abroad or at sea [S109] [S519] [S520]. Use the code list from the available excerpt [S350] with the instructions for that column [S109]. Read `Na` as reported naturalized, `Pa` as first papers filed, `Al` as alien without first papers and `Am Cit` as U.S. citizenship at birth. Keep an `Am Cit` entry as a citizenship-at-birth lead and a `Pa` entry as a declaration lead. [S109]

For an immigrant couple in 1940, read each spouse's citizenship entry in column 16 separately and use it to plan a separate documentary search. Two spouses on the same 1940 schedule can have different reported citizenship statuses. [S244] [S246]

In 1910 and 1920, extract the parents' mother tongues as well: both years recorded the mother tongue of foreign-born parents as well as of the foreign-born person, in 1910 written into the birthplace columns and in 1920 in separate columns for the person, the father and the mother [S149], [S148]. A parent's language describes that parent even if the parent never came to the United States [S147]. Do not look for it in other years: 1930 asked only the foreign-born person's own language, 1940 the language spoken at home in earliest childhood, and 1950 asked none [S149].

Compare the wife’s name, age and birthplace in successive censuses and search for intervening marriages [S145]. One merged identity joined Sarah from an 1814 marriage to Martha from the 1850 census as “Sarah Martha,” although a separate 1834 marriage identified Martha as the second wife [S146].

Keep remarriage open when the wife's given name stays the same but her age, birthplace or family ties change. Search intervening marriages and compare the children's birth records before assigning maternity. In one case, birth and death records distinguished two census wives both recorded as Anna. [S221] [S228]

When two women share a later married name, take the reported 1 April 1935 locality from the candidate's own line in the 1940 population schedule [S109]. Compare it with dated evidence of residence under the research subject's earlier married name [S511]. Use agreement to prioritize the candidate and keep the link provisional until separate evidence connects both names.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> An online search sends the spouses' historical names and any date or locality filters to the marriage index or court docket's search provider. Follow the [Living people rule](../SKILL.md#living-people) for anyone who may be living.

Record each spouse's relationship and reported marital status with the date of that return [S444]. If the same spouses appear as married on successive returns and the marriage history matters, search both spouses' names across the intervening years for a divorce decree and a later marriage record. In a case from the available excerpt, Russell reports both events between two censuses that list the same spouses as married [S443]. Leave marital continuity open until other records support it.

If the same person's returns alternate between single, widowed and married, record each status separately from whether the roster names a spouse [S85] [H1]. Follow Scott's comparison from the available excerpt [S512] and test the sequence against dated marriage and death evidence already available. Keep remarriage, widowhood and reporting error open, including where a married entry names no spouse in the household.

When an existing family interview names a child absent from both the 1870 and 1880 household rosters, compare any birth and death dates on the child's gravestone with both census reference dates [S549] [S550]. A child born after 1 June 1870 who died before 1 June 1880 fell outside both population counts [S551] [H4]. Cite the inscribed dates and the interviewee's account of kinship separately. Include the child in the family reconstruction and mark the relationship as provisional until the evidence establishes it.

If other records indicate an unaccounted-for child, search for both a birth and a death between the two census reference dates before classifying the birth as stillborn. The 1900 and 1910 children-born fields exclude stillbirths. Use the counts to test the live-birth hypothesis and look for dated vital, baptism or burial entries across the interval. [S108] [S85]

When the estimated births of children listed in a census leave a long gap, use it to test for a child who died before the count. Browse the locality's historical death or burial registers from the older child's estimated birth through the census reference date, following the comparison from the available excerpt [S537]. Compare any named parent with the household and use the recorded age at death and death date to estimate whether the child's birth falls in the gap [S539]. Keep the roster open while the gap alone suggests a missing child.

On the last designated 1950 sample line for a person aged 14 or older, read item 12 before items 36–38. Repeat marriage in item 36 and elapsed time in item 37 apply to people recorded as married, widowed, divorced or separated. Item 37 gives completed years since the change to the recorded status, with a separate mark for less than a year. Pair it with that status to search for the corresponding event. For item 38, expect a childbearing count only for a woman in one of those statuses. Mark an ineligible blank `not_asked`. [S170] [S172]

**Output:** A family-event hypothesis table and specific follow-up searches.

**Checkpoint:** Do not infer biological relationships from co-residence or assign a woman's reported child count to the current husband without evidence. Unreadable or missing counts do not become zero.

**Example prompt:** “Compare these households. Separate literal fields from calculated marriage-period and missing-child leads. Identify prior-marriage questions and name the records needed to resolve them; do not invent relatives.”

Retain the estimate from each census separately. Conflicting reported marriage durations give different search years [S6]. Test each against the relationship and child-count fields actually asked that year and against marriage records [S10], [S13].

Matching 1930 first-marriage estimates for both spouses can also arise when each had an earlier marriage in the same period [S73]. Use the question’s 1 April reference date and its restriction to currently married respondents when interpreting the two ages [H1].

For an 1880 birth-month or marriage mark, use the form’s year ending 31 May and the 1 June reference date regardless of the visit date. Carry the resulting interval into a vital-record search [S75], [H3], [H4].

## 8. Use mortality schedules with the correct death window

**Use when:** A death may fall shortly before a census, especially where civil death registration is limited.

**Inputs:** Candidate name variants, residence, approximate death period, household information, and the schedule's stated coverage.

If a person disappears between federal censuses, check whether the proposed death interval overlaps the year covered by the 1850, 1860, 1870 or 1880 mortality schedule. Use other death sources for the rest of the interval even when the mortality search gives no result. [S195] [S205]

For a possible death in the year before the 1885 census reference date, check the mortality schedule of the federally assisted state or territorial census for Colorado, Florida, Nebraska, New Mexico Territory or Dakota Territory. Use the 1885 locators in Recipe 5 and check for the mortality schedule within the target locality's returns. [S9] [S205]

When a veteran's bounty-land warrant precedes a census miss, use the warrant to trace the application and identify the claimant. Use the last date the papers actually place the veteran alive as the earliest boundary of a possible death search. A widow or heir could apply. Search probate and death evidence through the first census miss, and keep later survival open. [S216] [S217]

1. Establish that mortality schedules survive for the relevant year and locality. Inspect the collection's actual contents, not just its broad title. If online coverage excludes the locality, investigate archival holdings: schedules returned to a state are usually in its state library, archives or historical society; those the Census Bureau kept went to the DAR Library in Washington, D.C., or the National Archives [S9 @2026-11-08].
2. Read the schedule's reporting window. In Amy Johnson Crow's 1850 example, it covers 1 June 1849 through 31 May 1850. A September death in that reporting window belongs to 1849.
3. Search name and locality variants, then compare age, birthplace, occupation, and other recorded details. The 1880 schedule asks whether the person lived here but died elsewhere, or died here but lived elsewhere; one death can appear on two schedules, so search both localities [S9].
4. Where a mortality entry supplies a household or family reference, follow it into the corresponding population schedule. Compare the surviving household; do not assume an identical name identifies the deceased.
5. Preserve literal death month, inferred calendar year, stated reporting window, and identity reasoning separately. Retain any conflict with other death evidence.

If an online collection omits 1870 Indiana, check the Indiana State Library's holdings [S9 @2026-12-12] [S94 @2026-12-12]. Its printed *Indiana Mortality Records Index* (ISLG 977.2 I377) gives the year, county and schedule page [S419 @2026-12-12]. To browse by county, use FamilySearch's *Indiana, Mortality Schedules, 1860–1880* image groups DGS 7834000 (A–M) and 7834001 (N–W) [S420 @2026-12-12]. Verify the locality and year on the schedule.

On the 1850 and 1860 schedules, transcribe the decedent's name, age, sex, recorded color, birthplace, death month, occupation, cause of death and illness duration. Keep the written duration and any unit together. Read `M` or `W` in column 6 as married or widowed. The question applied to free people and left unmarried or unknown answers unmarked. Keep a blank marital-status field blank. [S9] [S91] [S316]

Read the 1850 and 1860 free-or-enslaved field independently of the color column. The instructions called for `S` for an enslaved person and a blank for a free person. Preserve an unmarked field as a blank and corroborate status before assigning it. [S9] [S91] [S316]

In 1870, match the family number in mortality column 1 to population column 2 for the same locality [S405]. For a death from disease, the instructions used the family where the death occurred. For a sudden or violent death outside a habitation, they used the deceased's usual residence when known [S405]. Compare the family with the deceased's known relatives to distinguish namesakes, and leave the informant and kinship open unless other evidence identifies them. [S9] [S417]

In the 1870 mortality schedule, read the slash in either of columns 8 and 9 as an affirmative foreign-birth answer for the corresponding parent. Keep the country unknown and carry a blank as unmarked. In 1880, transcribe each parent's reported birthplace from its own column, 10 for the father and 11 for the mother. Use those places as leads to the parents' records. [S9] [S405] [S417] [S418]

Legacy Tree's discussion of 1880 mortality returns reports physician notes on the reverse of the
main form. Check whether the surviving copy includes those pages before calling an entry complete.
Keep each family answer, physician statement and enumerator addition separately attributed, with
its subject and locator; leave uncertain authorship unresolved. A later medical explanation remains
a claim to assess, rather than automatically replacing the earlier answer. [S78]

**Output:** A cited death-window extraction and any supported link to the population household.

**Checkpoint:** Do not assign the census year automatically to a reported death month. An online collection's absence of a locality is a coverage limitation, not evidence that the person did not die there.

**Example prompt:** “Interpret this mortality entry using its stated reporting window. Separate literal month from inferred year, follow any household reference, and evaluate the identity without relying on name alone.”

**Method origin:** Amy Johnson Crow demonstrates the reporting-window calculation, household-number correlation, and checking state coverage before searching, and explains the 1880 died-elsewhere questions and where the schedules ended up. [S9](https://www.youtube.com/watch?v=sZ1kgZLY1V0)

## 9. Track a formerly enslaved family through changing surnames

**Use when:** You have a post-emancipation household, but surname continuity is uncertain.

**Inputs:** A supported household, multiple census images, ages, birthplaces, associates, and named documentary records relevant to the family.

1. Extract the whole supported household and local associates. Make a separate list of literal surnames and spelling variants for each census.
2. Search other household members under given names, approximate ages, and birthplaces. Compare family-group composition across 1870, 1880, and 1900 where the people could still be living.
3. Investigate a surname change without requiring the family to use an alleged enslaver's surname. Keep each proposed link as a candidate until corroborated.
4. Use age and household continuity to generate searches in named post-emancipation records, such as voter registrations, and appropriate records that can identify enslaved people or establish family links.
5. When examining unnamed entries in slave schedules, record the literal demographic information and its context. An age/sex match does not name a person or establish a family.
6. Keep documentary enslavement evidence separate from census race, birthplace, age, and surname observations. A 1900 census profile alone does not establish enslavement or identify an enslaver.

For 1870, also search the household under the wife's maiden surname. The FamilyTreeDNA guide reports couples counted under the wife's surname in 1870 and under the husband's in 1880, and adult children, enslaved with their mother by a different enslaver than their father's, counted under their mother's maiden name in their first census [S81]. Family members did not always take the same surname, and surnames changed [S82]. Take the maiden surname from a cohabitation record where one survives: North Carolina's 1866 cohabitation bonds give the man's and the woman's names [S83], and [freedpeople record recovery](us-freedpeople-record-recovery.md) covers the registers. Keep each link a candidate until a record joins the two households.

If named post-emancipation records leave an enslaver question unresolved, define a bounded
1870 neighborhood to inspect and record neighboring households as possible research leads.
Trace each selected named person into earlier censuses, comparing identity before carrying
the lead backward. Retain the literal property fields with their year and heading; do not
use a wealth threshold to infer enslaving status. Search relevant deeds, probate inventories
and estate-sale records for named people and transactions. Add relatives to the worklist
when inspected records supply a reason to investigate a transfer or bequest through them.
Where relevant claims files survive, search both the target's and candidate's names and
inspect witness testimony. Keep the candidate, reason, earlier locator, record searched,
named-person evidence, conflicts and next action in a separate worklist. Neighborhood
proximity, recorded race or property value does not establish an enslaver or show that the
family remained in its former location [S68].

To compare the scale of a named slaveholder's recorded holdings, match the same person across the 1850 and 1860 slave schedules. Count each person entry once, following continuation pages and distinguishing proprietors from people who reported others in their charge. Keep the separate manumission counts out of the ownership total. For a local comparison, use other slaveholders in the same area and year with comparable coverage. Record the schedule locators and describe the difference in recorded totals without assigning an identity or cause to any change. [S185] [S186] [S187]

Browse the relevant locality's 1850 or 1860 slave schedule images for names entered on individual lines. The 1860 instructions asked for names of enslaved people recorded as aged 100 or older. Cite the person's line and keep their name separate from the person listed in the owner column. [S187] [S223]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A name query sends the candidate enslaver's historical name and any county or locality filters to FamilySearch.

For New Jersey in 1850, check the target county in the slave-schedule images before interpreting an index miss [S310 @2026-12-11] [S312 @2026-12-11]. Use the National Archives locator M432, roll 466, and verify county coverage from the schedule headings [S311 @2026-12-11]. Where the county is represented, query the FamilySearch slave-schedule index by a supported enslaver's name and compare the hit with the schedule [S312 @2026-12-11]. If county coverage remains uncertain, leave the search outcome unresolved.

When comparing a plantation family's property across emancipation, link the people across censuses first. Compare the reported 1860 and 1870 real-estate and personal-estate values separately. The 1860 personal-estate figure could include the value assigned to enslaved people, so document the reporting change before interpreting a difference. For 1880 mark both population-schedule property fields `not_asked` and follow any farm lead into Recipe 10. Keep any explanation for the difference as a hypothesis. [S185] [S187] [S188] [S103]

**Output:** A candidate identity chain, household comparisons, surname observations, and the documentary evidence needed for each unresolved link.

**Checkpoint:** Do not attach an unnamed slave-schedule entry or an enslaver to a person solely through matching surname, age, or locality. Keep free status and unknown status open where the documents do not resolve them.

**Example prompt:** “Compare these households while allowing surname changes. Rank proposed person links using the entire family group, keep slavery-status claims separate, and specify what named records would establish each link.”

**Method origin:** Family Locket explicitly discusses surname changes, family-group and age comparison, voter registrations, and the limitations of slave schedules. Its dataset announcements are not treated as currently verified access instructions. [S11](https://familylocket.com/tracing-the-enslaved-in-the-1900-u-s-census-and-enslaved-org-project/)

## 10. Follow a farm lead into an agricultural schedule

**Use when:** A population entry names a farmer/planter, or other evidence supports a farm.

1. Check survival and actual coverage of agricultural schedules for the year and locality.
   Search supported name variants and inspect the image, including ambiguous indexed initials.
   A 1950 population entry's agriculture questionnaire number points to a questionnaire destroyed
   as a temporary record; record the number literally and do not request the questionnaire.
2. Compare the named operator and locality with the population candidate. Record the identifying
   evidence and conflicts; a similar name or position in the list leaves the link unresolved.
3. Read the printed headings and follow the entry across continuation pages using the printed
   line/page references. Preserve each answer with its heading and unit, including acreage,
   values, livestock or production only where actually asked and answered.
4. Use the observations to form a specific [land-record search](land-index-book-series-recovery.md).
   Farm operation and reported value alone do not establish title, kinship or an identified parcel.

For step 1, start from NARA's Nonpopulation Census Records page. It lists, state by state, the 1850–1880 agriculture schedules on NARA microfilm and those held elsewhere, such as state archives and libraries, and sends you to the state archives for anything else [S94 @2026-11-12]. The FamilyTreeDNA guide notes that very few agricultural schedules were filmed and that many are only at state archives [S81 @2026-11-12].

In 1880, read the tenure columns: whether the operator owned the farm or rented it for a fixed money rent or for a share of the products [S152], [S153]. An owner answer supports the deed search in step 4. A renter answer makes a deed for the operator unlikely, so search for the landowner instead, and keep the tenure answer literally in the agricultural entry.

For the improved-acreage reading from the available excerpt [S512], use the 1850 or 1860 agricultural instructions for the schedule in hand. Improved acreage includes cleared land used for grazing, grass or crops and cleared land lying fallow [S91] [S316]. Keep it separate from acres planted in a particular crop.

In the 1850 agricultural schedule, add the reported improved and unimproved acres when both figures are legible, and compare the total with the acreage in an earlier deed for a tract linked to that farm [S314]. If the total exceeds the deed acreage, investigate other tracts connected to the operation, including noncontiguous land. The schedule could name an owner, agent or tenant, and its acreage could include land away from the home farm. Keep title to the additional acreage unresolved pending land records. [S91]

If an 1850 agricultural entry names someone you cannot place in the free-population schedule, compare the two schedules by locality and candidate identity before using either to date a death [S488]. The agricultural schedule names the person residing on or in charge of the farm and reports produce for the year ending 1 June 1850. The free-population schedule uses usual residence on 1 June [S91]. Keep both survival and death by that date open. Check the mortality schedule under Recipe 8 for its covered interval and use other death evidence for the rest. [S91]

In the 1860 and 1870 population schedules, read column 8 as the reported value of real estate the person owned, including property elsewhere and without deducting liens. Use the field as a property lead, following the advice from the available excerpt [S399] [S316] [S405]. Read column 9 as the reported value of personal estate, which could include livestock and securities. In 1870, the instructions omitted personal estate valued below one hundred dollars. Keep a blank unknown rather than turning it into zero. [S405]

Column 8 of the 1850 free-population schedule likewise reports real-estate value for the named person, including property outside the census county. For any of these three years, record the value with the person’s page and line. Use the person’s name and independent location evidence to plan a deed-index search in plausible recording jurisdictions. Verify the party and tract in a deed or other title record before assigning title. [S91]

When nearby farmers have equal real-estate values in the 1850 population schedule [S359] [S360], keep the figures as reported values of each person's real estate, which can include land elsewhere [S91]. Compare the improved and unimproved acres on each farm's linked agricultural entry. If either entry or acreage figure is missing, leave the comparison of total acreage open.

In 1950, use item 5's three-acre threshold only after a `No` in item 4. A `Yes` in item 4 skips the acreage question. Item 6 can refer to an agricultural questionnaire after either qualifying answer or for certain specialized operations. Record the number literally, including a reference to another district when given, and leave land ownership unresolved. [S170] [S172]

Use the published 1950 agriculture reports for aggregate production or acreage when the destroyed questionnaire is the only farm-specific lead. Keep the population schedule's item 6 locator. Attribute any published totals to the reporting area and leave the household's values unknown. [S170 @2026-11-18] [S118 @2026-11-18] [S190 @2026-11-18]

To assess a Lowcountry farm's scale of rice production, read its agricultural schedule's rice quantity with its unit and reporting interval. Compare it with other farms in the same area on schedules for the same interval and unit. Use only forms that asked for rice and confine the conclusion to the intervals actually covered. Leave earlier production unresolved. [S185] [S186] [S187] [S189]

For a Southern farmer whose operation spans the Civil War, compare that operator's 1850, 1860 and 1870 schedules, if the relevant returns survive, following advice from the available excerpt [S248]. Match like columns, units and reporting intervals. Check each year's inclusion rules before interpreting a missing entry or a change in recorded quantities. Leave the cause of the change open. [S94]

**Output:** An agricultural-entry row using the census locator above, the population candidate,
link basis, continuation references, literal quantities/units and remaining land-record question.

If the farm operator’s indexed initials differ from the population entry, check the original and follow the same printed line onto the second page. Use the operator and locality to find a deed, then verify title from that instrument [S48].

Amy Johnson Crow explains that the 1950 agriculture questionnaires were destroyed as temporary
records. [S18](https://www.youtube.com/watch?v=4p_afzX34Uk)

## 11. Locate manufacturing, business and other nonpopulation schedules

**Use when:** A person, business or institution may appear on a separate schedule. Use Recipe 8 for deaths and Recipe 10 for farms.

Open the nonpopulation census guide's entry for the state or territory, following the steps from the available excerpt [S248]. Select the record type and year, then record the federal microfilm publication or the separate custodian listed for that schedule [S94].

For 1810, start with the manufacturing annotations among the population returns in M252. For 1820, browse the surviving locality's separate manufacturers' schedules in M279, even if the population return gives a zero or no manufacturing tally. North Carolina and Maryland have entries in the M279 roll list. Compare the manufacturer or firm and locality before linking a return to a person. [S94 @2026-11-22] [S249 @2026-11-22] [S250 @2026-11-22]

For a business in 1935, select the industry first and use the Census of Business roll list to choose the publication and geographic span. The microfilm list covers advertising, financial institutions, miscellaneous enterprises, motor trucking for hire, public warehousing and radio broadcasting. Log any sector outside those roll lists as unresolved and check the guide's separate paper-schedule notes. [S94 @2026-11-22] [S251 @2026-11-22]

Use a qualifying disability mark in the 1880 population schedule to choose the corresponding *Defective, Dependent, and Delinquent Classes* supplement, following the advice from the available excerpt [S399] [S408]. For a blindness mark, look for the blindness schedule and match its population page and line to the original entry [S409]. Check the categories before searching. A general sickness or physical-disability mark does not identify a corresponding supplemental form. [S408] [S409]

For North Carolina, use M1805 for the 1850–1880 mortality and manufacturing series. For 1850, 1860 or 1870 social statistics, use the State Archives of North Carolina listings and follow the church and newspaper leads in Recipe 5. For a person thought to have been in a poorhouse or recorded in a qualifying category in 1880, check that archive's schedules of Defective, Dependent, and Delinquent Classes. Record any name and stated category separately from the proposed population-schedule match. [S94 @2026-11-22]

Use M1793 for the District of Columbia's 1850–1870 agriculture, industry, mortality and social statistics schedules and for Worcester County, Maryland, agriculture in 1850. For 1850 and 1860 agriculture, industry or social statistics in Baltimore City and County, select M1799. For Maryland's 1880 schedules of Defective, Dependent, and Delinquent Classes, use the Maryland State Archives listing. Verify the jurisdiction and year on the schedule before recording a match. [S94 @2026-11-22]

**Output:** Log the coverage using Recipe 5 and keep the nonpopulation entry's own locator. Treat a population-schedule match as a candidate until other details connect the two records.

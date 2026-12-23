---
id: "myheritage-historical-record-search"
title: "Recovering historical records with MyHeritage"
summary: "Recover MyHeritage historical records hidden by collection coverage, search fields, name variants, languages or OCR."
kind: "platform"
scope: {"platforms": ["myheritage"], "tasks": ["no-result searches, Collection Catalog, relative pivots, historical jurisdictions, newspaper keywords/OldNews or an index that must lead onward to an original record."]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "MYHERITAGE-HISTORICAL-RECORD-SEARCH-01", "text": "Preserve the sparse baseline before tightening it. If a tighter query fails, relax one condition at a time and record the reason; changing everything together conceals what excluded the record."}]
handoff: ["ai-for-documentary-records", "beider-given-name-variants", "evidence-proof-judgment"]
checked: "2026-11-12"
checked_basis: "Rechecked 2026-11-12"
capabilities: {"browse": ["myheritage"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "export", "link", "publish"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "MyHeritage", "order": 410}
---

# Recipe: Recovering historical records with MyHeritage

## Contents

- Goal
- The mental model
- Operating rules
- Fifteen practical howtos
- Prompt-craft
- Pitfalls worth internalizing

## Goal

Recover candidate historical records when a MyHeritage search fails or returns too much.
Diagnose coverage, indexed fields and restrictions; preserve what was searched and what changed.
All worked examples below are synthetic.

## The mental model

Collections, indexes/OCR, supplied fields, matching rules and displayed presentation can each hide
or distort a relevant record. Change one layer at a time and compare the returned evidence.
A successful retrieval still needs identity verification.

## Operating rules

- Separate **documented facts, estimates and hypotheses** before constructing a query. Do not
  require a guessed maiden name, calculated birth year or uncertain birthplace in every search.
- Check the collection description and actual form. Categories and individual collections offer
  different fields; a field offered by the general search is not a promise of complete indexing.
- Names are optional search inputs. Use the offered spelling, initials and additional-field
  controls deliberately; do not assume an old demonstration describes today's defaults. [H1]
- Preserve the sparse baseline before tightening it. If a tighter query fails, relax one condition
  at a time and record the reason; changing everything together conceals what excluded the record.
- Verify original wording and the person's role. Transliterated results, OCR, extracted relatives,
  inferred dates, trees and automated matches are finding aids, not independently established facts.
- Route AI transcription/translation to `ai-for-documentary-records.md`, bounded Ashkenazi given-name
  lookup to `beider-given-name-variants.md`, and identity/conflict/negative-evidence rulings to
  `evidence-proof-judgment.md`. This recipe prepares candidates and search coverage, not a verdict.

## Fifteen practical howtos

### 1. Search the catalog for record sets before searching their people

Clear previous catalog filters, then try jurisdiction and record-type words in the collection
title/description search: school, register, passport, probate, newspaper. These keywords locate
collections; they are not a search for every personal name inside their records. [S2, H2]

In **Research → Collection Catalog**, select **Military** and open the collection for the record
type and period you need [S220 @2026-12-11] [S55 @2026-12-11]. For burial leads, army lists or
histories of a conflict, check **Military Documents** even if you have already searched
**Draft, Enlistment & Service** [S220 @2026-12-11] [S221 @2026-12-11].

For a military death, use the conflict and locality to shortlist casualty, memorial and pension
collections even when their titles omit `death`
[S235 @2026-12-11] [S236 @2026-12-11] [S207 @2026-12-11].

For a country-wide inventory of French collections, use **Refine by location → Europe → France**
in the Collection Catalog [S208 @2026-12-11] [S209 @2026-12-11]. Clear any earlier category or
year restriction before checking which French collections are listed.

According to Family Tree Magazine’s guide, look for the **Free** label in the Collection Catalog
when you need records you can view without a subscription [S204† @2026-12-11] [S205 @2026-12-11].
Check the label on the exact collection. **1851 Scotland Census Extract** is a separate listing
from **1851 Scotland Census** [S206 @2026-12-11]. **Revolutionary War Pension Records** also carries
the label [S207 @2026-12-11]. Confirm that the intended record opens in the user’s account before
paying for access.

For Jewish research, try Jewish-related descriptions alongside the relevant town and civil,
religious or national record groups. A neutral collection title may contain relevant material.
Neither a keyword match nor its absence establishes complete coverage of a community. [S4]

Use MyHeritage’s February 2022 list of 28 Jewish historical record collections to identify datasets in the first JewishGen release. Have the researcher manually check the exact dataset, locality and years in the MyHeritage catalogue. Check the JewishGen catalogue too before interpreting a name-search miss. Leave coverage unresolved wherever you cannot confirm the match. [S29]

Run separate Collection Catalog keyword searches for `Jew`, `Israel` and `Holocaust`
[S262 @2026-12-12] [S55 @2026-12-12]. Then clear the keyword and search by locality and record
type to catch relevant collections whose descriptions use other terms.

For wills, check both **Wills & Probates** and **Court Records**. Try `notarial` in the catalog
with the relevant jurisdiction as well. **Netherlands, Notarial Records, 1600–1935** includes
wills alongside other deeds, so a title search for `will` alone can miss a useful collection
[S49 @2026-11-20] [S50 @2026-11-20] [S51 @2026-11-20].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Names and case or prison details that identify people who may be living go to MyHeritage when these collections are searched. Keep those terms local until the gate is answered.

For a Scottish civil dispute, search **Scotland, Court of Session Processes, Acts and Decrees,
1560–1930**. Use the case date and description to distinguish people with the same name
[S61 @2026-11-21]. For criminal proceedings, start with the court or prosecution series instead
[S62 @2026-11-21].

Use **Scotland, Crown Counsel Procedure Books** to identify a possible prosecution
[S56 @2026-11-21]. For a Crown Counsel opinion in the AD9 series, read the disposition.
Some cases went to the High Court or Sheriff Court and others were dropped. Use the named court
to look for trial papers and leave the trial unresolved until you find them [S57 @2026-11-21].

For Scottish custody, check **Scotland, Prison Registers** for historical admissions of women
and children as well as men. Keep the prison and admission year distinct from the person's
residence and birth details [S56 @2026-11-21] [S58 @2026-11-21] [S59 @2026-11-21].
The registers include untried prisoners. Verify any trial or conviction separately
[S60 @2026-11-21].

For an Adelaide Gaol admission in 1848–1912, search **Australia, South Australia, Adelaide
Gaol Prisoner Registers** by name. Open the register image when available and keep the original
document reference [S314 @2026-12-12] [S315 @2026-12-12]. After a name miss or a hit without an
image, use the admission year to choose a register volume from State Records of South Australia’s
guide. For a 1913–1955 admission, check the later volumes of series GRS 2414 [S316 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A case party’s name, case date or reference may identify someone who may be living. These terms go to MyHeritage or Madeira’s Travessa catalogue when searched. Keep identifying terms local until the gate is answered.

For a historical Madeira case, search **Portugal, Madeira Court Records** under a known party’s
name [S314 @2026-12-12] [S321 @2026-12-12]. Record any people or organizations named in the hit
and keep the exact or approximate case date, parish and court as separate clues. Use the court
and any box, document or case number to locate the file in Madeira’s **Travessa** archive
catalogue [S321 @2026-12-12] [S322 @2026-12-12]. Leave the outcome open until you read the file.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Names and confinement details that identify anyone who may be living go to MyHeritage or BAnQ in the Québec prison search. Keep identifying terms local until the gate is answered.

For Québec custody, check the admission year before using **Canada, Quebec, Persons Incarcerated
in 19th Century Prisons**. The MyHeritage collection spans 1813–1864 [S195 @2026-12-11]
[S196 @2026-12-11]. For a Québec City prison admission in 1865–1907 or 1914, use BAnQ’s index.
Follow a hit’s register link when supplied and record the admission
and discharge dates separately [S196 @2026-12-11] [S197 @2026-12-11].

Before choosing an access route for Irish records, check the collection’s locality and year coverage. On a MyHeritage family site, open **Research → Collection Catalog** [S55 @2026-12-08]. The public **Census & Voter Lists, Ireland** catalogue lists the **1926 Ireland Census** [S145 @2026-12-08]. The National Archives of Ireland provides searchable transcripts and digital images of the original 1926 returns online without charge [S146 @2026-12-08]. Compare coverage for the specific record before searching a person or paying for access.

### 2. Check coverage and remove filters that hide useful collections

Use catalog type, location and time filters to discover plausible sets, then read their descriptions.
Check date span, locality, record type, source institution, image availability and update information.
A broad title is not assurance that every town, year or surviving volume is included. [H2, H3]

Repeat discovery without an images restriction: an index may provide the locator needed elsewhere.
A collection-level image indicator does not guarantee an image for every entry. Clear accumulated
filters when changing jurisdictions, and preserve promising index-only collections in the ledger.

MyHeritage describes **France Deaths** as an index of INSEE data that can include births and deaths
abroad [S33 @2026-11-20]. Keep those places eligible. The provider estimates that the index captures
about 8% of deaths in 1970 and about half in 1971 [S33 @2026-11-20]. After a zero in either year,
leave the death unresolved and check the civil death register for the known locality. INSEE identifies civil
registration reports as the underlying source [S34 @2026-11-20].

In **Latvia, Jewish Birth Records from JewishGen**, check the town and year before interpreting
a miss. The index spans 1838–1921, with most entries from 1854–1909
[S29 @2026-11-20] [S30 @2026-11-20]. Check coverage of the town's registers outside that concentration.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Names, event dates and places that identify anyone who may be living go to MyHeritage when you rerun a query or search the India indexes. Apply the same check to the other collections below and keep identifying terms local until the gate is answered.

For historical residence, search **Belgium, Telephone Directories** by the deceased subject’s
name and put any known historical year and place under **Residence** [S285 @2026-12-12].
The index spans 1995–2015 with a gap in 1998 [S284 @2026-12-12] [S285 @2026-12-12]. Mark 1998
as outside the index and keep any hits from neighboring years under their own dates.

For the 1998 gap, use BiblioWall’s catalogue entry for the *De Belgacom gids* CD-ROM to
locate that edition. Check the edition for the target locality before interpreting a miss
[S286 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the selected MyHeritage country directory, edition, return scope and account access. Clear the exact deceased subject’s search terms and destination before entry through the [privacy gate](../SKILL.md#privacy-gate). Keep unapproved details local and use this route only for historical residence.

For historical residence of a confirmed deceased person, MyHeritage’s 2024 releases listed telephone directory editions for Italy (2001, 2003, 2005, 2008, 2010 and 2011), Luxembourg (1997 and 2001–2003), the Netherlands (1997, 2001–2003, 2005 and 2011) and Spain (1999 and 2001–2015). Confirm the target locality in the relevant edition and check access. Have the researcher manually search the confirmed MyHeritage directory by the deceased person’s name. Record each listed place with its edition year. For a gap such as Italy in 2002, Luxembourg or Spain in 2000, or the Netherlands in 2004, look for an edition in another holding and leave residence in the gap year open. Verify any suggested historical relatives in the Dutch index against independent evidence. Keep incidental living-person information local. [S330] [S177]

For a Jewish birth, marriage or death on Corfu, search **Greece, Corfu Vital Records,
1841–1932** and open the certificate image when available. The island’s civil collection
includes Jewish residents [S262 @2026-12-12] [S263 @2026-12-12].

Use **Norway, Cadastres, 1886** to identify a rural property and its recorded owner. The
MyHeritage collection excludes Finnmark and the cities of Bergen and Oslo [S195 @2026-12-11]
[S198 @2026-12-11]. Keep the municipality, farm name and farm or parcel number together as
the locator. For household members, check the census for the locality separately. For a regional
coverage gap, compare the locality with the holdings in the archive’s cadastre guide
[S198 @2026-12-11] [S199 @2026-12-11].

After a miss in **Sweden, Marriages, 1630–1920**, search **Sweden, Marriages and Banns,
1850–1945** if the event falls within its span. The 1630–1920 index covers selected localities.
Check the image from the 1850–1945 collection for the wedding date and parish. If the hit
records only banns, follow any wedding-parish reference to the ceremony entry
[S163 @2026-12-11] [S164 @2026-12-11] [S165 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the Rochester banns and marriage collection’s return scope and account access. Clear the exact identifying search terms and destination through the [privacy gate](../SKILL.md#privacy-gate) before entry, including permission for any living person identified. Keep uncleared queries local.

MyHeritage’s 2024 release listed banns and marriage records from Kent’s Archdeaconry of Rochester spanning 1559–1939. Confirm the parish, year and access. Have the researcher manually search the Rochester banns and marriage collection by the couple’s names. Compare any ages, fathers’ names and witnesses, then use the register entry to verify their roles and label each date and place as banns or marriage. If the entry records only banns, log them and look for the parish marriage entry. Leave the wedding date and place open until you find evidence of the ceremony. [S177]

After a miss in **Denmark Church Records, 1576–1919**, find the known parish in
Arkivalieronline’s *Kirkebøger* and browse the available scans for the event type and year
[S248 @2026-12-11] [S249 @2026-12-11] [S250 @2026-12-11]. Use the
[Danish church-book workflow](danish-church-book-probate-recovery.md#read-the-church-book-for-the-period)
to choose the register copy.

Use **Sweden, Baptisms, 1611–1920** as a parish lead. It indexes selected localities, with
years that vary by locality [S248 @2026-12-11] [S251 @2026-12-11]. For a birth in 1850–1920,
search the separate **Sweden Births, 1850–1920** for a linked scan, even if the baptism index
misses [S252 @2026-12-11]. If no image is available, use the parish and event year to browse
series C (*Födelse- och dopböcker*) in Riksarkivet’s **Church archives** [S253 @2026-12-11].

For a Norwegian church-index hit without an image, try **Norway Church Records, 1815–1938**
for the linked scan when the event is in scope. Its births and baptisms end in 1919 and its
marriages end in 1937 [S248 @2026-12-11] [S254 @2026-12-11]. If the image is unavailable or
the name search misses, use the parish, event type and year to browse the scanned church
books in Digitalarkivet [S255 @2026-12-11].

For a grant dated 1853–1857, check the court before using **England & Wales, Index of Wills
and Probates, 1853–1943**. Its grants from those years are from the Prerogative Court of
Canterbury [S147 @2026-12-11] [S148 @2026-12-11]. After a miss, identify the appropriate
church court for the estate. Use a hit as a locator for the underlying document
[S148 @2026-12-11] [S149 @2026-12-11].

When tracing a child’s guardian, search the **1853–1943 index** under the deceased parent’s
name [S244 @2026-12-11] [S245 @2026-12-11]. Use a matching entry to locate the will and look
for a clause naming a guardian. Record any nomination separately from evidence of who acted
as guardian [S246 @2026-12-11].

In **England & Wales Probate Index, 1858–2023**, compare the indexed death date and last
residence with the associated image and record the grant date separately
[S150 @2026-12-11] [S151 @2026-12-11] [S152 @2026-12-11]. If the index labels someone a
beneficiary, read the role on the image. Record an executor under that role and consult
the will for any bequest [S152 @2026-12-11] [S153 @2026-12-11].

Use **England & Wales, Wills and Probate Administrations, 1996–2023** when the grant
may fall in that window. Include it for a death shortly before 1996 if the estate could have
been processed later. Log the date of death and the grant date separately
[S177 @2026-12-11] [S178 @2026-12-11] [S179 @2026-12-11].

Before searching **United Kingdom, Police Gazette Army Deserters, 1828–1918**, check the
issue year. The index covers 1828–1845, 1858, 1880, 1885, 1898 and 1916–1918.
Keep the issue date, reported desertion and enlistment in separate fields and use the regiment
to compare candidates [S177 @2026-12-11] [S178 @2026-12-11] [S180 @2026-12-11].
For an issue in a gap, check the reel list in Adam Matthew’s *The Police Gazette*, especially
Part 1 for issues such as those from 1867 or 1873 [S181 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Names and event details identifying people who may be living go to MyHeritage or FamilySearch when a name query runs for the Chile or Alabama records. Keep identifying terms local until the gate is answered.

After a name miss in MyHeritage’s **Chile, Civil Registration**, check whether the
locality, event type and year are in FamilySearch collection 1630787. Use **Browse All Images**
to select the historical province and look for the local register. Browse it even if the
FamilySearch name search also misses [S185 @2026-12-11] [S188 @2026-12-11] [S189 @2026-12-11].

For **Alabama, County Marriage Licenses**, check the license county against the published
Baldwin and Mobile scope. For another county, check the county and year in FamilySearch’s
**Alabama County Marriages** (collection 1743384). If the name index misses and the digital
folder list has a matching volume, browse that volume
[S177 @2026-12-11] [S178 @2026-12-11] [S194 @2026-12-11].

Before interpreting a miss in **United States, World War II Draft Registrations, 1940–1947**,
match the birth date to the registration round and check coverage for that round in the
expected registration state [S154 @2026-12-11] [S156 @2026-12-11] [S157 @2026-12-11].
MyHeritage’s launch included Florida [S154 @2026-12-11] [S155 @2026-12-11]. Florida’s
Fourth Registration cards did not survive [S156 @2026-12-11]. Use the
[U.S. military recipe](us-20th-century-military-service-reconstruction.md) to check the
separate series for the relevant round.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Names, death dates and places that identify anyone who may be living go to FamilySearch in the Ohio death query. Keep those terms local until the gate is answered.

For a regular Ohio statewide death certificate dated 1909–1912 or 1945–1953, search
FamilySearch’s **Ohio, Deaths, 1908–1953** for the certificate image. Those years are gaps in
MyHeritage’s **Ohio Deaths** (collection 10692) for that series
[S158 @2026-12-11] [S159 @2026-12-11] [S160 @2026-12-11] [S161 @2026-12-11]. The separate
stillbirth series includes 1945–1953. Treat the 1904–1908 entries as Columbus coverage
[S159 @2026-12-11] [S160 @2026-12-11]. On a MyHeritage hit, keep the death date, death county
and certificate number together as the locator for the certificate [S158 @2026-12-11] [S159 @2026-12-11].

Search **Michigan Deaths** (collection 20538) for deaths in 1867–1947, the span reported in
MyHeritage’s 2025 announcement [S311† @2026-12-12] [S312 @2026-12-12]. Revisit searches
that stopped at the 2023 listing’s 1897 cutoff [S313 @2026-12-12]. On a hit with an image,
compare the deceased’s birth and death details, the spouse’s name and each parent’s name
and birthplace with the scan when those details are given [S312 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Names and death details that identify anyone who may be living go to MyHeritage or FamilySearch in the Georgia death search. Keep identifying terms local until the gate is answered.

After a miss in **Georgia Deaths, 1917–1928**, check surviving local death registers for a 1917
or 1918 death. Georgia began statewide registration in 1919 and only scattered earlier certificates
were filed with the state [S166 @2026-12-11] [S167 @2026-12-11]. For a 1928 miss, use the
state’s 1928 death index to get the certificate number. Browse the corresponding year and number
in FamilySearch’s **Georgia, Deaths, 1928–1943** [S168 @2026-12-11] [S169 @2026-12-11].

For **Germany, North Rhine Westphalia, Deaths 1874–1938**, identify the specific registry office
(*Standesamt*) and year. The 2022 district list and later Aachen-to-Rheydt office range describe
individual releases [S98 @2026-11-22] [S99 @2026-11-22]. The collection description includes parts of Düsseldorf and
Köln [S100 @2026-11-22]. After a miss, use the office and year to check the Landesarchiv Nordrhein-Westfalen’s
finding aid for the duplicate death register [S101 @2026-11-22].

After a miss in **Germany, Hesse, Deaths** (collection 11007), compare the published date spans
before judging coverage. CompGen flagged the discrepancy [S297 @2026-12-12]. MyHeritage’s German
title gives 1850–1958 and its English description gives 1848–1990 for selected communities
[S298 @2026-12-12] [S299 @2026-12-12]. For 1848–1849 or 1959–1990, leave index coverage unresolved
until you can verify the locality and year. Check the underlying register for the event.

For a Cheshire baptism, compare **Cheshire Parish Births and Baptisms** with **Cheshire Bishop’s
Transcripts Baptisms**. For a marriage, use **Cheshire Bishop’s Transcripts Marriages** alongside
the parish register [S105 @2026-11-22]. The bishop’s transcript is an abbreviated copy. If the register is
missing or illegible, check the transcript for the same parish and year. Record which version
you examined and check the parish holdings through Cheshire Archives [S106 @2026-11-22].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the Cheshire burial index’s return scope and account access. Clear the exact identifying search terms and destination through the [privacy gate](../SKILL.md#privacy-gate) before entry, including permission for any living person identified. Keep uncleared queries local.

For a Cheshire burial, MyHeritage’s 2024 release listed **England, Cheshire Bishop’s Transcripts Burials, 1569–1933**. Confirm the parish, year and access. Have the researcher manually search the burial index by the deceased person’s name. If the parish register is missing or illegible, use the hit to locate the transcript for that parish and year. Check the residence, age at death, burial date and place, and any named parents or spouse against the entry. Record which copy you examined. [S331]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the Rochester baptism collection’s return scope and account access. Clear the exact identifying search terms and destination through the [privacy gate](../SKILL.md#privacy-gate) before entry, including permission for any living person identified. Keep uncleared queries local.

A publisher search-result snippet from MyHeritage’s 2024 announcement describes baptism coverage for Kent’s Archdeaconry of Rochester spanning 1560–1915 [S332†]. Confirm the parish and year in the baptism collection and check access. Have the researcher manually search the collection by the child’s name. Compare candidates using the parents’ names and the recorded residence. Verify the details against the parish register, keeping the birth date, baptism date, baptism place and residence separate. Leave unreported details open.

In **France, Church Marriages and Civil Marriages**, open the image and identify whether it
shows banns, a church marriage or a civil act [S110 @2026-11-22] [S108 @2026-11-22] [S109 @2026-11-22]. Use a banns entry to look for
the marriage act. Check departmental coverage and turn to the local registers after a miss [S109 @2026-11-22].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the French Protestant marriage index’s return scope and account access. Clear the exact identifying search terms and destination through the [privacy gate](../SKILL.md#privacy-gate) before entry, including permission for any living person identified. Keep uncleared queries local.

MyHeritage’s 2022 release described **France, Protestant Church Marriages** as an index with images from selected parishes spanning 1561–1894. Confirm the parish, year and access. Have the researcher manually search the index by the spouses’ names. Verify the spouses, marriage date and place, and any named parents on the image. Keep the index hit provisional if the image is inaccessible, and leave coverage unresolved after a miss if the parish or year was unconfirmed. [S185]

For a French vital-record search, choose **France, Church Baptisms and Civil Births**,
**France, Church Marriages and Civil Marriages**, or **France, Church Burials and Civil Deaths**
by event [S208 @2026-12-11] [S209 @2026-12-11]. The linked register can contain several act
types. If you need a different act from that register, check above and below the hit in the scan
[S208 @2026-12-11] [S210 @2026-12-11] [S211 @2026-12-11].

When revisiting an earlier search, set the Collection Catalog sort to **Last Updated**. Compare
the dates on relevant collections with the date of your earlier search and rerun the query in sets added
or revised since then [S54 @2026-11-21] [S55 @2026-11-21]. A recent update by itself establishes
nothing about the town or years added.

For a suspected death in Finnish military service, search **Finland, Second World War Casualties**
within MyHeritage’s stated 1938–1944 scope. Record unit, rank, death date and place, and burial
place separately. If the entry mentions a disappearance, capture or wound, record it as a
separate event [S137 @2026-11-23]. When the death is uncertain or falls outside
the stated span, check the National Archives of Finland’s guide for the service card
(*kantakortti*) and the series for the incident [S138 @2026-11-23].

For a prisoner-of-war lead from the May–June 1940 Battle of France, search **France, World
War II Prisoners of War** [S208 @2026-12-11] [S212 @2026-12-11]. Leave captivity unresolved
after a miss. On a hit, check the unit and recorded camp and use the
list’s publication date to locate the issue through the Bibliothèque nationale de France
catalogue. Keep the publication date separate from the capture date
[S212 @2026-12-11] [S213 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Names, enlistment dates and residences that identify anyone who may be living go to MyHeritage or Research Indiana when a Guard index query runs. Keep identifying terms local until the gate is answered.

For Indiana Guard service, search **Indiana National Guard** by name and add a supported
enlistment date or residence to distinguish candidates. MyHeritage describes its span as
1885–1949 [S314 @2026-12-12] [S323 @2026-12-12]. Use the Indiana State Archives’ **Indiana
National Guard 1898–1940** index to locate the enlistment papers or card for that entry period.
Keep enlistments outside those years open after a miss in the state index [S324 @2026-12-12].

For a U.S. Army casualty in Korea, check **Korean War Casualties, 1950–1957**. The MyHeritage
collection is Army-only and includes nonfatal casualties [S220 @2026-12-11] [S222 @2026-12-11].
Read the casualty type before recording a death. For a death or missing-in-action lead in
another U.S. branch, use the DCAS Korean War extract through the
[U.S. military recipe](us-20th-century-military-service-reconstruction.md) [S223 @2026-12-11].

For a British Army prisoner in German custody, check **British Army Prisoners of War Held in
German Camps, 1939–1945**. Include camps in German-occupied territory. Compare rank and
regiment before using the reported camp as a lead. Leave captivity elsewhere unresolved
after a miss [S220 @2026-12-11] [S224 @2026-12-11].

For a British military honour recommendation, check **United Kingdom, Recommendations for
Military Honours and Awards, 1935–1990** [S220 @2026-12-11] [S225 @2026-12-11]
[S226 @2026-12-11]. Use the indexed announcement date, when given, to find the corresponding
issue of *The London Gazette*. Verify the published award before recording it as conferred
[S226 @2026-12-11] [S227 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Names, residence and death details that identify anyone who may be living go to MyHeritage or Sotasurmasampo in the war-victim query. Keep identifying terms local until the gate is answered.

For a possible war-related death in Finland in 1914–1922, check **Finland, War Victims,
1914–1922**. Include the Finnish Civil War and the Kindred Nations Wars alongside the First
World War. Record the stated cause of death and any imprisonment date separately from military
status [S195 @2026-12-11] [S200 @2026-12-11]. After a miss, try Sotasurmasampo by name,
home locality or death date [S201 @2026-12-11].

For an 1851 Scottish household, check the **1851 Scotland Census Extract** for a lead and
confirm access in the user's account [S52 @2026-11-21]. Use the locality and household details
from a hit to find the return image on Scotland's People [S77 @2026-11-21].

For a Piotrków Trybunalski birth, check **Piotrków Trybunalski Poland Births, 1808–1875**
and verify access in the user's account [S52 @2026-11-21]. The collection indexes Jewish births.
If the community or year falls outside its scope, start with the appropriate local registers
[S78 @2026-11-21] [S79 @2026-11-21].

For a Piotrków Trybunalski marriage or death, use the separate Jewish collections for
**Marriages, 1808–1870** or **Deaths, 1808–1888**. Apply the span of the event series you
need [S262 @2026-12-12] [S274 @2026-12-12] [S275 @2026-12-12].

For India, match the event to **India, Births and Baptisms, 1786–1947**,
**India, Marriages, 1792–1948**, or **India Deaths and Burials, 1719–1948**
[S82 @2026-11-21] [S83 @2026-11-21]. Check coverage of the specific place and community.
If coverage is missing or unclear, follow the family to its local religious or community
records or regional archives and keep the event unresolved [S82 @2026-11-21].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Names, event dates and places that identify anyone who may be living go to MyHeritage or FamilySearch in the Slovak register search. Keep identifying terms local until the gate is answered.

For Jewish registers in Slovakia, search **Slovakia, Church and Synagogue Books, 1592–1910**
on MyHeritage and check the congregation and year [S262 @2026-12-12] [S276 @2026-12-12].
For 1911–1935 or after a miss within the MyHeritage span, check the locality and congregation
in FamilySearch collection **1554443**. Browse the relevant images if available, since its name
index covers only some records [S277 @2026-12-12].

### 3. Run a sparse → tight → relaxed ladder

Start sparsely, select a suitable collection, then add one supported event or relative.
If candidates disappear, remove the weakest condition first. [S1, S6, H1]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A scoped query may send names, dates or places identifying people who may be living to MyHeritage. Ship names can also identify travelers in a voyage query. Hold those terms locally until the gate is answered.

Run the global search with the given name alone when that is all you know. Leave the surname,
birth year and place blank [S327 @2026-12-12] [H1 @2026-12-12].

When tree profiles crowd out documentary results, select **Historical records** on desktop
or **All Collections → Records** on mobile web if the filter is available [S95 @2026-11-22]. Log that
scope. Search Connect lists other users’ queries under **Family Trees** [S97 @2026-11-22]. Switch
back to **All Collections** for a separate pass if you need tree leads [S95 @2026-11-22].

In card view, check the icon beneath the result name. A folded-corner page marks a
historical-record result and a branch marks a tree result [S327 @2026-12-12] [S328 @2026-12-12].
Read the collection name to identify the source behind either result.

After opening a hit, return to the search-results tab. In card view, a dark gray title marks
a hit you opened [S327 @2026-12-12] [H1 @2026-12-12]. Use the color to find unopened hits and
the research log to track which ones you evaluated.

Before running a sensitive query, check **My Privacy → My member preferences → Enable Search
Connect**. Have the user clear that option if they want to keep their search terms out of Search
Connect and disable recent searches [S95 @2026-11-22] [S96 @2026-11-22]. Search Connect can expose query details to
other members [S97 @2026-11-22]. Keep the research log local if the query must stay private.

**Privacy gate:** <!-- privacy-gate: publish --> Search Connect makes the user’s member details, family-site list and historical query terms visible to other MyHeritage members who find the entry. Those terms can include names, dates and places identifying people who may be living. Clear the gate before enabling the setting.

To let members researching the same names find the user’s searches, have the user select
**Enable Search Connect™** under **My Privacy → My member preferences** and click **Save**
[S308 @2026-12-12] [S309 @2026-12-12] [S97 @2026-12-12]. Leave the setting off if the gate cannot
cover the searches the account will save.

If a past search is missing from Search Connect, check whether the setting was off when the
query ran or was turned off later. Turning it off deletes earlier Search Connect entries, and
queries run while it is off leave no entry [S308 @2026-12-12] [S309 @2026-12-12].

If **Recent searches** is available, identify the card by the query’s name, birth year and place,
then reopen the query from that card. Log the filters you actually see before comparing the
results. Use the card’s **X** to remove it from the list. Check **Search Connect** separately
when the goal is to stop future searches from appearing there [S95 @2026-11-22].

Use the historical-record search form when an older guide directs you to the original
**AI Record Finder** Chat tab [S118 @2026-11-22]. MyHeritage retired that beta on 2024-08-09 [S117 @2026-11-22].

According to a census-search guide, start the census query signed out when you only need the
results list [S218† @2026-12-11]. MyHeritage Help confirms that searching is available without
an account [S219 @2026-12-11]. If opening a hit prompts for sign-in, have the user sign in and
check whether that record also requires a subscription [S219 @2026-12-11].

Run the target query from the category or subcategory form when you know the record type. For a
single set, open its own form from the Collection Catalog or the category's collection list. Log
that scope before returning to global search [S28 @2026-11-20] [H1 @2026-11-20].

For a yearbook or other school publication, narrow the results to **Schools & Universities** in
the left-hand **NARROW DOWN** panel. Use **Publication title**, **Publication date** or **Publication place**
for the clues you have about the publication itself
[S327 @2026-12-12] [H1 @2026-12-12] [S329 @2026-12-12].

On desktop, hover over the filter you want to relax in the search form above the results and
click its **X** [S327 @2026-12-12] [H1 @2026-12-12]. Rerun with the other fields in place.

For family mentions that a global full-name search could bury, run a surname-only search.
In the left-hand **NARROW DOWN** panel, inspect **Books & Publications** and **Newspapers**
separately before ruling out either type of material
[S295 @2026-12-12] [H1 @2026-12-12] [S229 @2026-12-12] [S296 @2026-12-12].

For a death-related query, open **Birth, Marriage & Death** and choose **Death, Burial, Cemetery &
Obituaries** under **Narrow down by category** [S256 @2026-12-12] [S257 @2026-12-12]. Use the
**Death / Burial** fields for the known death or burial date and place [S258 @2026-12-12].

After a death certificate search misses, search a burial collection and an obituary index that
cover the locality and years. Try **BillionGraves** within MyHeritage for a gravestone lead
[S256 @2026-12-12] [S259 @2026-12-12]. Log any hit under its actual record type and leave the
certificate search open.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the Rochester burial collection’s return scope and account access. Clear the exact identifying search terms and destination through the [privacy gate](../SKILL.md#privacy-gate) before entry, including permission for any living person identified. Keep uncleared queries local.

A publisher search-result snippet from MyHeritage’s 2024 announcement describes burial registers for Kent’s Archdeaconry of Rochester starting in 1538 [S332†]. Confirm the target parish and year in the collection and check access. Have the researcher manually search the Rochester burial collection by the deceased person’s name. Check the register entry for residence, burial date and place, and any named parents or spouse. Record a death date only if the entry states it separately.

When a global search for a birth record returns too many hits, choose **Birth, Marriage & Death**
in the left-hand results panel and narrow to a relevant collection if needed
[S247 @2026-12-11] [H1 @2026-12-11].

For a known birth date or birthplace, open **+ More → Life Events → Birth** and enter the clue in
the corresponding event field. Use just the year when that is all you know. If the filtered search
misses, clear **Birth** with its **X** and rerun before widening the collection scope
[S247 @2026-12-11] [H1 @2026-12-11].

When you know the marriage locality but neither spouse’s name, try **Marriage → Place** on the
**Marriage & Divorce** form with all name fields blank
[S242 @2026-12-11] [S243 @2026-12-11] [H1 @2026-12-11].

After a global or category search misses, rerun the sparse query from the likely individual
collection’s own form [S235 @2026-12-11] [S55 @2026-12-11]. Use the related collections below
the description, where shown, to shortlist other sets that cover the locality and years
[S235 @2026-12-11] [S236 @2026-12-11].

When several databases could cover a migration, run the **Immigration & Emigration Records**
category search before narrowing to one named database. Keep passenger arrivals, immigration
cards and registers in scope [S235 @2026-12-11] [S238 @2026-12-11].

When a family story gives a port, use it to shortlist passenger-list collections. If a
name search misses, try the reported voyage year or ship in a collection that offers the
corresponding field [S292 @2026-12-12]. For a possible New York arrival, use **Arrival year**
or **Ship name** in **Ellis Island and Other New York Passenger Lists, 1820–1957**
[H1 @2026-12-12] [S293 @2026-12-12]. If you know the passenger’s place of origin, narrow to that
collection and test the clue in **Origin** [S327 @2026-12-12] [H1 @2026-12-12] [S293 @2026-12-12].
Test uncertain clues separately and check the voyage on the manifest.

To narrow an existing general search to military records, select **Military** in the left-hand
results panel and check which filters remain before comparing the two result sets
[S220 @2026-12-11] [H1 @2026-12-11].

To search again within the collection that produced a military hit, use the search link by the
collection description on the record page when it appears. If it is absent, use the collection
title to reopen its own search form from the catalog [S220 @2026-12-11] [S55 @2026-12-11].

Enter the known name to reveal its field-level matching options. Use the controls that appear
to require an exact name match or admit spelling variants or initials
[S327 @2026-12-12] [H1 @2026-12-12].

Keep the all-terms exact-match switch off for the sparse baseline. Use field-level name matching
when only the name should be exact. Turn on all-terms exact matching only when you intend to
require exact matches on all the entered terms [S28 @2026-11-20] [H1 @2026-11-20].

When the census form offers separate name controls, set given-name and surname matching
independently [S280 @2026-12-12] [H1 @2026-12-12]. When the surname must match and the given name
may be a nickname or alternate spelling, require the surname’s exact spelling and allow given-name
variants. Reverse the settings when only the given name must match.

MyHeritage’s census guide describes the search engine inferring a likely gender from the given
name [S280 @2026-12-12]. After a census name search misses, rerun with the given name blank if
that inference could matter [H1 @2026-12-12]. Keep the other fields fixed and leave the reason for
the miss open.

For an estimated year in a marriage search, use the year field for the event (**Birth** or
**Marriage**). Leave the field’s **Match year exactly** option off when offered
[S242 @2026-12-11] [S243 @2026-12-11] [H1 @2026-12-11].

**Synthetic walk-through:** Anna Weiss's marriage in 1911 is documented; birth in 1887 and
Millford birthplace are estimates. Suppose requiring exact spelling and both estimates fails.

1. **Sparse:** In a suitable marriage collection, search Anna Weiss without birth year/place;
   keep exact given-name matching enabled.
2. **Tight:** Keep that exact-name constraint and add only the documented marriage year, 1911;
   compare the returned candidates.
3. **Relax:** Keep the collection and 1911; loosen exact given-name matching to admit initials
   or variants where the form supports them. Inspect each candidate's original wording.

These are proposed queries, not reported results. Keep each attempt and its reason in the ledger.

For a common first name and surname, try a documented, distinctive middle name as a separate
**Keywords** query under **+ More**, if the form offers it [S66 @2026-11-21] [H1 @2026-11-21].
Compare it with the baseline before requiring that middle name in later searches.

### 4. Search the name as it might actually have appeared

Create a short variant list: native spelling, maiden and married surnames, familiar given name,
initials and middle names. Try fictional Anna Maria Weiss as Anna Weiss and Maria Weiss, then the
documented married surname. Use offered initials matching or exact-spelling controls consciously. [H1]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The name used in the phonetic query goes to MyHeritage. Keep it local until the gate is answered if it identifies anyone who may be living.

For a phonetic pass, type the name as spelled and leave **Match name exactly** off. MyHeritage
tries sound-alike spellings in the ordinary name search [S19 @2026-12-11] [S216 @2026-12-11].
Keep Soundex codes for indexes that use them [S217 @2026-12-11].

Do not type `*` or `?` into a MyHeritage name field to generate variants. MyHeritage's search-engine
help documents exact-match, spelling-variation and initials options and no wildcard syntax
[H1 @2026-11-12].

A Family Tree Magazine guide last updated in November 2026 reports that MyHeritage
supports neither character [S18 @2026-11-16], and MyHeritage's Knowledge Base says its own variant
matching should make wildcards unnecessary [S19 @2026-11-16]. A 2025 MyHeritage blog post gives `*`
a fixed letter range [S17 @2026-11-16]; neither that help page nor the Knowledge Base article
documents the rule, so do not adopt it.
Admit variants with the spelling-variation option and enter each listed spelling as its own query.
A wildcard query that returns nothing has not searched the variants.

An exact form can reduce a common-name result set, but also exclude abbreviated or reordered text.
In newspapers, a woman may appear under her husband's name or an honorific. Test those forms as
separate leads; do not turn a familiar name or shared surname into an identity conclusion. [S1, S3, H5]

For a known deceased person in the **Index to Soviet Extraordinary Commission Pinsk Records from
JewishGen**, try the surname alone or with the given-name initial. The index can reduce the given
name to an initial, so a compulsory full name can hide a candidate [S29 @2026-11-20] [S31 @2026-11-20].

### 5. Preserve native names beneath translated results

MyHeritage's Global Name Translation can match name versions, nicknames and different alphabets,
and transliterate returned names into the query language. That convenience can hide the precise
original spelling. Save the native name alongside the displayed version. [S1, S4, H4]

In the search form, the filters under **+ More** include an option to show results from other
languages [H1 @2026-11-12]. Record its state with each query. With the option off, a zero says
nothing about records in other languages or scripts. With it on, a zero still does not prove
absence. In the Internet Archive capture of 2026-07-17 of a MyHeritage collection page, the search
form's tooltip says a translation shown in square brackets is not in the original data and may be
inaccurate [H12 @2026-11-12].

Where possible, inspect the original record and retry a documented native spelling separately.
Treat plausible name equivalents as search alternatives, not interchangeable evidence. Ask a
qualified reader about ambiguous letters; verify transcription and translation as separate tasks.

### 6. Attach every date to the event it describes

Distinguish birth, marriage, death, residence and publication dates before choosing a field.
Current search forms support year or full-date entry; use the precision the evidence warrants.
If a range control is unavailable, test neighboring years separately or omit the weak date. [H1]

A school yearbook's publication year differs from a pupil's birth year. A birth year inferred from
grade or age remains an estimate. An obituary's publication date may follow the death; an article
can commemorate an event decades earlier. Do not force all those dates into birth-year search. [S3, S6]

In **Avelim – Israeli Obituaries**, keep the Hebrew and civil calendar dates as two
representations of the notice’s publication date. Read the notice for an explicit death date,
and record any relationship named in a dedication with the wording that establishes it
[S177 @2026-12-11] [S178 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Names and event dates that identify anyone who may be living go to MyHeritage in the Karelia burial query. Keep those terms local until the gate is answered.

In **Finland, Karelia Deaths and Burials**, try known death and burial dates in separate queries
using the shared date field [S162 @2026-12-11]. On a hit, keep the death and burial dates
separate. Use the birth date, residence and father’s name when given to distinguish namesakes,
and note other relatives named in the entry [S158 @2026-12-11] [S162 @2026-12-11].

In a civil registration index, verify whether a quarter denotes registration rather than birth;
keep certificate volume/page locators. A pension file can be created years after military service:
do not restrict discovery to the war years alone. [S5, S9]

For a historical U.S. federal military pension, use a widow’s claim as a lead to the veteran’s
death. Read the application and supporting papers for a stated death date. Keep the death date
open when the entry gives only the claimant’s status or the date of the claim [S235, S237].

If a **Germany, Hesse, Deaths** hit shows a death before 1850 that predates the indexed birth,
check both dates on the certificate. Look for a death year beginning `19` where the index gives
`18` [S297]. Preserve the indexed dates in the log and adopt a corrected year only if the image
supports it.

When a marriage index gives both a license issue date and a marriage date, log them separately.
If the entry gives only the issue date, leave the ceremony date open and look for a completed
certificate or return that records it. [S23, S24]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The spouses’ names and any event details identifying people who may be living go to MyHeritage in the Cuyahoga marriage search. Keep identifying terms local until the gate is answered.

Search **Ohio, Cuyahoga County Marriages and Banns** for the couple and read the image.
A marriage by banns can appear as an officiant’s return. Record the date and place of the
ceremony when the entry says it was performed. If the image records only an announcement,
record the bann date and place and keep the ceremony open. Check the county marriage volumes
for a return [S166 @2026-12-11] [S170 @2026-12-11] [S171 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Names of spouses or parents and any dates identifying people who may be living go to MyHeritage in the Vaud marriage search. Keep identifying terms local until the gate is answered.

In **Switzerland, Vaud, Civil Registration of Marriages and Banns, 1817–1929**, start with
the couple’s names when you know only the bann date. Leave the marriage-date field blank for
that pass. Compare any recorded residences or parents to distinguish couples. Check what
event the underlying entry records. If it is a bann, log its date and place under banns and
look for the marriage in the Vaud register series for the locality and year
[S174 @2026-12-11] [S175 @2026-12-11] [S176 @2026-12-11].

In **New York, Chemung County Births**, keep the child's birth date and the announcement's
publication date in separate fields. Use the surname and parents to identify the intended
notice [S61 @2026-11-21]. Use the publication date to locate the issue in the Chemung County
Library District's newspaper holdings. A missing notice leaves the civil birth entry open
[S63 @2026-11-21].

### 7. Separate the person's place from the record's place

Identify birthplace, residence, event location, publication town and collecting jurisdiction.
A fictional death in Millford may be reported by a newspaper published in nearby Ashbridge.
Try Millford as a keyword while broadening the publication-place restriction. [S6]

Check neighboring towns, historical spellings and jurisdictions created by border changes.
Search the countries under which the locality's records might be cataloged, then inspect the
collection description. A modern national filter can conceal records organized another way. [S1, S5]

Parse a MyHeritage French place label from the country end. Work back through region and
département to the commune, allowing for an extra town or village at the start. Check the
original or the historical finding aid for any canton or arrondissement you need, since the
display usually omits those levels [S208 @2026-12-11].

A Germany birthplace can appear in a U.S. census return [S8]. Follow the collection title and its creator to identify the source. Conversely, U.S. nationals who served with Canadian forces may appear in Canadian military records [S9]. Record the person’s role and the jurisdiction responsible for the record separately.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Names, birthplaces or other search details identifying people who may be living go to MyHeritage when the query runs. Keep those details local until the gate is answered.

For a Maine marriage from 1977 onward, search **Maine, Marriages** by either spouse’s name and
add the marriage date when known. On a hit, keep each spouse’s residence under their own name and
leave the ceremony locality open if the entry supplies only residences [S314 @2026-12-12]
[S325 @2026-12-12]. Use the separate **Maine Marriages, 1892–1966** index for that earlier span
and mark 1967–1976 as a gap between the two MyHeritage indexes [S325 @2026-12-12] [S326 @2026-12-12].

Check **Germany, Revoked Citizenships and Property Seizures from JewishGen** for 1933–1945
citizenship, property or business sanctions. Keep former German residents and people in annexed parts of
Czechoslovakia in scope. Read the type of action and last residence before interpreting the entry
[S29 @2026-11-20] [S32 @2026-11-20].

In **Belarus, Jewish Marriage Records from JewishGen**, preserve the indexed marriage place
and filing place under their own labels when both are given. Use the filing place to identify
the register. Confirm the ceremony locality in the original before assigning it from an index
field that may refer to registration [S185 @2026-12-11] [S186 @2026-12-11] [S187 @2026-12-11].

Include the **Lithuanian-Jewish Revision Lists from LitvakSIG** for a relevant locality now in
Poland or Belarus. Check the historical district and nearby places of registration, even if the
family lived elsewhere. Check which years survive before interpreting a gap in the results
[S102 @2026-11-22] [S103 @2026-11-22] [S104 @2026-11-22].

For an interwar Lithuanian identity or residence lead, search **Lithuania Internal Passports,
1919–1940** [S262 @2026-12-12] [S269 @2026-12-12]. Use the application and its supporting papers
to distinguish the place of application, reported birthplace and earlier residence. An internal
passport served as identification. Establish any border crossing from travel records
[S270 @2026-12-12].

For an interwar Riga residence lead, search **Latvia, Riga Internal Passport Holders Index,
1918–1940** and confirm the **Free** label before relying on access
[S262 @2026-12-12] [S271 @2026-12-12]. The Riga Prefecture passport holdings include people who
exchanged passports there or died in Riga. Leave residence unresolved after a miss
[S272 @2026-12-12].

For a historical telephone listing in Mandatory Palestine, search **Eretz Israel Telephone
Directory, 1944**. Check the regional volume for Jerusalem and the South, Jaffa–Tel Aviv and
the West, or Haifa and the North. Use a hit as a listing for that edition and leave the residence
of an unlisted person unresolved [S262 @2026-12-12] [S78 @2026-12-12] [S268 @2026-12-12].

For possible Jewish partisan service in wartime Belarus, search **List of Partisans from
Belarus, 1941–1945**. Use the original list to establish the unit and its location when the
index gives only the person. Keep the unit’s location separate from the person’s home
[S262 @2026-12-12] [S273 @2026-12-12].

For Spanish Civil War exile research, try **Spain, Migration to the Americas, 1880–1930** without
requiring the title's date range or a Spanish birthplace [S35 @2026-11-20] [S36 @2026-11-20].
MyHeritage illustrates that exception with a 1942 Mexican immigration entry for an exile born in
Paris who had lived in Valencia [S35 @2026-11-20].

In **France, Naturalizations**, use the decree date from the index to find the published decree.
Check both the *Bulletin des lois* and the *Journal officiel* for publication in 1924–1930.
Residence in France leaves naturalization an open question
[S37 @2026-11-20] [S38 @2026-11-20] [S39 @2026-11-20].

Check **Netherlands, Batavian-French Army Studbooks, 1795–1813** when service may have
crossed Dutch and French commands [S58 @2026-11-21]. For the Dutch studbooks, use the
Nationaal Archief's inventory **2.01.15** and record the inventory item and folio. If a name
is missing, check the supplementary extracts before drawing a conclusion about the person's
service [S64 @2026-11-21].

If an arrival search fails for a traveler who may have sailed from Gothenburg, try
**Sweden, Gothenburg, Passenger Lists 1869–1951**. Use the departure date, transit port and
destination, where shown, to choose the next passenger list. Keep the Swedish departure
and the eventual arrival as distinct events [S71 @2026-11-21] [S72 @2026-11-21].

For a deceased traveler who may have booked with the Holland America Line, search MyHeritage
collection **20275, Netherlands, Holland-America Line, Passenger Lists**, for 1900–1969. Keep the
booking place, departure port and date, ship, and recorded arrival place in separate fields
[S134 @2026-11-23] [S135 @2026-11-23]. Check the Rotterdam City Archives scan and its passenger
count. A group booking can carry only the booker’s name. If a suspected companion is missing
from the list, try the booker in MyHeritage and check an arrival manifest for the voyage
[S136 @2026-11-23].

### 8. Find the target through a better-documented relative

Use the additional-fields control, currently labelled **+More**, for relatives, life events,
keywords or gender where offered. Test a known parent or spouse when the target's own name or
dates are missing. Avoid filling every relative field with guesses. [S1, H1]

Alternatively search the relative directly, then inspect their household or named associates.
In passenger records a person can appear as a destination contact or relative remaining abroad,
as well as a traveler. Read the role and column: a name hit does not establish immigration. [S5]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> If the query identifies anyone who may be living, their name or other identifying terms go to MyHeritage. Hold the query locally until the gate is answered.

For a Karelian child, search **Finland, Karelia, Pre Confirmation Rolls** (1859–1921), including
1917–1921, which fall beyond FamilySearch’s **Finland, Church Census and Pre-Confirmation Books**
[S314 @2026-12-12] [S317 @2026-12-12] [S318 @2026-12-12]. If the child’s name search misses,
try a known parent in the **Father** or **Mother** field. Compare the child’s birth date, parish
and residence with the household you are tracing [S317 @2026-12-12].

In **Mandatory Palestine Naturalization Applications, 1937–1947**, search under the head of
the family as well when looking for a spouse or child. The applications are organized by family
head and can include accompanying relatives. Keep the application and any grant of citizenship
as separate findings [S262 @2026-12-12] [S267 @2026-12-12].

For a crowded marriage search, test one documented child’s name under **Add details** when the
form offers a child field. Keep the earlier query for comparison [S242 @2026-12-11] [H1 @2026-12-11].

Run a parent-name search with the principal's name blank. In MyHeritage's **New York City Births,
1866–1909**, start with the **Mother** field and inspect the child's recorded name in the hit
[S20 @2026-11-18] [S21 @2026-11-18]. In **New York City Marriages, 1866–1949**, try a known parent
of either spouse, since MyHeritage indexes parents as searchable people [S20 @2026-11-18].

### 9. Replace a weak name with a distinctive contextual clue

In a text-searchable collection, try an address, occupation, employer, school activity, place,
relative or unusual event. For fictional Samuel Reed, compare his name plus Oak Street with his
name plus a documented workshop. Search the strongest clues separately when their combination fails.

A property advertisement or legal notice may identify an address without naming the ancestor.
Use period occupation terms, street-name variants and relevant local vocabulary. A contextual hit
locates a page to read; it does not establish who occupied the address at another date. [S2, S3, S6]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Town or historical occupation terms and any accompanying names that identify anyone who may be living go to MyHeritage in the census keyword search. Keep identifying terms local until the gate is answered.

Try a documented town or historical occupation in **Keywords** when the census form offers that
field, as in MyHeritage’s 1950 U.S. census search [S280 @2026-12-12] [S281 @2026-12-12]. Run one
clue at a time. Keywords can match across fields, so check the return for the field and the
person the clue describes [S280 @2026-12-12].

For a documented local business, locality and period, consider an available local school yearbook
from that period and inspect its actual advertising section, often near the back. The business
owner need not be known as a pupil. Record the school, edition/year and page or image locator
with the advertisement's literal business name, address and any pictured premises, then seek
corroborating records. An advertisement alone does not establish ownership, school attendance
or patronage. Keep an unavailable edition or uninspected section as a gap. [S10, S11]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A relative’s name used as a cemetery keyword goes to MyHeritage. Keep the name local if the relative may be living until the gate is answered.

In **Canada, Gravestones and Memorials**, run a documented relative’s name in **Keywords**.
That searches the inscription transcription, where a person can be mentioned without being the
principal name in the entry. Check the inscription before assigning the principal’s dates or
burial place to the relative [S111 @2026-11-22] [S112 @2026-11-22].

### 10. Move from a person-name index to full text when available

Check whether the same material has a structured name index and a full-text counterpart.
Names can be visible on a page but absent from the extracted name index. Search an available
text version with a surname, nickname, school or activity, then inspect the page. [S6]

Record that these are two retrieval routes into the same underlying material, not two independent
witnesses. Do not presume that every collection offers both. If the catalog or description gives
only an index, follow its source information rather than inventing a hidden full-text interface.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A surname or keyword identifying anyone who may be living goes to MyHeritage in the book search. Keep identifying terms local until the gate is answered.

For a MyHeritage local-history search, start with the locality in **Publication title** or
**Keywords** under **Books & Publications**. Once you identify a book, keep its title in
**Publication title** and add the surname or other search terms for that book. Use
**Publication place** only for the book’s place of publication
[S228 @2026-12-11] [S229 @2026-12-11] [S230 @2026-12-11].

### 11. Diagnose OCR with the page, then change the query

Compare a returned page with its OCR text when available. Look for damaged print, misread letters,
columns read out of order and names split across lines. A printed Rosen- at one line's end and
berg at the next can defeat a search that expects the joined spelling. [S1, S3]

Try another documented name form, drop an exact-name restriction, or replace the name with a
distinctive contextual keyword. Adapt to a misreading actually observed on the page rather than
generating endless arbitrary typos. If text recovery fails, browse the likely issue or section.
Do not assume wildcard, Boolean or quoted-phrase syntax works without current documentation.

In the OldNews page viewer, open the full-page OCR to compare a difficult hit with the scan.
If the print is faint, adjust the viewer’s contrast or brightness before marking the passage
unreadable. Transcribe from the page image [H6 @2026-11-23] [S125 @2026-11-23].

### 12. Search newspaper images and extracted records as complementary routes

MyHeritage's **Names & Stories** collections offer structured records extracted from newspapers;
OldNews offers newspaper material to search and read. For covered material, try structured event
and relative fields. Follow the record's OldNews link or **View full newspaper page** control to
read the printed article; record any access restriction. If one route fails, try the other with
name variants or contextual words. [S7, H6, H7]

Extracted event dates or expanded relatives' names can be inferred from the article's wording.
Compare each field with the printed statement and label an inference instead of treating it as a
verbatim fact. Check each service's actual title/date coverage; their holdings need not coincide.

For example, a printed age can produce an indexed birth year that never appears in the article.
Search the literal name and reported age or relative in full text, rather than requiring that
derived year. An expanded parent's surname also need not occur as a complete printed name.

These records were extracted by AI, and each carries an article summary that AI generated
[H7 @2026-11-12]. MyHeritage's collection page, in its Internet Archive capture of 2026-07-17,
warns of mistakes such as incorrect relationships and advises reading the scanned page
[H12 @2026-11-12]. Use the summary only to find the article, and quote and cite only the printed
article.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Names, relationships and event dates that identify anyone who may be living go to MyHeritage in newspaper, obituary and funeral home notice searches. Those details go to OldNews when the standalone search runs. Keep those query terms local until the gate is answered.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Names and any event details identifying people who may be living go to The Jewish Chronicle when its own archive search runs. Keep identifying terms local until the gate is answered.

For questions about a living person’s current address or phone number, follow the
[Living people rule](../SKILL.md#living-people) and work from the materials the user supplied.

For a mention in **The Jewish Chronicle**, run a name search in the named MyHeritage collection
[S262 @2026-12-12] [S278 @2026-12-12]. After a miss or if the issue is unavailable there, search
the newspaper’s own archive. Use the issue date when known to verify the printed mention
[S279 @2026-12-12].

In a standalone OldNews search, use **More options** under **Publication year**. Select
**Match year exactly** for a known year or **Year range** for explicit bounds. For a known issue,
choose **Exact date** and enter its publication day, month and year. Broaden the bounds when the
publication date is uncertain [S124 @2026-11-23]. The results also offer **Publication date**
and **Publication name** filters. Use the latter to select the verified newspaper title and
check the publication locality if titles are similar [H6 @2026-11-23] [S123 @2026-11-23] [S125 @2026-11-23].

Set **Publication place** to the newspaper’s locality or country. Use **Place must match**
when the search requires that publication place. Clear it and widen the place for possible
coverage from other cities or countries. Put the event place in the terms if it helps identify
the story [H6 @2026-11-23] [S125 @2026-11-23] [S126 @2026-11-23].

In the Collection Catalog, look up **OldNews** and the publication’s state or country. Open a
grouped **Names & Stories** collection when that state appears among several in its title.
For example, Ohio shares a collection with Indiana and Michigan. Check the newspaper’s city
and years before treating a search in the group as coverage of that title [S86 @2026-11-22] [S87 @2026-11-22] [S88 @2026-11-22].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify this structured Spanish newspaper collection’s return scope and account access. Clear the exact identifying search terms and destination through the [privacy gate](../SKILL.md#privacy-gate) before entry, including permission for any living person identified. Keep uncleared queries local.

Have the researcher manually search MyHeritage’s **Spain, Names & Stories in Newspapers** by name. Compare extracted relationships, places, occupations and institutions to distinguish candidates. Use the snippet, AI summary and article OCR to locate the passage. All three come from the same article. Keep the newspaper title, publication place and issue date together, with the event date recorded separately. [S334 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: link --> Verify the OldNews page and authorized account, the exact record or person identifiers and other values sent by the link or any redirect, and every returned field or image. Clear all identifying details for each destination and obtain any required permission from living people. Keep the link unopened if the destination, exact return scope, access or permissions remain unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before opening.

Check access to the OldNews scan separately from access to the MyHeritage record. After clearing this separate link checkpoint, have the researcher manually open the verified OldNews link from the record when it points to the matching page and the account can open it. Verify the wording on the scan before quoting it. If access is blocked, use the visible issue details to look for the page elsewhere and keep the extract provisional. [S334 @2026-12-20]

After a **Names & Stories** miss in the event’s state, repeat the name search in other
publication groups, including distant states. Choose the group by the paper’s publication locality.
Leave the **Publication** place blank when you do not know the paper’s locality
[S172 @2026-12-11] [S173 @2026-12-11].

Alongside OldNews, try **Newspaper Name Index, USA, Canada, and Australia** for a U.S. or
Canadian paper. This structured index has a **Spouse** field and applies synonym matching
differently to given names and surnames. Use a known spouse as a separate pass, and try
documented surname forms explicitly. Keep the publication title, place and date from a hit to
retrieve the page [S86 @2026-11-22] [S89 @2026-11-22] [S90 @2026-11-22].

After a name-index miss, use **Browse by location** on OldNews. Drill down to the newspaper’s
publication locality and check the listed titles and date spans [S86 @2026-11-22] [S91 @2026-11-22] [S92 @2026-11-22]. If the town’s
paper is missing or the story might have been reported elsewhere, check nearby publications and
titles from towns where relatives lived at the time [S86 @2026-11-22]. Seek any uncovered title or year in
another holding.

When OldNews lacks a Canadian issue, search **Canada Newspapers, 1752–2007** for an English-language
title or **Canada, French Newspapers 1807–2007** for a French-language one
[S304 @2026-12-12] [S305 @2026-12-12] [S306 @2026-12-12]. If the publication language is uncertain,
check both collections for the title and issue. Check other holdings for issues after 2007.

For a Nordic title, compare the title and year listed on OldNews with the coverage of
MyHeritage’s **Nordic Newspapers from OldNews.com** before repeating a query. Record any issue
found through both routes once [S126 @2026-11-23] [S127 @2026-11-23]. For a Fraktur title in the
covered material, retry an earlier OCR miss on OldNews. Browse the likely issue if the text query still
misses [S126 @2026-11-23] [S128 @2026-11-23].

For a death notice, try the separate **Obituary Index from OldNews.com** for Australia, Canada
or the United States. Choose the index by the newspaper’s publication country. Keep the death
or burial details separate from the obituary’s publication place and date [S86 @2026-11-22] [S119 @2026-11-22] [S120 @2026-11-22] [S121 @2026-11-22].

In those obituary indexes, search the deceased person’s name with a known **Birth** or
**Death / Burial** date. For a crowded result set, try one parent at a time under **Add details**
using **Father** or **Mother** [S294 @2026-12-12] [S119 @2026-12-12] [S120 @2026-12-12]
[S121 @2026-12-12]. Compare the deceased person’s residence when a hit supplies it
[S119 @2026-12-12] [S120 @2026-12-12] [S121 @2026-12-12].

For a U.S. or Canadian notice missing from OldNews, search the separate **United States and
Canada, Index of Obituaries, 1900–2019** when the expected publication year fits
[S304 @2026-12-12] [S307 @2026-12-12]. Use the publication listed in a hit to find the original notice.

For a U.S. funeral home notice, search **Newspaper and Funeral Home Obituaries** (collection
10146, also displayed as **Tributes.com**) alongside the OldNews obituary index. Use the notice’s
named relatives and occupation, when given, to distinguish candidates
[S256 @2026-12-12] [S260 @2026-12-12] [S261 @2026-12-12].

For a U.S. obituary, check **Record Matches** for the deceased person and for relatives already in
the user’s MyHeritage tree [S240 @2026-12-11] [S233 @2026-12-11]. A newspaper match can lead to
an obituary in which that person is mentioned. Check who the notice is about on the printed page
and continue the manual search after a miss [S240 @2026-12-11] [S241 @2026-12-11].

For newspaper wedding leads, check the country’s **Marriages from Newspapers on OldNews.com**
collection for the United States, Australia, Canada or New Zealand [S86 @2026-11-22] [S87 @2026-11-22] [S93 @2026-11-22] [S94 @2026-11-22].
Read the actual notice and classify it as a marriage report, engagement, license, divorce
or advance announcement. Record a planned wedding date separately from publication and look
for evidence of the ceremony. If a couple-name query misses, try the known officiant or
attendant as a separate text or **Keywords** query where available [S93 @2026-11-22] [S94 @2026-11-22].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the Australian Names & Stories collection’s return scope and account access. Clear the exact identifying search terms and destination through the [privacy gate](../SKILL.md#privacy-gate) before entry, including permission for any living person identified. Keep uncleared queries local.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the Australian gazette collection’s return scope and account access. Clear the exact identifying search terms and destination through the [privacy gate](../SKILL.md#privacy-gate) before entry, including permission for any living person identified. Keep uncleared queries local.

For an Australian event missing from the civil records you checked, verify title and date coverage and access for the two MyHeritage collections. Have the researcher manually search **Australia, Names & Stories in Newspapers from OldNews.com** by the person’s name for family mentions. Have them run a separate name search in **Australia Gazettes from OldNews.com** for gazette notices. Read the published item on a hit. For a known issue that is unavailable, use its title and date to look for it in another holding. [S333]

For a known Australian title, check **Australia Newspapers** alongside the OldNews indexes.
The scans for that OCR collection come from the National Library of Australia’s Trove. Use the
paper, issue date and page from the hit to identify the same issue in Trove [S105 @2026-11-22] [S107 @2026-11-22].

Match the publication locality to the stated scope of the OCR collection. **Poland Newspapers
from OldNews.com** uses modern Polish borders [S113 @2026-11-22] [S122 @2026-11-22]. **Baltic Newspapers from OldNews.com**
lists coverage in Latvia and Estonia [S113 @2026-11-22]. For a historical locality outside those bounds,
look for the paper under the country that now contains the town or in another holding.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the Spanish newspaper collection’s return scope and account access. Clear the exact identifying search terms and destination through the [privacy gate](../SKILL.md#privacy-gate) before entry, including permission for any living person identified. Keep uncleared queries local.

MyHeritage’s 2025 release described **Spain Newspapers from OldNews.com** as OCR of Spanish newspapers and gazettes, focused mainly on the late 1600s to the early 2000s. Check the exact title and issue coverage and confirm access. Have the researcher manually search the collection’s OCR by the person’s name for news reports, vital notices or obituaries. Read the printed page for what it says about the event. After an OCR miss, browse the likely issue if it is available. [S174]

For a **Names & Stories** wedding search, try the documented marriage date in the event field.
The index can resolve relative wording using the issue date. For a wife named by given name only,
try her given name with her husband's surname as a separate query. Transcribe the words from the
scan and label any date or surname that the index supplied [H7 @2026-11-20].

Look below the **Names & Stories** snippet for other indexed people when a list is shown. Verify
each person's role on the printed page before treating them as a relative [H7 @2026-11-20].

For France, check both **France, Names & Stories in Newspapers** and **France, Names & Stories in
Newspapers from OldNews.com**. Use the OCR and Gallica scan link for the first collection and the
OldNews scan for the second. Log the newspaper, issue date and page to spot the same article in
both routes [S40 @2026-11-20] [S42 @2026-11-20] [S43 @2026-11-20] [S44 @2026-11-20].

After a French newspaper name-index miss, try a separate **Keywords** search in **France Newspapers
& Periodicals**. Check title and issue coverage even for papers published in former French
colonies or territories. MyHeritage includes selected titles from those places
[S195 @2026-12-11] [S202 @2026-12-11]. Use the publication title and date to locate the page
in Gallica and compare it with any structured hit [S202 @2026-12-11] [S203 @2026-12-11].

For the Netherlands, compare **Netherlands, Names & Stories in Newspapers** with the
issue-level **Netherlands Newspapers from OldNews.com**. In the structured result, read the
full OCR text when shown and note the paper, publication place and issue date. If the name
index misses, search the issue collection for the notice or a relative, or browse an
identified issue [S73 @2026-11-21] [S74 @2026-11-21] [S75 @2026-11-21].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Names and notice details identifying people who may be living go to MyHeritage or the Dutch government’s official publications search when you run a gazette query. Keep identifying terms local until the gate is answered.

For a Dutch bankruptcy, prenuptial agreement or naturalisation notice, check the
*Staatscourant* by publication title and year. MyHeritage advertised its Government
Gazette material from 1951 in collection 11033, whose heading may appear as **Netherlands
Newspapers from OldNews.com**. Confirm that the issue is present in the user's account
[S182 @2026-12-11] [S183 @2026-12-11].
For earlier issues, check Delpher’s title inventory. For later electronic notices, use the
*Staatscourant* filter in the Dutch government’s official publications search
[S184 @2026-12-11] [S190 @2026-12-11].

Before treating a **Names & Stories** hit as verified, use its newspaper title, publication
place and date to locate the printed page. Check the user's access to full pages on OldNews
through MyHeritage Omni or OldNews Pro. If the page is blocked, use the issue locator to seek
the same scan in another holding and keep the extract provisional
[S73 @2026-11-21] [S76 @2026-11-21] [S80 @2026-11-21].

### 13. Read beyond the highlighted hit

Read the whole article, continuation, page heading and surrounding entries. In censuses, inspect
the preceding and following pages for household continuation and nearby relatives. In yearbooks,
inspect other pages and adjacent years for the same pupil's activities and name forms. [S1, S6]

For a death or unusual incident, search later issues and other local papers: the first report may
precede a fuller obituary or correction. Preserve newspaper title, publication date, page and a
full-page copy when available, alongside any clipping. Copied reports are not independent witnesses.

In the OldNews viewer, use the arrows or page selector to check other pages of the same issue
for a continuation or related material. Record the page number for each part
[H6 @2026-11-23] [S129 @2026-11-23].

**Privacy gate:** <!-- privacy-gate: export --> The full newspaper page can include names, photos and details about anyone who may be living. Export it from OldNews to the user’s own device or local printer after clearing the gate.

When keeping an OldNews copy, check the controls available in the user’s account. Use **Download**
for the full-page JPEG and the **Print** control for a paper copy. Keep the issue and page citation
with the copy. Mark the passage separately if needed. The downloaded image omits the search
highlights [H6 @2026-11-23] [S130 @2026-11-23] [S131 @2026-11-23].

For an obituary index hit, inspect the card image before moving on to the newspaper. In
MyHeritage's **San Joaquin County Public Library Obituary Index, 1850–1991**, the card can carry
the newspaper clipping itself [S25 @2026-11-18] [S26 @2026-11-18] [S27 @2026-11-18]. Read the
clipping separately from the card's annotations.

In MyHeritage's **New York City Marriages, 1866–1949**, page through the entire result. For
1908–1937, both a Health Department certificate and a City Clerk license can document the same
marriage. MyHeritage groups them in one result when it has both [S20 @2026-11-18] [S22 @2026-11-18].
Within the City Clerk papers, check the officiant's completed certificate for witnesses
[S20 @2026-11-18]. Record their names and any historical addresses or signatures on that page
as leads for identifying them.

In MyHeritage's **New York City Deaths, 1866–1948**, check the scanned certificate for the person
who reported the death, even when the index has no reporter [S20 @2026-11-18]. Keep that role
distinct from the attending physician or the person who requested funeral services.

In **Spain, Catalonia, Barcelona Births and Baptisms, 1850–1923**, check both sets of grandparents
and the parents' birthplaces and residence. Use the grandparents to distinguish similarly named
parents and the birthplaces to choose which parish records to check next
[S40 @2026-11-20] [S41 @2026-11-20].

For a known deceased person in the Netherlands, check **Online Familieberichten (Dutch Death Notices)** in the
user's MyHeritage account and use the original Online Familieberichten project if the entry is unavailable.
Identify the item as a death announcement, funeral notice or memorial card before using its dates
[S52 @2026-11-21] [S81 @2026-11-21].

In **England, Funeral Notices and Obituaries** and **Wales, Funeral Notices and Obituaries**,
use any last and former residences to distinguish candidates. To locate the original obituary,
use the newspaper title and its publication place and date. Keep those separate from the
deceased's residence and death date [S58 @2026-11-21].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Names and historical places identifying people who may be living go to MyHeritage when you run the census query. Keep those terms local until the gate is answered.

For a farmer in 1856, search **Greece, Farmers Census 1856** and compare the indexed birth year
and residence with the linked scan when available [S314 @2026-12-12] [S319 @2026-12-12]. If the
register gives an age, record it as written and treat the derived birth year as an estimate.
Copy a father’s initial as written and leave his full name open [S320 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the Swedish census collection’s return scope and account access. Clear the exact identifying search terms and destination through the [privacy gate](../SKILL.md#privacy-gate) before entry, including permission for any living person identified. Keep uncleared queries local.

For a Swedish household in 1940, confirm the search fields and access for MyHeritage’s **1940 Sweden Census**. Have the researcher manually search the collection by name. Compare the indexed birth date, birthplace, residence and any household relatives, keeping competing hits open when those details fail to distinguish them. Read the associated image if accessible, compare it with the index and record any additional legible details with the image reference. If the image is blocked or unreadable, keep the index entry provisional. [S174]

Use **United States Consolidated Federal Censuses, 1790–1950** to find candidate appearances
across census years. An entry can represent one census or several [S114 @2026-11-22] [S115 @2026-11-22]. Open **See
variations from sources** to compare each recorded name and birth detail. Follow the linked
returns and check the named household and locality for each year [S114 @2026-11-22]. Follow a relative’s
linked consolidated entry when offered and verify that person against the returns too [S114 @2026-11-22].
Treat each cross-year link as a candidate identification until the returns support it.

For an omitted census year, search the corresponding single-year collection in MyHeritage or
browse the schedules for the likely locality through the National Archives’ links by year.
Leave the reason for the gap open [S114 @2026-11-23] [S144 @2026-11-23]. Check each year’s
reported age before using an estimated birth year. For residence and occupation, record the
value and return locator separately for each census year [S114 @2026-11-23].

For the **1950 United States Federal Census**, include Canton (Kanton), Johnston, Midway
or Wake when the research points to one of those islands. Open the corresponding schedule
to verify the entry [S68 @2026-11-21] [S69 @2026-11-21] [S85 @2026-11-21].

For a 1950 household in Guam or the Panama Canal Zone, start from **U.S. Territories** in
MyHeritage’s 1950 census. Select **Guam** or **Panama Canal** as appropriate and open the
territory’s schedule for the hit [S191 @2026-12-11] [S192 @2026-12-11] [S193 @2026-12-11].

After a MyHeritage 1950 U.S. census name miss, use a map of the known 1950 residence to identify
the enumeration district. Browse the population schedules at the National Archives by district
number. Check any sheets numbered from 71 onward for people enumerated out of order [S70].
Do not attribute a miss to the initial state-by-state rollout [S67, S69].

### 14. Use supplied tree-event geography as a search worklist

When a tree-event map or locality list is available, retain its person/branch, event-type
and date scope before choosing a place. Open the underlying people/events and preserve
their references. Use that scoped list to choose the next locality and record series,
keeping uncertain locations and their source support visible. A shared pin establishes
neither residence nor kinship. The [MyHeritage demonstration](https://www.youtube.com/watch?v=0v0fbjil9W8)
illustrates this planning use; apply the controls actually available rather than assuming
a current map widget or export.

### 15. Turn an index-only hit or automated match into a retrievable lead

When a person already in the user’s MyHeritage tree may appear under a name in another language
or script, check their **Record Matches** alongside the manual search. MyHeritage applies Global
Name Translation to automatic matches too [H4 @2026-12-11] [S233 @2026-12-11] [S234 @2026-12-11].
If the match list is empty, continue with the native-name search in howto 5.

After a historical-record search misses an expected MyHeritage tree profile, check whether the
tree is included in the search engine. For a family site the user manages, select the site in
**My Privacy** and inspect **Content → Include family tree in MyHeritage historical search
engines** [S308 @2026-12-12] [S310 @2026-12-12]. Leave the profile’s presence in the original
tree unresolved after a search miss.

Classify the source behind each Record Match before using it. MyHeritage identifies Geni, FamilySearch and WikiTree results as matches to other family trees [S15]. Follow their cited records and evaluate those separately; the Record Match label does not turn another user’s tree assertion into an independent historical record [S16].

On a **Record Match**, choose **Review match** and look beneath the details for **Related
Records** [S289 @2026-12-12] [S290 @2026-12-12]. On a hit from historical-record search, open the
record and look beside its details for the panel [S289 @2026-12-12] [S291 @2026-12-12]. When
suggestions appear, check whether each record concerns the target or a relative such as a
parent, spouse or child [S289 @2026-12-12]. Keep each as a separate lead until verified.

Treat **Everton Pedigree and Family Group Sheets** hits as reader submissions. Read the sheet
for relationship and event leads and any notes from the submitter [S235 @2026-12-11]
[S239 @2026-12-11]. Check the sheet for citations to underlying records and follow any it gives.
Keep assertions with only a submitter’s name as leads [S239 @2026-12-11].

For **Filae Family Trees**, missing profiles may reflect the indexing rule. Filae limits sharing
with MyHeritage to non-confidential profiles treated as deceased, which restricts MyHeritage search
results and Record Matches [S45 @2026-11-20] [S46 @2026-11-20]. Leave the contents of the original
tree unresolved when a profile is absent.

If expected Record Matches are not displayed, inspect **Settings**, the confidence slider and the record-type filters described by MyHeritage. Broaden one filter at a time and record what changes [S14 @2026-11-16]. Do not treat a filtered view as a search of every match, or assign an unverified numeric meaning to a slider position [S16 @2026-11-16].

After an unproductive signed-in search, check the user's **Search Alert** settings and review any
alert they supply against the saved query. MyHeritage documents exclusions for very common names
and searches with too many results. Keep the manual follow-up on the worklist if no alert arrives
[S47 @2026-11-20] [S48 @2026-11-20].

If no image is supplied, save the collection citation, originating institution, reference number,
volume/page and original-source link that are actually provided. Use that locator to seek the image
or request the record from its custodian. State explicitly when the original remains unavailable.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Names and any dates or places that identify people who may be living go to MyHeritage or IGRA when the Israel index query runs. Keep identifying terms local until the gate is answered.

For an Israel-related record lead, start with MyHeritage’s free **Israel Genealogy Research
Association – IGRA** index [S262 @2026-12-12] [S264 @2026-12-12]. Use the source given in a hit
to identify the publication or record series behind it [S178 @2026-12-12]. Search IGRA’s own
**All Israel Database** after free registration and sign-in. Check access to any underlying
details separately, since many require paid membership [S265 @2026-12-12] [S266 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Name and date terms that identify anyone who may be living go to MyHeritage in the biography or patent query. Keep them local until the gate is answered.

Use **Indiana Biographies** (collection 20489) as a publication index. If the result supplies a
card image, use it to verify the publication title, date and any page reference. Locate that
edition or issue before citing a biographical detail. For a difficult title, check the Indiana
State Library’s biography index source list [S139 @2026-11-23] [S140 @2026-11-23].

Search **Inventors of Historical Patents** (collection 10834) by the candidate’s name. Use the
index’s publication country and date to find the patent. Open the patent’s first page and
record the invention, patent number and application filing date separately from the publication
date [S141 @2026-11-23] [S142 @2026-11-23] [S143 @2026-11-23].

Treat record matches, related-record suggestions and tree matches as new searches to evaluate.
Compare names, roles, dates, places and relationships against the source; retain competing candidates.
End with the coverage ledger and next discriminating search, not “MyHeritage has no such record.”
Use the evidence/proof recipe for any proposed identity or negative-evidence conclusion. [S1, S5]

Before attaching a plausible hit from an all-records search, check whether a name-searchable
index covered the intended record’s type, locality and year [S287]. If coverage is missing or
unclear, keep the hit as a lead and check the relevant catalogue for unindexed scans or an
offline register [S288].

If you copy information from a Smart Match or Record Match, review fields individually before
saving. Log the destination person, match/source link, previous value and copied value for each
change, keeping conflicting evidence visible. A fuller imported value is not necessarily a better
supported one. [S12, H9, H10]

**Privacy gate:** <!-- privacy-gate: link --> The link associates the selected tree profile with the historical record on MyHeritage and can expose named people to the family site's audience. Clear the gate before linking if either side identifies anyone who may be living.

For a military record found through historical-record search, use **Save Record** after verifying
the person and getting the user's authorization to attach it. Select the destination tree and
the verified profile, then continue. This attaches the record directly from the search result
[S220 @2026-12-11] [S231 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: publish --> Extracted details about the person or relatives become part of the MyHeritage tree and can be seen according to its visibility settings. Clear the gate before saving facts about anyone who may be living.

Review the individual fields before saving extracted facts from the record. Copy only values
the record supports. The source link can stay on the profile even when no values are copied
[S231 @2026-12-11] [S232 @2026-12-11].

For **Smart Matches**, undoing confirmation leaves already extracted and saved tree information
in place. If a match later proves wrong, use the field log to revisit the affected person, facts
and citations; check their other support before correcting or removing the imported assertions.
Verify the resulting tree values separately from the match's status. Undoing confirmation alone
does not repair the tree. [S12, H8]

A MyHeritage search can run without the subscription that opens a result
[S53 @2026-11-21]. When a hit is paywalled, check what the result list shows in the user's
own account. Save any visible birth or marriage date, newspaper year or identifying image
detail as a lead. Use it to choose a register or newspaper issue to check elsewhere
[S52 @2026-11-21]. Keep the blocked record unverified.

For a paywalled MyHeritage death hit from North Rhine-Westphalia or Hesse, use the historical
Standesamt and registration year to browse the corresponding volume at Landesarchiv NRW or in
Arcinsys Hessen [S300 @2026-12-12] [S301 @2026-12-12]. When the annual volume has a name index,
use it to find the entry number [S297 @2026-12-12] [S302 @2026-12-12]. Follow the
[German register-image workflow](german-register-image-recovery.md#6-search-catalogues-as-finding-aids-not-gazetteers)
to find the volume or a separately listed index.

For a Hessian death dated 1874–1927, also check **Germany, Hesse, Civil Registration** on
FamilySearch (collection 1921142). Open **Browse All Images** and check for a death register
or index volume for the locality and year [S303 @2026-12-12]. Coverage varies by locality.

If a historical-record search returns a profile from a MyHeritage family tree, look at the bottom
of its record page for the link to the originating tree. Inspect the profile and follow any
record citations as leads [S65 @2026-11-21] [S84 @2026-11-21].

In an existing tree, open **Photo Discoveries** and preview the offered photos with **View
Discovery** before using any of them. Note the source family site and any supplied title,
description or tags. Open **View original photo** to inspect the uncropped image. Verify
the matched profile against documented dates and relationships. Record a person’s recognition
as their attributed claim and leave identity unresolved if the only clue is resemblance
[S132 @2026-11-23] [S133 @2026-11-23].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Prefilled names, dates and places from a tree profile go to MyHeritage when the search runs. If anyone identified may be living, clear the gate before starting the profile search.

If the target is already visible in **Pedigree View**, select their card and choose **Profile**
from the **Details Panel** [S282 @2026-12-12] [S84 @2026-12-12].

When an existing tree profile has no useful Record Match, use **Research this person** on the
profile page [S116 @2026-12-12] [S84 @2026-12-12]. If it opens GAIA, switch to **Standard Search**
on the Research page for the manual query [S283 @2026-12-12]. Check any prefilled details,
remove unsupported tree values and compare the result with a sparse search. Keep the automated
match list open as a separate source of leads.

When the target already appears in **Family Tree Timeline**, hover over their bar, open the
three-dot menu and launch the historical-record search directly from that menu
[S214 @2026-12-11] [S215 @2026-12-11].

## Prompt-craft

Supply sourced facts with uncertainty labels, catalog descriptions, available fields,
previous queries and candidate images. Then ask:

> Build a controlled MyHeritage recovery sequence. Separate documented facts from estimates.
> Identify which collection and field could hold each clue. Keep a sparse baseline; tighten one
> condition, then state which weak condition to relax if it fails. Include name/native-script,
> date-role, geography, relatives and text/image pivots only where useful. For each candidate,
> preserve original wording, identify inferred fields and record what remains unverified.
> Return the query ledger and next discriminating search. Do not conclude identity or absence.

Without verified access, an assistant prepares queries rather than claiming it searched.
Use offered controls or separate attempts instead of undocumented platform syntax.

## Pitfalls worth internalizing

- More facts can reduce recall when they are estimates, wrong event types or unindexed fields.
- Global results and relevance order do not establish complete archival coverage or correct identity.
- A catalog keyword searches collection metadata; a personal-name search searches different material.
- Translated display names and inferred newspaper fields can look more definite than the original.
- Publication place/date need not equal the person's residence or event place/date.
- A shared source republished elsewhere is another access route, not another independent witness.
- Image restrictions, stale filters and a missing text counterpart can manufacture apparent absence.
- OCR recovery ends at the readable original; no general OCR-accuracy percentage settles a particular hit.

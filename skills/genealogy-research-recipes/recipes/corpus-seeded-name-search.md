---
id: "corpus-seeded-name-search"
title: "Corpus-seeded name searches across scripts and OCR"
summary: "Recover attested name spellings that searches miss across scripts and OCR by separating encoding, orthography and field behaviour."
kind: "judgment"
scope: {"platforms": [], "tasks": ["Hebrew/Yiddish name misses, lossy search folds or uncalibrated zero results."]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "CORPUS-SEEDED-NAME-SEARCH-01", "text": "A completed zero-hit query describes that query and scope; it does not exclude a person whose record or spelling has not been tested."}]
handoff: ["archival-image-coverage-verification", "beider-given-name-variants", "bessarabia-moldova-record-routing", "galicia-bukovina-habsburg-record-routing", "jewishgen-search-family-reconstruction"]
checked: "2026-10-18"
checked_basis: "opened 2026-10-18"
capabilities: {"browse": ["public library catalogues", "Behind the Name surname index"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Research method", "group": "Search coverage and name searches", "order": 80}
---

# Recipe: Corpus-seeded name searches across scripts and OCR

Use when a remembered spelling, transliteration or name dictionary fails to retrieve a person from Hebrew/Yiddish or other historical text. This recipe owns retrieval diagnostics. Use [beider-given-name-variants.md](beider-given-name-variants.md) for dictionary candidates and [jewishgen-search-family-reconstruction.md](jewishgen-search-family-reconstruction.md) for database-specific family searches.

## Contents

- Build a small attestation inventory
- Diagnose three different failures
- Retrieve through another recorded participant
- Calibrate the actual field
- Stop with a scoped result

## Build a small attestation inventory

For German given names, add supported clipped forms to the query inventory. Beidler lists Klaus/Nikolaus, Stina/Christina and Trin/Katharina, illustrating loss of the opening part of a name [S49]. Try the short and full forms separately in the given-name field and log which form produced each hit [S53].

When tracing a deceased `Wolff` or `Wolfgang` in early modern German parish records, test both
given-name forms separately [S116, S117]. Include `Wolfgangius` and `Wolfgangus` as separate
queries for Latin entries [S116, S118]. Preserve the recorded given name and compare dates and
household relationships before linking entries.

Read candidate-bearing passages in the available corpus before fixing the search pattern. Retain each literal surface form, source/page, surrounding words, possible name role and confidence. For a large corpus, use bounded discovery batches; report which portions were actually examined. With only a remote search interface, seed from returned passages and existing records rather than claiming a full-corpus pass.

Keep observed spellings, dictionary forms and generated possibilities in separate columns. A remembered list is a starting set, not an exhaustive inventory; corpus discovery is also not a guarantee of completeness. Review matched surface forms with context before interpreting counts. Short stems can match ordinary words, place names and unrelated surnames.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A surname lookup sends the research subject’s surname to Behind the Name. If it identifies anyone who may be living, answer the privacy gate in `SKILL.md` before submitting it.

When records supply too few surname spellings, look up the surname in Behind the Name, as
Brewster suggests [S151 @2026-12-12]. Use the entry’s **Related Names** to pick spelling variants
and forms from languages that fit the records. Use **Meaning & History** to understand the
derivation [S152 @2026-12-12]. Keep the forms as dictionary candidates until a record attests them.

When building a local index of seventeenth-century southern Russian service records, use separate
given-name, patronymic and surname dictionaries. Link each standardized search form to its variants
within the relevant dictionary [S130]. When importing a local table, review unfamiliar forms before
linking them to existing search forms and updating the dictionaries. Preserve the literal imported
name and leave unresolved mappings open [S130].

Carry spellings between record types. Use each form attested on census pages as a separate query
in vital records and obituaries, then feed forms from those records back into stalled searches
[S70, S71]. For a missed marriage, try the mother's maiden surname as written in her children's
birth entries alongside the forms already known for the bride [S72].

Use a newspaper hit to find other coverage of the same event by date and place. Compare names
across issues and titles, then check the contemporary parish register for another attested form
to search [S73]. Keep each spelling tied to the source that printed or recorded it.

Keep the editor’s additions in a separate field when you seed a local search from a probate
abstract. In the Næstved abstracts, Brejl explains that names are standardized and square
brackets mark information from elsewhere. Entry 1471 lists `Numsen (Nommesen)` and brackets
`Øllegaard`. Keep both surname queries and check protocol folio 845 before recording the clerk’s
spelling or attributing the bracketed name to the probate [S166].

When two abstracts reverse which form is parenthetical, compare the named family, occupation
and locality before linking the hits. Brejl’s Copenhagen entries 745 and 840 list
`Villum Nord (Norring)` and `Villum Norring (Nord)`, respectively. Both name Agnethe Mikkelsdatter
Bløcher as his wife and identify him as a baker. Use each spelling as a separate local query.
Use cases 130 and 427, images 32 and 424, to check the original entries. Count the compiler’s
bracketed cross-reference as a finding aid [S167].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> An online nickname query sends the person's printed nickname and any place or date filters to the newspaper archive provider. If the terms identify anyone who may be living, answer the privacy gate in `SKILL.md` before submitting them.

When a historical newspaper explicitly ties a nickname to a merchant, record the printed nickname
with the activity the article uses to distinguish that merchant from local namesakes [S135].
Search the attested nickname separately and compare the reported trade, activity and issue date
before assigning a hit to the same merchant [S135, S136].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> An online spelling query sends the historical subject’s name variant and any place or date filters to the newspaper archive provider. If added terms identify anyone who may be living, answer the privacy gate in `SKILL.md` before submitting them.

When a period newspaper article discusses competing spellings of a historical name, run a separate
query for each spelling with the same language and date limits. For the Persian king in
nineteenth-century Finnish newspapers, try `Dareios` alongside `Darius`, as reported in the
community excerpt [S145†] and documented by Sazonov [S146]. Compare the earliest confirmed hits
across the queries before dating the first mention found.

When the Helsinki scrap-trade reminiscence excerpted by Kyläkoski gives `Parkoff` [S147], search
for `Barkoff` as a separate surname. Toivanen documents several members of the `Barkoff` family
in the scrap trade [S148]. Compare place, trade and dates before assigning a hit to the dealer
in the reminiscence.

When a historical Finnish newspaper prints a second surname in parentheses after a deceased
person’s name, use each surname as a separate query. Match a published appeal account to the
same case by locality and the event described, then add any different spelling as a separate
query [S114]. Check a dated name-change notice or parish entry that identifies the earlier
surname before assigning that role to the parenthetical form [S115].

For the nineteenth-century owner of Jokioinen manor, search `Josef Bremer` [S156] and
`Josef Brehmer` [S157] across the same date range. To investigate when the second spelling was
adopted, start with the issue reported in the community excerpt, *Åbo Underrättelser* of
16 July 1850 [S155†]. Keep both spellings in play across that date.

Larsen’s family history lists Carl Bratli’s marriage at Garnisons Kirke in entry 759 and reports
a change from Jensen to Bratli on 25 February 1901. Use that date to look for the case and keep
both names in the query inventory. Check the underlying marriage entry and the name-change
case before treating the change or its date as established [S168].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> This catalogue lookup sends the creator, series and any period filter to Rigsarkivet. Keep the personal names in your local notes for use when reading the register images. Clear the [privacy gate](../SKILL.md#privacy-gate) before submitting identifying terms.

For Danish royal name-change grants from 1848 to 1903, find **Justitsministeriet 1.
Ekspeditionskontor** in Rigsarkivet’s catalogue. Look under the old and new names in
**Register til registrant**. Follow its folio reference to **Registrant**, then use the journal
number from that entry to locate the case in **Journalsager** [S169 @2026-12-19].

For historical newspaper contributors, seed queries with the full byline, attested short
signatures and documented pen names. Test the colon, hyphen and spacing as printed in each
signature [S74]. When a punctuated alias fails in OCR, try another documented alias and browse
the printed bylines in the relevant issues or serial installments [S75, S76]. Keep authorship
tentative when a short signature could belong to more than one writer [S74].

In historical English-language records, search a written name abbreviation and its supported
expansion separately. For `Wm.` or `Wm`, try the written form and `William` [S64, S66]. Keep the
abbreviation as written in the attestation inventory.

When a nineteenth-century U.S. record gives `Mahola`, add `Mahala` as a separate given-name
query [S119, S120]. Keep `Mahola` as written in the attestation inventory.

When comparing a late eighteenth-century American will with other family records, search `Martha`,
`Patsy` and `Patty` as separate given-name candidates [S128, S129]. Check each person's stated
relationship and locality before linking entries.

Before comparing an immigrant’s names across records, record the original spelling and
pronunciation. Add attested regional nicknames and relevant religious forms, such as Hebrew,
Greek or Latin forms, to the query inventory [S60]. Use the pronunciation to propose spellings a
recorder might have written by ear. Keep those spellings and inferred transliterations in the
candidate column [S60, S61].

For each attested form, also record who produced it: family tradition, an enumerator or clerk, a
formal document or the person's own signature. Add the record type, place and date range. Mark
forms seen only once, or only in one record class or under one recorder. Check whether a spelling
change coincides with a new priest or clerk, or whether forms cluster by jurisdiction. These
patterns guide later searches. They do not choose a 'correct' spelling, and they do not prove that
differently spelled entries are one person. Examples from
[Brady](https://www.youtube.com/watch?v=aL2BGQ7raRw),
[Castillo](https://www.youtube.com/watch?v=qDW8dEp5mN0) and
[Allen](https://www.youtube.com/watch?v=XJeAPcgLHpc) motivate this step. Allen's AI-generated
spelling explanations were not verified.

Determine whether each token is a given name, compound-name component, patronymic, surname, occupation or another descriptor. Do not discard an occupational-looking token categorically: it may function as a surname in the particular record. Search the plausible roles separately when unresolved. Neither a descriptive title nor an occupational surname by itself proves that two people had the same occupation.

An index may also have given a token the wrong role. A word repeated in every entry on a register
page, such as a German 'died' formula, can be indexed as a first name. A copied tree may carry
another researcher's placeholder for an unknown name, such as Danish 'Ukendt'. The compiler of a
surname index to a Russian regional-history book cautions that headings formed from given names
may be patronymics rather than surnames. Before adding such a token to the
inventory or searching it as a family surname, read the original entries or the indexed page. The
[register-formula example](https://forum.ahnenforschung.net/forum/thread/928/) and
the compiler's caution in a
[book surname-index thread](https://rodgersforum.borda.ru/?1-7-0-00000258-000-0-0-1776484154=)
motivate this check. They supply no list of formula words, placeholders or affected headings.

In some German registers, a person appears as 'X gnt. Y' (genannt). X is usually the birth or
earlier surname and Y a farm or house name. A man who married onto a farm, or a later spouse of its
widow or widower, may take the farm name. Names can also stack ('X gnt. Y gnt. Z'). Record each
part separately, and search the birth surname and every farm name as separate lanes. A shared farm
name links people to a holding; by itself it does not show blood kinship. A
[chain-marriage example](https://forum.ahnenforschung.net/forum/thread/928/)
motivates this step. It does not show how widespread the custom was or how consistently clerks
wrote it.

In Pennsylvania German baptisms, search each given name separately. A family could reuse Johann or Anna for several siblings and use another name in daily life. Childs illustrates the pattern with Johan Georg, Johan Jacob and Anna Barbara, whose call names would be Georg, Jacob and Barbara [S33]. For a baptism with Johannes alone, also test John [S32]. Distinguish siblings with their parents, spouses and dates.

## Diagnose three different failures

When a supported spelling fails in separate given-name and surname fields, run a controlled trial with those fields exchanged. Ancestry’s collection guidance explicitly recommends this diagnostic [S50]. Inspect the displayed record and image to determine where the index put each name; preserve that field placement in the search log rather than changing the person’s name to fit the index [S54].

When a search for a deceased person under their usual first and last names fails, keep the
collection, place and date filters fixed. Search with the known middle name or nickname as the
only given name, keeping the usual surname [S64, S65]. In a separate query, pair the usual given
name with the known middle name in the surname field [S64, S65]. Check the full record before
assigning a name role.

| Failure | Controlled comparison | Limitation |
| --- | --- | --- |
| Encoding | Original text versus a documented normalized search copy | Equivalent encoding does not generate other spellings |
| Orthography or name form | Attested language/script forms, compound-name components and dictionary candidates | A linguistic candidate is not a same-person link |
| OCR/extraction | Distinctive shorter spans; observed line breaks, spaces or letter confusions | A repaired search string is not a corrected transcription |

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The researched person's name goes to the online transliteration provider, and each generated spelling goes to the genealogy database provider. If the name identifies someone who may be living, keep it local until the gate in `SKILL.md` is answered for both destinations.

When you have a Latin-letter spelling but no attested spelling in the database's script, enter
only the name in an online tool that offers phonetic transliteration into that script [S95].
Search the database's name field with each generated spelling separately [S94]. Keep those
spellings in the generated candidate column until a record attests them.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The surname spelling and any date or locality filters go to the provider of the historical collection. Clear the gate before submitting an identifying query and obtain permission for details about anyone who may be living.

**Chilean surname search after a miss.** Cofré describes how surnames can vary in writing where *s* and *z* sound the same in Chile [S165]. After an exact-spelling miss in a historical Chilean collection, test a plausible *s*/*z* variant as a separate query. Keep the date, locality and collection fixed. Add the variant to the attested spelling inventory only after a record supplies it and compare the dated people and relationships before linking entries.

For local Hebrew/Yiddish text, Unicode normalization can reconcile some encoding differences. Decomposition followed by removal of selected Hebrew combining marks is an additional, lossy search transform; normalization alone does not strip points. Apply any such transform to both pattern and search text, preserve the originals and verify retrieved passages. [S1]

Hebrew final letters and Yiddish digraph characters are separately encoded. If needed for retrieval, explicitly test final-to-medial folding (`ךםןףץ` → `כמנפצ`) or digraph expansion (`װ/ױ/ײ` → `וו/וי/יי`) in a search copy. These are application choices, not effects guaranteed by NFC/NFKD or instructions to rewrite source spelling. They can merge distinct strings; inspect the resulting homographs. [S1, S2]

Removing points does not supply missing vowel letters, convert one surname spelling into another or resolve Hebrew versus Yiddish orthography. Add consonant substitutions only as bounded exploratory lanes motivated by the source, observed OCR errors or linguistic evidence. There is no universal substitution mask that proves coverage of every Slavic name in Hebrew script.

For Cyrillic or other non-ASCII names in a local database, match on case-folded keys built from
both the query and the stored text, for example with Python's `str.casefold()`, which its
documentation offers for caseless matching, and keep the source spelling unchanged. [S30] SQLite's
`NOCASE` collation folds only ASCII letters, and by default its built-in `lower()`, `upper()` and
`LIKE` also handle case only for ASCII, so a miss from these is not a negative; its documentation
names the ICU extension for Unicode-aware `lower()` and `LIKE`. [S27, S28, S29] Also check each
name for letters from a second script: Unicode's confusables data lists Cyrillic а, е, о, р, с and
х as look-alikes of Latin a, e, o, p, c and x. [S31] Search each script form as a separate lane.

Pre-1918 Russian text needs a pre-reform spelling lane. OCR of pre-reform print and HTR
(handwriting recognition) of manuscripts can keep the old letters, so a query in modern spelling
can miss the entry. The decree of 10 October 1918 replaced ять (ѣ) with е, фита (ѳ) with ф and і
with и, and dropped ъ at the end of words while keeping it inside words as a separator [S17]. The
Narkompros (People's Commissariat for Education) decree of 23 December 1917 had set the same rules
[S18]. Ижица (ѵ, izhitsa) is named in neither decree: it had become rare, fell out of use gradually
and still turns up in some register names, so treat it as a rare variant [S17, S19]. Search both
forms, for example Ѳома/Фома, Ѳеодоръ/Феодор (and the vernacular Фёдор), Тимоѳей/Тимофей and
Аѳанасій/Афанасий, and keep the forms the returned text actually holds. Confirm every hit on the
image. In a volume that binds several parishes, limit a negative to the target parish's section
and to the years and pages that carry recognised text.

Search the church-calendar, local pre-reform and modern forms separately. For Алексій, include Алексѣй, the spelling listed by a pre-reform orthography handbook, and modern Алексей [S43]. A count of 1875 entries in Efremov uezd reports that the spelling with ѣ predominated there and that the registers also used Антон, Ефим and Захар alongside Антоний, Евфимий and Захарий [S42]. Copy the actual spelling from the image.

When comparing an early Russian census with parish records, test the forms in each group as
separate queries in the local text or index. Start with these groups reported in the community
excerpt on the 1710 Bogoroditsk census [S153†]. Petrovsky lists `Галактион`/`Лактион`,
`Изот`/`Зот`/`Зотик`, `Полиевкт`/`Полуект`, `Андроник`/`Андрон` and `Флор`/`Фрол` [S139].
Ganzhina’s Tver study pairs `Иов`/`Иев`, `Мефодий`/`Нефед`, `Самуил`/`Самойла` and
`Феодосий`/`Федосей` [S154]. For `Харлампий`, test the older form `Харалампий` [S139] and
its variant `Харлан` [S154].
Compare patronymics, households and dates before linking entries.

When one of the forms Евфимия, Афимья or Афинья appears in an eighteenth-century Russian record,
search separately under all three [S97, S98]. The community author reports this set for one
landowner across a revision tale, a confession list and a voevoda’s chancery return [S96†].
Compare patronymics, places and dates before linking entries.

For `Евфимия` in historical Russian records, add `Ефимья` to the query inventory. The form
reported in the Tula excerpt [S138†] also appears in Petrovsky’s dictionary [S139].

For `Синклитикия` in historical Russian records, add `Синклития` and `Секлетея` as separate
query candidates, following the forms reported in the community excerpt [S137†] and listed
by Petrovsky [S139]. Add `Сиклития`, `Секлетинья`, `Синклита` and `Синклитуша`, reported in
the Tula excerpt [S138†] and supported by Porotnikov and Petrovsky [S140, S139].

For `Епистимия` in historical Russian records, include `Пестемея` and `Эпистима` as separate
query candidates, following the spellings reported in the Tula excerpt [S138†]. The museum
study pairs `Пестемея` with `Епистимия` [S141], and the edition of the saint’s life gives
`Эпистима` alongside the church form `Епистимия` [S142].

For `Фелисата` in historical Russian records, include `Филисата` and `Филицата` as separate
query candidates, using the forms reported in the Tula excerpt [S138†] and linked through
`Фелицата` in Porotnikov and Petrovsky [S140, S139].

For `Евпраксия` in historical Russian records, add `Апраксея` to the query inventory, following
the form reported in the Tula excerpt [S138†] and paired with `Евпраксия` in Klimova’s edition
commentary [S143].

For `Каллиста` in historical Russian records, keep a separate query for the single-`л` form
`Калиста`, reported in the Tula excerpt [S138†] and attested in the Slavonic hymnary edition
[S144].

When a historical Russian record gives `Анфил`, try `Амфилохий`, `Амфилофий` and `Анфилофий`
as separate given-name queries, using the forms reported in the community post [S122†] and
listed by Superanskaya [S123].

When a historical Russian record gives `Аникандр`, keep it as written and try `Никандр` as
a separate query, following the pairing reported in the community post [S122†] and listed in
a biographical entry [S124]. Require a record linking `Александр` to the person before adding
that form.

When a nineteenth-century Russian index or uncertain transcription gives `Евил`, test `Евпл`
as a separate query, following the alternate reading reported in the community post [S122†]
and the paired index forms [S125]. Compare the disputed letters with other entries in the same
hand before changing the transcription.

In a transcribed index, search the given name and patronymic in reversed order. One LitvakSIG user reports finding Лейба Берков transcribed as Берк Лейбов and Йетта as Устина [S14]. A substituted given name can defeat even the reversed search. Browse by locality, year and relatives, then check the image before accepting either reading.

If the full name misses in a local transcription of a seventeenth-century southern Russian service
list, drop the surname and try the full and attested short given-name forms with the patronymic
where known [S130]. Keep entries with a different surname or an omitted surname eligible [S130].
Compare service dates, locality and named household members before linking a hit [S131].

When a record was written in a language or dialect other than the family's, search the recording
office's form of the name as a separate lane. Church entries may Latinize given names. A French
administration may write Jean for Johann. A court, military or district office in a High German
area may give a Low German parish family's name in its High German form. In Lithuanian Lutheran
records, different pastors, even in one church, may record the same person under very different
German or Lithuanian name forms. Check where the recording office sat, not only the parish, and
keep the literal form in the inventory. The [Jensen](https://www.youtube.com/watch?v=g8pltErjQpU),
[Minert](https://www.youtube.com/watch?v=cc8_6tNN8C4) and
[Sinickas](https://www.youtube.com/watch?v=xoY83Sx3ANk) transcripts give examples, not a
systematic conversion table. A matching form is a candidate, not proof of identity. For Romanian
and Russian name lanes in Bessarabian records, see
[Route a Bessarabian or Moldovan record by date, district and bank of the Dniester](bessarabia-moldova-record-routing.md).

If another record gives a woman's name as `Magdalena`, test `Madeleine` and `Magdeleine`
separately when searching historical French Reformed registers [S108, S109, S110].

In Tula records, test х, хв and хф for ф, ф for хв, and а for unstressed о as separate variants. Descriptions of regional speech document х or хв for ф and аканье in parts of the southern dialect area [S46]. A researcher connects Хамин in an 1895 Dedilovo godparent entry to a family otherwise recorded as Фомины [S45]. Search village names the same way. The reported Belev uezd headings for Коровьи Хвосты are Каровьих Фастов in 1795 and Коровьих Фостов in 1782. The same author cites Хвилип and Хилип for Филипп in Bogoroditsk uezd parish descriptions [S44]. Verify a proposed match by locality, household and date.

In local transcriptions of early Russian records, test `Кириак`, `Кирик`, `Кир`, `Кирилл` and
`Кирей` separately when one of these forms turns up. The overlap is reported in the community
excerpt on Bogoroditsk [S153†], and Ganzhina groups the forms in her Tver study [S154]. Keep each
name as written and compare the patronymic, household and dates before linking entries.

After a surname miss in a local copy of a historical Russian parish list, test the `-ин`/`-ов`
variation reported in the community excerpt [S126†] when a surname dictionary derives the forms
from the same baptismal given name [S127]. For `Антипин`, check `Антипов` and `Антипьев` separately
[S127]. Compare patronymics and household members before linking entries.

For Фотий in a historical Tula name search, test Хватей and Хатей as separate candidates
[S44, S104, S105].

When a historical Russian metrical entry or Soviet award listing for a deceased person gives
`Фермин` or `Фирмин`, test both as separate given-name queries [S134]. According to the community
post excerpt [S132†], the award listing uses `е`. That vowel also appears in OCR text from the inspected page
of the decree [S133]. Keep each record's spelling and compare the surname, patronymic and dates
before linking the entries.

When comparing early twentieth-century Russian parish records with Soviet records for a deceased
person, test `Гундаров` and `Гундарев` as separate surname candidates if either form is attested.
Both spellings are reported in the Tula community excerpt [S162†] and listed under one case
heading in a Saratov archive inventory [S163]. Compare patronymics, localities and dates before
linking a Soviet hit to a parish entry.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Each surname spelling for the research subject goes to Память народа. If the query identifies anyone who may be living, answer the privacy gate in `SKILL.md` before submitting it.

For Second World War military records, run a separate Память народа surname query for each
form [S164 @2026-12-12].

When a Tula spelling is hard to reconcile, follow the community author's lead to the Tula
ethnographic descriptions [S44]. Match the description's village and uezd to the record before
using the reported pronunciations to choose search variants.

Start with the Russian Geographical Society collection in the Presidential Library catalogue
[S102 @2026-12-11]. Use an Electronic Reading Room when the item carries the label «Доступно
только в Электронных читальных залах», as Myasoyedov's Tula ethnographic notes do
[S103 @2026-12-11].

In English-language records, a German surname may be translated by meaning, not only respelled:
Zimmermann as Carpenter, Schwarzwälder as Blackwelder, Becker as Baker [S34]. More often the
English form follows the sound, as Bentz to Pentz and Pence [S34], or Stehli to Staley and Bauman
to Bowman, and given names take English forms, as Heinrich to Henry and Maria to Mary [S33]. Search
the translated surname as its own lane: a spelling-variant or Soundex search will often miss it
(Zimmermann and Carpenter have different Soundex codes). Keep
the literal form in the inventory, and treat a translated-name hit as a candidate until place,
family and dates connect it.

In a local index or transcription, search a historical German surname as written and test its plausible `ä`/`ae`, `ö`/`oe` or `ü`/`ue` counterpart separately. For example, try both `Müller` and `Mueller`. Check the field with a known hit before interpreting a miss. Keep the recorded spelling and treat the alternate as a candidate until you verify it in an underlying record. [S170]

When comparing Dutch and English-language American records, test Derrick and Richard separately
for Derk or Dirk [S100]. If a historical tax entry gives Derrick and other records suggest a
Dutch naming context, test Richard in the warrant and deed indexes [S99, S100]. Use the tract,
dates and other identifying details to check the match.

When tracing a surname across a move, build separate queries from the complete forms attested in
origin and destination records. Use the literal Cyrillic spelling where Russian-language records
attest it, and keep any added or replaced suffix in the destination spelling [S62, S63].

When a deceased person’s surname in a historical Russian record suggests a two-word nickname,
search the recorded surname, the nickname as a phrase and joined forms with different
derivational suffixes [S105]. According to the community author, «Божья Воля» is a possible
source nickname [S106†]. For that nickname, test «Божьеволин» and «Божевольников» separately
[S107]. Keep the derived forms as candidates and compare locality, dates and household
relationships before linking entries.

In Russian-language records an Armenian given name may appear as a Russian one. A 2024
Familio.Media article by Nina Galishnikova describes a list of Moscow Armenian community members
of the 18th to early 20th centuries, compiled from Armenian-language documents of the Moscow
Armenian Spiritual Board and checked against Russian-language records and Vagankovo Armenian
cemetery epitaphs. It reports two kinds of pair: a Russian equivalent, as Akob/Yakov (Акоб/Яков)
and Ovanes/Ivan (Ованес/Иван), and a similar-sounding name, as Arutyun/Artemy (Арутюн/Артемий)
and Mkrtych/Nikita (Мкртыч/Никита). [S26] Search each form as a separate lane; the pairs were
observed in one community.

Grammatical endings need their own lanes. In German-language registers, a woman's surname may
carry a feminine -in suffix that is not part of the family name. When such a name is hard to read,
drop the suffix, keep uncertain first letters open, check the readings against a local family
book's surname variants and list of wives, then return to the original entry. In Ural and Siberian
records an indeclinable -ских form may alternate with -ские or -ская for one family, and -ов/-ев
could be written inconsistently. Search each ending, including feminine and plural forms, and keep
each literal ending in the inventory. A -ских form can also be the genitive plural of an owner's
-ский surname, as in 'вотчина графинь X-ских' (the estate of the Countesses X-sky). Decide from
grammar and context before you create an indeclinable -ских peasant family. See the
[family-book example](https://forum.ahnenforschung.net/forum/thread/17915/),
the [Ural Civil War thread](https://rodgersforum.borda.ru/?1-23-0-00000012-000-0-0-1714980847=)
and the [genealogy terms thread](https://rodgersforum.borda.ru/?1-0-0-00000141-000-0-0-1701453218=).
None gives a rule for which form a clerk used. A family book is a compilation, and identity still
needs original entries and place and household evidence.

An 18th-century Russian commoner's patronymic is usually the short possessive form, Иван Петров
(сын), not Иван Петрович. The -ович form had been a privilege since the 16th century, and Catherine
II's rules for officials gave it in official papers only to generals and the matching highest
officials [S35]. A woman's form adds -а, often with
дочь (Петрова дочь), and a father's name ending in -а gives -ин, as Малина to Малинин; -овна was
rare in the earlier period [S36]. When a transcribed or full-text index misses an 18th-century
person, search the short form (Петров, Петрова) as well as -ович and -овна, as Vera Miller also
advises [S37]. Do not file the short form as a surname. For reading such entries, see
[the household-list audit](russian-household-list-transcription-audit.md).

Baltic surnames change with sex, and Lithuanian ones also with marital status. A Lithuanian man's
surname ends in -as, -is, -ys, -us, -ė or -a. An unmarried woman's replaces that ending with
-aitė, -ytė, -utė or -iūtė, and a married woman's with -ienė, or sometimes -uvienė after a
two-syllable name in -us [S38], as Briedis, Briedytė and
Briedienė [S39]. Older records may write the maiden suffix as -kė instead of -tė [S38]. A Latvian
surname has a masculine and a feminine form, as Kalniņš and Kalniņa [S40] or Briedis and Briede
[S39]. Search the man's form, each woman's form and a documented stem wildcard as separate lanes,
and convert a woman's form back to the family name before comparing relatives [S38, S41].

Latin inflection needs its own lanes too. A Latin church entry may name a child's father in the
genitive, so both the given name and a Latinized surname end in -i instead of the nominative form.
An indexer may misread such an ending as a new name. Early-modern university matriculations may
Latinize the surname with an -us ending and add adjectival words for town or nation after it.
Search the nominative, the inflected Latin form and a reconstructed vernacular form as separate
lanes. Keep the literal entry, and do not search origin adjectives as surnames. The
[Latin register-name examples](https://forum.ahnenforschung.net/forum/thread/928/)
give two instances and no conversion rules. A reconstructed vernacular name is only a candidate.
For Polish-orthography and Latin given-name lanes in Galician registers, see
[Route a Galician or Bukovinian record by date, confession and custodian](galicia-bukovina-habsburg-record-routing.md).

When searching for the given name Rose in records from medieval England, test Roese and Rohese
separately [S64, S67]. In Latin records from the same period and place, also test Roesia and Rosa
[S68].

For William in Irish church records, test the Irish `Uilliam` and the Latin `Gulielmus` alongside
`William` [S77, S78]. When tracing a Bridget across Irish records, also try `Bedelia` and `Delia`
[S77, S79]. Use the rest of the entry to test the match before linking records.

When tracing `Honora` from Ireland to the United States in historical records, add `Onóra` and
`Onora` to the Irish query inventory [S119, S121]. Try `Nora` in both countries [S119, S121].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before each online query, identify the exact historical index and its provider and verify authorized access, the fields used and the exact return scope. Clear the precise given-name form, surname, locality and date filters and all identifying data for that provider. Obtain permission from anyone who may be living and whose information would be sent. Keep the query local if any check is unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Read both columns of Matheson’s 1901 table for candidate forms suited to the historical district and period. Draft one query per form with the same surname, locality and date bounds. After separately clearing each query under the checkpoint, submit each approved given-name form separately with the approved surname, locality and date filters. Log each query and result, preserve the spelling in each source and compare independent identifying details in the underlying records before linking entries. [S171] [S172]

Matheson’s 1901 table lists Darby, Dermot, Diarmid and Diarmud alongside Jeremiah, and Paudrick and Phadrig alongside Patrick. The Mary row lists Maura, Maureen, Moira and Moya. The Timothy row lists Teigue, Thiag, Thigue and Theigue. For Sheela, keep the two rows distinct. One pairs Sheela and Sheelah with Celia, Cecily or Cicely, and the other pairs Sheela with Julia. [S171]

The Stewartstown district registrar reported that Darby Martin of Brookend had a son named Jeremiah Martin, who was named after him. Keep the two generations separate and verify each identity and the relationship against the actual registrations. [S171]

## Retrieve through another recorded participant

When the target name may be misread, try an independently known co-listed household member
or participant whose name may have survived recognition. Test an optional place constraint
separately if the entry may omit it, keeping collection/year bounds explicit. Log the alternate
query, then return to the full entry and image to read the target. The [co-listed-name example](https://genery.com/ru/forum/viewtopic.php?t=4868)
supplies a retrieval tactic; co-occurrence corrects neither transcription nor kinship by itself.
Use only syntax supported by the actual field, without transferring another database's controls.

If a surname search for a deceased person yields nothing, use a form attested in a sibling's
historical record as a separate query. The sibling need not appear in the sought record. Keep
the spelling attributed to the sibling's record until you can read it on a record for the target
[S80].

## Calibrate the actual field

For a recorded surname prefix, test the joined, spaced and punctuation forms relevant to that name: IrishGenealogy lists O’Brien, O Brien and Obrien [S47]. Check whether a Dutch index files under the surname root or provides a separate prefix field; Hoitink explains the Raalte/van Raalte arrangement and discusses joined forms [S48]. Log each query and keep the literal record spelling rather than permanently stripping prefixes from the attestation inventory [S51] [S52].

For an Irish surname with an `O’` prefix, also test the surname with the prefix omitted, as in
`O’Sullivan` and `Sullivan`. A joined or punctuation-free spelling still contains the prefix
[S81, S82].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> An online variant query sends the searched person's surname or one component, along with any given name, place or date filters, to the index provider. If those terms identify anyone who may be living, answer the privacy gate in `SKILL.md` before submitting them.

At the start of a Breton surname, read a capital K with a short stroke across its lower leg
as `Ker` and preserve `Ꝃ` in the literal transcription [S159]. According to the community
transcript, the sign is also called a *cabaret* [S158†].
Run separate surname queries beginning with `Ꝃ`, `Ker`, `K’` and `K/` [S159, S160].

For historical examples or leads to disputes over how the surname was recorded, consult Yann Riou
and Jacques André’s *Le K barré, lettre interdite* (Locus Solus) [S159, S161]. The presenter
recommends the book, according to the community transcript [S158†].

When the full hyphenated surname misses in an older record index, run a separate query for each
component alone [S111]. Search both components together with the hyphen replaced by a space, and
again with the components joined [S112, S113]. Check the original entry before adding any query
form to the attestation inventory.

When two given names of a deceased person are attested in both orders, as reported in the
community excerpt [S149†], run a separate civil-registration index query for each order [S150].
Keep the surname, place and date filters fixed. Record the order that retrieved each candidate
and check the underlying entry before linking it.

When an exact given name blocks a U.S. census search, keep the surname, place and year fixed and
try the first initial alone [S83, S84]. Where the form allows it, run a separate query with the
given-name field empty so an initials-only or blank entry can qualify [S84].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The query sends the searched person's given name, any surname initial and the place and date filters to the database provider. If the terms identify anyone who may be living, answer the privacy gate in `SKILL.md` first.

When uncertain surname spelling blocks a historical-record search, rerun it with the known given
name and leave the surname field blank where the form permits it [S91, S92]. Keep the collection,
place and date filters fixed. If the results are too broad, keep the given name and try a plausible
surname initial followed by the documented wildcard only if the field accepts a one-letter prefix
[S91, S93]. Use the blank-surname pass to keep entries filed under other initials eligible.

Before interpreting zero results, try an independently known positive that the same field and scope should retrieve. Distinguish catalogue author/title, body-text OCR, typed name fields and free text. If the control fails, investigate scope, access or field behaviour; report the failed control rather than the target's absence. A functioning website does not establish a functioning within-book index.

In handwritten-text search, test attested single- and double-letter forms separately. A 2022
Stockholm search retrieved a probate proceeding in Justitiekollegiet och Förmyndarkammaren A1
a2:65 with `Hiellman` after `Hielman` missed it [S85].

For Stockholm, open Transkriberade handskrifter from the city archive's database listing. Before
repeating the trial, check the target volume and a known hit in your own search [S86 @2026-11-22].

**Check damaged text in saved HTML.** When Cyrillic displays as garbled text or replacement
characters, preserve the original bytes. Use a byte-order mark, the saved HTTP `Content-Type`
if available, and the HTML charset declaration to choose how to decode a working copy [S69].
Compare a known Cyrillic passage with the browser rendering or another verified reading before
rerunning the search. If only the damaged text remains and you cannot verify a recovery, record
the search as incomplete.

Remote services may normalize differently from local code. Submit original and transformed queries separately and compare returned identifiers. Check only the syntax needed for the task; do not transfer local regex, wildcards or Boolean syntax to an undocumented interface.

If you build a word index from Tesseract's TSV output, parse it as raw tab-separated text, not as quoted CSV: Tesseract writes each word into its row with no quoting or escaping. [S23] A default reader, such as Python's `csv` module or pandas `read_csv`, uses `"` as its quote character with `QUOTE_MINIMAL`. It treats a word token that begins with a double quote, such as an OCR'd opening quotation mark, as the start of a quoted field, and a quoted field can run across tabs and line ends. [S24, S25] The following rows are then swallowed into one cell, their words vanish from the index, and a name looks absent when it is not: a false negative. Parse with quoting disabled (`csv.QUOTE_NONE`, or `quoting=3` in pandas). Compare the parsed row count with the file's line count minus the header, and check that no text field contains the TSV header or runs of numeric columns.

A Belarusian or Ukrainian database may index names in that language's spelling, in Russian, or
both. Run each spelling as a separate lane, and calibrate each database's own convention before
trusting a zero. On 2026-11-02 the Virtual Museum of Soviet Repressions in Belarus (represii.net)
returned no hits for a common surname in Russian spelling and 194 for its Belarusian spelling
[S20]. Zhnivo (db.zhnivo.com) covers the historical Belarusian lands and destinations of Belarusian
migration such as Siberia and the Baltics. Its search help asks for the surname in Russian,
although the site is in Belarusian, with `|` between alternatives in one field and `*` as a
wildcard. The help also warns that machine-read names can differ from the original by a letter or
two, so confirm each hit on the document it points to. Its terms forbid automated bulk or partial
download without the project's permission, so search it by hand in the user's browser. [S21]

To find mentions of a deceased ancestor's surname, a place or an institution, use Zhnivo's
Шуфлядка full-text search across archival inventories, metrical books, directories, books and
newspapers. Use double quotes for a phrase, `Мин*` for a word prefix and `=Минск` to suppress
declension matching. An unmodified `Минск` also matches `Минскъ`, `Мінск` and `Минска`. Verify each
hit on the original scan or linked source because the machine-recognized text is unproofread
[S87 @2026-12-06].

For a deceased ancestor's surname, use Zhnivo's beta surname index to find which Belarusian
szlachta and nobility lists contain it. The FAQ points to szlachta revision lists of 1795, 1811
and 1816 and noble assembly fonds НГАБ ф. 319 (Minsk), ф. 2512 (Vitebsk), ф. 2066 (Mogilev) and
ЛДГА ф. 391 (Vilna). Different families could share a surname, so establish descent from a record
that identifies the ancestor [S88 @2026-12-06].

To locate the parish for a Belarusian name search, enter the village, town or city in Zhnivo's
АТД Беларуси. Look up its gubernia, uezd, volost, estate, parish and listed surviving metrical
books. You can also search by estate name or historical landowner's surname. The tool covers
Vilna, Vitebsk, Grodno, Minsk and Mogilev gubernias and draws on early-20th-century settlement
lists, name dictionaries and a modern administrative register. Check the parish for the year
you need [S89 @2026-12-06].

If the state archive search misses a Belarusian parish, look for the church in Zhnivo's Expeditions
archive. Check the church's «Што ў архіве» section for record types and years. The PDF copies can
include metrical books, confession lists, clergy lists and marriage investigations from churches,
museums, libraries, foreign archives or private collections. Once an expedition's funding target is met,
its archive opens to everyone who contributed. Sign in to check access, using the same email if
you contributed on the old site. The funding and access section is marked as under development
[S90 @2026-12-06].

A site search can silently drop one query term. Some engines ignore words outside a length range or
on a common-word list, then return results for the remaining words. A multi-word result list may
therefore not contain the target at all. Read any ignored-terms notice even if its stated reason
looks wrong, and compare each term with the engine's stated limits. Retry an over-long name as a
shorter stem with a wildcard, and confirm that hits contain the target. The
[forum-search test](https://forum.j-roots.info/viewtopic.php?f=181&t=9163) documents one
installation's configurable limits. Other sites differ, and a stem can match unrelated words.

When an alphabetical index yields no match, inspect the order used on its own pages. Test native letters and normalized spellings in both positions, and record the ranges browsed. Check Scandinavian and Icelandic letters such as á, ð and þ [S5, S58], and Spanish ñ or traditional ll where the index files them separately [S59]. Browse adjacent surname cards, then compare dates, place and relatives with independent records. A Maryland search for Murphy turned up an Ethel May Murray card in the next surname group, but its January 1908 death date preceded the daughter’s reported birth in May 1909 [S6].

When an early Dutch or English surname has an ambiguous initial I or J, test both readings in
the transcription and browse both letter headings in an alphabetical index [S99, S101]. Record
the initial from the original entry if it can be resolved and mark it as uncertain otherwise.

JewishGen's transcription rules allow hidden “Other Surnames” and “Other Towns” fields to make names in comments searchable in typed fields. Their existence does not show they were populated in a particular collection. Compare free-text and typed-field retrieval where supported. [S3]

Phonetic search is another candidate lane: JewishGen's Belarus instructions explicitly document name forms that it misses. It cannot replace searches for attested alternatives. [S4]

Before relying on a Soundex or other sound-alike option, find out which code the field uses.
American Soundex, the census system the U.S. National Archives describes, always keeps the
surname's first letter as a letter [S55]. Spellings that sound alike but begin with different
letters therefore never share its code: Auerbach is A-612, Ohrbach O-612. Daitch–Mokotoff Soundex
codes the first letter as a digit, and JewishGen's coding page gives both names 097500 [S56].
Under American Soundex, search each spelling with a different first letter as its own lane, and
search a surname with a prefix such as Van, De or La both with and without it, since the census
guide codes it both ways (VanDeusen: V-532 or D-250) [S55]. A shared code retrieves candidates;
it is not evidence that two spellings are one name or that two entries are one person. A
community blog post offers a shared Soundex code as a way to find sound-alike surnames but names
no Soundex system [S57].

## Stop with a scoped result

Keep the corpus/index version or access date, field, exact Unicode query, filters, transformation policy, inspected portions and result identifiers. Separate occurrences, unique records/books and identified people. Label source-confirmed target readings, distinct similar names, rejected noise and unresolved passages separately.

A successful search can still have incomplete coverage. A completed zero-hit query describes that query and scope; it does not exclude a person whose record or spelling has not been tested. When a newly attested form changes an earlier negative, rerun the affected searches and amend that specific conclusion. Do not infer kinship from the rescued name hit.

For checking the source images and unreadable gaps, use [archival-image-coverage-verification.md](archival-image-coverage-verification.md). Sources and synthesis limits: [source notes](../sources/corpus-seeded-name-search.md).

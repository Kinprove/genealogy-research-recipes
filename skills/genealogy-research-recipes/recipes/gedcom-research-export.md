---
id: "gedcom-research-export"
title: "Export research findings to a GEDCOM file without changing what they prove"
summary: "Export research findings to a GEDCOM file, or bring a supplied one into research, without changing what they prove."
kind: "judgment"
scope: {"platforms": [], "tasks": []}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "GEDCOM-RESEARCH-EXPORT-01", "text": "The recipe prevents seven failures: changing the header version and calling the file converted, attaching a child to the father's wife because she shares his family record, turning a shared patronymic and surname into a parent link, reading QUAY as a research status, silently converting an Old Style date or padding an approximate year, culling or confirming a supplied tree's claims during a format change, and marking people deceased so that they can go into a shared file."}, {"id": "GED-01", "text": "**Never mark anyone deceased from a birth-year cutoff or a missing death date** in order to export, share or publish them."}, {"id": "GED-02", "text": "**Apply the living-person rules to a copy prepared for sharing.**"}, {"id": "GED-03", "text": "**Never map QUAY to or from a research status.**"}, {"id": "GED-04", "text": "For an online destination, identify living or possibly living people and keep the upload conditional on each one's explicit permission for that destination or on leaving that person out completely (section 8)."}, {"id": "GED-05", "text": "A supplied `QUAY 3` and a source title or research note saying \"unverified\" are not contradictory merely because of that research-status wording."}]
handoff: ["descendancy-gap-worklist", "evidence-proof-judgment", "familysearch-practical-record-workflows", "geni-practical-research-workflows", "research-documentation", "rootsmagic-tree-reconciliation-workflow", "source-citation"]
checked: "2026-11-02"
checked_basis: "opened 2026-11-02"
capabilities: {"browse": ["Familio profile verification", "Familio GEDCOM help and locality directory", "WikiTree profile comparison"], "local_script": [], "extensions": [], "data_transfer": ["export", "upload", "link", "third-party-tool", "publish", "request"], "contact": ["contact"]}
router: {"section": "Research method", "group": "Trees, relationships and research planning", "order": 140}
---

# Export research findings to a GEDCOM file without changing what they prove

Use this recipe when a user asks you to build, export or convert a GEDCOM (`.ged`) file from research findings, or to bring a supplied GEDCOM into existing research. GEDCOM is a format for transmitting and storing genealogical data [S1]. It is not an application, a tree service or a place to publish. The recipe prevents seven failures: changing the header version and calling the file converted, attaching a child to the father's wife because she shares his family record, turning a shared patronymic and surname into a parent link, reading QUAY as a research status, silently converting an Old Style date or padding an approximate year, culling or confirming a supplied tree's claims during a format change, and marking people deceased so that they can go into a shared file.

Link out for the shared steps:

- **Identity rulings, source independence, working statuses and revising a rejected premise:** [evidence/proof judgment § Techniques that work and § Using working hypotheses without inheriting their assumptions](evidence-proof-judgment.md).
- **Old Style offsets by century, the pre-1752 25 March year start and the 1918 switch:** [evidence/proof judgment § Follow record versions and test disputed dates](evidence-proof-judgment.md).
- **Building a citation and its locator:** [source citation § Preserve the locator](source-citation.md).
- **The research log and report, which a GEDCOM does not replace:** [research log and report](research-documentation.md).
- **Moving facts between RootsMagic, Ancestry and FamilySearch, and checking what arrived:** [RootsMagic tree reconciliation § 4](rootsmagic-tree-reconciliation-workflow.md).
- **Inherited GEDCOMs on FamilySearch as compiled claims, and people who may still be living:** [FamilySearch practical workflows § 15 and § 14](familysearch-practical-record-workflows.md).
- **Exporting a GEDCOM from Geni:** [Geni practical workflows § 8](geni-practical-research-workflows.md).
- **A blank death, spouse or child field:** [descendancy gap worklist § Do not read a blank as a finding](descendancy-gap-worklist.md).
- **Filling empty surname fields from a parent or a book:** [running a long genealogy project with an AI agent § Writing to a tree](agent-research-project.md).

## Contents

- Inputs to gather first
- 1\. Choose the destination and the version
- 2\. Put only evaluated findings in the file
- Review copied person data in FamGEN
- 3\. Export each parent link on its own evidence
- 4\. Cite the source, and carry the status in a NOTE, not in QUAY
- 5\. Keep names, dates and calendars as the records give them
- 6\. Convert a supplied tree without culling or confirming it
- 7\. Bring a supplied tree into existing research
- Check a cited Archion register
- Check the scope of a FamGEN branch retrieval
- 8\. Check the written file before handing it over
- 9\. When the destination rejects the file or replaces a tree
- Close with an export packet

## Inputs to gather first

Gather these before writing:

- the destination: the program or service the user named, or none
- the GEDCOM version that program imports, if the user knows it
- for a conversion or an import: the supplied file, and the version and character set its header declares
- the research notes: each evaluated person, event and link with its status, source and locator, plus the hypotheses, open conflicts and rejected identifications
- who in the data may be living, and whether the file is for the user's own use or for sharing

Treat structural validity and sharing readiness as separate findings. For an online destination, identify living or possibly living people and keep the upload conditional on each one's explicit permission for that destination or on leaving that person out completely (section 8). Pointing only to the privacy gate or the destination's privacy settings is not a sharing assessment.

If the location of a supplied GEDCOM is unknown, ask the user to select the file, or to approve specific folders to search. Use GEDCOM File Finder only if it can be restricted to those folders, keep its list of candidates local, and inspect only the file the user confirms: check its header for the declared version and any character-set declaration. Leave the input unresolved if the search cannot be restricted or several copies still fit. [S163]

## 1. Choose the destination and the version

- **Write a local `.ged` file unless the user chose another destination.** A connected tree service is not the destination just because it is connected. Do not read from it or write to it for this task unless the user chose it.
- **Write the version the target program imports.** If the user names none, ask. If the user cannot say, write GEDCOM 5.5.1 with `CHAR UTF-8` and the rest of the header that 5.5.1 requires: `SOUR`, a `SUBM` pointer to a submitter (SUBM) record in the same file, and `GEDC` with `VERS 5.5.1` and `FORM LINEAGE-LINKED` [S4]. The official index still lists 5.5 and 5.5.1 as in use in the marketplace [S2], a software vendor announced in 2021 that its export would default to 5.5.1 until 7.0 is in widespread use [S3], and 5.5.1 permits UTF-8 as its character set [S4], [S5]. When the user later names a program, re-export in its version.
- **Do not treat a header change as a conversion.** Between 5.5.1 and 7.0, rewrite at least these [S1]:
  - **Character set:** 7.0 uses only UTF-8.
  - **Header:** 7.0 has no `HEAD.CHAR` or `HEAD.GEDC.FORM`, and `HEAD.SUBM` is optional. A 5.5.1 file needs all three, and its SUBM pointer needs a matching SUBM record [S4].
  - **Continuation lines:** 7.0 removed `CONC` along with the old line-length limits. Join `CONC`-split values into one line.
  - **Calendars:** 7.0 writes the calendar as a keyword (`GREGORIAN`, `JULIAN`, `FRENCH_R`, `HEBREW`). Versions 4.0 to 5.5.1 used an `@#D…@` escape instead.
  - **BC years:** 5.5.1 writes `B.C.` after the year [S4]; 7.0 writes the epoch `BCE` after the date [S1].
  - **Extension tags:** 7.0 maps documented extension tags to their URIs in `HEAD.SCHMA`.
- **Check the syntax against the official specification of the target version,** linked from the gedcom.io index [S2]. Do not invent a dialect.
- **For a conversion, keep the original file unchanged** and write the result as a separate derivative file.
- **Keep the research log, the research notes and the report.** The GEDCOM does not replace them. Do not hold the export back until every search is finished.

**Check the 7.0 feature the transfer depends on.** For a negative assertion (`NO`), check
that the sending program writes it and that the receiving program preserves the assertion
and any date period that limits it. Check both program versions in use. A 7.0 option alone
does not establish support for the feature [S45], [S49], [S1].

**Choose a GEDCOM version Gramps Desktop 5.2 can exchange.** Use 5.5.1 if it preserves
the data the transfer needs. Choose a different program for a transfer that requires
7.0. The built-in GEDCOM support in Gramps Desktop 5.2 covers 5.5.1 and excludes 7.0
[S117 @2026-12-12], [S120 @2026-12-12].

**Check the GEDCOM version on a Personal Ancestral File (PAF) export.** Plan for
5.5 when using PAF 5.2's **Other GEDCOM 5.5** option [S145 @2026-12-12],
[S146 @2026-12-12]. Its **PAF 2.1-2.31** option targets GEDCOM 4.0 [S146 @2026-12-12].
Confirm the version in the file header. If the destination requires 5.5.1 or
7.0, choose a local exporter or converter that writes that version.

**Privacy gate:** <!-- privacy-gate: export --> The Ancestry export copies the selected tree, which may include living or possibly living people, from the user's Ancestry account to their own device. Apply the privacy gate in `SKILL.md` before export and keep the ZIP and extracted file local.

For an Ancestry tree the user owns, open **Tree Settings** and choose **Export tree** under **Manage your tree** [S24 @2026-11-18], [S25 @2026-11-18]. Select **Export** if the download button is missing. When **Download Your GEDCOM File** is available, select it and extract the `.ged` from the ZIP on the user's device [S25 @2026-11-18].

**Privacy gate:** <!-- privacy-gate: export --> The ArkivDigital export creates a `.ged` on ArkivDigital's servers from the account holder's selected tree, which may contain names, events, family links and notes about living or possibly living people. The download copies that file to the user's own device. Answer the privacy gate in `SKILL.md` before starting the export and keep the downloaded file local.

**Export a retained ArkivDigital tree.** If the subscription has ended, check the
account holder's tree before renewing. The Q&A speakers describe continued viewing
and GEDCOM export (from the available excerpt [S140† @2026-12-12]), which ArkivDigital
documents for trees the account holder built [S141 @2026-12-12]. Open the intended
tree and choose **Inställningar → GEDCOM-export → Exportera**. Use the download arrow
for that tree's completed export to save the `.ged` to the user's own device
[S142 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: export --> These exports copy the selected tree from FamilyTreeDNA or MyHeritage to the user's own device. The file may contain information about living or possibly living people. Include any selected MyHeritage photo links in the review. Answer the privacy gate in `SKILL.md` before exporting and keep the `.ged` local.

For a local copy of an archived FamilyTreeDNA tree, check **Account Settings → Genealogy** in the user's kit. A read-only archive still supports GEDCOM export [S27 @2026-11-21], [S28 @2026-11-21]. If the archived tree is present, use **Tree Management → Export Tree** and save the `.ged` on the user's device [S28 @2026-11-21].

For a copy of a tree already transferred to MyHeritage, use the family site that received it [S27 @2026-11-21].

**Export a tree maintained on a MyHeritage family site.** Open **Family tree → Manage Trees**
and choose **Export to GEDCOM** beside the intended tree [S29 @2026-12-11]. The Dzen author
suggests including media in the export (from the available excerpt [S88† @2026-12-11]). Enable
the photo option if the transfer needs the photo links, then select **Begin the export** and save
the `.ged` locally [S29 @2026-12-11].

**Export each requested MyHeritage tree separately.** Repeat the export from the
row for each tree. Use the download in the browser or the link in the completion email
and save each `.ged` under a distinct local filename [S135 @2026-12-12], [S137 @2026-12-12].

For a transfer to Familio, clear **Экспортировать фотоальбом семейного дерева** (export
the family tree photo album), as the Habr author suggests [S135 @2026-12-12]. Keep personal
photo links only for cleared portraits. Familio imports up to one portrait per person
[S136 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: export --> A MyHeritage media download copies photos or documents that may depict or name living or possibly living people from the family site to the user's own device. Answer the privacy gate in `SKILL.md` before downloading and keep the files local.

**Save the MyHeritage media separately.** Keep local copies of the photos and documents the
transfer needs. The site's GEDCOM carries photo links and leaves the files themselves on the
site [S29 @2026-12-11], [S89 @2026-12-11]. For a needed photo album, open **Photos → My photos
→ Albums**, select the album and choose **Download album** from the arrow beside its title.
Save the ZIP alongside the `.ged` [S90 @2026-12-11]. Check the attachments in the receiving
program under section 6.

**Privacy gate:** <!-- privacy-gate: export --> A MyHeritage chart export copies displayed names, dates, relationships and any photos, which may concern living or possibly living people, from the family site to a PDF on the user's own device or to the user's own printer. Answer the privacy gate in `SKILL.md` before export and apply section 8 before showing the chart to relatives.

**Save a MyHeritage chart for printing.** For a fixed copy to print or show relatives, as the Dzen
author suggests (from the available excerpt [S88† @2026-12-11]), open **Family tree → More →
Print charts & Books → My Charts**. Choose **View PDF** under the intended chart and save it
locally or print it on the user's own printer [S91 @2026-12-11]. Use the `.ged` when the user
needs to import the tree into another genealogy program [S29 @2026-12-11], [S89 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: export --> A Familio export copies tree records and portrait links that may concern living or possibly living people from the user's Familio account to their own device. Answer the privacy gate in `SKILL.md` before exporting and keep the `.ged` local.

**Save a local GEDCOM from Familio.** For a backup or later transfer, open
**Выгрузить GEDCOM** and choose **Создать**. When the file is ready, use the download
in the export list [S135 @2026-12-12], [S95 @2026-12-12]. The export covers the full tree
and carries portrait links [S139 @2026-12-12]. For a narrower handoff, prepare a separate
copy under section 8.

**Privacy gate:** <!-- privacy-gate: export --> A Family Tree Builder subset export copies selected profiles and their tree data, which may concern living or possibly living people, to a new `.ged` file on the user's own device. Answer the privacy gate in `SKILL.md` before exporting and keep the file local.

**Export a subset from Family Tree Builder.** Open **File → Export GEDCOM** and choose
a separate local filename. In the export wizard choose **Include only selected people**,
then **Select** and **Add**. For an exact list of individuals, use **Edit** to set each
entry to **This person** [S74 @2026-12-11]. Finish the export, check who is in the file
and apply section 8 before sharing.

**Privacy gate:** <!-- privacy-gate: export --> A full Agelong Tree export copies person records and linked tree data, which may concern living or possibly living people, to a new `.ged` on the user's own device. Answer the privacy gate in `SKILL.md` before exporting and keep the full export local.

**Export the full Древо Жизни (Agelong Tree) person list.** In version 5, clear
**Присутствуют в дереве** and **Отсутствуют в дереве**, as the Dzen author suggests
(from the available excerpt [S77† @2026-12-11]). Clear any other active filter in
**Персоны**, then choose **Файл → Экспорт → Файл Gedcom** [S78 @2026-12-11]. In version 6,
choose GEDCOM under **Файл → Экспорт** and turn off **С учётом фильтров таблицы персон**.
Check the confidentiality and reliability limits for unintentional exclusions
[S79 @2026-12-11]. Compare the number of people in the local `.ged` with the
intended scope before opening it in the local receiving program. Apply section 8
before preparing a copy for sharing.

**Scope the GEDCOM for AI pedigree screening.** Choose the starting person for the branch and limit the ancestor depth to the generations the screen should cover. In the screening copy, keep the parent–child and spouse links needed to trace the lines, plus the dates and places of births, marriages and deaths. Leave out unrelated branches and details [S61].

**Privacy gate:** <!-- privacy-gate: export --> A Family Tree Maker screening export copies selected relatives’ relationships and event details, which may concern living or possibly living people, to a `.ged` file on the user's own device. Answer the privacy gate in `SKILL.md` before exporting and keep the screening copy local.

Export the selected pedigree in Family Tree Maker. In FTM 2019 or 2024, open **File → Export**, choose **Selected individuals**, and set **Output format** to **GEDCOM** [S62 @2026-12-11], [S63 @2026-12-11]. In FTM 2019, select the starting person in **Filter Individuals** and use **Ancestors** to set the generation count [S63 @2026-12-11]. Review the selected people and save a separate local `.ged`.

For an ICAPGen Four Generation Project, screen all seven required people across the four connected generations. Keep documented residence in the screen because it can establish a person's connection to the region when no vital event occurred there [S64 @2026-12-11]. Check each candidate line against the underlying records before choosing it [S61 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: export --> A webtrees GEDCOM 7 export copies the selected tree data, which may concern living or possibly living people, to a `.ged` file on the user's own device. Answer the privacy gate in `SKILL.md` before exporting and keep the file local.

**Export GEDCOM 7 from webtrees.** In ExtendedImportExport, select the supplied
**GEDCOM 7 conversion** filter in the **GEDCOM Export** view and save a separate local
`.ged` [S66 @2026-12-11], [S68 @2026-12-11]. Check the result in the receiving program
for the features the transfer needs.

**Privacy gate:** <!-- privacy-gate: export --> A tagged webtrees subset export copies selected profiles, family links and notes from the user's webtrees tree to a `.ged` on the user's own device. The profiles and group labels may disclose information about living or possibly living people. Answer the privacy gate in `SKILL.md` before exporting and keep the file local until the section 8 sharing review clears it for the intended researcher.

**Export a tagged webtrees subgroup.** To prepare a subset for another researcher,
use one shared note to mark the group in a private working copy, as Hartenthaler
suggests for groups such as emigrants to Australia [S104 @2026-12-12]. If the group
already has a tag, use its existing shared note. From the shared notes list, use
ClippingsCart Enhanced to collect the people linked to that note [S105 @2026-12-12],
[S69 @2026-12-12]. Check the cart for unrelated records. Use its plain GEDCOM export
when it writes the receiving program's version. If you need the GEDCOM 7 conversion
above, pass the cart selection to ExtendedImportExport [S69 @2026-12-12]. Save a
separate local `.ged`, compare its people with the intended group, and apply section 8
before handing it over.

## 2. Put only evaluated findings in the file

- **Export only people, events and links that have been evaluated against the evidence.** Keep hypotheses, candidates and unresolved alternatives in the research notes, not as facts or links in the file.
- **If the user wants a hypothesis in the file, flag it in a NOTE** on that event or link, with its handle from the notes.

## Review copied person data in FamGEN

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the chosen FamGEN generator’s destination, input handling, storage and full returned content before pasting. Clear all identifying data in the exact copied names, person IDs, dates, places, events, family details, remarks and source permalinks for that destination. Also obtain explicit permission from each living or possibly living person identified. Exclude genetic data and match identifiers. Keep the work local if the destination, handling, return scope, access or permissions remain unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

When the user chooses the FamGEN generator, paste the cleared data for one person into the generator. In a verified local session with external synchronization disabled and every saved field scoped and cleared, correct the mapped fields against the source, add only the cleared source permalinks and remarks, and review the generated ADatP record before adding it to the collection. Check each person identifier and family role against the evidence before linking relatives locally. Keep unresolved links in the research notes. [S164 @2026-12-20]

FamGEN documents that both the test GEDCOM and the final download open the external Topola Viewer. Use a local exporter while the viewer destination, exact data sent and returned, access or permissions remain unverified. For a FamGEN file already downloaded, check the header and actual encoding against the documented GEDCOM 5.5.1 and UTF-8 output, then run section 8’s conformance, pointer and evidence checks. [S164 @2026-12-20]

**Map the spreadsheet columns before writing GEDCOM.** For a checked Excel transcription,
map the columns for names, events, relationships and source locators to the fields they
support [S133]. Keep a local crosswalk from worksheet and row to the underlying source
locator. For a transcribed address book, keep entries distinct in the crosswalk. A shared
address alone establishes neither identity nor kinship.

**Privacy gate:** <!-- privacy-gate: upload --> Attaching the Excel copy sends the selected names, addresses, events, relationships and source locators to OpenAI through ChatGPT. They may identify living or possibly living people. Answer the privacy gate in `SKILL.md` before attaching the copy and keep the original workbook local.

**Draft GEDCOM from the cleared Excel data.** When the user chooses ChatGPT, attach a
separate `.xlsx` containing only the cleared cell values [S134 @2026-12-12]. Give
ChatGPT the checked column mapping and the target version from section 1 and ask for
draft GEDCOM text [S132 @2026-12-12]. Keep blank fields unresolved. Account for each
in-scope row in the output or in a list of omissions, and trace each exported record and
link back to its supporting rows before running section 8's checks.

**Classify events and attributes that lack a dedicated tag.** In an `INDI` or `FAM` record,
write a custom event as `1 EVEN` with a subordinate `2 TYPE` naming it, such as
`2 TYPE Military Enlistment` [S56], [S4], [S1]. For an attribute, put its value on
`FACT` and its classification on the subordinate `TYPE`. Use `FACT` in `INDI` in
either version and in `FAM` only in 7.0. In 5.5.1, keep a family attribute that lacks
a standard field in the family's `NOTE` [S56], [S4], [S1].

**Keep an unmarried status on the individual.** In 5.5.1 or 7.0, record an evidence-supported
unmarried status in the `INDI` record as `1 FACT unmarried` with `2 TYPE marital status`,
using Robertson's suggested classification [S54], [S55], [S4], [S1]. Attach the citation and
the date the status describes, if known [S4], [S1]. A blank marriage field alone leaves the
status unresolved.

**Record that a couple did not marry only when the evidence establishes it.** In 7.0,
write `1 NO MARR` in the couple's `FAM` record. Add a subordinate `DATE` period whenever
the evidence limits the finding in time [S1]. Treat `1 MARR N` as invalid. The `MARR`
payload can be `Y` or absent in both versions [S4], [S1].

## 3. Export each parent link on its own evidence

- **Evaluate each parent–child link separately.**
- **If a record proves only the father, write a FAM with him as the only partner and the child as CHIL.** Keep the mother unresolved in the notes. HUSB and WIFE are each optional in 7.0 [S1] and in 5.5.1 [S4], [S6].
- **Never put the child into the father's existing couple family.** Being his wife does not prove she is the mother. The father then belongs to two FAM records, one with his wife and one with the child.
- **Never turn a shared patronymic and surname into a CHIL link.** Keep the candidate in the notes and go on with the search that can tell the candidates apart.
- **After an import, open each one-parent family in the destination.** A reply in a 2024 FamilySearch Community thread on its new GEDCOM upload says the system creates an "Unknown" parent when one is missing [S13]. RootsMagic shows "Unknown spouse" over an empty slot that holds no person [S14]. Do not treat such a placeholder as an identified partner or attach evidence to it; list it in the export packet.
- **Do not infer a partner's sex or role from the HUSB or WIFE pointer.** GEDCOM 7 says so explicitly [S1]; 5.5.1 still assumes HUSB is male and WIFE is female [S4], so a 5.5.1 reader may do exactly that.

**Describe associations outside family links.** For an association between two individuals,
put the associate's pointer on `ASSO`. In 5.5.1 put the relationship wording on the
subordinate `RELA` line. In 7.0 use the matching `ROLE` code or use `ROLE OTHER` with
a subordinate `PHRASE` for the wording [S56], [S4], [S1], [S12].

## 4. Cite the source, and carry the status in a NOTE, not in QUAY

- **Keep every SOUR citation already in the data.** For each new claim, cite its source and put the specific leaf, act or entry in PAGE, the field for where in the source the material is [S1].
- **Invent no locator.** For an interview or an unpaginated source, keep the locator that exists in the citation or a NOTE. When a converted tree gives no primary source, say so in a NOTE rather than supplying one.
- **Put the research status and the claim or link handle in a NOTE,** using the labels of the evidence/proof judgment worksheet: open, supported so far, contradicted or rejected.
- **Never map QUAY to or from a research status.** QUAY uses the values 0–3 to rate the credibility of a piece of information. Per the GEDCOM 7 spec, the values "do not have numeric meaning", and QUAY is "not intended to eliminate the receivers' need to evaluate the evidence for themselves" [S1]. A QUAY of 3 does not make a link proved, and a missing QUAY does not make it doubtful.

A supplied `QUAY 3` and a source title or research note saying "unverified" are not contradictory merely because of that research-status wording. Preserve the code and text separately. Whether the underlying information merits its credibility code is a separate source-evaluation question; do not change QUAY solely to mirror research status.

**Keep a compound locator together.** Under the `SOUR` pointer, put the locator on one
`PAGE` value using comma-separated label-and-value pairs, for example
`3 PAGE Film: 1234500, Frame: 82, Line: 6`. Use the labels that identify the
source's actual locator fields [S56], [S4], [S1].

**Preserve long values when writing a conforming GEDCOM 5.5.1 file.** Check the field’s
value limit separately from the 255-character limit for a physical line, which includes
its terminator. Check each continuation tag against the grammar for that field. Use
`CONC` to join text on the same line only if the structure lists `CONC`. Use `CONT`
for an intended line break only if the structure lists `CONT`. For example, `ADDR`
allows only `CONT` among its continuation tags and permits up to three such lines [S4].
If the complete value cannot fit with the permitted tags, keep it in the local research notes. Use a conforming field value if
one preserves the meaning. Give the omitted detail a locator in the export and compare
the reconstructed value and locator after a trial import. Kessler’s advice
to retain the full text in a permissive export prioritizes recovery of the data [S56].

**Keep a source event's role under the citation's `EVEN`.** In 5.5.1 read or write
the listed role code or put a custom description in parentheses on `ROLE`. Keep up
to 25 characters of description, or 27 including the parentheses, as the errata
specify [S56], [S4], [S57]. In 7.0 use the matching `ROLE` code or use `ROLE OTHER`
with a subordinate `PHRASE` for the custom description [S1].

**Trace a gedMOM assertion back to its citation.** In Robertson's mapping, match `ASRTN`
to the 5.5.1 citation's `SOUR.DATA.TEXT` and take its locator from the `PAGE` under that
same `SOUR` [S54], [S55], [S4]. Keep the source wording in `TEXT` and put the researcher's
interpretation in the citation's `NOTE` [S4].

## 5. Keep names, dates and calendars as the records give them

- **Keep the original name spellings, the date uncertainty, the calendar and the historical jurisdiction.**
- **Write an Old Style date as Julian in the target syntax:** `JULIAN 3 MAY 1892` in 7.0 [S1], `@#DJULIAN@ 3 MAY 1892` in 5.5.1 [S4], [S8], except for the 5.5.1 dual-year form below. A 7.0 date without a calendar is read as Gregorian [S1], so the keyword is required. Never convert a date to New Style silently; take the offset for the date's century from evidence/proof judgment.
- **Keep a dual year.** Before 1752, England, Wales, Ireland and the British colonies began the year on 25 March; Scotland used 1 January from 1600 [S9], [S10], [S19]. A date from 1 January to 24 March may therefore belong to the next modern year; a record may write it as a dual year such as 1731/32. 5.5.1 has a form for this: the year, a slash and the last two digits of the next year, as in the standard's example `15 APR 1699/00` [S16]. Write such a date as `2 DATE 30 JAN 1648/49`, with two digits after the slash and without `@#DJULIAN@`: the 5.5.1 grammar allows the slash only in its Gregorian date form, which is the default [S16]. In 7.0 the year is a plain integer with no slash form [S1]. Put the New Style year in DATE, keep the Julian calendar keyword, and put the literal dual date in PHRASE: `2 DATE JULIAN 30 JAN 1649` with `3 PHRASE 30th of January, 1648/9`. Moving the year start does not convert the day and month to Gregorian. FamilySearch's migration guide also shows `2 DATE JULIAN 30 JAN 1648` for this date [S12], so programs may disagree on the year of a JULIAN date from 1 January to 24 March; the PHRASE keeps the literal date. If the year itself is uncertain, write `2 DATE BET 1648 AND 1649` with `3 PHRASE 1648/9` [S1]. Never drop to one year silently: that moves ages and the order of events by a year. How to read such a date: [evidence/proof judgment § Follow record versions and test disputed dates](evidence-proof-judgment.md).
- **Do not pad an approximate date.** `ABT 1890` stays `ABT 1890`, never a full day and month. Both 5.5.1 and 7.0 have `ABT`, `CAL` and `EST` for approximations, `BEF` and `AFT` for one-sided bounds, `BET … AND` for a range, and `FROM … TO` for a period [S1], [S4]. The versions differ in how they write the calendar and a BC year (section 1). If the target version cannot express a detail, keep it in a NOTE and in the notes, and say what was lost.
- **When versions conflict, keep both.** For example, a tree gives a birth year and a document gives a Julian date in another year. Keep both in the notes with their provenance, and add a NOTE in the export that names the dispute. Do not choose one silently.
- **Never re-export a disputed link as confirmed, and never overwrite the user's file** with a new conclusion.

**Classify an additional recorded name on its `NAME` structure.** In 5.5.1 a custom
classification can go in the subordinate `TYPE`, as in `2 TYPE Namesake`. In 7.0
use a listed name type when it fits. For a custom label use `2 TYPE OTHER` with
`3 PHRASE Namesake` under it [S56], [S4], [S1].

**Keep the method on a 5.5.1 romanized name or place.** Read the subordinate `TYPE`
under `ROMN` as the romanization method. Preserve a sender-defined method that fits
the 5-to-30-character field even when it differs from the listed examples [S56], [S4].

**Store the gazetteer ID under the event's place in GEDCOM 7.0.** Keep the place
name on `PLAC`, put the place ID on `EXID` directly under `PLAC`, and put the
issuing authority's URI on `TYPE` directly under `EXID` [S1]. Emmerich illustrates
this with the GEDCOM line `TYPE http://gov.genealogy.net/` for GOV [S82]. For FamilySearch
Places, use the registered `TYPE` value `https://gedcom.io/exid-type/FamilySearch-PlaceId`
[S83]. GEDCOM recommends a `TYPE` prefix that forms a stable entry URL when you
append the `EXID` value and also permits an authority URI with a separate lookup URL [S1].

**Privacy gate:** <!-- privacy-gate: link --> The gazetteer lookup sends only the public place ID to GOV or FamilySearch Places. Review the privacy gate in `SKILL.md` before opening the entry. Keep the GEDCOM and its links between people and places on the user's device, including any event details about living or possibly living people.

**Open the gazetteer entry by its public place ID.** For GOV, append the ID to
`https://gov.genealogy.net/` [S84 @2026-12-11]. For FamilySearch Places, append it
to `https://www.familysearch.org/research/places/?focusedId=` [S82 @2026-12-11],
[S85 @2026-12-11]. Check the entry's name and jurisdiction against the intended
place before writing the ID.

**Expand abbreviated years according to what the source establishes.** If `1950-57`
means a period that lasted across those years, use `FROM 1950 TO 1957`. If it bounds
the unknown date of a single event, use `BET 1950 AND 1957` [S56], [S4], [S1]. If
the wording cannot be resolved and must travel as a date phrase, use `2 DATE (1950-57)`
in 5.5.1. In 7.0 use a bare `2 DATE` with `3 PHRASE 1950-57` [S56], [S4], [S1].

**Keep an open-ended period open.** For a state or activity with a known start and
unknown end, use `DATE FROM 1 JAN 1900` in 5.5.1 or 7.0. Reserve `AFT` for an event
whose date is known only to fall after a bound [S4 @2026-12-12], [S1 @2026-12-12].
In a Gramps Desktop 5.2 transfer, check that the receiving program retains the start
and leaves the end open [S117 @2026-12-12], [S121 @2026-12-12].

## 6. Convert a supplied tree without culling or confirming it

- **A pure format conversion keeps every claim and link of the supplied tree,** unverified ones included, with their provenance and status. It is not an evidence cull: do not drop claims that would fail the bar for new research findings. It confirms nothing either.
- **List every custom tag, attachment and media link that was not carried over,** and carry its meaning in a standard NOTE where you can.
- **Media files do not travel inside a `.ged` file.** A 5.5.1 `OBJE` `FILE` value is a local or remote file reference [S4]. A path on the sender's computer, such as the migration guide's `d:\Media\…` example [S12], breaks after transfer when that path is not available on the receiving computer. 7.0 defines GEDZIP: a `.gdz` zip archive that holds the dataset as `gedcom.ged` together with the local media files it references [S1]. Write a GEDZIP only when the destination imports it; otherwise hand the media files over separately and list them.
- **Do not call a conversion lossless, or an import into another program successful, until you have checked it in that program.** For transfers between RootsMagic, Ancestry and FamilySearch, use the RootsMagic recipe's destination check.

**Privacy gate:** <!-- privacy-gate: export --> A Gramps backup or transfer export copies tree data and linked files, which may concern living or possibly living people, from Gramps and its media folders to files on the user's own device. Answer the privacy gate in `SKILL.md` before exporting and keep the backup local. Apply section 8 before sharing a transfer copy.

**Keep a native Gramps backup with its media.** For a private tree backup in Gramps
Desktop 6.0, export **Gramps XML Package (family tree and media)** (`.gpkg`) without
filters and resolve any **Missing Media** warnings. The package holds the tree and
the linked files. GEDCOM can omit Gramps-specific tree details [S159 @2026-12-12].
For a local GEDCOM transfer, keep the linked photos, scans and record extracts
alongside the `.ged`, as the Habr author suggests [S158 @2026-12-12]. During the
receiving-program check, open the attachments from their records to verify the paths.

**Check longer values on a supplied 5.5.1 `SEX` line before converting.** The defined
codes are `M`, `F` and `U`. The 1-to-7-character field can also carry full words
such as `Male` or `Unknown` [S56], [S4], [S12]. In 7.0 use the single-letter code
that matches the supplied meaning. Keep the original text in the notes if its
meaning is unclear [S1], [S12].

**Open a supplied GEDZIP with its media paths intact.** In a local receiving program, use
its GEDZIP import if available [S51]. If the program accepts the enclosed GEDCOM version
and requires a plain `.ged` file, unpack the whole archive into a folder on the user's
device. Keep the directory structure and open `gedcom.ged` from that folder. Open packaged
attachments from their records in the receiving program to verify that its media links
work [S47], [S49], [S1].

**Privacy gate:** <!-- privacy-gate: export --> An Agelong Tree photo export copies originals that may depict or name living or possibly living people into a folder beside the local `.ged` on the user's device. Answer the privacy gate in `SKILL.md` before copying. Apply section 8 to the tree and photos before any handoff.

**Keep the Agelong Tree photo folder with the `.ged`.** Turn on **Сохранять фотографии
в отдельную папку** in version 5 [S78 @2026-12-11] or **Копировать фотографии в папку**
in version 6 [S79 @2026-12-11]. For a local transfer, move the photo folder with the
`.ged`, as the Dzen author suggests (from the available excerpt [S77† @2026-12-11]).
Keep the generated `.files` folder name and location beside the GEDCOM so the relative
photo paths still work [S78 @2026-12-11], [S79 @2026-12-11]. Open the photos from their
records in the receiving program and list any missing photos or other documents in the
export packet.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Loading a match tree places the match's and relatives' names, relationships and events, which may identify living people, in TreeScope's local browser session. Answer the privacy gate in `SKILL.md` before loading the file and account for any kit identifiers it contains. Use only a tree file the user is authorized to process and leave match lists and segment files out of the tool.

**Load a supplied match-tree CSV into TreeScope.** Use TreeScope when a supplied
match tree needs to be converted to GEDCOM [S75 @2026-12-11]. In TreeScope's local
browser session, choose **Import Data → Import Tree CSV** and select the tree CSV
in the FamilyTreeDNA or One2Tree format [S76 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: export --> The TreeScope export writes the selected match's and relatives' tree data, potentially about living people, from the browser session to a separate file on the user's device. Answer the privacy gate in `SKILL.md` before saving and keep the result local.

**Export the selected TreeScope tree as a local GEDCOM.** Select the intended tree,
open **GEDCOM Preview**, leave **DNA suffix** clear and choose **Download .ged**
[S76 @2026-12-11]. Keep the input CSV and compare the parent links in the derivative
with it. Use the tree's connections as research leads.

**Privacy gate:** <!-- privacy-gate: export --> A Behold export copies the selected tree data, which may include living or possibly living people, from Behold to a new file on the user's own device. Answer the privacy gate in `SKILL.md` before exporting and keep the derivative local.

**Choose the Behold export mode for the receiving program.** In Behold 2, use **File → Export → GEDCOM same as input** to retain the selected data's custom structures for reuse in the sending program [S38 @2026-12-11], [S39 @2026-12-11]. Choose **GEDCOM all programs** when the destination needs a 5.5.1 derivative. That mode can rewrite custom or nonconforming structures as events or notes [S38 @2026-12-11], [S39 @2026-12-11]. Check the Organize and Filter selections before exporting the full tree [S38 @2026-12-11]. Use the unchanged input text to verify what was supplied. Behold interprets nonstandard structures when it builds the Everything Report [S37 @2026-12-11], [S44 @2026-12-11].

**Filter a Behold export to the requested people.** In Behold 2.0, use **Filter** to limit
ancestor generations, descendant generations or both [S52 @2026-12-11], [S53 @2026-12-11].
Before using **DNA Matches** or setting a maximum under **Connection Counts**, check that
the intended reference person is first in the **Everything Report** [S53 @2026-12-11]. **DNA Matches** uses
the genetic relationships recorded in the tree [S53 @2026-12-11]. Review who remains in the
report after all active filters are applied together [S53 @2026-12-11]. Save the selection
to a separate local `.ged` through **File → Export**, using the mode above that suits the
receiving program [S38 @2026-12-11].

If the subset should exclude living people, turn off **Include Living**. Notes and sources
for deceased people can still name living people [S53 @2026-12-11]. Apply section 8's
living-person rules to the written file before sharing.

**Privacy gate:** <!-- privacy-gate: export --> Downloading missing media copies photos and record images that may concern living or possibly living people from the source provider to the user's own device. Answer the privacy gate in `SKILL.md` before downloading and keep the files local.

**Recover missing photos and record images after import.** Compare the attachments in the
destination with those in the sending tree. Look for the missing files in the user's local
copies. If the sending service offers a download the user can access, save the file locally.
In a local destination, manually reattach each recovered file to the corresponding person,
event or citation and open it there to verify the attachment. List unrecovered files in the
export packet [S30], [S31], [S32].

**Check every file reference on a media object passed through Gramps Desktop 5.2.**
When only one image appears, find the corresponding `OBJE` record in the unchanged
sending GEDCOM and check every subordinate `FILE` line. A 5.5.1 media record can carry
several file references [S4 @2026-12-12]. Gramps can keep just one of them
[S117 @2026-12-12], [S119 @2026-12-12]. Check for an omitted reverse side or other
companion image before treating the attachment as complete.

**Privacy gate:** <!-- privacy-gate: upload --> Reattaching recovered media online sends photos or record images, which may concern living or possibly living people, from the user's device to the online tree service the user chose. Answer the privacy gate in `SKILL.md` and apply section 8's living-person rules to the files and their captions before uploading.

For an online destination, upload only the recovered files cleared for that destination and
audience. Restore each attachment to its corresponding entry and open it there to verify it.

**Plan a direct FamilySearch transfer to Storied.** For a standard Storied account, the tree
import is free and importing FamilySearch Memories requires a paid subscription [S34 @2026-11-23].
On a linked Storied Latter-day Saint account, eligible Memories transfer automatically with
relatives, and great-great-grandparents' Memories stay on FamilySearch [S35 @2026-11-23].
Check which account and import scope apply before starting.

**Privacy gate:** <!-- privacy-gate: link --> Connecting FamilySearch to Storied gives Storied access to the account holder's FamilySearch account data within the authorization scope. Answer the privacy gate in `SKILL.md` before granting access, including for any automatic transfer.

**Privacy gate:** <!-- privacy-gate: upload --> A direct transfer sends relatives' tree data and any imported Memories, such as stories, photos, documents and recordings, from FamilySearch to the user's chosen Storied account. They may include living or possibly living people. Answer the privacy gate in `SKILL.md` and apply section 8 to both the tree and the Memories before starting. Skip a transfer that cannot exclude data without permission.

For the direct tree transfer, choose **Import from FamilySearch** in Storied [S36 @2026-11-23].
Have the account holder authorize the connection only after reviewing the access scope and
clearing both gates for the tree and anything that may transfer automatically.

For a standard Storied account, check **Hints** on the person's Storied profile for available
FamilySearch Memories [S34 @2026-11-23]. Import only the Memories cleared for Storied and
its audience.

Before reusing FamilySearch stories and photos in a family history, an option suggested in
the sponsor segment (based on the available excerpt [S33]), open each intended item in
Storied and check its attachment. List missing items in the export packet.

## 7. Bring a supplied tree into existing research

- **Keep the file unchanged as a source.** Record where and when you received it, and its SHA-256 hash.
- **Decode before you match.** Earlier versions allowed several character encodings and defaulted to ANSEL; 7.0 uses only UTF-8 [S1]. Decode a 5.5 or 5.5.1 file with the character set its header declares. If names show stray accented capitals or symbols where letters belong, the file was decoded with the wrong character set: fix that first. Next, repair family links recorded on only one side, in the FAM record but not in the person's record or the reverse. Run duplicate detection only after both repairs. Otherwise a garbled spelling and the correct one, or a half-linked record and its fully linked twin, look like two people.
- **Map its cross-reference IDs to your own person handles** in a small table. Do not merge same-named people automatically, and do not overwrite existing candidates. Same-named children of one couple may be two children, one named after a dead sibling: run the burial and forward-trace test in [evidence/proof judgment § Techniques that work](evidence-proof-judgment.md) before you merge them.
- **Enter its links as hypotheses** until the documents behind them are evaluated. A website copy of the same tree is not a second source; test independence as evidence/proof judgment sets out.
- **Never mark anyone deceased from a birth-year cutoff or a missing death date** in order to export, share or publish them. Treat probably living people as living.
- **State partial coverage,** for example "40 of 200 people parsed", and keep the unsupported fields for review. Work on the parsed part without waiting for the rest.
- **Do not let a re-import restore an identification rejected earlier.** Keep the rejection, its reason and any justified revision, as the evidence/proof judgment worksheet does when a premise changes.

## Check a cited Archion register

**Privacy gate:** <!-- privacy-gate: request --> Send only the cleared locality, date range and register type to Archion’s public catalogue. Clear any identifying data in those terms and obtain explicit permission from any living or possibly living person they identify. Keep the lookup local if the destination, catalogue return scope, access or permissions remain unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

If the tree’s Archion citation lacks a usable book link, search Archion’s signed-out catalogue by locality and narrow by date range or register type. The archive browse route runs through the district or deanery to the locality. A green arrow marks a digitized book. [S165 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: link --> Verify the link destination or selected register, the pages the Archion viewer can return, and the account holder’s access. Clear the exact link, including any identifying parameters, or the locality, register and image locator that the viewer request sends to Archion. Clear all identifying data and also obtain explicit permission from any living or possibly living person it identifies. Keep the comparison local if the destination, return scope, access or permissions remain unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

For a pass-restricted scan, the account holder needs to be signed in with an active pass. After checking access for the specific book, open the cleared Archion link or select **Digitalisat anzeigen (Viewer)** for the verified register. Compare the entry with the person and event in the tree before citing it. Check reproduction rights separately. [S165 @2026-12-20]

**Identify the lineage-linked file before import.** When compatible software supplies both
a FamilySearch GEDCOM X response and a converted `.ged`, preserve both as received.
FamilySearch’s API uses GEDCOM X [S162]. Use the converted file for the lineage-linked
import. Read its `HEAD.GEDC.VERS`, check it against the destination’s supported version,
and compare its people, relationships and attached citations with the received source [S1] [S4].

## Check the scope of a FamGEN branch retrieval

**Privacy gate:** <!-- privacy-gate: link --> Verify the exact registered FamGEN app, redirect destination and FamilySearch permissions, including the account and profile data FamGEN can receive and the operations it can perform. Clear every identifying field for that access and obtain the account holder’s explicit authorization and any other required living-person permission. Verify the intended fetch’s exact possible return scope and exclude access beyond what the account holder approves. Keep the branch local if the app, scope, access or permissions remain unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

When the user chooses FamGEN for branch retrieval, check the registered app’s client ID and redirect page. FamGEN’s **Login** opens a FamilySearch consent dialog. Check the app-specific consent scope for the data and operations it grants, and ensure any actual profile access is confined to approved public profiles of deceased people. Have the account holder grant FamGEN only the verified and explicitly approved access in the FamilySearch consent dialog. Check FamGEN’s status before retrieval. [S154 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: request --> Clear the exact focus person ID, fetch direction, generation limits and all identifying data sent by FamGEN to FamilySearch. Before entering the ID, verify the full possible API response to FamGEN for every person and field, including source links and relationship data. Restrict it to cleared public profiles of deceased people and data free of living-person identifiers. Living-person permission is an additional condition for any identifying account data. Keep the branch plan local if the exact response scope, destination, access or permissions remain unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

The **Fetch** options specify ancestors, descendants or both. Enter the cleared **Focus person ID**, set **Ancestors (gen.)** and **Descendants (gen.)** as needed, and start the chosen fetch. Compare the returned focus person and generations with the approved request, log gaps, and verify links against records. Review a returned copy locally if available and keep any supplied `.ged` unchanged for the import checks. **Tree / Topola** requires a separate review of what the viewer would receive and return. [S166 @2026-12-20]

**Keep a supplied GEDCOM 5.3 file from GEDBAS in scope.** Evaluate its entries and
citations as research leads when the 5.3 header is the only reason to suspect test
data. In his 2024 GEDBAS review, Zedlitz describes a 5.3 upload he initially took
for a test and found to contain actual genealogy data [S145].

**Check the scope of a supplied GenOnline legacy GEDCOM.** Confirm from the file's
provenance that it is the genealogical estate (*Nachlass*) copy under the
CompGen–GenOnline agreement. The agreement provides for that copy separately from
routine GEDBAS extracts [S143 @2026-12-12], [S144 @2026-12-12]. List media records
and submitter address data under **Coverage** as export omissions [S143 @2026-12-12].
Leave open whether the original webtrees tree contained them.

**Compare records across successive GEDCOM exports.** Resolve pointers within each
file [S4], [S1]. Match person records by their recorded details, family records by
their members and relationships, and source records by their bibliographic details.
A later export can reuse a cross-reference ID for a different record or renumber an
unchanged record [S114]. Count additions, edits and deletions only after comparing
the underlying records, and leave uncertain matches unresolved.

**Privacy gate:** <!-- privacy-gate: export --> The GedView baseline export copies names, events, family links and notes, which may concern living or possibly living people, from the main tree to a local `.ged` for the user's own iPhone or iPad. Answer the privacy gate in `SKILL.md` before exporting and transfer the file only between the user's own devices.

**Export a baseline for GedView.** Save a GEDCOM 5.5.1 copy from the main tree for
the user's iPhone or iPad [S128 @2026-12-12]. Record when mobile editing begins.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The GedView import loads the baseline's names, events, family links and notes, which may concern living or possibly living people, into GedView on the user's own iPhone or iPad. Answer the privacy gate in `SKILL.md` before opening the file and keep the tree local.

**Open the baseline as a separate tree in GedView.** Use a distinct filename. An
import with an existing tree's name can replace that tree [S129 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: export --> The GedView return export copies the selected tree data, which may concern living or possibly living people, from GedView to a file for the user's own computer. Answer the privacy gate in `SKILL.md` before exporting and transfer the file only between the user's own devices.

**Export the whole mobile tree or just the changes.** Cooke suggests choosing
between the two scopes (from the available excerpt [S126† @2026-12-12] and the
episode's show notes [S127 @2026-12-12]). In GedView's **Export** settings, keep
**All People** on. For the full tree, use **Changes → Since Created**. To return
only records changed during mobile work, set **Changes** to when that work began
[S128 @2026-12-12], [S129 @2026-12-12]. Save the returned file on the user's own computer.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The returned GEDCOM import loads names, events, family links and notes, which may concern living or possibly living people, into the user's desktop genealogy program. Answer the privacy gate in `SKILL.md` before opening the file and keep the comparison local.

**Import the returned GEDCOM into a separate local project.** Compare it with the
baseline and the current main tree. Reconcile the returned changes against both
before applying them. Verify suspected deletions in the mobile tree itself.

**Privacy gate:** <!-- privacy-gate: export --> An Open Archives GEDCOM download copies the selected record's names, roles, dates, places and citation, which may concern living or possibly living people, to the user's own device. Answer the privacy gate in `SKILL.md` before downloading and use a local genealogy project.

**Transfer an Open Archives record with its citation.** When an AI result points to an
Open Archives record, download the GEDCOM from the record page. With Plus, choose
**Download data → GEDCOM** to carry over the people, their roles and the citation
[S111 @2026-12-12]. Treat GEDCOM text generated in a chat as a draft, even when it
includes a source citation [S109 @2026-12-12], [S110 @2026-12-12]. Open the downloaded
file in a separate local project and check the imported citation against the record
page before adding any findings to the working tree.

**Trace each union and each generation in an AI-generated GEDCOM.** Compare the
starting relationship list and the chat's answer with the file. For each listed
half-sibling, check for an `INDI` and a `CHIL` in the shared parent's `FAM` for the
correct union. For each listed grandchild, follow `FAMC` to the family and confirm
the matching `CHIL`, then trace the connecting parent back to the grandparent the
same way [S4], [S1]. Restore a missing link in the working copy only after the
underlying evidence supports it. In CompGen's example, the file omitted half-siblings
named in the chat and missed the mother of the named grandchildren [S122].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The GEDCOM opened for visualization can contain names, events, family links, notes and media references about living or possibly living people. It goes into the chosen graph editor or genealogy program on the user's device. Answer the privacy gate in `SKILL.md` before opening the file and keep the file and view local.

**Choose the view for a large GEDCOM.** Use a radial layout to inspect the recorded
connections and overall scale, as the Dzen author suggests (from the available excerpt
[S100†]). Open the file in a compatible local graph editor for that overview [S101],
[S102]. For a conventional family tree display, use local genealogy software with a
dedicated tree chart [S103].

**Privacy gate:** <!-- privacy-gate: link --> Opening a profile URL sends the person's profile ID to Familio. Adding the link can disclose the connection between that person and the graph node to the graph's audience. Answer the privacy gate in `SKILL.md` before opening or adding links. For anyone who may be living, follow the Living people rule and use only a user-supplied link cleared for this audience.

**Link a graph node to its published Familio profile.** For the graph-to-profile links
described by the Dzen author (from the available excerpt [S92† @2026-12-11]), compare
the `1 _UID` directly under the person's `INDI` in the supplied Familio export
[S93 @2026-12-11] with the ID in the corresponding profile URL, as in the
search-result example [S94† @2026-12-11]. Use the URL only if the IDs match and it
opens the intended entry while signed out [S95 @2026-12-11]. Leave the node unlinked
if either check fails. Keep the cross-reference ID for GEDCOM pointers and use the
profile URL to navigate to the same tree entry.

**Trace a spouse's missing branch in the file.** When a chart stops at a spouse, find
that person's `INDI` in the unchanged GEDCOM and follow each record-level `FAMC` to its `FAM`.
Check whether the spouse appears as `CHIL` and which partner pointers the family
contains before reporting what the file says [S4], [S1]. The gtree2 renderer described
in 2023 displayed a spouse reached through the other partner and skipped the spouse's
family of origin [S65].

**Trace a missing 5.5.1 detail from the sending tree to the receiving program.** Compare
the unchanged export with the same entry in the originating program's tree, if available
[S47], [S48]. Check whether 5.5.1 defines a standard structure for the detail. If it does,
check whether the sender used that structure in the right place. For a correctly written
value, check whether the receiver can store that kind of detail and where it displays it
[S45], [S4], [S49]. Record any limit of the format and the point where the detail was lost,
or leave the cause unresolved. A blank in the imported tree is no finding about the person
or event.

**Identify webtrees tags from the shared note text.** Follow the person's note pointer
in the unchanged file to the level-0 `NOTE` in 5.5.1 or `SNOTE` in 7.0 [S12]. Check the
text against the sender's tagging convention, such as a `TAG:` prefix [S104], [S105].
Either shared-note record can hold a group label or an ordinary annotation [S104]. Before
using an imported tag to select people, verify that the receiving program restored
the group and its membership. If it only displays the annotation, preserve the note
and its links and record the missing selection function in the export packet.

**Check the exceptions log for the Treebard importer described in 2024.** If the import
has a log, compare its entries with the unchanged GEDCOM. Look for custom tags and
little-used standard structures in the file even when the log has no entry for the
missing detail [S54], [S55].

For an ambiguous 5.5.1 structure, consult the *GEDCOM 5.5.1 Annotated Edition* for reading
guidance. Check conformance against FamilySearch's 5.5.1 specification before editing the
file [S45], [S46], [S50], [S4].

If a field or witness link disappears after import, compare the unchanged GEDCOM text with the destination's supported mapping. Record whether the value was absent, under a standard tag or under the sending application's custom tag. GEDCOM 5.5.1 has no standard event-witness link: it lists `WITN` among removed tags and its `ASSO` links one individual to another. An extension such as `_WITN` requires a destination that understands the sending system's use; test the witness, event link and citation in that destination [S20](https://www.beholdgenealogy.com/blog/?p=3897), [S21](https://www.beholdgenealogy.com/blog/?p=3873), [S22](https://gedcom.io/specifications/ged551.pdf).

**Check the individual record when a birth or death disappears.** Look for custom tags
such as `_BORN` or `_DIED` in the unchanged file and verify their meaning against the
sending program's mapping. Once the mapping is clear, use the standard `BIRT` or `DEAT`
structure in the interchange copy with the supplied event details and citations
[S56], [S4], [S1].

**When the place name imports without its details, trace the event's `PLAC` in the unchanged GEDCOM.** In a RootsMagic file with a level-0 `_PLAC` record, match the event's place text to that record's value [S37], [S40]. In a Legacy file with a level-0 `_PLAC_DEFN` record, match it to the record's subordinate `PLAC` value [S40], [S41]. In GEDCOM-L, follow the `_LOC` pointer under `PLAC` to its level-0 `_LOC` record [S42]. Record any details found there that the destination omitted.

In a 5.5.1 `FAM` record, read `MARL` as a marriage-license event and associate its subordinate `PLAC` with that license [S37], [S4]. Keep the license place separate from the marriage place.

**Read `CONF` as a general confirmation event.** In GEDCOM 5.5.1 and 7.0 the tag
leaves the denomination open [S4], [S1]. If the program displays *Konfirmation*,
check the event's subordinate `TYPE` and `RELI` and the cited record for the rite
[S4], [S1]. Use *Firmung* in German descriptions when the evidence identifies the
Catholic rite, following the distinction Hartenthaler discusses [S113]. Leave the
denomination unresolved when the display label is the only clue.

For a person independently known to be deceased when both death date and place are unknown, GEDCOM 5.5.1 uses `1 DEAT Y` to assert the event. Verify that the receiving program preserves that assertion without inventing a date. Do not add it merely because a death field is empty or a privacy cutoff makes death seem likely; retain the evidence and unresolved status under the rules above [S23](https://www.beholdgenealogy.com/blog/?p=3910), [S22](https://gedcom.io/specifications/ged551.pdf).

## 8. Check the written file before handing it over

- **Check that the file conforms to the declared version:** the header, the character set, the date syntax and the tags of that version. A 5.5.1 header needs `SOUR`, `SUBM`, `GEDC` with `VERS` and `FORM LINEAGE-LINKED`, and `CHAR`, and the file needs the SUBM record that `SUBM` points to [S4]. That record needs a `NAME` [S16], and every copy of the file carries it: ask the user, write the name or label the user chooses for the file's submitter, and do not invent one. In a 5.5.1 file every line, counting its level, cross-reference ID, tag, value, delimiters and terminator, is at most 255 characters, and every cross-reference ID, counting its `@` signs, is at most 22 [S16]. Check the 5.5.1 grammar for the field before continuing a value. Where the field permits `CONC`, split between two non-space characters so the next part joins without adding a space or a line break [S16]. Where the field permits it, `CONT` marks a line break inside the value [S4]. When the full value still cannot fit, use the [research notes and locator instructions](#4-cite-the-source-and-carry-the-status-in-a-note-not-in-quay).
- **Check that every INDI, FAM and SOUR pointer resolves.** In 7.0, every pointer except the null pointer `@VOID@` must occur as the cross-reference identifier of a structure in the same file [S1].
- **Compare the exported links, citations and notes with the research notes.**
- **Privacy gate:** <!-- privacy-gate: export --> A copy prepared for sharing carries tree data that may include living or possibly living people out of the user's own files; answer the privacy gate in `SKILL.md` before handing it over.
- **Apply the living-person rules to a copy prepared for sharing.** Put a living or probably living person into it only with that person's explicit permission for the destination. Without that permission, leave the person out completely: their INDI record; every pointer to them in a FAM record, with the marriage and other events of a couple they belong to; any FAM record left empty; and the notes, citations and media about them. Redaction does not replace permission: a person kept under a placeholder name, without dates, or as a nameless spouse or child in a family record still appears, with their relationships. Also leave out private notes and attachments the user did not choose to share. Writing a local export publishes nothing; do not upload the file or its attachments anywhere the user did not choose.
- **Report what was not checked.** Give the file path, the version and the material limits of the transfer.

**Check the raw AI draft before import.** Compare `GEDC.VERS` with the target
version and run section 9's blank-line check before testing the import [S16]. In
Hartenthaler's 2023 test, webtrees accepted an AI draft with stray blank lines, and
the draft he posted declares GEDCOM 5.5 [S160], [S161].

**Check confidentiality in the sending tree before clearing a Gramps Desktop 5.2
copy for sharing.** Use the original private markings and any `RESN confidential`
values in the unchanged input to identify confidential records [S117 @2026-12-12],
[S4 @2026-12-12]. A missing or bare `RESN` in the exported file gives no clearance.
The 5.2.0 writer can emit `RESN` without its value [S118 @2026-12-12]. Apply this
section's sharing rules to the written copy and confirm that it omits the private details.

**Keep a 5.5.1 media `FILE` reference intact if shortening it to 30 characters
would break the link** [S56], [S57]. Check that the attachment opens in the
receiving program and report broken links in the export packet.

**Inspect the whole sharing copy, including people outside its person records.** Follow this
section's conformance check for continuation lines before searching reconstructed text. Inspect all text values:
source titles, authors, publication details and citation text (`SOUR` `TITL`/`AUTH`/`PUBL`/`TEXT`),
notes, media filenames and titles (`OBJE` `FILE`/`TITL`), and submitter or repository contact
details (`SUBM`/`REPO`). Open the included images and attachments too. Look for informants,
letter writers and correspondents who may be living even though they have no `INDI` record;
search their known name forms and inspect references to them by relationship. Apply the same
permission and complete-omission rule to their information. Keep every other historical citation
in the sharing copy. Retain exact private citations and omitted material in the unchanged
private original, and list withheld items under the packet's **Sharing** row using descriptions that do not repeat
the private details. Renaming a file does not make its contents ready to share.

**Export a separate GEDCOM for the AI chat.** When the user chooses a hosted AI
chat, prepare a local copy that omits living and possibly living people, as Steve
Little suggests [S156]. Use an export filter that removes their records altogether
if the program offers one. Apply the whole-file inspection above to the written
copy, including any remaining mentions in notes and citations.

In Gramps Desktop 6.0, choose **Do not include living people** in the **Living
Filter** of the GEDCOM export assistant [S157 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: upload --> Attaching the GEDCOM sends the relatives' names, events, family links, citations, notes and media references in the file to the chosen AI chat provider. These can identify living or possibly living people if any details remain. Answer the privacy gate in `SKILL.md` before attaching the file.

**Attach only the cleared GEDCOM copy.**

**Check the chart proof against the shared GEDCOM.** Before approving a print,
compare the service's rendered chart with the cleared sharing copy. Check names,
dates, family links and branch coverage in the rendered chart. A successful
import can still produce a chart with errors, as the live-chat account illustrates
(from the available excerpt [S130†]).

For a Family Chartmasters custom chart, use the digital preview supplied before
printing [S131 @2026-12-12]. For other order types, confirm that a proof is part
of the order before relying on one.

**Privacy gate:** <!-- privacy-gate: contact --> A proof correction can disclose names, dates or family links about living or possibly living people to the chosen chart service's staff. Answer the privacy gate in `SKILL.md` before sending corrections and use the existing order channel.

**Flag proof discrepancies for correction.** Send only the cleared details needed
to correct the chart. Hold print approval until the revised proof shows the corrections.

**Privacy gate:** <!-- privacy-gate: export --> A Behold round trip writes another local GEDCOM and read logs on the user's own device. The files may contain data about living or possibly living people. Review the privacy gate in `SKILL.md` before re-exporting and keep both exports, the logs and the comparison local.

**Round-trip a Behold 5.5.1 export.** Reopen the first export in Behold and inspect the errors and warnings in its read log [S44 @2026-12-11]. Resolve errors before handing the file over. Review warnings, such as a value-length warning, and record any that remain [S43 @2026-12-11].

Based on the available excerpt, Behold’s developer tested traversal of the Everything Report by searching for text known to be absent and checking for a system error. To repeat the check, verify that your release searches from the beginning through the end of the report. Record the check as incomplete if the search errors or you cannot verify that it finished. Assess the report’s genealogy separately against the GEDCOM. This guidance is based on the available excerpt. [S167]

Re-export the reopened file to a second local GEDCOM with the same settings, then reopen that file for its read log. Compare the GEDCOM files byte for byte and compare the two read logs, ignoring only run metadata such as dates, filenames and file sizes in the logs [S43]. Investigate any other difference. Check conformance and test in the intended receiving program separately.

## 9. When the destination rejects the file or replaces a tree

- **Separate conformance from importer support before you edit the file.** A file that passes a local parser can still be rejected by a program. Check the rule in the target version's specification first, then the program's own import help.
- **Check the version differences that trip importers** [S1]:
  - **`@` in a value:** 5.5.1 doubled every `@`; 7.0 doubles an `@` only when it is the first character of the line string.
  - **Cross-reference IDs:** in 7.0 an ID is any run of uppercase letters, digits and underscores between `@` signs, so a leading digit is allowed. `@VOID@` is reserved.
  - **Date phrases:** 5.5.1 put them inside the DATE value; 7.0 moved them to a PHRASE substructure.
- **Privacy gate:** <!-- privacy-gate: upload --> A test upload sends tree data, possibly about living or possibly living relatives, to an online tree service; answer the privacy gate in `SKILL.md` before uploading even a test file.
- **Never upload a reduced test file over an existing online tree.** A re-import can replace the tree. Familio's help (a Russian-language tree service; checked 2026-11-04) says a re-import always fully replaces person pages: the new file replaces the old one, and all edits made by hand on Familio are lost [S11]. Test on a separate test tree or with a small synthetic file, and only on a destination the user chose.

**Recover readable data from a rejected file.** If the strict reader rejects all or
part of the file, open the unchanged file in a local reader that can continue past
format errors. Compare recovered records with the original text and report any gaps
under Coverage [S56], [S44].

**Run the standards check on the supplied file separately.** Use a local validator
that supports the declared version. Review its diagnostics against the affected lines
before writing the derivative. Keep the validation result even if the viewer opened
the file successfully [S56], [S58].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Opening a GEDCOM for an Ahnenblatt import test loads names, relationships, events, citations and notes, which may concern living or possibly living people, into Ahnenblatt on the user's own device. Answer the privacy gate in `SKILL.md` before opening the file and keep the test local.

**Test a large GEDCOM in the receiving version of Ahnenblatt.** The version 5 demo
opens existing GEDCOMs with more than 50 people. Its 50-person limit applies to
entering people [S112 @2026-12-12]. Junkers suggests the free 2.99 release for trying
larger files [S106 @2026-12-12], [S108 @2026-12-12]. Version 2.99 has one source text
field and one note text field per person. Test whether event-level citations and
notes survive in the version that will actually receive the file [S108 @2026-12-12].

**Reset a changed GEDCOM import date format in Ahnenblatt 3.56.** In **Extras →
Optionen → GEDCOM-Import**, choose **Standard** to restore the Windows short date format
[S123 @2026-12-12], [S124 @2026-12-12], [S125 @2026-12-12]. Compare the dates shown
in the local import test with the original `DATE` values before editing the file.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Généatique trial import loads names, relationships, events, citations and notes, which may concern living or possibly living people, into the Généatique desktop app on the user's own device. Answer the privacy gate in `SKILL.md` before importing and keep the original file and test tree local.

**Test a large GEDCOM in Généatique during the Prestige trial.** Import the file
into a separate local tree in the desktop app [S149 @2026-12-12]. Use the 15-day
window for a full GEDCOM 5 or 7 import without a cap on people per tree
[S148 @2026-12-12].

**Check the imported tree after the trial.** Reopen it and search for a known
person before buying a license just to look up existing entries. Junkers describes
continued search in Généatique 2026 after expiry (from the available excerpt
[S147† @2026-12-12]). For further data entry after expiry, use the free edition's
50-person limit per tree to determine whether you need a license
[S148 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: upload --> An Ancestry GEDCOM upload sends the prepared tree file, which may contain data about living or possibly living people, to the user's chosen Ancestry account. Answer the privacy gate in `SKILL.md` and apply section 8's living-person rules before selecting the file.

**Import the prepared `.ged` into Ancestry.** A free registered guest account is sufficient
for the upload [S59 @2026-12-11], [S25 @2026-12-11], [S60 @2026-12-11]. From Ancestry's upload
help, choose **Upload a family tree**, select the file and name the tree [S25 @2026-12-11].
The form defaults to a public tree. Set **Make my family tree public** to match the approved
audience before the account holder accepts the terms and selects **Upload**. Verify that a
separate tree appears under **Trees** [S25 @2026-12-11].

**Check the file against ArkivDigital's import limits.** Use GEDCOM 5.5.1 in UTF-8
for a new export. The importer accepts 5.5 and 5.5.1 in UTF-8 or ANSEL
[S152 @2026-12-12] and caps the import at 75,000 people [S151 @2026-12-12].
Convert a supplied 7.0 file locally under section 6 before importing it.

**Privacy gate:** <!-- privacy-gate: upload --> An ArkivDigital GEDCOM upload sends the prepared file and any new tree title to the user's chosen ArkivDigital account. They may disclose names, events, family links, citations and notes about living or possibly living people. Apply section 8 and answer the privacy gate in `SKILL.md` before naming the tree or selecting the file.

**Import the cleared `.ged` into ArkivDigital.** Open **Släktträd** and use the
new-tree screen to create a separate tree from the file [S150 @2026-12-12],
[S152 @2026-12-12].
If an existing tree is open, choose **Inställningar → Nytt**, name the new tree
and choose **Skapa & öppna** [S152 @2026-12-12]. Choose **Importera släktträd**
and select the file. Select the intended **Huvudperson** (main person) from the list
and choose **Importera** [S152 @2026-12-12]. Compare the completion counts with the
cleared file before treating the transfer as complete [S152 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: link --> Authorizing the module gives FamGEN access to the account holder's FamilySearch data and permissions within the approved scope. Inspect that scope and answer the privacy gate in `SKILL.md` before granting access.

**Connect FamGEN to FamilySearch for a shared-tree transfer.** Use this route when
the user has chosen to contribute data from a GEDCOM to the shared Family Tree
[S153 @2026-12-12]. Have the account holder choose **Login** in FamGEN's
FamilySearch module and authorize it in the FamilySearch dialog [S154 @2026-12-12],
[S155 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Loading the GEDCOM makes its names, events, family links and notes available to the FamGEN browser module. The duplicate check submits identifying details to FamilySearch. Apply section 8 and answer the privacy gate in `SKILL.md` for anyone who may be living before selecting the file or checking a person.

**Check GEDCOM people for duplicates in FamGEN.** Load the cleared `.ged` and
select the person in the result list. Run **Vorkontrolle FS-Update** before any
write [S154 @2026-12-12], [S155 @2026-12-12]. Compare suggested profiles with
the underlying records and leave uncertain matches unresolved.

**Privacy gate:** <!-- privacy-gate: upload, publish --> Saving a profile through FamGEN sends the selected person's identifying details, facts and any included notes to FamilySearch. The changes may be visible to others in the shared Family Tree. Apply section 8 to anyone the data identifies who may be living and answer the privacy gate in `SKILL.md` before saving.

**Save reviewed profiles through FamGEN.** Create a profile only for a documented
person whose duplicate search and evidence review leave no plausible match. For
a confirmed existing profile, update only supported details on its verified
FamilySearch person ID [S154 @2026-12-12]. Keep unresolved and unreviewed
records local. Reopen each changed profile and check the saved fields.

On MyHeritage, importing a GEDCOM creates a new family tree on the family site and does not merge it with any existing tree there; MyHeritage also does not merge two family sites directly [S17 @2026-11-12]. Tell the user that an upload creates a separate tree; it will not update or merge into their existing MyHeritage tree. Plan the merge instead: offline in Family Tree Builder before syncing, which MyHeritage suggests [S17 @2026-11-12], or by copying evaluated changes across by hand [S18 @2026-11-12]. Either way, apply §7: map the IDs, and do not merge same-named people automatically.

**Import a GEDCOM locally in Family Tree Builder.** Turn off automatic sync before
importing and keep the project local [S73 @2026-12-11]. For a standalone import, use
**File → Import GEDCOM**, select the file and name the new project [S72 @2026-12-11].
To combine trees, open the intended receiving project before running the import and
select **Merge into project …** for that project. The project merge leaves duplicate
people as separate records [S71 @2026-12-11]. Reconcile those records under section 7.

**Import into a separate local Agelong Tree file.** In version 5, choose
**Файл → Импорт → Файл Gedcom** and select the incoming file [S78 @2026-12-11],
as the Dzen author suggests (from the available excerpt [S77† @2026-12-11]).
In version 6, use **File → Import → Gedcom**
[S81 @2026-12-11] with a GEDCOM 5.5.1 file [S80 @2026-12-11]. Keep the
received file unchanged and compare the imported people and attachments
before adding anything to the working tree.

**Privacy gate:** <!-- privacy-gate: upload --> A GEDCOM import sends tree data that may include living or possibly living people to the user's chosen MyHeritage family site. During registration the account holder's signup details also go to MyHeritage. Answer the privacy gate in `SKILL.md` and apply section 8's living-person rules before selecting the file for upload.

Import the prepared `.ged` into MyHeritage. On the existing family site the user chose, select **Family Tree → Import GEDCOM**, then use **Upload** to select the file or drag it onto the page [S24 @2026-11-18], [S26 @2026-11-18]. To import while registering for a first family site, choose **Import tree (GEDCOM)** on the registration page and select the file. Have the account holder enter their name, gender and email address, then select **Get started** [S26 @2026-11-18].

**Privacy gate:** <!-- privacy-gate: upload --> A WikiTree GEDCOMpare upload sends the submitted people's names, events, family links and citations to WikiTree. They may concern living or possibly living people. Apply section 8 and answer the privacy gate in `SKILL.md` before uploading.

**Upload the prepared `.ged` for comparison in WikiTree.** If the user chooses the
GEDCOM route, submit the file through the upload link in WikiTree's GEDCOM help
and open the resulting **GEDCOMpare** report [S97 @2026-12-11]. Treat the upload as
the start of comparison. Profiles enter the shared tree one at a time after review
[S98 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: link --> Confirming a match associates the uploaded person's record with an existing WikiTree profile in WikiTree's GEDCOMpare report. The association may identify a living or possibly living person. Answer the privacy gate in `SKILL.md` before saving a match.

**Resolve the suggested GEDCOMpare matches.** Check each person's suggested profiles
against the evidence before confirming or rejecting them [S96 @2026-12-11],
[S98 @2026-12-11]. Leave uncertain identities unresolved. The main table offers
**Add** after all suggested matches are resolved. A comparison pop-up can offer
**Add** once all suggestions for the relatives it displays are resolved [S98 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: publish --> Saving a WikiTree profile sends the person's details and citations to WikiTree and exposes them to viewers allowed by the profile settings. Those details and citations may identify living or possibly living people. Apply section 8 and answer the privacy gate in `SKILL.md` before saving.

**Add sourced profiles to WikiTree one at a time.** Use **Add** for an unmatched
person after reviewing suggestions [S98 @2026-12-11], or build the branch directly,
the other route Elder describes [S96 @2026-12-11]. Include a source citation with
every new profile on either route [S99 @2026-12-11].

**Keep the private preservation copy local.** Junkers suggests GEDBAS for long-term
storage [S86 @2026-12-11]. Treat a GEDBAS submission as publication in a public database
[S87 @2026-12-11]. Use it only when the user chose public sharing, and prepare a separate
copy for that audience under section 8.

**Privacy gate:** <!-- privacy-gate: export --> A local Ahnenblatt GEDBAS preview copies selected people, family links and notes, which may identify living or possibly living people, to a `.ged` on the user's own device. Answer the privacy gate in `SKILL.md` before exporting and keep the preview local.

**Prepare the Ahnenblatt 5 GEDBAS copy.** Choose **Datei → Speichern unter → GEDCOM
mit Optionen** [S107 @2026-12-12]. Use the data selection to leave out private personal
details and notes, as Junkers suggests [S106 @2026-12-12]. Save a separate local copy.
Inspect the whole file under section 8, including the notes and citations attached to
deceased people, before any submission.

**Select the webtrees subset for GEDBAS.** For a family branch, thematic group or people
associated with one locality, put the intended records in Clippings Cart Enhanced and
pass the cart selection to ExtendedImportExport [S66 @2026-12-11], [S69 @2026-12-11].
Check that the selected records carry the intended citations. The cart export drops
pointers to records outside the cart [S70 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: export --> A local webtrees preview copies the selected relatives' data, which may identify living or possibly living people, to a `.ged` on the user's own device. Answer the privacy gate in `SKILL.md` before exporting and keep the preview local.

**Prepare the webtrees GEDBAS copy.** Apply privacy settings that omit living or
possibly living people. Remove change data (`CHAN`), to-do data (`_TODO`) and empty
records. Omit unlinked people unless the approved subset deliberately includes them.
For `INDI`, the **Remove empty or unlinked records** filter drops only empty records,
so check separately for unlinked people [S66 @2026-12-11], [S68 @2026-12-11]. Save a
local preview with the intended scope, privacy settings and filters. Check who remains
in the file and inspect the whole copy under section 8 before uploading.

**Privacy gate:** <!-- privacy-gate: upload --> A GEDBAS submission sends the prepared GEDCOM, title and description to CompGen's GEDBAS. They could identify living or possibly living people. Answer the privacy gate in `SKILL.md` before creating or replacing an entry. Inspect who can search the records or download the file, and omit living or possibly living people from the submission.

**Update an existing GEDBAS entry in the browser.** In the account's file list,
open the approved entry by its file number and choose **Aktualisierung**. Select
the complete, reviewed publication copy and choose **GEDCOM-Datei hochladen**
[S115 @2026-12-12]. To apply additions, edits and removals incrementally, Zedlitz
advises updating the existing entry and avoiding a fresh upload under a new
number [S114 @2026-12-12].

When preparing a GEDBAS update, retain each person's cross-reference ID from the
previous submission if the exporter supports it. GEDBAS uses that ID to compare
successive person records [S116 @2026-12-12].

**Submit from Ahnenblatt 5 to GEDBAS.** When the user chooses the direct upload,
apply the reviewed exclusions in its data selection before submitting
[S107 @2026-12-12]. If you cannot verify what the direct upload will send, use the
inspected local file for the submission.

**Privacy gate:** <!-- privacy-gate: link --> Entering the account holder's GEDBAS API key in ExtendedImportExport gives the webtrees installation access to the account's file list and lets it submit files to GEDBAS. Clear the privacy gate in `SKILL.md` before entering the key and check who can manage the tree's settings.

**Connect the webtrees export to the user's GEDBAS account.** Enable GEDBAS upload in
ExtendedImportExport's settings and choose the GEDBAS upload **Action** in the export view.
Have the account holder enter their GEDBAS API key there. The module checks it against
GEDBAS and stores it in the selected tree's settings [S68 @2026-12-11], [S70 @2026-12-11].

**Upload from webtrees to GEDBAS.** Use the reviewed privacy settings and filters, and
the reviewed cart selection for a subset. Select a new entry or the exact existing one
the user approved for replacement. An upload to an existing entry replaces its GEDCOM
file [S66 @2026-12-11], [S68 @2026-12-11].

**Upload through the GEDBAS API.** Have the account holder retrieve their key from
`/user/apiKeys` on GEDBAS. Send a `multipart/form-data` `POST` to
`https://gedbas.genealogy.net/database/saveWithApiKey` with `apiKey`, the prepared
GEDCOM as `file`, `title` and `description` [S66 @2026-12-11], [S67 @2026-12-11].

**Update the same GEDBAS entry by its file number.** Save the number returned by the
upload if available. If you have no usable number, confirm it in the account's own
GEDBAS file list before retrying [S66 @2026-12-11], [S67 @2026-12-11], [S70 @2026-12-11].
Send the confirmed number as `id` in the same multipart request to update that entry.
Omitting `id` creates a new entry [S67 @2026-12-11].

**Verify Old Style dates in the destination.** After an authorized import, open the affected
events and compare their date fields with the original GEDCOM, including the calendar, precision
and any bounds. GEDCOM 5.5.1 interprets an unmarked date as Gregorian [S16]. If the importer
loses a Julian date and a Gregorian equivalent can preserve its meaning and uncertainty, use
that verified equivalent in a separate copy for the destination. Keep the source citation and
put the original reading, its calendar and the basis for the conversion in the event’s `NOTE`.
If a reliable conversion is unavailable, keep the original reading in the note and leave the
destination copy’s date field empty. Keep the original calendar-marked file and check the
resulting field and note in the destination.

**Cross-reference IDs in 5.5.1:** the first character may be a letter, an underscore or a digit, and lowercase letters are allowed, unlike in 7.0 [S15]; the standard's own example ID is `@1234@` [S16]. A leading digit is valid in both versions and is no reason to rewrite IDs. If an importer still rejects the file's IDs, rename them in a derivative copy: a pointer must match a cross-reference ID in the same file [S16], so change each ID and every pointer to it in one pass, and add each old and new ID to the packet's ID map.

**Blank lines and the last line:** every 7.0 line ends with a line terminator, and 7.0 dropped the permission earlier versions gave for blank lines before a line [S15]. The 5.5.1 standard says the trailer must be followed by the terminator, and that files with extra blank lines between records are not to be used when transmitting to other systems [S16]. Remove empty lines and make sure `0 TRLR` ends with a terminator.

**A sample export from the target program is a structure reference, not a template for the content.** `HEAD.SOUR` names the software that actually wrote the file [S15], [S16]; leave it naming that software even where the sample names the target program. Keep every place, source, note and continuation line that the sample lacks: cutting them to match loses research data silently.

### Import into Familio

**Use a fresh MyHeritage export when the transfer needs portraits.** Familio retrieves
portraits through links in the `.ged`. Older links can expire [S135 @2026-12-12],
[S136 @2026-12-12]. If portraits are missing after a delayed import, check for expired
links and use section 6 to recover missing media. Apply the re-import warning above before
retrying with a fresh file.

**Privacy gate:** <!-- privacy-gate: upload --> Selecting the `.ged` sends names, dates, family links, places, text and any included photo links to the user's chosen Familio account. Familio can retrieve portraits from those links. The data may concern living or possibly living people. Apply section 8 to the file, tree description and linked photos and answer the privacy gate in `SKILL.md` before choosing the file, even for an account-only import.

**Upload the cleared `.ged` to Familio.** On the GEDCOM service, open **Загрузить GEDCOM**,
enter the tree title in **Описание древа** and use **Загрузка** to select the file
[S135 @2026-12-12], [S95 @2026-12-12]. Check the upload history from **Загрузить GEDCOM**
before retrying a submission. If the geography page did not open, find the upload in that
list and use **заполнить** in the **География** column [S135 @2026-12-12], [S95 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: link --> A locality link associates the uploaded person's event and place with a Familio locality page. The association may concern someone who is living or possibly living and can be seen by people who can see the profile there. Answer the privacy gate in `SKILL.md` before saving links.

**Match event places to Familio localities.** In the geography table, use the paperclip
beside a place name and choose the matching settlement. The link can make the person
appear on that locality page according to profile visibility [S135 @2026-12-12],
[S95 @2026-12-12], [S138 @2026-12-12]. Compare names and jurisdictions and leave ambiguous
or unmatched places unlinked. Keep the original place text in the local file.

**Verify the starting person in Персоны.** Check the proposed person against the intended
profile in the uploaded list. If the choice is missing or wrong, select the intended person
from that list. This choice controls where the default **Древо** view starts
[S135 @2026-12-12], [S95 @2026-12-12].

Open **Настройки древа** after reviewing any unmatched **События**. Use the import options
to omit biographies, event comments or source data the user chooses to withhold. Keep the
original citations in the private copy [S135 @2026-12-12], [S95 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: publish --> Finishing the import can make profile details, linked events, text and portraits visible to other Familio users or the public through the chosen settings. The data may concern living or possibly living people. Confirm the audience cleared under section 8 and answer the privacy gate in `SKILL.md` before making profiles visible beyond the account holder.

**Set Familio profile visibility before finalizing the import.** In **Приватность персон**,
choose the setting that hides all profiles for an account-only import. Use a broader setting
only for an approved audience [S135 @2026-12-12], [S95 @2026-12-12]. Complete section 8's
permission and omission checks before file selection, even when the profiles will be hidden.

**Finish the Familio import.** Once the settings are ready, choose **Начать загрузку**.
Check that the tree appears in the account. Familio sends a completion email if the account
has an email address [S135 @2026-12-12], [S95 @2026-12-12]. If a person count appears,
compare it with the cleared file's `INDI` count. Check the people that arrived in **Мои люди**
and record any omissions [S95 @2026-12-12].

## Close with an export packet

Return:

- **File row:** path, version, character set, and whether it is a new export or a derivative of a supplied file kept unchanged.
- **Destination:** the user's choice, or local by default.
- **ID map:** the supplied file's cross-reference IDs against your person handles.
- **Coverage:** people parsed out of the total, and the unsupported fields kept.
- **Not carried over:** custom tags, attachments, media and details the version cannot express, each with the NOTE that carries its meaning, if any; and whether media travel in a GEDZIP or separately.
- **Placeholders:** any "Unknown" partner a destination showed or created for a one-parent family.
- **Disputes:** each conflicting version with its provenance, and the NOTE that names it in the file.
- **Checks:** version conformance, pointer resolution, agreement with the research notes, and any check in a destination program.
- **Sharing:** for each living or probably living person, their permission for the destination or their complete omission; or "local only".

The model writes and checks the file. The researcher decides identity and kinship.

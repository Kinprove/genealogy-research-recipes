---
id: "research-documentation"
title: "Research log and report"
summary: "Plan an investigation with the user, then keep a log and report of searches, results and analysis so it can resume, and draft a written request to an archive."
kind: "judgment"
scope: {"platforms": [], "tasks": ["research plans, research logs, research reports, NIL searches, coverage and linked next actions"]}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "RESEARCH-DOCUMENTATION-01", "text": "Use `NIL` for a completed search with no hits. Record inaccessible images, interrupted searches and unsearched collections with their actual status."}, {"id": "RESEARCH-DOCUMENTATION-02", "text": "When analysis produces another search, retain a separate pending-action field linked to the originating document number or correspondence entry."}, {"id": "RESEARCH-DOCUMENTATION-03", "text": "Call a claim documented only when its record or image has been read, and name the record."}, {"id": "RESEARCH-DOCUMENTATION-04", "text": "Answers to your questions are not approval."}]
handoff: ["evidence-proof-judgment", "manuscript-collection-recovery", "russian-empire-emigrant-origin-recovery", "source-citation", "unknown-parentage-wato"]
checked: "2026-11-03"
checked_basis: "fetched on 2026-11-03"
capabilities: {"browse": ["FamilySearch Catalog", "Ancestry Card Catalog", "Fold3", "FamilySearch Family Tree", "Ancestry trees"], "local_script": [], "extensions": ["Goldie May", "Writage (optional)", "Google Keep Chrome Extension (optional)", "OneNote Web Clipper (optional)", "OneTab (optional)"], "data_transfer": ["publish", "third-party-tool", "link", "upload", "export", "request"], "contact": ["contact"]}
router: {"section": "Research method", "group": "Evidence and proof", "order": 30}
---

# Research log and report

Use this reference to plan any investigation and preserve its searches and record links, for
example an [emigrant-origin packet](russian-empire-emigrant-origin-recovery.md).

## Contents

- Plan an investigation
- Reopen a stalled question
- Research log
- Turn locality coverage into the next searches
- Find a manuscript collection's holder
- Recover a dated page behind a dead citation
- Keep next actions linked to their origin
- Compare one family across named censuses
- Research report
- Find earlier projects for a person
- Sources

## Plan an investigation

"How to use" in `SKILL.md` says which requests need this order. Read the recipes that apply before
you grade the claims and write the plan, because they set what a record can prove.

1. **Collect what is already held.** Read the tree or its export, the notes, saved records, earlier
   logs, what your earlier searches found and the user's own message. Do not search an outside
   collection yet.
2. **Grade each claim the question rests on.** Call a claim documented only when its record or image
   has been read, and name the record. Call it inferred when it rests on reasoning, and give the
   reasoning. Everything else is reported: a family story, a tree, an index entry, an extract, or
   family papers nobody has shown you. List the claims that contradict each other.
3. **Ask about the gaps.** Ask only what the material cannot tell you: where a key link comes from,
   how the user explains a contradicting record, and what is off limits, such as paid copies or
   contact with relatives. Send at most five short questions at a time, with the graded claims and
   the first next actions, and wait for the answers. Skip this step when nothing is missing.
4. **Write the plan.** State the research question, the competing explanations, and the record that
   would support or rule out each one. List the next actions in order, starting with the checks that
   can remove a premise, and
   [name the recipe in each action that one covers](#keep-next-actions-linked-to-their-origin).
5. **Stop for approval.** Show the plan and wait for the user to approve it. Answers to your questions
   are not approval. Approval covers searching and reading for the research question, including
   actions you add later, so do not ask again before each one. Before you pay, contact anyone,
   publish or upload anything, change a tree or delete the user's own files, ask separately once the
   exact content is known; deletions the privacy gate requires follow the gate. Write into the plan
   what was approved and when.
6. **Work the plan and keep it current.** When a result adds a fact or removes a premise, update the
   claims and the actions, and check for a recipe for each new or changed action. If the research
   question itself changes, show the changed plan and wait for approval again.

If the user has told you to go ahead, or nobody can reply during the run, do not wait: write the open
questions and your assumptions into the plan and start with the searches that are useful whatever the
answers are. Neither this nor approval of the plan answers the privacy gate in `SKILL.md` or replaces
the separate questions in step 5. If nobody can reply, leave those actions pending.

## Reopen a stalled question

Frame the question around the person and the relationship, event or identity to resolve. If a
family story bundles claims, turn its prerequisite into a question with its own evidence. For
example, ask which woman married the subject, then whether the identified woman was a
particular man's daughter [B43]. Keep the parentage claim conditional while the spouse's identity
remains unresolved.

Before opening another collection for a stalled question, inventory the earlier claims the plan
depends on and their cited records. Recheck whether each record concerns the right person and
supports the claim.
Flag inherited assumptions, conflicts and sources held only as indexes or extracts. Put checks
that can remove a premise from the plan near the front, including reading a document already in
hand or retrieving the record behind an extract. Choose a short first round from the wider list.
When a result changes the premise, link the log entry to the affected tasks and record which
searches move up, wait or drop out. Taplin's and Dyer's planning examples illustrate this
sequence [B44], [B45].

Before queuing a fresh census search for a profile without the expected return, follow
Koch’s suggestion in the transcript search result [B64†] and check the attached sources on
other known household members’ profiles [B65]. Compare any recovered return with the target
and reuse its document number if it is already in the log.

### Save the tabs for a paused search

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Saving research tabs gives the OneTab extension page titles and URLs that may identify the subject and others. Check extension permissions and clear those fields for storage in the user's browser profile. Leave web sharing and Backup & Sync off [B249 @2026-12-12].

If the user already uses OneTab, clear the gate for every tab in the current research
window. Then click the OneTab toolbar icon to save that window's tabs. Restore the needed tabs
from the list when resuming, following Elder's practice [B245 @2026-12-12]
[B247 @2026-12-12]. Record the unfinished search and next action in the log before pausing.

### Dictate a working research note

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The microphone captures spoken case details about the research subject and others named. Check how the browser's speech-to-text service handles the audio. The resulting text goes to Google Docs and is visible to the document's audience [B119 @2026-12-11]. Clear the gate before enabling the microphone.

Following Dyer's suggestion from the available excerpt [B109 @2026-12-11], dictate the research
question, the search in progress and the next step as a working note. In Google Docs on a supported
desktop browser, open **Tools → Voice typing** and click the microphone after clearing the gate
[B111 @2026-12-11] [B119 @2026-12-11]. Click the microphone again when you finish. Keep the note
separate from any verbatim record transcription.

## Research log

Retain these columns in this order:

```text
Date | Repository | URL / Call # / Microfilm # | Research question / what searched for | Locality | Source citation | Results / Comments / Analysis | Document number
```

Assign each inspected record a local document number, such as `R1`. Record the collection,
place/date coverage, exact query or browsing range, and the result. Link the entry to its
[source citation](source-citation.md) and saved images when available.

Based on the available excerpt, when already authorized shared DNA match results suggest a family for an unidentified match, record the review date, the total number of shared matches examined and how many you can verify descend from the named ancestral couple. Treat the unidentified match’s descent as tentative while checking other possible lines. If you did extensive analysis, put its document number or private file locator in the same local note. This guidance is based on the available excerpt. [P1]

If a passage from a book or other source exceeds the local spreadsheet's text field, index
the item on its own row with its citation. Keep the full transcription in the person's local
genealogy notes or in a local document filed under their name, and enter the transcription's
location on the same row [B229].

Label each retained local copy of an official record with the person's name, the record type,
the source and the date you obtained the copy. Keep the label with the copy so it can be
identified apart from the log [B99] [B100].

Where retention terms permit, insert the record image in a local document, paste its research-log citation below it and save the document or a PDF outside sync. In a local image editor, you can instead add space below the image for the citation and save a separate image copy. Make sure the citation is legible in the saved copy. [P2]

When browsing annual runs of a newspaper such as *Posttidningar*, log one row per inspected
issue with its title, publication date, issue number if shown and copy locator [B51]. If a saved
issue link stops opening, keep the row and use the title and issue date to check the provider's
coverage and look for another digitization or a microfilm copy [B51], [B52].

Use `NIL` for a completed search with no hits. Record inaccessible images, interrupted searches
and unsearched collections with their actual status. Keep literal record wording and uncertain
readings separate from your interpretation.

Give each unsuccessful attempt its own row. For a database retry, record the exact spelling and
filters used on that attempt. For a book or microfilm, give the pages or dates actually checked.
When the target is missing, record whether other people with the same surname appeared [B84].
Retain similar spellings actually encountered as separate leads, following advice
from the available excerpt [B83].

Where the library permits photography, photograph the cover or title page that identifies a print
volume and the index pages you checked, even if you found no hits. Keep the photos locally with the
log entry and record the names you checked. Scope any NIL to the index pages consulted [B77].

When copying entries from a published court-record abstract, also capture the compiler's
front matter where copying is permitted, following Elder's advice [B248]. Keep the pages
that explain the abstract's scope, abbreviations or context with the entry images and
the title and index pages under the same document number.

For a faded immigration entry, transcribe what you can read and mark the illegible spans.
Keep the document number and the exact location in the image with the partial reading [B42].

**Privacy gate:** <!-- privacy-gate: publish --> Posting an immigration-record excerpt or question
can expose details about the traveler and other people named in the record to the genealogy forum
or social media group and its audience. Answer the privacy gate in `SKILL.md` first.

If you still need a second reading, post only the cropped, redacted excerpt and the question
needed to read it to a genealogy forum or social media group after clearing the gate. Log each
suggestion with its contributor and check it against the image before adopting it [B42].

A web search-engine query, including a `site:` query, does not search a site's internal database.
Run the site's own search across the name variants (such as Cyrillic е/ё spellings and -ев/-ов
surname endings), and log that venue and query as what was searched; an empty search-engine result
is not a NIL for the site's database.

Date each NIL and record the collection title, years, localities and version or update date shown. When the provider announces an update, check which counties, years or images were added. If the update affects the earlier search, repeat the saved query as a new dated row and keep its predecessor [B1](https://www.youtube.com/watch?v=0_GHyojrnu8).

Copy the provider's update label at the precision given and leave any exact release day open
when the label gives only a season. For a Diplomatarium Fennicum search tied to the content
update reported in Kyläkoski's post [B255† @2026-12-12], enter the official Log's label
`Syksy 2023` alongside the search date [B256 @2026-12-12].

When revisiting an old online NIL, take the last search date from the log, following
Modzelewski's suggestion from the available excerpt [B179]. If the provider lists collection
updates, check for additions since that date even if you saw no announcement [B180]. If another
provider covers relevant years or places the earlier search missed, search there and log the
result as a new dated row.

When a database displays only a fixed maximum number of hits, a list that reaches that cap may be
incomplete, so a target missing from it is untested, not a NIL. Narrow the query, for example to
one record category and one year range at a time, until each slice returns fewer hits than the cap.
Log each slice as its own row with the category and range used. A
[J-Roots database-search tip](https://forum.j-roots.info/viewtopic.php?f=20&t=5084) motivates this
for one site's 100-record display. Check each tool's actual cap. A completed set of slices still
covers only that database.

If a search went unlogged, use the browser history for the relevant dates to reopen the pages that were visited [B3](https://www.youtube.com/watch?v=BSOrsobztYY). Reconstruct the citation and log entry from the record, and label the entry as reconstructed. A visited URL cannot tell you which names you tried or which results you dismissed. Leave an undocumented search open.

After a gap in the log, recover missing request and reply entries from the user's saved
messages, following the community author's suggestion from the available excerpt [B183].
Use the send and receipt dates and the actions or results the messages document [B184]
[B185]. Mark the rows as reconstructed and leave undocumented searches open.

If source wording and researcher comments share one field, label the portions `Source` and
`Analysis`. Keep the labels when copying an extract to another note or printing a log. If you
also use colour, keep its legend with the log so the distinction survives a handoff [B46].

When building a timeline, keep the date as written, its source locator and stated precision
separate from any derived sort key. If software supplies a synthetic first day to order a
month-only date, label that value as an ordering convention and do not export it as the event
date. Preserve qualifiers and ranges in the displayed value. Overlapping uncertain intervals
leave event order unresolved even when the software presents one row before another.
The [timeline-sorting example](https://www.youtube.com/watch?v=8Smljk9Aink) reports a partial
date beside a generated first-of-month value. It motivates this distinction without
establishing a current formula or interface contract.

When a civil-status certificate or a family Bible gives both the physical event place
and a place based on residence, record them in separate timeline fields with the wording
and locator for each [B193]. Leave the physical event place open if the source gives only
a residence-based place.

To derive a subject timeline from a spreadsheet log, add a sortable `Record year` field
alongside the search date. Select dated findings tied to the subject and sort them by
record year. Keep NIL searches, unresolved same-surname leads and associates whose ties
remain unproven in the full log. For a NIL census search, enter the census year in a
separate `Target year` field so the search comes up in a coverage review for that year.
Leave its `Record year` blank [B142] [B143].

To test a proposed parent-child link, align the ancestor's and the candidate parent's
timelines by year in a local spreadsheet. Follow Elder's case comparison from the available excerpt
[B147] [B148]. Give each person their own event, locality and source
locator columns. Flag overlaps in date and place. If an age-and-sex tally in the
candidate parent's census could fit the ancestor, mark it on the candidate parent's
side as a possible placement and leave the ancestor's presence unresolved [B149].

Before planning a search for a proposed parent-child link, distill the existing Airtable
timeline into a short local table for each person. Use three columns, with date and event
together, then locality and citation. Carry across the observations that bear on the link
and keep each person's cited starting evidence available when proposing a relationship [B232].

If the proposed father's timeline has a gap around the child's reported birth year, use
the reported birthplace and year to search historical records for the father's residence
[B194] [B196]. Keep the birth details provisional and use any residence found to assess
whether the proposed link fits the time and place.

Give each distinct dated statement its own event row when one source supplies several. Repeat
the document number and pinpoint locator, and record what each date refers to. A newspaper can
give a notice date, its publication date and a scheduled hearing date. Label the hearing as
scheduled until a record establishes what happened [B47]. When refreshing a timeline, compare the
document number, locator and dated statement with existing rows before adding them again.

For a passenger list, put a short abstract of the details that bear on the question in
the timeline row, following the presenters’ advice from the available excerpt [B121] [B122].
Label it as an abstract. Keep any long transcription separately on the user's device with
the same document number and image locator.

Use a timeline generated from an existing tree as a starting list of leads, following
the presenters’ advice from the available excerpt [B121] [B122]. Identify whose event each
entry describes. Check the underlying record before treating the entry as a sourced event
in the working timeline.

For an existing historical profile on the FamilySearch website, open **Time Line** and use
**Show** to review the available historical events [B123 @2026-12-11]. In Ancestry, read the
profile's **Facts** timeline and check its **Family Events** filter [B124 @2026-12-11]. In
Ancestral Quest, use **Research Timeline** for personal and historical events [B125 @2026-12-11].

### Use Ancestry profile notes and comments

Before deciding whether to attach a record to a tree, transcribe it locally and compare it with the evidence you already have. Check for errors in the record and for details that might identify a different person of the same name. [P3]

Ancestry’s browser help routes profile notes and comments through **Tools → View notes** or **View comments**, then the **Notes** and **Comments** tabs in the side panel. Check the current editor for those controls in the authorized tree. [P4 @2026-12-22]

The separate handout describes Notes as visible to the owner and invited editors and Comments as following tree privacy settings, including public availability on deceased profiles of public trees. Verify the actual audience in the intended account before entering either kind of text. [P5 @2026-12-22]

Ancestry’s browser help says that notes and edits save automatically. Verify the actual editor and complete the checkpoint before entering any text. [P4 @2026-12-22]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the exact Ancestry tree, profile, tree owner, invited editors and effective Notes audience. Before typing, clear the complete text for Ancestry and that audience, including all identifying details in the next steps, transcriptions and commentary. Verify copying rights, obtain any required living-person permission in addition to clearance, and get the user’s explicit authorization for the exact tree change. Apply the DNA transfer rules to any DNA or match data, including de-identifying living people and obtaining consent. Keep the notes local if the destination, access or permissions cannot be verified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

In **Notes**, enter the cleared next steps at the top and the cleared transcriptions and commentary below. On return, start with the next steps. [P3 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: publish --> Verify the exact Ancestry tree and profile, the profile’s living or deceased status, and the actual Comments audience, including public visibility. Before typing or submitting, clear the complete comment and its association with the profile for Ancestry and that audience, including every identifying detail. Obtain any required living-person permission in addition to clearance and get the user’s explicit authorization for the exact tree change. Apply the DNA transfer rules to any DNA or match data, including de-identifying living people and obtaining consent. Keep the comment local if the destination, access or permissions cannot be verified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

After verifying the actual comment audience and clearing the checkpoint, select **Comments**, enter the cleared comment and choose **Comment** in the browser. [P4 @2026-12-22]

Place dated historical events beside the subject's life events as context, following the
presenters’ advice from the available excerpt [B121] [B122]. If age and residence make U.S.
Civil War service plausible, queue a military-record search [B126]. If a death coincides with
a local wave of the 1918 influenza pandemic, check the death record for the stated cause
[B127] [B128]. Treat overlaps as search leads and require person-specific evidence before
attributing service or a cause of death.

For a set of multi-person records, assign each source item a document number and repeat it on one row per person mentioned. Record the person’s role and keep unresolved identities distinct. Filter by name to find occurrences across documents, then filter by document number to recover everyone named together [B5](https://dna-explained.com/2022/10/16/tracking-john-dobkins-or-dobbins-to-maryland-52-ancestors-378/). Multiple rows from one record add no independent evidence of kinship.

To compare associates across record types, give each identified person or unresolved candidate a row and each dated source item a column. Order the columns by the recorded action or observation and retain their document numbers [B6](https://familylocket.com/rlp-257-alford-johnson-project-interview-with-michelle-mickelson-part-1/). Mark observed occurrences and use recurrent combinations to choose a distinguishing record. A blank cell leaves the occurrence unknown, and copies of a single record remain dependent. Keep the source log and occurrence rows behind the chart.

For repeated captures across intermarried families, draw a local chart with one column per
family and show marriages between columns. Give each capture episode its own colour and date
label. Apply it only to people with evidence of capture in that episode, and mark a documented
later execution separately [B234]. If a record dates a person's detention but leaves their
capture episode unclear, record the detention on its own date and leave the episode unresolved
[B235].

When surveying county court minute abstracts for the target surname, keep a separate local
research-log row for each person found, including those with no documented tie to the target
[B137] [B138]. Identify which records show an association with the target. Leave the association
unresolved when the surname is the only link.

When reading a county history, look for passages about local conditions during the period
under study as well as mentions of the subject [B143] [B146]. Give each distinct finding its
own research-log row with the specific page. Label passages about local conditions as
context. Require evidence about the subject before saying they experienced those conditions [B143].

Log online articles you read for historical background while their use in the report is still
uncertain. Note what each explains and retain its locator so you can cite the specific passage
if the report uses it [B143].

Log the names actually searched in each resource, with the date and method. If you encountered another surname while extracting records, record the occurrence and queue a separate search before describing that surname as covered [B7](https://dna-explained.com/2024/06/14/genealogy-proof-series-extracting-and-recording-data-so-that-you-can-find-it/).

When you run separate queries for given-name or surname variants, record each potential
relative on the row for the query that returned them. Keep the name as displayed in the
result alongside the spelling you entered [B75], [B76].

When records give different names for a person or candidate, log each full name as written with
the record date and citation. Compare the forms in date order. In the next search, start with
forms recorded near the target date, including any middle name or nickname used in the given-name
field [B41]. Keep the recorded forms alongside the working name and check identity against other
details in the records.

For a surname study in parish metrical books, keep separate lists of brides born with the surname and brides who took it at marriage, alongside the family groups [B8](https://rodgersforum.borda.ru/?1-0-0-00000238-000-0-0-1721744472=). When a widow is recorded under a previous husband’s name, follow that marriage back one entry at a time. Look for her birth surname in the first marriage you can establish. Check the spouses, places and chronology against each original, retain age discrepancies and mark any marriage you could not locate.

Retain the sequence of names as written in a deed, will or other list, even when you later create a sorted working table. Record each explicit age or ordinal separately. A will may group sons and daughters or name an executor later; list position alone does not establish birth order. Keep an inferred family order in a separate, sourced analysis [N1](https://genealogytipoftheday.com/index.php/2024/08/29/a-message-to-the-order/), [N2](https://vitabrevis.americanancestors.org/2016/07/birth-order-vs-will-order/).

Log a genealogy.net Metasuche as a bounded metasearch, including the selected databases and any displayed failures. Its current help describes a ten-second wait for replies, not exhaustive completion of every underlying database. If a specific collection matters, search it directly and record that outcome separately; neither a timeout nor a temporarily disabled database is a negative search of its records [N3 @2026-11-16](https://www.pricegen.com/research-around-the-world/), [N4 @2026-11-16](https://meta.genealogy.net/).

**Privacy gate:** <!-- privacy-gate: export --> The Family Tree Builder source list copies source details, which may name research subjects, informants and other people, from the project to the user's own device. Answer the privacy gate in `SKILL.md` before exporting and keep the file outside sync.

For a local source inventory in Family Tree Builder 8, open **View → Sources** and choose
**Save to File** if offered. Save the Excel source list on the user's device [B96 @2026-12-11].
Keep the record-level citations and search outcomes in the research log.

### Save research links from a live Zoom chat

**Privacy gate:** <!-- privacy-gate: export --> Saving the Zoom chat copies attendees' names and visible messages, including direct messages and details about people mentioned, from Zoom to the user's device [B224 @2026-12-12]. Clear the visible transcript before saving and verify that the recording folder is outside sync.

According to the available transcript excerpt, ArkivDigital's presenters suggest saving
the live chat to retain research links [B223†].

After clearing the gate, use **Chat → … → Save Chat** while the meeting is open in the Zoom
desktop app, if the meeting permits saving. Look in the configured local recording folder.
Under the default setting, open the dated meeting folder under **Documents → Zoom**
[B224 @2026-12-12].

### Track courthouse searches and images

At a courthouse with separate index books, copy each hit's series, volume and page into a
printed log or notebook. Check off the index search when finished and leave each referenced
record pending until you inspect it. Carry the locators and field notes into the digital log
after the visit. For each record inspected, add an abstract and separate comments on the
source, the information it gives and what that information supports [B167].

When deed indexes change geographic arrangement across periods, log the date span and
geographic divisions shown for each volume you inspect. Where photography is allowed,
photograph the volume labels and the pages that show those divisions. Keep the photos
with the local log and scope each search result to the period and divisions checked [B189].

When filing courthouse images by ancestor after the visit, use the record date, record type,
name and locality in that order in the filename [B167]. Keep the full locator in the digital
log with the document number so the image can be traced back to the volume and page.

**Privacy gate:** <!-- privacy-gate: upload --> Uploading sends the image and identifying filename about the ancestor and anyone else named or shown to Google Drive and the destination folder's audience. Check the folder's access, including inherited permissions [B91 @2026-12-12]. Answer the privacy gate in `SKILL.md` before uploading and retain the original on the user's device.

If the user files working copies in Google Drive, use the ancestor's approved folder
[B167 @2026-12-12]. After clearing the gate, upload the courthouse image under its cleared
filename using **New → File upload** in that folder on the Drive website [B168 @2026-12-12].
While the gate is pending, keep the image outside synced folders.

### Compile scattered court orders

For a dispute spread across several court orders, give each order its own research-log row and
keep the checked transcription with its document number. Bring the orders into one local
working document in order of their stated dates. Give each order its own heading, date,
document number, full transcription and citation with the specific book and page or image
locator and original image URL when available. For a month-only date, keep the stated date
and use a separate `YYYY-MM` sort key. Leave uncertain sequences open [B227] [B228].

### Audit records attached to an online tree

Before filling gaps in an ancestor's timeline, compare the documents attached to the ancestor's
Ancestry and FamilySearch profiles with the copies already in the ancestor's local folder [B169].
Open the attached records themselves and reuse their document numbers if already logged.

**Privacy gate:** <!-- privacy-gate: export --> Downloading the record images copies information about the ancestor and anyone else named or shown from the record site to the user's device. Clear the gate for those images and use a local folder outside sync.

After clearing the gate, download missing record images where permitted. On Ancestry, open
the record image and use the tools menu's **Download** command [B170 @2026-12-12]. On the
FamilySearch website, use the image viewer's **Download** icon if available [B171 @2026-12-12].
Keep the locator and note the access limit if you cannot save a copy.

Use the courthouse filename order above for the local copies. Sort the ancestor's folder by
filename and compare apparent gaps with the attached records and the research log. Record a
missing copy separately from a record still to find [B169].

In a local RootsMagic 11 project, attach the saved record copy as Media on its citation,
following Dickens's local filing practice [B202 @2026-12-12] [B204 @2026-12-12]. Reopen the
copy from the citation. Keep the file with the local project backup since the database
stores a reference to its location [B203 @2026-12-12].

### File one census image for several ancestors

**Privacy gate:** <!-- privacy-gate: upload --> Uploading the census copy sends the image and filename about the household and anyone else named on the page to Google Drive and the destination folder's audience. Check folder access and clear the gate before uploading. Keep the local copy outside sync.

After clearing the upload gate, place one working copy of the census image in an approved
Drive folder with **New → File upload** [B168 @2026-12-12]. Reuse an existing approved copy.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Logging the census copy sends the record citation, document number and Drive filename about the household and anyone else named in those fields to Airtable and the base's audience. Clear those fields before entering them.

After clearing the log gate, enter the census copy's document number, citation and Drive
filename on its source row in Airtable Research Log, following Dyer's filing practice [B245].

**Privacy gate:** <!-- privacy-gate: link --> Google Drive shows each shortcut's title to the destination ancestor folder's audience [B246 @2026-12-12]. Clear the title and the association between that ancestor and the census household for each folder's audience before creating a shortcut.

After clearing the shortcuts, right-click the working copy in Drive and choose
**Organize → Add shortcut**. Put a shortcut in each approved ancestor folder so all
folders point to the same copy [B245 @2026-12-12] [B246 @2026-12-12]. If Drive prompts
to grant access to the target, leave the grant pending until it has its own clearance
[B246 @2026-12-12].

### Keep a chronology for each spouse

Keep each spouse's dated research notes on the user's device outside sync. Include their
individual records from before and after the marriage. Follow Knox's advice
from the available excerpt [B172] and her handout [B173] to put a shared census passage and its
citation in both chronologies. Keep the same document number and distinguish a documented
presence from a possible placement.

In desktop Word, place the cursor beside the passage and use **References → Insert Footnote**
to enter the citation [B89 @2026-12-12]. Copy the passage with its footnote reference mark into
the other spouse's local notes [B173 @2026-12-12]. Choose **Keep Source Formatting** in the
paste options [B174 @2026-12-12]. Check that the pasted reference opens a footnote with the full
citation. If the note is missing, insert it beside the pasted passage [B89 @2026-12-12].

### Keep a comparison sheet for same-named people

In a local comparison sheet, carry over the research log's document number and record type for
each source row [B101]. Give the event locality as known at the time and its verified present-day
name separate columns [B101] [B102]. Keep the historical name visible when sorting by the
present-day one.

When analysis, confidence or a question applies to one descriptor, put it in a comment on that
cell. Keep the recorded value in the cell and put any resulting search in the pending-action
field [B101].

At each major decision to group or separate records, save a dated copy of the comparison sheet
on the user's device with the document numbers, group labels and rationale. Keep that version
available for review when later evidence changes the assignments [B101].

### Stage a namesake investigation in Airtable

When a newspaper search for the subject of an existing Airtable project turns up several
same-named people, use a separate base for the identity investigation, as Dyer proposes in
the episode transcript [B230].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Entering case details sends the project title, names, citations and extracts about the candidates and anyone else named to Airtable and the new base's audience. Check base access and inherited workspace access [B231 @2026-12-12]. Answer the privacy gate in `SKILL.md` before entering case details.

On the Airtable home page, choose **+ Create**, select the approved workspace and choose
**Build an app on your own** if offered [B133 @2026-12-12].

After clearing the gate, enter the candidate articles and records in the separate Airtable
log as rows with their source locators and cleared extracts. Keep unassigned items there
until the evidence identifies which person each item concerns [B230].

### Bring a pension-file event list into a spreadsheet

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The event list and any excerpts sent with it disclose names, dates, places, events and reference details about the pension claimant and anyone else named to ChatGPT and the permitted chat or workspace audience. Clear those inputs before sending them. Keep the transcription available for checking within its approved scope.

After clearing the gate, ask ChatGPT to format the extracted pension-file events as CSV with
`Date`, `Place`, `Person`, `Event or Activity` and `Reference` columns [B139 @2026-12-11]
[B140 @2026-12-11]. Use day/month/year for complete dates and keep partial dates as recorded.
Put a page or other pinpoint from the transcription in each `Reference` cell. Supply missing
references from the transcription yourself and check each event against its cited passage.

**Privacy gate:** <!-- privacy-gate: export --> Saving the CSV from ChatGPT copies the claimant's and other named people's event details and references from the chat to the user's device. Clear the gate for those fields and use a local folder outside sync.

After clearing the export gate, save the generated CSV to the user's device [B140 @2026-12-11].
In desktop Excel with Power Query, import it through **Data → From Text/CSV** [B72 @2026-12-11].
Turn off automatic type detection so dates and reference strings stay as text. Check the column
alignment and date readings in the preview before loading [B141 @2026-12-11].

### Keep a research log in Google Sheets

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The project title and any entries about the subject and others named go to Google Drive and Sheets. Before naming or moving the project copy or adding entries, clear the gate for those details and the destination folder's audience, including inherited access [B91 @2026-12-11].

Keep one blank master log in Drive, following Dyer's advice from the available excerpt
[B109 @2026-12-11]. In Drive on Chrome, right-click the template and select **Make a copy**
[B111 @2026-12-11] [B112 @2026-12-11]. After clearing the gate, name the copy for the project,
move it to the relevant person's folder and log the case in that copy.

To audit census coverage, add a record-type column if needed and sort the full log range by that
column so citations and results move with each entry [B110 @2026-12-11]. In Google Sheets,
include the headers in the selection and use **Data → Sort range → Advanced range sorting options**
with **Data has header row** selected [B113 @2026-12-11]. Check the census group for missing years.
Check each such year against the logged search scope before queuing another search.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Putting the transcription into a Google Doc sends the record text, its locator and any details about people named to Google and the document's audience. Check the document and its parent folder's access before clearing the gate [B91 @2026-12-11].

After clearing the gate, keep a long transcription in a separate Google Doc with the record's
document number and locator [B110] [B111].

**Privacy gate:** <!-- privacy-gate: link --> The link and its label reveal which record goes with the log entry to Google and the spreadsheet's audience. Check the audiences of both files and clear the association before adding it. Leave document access at its approved scope [B91 @2026-12-11].

On the matching log row, use the cleared document title as the link label. Select **Insert → Link**,
enter the transcription's URL and choose **Apply** [B110 @2026-12-11] [B114 @2026-12-11]. Keep the
original record locator in the log even if the linked transcription contains it.

### Transcribe a record with Google Keep

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Capturing a record page sends its URL and saved page details to Google Keep through the Chrome extension [B115 @2026-12-11] [B118 @2026-12-11]. The note can expose transcription text and details about people named in the record to Google and anyone with access to the note. Inspect the extension's permissions and clear the gate before capture or entry.

For a transcription that spans images, follow Dyer's advice from the available excerpt
[B109 @2026-12-11] and resume in the same note. With the user's authorized Keep extension in
Chrome, click the Keep icon on the cleared record page. Check for the note in Keep on the web
before entering text [B110 @2026-12-11] [B115 @2026-12-11]. If it is missing, create a note there
with the cleared page URL [B120 @2026-12-11]. Zoom the original image as needed and type into
the note. Mark the document number and where each image's transcription begins.

During report drafting, open **Show side panel → Keep** from the Google Sheets log if the panel
is hidden, or select **Keep** if it is already open. Match the transcription note to the log row
by document number. Use the row's citation when quoting the record [B110 @2026-12-11]
[B116 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Copying the note sends its full text and locators, including details about the subject and others named, from Keep to Google Docs and the resulting document's audience [B117 @2026-12-11]. Confirm that the entire note is cleared for that destination.

To retain the cleared transcription as its own file, open the note in Keep on the web and choose
**More → Copy to Google Docs** [B111 @2026-12-11] [B117 @2026-12-11]. Check the new document for
the document number and image locators before using it.

### Review OneNote web clippings on a phone

For research that moves between a desktop PC and a phone, use OneNote for web clippings,
following Cooke's suggestion from the available excerpt [B198] and episode notes [B199].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Clipping sends selected web content and any added notes about the research subject and others named or shown through OneNote Web Clipper to Microsoft OneNote in OneDrive and the selected notebook's audience [B200 @2026-12-12]. Check the extension's permissions and the notebook's access. Answer the privacy gate in `SKILL.md` before opening the clipper on a research page.

After clearing the gate, open OneNote Web Clipper on the approved page in the desktop browser.
Use **Region** if offered to select only the cleared material. In **Location**, choose the cleared
OneDrive notebook and section. Check the preview and select **Clip** only if it stays within the
cleared scope [B200 @2026-12-12]. Keep the original page locator in the research log.

On the phone, sign in to OneNote with the same OneDrive account and open that notebook and section
[B201 @2026-12-12]. Confirm that the clipping opens before relying on it away from the desktop.
If the clipping is missing, check the selected notebook, account and sync before clipping again
[B201 @2026-12-12].

### Keep a Goldie May research log

Use the user’s already authorized Goldie May extension. If a control differs in their copy,
check what it does before entering or capturing case data.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Project titles, identifying details, record extracts and analysis about research subjects and anyone named in the records go to the Goldie May account. Citation notes can disclose collection and page details and the names of people in the record to the same account and its audience. Answer the privacy gate in `SKILL.md` before entering them.

Create a project from **Projects** using **+New Project** if offered. Use the research question
as the title and enter only the cleared details needed to identify the subject and bound the
objective in the project notes [B66 @2026-12-11] [B74 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: link --> Adding a FamilySearch person gives Goldie May the person’s profile association with this project. Clear the gate for that link before adding it.

If the project needs the FamilySearch person linked, verify the profile ID. Use the project’s
add-person link with that profile open. If the **People** section instead offers ID entry,
paste the verified ID there. Confirm that the project shows the intended person
[B66 @2026-12-11] [B69 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Page logging sends titles, URLs and any captured page details about research subjects and others shown to the Goldie May account [B66 @2026-12-11] [B68 @2026-12-11]. Answer the gate in `SKILL.md` for the pages to be captured. For automatic logging, clear the whole browsing scope and inspect the extension’s permissions first. Apply the [DNA transfer rules](ai-for-dna-research.md#verification--privacy-discipline) if DNA information is involved.

Select **Log Page** on a cleared record or search-results page to save it individually. Check
the date, page title and URL in the project entry [B66 @2026-12-11] [B74 @2026-12-11].

Enable **Automatic Logging** before a cleared research session and turn it off before browsing
outside that scope [B66 @2026-12-11] [B68 @2026-12-11]. To resume, reopen the relevant page from
its saved URL [B66 @2026-12-11]. Record the query and outcome separately from the page visit.

Mark a completed no-hit search with the negative result control, shown as a thumbs-down in the
walkthrough. In the entry’s abstract, give the search scope. For a book’s OCR search, record the
surname queried, the OCR outcome, whether there was a separate index and the page count. Keep any
uninspected pages open [B66 @2026-12-11] [B67 @2026-12-11].

Put the record’s wording or extracted details in the abstract. Use the entry’s comment control
to record your interpretation, so a later reader can distinguish it from the extract
[B66 @2026-12-11] [B67 @2026-12-11].

After automatic logging, open the entry for the record you inspected and check its citation.
Goldie May Pro creates citations for supported FamilySearch and Ancestry record pages
[B71 @2026-12-12] [B177 @2026-12-12]. Check the generated citation’s collection and page or
image locator against the record before using it.

If the entry has no usable citation, follow Dyer's advice and draft one from the record
[B175 @2026-12-12] [B176 @2026-12-12]. After clearing the project data gate, add the citation
to that entry's comments and label it `Citation` [B177 @2026-12-12] [B178 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: upload --> A screenshot sends the selected image, including any visible details about the subject and others on the page, to the Goldie May log. Clear the gate for the crop before capturing it.

Capture a cleared page excerpt using Goldie May’s screenshot command in the page’s context menu
and draw the selection around the approved area. Check the crop under the matching page title and
URL. Use that entry’s screenshot carousel to compare multiple captures. Keep the underlying record
locator with the entry [B66 @2026-12-11] [B69 @2026-12-11] [B70 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: export --> A CSV copies the logged page details and any exported notes about subjects and others from the Goldie May account to the user’s own device. Answer the gate in `SKILL.md` and use a local folder outside sync.

Export the project’s Research Log as CSV for spreadsheet work [B66 @2026-12-11] [B71 @2026-12-11].
Open the local copy in desktop Excel if needed [B72 @2026-12-11]. The CSV omits screenshots.
Keep the captures and their locators available separately [B71 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: upload --> Importing the CSV sends the included log details about research subjects and anyone else named to Airtable and the selected base’s audience. Confirm the destination and who can see it, then clear the gate for the exact rows and fields before upload.

If the user needs the log in Airtable, import a copy containing only the cleared rows and fields.
Check the selected base, table and column mappings before finishing the import
[B66 @2026-12-11] [B73 @2026-12-11].

### Audit a Goldie May family timeline

Use the user’s already authorized Goldie May extension and tree connection. Limit the audit to cleared historical profiles. If the family view is unavailable or you cannot clear its data scope, compare the events by person in a local timeline.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Using the family view can give Goldie May access to tree data for the selected person and relatives, including names, dates, places and relationships [B68 @2026-12-20]. Clear the gate in `SKILL.md` for the profiles and data that the view can expose before opening it. Keep automatic logging off unless separately cleared for the same scope.

If the Goldie May Subway Map offers a family view, use it to compare the parent and child lines that the current view offers [B259 @2026-12-20] [B260 @2026-12-20].

Before checking for outliers, set aside chart points that place a parent at the birth solely because the tree links the child to that parent. Miller described hiding those childbirth events in a 2022 Goldie May demonstration with a FamilySearch tree [B264]. If the chart leaves the points’ sources unclear, use a local timeline of independently sourced events. Keep gaps in the parent’s whereabouts unknown, following the [timeline dependency check](evidence-proof-judgment.md#using-working-hypotheses-without-inheriting-their-assumptions).

Compare the child’s plotted birth with independent records of the parent’s dated events and the siblings’ births. Queue the original birth or baptism entries for any outliers, and look for records naming the parents before changing a relationship. Tanner’s March 2022 example identified two outlying child lines. His text gives one child’s year as 1855 and later groups both under 1755. Check each event’s entered date and original source before carrying either year into the working timeline [B260].

For a gap on a spouse’s line, open **Details → Vitals** on their FamilySearch profile and check the **Birth** entry for a date and place. Follow sources tagged to birth where present. Record whether the entry is missing, a field is incomplete, or the chart omits a detail present in the profile [B262 @2026-12-20] [B265 @2026-12-20].

When a chart’s place looks wrong for the event date, compare three values in the working log. Copy the original event record’s locality as written, the place entered in FamilySearch, and the selected place standard if shown. Keep the entered value when the standard differs. Check **Details → Latest Changes → Show All** for a dated edit to that event’s place and record any earlier value you can verify [B261 @2026-12-20] [B263 @2026-12-20].

In Miller’s published demonstration, the FamilySearch event point showed the entered place and the chart’s place axis used the standardized place [B264]. If the chart labels differ, start with the record and profile comparison above. Use [the place-name workflow](historical-place-name-resolution.md#3-date-the-name-before-matching-it) to check the name and jurisdiction at the event date.

### Keep a workbook research log in Goodnotes

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Goodnotes sync and backups can send the workbook and handwritten names, relationships and research notes about testers, matches and relatives to Goodnotes Cloud, iCloud or the configured backup provider and its account or folder audience [B163 @2026-12-12] [B164 @2026-12-12] [B165 @2026-12-12] [B166 @2026-12-12]. Check sync, Auto Backup and device backup. Clear any transfer under the privacy gate in `SKILL.md` and the [DNA transfer rules](ai-for-dna-research.md#verification--privacy-discipline) before entering case details. If the destination cannot be cleared, use a local log outside sync and backup.

On iPad, import the blank workbook PDF through **New → Import** in the Goodnotes Library
[B159 @2026-12-12]. For each DNA question, copy the blank Research Log pages. In the workbook,
open **Add Page**, choose where the copy should go, and select **Paste Page(s)** [B158 @2026-12-12]
[B160 @2026-12-12]. Fill in the copied Research Log after checking storage and clearing any
transfer. Insert blank pages beside that copy when it needs more space [B158 @2026-12-12].

For handwritten notes already in Goodnotes on iPad, use the magnifying glass in the workbook
to search for the person or relationship, or use **Search** in the Library to look across logs
[B158 @2026-12-12] [B161 @2026-12-12]. If handwriting search returns nothing, check that
handwriting indexing is enabled and complete, then review the relevant pages before treating the
note as missing [B162 @2026-12-12].

### Maintain a linked Airtable research log

Use this workflow for an existing Research Like a Pro with DNA 4.0 (2024) base.
Check the named fields and field types in the user's copy before editing.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Entering case data sends citations, URLs, historical birth or residence details, and notes about subjects and anyone named in the records to Airtable and the base's audience. Entering DNA match details sends both testers' identifiers, testing service and reported shared cM to Airtable and the base's audience. Answer the privacy gate in `SKILL.md` before entering case data. Clear any deed text for the same destination and audience, including details about parties, witnesses and others named in the deed. For DNA information, also apply the [DNA transfer rules](ai-for-dna-research.md#verification--privacy-discipline).

**Privacy gate:** <!-- privacy-gate: link --> Source and People links expose associations among research subjects, other named people, events and records to Airtable and the base's audience. Linking DNA match rows to People records exposes who matched whom and connects both testers to their results across services for that same audience. Clear the gate for those associations before linking.

Enter each source, citation and URL once in Research Log. In Timeline, give each stated
or inferred detail its own row and label inferences. Use the Timeline `Source` field to
link each row to its Research Log entry. Verify the citation and URL lookups against
that entry and make citation corrections in Research Log [B58 @2026-12-11] [B59 @2026-12-11] [B60 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Pasting a pension-file excerpt and its locator sends text about the claimant and anyone else named to Airtable and the base's audience. Clear the excerpt and locator for that audience before pasting.

For a pension file cited as a whole in Research Log, select that source for each relevant
Timeline row after clearing the link [B139 @2026-12-11] [B59 @2026-12-11]. Copy only the cleared
passage for the event into `Event Details` and put its page or image locator in `Notes`
[B139 @2026-12-11]. When citing the event in the report, add that pinpoint to the shared file
citation [B139 @2026-12-11].

If the source has no Research Log entry and the Timeline `Source` picker offers **Add a new record**,
enter the source details and citation in the expanded record. Close it and check the
link on the Timeline row. If the picker only offers existing records, enter the source
in Research Log first [B58 @2026-12-11] [B59 @2026-12-11].

After clearing the gate for the full deed transcription, put it in a dedicated **Long text**
field on the deed's Research Log row [B103 @2026-12-11] [B104 @2026-12-11]. Use the cell's
expand button in grid view to read it [B105 @2026-12-11]. If the transcription exceeds
Airtable's 100,000-character limit per field per record, keep the full text with the local
source copy and enter only a cleared, labeled extract in the field [B104 @2026-12-11].

Link all sources for the same event account to one Timeline row if the `Source` field
allows multiple links. To show conflicting accounts, use separate rows with each
account's own source links and keep the conflict open [B58 @2026-12-11] [B59 @2026-12-11].

Classify each source in Research Log as original, derivative or authored using the
single-select field and give the reason in the accompanying long-text field. Assess
information and evidence for each detail in its own Timeline row [B58 @2026-12-11] [B61 @2026-12-11].

If Research Log's `Date` field is set to **Created time**, read it as when the row was
added. Record the actual search or inspection date separately when entering earlier
work [B58 @2026-12-11] [B61 @2026-12-11].

Mark which Research Log entries were available at the start of the investigation.
Keep subsequent documentary findings and DNA tool runs in the same log and continue
updating Timeline [B58 @2026-12-11]. Keep an unfiltered view of Research Log and save two
filtered views, one for the starting entries and one for findings from the current research
phase [B97 @2026-12-11] [B98 @2026-12-11] [B62 @2026-12-11].

When reviewing findings by person, county or year, keep the findings and citations on the same
Research Log rows and save filtered views of that table [B93 @2026-12-11] [B62 @2026-12-11].
Filter on the record year when reviewing records by year. Before treating a gap in a view as a
research gap, check the unfiltered grid for rows that the conditions excluded [B62 @2026-12-11].

In an existing Airtable Research Log grid with the relevant fields, use **Group** for locality
and **Add subgroup** for record or research type. Check for gaps against the search scope in the
underlying rows before queuing a follow-up for a missing locality and record type
[B78 @2026-12-11] [B79 @2026-12-11].

When writing up a locality, work from its group in the Research Log grid
[B79 @2026-12-12] [B238 @2026-12-12]. Review that group's `NIL` rows together before drafting
the section, following Elder's example in the available search-result text [B237† @2026-12-12].
Carry the scope of the relevant completed searches into the write-up.

To see who appears in each locality and when, group a Research Log grid view by locality
and sort by record date within each group [B143 @2026-12-11] [B79 @2026-12-11]
[B144 @2026-12-11]. For a recurring comparison, give the view a name that records its
grouping and sort, and reopen it from the view list [B143 @2026-12-11] [B145 @2026-12-11].

Keep the project's relevant matches from different testing services in one log, following
Elder's practice from the available excerpt [B257] and her companion guidance [B258].

After clearing case entry, enter a **DNA Match Details** row for each tester pair and
service. Keep the service's reported shared cM on its own row, including when the same
two people match on another service [B58 @2026-12-12]. After clearing the association,
link both testers to their verified **People** records and reuse those records across
services [B58 @2026-12-12] [B59 @2026-12-12].

After clearing case entry, record searches of several DNA matches' trees in one Research
Log. Keep the match whose tree you searched in its own field, separate from people named
in the resulting records [B143 @2026-12-11]. Group the grid by that match field to
review the work already done for each match [B79 @2026-12-11].

Record the unsearched coverage and any proposed follow-up on the originating search row. Use
the Airtable Research Log’s pending-action field or add **Future Research** if the log has no
such field [B81].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The field-agent prompt and referenced research notes about the subject and anyone else named go to the configured AI model through Airtable. Users who can view the output field may see details from those notes [B82 @2026-12-11]. Clear the gate for those inputs and that audience before using the agent, including its preview.

For AI follow-up suggestions, use **Insert field** in the field agent’s custom instructions to
reference the pending-action field explicitly. Run it manually on cleared rows. Check each
suggestion against the originating search row before adding it to the worklist [B82 @2026-12-11].

Before opening the field configuration, confirm that the view's first row is cleared for **Preview**
[B82 @2026-12-11]. To draft from one cleared Research Log row, keep the output in a separate
**Long text** field created with **Build a field agent** [B82 @2026-12-11]. In **Custom instructions**,
type `{` or use **Insert field** to select the row's citation, relevant extract and analysis.
Check that each selection appears as a field token so it reads that row's value
[B85 @2026-12-11] [B82 @2026-12-11].

For a genuinely inapplicable prompt input, choose **Make optional** on its field token and leave
the log cell blank [B82 @2026-12-11]. Tell the agent to omit an associates discussion when its input
is blank. Keep missing required evidence pending and reserve `None` for a finding the search supports.

Check the credit estimate in **Preview**. It uses the view's first row, so open any long extract
in the row you intend to run and check how much text its field supplies
[B85 @2026-12-11] [B82 @2026-12-11].

Leave **Run automatically** off. On each proposed row, check that the citation and other required
values are current, accurate and complete for the paragraph [B85 @2026-12-11]. After clearing the
gate, select **Run agent** in the output cell for the reviewed row [B82 @2026-12-11]. Compare the
draft with the originating row before taking it into the report.

**Privacy gate:** <!-- privacy-gate: upload --> Pasting a newspaper clipping into an attachment field sends the cropped image and details about anyone named or shown to Airtable and the selected base's audience. Answer the privacy gate in `SKILL.md` before pasting.

After clearing the gate, copy a crop of the newspaper item to the clipboard. Select the matching
Research Log attachment cell in the grid and press **Enter**, then **Ctrl+V** on Windows or
**Command+V** on Mac. Check the image before pressing **Enter** again to upload. Keep the issue
and page locator with the entry. For a batch, repeat the sequence for each cleared clipping
[B78 @2026-12-11] [B80 @2026-12-11].

Distinguish same-named People records in `Notes` with a documented birth or historical
residence detail. Check that detail when selecting a person to link [B58 @2026-12-11].

Link each Timeline row to every person it concerns. Save a Timeline view using
**Has any of** on the linked People field and select the specific person's record so the
view includes their entries even when the row names other people [B58 @2026-12-11] [B59 @2026-12-11] [B62 @2026-12-11].

After clearing case entry, add identified ancestors and research subjects to the project's
People table alongside its DNA matches and testers [B143 @2026-12-11]. After clearing
the associations, link each cleared named person to the Research Log source row. Use a
field linked to People with **Allow linking to multiple records** enabled so one household
record can keep all those links [B143 @2026-12-11] [B59 @2026-12-11]. From an individual
People record, follow its reciprocal Research Log links to retrieve that person's sources
[B143 @2026-12-11] [B59 @2026-12-11].

To review records that name the same set of associates, use **Group** on the linked People
field in the Research Log grid, following Elder's example in the available search-result text
[B237† @2026-12-12]. Each row appears once under its exact combination of people
[B238 @2026-12-12] [B79 @2026-12-12]. For all records mentioning one person, filter People
with **Has any of** and select that person. This includes rows that name them alongside others
[B238 @2026-12-12] [B62 @2026-12-12].

If the base has a separate FAN Club table, link the cleared associate occurrences from
each source's Research Log row using a field linked to that table [B143 @2026-12-11]
[B58 @2026-12-11] [B59 @2026-12-11]. Keep the occurrence tied to its source and preserve
the role shown there, such as a witness, while leaving any inferred relationship open
[B58 @2026-12-11].

When one source reports several events, add a field in Timeline linked to the separate
FAN Club table [B190 @2026-12-12] [B59 @2026-12-12]. After clearing the associations,
link an associate from the event row that places them there [B190 @2026-12-12].
Keep a person mentioned elsewhere in the source on the source row unless the event has
its own evidence of their presence.

### Set up the Airtable 4.1 research log

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The project title, objective and log fields can disclose names, dates, localities and research details about the subject and others named to Airtable and the base's audience. Clear the gate for the workspace and those details before entering them. Include Locations entries, Timeline edits and any Research Log data that the automation will copy into Timeline.

**Privacy gate:** <!-- privacy-gate: link --> Linking people, places or sources exposes their association with the search or event to Airtable and the base's audience. Clear those associations before filling a linked field or triggering the automation.

For a new project using Research Like a Pro with DNA 4.1 (2025), copy the blank template to
the approved Airtable workspace [B132 @2026-12-11] [B133 @2026-12-11]. Give the copy a cleared
project title and put the cleared research objective in the **Base guide** under the base name.
Reopen the guide for the dates and localities that bound each search [B131 @2026-12-11]
[B134 @2026-12-11].

If the 4.1 Research Log has a formula for the short description, fill in the source type,
website or repository, person of interest and locality after clearing the gate, including any
linked inputs. Check the generated description and correct its input fields. Retain the full
citation on the source row [B131 @2026-12-11] [B135 @2026-12-11].

If the 4.1 copy uses the template's **Locations** formulas, enter cleared places in town,
county, state, country order. Keep the comma for each missing field, including a leading
comma if the town is unknown. Check the calculated jurisdictions against the input before
using them to group records [B132 @2026-12-12] [B135 @2026-12-12].

Before using the 4.1 Timeline automation, check that it is enabled in the user's copy and
review its field mapping. For a positive search, finish the cleared Research Log row and check
**Add to Timeline** after clearing the link [B131 @2026-12-11] [B132 @2026-12-11]. Open the
new Timeline row and verify the copied values and the link to the source [B136 @2026-12-11].
Correct copied values on the Timeline row after a source edit [B132 @2026-12-11]. Check the file
for other events that need their own rows.

Allow the 4.1 automation to finish creating the Timeline row before considering another run.
If it assigns **Record** to **Event Type**, replace the default on the cleared Timeline row
only when the source supports a more specific event type [B132 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Running the 4.1 AI fields sends referenced citations, extracts, comments and event details about research subjects and anyone else named to the configured model through Airtable. Clear the inputs and output audience before generating text or opening a preview. Apply the [DNA transfer rules](ai-for-dna-research.md#verification--privacy-discipline) to DNA data [B82 @2026-12-12].

In a 4.1 copy with the Research Log AI report field enabled, inspect the prompt's required
fields before drafting a section from a source row. Keep automatic generation off while
editing inputs and use that row's cleared values.
If the inherited prompt requires a FANs value for a source where it is genuinely inapplicable,
make that input optional where supported. For a required field you cannot make optional, use
`Not applicable` only for an inapplicable input after clearing case entry. Leave missing
evidence pending. After clearing the AI gate, run the draft field for the source row and
check that its paragraph makes no finding about associates from a placeholder
[B132 @2026-12-12] [B82 @2026-12-12].

If the 4.1 Timeline contains **AI Text Generation**, inspect its configured inputs and
clear those fields for the relevant events. Run the Timeline AI field on cleared starting-point
rows to draft **Starting Point Information**. Keep the source locators and check that the
draft describes what was known at the start of the research phase [B132 @2026-12-12] [B82 @2026-12-12].

### Set up and review the Airtable 4.2 research log

For a new documentary project in Airtable, copy the blank **RLP with DNA 4.2 (2026)**
template into the approved workspace [B188 @2026-12-12] [B133 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Documentary log entries send names, record dates, places, citations and findings about the research subjects and anyone else named to Airtable and the selected base's audience. Include fields copied into Timeline by the automation and any birth or residence details entered there. Answer the privacy gate in `SKILL.md` before entering them.

After clearing the gate, log documentary searches in **Research Log**. Leave the DNA-specific
tables unused until the project needs them [B187].

**Privacy gate:** <!-- privacy-gate: link --> Connecting 4.2 Timeline rows to Research Log reveals associations among the people involved, their birth or residence details and the supporting records to Airtable and the base's audience. Clear those associations before the automation runs or you link a row.

If **Add to Timeline** is configured to create a linked Timeline row in the user's 4.2 copy,
check that the automation is enabled and review its field mapping [B188 @2026-12-12]
[B136 @2026-12-12]. Enter the cleared census and its citation once in **Research Log**,
following Elder's workflow [B250 @2026-12-12]. After clearing the mapped fields and source link,
check **Add to Timeline** on the completed source row. Verify the copied fields and the link
back to that row [B188 @2026-12-12] [B136 @2026-12-12].

When a census supplies both a birth clue and a residence, give each detail its own
**Timeline** row. After clearing the new event details and source links, use the generated row
for one detail and add a row for the other if it lacks one. Select the same **Research Log**
source record for both rows [B250 @2026-12-12] [B59 @2026-12-12]. Label inferred birth
information and keep the census locator on each row.

To review several candidates, use **Group** in the Research Log grid on a field that identifies
one candidate per row [B187 @2026-12-12] [B79 @2026-12-12]. Use **Sort** on the record-date field,
earliest first [B144 @2026-12-12]. Keep the record date blank for an undated online-tree lead
even when the search date is known. Check the blank-date rows at the top of each group for
these leads before reading the dated chronology [B187 @2026-12-12] [B144 @2026-12-12].

After clearing the gate, record a completed surname-wide `NIL` under a surname-scope
label, following Elder's example [B248 @2026-12-12]. If the person field links to
candidate records, leave that link empty and group these searches in a separate view
by a text field [B79 @2026-12-12]. Keep the exact search scope and full citation on the
row for the report. Leave each candidate's search status tied to the searches that
actually tested them.

### Review completed negative searches in Airtable

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Marking a search as negative adds its outcome about the subject and anyone else named on the row to Airtable and the base's audience. Clear those outcomes for that audience before marking them.

To collect completed negative searches for the report, follow Elder's suggestion
from the available excerpt [B251 @2026-12-12]. Add a **Checkbox** field named **Negative search**
to the Research Log grid and leave its default unchecked [B252 @2026-12-12]. After clearing
the search outcomes, check it only on completed `NIL` rows. Use **Group** on **Negative search**
and review the checked group with each row's search scope and citation [B79 @2026-12-12]
[B252 @2026-12-12]. Read the logged status of unchecked rows before treating them as findings.

### Keep a custom Airtable timeline

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Entering dates and citations sends event details and cited record locators about the subject and others named to Airtable and the selected base's audience. Include names assigned to rows and any tentative same-name sightings in the gate for that destination and audience. Answer the privacy gate in `SKILL.md` before entering those fields.

Enter cleared dates with their original notation and qualifiers in a **Single line text**
field [B190 @2026-12-12] [B191 @2026-12-12]. If the timeline has no separate sort key,
turn off **Automatically sort records** in an ungrouped grid view and use the drag handles to
order rows where the dates establish a sequence [B190 @2026-12-12] [B144 @2026-12-12].
Keep the order of overlapping date ranges unresolved.

For a custom timeline that stores citations directly, set **Source Citation** to **Long text**
and turn on **Enable rich text formatting**. Enter the cleared citation and apply italics
where the citation calls for them [B190 @2026-12-12] [B192 @2026-12-12].

When a custom timeline has one subject per row, add an `Individual` field
[B194 @2026-12-12] [B195 @2026-12-12]. After clearing the gate, enter the subject's name
on each row. In the grid, use **Group** on `Individual` to inspect each person's chronology.
Remove that grouping in the **Group** menu to compare their dated events together
[B194 @2026-12-12] [B79 @2026-12-12].

When unresolved namesakes in the timeline have records from distinct localities, clear
the names and localities through the gate above. Then append each candidate's record
locality to their working name in `Individual` [B242]. Keep the rows distinguishable
while identity and kinship remain open.

After clearing the gate, log a plausible same-name sighting as a `Possible` row in the
migration timeline with its source locator [B21]. Keep unresolved sightings out of the
family's arrival bracket until the person is identified [B197]. Dyer found that an earlier
sighting in her timeline belonged to a namesake [B21].

### Export an Airtable tax-list view

**Privacy gate:** <!-- privacy-gate: export --> Downloading the tax-list CSV copies the selected view's fields about the taxpayers and anyone else named from Airtable to the user's device. Clear the gate for those rows and fields, including any document locators, and save the file outside sync.

In Airtable's web or desktop app, select the grid view for the tax records needed. Check its
filters and visible fields to see what the CSV will contain [B213 @2026-12-12]. After clearing the gate,
open the arrow beside that view's name, choose **Download CSV** and keep the file on the
user's device [B212 @2026-12-12] [B213 @2026-12-12]. Check the downloaded rows and columns
against the intended scope before using the file.

## Turn locality coverage into the next searches

Keep a locality guide bounded to the question and period: historical jurisdiction, relevant
series and dates, known loss, present custodian, access and collection/finding-aid links.
Include geography or administrative history when it changes where to search. A described
collection remains uninspected until its contents have actually been examined.

When a timeline places a family in an intervening locality between census returns, add the
stop and its supported residence interval to the worklist, following the presenters’ advice
from the available excerpt [B121]. Search that place and interval for children's births and
deaths and for land records [B129] [B130]. Keep the stop on the worklist even when both
census returns have been found.

When surveying several U.S. counties, keep state and county in separately sortable columns of the
locality guide. Give a resource that spans several counties one row for each county it covers in
your survey. Record the resource, link or other locator, year range, surnames actually searched
and findings for that county. Keep unsearched counties marked as pending [B77].

If the county survey turns up a surname resource, add it to a separate local list or tab for that
surname as soon as you find it. Use one list for several surnames when tracing those families along
the same migration route [B77].

When using Finnish *henkikirjat* to bracket a move, list the register links and record each
closing date from the notation at the end of the register [B56]. Keep the volume year and
closing date separate from the date the household information represents. If the timing affects
the bracket, check contemporary newspaper notices for the relevant district or block's
enumeration date and keep the move interval as broad as the evidence requires [B56], [B57].

For an initial U.S. county survey, search by place in the FamilySearch Catalog with availability set
to Any. Check each relevant entry's access route, including physical holdings and restricted images
[B37 @2026-11-20]. Then use Ancestry's Card Catalog location and record-type filters to look for
additional collections [B38 @2026-11-20]. If military records could answer the question, check
Fold3 by conflict [B39 @2026-11-20]. This order follows a suggestion from the available excerpt
[B36 @2026-11-20]. Add each relevant collection's coverage and access route to the locality guide.

List every body that created records for the place and period as a separate line in the guide.
That includes town, school and church bodies, special-purpose districts such as irrigation or
hospital districts, and the county, state and national levels. Records at these levels may contain
different information or copies of the same information; check their creation and copying
relationships. A NIL at one level leaves the others unsearched. When judging who supplied a found document's
information, note which level created it. James Tanner's
[jurisdiction-layer example](https://www.youtube.com/watch?v=7Jn_XMUozo0) motivates this list. It
does not establish that any district's records survive or name individuals.

For conflicting gazetteer coordinates, retain each source's place identifier, stated
reference point, coordinate system and date where supplied. A church, market square or
calculated centre can represent the same settlement; a coordinate difference alone does
not separate two places. Check the described feature and historical context before merging
or separating the candidates, without inventing a distance tolerance. If relocation is
documented, retain the earlier and later sites with their supported dates and identify which
site each source describes. Leave unknown dates or reference points unresolved instead of
replacing an earlier site with today's coordinates. The [2025 historical-place data discussion](https://www.youtube.com/watch?v=yR_W3jjwQAU)
supplies these reference-point and relocation distinctions; their use in this locality guide
is synthesis, not evidence that any particular place moved.

Choose the next search by recording the series, dates, access route and observation that would distinguish the competing explanations. After a local record loss, check whether a copy was sent outside the county or a different office created a related record. For Izard County, Arkansas, Elder identified state-held tax lists and proposed federal patents for the initial land grant. Later sales still require county deeds or separate evidence of a transfer [B18](https://familylocket.com/using-the-fan-methodology-to-find-a-females-father-part-2-locality-research-and-research-planning/). Confirm the series and survival for the place in question.

Trace custody series by series across every jurisdiction that controlled the spot during the
record period. After a county split, older records may stay with the parent county, pass to the
new county, go to a state archive or library, or be destroyed. After a border change, church and
land records may have gone to different archives, or originals may have left with emigrants. James
Tanner's [records-move rule](https://www.youtube.com/watch?v=aSwzD902OUE) and Dave Obee's
[border-change example](https://www.youtube.com/watch?v=NQ8E1t7xN4g) motivate this check. Neither
supplies a custody history for any particular place.

For one parish's registers or one revision year, keep a year-by-year holdings list beside the
locality guide. For each year and section, record every known locator, including parallel files in
another inventory or fond. Also record the parish's own page range inside a multi-parish volume and
scope notes such as births, marriages or deaths only, non-confessing only, or near-illegibility.
Cite the page range, not only the volume, and log which file you actually inspected. A year missing
or nearly illegible in one file is not lost or NIL until the parallel files are checked. Where
files are stated to copy each other, treat them as one source, not independent confirmation;
otherwise do not assume parallel files are identical. A
[parish register holdings-list example](https://rodgersforum.borda.ru/?1-7-0-00001326-000-0-0-1780129313=),
a [parish locator table](https://rodgersforum.borda.ru/?1-7-0-00001306-000-0-0-1766240961=) and a
[revision-list duplicate discussion](https://rodgersforum.borda.ru/?1-7-0-00001332-000-0-0-1772787407=)
motivate this. None shows which file is the original, or that copies agree in completeness or
marginal notes.

When searching an archival catalogue or reference database, use the administrative units in force
at the record date, not an earlier or later unit, such as a former sloboda or a Soviet oblast or
raion. A birthplace stated in a unit created after the event uses later terminology; convert it to
the units in force at that date before searching. If the settlement returns nothing, repeat the
search at the enclosing district and then the province, because files covering a whole district may
be indexed only there. A [J-Roots archive-reference discussion](https://forum.j-roots.info/viewtopic.php?f=152&t=36),
a [J-Roots beginners' advice thread](https://forum.j-roots.info/viewtopic.php?f=20&t=5084) and an
[Ural revision-list exchange](https://rodgersforum.borda.ru/?1-14-0-00000139-000-0-0-1767764008=)
motivate this. They do not show how other catalogues index places, and a NIL at every level covers
only the catalogue searched.

**Method origin:** [Family Locket's locality research and planning example](https://familylocket.com/using-the-fan-methodology-to-find-a-females-father-part-2-locality-research-and-research-planning/).
Use [evidence and proof judgment](evidence-proof-judgment.md) to decide what a result changes.

For private family or plantation papers relevant to the locality, use an available collection
index by place, surname or collection to select the described collection and section. Include
collections held elsewhere that mention the place. Follow the locator to the actual holder
and available volume or reel, then read its finding guide before selecting a bounded range
to browse. A guide may describe only part of the contents; an omitted name or item does not
establish absence from the papers. Log the pages actually inspected and leave the remainder
uninspected. Private papers are also a separate lead after courthouse loss; a surviving private
copy must be located, not presumed. Amy Johnson Crow's [2018 plantation-records interview](https://www.youtube.com/watch?v=in4Jda5KglQ)
supplies this index-to-collection route, without establishing present holdings or proving that
the target person appears in a collection.

A genealogical or local-history periodical subject index can supply another locality route.
Search by place and relevant subject category, or a distinctive surname, using the index's
actual options. Preserve the article title, periodical, issue and publisher supplied by a hit;
it is an article citation, not an inspected article. Check the publishing society's holdings
or copy service, then the indexing library's article-copy route if needed, using current
instructions and the exact citation. Keep an unavailable or requested article distinct from
one received and read. Amy Johnson Crow's [2025 PERSI demonstration](https://www.youtube.com/watch?v=Hr6FD9xvNUM)
supplies this citation-to-article handoff; its historical order form and service terms are not
a current ordering contract.

Before a county courthouse visit, use the ancestor's timeline to set the years for each
relevant land, tax, marriage or probate search. Bring a printed timeline to compare dates
as records turn up. List potentially useful series whose holdings are uncertain as leads
to verify onsite [B167].

Before an onsite visit, confirm the specific service and target volume for the actual date.
An open building, scheduled tour, onsite finding index and retrieval of original files are
separate arrangements. Retain any advance-order requirement and the permitted capture route;
if only the index can be inspected, preserve its pointer and leave the document queued.
The [onsite-trip example](https://familylocket.com/how-to-prepare-for-an-onsite-genealogy-research-trip/)
motivates this distinction without establishing a repository's current policy or permission.

For each inspected case file, log the archive and full reference, including fond, inventory
and file number where used, beside the file description, scope inspected and findings [B182].
Before preparing the next reading-room order list, compare each full reference with the log,
following the community author's advice from the available excerpt [B181]. Reuse the earlier
notes if they cover the question. Keep the file on the list if relevant sheets remain uninspected.

For the cotes already on the visit worklist, check the target archive's current per-order and
daily request limits, where applicable, and when requests are collected and documents delivered.
Prioritize the cotes within that capacity and retrieval schedule, allowing time to examine each
item; leave work exceeding the day's capacity queued. Keep each cote attached to its notes and
saved images through the permitted capture route. The
[departmental-archive visit tutorial](https://www.youtube.com/watch?v=nveyeh3OT1k) describes local
request limits and retrieval rounds. It motivates this capacity check; do not copy its example
numbers or assume the whole worklist can be retrieved in one day.

For a written record request, state the person or event, known dates and places, available
locator, and desired delivery form. If an image of the entry is needed, request a reproduction
of the original explicitly; distinguish the image, transcription or certified extract actually
received in the log and citation. The [2021 civil-register request example](https://www.youtube.com/watch?v=dhDhK3sPgyU)
motivates that product distinction. Check the holder's current service and fee information
before ordering; the example establishes no present fee, service or certification requirement.

Take the addressee, the answering department and the intake channel (e-mail, web form, portal
account, post) from the holder's official site, and record the URL and check date. Never build an
e-mail address from a domain pattern. Prepare a mailbox draft only where e-mail intake is stated;
otherwise prepare text to paste into the form. Do not send one request to every institution: write
only where there is a reason to think it holds the record or is the competent reference body. Never
state a degree of kinship, representative authority, address or signature the user has not given,
and present family tradition and hypotheses as such, apart from documented facts. When a form
requires a child's name and the names are unknown, never enter a guessed name, because the archive
may search only that name. Give the parents, the place and a reasoned period, and ask whether a
search for the couple's children is possible and on what terms. A negative reply for one name does
not exclude other children.

### Write to an archive

Check what the holder's enquiry service can answer before drafting. At The London Archives, use
the enquiry service to identify holdings or ask about access [B266 @2026-12-31]. For staff to
search a document you have identified, check the separate paid research service, which takes
short, specific searches and starts with an enquiry through the same form [B267 @2026-12-31].

Open the holder's catalogue entry for each full reference you plan to use and match the
description to the request. Leave unconfirmed AI-suggested references out of the draft [B266]
[B268]. In `Results / Comments / Analysis`, use `Lead` for a possible record, `Catalogue only`
for a confirmed catalogue entry and `Read` after inspecting the record itself. Record separately
whether the record supports the conclusion [B268].

Draft one answerable question for the chosen service. Give the period, place, relevant known
name variants, checked references and searches already done [B266] [B268]. If paid work is needed,
ask for the scope, terms and cost and state that work awaits separate approval [B267] [B268].

**Privacy gate:** <!-- privacy-gate: request --> Sending an archive request gives the receiving archive staff the sender's reply details and the names, dates, places and record references in the draft about the subject and anyone else named. Clear the exact text and any attachments under the [privacy gate](../SKILL.md#privacy-gate). If the record may concern a living person, follow the holder's access rule and the [Record requests rule](../SKILL.md#record-requests).

Have the user approve the exact text and recipient. After clearing the gate, have the user send
the approved archive request or send it with their explicit authorization. Log the exchange
under [Keep next actions linked to their origin](#keep-next-actions-linked-to-their-origin).

## Find a manuscript collection's holder

For a supported manuscript lead, switch to
[manuscript collection recovery](manuscript-collection-recovery.md) for the creator and subject
searches in cross-repository catalogues, the trace from a collection description to the holder's
own catalogue, and the request states. The
[university-archives interview](https://familylocket.com/rlp-284-university-archives-with-sam-howes/)
demonstrates creator and subject searches in ArchiveGrid and reports its incomplete participation.
Use the onsite preparation checks above for any described material you plan to request.

## Recover a dated page behind a dead citation

Keep the exact URL of a broken citation and look it up in a web archive [B24](https://dna-explained.com/2026/10/02/focus-step-1-seven-solutions-for-dna-matches-with-absent-or-shrunken-trees/). Inspect the page itself. When a later capture contains an error, work backwards to a content-bearing version and then compare later captures for the last usable copy. Record the original URL, archive URL, capture time, access date and what was visible. Keep any original publication date separate, and log missing pages, links and images individually [H4]. A retrieved family tree remains an authored account of its claims. If there is no usable capture, leave the cited page unavailable.

The [digital-publications demonstration](https://www.youtube.com/watch?v=a-539DY1aak)
shows the temporal search across captures. A surviving page does not mean its search form or
database was preserved: report failed controls and missing captures as retrieval gaps. An
archived page's date or an unavailable search does not establish record absence or the truth
of its claims.

For a Ukrainian museum, library, archive or Jewish-genealogy site that has gone offline since
2022, also search SUCHO (Saving Ukrainian Cultural Heritage Online) before calling its
collections lost. A Wayback capture of such a site often holds only its start page or other top
layers, not the digital collections [H1 @2026-11-12] [H2 @2026-11-12]. Since February 2025 all
of SUCHO's archived content, more than 50 TB from national archives to local museums, is reached
through the SUCHO Database of Web-Archived Content (`database.sucho.org`), which gives each
resource's online status, collection timeline and completeness [H3 @2026-11-12]. In 2022 the
archived sites already included Gesher Galicia, JewishGen Ukraine and Rohatyn Jewish Heritage
[H1 @2026-11-12]. Record which archive held the capture and its stated completeness, as for any
capture above.

## Keep next actions linked to their origin

When analysis produces another search, retain a separate pending-action field linked to
the originating document number or correspondence entry. Derive a list of nonempty actions
showing that link, a short source description, the proposed search and its repository or
recipient. Group by repository when planning a session. Mark an action completed with its
actual result or link to the new log entry; preserve the originating record and analysis.
This avoids burying a lead in comments or detaching it into an untraceable to-do list.
The [research-log views example](https://familylocket.com/rlp-258-saving-views-of-your-airtable-research-log/)
demonstrates filtering next steps and grouping them by repository. These are companion
views of the log, not replacement search results or a requirement to use Airtable.

For an unverified source in a local Family Tree Builder 8 project, open **View → To-Do Tasks →
New Task** [B154 @2026-12-12]. Name the task for the verification step, put the originating
document number in **Description**, and save with **OK** [B154 @2026-12-12]. Reopen the desktop
task list when resuming the project. Its tasks stay in Family Tree Builder when the tree syncs to
the family site [B154 @2026-12-12].

An AI agent that keeps the list writes the recipe into each action that a recipe covers, as it adds
the action: the file of the one or two recipes that govern it, with a note to read them first. It
opens them as step 2 of `SKILL.md` describes before work on the action starts, unless the text it
needs is still in its context. It puts the open actions in the host's task list as well, if there is
one.

Keep a working bibliography of publication leads, including unread ones. As you add each lead,
record the question you expect that source to answer. When a secondary work's footnote supplies
the lead, record the citing work and footnote locator alongside the cited work [B54]. For an online
copy, note the URL that opened and the access you used, or record where a previously saved copy is
kept. Track inspection separately from access [B54]. When a gap emerges in the report's citations,
review the unread leads for that gap before rerunning the literature search [B55].

When extending a published biography or local history, look for searches the author says
were unfinished and sources they could not consult. Queue each gap relevant to your
question as an open action with the page or note where the author names it [B63].

Give each sent request its own dated correspondence entry. Retain the channel, the
question asked and a private locator for the message. Link each reply to the request and
record what the sender actually confirmed, including the scope they checked if stated.
Carry an unanswered request as pending, and log a follow-up as a new dated entry linked to
the earlier exchange. A sent message documents the request. The reply, if any, supplies the
respondent's information [B50].

For a reply logged in a local spreadsheet, follow Dyer's field mapping from the available
excerpt [B50]. Use the receipt date in `Date` and put the correspondent or office and channel
in `Repository` [B185]. Put a private message locator in `URL / Call # / Microfilm #`.
Give the person, record type, locality and target year in the search fields. Cite the reply in
`Source citation` and put the attributed answer or a labeled excerpt in `Results / Comments /
Analysis` [B50]. Record any institutional contact page already used as a contact reference
and keep private addresses with the original correspondence [B50] [B185].

Keep the exact text submitted for each record request on the user's device with its
dated correspondence entry, according to the community author's advice [B150†] [B151].
For a web form, copy the wording before submission or save a local screenshot of the
completed fields. Keep the submitted wording even when the log has a summary.

Before paying for a follow-up request for revision lists, use the check reported in the
community post [B150†]. Compare both saved texts for the same revisions or file locator
and hold payment on a duplicate order [B152].

If a civil-registration office says it has no record of an online request, reopen the
confirmation email, following the check reported in the community post [B150†]. If it
identifies an office, compare that office with the one that replied [B153]. Log a
mismatch as a request-routing problem and leave the record search pending.

### Run a research objective from RootsMagic tasks

In the full edition of RootsMagic 11, add a folder on the **Tasks** page for each
research objective and put the full objective in its description [B202 @2026-12-12]
[B205 @2026-12-12] [B206 @2026-12-12]. Give each planned record set its own research task.
Associate it with the objective folder and the relevant people, places and repositories.
When the same search serves several objectives, use **Add to folder** on the existing
task so all the folders retain the same search result [B202 @2026-12-12] [B205 @2026-12-12]
[B206 @2026-12-12].

The folder list sorts by name [B205 @2026-12-12]. To bring current objectives forward,
use Dickens's `[ACTIVE] Last, First – Topic` naming convention. Change the prefix to
`[HOLD]` or `[RESEARCH COMPLETE]` as the project changes. Keep each search's status on its
task [B202 @2026-12-12] [B207 @2026-12-12].

Use permanent `[FAMILY]` or `[LOCATION]` folders for surname and locality leads that lack a
formal objective, following Dickens's practice [B202 @2026-12-12]. Add the same task to an
objective folder once the lead fits that objective [B205 @2026-12-12].

Before starting the search, follow Dickens's advice and create or reuse the collection's
master source on **Sources** [B202 @2026-12-12] [B204 @2026-12-12]. Leave the search
pending until it runs. Then attach the citation through the task's source panel, including
the inspected scope for a completed search with no hits [B202 @2026-12-12]
[B207 @2026-12-12].

Use the task's **Results** field for the dated search scope and outcome, including any
completed no-hit search. Update **Priority** and **Status** as work progresses and give a
new lead its own task with a reference to the originating task or document [B202 @2026-12-12]
[B207 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: export --> Printing RootsMagic reports sends the selected tasks, source locators, findings and any details about research subjects and others named to the user's local printer and onto the user's paper copy. Clear the gate for those fields before printing and keep the pages with the user's research materials.

For a visit guide, open **Publish → All reports and charts → Task List**, then use
**Filter** to select the linked **Repository** [B208 @2026-12-12] [B209 @2026-12-12].
Reconcile the preview with the visit list below. After clearing the gate, print the
filtered RootsMagic Task List for the visit and leave space for notes [B202 @2026-12-12]
[B209 @2026-12-12].

To review a project's progress, select its folder in the **Research Log** report and
review the table in the preview [B202 @2026-12-12] [B206 @2026-12-12] [B210 @2026-12-12].
If a paper review copy is needed, print the RootsMagic Research Log table after clearing
the gate [B210 @2026-12-12].

### Record correspondence in Airtable

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Copying messages sends their text and any identifying or sensitive details about correspondents and other people mentioned to Airtable and the base's audience. Include subject and correspondent details, dates, citations and contact references in the gate for reply entries. Answer the privacy gate in `SKILL.md` first. For DNA information, also apply the [DNA transfer rules](ai-for-dna-research.md#verification--privacy-discipline).

**Privacy gate:** <!-- privacy-gate: link --> Linking messages to People records exposes who took part in each exchange, including DNA matches, to Airtable and the base's audience. Clear the gate for those links before adding them.

In the 2024 Research Like a Pro with DNA base, log each sent message and each received
reply on its own Correspondence row. Keep a private locator for the original. Copy the
full message into the long-text field only when the exact wording is needed and the
gate clears the entire message. Otherwise keep the original private and record only
the cleared details in the base [B58 @2026-12-11] [B61 @2026-12-11].

Use `From` and `To` to link each message to the sender's and recipients' People records,
including correspondents who are outside the match list. Confirm the person's identity
before choosing the linked record [B58 @2026-12-11] [B59 @2026-12-11].

To log a record-request reply in Airtable's Research Log, use the reply-entry fields above
after clearing case entry. Keep the research subject and the correspondent in separate fields,
and the contact page already used separate from the reply citation, following Dyer's example
from the available excerpt [B50]. Keep the private message locator and any personal address
in the user's local correspondence.

If the user's base already logs one exchange per Correspondence row with separate outgoing
and reply fields, use Dyer's paired layout from the available excerpt [B50]. After clearing
case entry, record the send date, sender and channel with the outgoing message and put its own
reply and receipt date on that row [B185] [B186]. Give each follow-up a new row with its own
reply [B50].

In that paired layout, select the existing recipient in the linked People field after clearing
the participant link. Verify the selected record belongs to the intended recipient
[B59 @2026-12-12]. Keep private email addresses with the local correspondence.

### Reconcile every task before producing an archive visit list

For each event task, retain the person/event identifier, target record, archive
or custodian, locator or clue, project, entered research status, and the actual
searched scope and result. Keep the evidence and task status separate: a status
such as complete or unfindable does not prove source exhaustion.

Before planning a visit, save an all-status inventory and the needed/in-progress
work list for the same project, people, events and snapshot. Compare task
identifiers, not just row counts. For every task present only in the all-status
inventory, record its status and whether its omission is intentional. Check
tasks left at a default such as no research needed even when their target and
archive fields are populated.

Correct an erroneous status with a reason, then regenerate and reconcile the
work list. Preserve intentional exclusions and unresolved exceptions. The
visit list should link back to the complete inventory and show which settings
produced it. A nonempty action list by itself does not establish completeness.

In a next-steps list, mark each proposed source's access as checked, with date and URL, or as
unverified. Never state from memory that a series is online, for example that a village's 1858
revision lists are online. Say what each step would settle and what it depends on, and give cost
or turnaround only when known.

## Compare one family across named censuses

An optional grid can place people on rows and selected census years on columns, with each
observed household linked to its own source locator. If a child was enumerated elsewhere,
retain that household reference; distinguish contextual parents from the focus family.
An empty cell is work remaining, not a completed NIL search or evidence of absence. Link
unresolved cells to the next record search. Keep this derivative beside the source log;
unnamed age-bin schedules cannot supply named-person observations.

**Method origin:** [BYU's family timeline-grid demonstration](https://www.youtube.com/watch?v=0p_3oXHBy5I).

## Research report

Retain the originally agreed objective. Show a later working objective as a separate dated
revision with its reason and the scope actually followed, preserving any actual agreement.
Do not rewrite the original objective with facts learned later. This applies the
[research-planning example](https://familylocket.com/rlp-187-revisiting-research-planning-again/)
without imposing an additional approval process.

Following Family Locket's advice from the available excerpt [B94], keep the previously found
passenger manifest that prompted the inquiry in Starting Point Information as a lead when
timeline analysis rules out the identification. Put that analysis in Findings and Analysis [B95].

State the person and question, list the records inspected, and explain which observations
support or contradict each proposed identity, movement or locality. Refer to the document
numbers and citations so another researcher can retrace the analysis.

When records use different surname spellings, list the documented variants at the start of the
report and state which spelling the narrative will use, following Elder's advice as reported in
the published episode transcript [B253†] [B254]. Keep each record's spelling in quotations and
when naming its subject in a citation.

In a narrative report, introduce the cited record and put its relevant statements in a
bulleted list. Follow the list with a separate paragraph analyzing what those statements
establish for the research question [B218] [B219].

When the report needs to show repeated appearances, use the layout reported in Nicole
Elder Dyer's transcript excerpt [B211†] [B6]. Give each cited record one row with its document
number and each associate one column. Mark `X` for a documented appearance and leave
unobserved cells blank. Keep the full set of observations in the working log.

When DNA matches trace through different children of an ancestral couple, give each
represented child a separate shared-DNA table in the local report [B243]. Pair it with a
diagram tracing those matches back to the couple [B243] [B244]. Keep matches whose descent
remains unresolved outside the child tables.

For a difficult project, keep a short local spreadsheet timeline for scanning the sequence
and a separate dated narrative chronology for detailed source analysis [B190]. Carry the
document numbers and citations into the narrative. Reuse relevant passages with their
citations when drafting the report [B190].

Before finishing the report, compare names, dates, places and relationships repeated from the
original objective with the findings. If the evidence supports a correction, label the earlier
identifier as superseded where the original wording is retained. If the conflict is open, flag it
in the current summary. Dyer reported that a draft kept the initial death date in its objective
even though the findings in the same report gave a different date [B48].

When revising a parish-register reading that readers may already have used, retain the earlier
wording beside the revised reading and explain what prompted the change [B92]. Tie both readings
to the same register entry and mark any names that remain uncertain.

Keep search details in the log. In the report, summarize negative searches by record series or
question when they help evaluate a proposed answer, explain a change of route, or establish what
remains open. Give the scope and a pointer to the log rows. If you used a derivative because the
original could not be inspected, state both the positive finding and the limit on the original.
A Family Locket example uses footnotes to retain relevant negative searches without turning
the report into a chronological list of queries [B49].

When a finding rests on a revision list and the relevant metrical books have not survived,
flag the gap beside the finding, according to the community author's advice [B106†] [B107].
Name the parish and years affected. Label the date as a revision-list statement and say
that the missing books prevented a register cross-check [B108].

When a compiled family history has researched branches outside the main narrative, use the
arrangement reported in the community post [B220†]. Give each woman's researched branch a
section under her maiden surname [B221]. In the contents, list those sections alphabetically
by maiden surname so readers can find a branch from a name in the narrative [B222].

For a family-history scrapbook, draft the narrative along the subject's life timeline. If
portraits are scarce, use record images, gravestone photos or relevant book and newspaper extracts.
Keep the source locator with each and turn gaps exposed by the draft into specific questions
tied to the timeline [B40].

**Privacy gate:** <!-- privacy-gate: contact --> A question sent to a living relative may disclose
details about the subject or other living people to that relative. Answer the privacy gate in
`SKILL.md` first.

After clearing the gate, ask a living relative who may know the missing detail through a route
allowed by the [Living people rule](../SKILL.md#living-people). Record any recollection with
the speaker and date, and leave unresolved details open [B40].

**Privacy gate:** <!-- privacy-gate: publish --> Handing or sharing the report, in full or in parts,
exposes what it says about living relatives to family members and other readers; answer the
privacy gate in `SKILL.md` first.

Give the summary, captions, chart and "how we are related" chain the same qualifier as the body,
and never a higher status than the working notes: a front page saying "fought in WWI" over a
chapter saying "almost certainly" fails this. Give each parent-child link in the chain its own
label, the reason the records concern the same person, and the namesakes excluded. For a chart
that still asserts a disputed link, see
[evidence and proof judgment](evidence-proof-judgment.md#using-working-hypotheses-without-inheriting-their-assumptions).
Before handing the report to the family, re-read it as a reader with no context of the case,
looking for confused names and unexplained terms.

Report sensitive findings neutrally, as documented facts with their sources and no evaluative
comment. This covers children's birth dates against the parents' marriage-registration date,
repression, criminal records, and ethnicity or confession. Give the dates and entries; do not
characterise a birth before the registration date, or a conviction. For an unexpected parentage
finding, follow the disclosure care in [unknown parentage and WATO](unknown-parentage-wato.md).

If the report may be shared in parts, keep the project name, report version date and page
N of M on every page. Keep each figure, table and document number with its citation, so an
extracted page can be traced to the full report. Retain the full report and original images
separately from the sharing copy. The [report-formatting](https://familylocket.com/rlp-249-rlp-with-dna-11-research-reports/)
and [report-sharing](https://familylocket.com/rlp-250-rlp-with-dna-12-whats-next/) examples
motivate these page-level details; a PDF does not prevent alteration or misuse of an excerpt.

Preserve unresolved questions and name the next record that would distinguish the possibilities.
Use [evidence-proof-judgment.md](evidence-proof-judgment.md) to assess identity and conflicts.

### Keep a report with its RootsMagic citations

**Privacy gate:** <!-- privacy-gate: export --> Saving the report as a PDF copies its evidence and conclusions about the research subject and others named from the local editor to a file on the user's device. Clear the gate for the report and use a local folder outside sync.

After clearing the gate, save the dated research report as a local PDF. In RootsMagic 11,
follow Dickens's suggestion and create a source entry for the report with the PDF attached
as Media [B202 @2026-12-12] [B206 @2026-12-12]. Use the report's citation on the specific
facts it addresses, or as a general citation when the report concerns the person as a whole
[B204 @2026-12-12]. Keep the underlying record citations available from those facts.

### Draft from earlier reports and log entries

**Privacy gate:** <!-- privacy-gate: upload --> Adding earlier reports sends their text, citations and conclusions about research subjects and anyone else named to Anthropic and the Claude project's audience. Clear the gate for the selected reports and inspect project access before uploading.

After clearing the gate, upload the earlier-phase reports to the knowledge base of the approved
classic Claude project [B217 @2026-12-12]. Ask for a draft of the current phase's background
based only on those reports, with each source citation inline beside the statement it supports
[B214 @2026-12-12] [B215 @2026-12-12]. Check the draft against the earlier reports. Restore
relevant omissions and remove unsupported statements before bringing the draft into Word
through the Markdown handoff below.

**Privacy gate:** <!-- privacy-gate: upload --> Attaching the CSV sends the cleared research-log or timeline rows, including dates, places, findings and source locators about the subjects and anyone else named, to Anthropic and the permitted Claude chat audience. Clear the gate for those rows and fields before attaching the file.

After clearing the gate, attach the research-log or timeline CSV to the approved Claude chat
[B216 @2026-12-12]. In the first prompt, follow Dyer's suggestion and ask for a table of every
row and column in the cleared file [B214 @2026-12-12] [B215 @2026-12-12]. Compare the headings,
row count and source locators with the CSV and resolve any omissions before using the table.
Continue from the checked table in the same conversation.

For a checked starting-point timeline table, ask Claude to draft the opening **Starting
Point Information** paragraphs from its events. Keep those paragraphs tied to the cited
timeline rows and leave later findings in their own section [B233].

For findings, work through the checked research-log table one row at a time. Ask for the
footnote from that row's citation column and for the draft to retain the researcher's
transcriptions and comments wherever they fit. Keep the record's wording and the
researcher's analysis distinguishable when checking each paragraph [B233].

Use the rows marked `NIL` to draft a separate bulleted list of relevant completed negative
searches. If a row has only a collection title, keep it tied to its log row and fill in the
website, URL and access date only from verified search details. Leave missing citation
fields open when the draft supplies values you cannot substantiate [B233].

**Privacy gate:** <!-- privacy-gate: export --> Saving a report PDF copies the objective, findings and citations about the research subject and others named from the editor to the user's device. Clear the fields to include and save the copy outside sync.

**Privacy gate:** <!-- privacy-gate: upload --> Attaching the report PDF sends its contents, including conclusions and citations about the subject and others named, to Anthropic and the approved Claude chat audience. Clear the selected text and fields for that destination before attaching the PDF.

For a conclusion or results summary, start with the reviewed **Findings** and the stated
research objective. After clearing the export gate, save a local PDF with those sections
and include only the cleared material [B233].

After clearing the upload gate, attach the report PDF to the approved Claude chat
[B216 @2026-12-12] [B233 @2026-12-12].

Ask for a conclusion that summarizes the findings and lists the progress they support
toward the stated objective. To draft the top-of-report results summary from the same PDF,
ask for bullets beginning with action verbs that describe what this phase accomplished.
Check both drafts against the findings and preserve their qualifiers and open questions [B233].

### Make a reusable Claude Skill for log-to-report drafts

For recurring drafts from a consistent research-log layout, enable Claude's file creation
and code execution capability and use **skill-creator** to make a custom Skill
[B239 @2026-12-12] [B240 @2026-12-12]. Specify one findings paragraph per row covering what
was searched and what was found, with a Markdown footnote drawn from that row's source citation
[B48 @2026-12-12]. Keep the Skill's instructions and examples free of case details. Add and
enable the completed Skill in the user's account before testing [B240 @2026-12-12].

Tell the Skill to combine Results and Comments into prose that preserves the recorded meaning
and leaves inferences to the researcher. Format verbatim source extracts as blockquotes and
vary paragraph openings across the report. Give completed `NIL` searches their own writing
rule and preserve the scope of each search [B48].

Have the Skill compare identifiers in the original objective with later findings and append a list
of contradictions or possible corrections for review, following Dyer's suggestion [B48]. Include
the supporting log rows and check them before revising any identifier in the report.

**Privacy gate:** <!-- privacy-gate: upload --> The test spreadsheet sends the selected log rows, citations, objective and comments about the subjects and anyone else named to Anthropic and the approved Claude chat audience. Clear those fields and the destination before attaching the file or reattaching it for another test.

After clearing the gate, attach a cleared CSV or XLSX research log in the approved Claude chat
[B216 @2026-12-12]. Ask Claude to use the Skill and compare each paragraph and footnote with its
log row. Refine the instructions and rerun on the same cleared input [B48 @2026-12-12].

### Document AI assistance in a report

Follow Elder's advice and record the AI tool, the displayed model or version and the run date
for each report section it helped draft. Use those details to credit the AI contribution and
cite the underlying sources for the findings [B225] [B226].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Sending transcription text discloses its wording and any included locators about the record's subject and anyone else named to the selected AI tool and its chat or workspace audience. Clear the text and destination before sending.

For a client report, follow Dyer's suggestion when a long transcription needs a short
summary. After clearing the gate, give the approved drafting tool the cleared transcription
text and ask for a summary of that text. Check it against the transcription and disclose that use
in a reference note for the summary [B233].

**Privacy gate:** <!-- privacy-gate: link --> A conversation locator points to prompts and outputs about the research subject and anyone else named. Clear it for the user's private local project notes before adding it. Check who can open the chat and keep the locator outside shared or synced files.

After clearing the gate, save the existing private chat address, if available, beside the
dated AI entry so the user can reopen that conversation when revising the draft [B225].
Keep conversation sharing off and leave the chat address out of the report.

### Bring cited Markdown into the report

For a draft going to Word, ask for a Markdown footnote reference and matching definition for
each checked citation already available to the drafting tool [B86].

**Privacy gate:** <!-- privacy-gate: export --> Copying a hosted draft brings report text and citations about the subjects and anyone else named onto the user's device. Clear the gate for the selected paragraphs and notes before copying. For a tax-list table, clear its headings, cells and locators before copying. For a known-facts list, clear the selected bullets and citations for the local project document before copying. Keep the local copy outside sync.

If the draft is hosted, copy only the cleared paragraphs and citations to the local clipboard.

If the project document uses a bulleted **Summary of Known Facts**, ask Claude in the same
chat to recast the checked table as bullets with their existing source citations. Check each
bullet against its table row. After clearing the export gate, copy the checked bullets and
citations into the local project document and place each citation in the footnote for its
bullet [B236].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Pasting through Writage gives the add-in access to the paragraphs and citations about the subjects and anyone else named. Check the add-in's permissions, use a local Word document outside sync and answer the privacy gate in `SKILL.md` before pasting. Clear any tax-list headings, cells and locators for the add-in as well.

In desktop Word, use the Writage tab's **Paste Markdown** command to insert each checked paragraph
with formatting [B86 @2026-12-11] [B87 @2026-12-11]. After successive pastes, check that the source
citations became Word footnotes, that each note points to the right sentence and that the numbering
follows the report's sequence [B86 @2026-12-11] [B88 @2026-12-11]. If a citation stays in the body,
move it into a Word footnote with **References → Insert Footnote** [B89 @2026-12-11].

After clearing both gates, copy the checked Markdown tax-list table to the local clipboard.
Use the Writage tab's **Paste Markdown** command in Word to insert it as a table
[B212 @2026-12-12] [B87 @2026-12-12] [B88 @2026-12-12]. Compare the Word headings and cells
with the checked table before adjusting column widths and font size to fit the report page
[B212 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Pasting into Google Docs sends the report text and citations about the subjects and anyone else named to Google and exposes them to the document's audience. Check the document and its parent folder's access before clearing the gate [B91 @2026-12-11].

In Google Docs, enable Markdown under **Tools → Preferences** and use **Paste from Markdown**
from the document's context menu after clearing the gate [B86 @2026-12-11] [B90 @2026-12-11].
Check that headings and emphasis converted and that each citation still identifies its source.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Pasting the report into a WordPress draft sends its text and citations about the subjects and others named to the selected WordPress site and anyone with access to the draft. Clear the gate for that copy and audience before pasting.

If a direct Markdown paste into WordPress leaves footnote references unlinked, convert the draft
in Word with Writage as above [B48 @2026-12-12] [B87 @2026-12-12]. After clearing the site gate,
paste the formatted Word text into the WordPress draft and test the note and return links in
preview. Reinsert any broken notes using the block editor's **Footnote** command
[B241 @2026-12-12].

## Find earlier projects for a person

An optional person-to-project index can record each project once with its date, objective,
result, unfinished work and links to the report, log and diagrams. Link every identified
person it actually covers. Consult those projects before rebuilding a timeline or source log;
retain the ordinary person-to-source-item index for individual record occurrences.
Track updates to each destination tree separately using observed status: finishing a report
does not establish that every tree was updated. The [project-tracking example](https://familylocket.com/rlp-223-tracking-research-projects-in-airtable/)
supplies this handoff without requiring a particular database or treating custom status
labels as proof grades.

When a historical newspaper wedding notice turns up, search the researcher's own genealogy
blog for the couple's marriage before rebuilding the investigation. Follow the check reported by
Kyläkoski [B155†] [B156] [B157]. Recover the dated post and carry its unresolved question into
the worklist with the new notice.

When revisiting a family account of schooling, retrieve any dated coursework that records it.
Compare the institution name and chronology with your current recollection. Follow the
coursework's citations and check surviving records to resolve discrepancies. In one case,
a remembered one-year seminary course conflicted with an earlier assignment that distinguished
admission from the start of instruction [B53].

Before extending an earlier phase's log for a new phase, keep a dated copy of that log linked
to the earlier report. Add later observations in a new working copy or as dated rows, so what
was known at the earlier conclusion stays distinguishable. The [research-planning](https://familylocket.com/rlp-247-rlp-with-dna-9-research-planning/)
and [research-log](https://familylocket.com/rlp-248-rlp-with-dna-10-research-logs/) examples
motivate this baseline; a saved log records that phase's scope, not source truth.

Original Kinprove reference, licensed FSL-1.1-MIT.

## Sources

[Source notes and credits](../sources/research-documentation.md).

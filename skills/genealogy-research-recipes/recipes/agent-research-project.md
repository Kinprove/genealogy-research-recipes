---
id: "agent-research-project"
title: "Running a long genealogy project with an AI agent"
summary: "Keep a months-long AI-agent genealogy project honest: evidence rules, Markdown notes, status words, corrections and safe tree writes."
kind: "judgment"
scope: {"platforms": [], "tasks": ["running a multi-session genealogy investigation with an AI agent", "keeping genealogy research notes in Markdown or Obsidian", "delegating genealogy reading to sub-agents", "carrying a correction through notes and a tree", "research vault", "Obsidian genealogy notes", "the agent says saved or done", "sub-agent genealogy research", "long genealogy project", "keep research across sessions", "correct a claim everywhere", "fill empty surname fields in a tree", "Claude Project Knowledge"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "AGENT-RESEARCH-PROJECT-01", "text": "Treat a model-written summary, tag or \"key insight\" as a pointer. Open the source before writing a claim."}]
handoff: ["evidence-proof-judgment", "research-documentation", "source-citation", "ai-for-documentary-records", "archival-image-coverage-verification", "family-collection-intake-and-capture", "gedcom-research-export"]
checked: null
checked_basis: null
capabilities: {"browse": [], "local_script": [], "extensions": [], "data_transfer": ["export", "link", "publish", "third-party-tool", "upload"], "contact": []}
router: {"section": "Research method", "group": "AI and long projects", "order": 50}
---

# Running a long genealogy project with an AI agent

Use this when an agent works on one family across many sessions and keeps notes in Markdown, for
example in an Obsidian vault, or keeps an identity case in Claude Docs. It covers what an agent gets
wrong about its own work.

Other recipes own the neighbouring topics: proof arguments in
[evidence-proof-judgment](evidence-proof-judgment.md), log columns in
[research-documentation](research-documentation.md), citation form in
[source-citation](source-citation.md), handwriting and AI reading in
[ai-for-documentary-records](ai-for-documentary-records.md), page coverage in
[archival-image-coverage-verification](archival-image-coverage-verification.md), and tree files in
[gedcom-research-export](gedcom-research-export.md).

Outside the whole-index reading workflow below, rules and figures without a public source are
Kinprove observations, according to Kinprove's own private project records [S1†].

## Contents

- The mistake behind most failures
- Where to start
- Give each kind of information one home
- Run a classic Claude project across research phases
- Run an identity case in Claude Docs
- Markdown and Obsidian
- Words the agent must earn
- Searches and absence
- Reading a source
- Correcting a claim
- Long sessions and interruptions
- Delegating to sub-agents
- Read and audit a Gramps Web tree
- Writing to a tree
- Deleting, moving and backing up
- Review before a note counts

## The mistake behind most failures

An agent treats its own earlier output as evidence. It quotes its note, trusts its summary, believes
a passing check, and says "saved" or "nothing found" without proof. Months later nobody can tell a
document from a guess.

Every fact passes through layers, and each layer can lose or invent something:

```text
original page -> reading -> note -> tree -> chat summary
```

- Settle a doubt by going up the chain. Never settle it between two copies.
- Count repeated copies of a claim as one witness.
- Treat the tree as an inventory and a source of leads. Trace each proposed identification to the record or reasoning that produced it. According to Kinprove’s private project records, an apparently established entry originated as the researcher’s own DNA hypothesis [S1†].
- Treat a model-written summary, tag or "key insight" as a pointer. Open the source before writing
  a claim.

## Where to start

If you set up only five things, set up these:

1. A read-only folder for originals.
2. One living note per open question, holding the five items listed below.
3. The definitions in [Words the agent must earn](#words-the-agent-must-earn), applied to every report.
4. A search log beside each question that keeps the search states apart.
5. A rule that a correction is not finished until every copy of the claim is fixed.

**Privacy gate:** <!-- privacy-gate: upload, publish --> Project notes can name living people and
hold tentative relationships. When they are kept in a shared folder, a cloud-synced or hosted
service, or a repository other people can read, saving to them moves that data to the service and to
everyone with access. Answer the privacy gate in `SKILL.md` before saving there; write access to the
notes is not permission to disclose. Without permission, keep living people's details and the
hypotheses about them in a local file, and save only the rest.

At the start of a session, reload the instructions, read the note for the question and check the
live state. At the end, update that note and the search log, save them to the project notes and write
the next check.

Put standing evidence rules in the root `CLAUDE.md` of a local Claude Code project
[S27 @2026-12-12], [S28 @2026-12-12].

Give each person under active research a stable project ID. Use it across the working notes and
plan to connect people to saved transcriptions with their archive locators. Give each statement
its source and status as a document reading, an attributed oral account or a working hypothesis
or inference [S27].

Before tracing a “female line” (женская линия), ask which relatives the researcher wants. A request about a grandmother could mean her mother’s direct paternal line or the sequence from her to her mother, maternal grandmother and earlier mothers [S11]. Write the links explicitly. In DNA terminology the second is the matrilineal line; a surname search alone will not trace it [S12].

## Give each kind of information one home

| Kind | Home | Rule |
| --- | --- | --- |
| Originals: scans, PDFs, tree exports | A read-only folder on storage you control | Never convert, recompress or overwrite. Keep the provider's image ID and the full reference. |
| Readings of a source | One entry per reader, beside the source | Record reader, model, date, status and literal text. A new reading never overwrites an old one. |
| Person or question note | One note per person or open question under research | Holds the current answer. New readings attach here. Do not start a parallel note. |
| Dated report | One per research pass | Records what was searched and found that day. Later changes are dated notices only. |
| Search log | Beside the question | Follow [research-documentation](research-documentation.md). |
| Method note | A separate folder | Reusable technique only. Record which case a rule came from and whether that case still stands. |
| Agent memory | The agent's own store | Pointers to notes. No case facts. |
| Tree | Your genealogy program or site | The one place for relationships. A graph or index built from it is a copy you can rebuild. |
| Machine text and derived search files | A clearly marked folder | Exclude from source counts, coverage and cleanup decisions. |

Give every field one writer. If a value is read from a document, keep it in one place that other
notes link to, so a correction happens once.

### What a person or question note holds

1. The current answer, with its date and how to verify it.
2. Each kinship labelled documented or inferred.
3. Open conflicts, naming each source's value and why one was not adopted.
4. Rejected identities as explicit "not the same as" lines.
5. The next check.

Put limits on the claim they limit. A caveat left in the bibliography is lost when the claim is
reused, and a short chat answer needs the same caveat as the note.

### Layout rules that hold up

- **Do not create one note per person in the tree.** Bulk conversion produces thousands of empty
  notes that go stale. Write notes only for people and questions under real research.
- **Give same-named people separate notes** with a fixed label in the name, such as life years or
  parentage [S7]. Number namesakes. "Cannot merge" is a valid result.
- **Reconcile each dated report with the current person or question note.** Check each finding against its source and carry over supported conclusions, uncertainties and conflicts.
- **Put decisive findings where the next researcher will look.** State them in the current question note, with a reference back to the dated report.
- **Keep run progress and tool instructions out of biographies.** Status sentences go false after
  later repairs. Use a separate log, and state the real scope of every summary in its first line.
- **Never cite a temporary folder, personal path or ignored directory.** Copy what a conclusion
  relies on to durable storage first, and keep addresses and quotations in a durable note.
- **Copy names and references exactly** from the owning note or image, never from a brief or file
  name. Put normalised forms in separate fields. Record references as text, not screenshots.
- **Read a note immediately before changing it.** The owner may have edited it during a long review.

## Run a classic Claude project across research phases

**Privacy gate:** <!-- privacy-gate: third-party-tool, upload --> The project objective, timeline CSV, research log and completed report can disclose living people's names, event details and tentative relationships to Anthropic and anyone with access to the project or its chats [S32 @2026-12-12]. Answer the privacy gate in `SKILL.md` for the setup and for each set of files before sending them. Inspect who can access the project.

After clearing the gate, create a private classic Claude project for one research objective
[S31 @2026-12-12], [S32 @2026-12-12]. Use the name and description to identify the question for
the researcher. Put the approved objective under **Set project instructions** so Claude uses it
in the project's chats [S32 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: export --> Downloading the Airtable timeline copies the selected rows, including visible dates, event details and citations about the subjects and others who may be living, to the user's device [S33 @2026-12-12]. Answer the privacy gate in `SKILL.md` before downloading and keep the CSV outside sync.

Check the filters and visible fields in the Airtable grid for the timeline. After clearing the
export gate, choose **Download CSV** from that view's menu [S33 @2026-12-12].

After clearing the upload gate above, add the approved timeline CSV to the project's **Files** so
later project chats can use the same timeline [S31 @2026-12-12], [S19 @2026-12-12].

In a project chat, ask for a short table of known facts from that CSV. Name the columns you want,
including event details when the report needs them [S31]. Check the table against the CSV and
keep the source locators with the facts it carries forward.

When a research phase is ready for drafting, clear the upload gate and add the completed phase's
research log to the project knowledge. Use the log in the drafting chat [S31].

When the report is final, clear the upload gate for the dated report and add it to the same project
for the next phase of the question [S31]. Keep the log and dated report in their usual homes.

**Privacy gate:** <!-- privacy-gate: link, third-party-tool --> The Google Drive connection can grant Anthropic access to Drive files covered by its permissions. A linked guide or research plan and later revisions can expose living people's details or tentative relationships to Anthropic and the project audience [S34 @2026-12-12]. Edits to the Doc also go to Google and anyone with access to the Doc. Answer the privacy gate in `SKILL.md` before connecting or linking, and clear the scope of any new data before adding it to the Doc.

After clearing the gate, connect Google Drive if needed. In the private project, open **Files**,
select **+** and then **Drive**, and add the editable Google Doc for the locality guide or research
plan by selecting it or entering its URL [S31 @2026-12-12], [S34 @2026-12-12]. The Drive option in
project files is available only in private projects [S34 @2026-12-12].

Make cleared revisions in the linked Google Doc for later project chats [S31 @2026-12-12]. Claude
syncs linked Google Docs directly from Drive [S34 @2026-12-12].

## Run an identity case in Claude Docs

**Privacy gate:** <!-- privacy-gate: third-party-tool, upload --> The identity question, notes and source images can disclose living people's details and tentative relationships to Anthropic's Claude service and anyone with access to the case Doc. A past-chat query can also disclose those details to Claude and to people with access to that Project conversation. Answer the privacy gate in `SKILL.md` first.

After clearing the gate, ask Claude to create a Claude Doc in the case conversation for one
identity question [S18 @2026-12-11].

Use the case outline from the available excerpt [S17]. Give the Doc five sections for sources,
timeline, people, the case for one person or two, and open questions.

Attach one authorized clipping, screenshot or PDF at a time in the case conversation and give
its title, date and page [S19 @2026-12-11].

Follow the intake routine from the available excerpt [S17]. For each item, add its source entry,
any timeline row, new people and next checks. Update the identity comparison during intake
[S20]. Record what the item supports and what it contradicts, including evidence against the
working match. Leave the identity ruling to the researcher.

After clearing the gate, search from the Project that holds the findings when past-chat search is
available and enabled. Claude's search of past chats within a Project is limited to that Project
[S21 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: link, third-party-tool --> A case Doc link or copied findings can expose living people's names, source details and hypotheses to the receiving Claude Project or Doc and anyone with access there. Answer the privacy gate in `SKILL.md` first.

After clearing the gate, test the existing case Doc link in the Project that holds the findings,
following the handoff from the available excerpt [S17]. If the user confirms that Claude can edit
the intended Doc there with its current access settings, ask it to append the findings with their
source locators under a separate heading. Read back that section before marking it saved.

If the link gives no edit access in that Project, open the case Doc from Artifacts where you
have edit access [S18 @2026-12-11]. Add the sourced handoff under its own heading there, using the
same privacy gate.

**Privacy gate:** <!-- privacy-gate: publish --> Sharing a copy or screenshots can disclose living people's details and tentative relationships to recipients and anyone else who can open the shared material. Answer the privacy gate in `SKILL.md` first.

Check who can open the Doc in its Share settings. If the account permits and enables
“Anyone with the link,” signed-in Claude users with the link can view the Doc [S18 @2026-12-11].

After clearing the gate, share a redacted copy or selected screenshots of the findings, following
the suggestion from the available excerpt [S17]. Keep working notes and the to-do list in the
private case Doc.

## Markdown and Obsidian

These come from an Obsidian vault of about 860 research notes kept in git.

- **Generate the regular parts of notes.** Give the researcher or agent an explicit step for the evidence, reasoning and open questions that require judgment.
- **Give every field and view a named reader.** Fields added for uniformity go stale or stay empty.
- **Generate indexes from the inventory they describe.** Compare the generated list with that inventory. Keep generated blocks between markers and repair the generator when the lists differ.
- **Put the question, current finding and next check at the top of the working map.** Place dated updates below them.
- **Validate the destination of each link.** Qualify a repeated note name by its path and resolve wikilinks before passing them to a tool that needs a file path. According to Kinprove’s project account, a link opened a namesake note in another volume while passing the link check [S1†].
- **When moving files,** resolve each link against the old layout and leave dated records unchanged.
  A stale path finds nothing and reads as an absence of evidence.
- **Keep frontmatter small and check its types.** Models write YAML that parses but means something
  else: a list item ending in a colon becomes a mapping. Quote values that hold colons or quotation
  marks, and check that a list holds only strings.
- **Do not encode status in folders.** Moving a file each time its status changes means repairing
  links each time. Organise by family, place or topic, and keep status in a field.
- **Archiving closes nothing.** Keep an unresolved archived question linked from a live page.
- **Keep what an agent must read in plain Markdown.** An agent reading the file sees a Dataview query,
  not its result.

Obsidian repairs links itself in one case: with its Automatically update internal links setting on,
it updates the links to a file renamed in Obsidian or moved with its `move` command
[S8 @2026-11-13], [S9 @2026-11-13]. Its help says nothing about a move made by a script, a shell
command or git; after such a move, check every link as the rule on moving files above says.

## Words the agent must earn

Hold every report to these definitions.

| Word | True only when | Never proved by |
| --- | --- | --- |
| saved | The note was updated and the change is in the project notes | A promise to remember, a scratch folder, an uncommitted working copy |
| searched | A real tool return or saved response exists, showing what was actually sent | A planned click, a plausible ID, a search snippet |
| not found | The search finished and its scope is stated | An error, login page, CAPTCHA, timeout, blank page, capped or partial result |
| read | A stated range of pages or frames was opened and read through, and the rest is logged as unread | A download, an OCR run, a filename match, a finished job |
| verified | The checker opened the original and read that name, date or number there | Agreement with one's own transcript, a hash, a page count, a schema, a link check |
| independent evidence | No single informant, image or draft could have produced both, and the search angles can fail in different ways | Two OCR passes of one image, several agents repeating one pattern, copies of one draft |
| new | It was compared person by person with the notes and the tree | A spelling variant, or a fresh citation for a link already known |
| done | Each expected item was checked at its destination for real content, the total matches, and the indexes and notes that lead to it are updated | An exit code, a status flag, a log line, a model's "complete", an upload receipt |

Hash, page-count, schema and link checks prove file integrity and form only. Notes can pass all of
them while one name carries many different birth years. Make every check print what it examined,
and make it fail if it examined nothing.

Before relying on a figure in a note, re-measure it from the raw input and state which items and
which period it covers. A count from a subset reads as a verdict on the whole collection.

## Searches and absence

- Keep separate states: not listed, unreachable, not inspected, not tested, query lost, true no
  result. Show an unchecked field as "not inspected", never as blank.
- Never turn a bare absence into a fact about a person. No record is not death. A missing family
  section is not childlessness. No documented link is not "unrelated". Write "unsupported", not
  "disproven", unless the negative-evidence gate in
  [evidence-proof-judgment](evidence-proof-judgment.md) is met.
- Treat any capped, lazy-loaded or paginated result as partial until unique record IDs match the
  publisher's total. If the site shows no total, report the result as partial.
- Before arguing from a person's absence from a list, read how the list was compiled: title page,
  headers, footnotes and the household's own row.
- Record the exact target list and filters behind a completed search. According to Kinprove’s project account, a late filter dropped one surname while the run still reported completion [S1†]. Compare the processed targets with the intended list before using a negative result.
- Before naming a next source or calling a find new, search your notes for earlier readings, known
  losses and old negatives. Make "destroyed" and "already searched" findable by reference number.
- Before rebuilding a tree or table, inventory the existing artifacts and the extraction/version
  each uses; flag those still based on superseded readings. See the
  [village family reconstitution, step 5](russian-village-family-reconstitution.md#5-index-the-whole-village-in-every-role).
- Record "looked at and rejected for this question" apart from "used", with the reason. Keep a
  table of tested and dropped hypotheses at the head of a long investigation, with reasons and
  report locators. Reopen a dropped hypothesis only with relevant new evidence; state what changed.
- Decide before you check a claim what each outcome will do. "Not found" is not "false", and an
  unconfirmed claim stays what its author reports.

## Reading a source

- Transcribe the page before looking at the tree. A familiar surname can prime a reader to find a
  person who is not on the page.
- Call a re-read blind only if its brief held no candidate names, numbers or ranges. For a contested
  reading, get a blind literal transcription first. If blind readings still disagree, find a better
  image or another primary source. Do not vote, and do not ask again.
- Test a PDF or OCR text layer against the page image before relying on it. Settle digits, dates and places on the image,
  and record which layer each claim rests on.
- Use indexes and keyword search to enter a source, not to prove identity, completeness or absence.
  For discovery, run every surname in the tree against the source. Searching only for the people you
  expect reconfirms known links.
- Record three things separately: the source was read completely, the copy is complete, and what it
  says is true.
- Read the clause that supports or contradicts the proposed finding. According to Kinprove’s project account, a reviewer cited the refuting clause as support [S1†]. State what the passage says and which conclusion it bears on.
- Use quotation marks only for exact text in a saved copy. Keep the source's own wording beside any
  paraphrase, so that "suggests looking" does not become "reports finding".

For a whole-village reconstruction from your own transcript index, keyword hits are only a
starting list. Read every entry, including those with no matching pattern: a misread keyword can
hide a relevant entry. Use the [whole-index reading protocol](#reading-your-own-transcript-index)
below, then check findings on the images before using them as evidence.

## Correcting a claim

- Find and fix every note, tree entry, table and index that repeats it. A corrected report leaves a
  refuted spouse sitting in the tree note unless someone goes looking.
- Put a dated retraction directly beside the claim. Mark superseded conclusions visibly. Do not
  overwrite them, and do not rewrite a dated report.
- Treat a proposed correction as a new claim. Check its source and reasoning before applying it to the research notes or tree.
- When one error of a type appears, audit everything produced under the same assumption, and fix
  the script or instruction that produced it.
- When a premise falls, recheck everything built on it, including method rules drawn from that case.
- Change a conclusion only when the evidence or the reasoning changes, not because someone pushed
  back. When the researcher gives a firm ruling, record it in their exact words, as theirs, and work
  from it until new evidence or changed reasoning bears on it: the researcher rules on identity and
  proof ([evidence-proof-judgment](evidence-proof-judgment.md)). Record a relative's firm statement
  in their exact words, as theirs, but keep it an account to assess, not a ruling or a
  tree fact ([family-interviews-and-oral-tradition](family-interviews-and-oral-tradition.md)). Do
  not attribute either one to a document.
- Use a fixed list of written statuses, such as refuted, weakened, under-determined and candidate,
  and state the evidence behind any rejection. A confidence label is a judgment by whoever assessed the evidence, never a script's reading of words
  in the text.

## Long sessions and interruptions

Keep a short filing guide beside the project instructions. Record the filename pattern, folder
labels and tags in use. Consult the guide before filing new material after a break [S15].

Save each metrical-book transcription to a local project file as soon as it is made [S27].
Include the exact scan locator and mark any unchecked reading as a draft.

After working through a batch of scans, start a fresh Claude Code session from the project folder
[S27 @2026-12-12], [S29 @2026-12-12]. Resuming or forking carries the earlier conversation history
[S29 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Register transcriptions and scans can
disclose living people's names, dates and family relationships to the configured model provider
[S30 @2026-12-12] and to anyone with access to the session. Answer the privacy gate in `SKILL.md`
before loading the text or image.

After clearing the gate, have the new session read the saved transcriptions before reopening a
scan [S27]. Use the saved text to pick up the work. Reopen the image to resolve a disputed reading
or before relying on the transcription as evidence.

Keep a local AI audit trail for professional research. For each run, record the tool, its exact
version and when it was used. Save the prompt exactly as sent, and log which outputs the researcher
kept or discarded and how they verified them [S16].

**Package recurring civil-register tasks as Agent Skills.** Give site navigation and transcription
of PDFs or images their own skills [S24], [S25]. In each `SKILL.md`, say when to use the procedure
and point to the source references, blank templates and any scripts it needs [S26]. Apply the
project's privacy and approval rules to unattended runs too.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A courthouse record or follow-up brief sent to an AI service can reveal living people's details and tentative relationships to the service and anyone with access to the run. Answer the privacy gate in `SKILL.md` before sending either.

For an unattended follow-up from an online courthouse record, clear the gate before sending
the record or follow-up brief to an AI service. Read the record with the researcher, suggest
questions it raises and turn one into a written objective and search plan. Run that plan once
the researcher confirms the objective [S22], [S23]. In the report, show which records you
compared, where they disagree and what supports each proposed resolution. Keep findings
provisional until the researcher reviews those comparisons [S22], [S23].

- Keep a running plan and findings file. Save each query with its output and completeness as you go.
  Work reconstructed from a final chat cannot separate a real negative from an incomplete run.
- After an interruption, reload the governing instructions and check the live state. Memory, task
  lists and old reports are an index. Live state and the newest instruction outrank them.
- Write a status with the way to verify it. Record an outdated next step in the research log as
  done or dropped, with its result, then replace it in the status so a resumed session does not act
  on it. The log keeps the record and analysis that led to the step
  ([research-documentation](research-documentation.md)).
- Before saying something is inaccessible, new or never requested, or asking the researcher for a
  document, search earlier sessions, the notes and the researcher's own files.
- Have the agent write recurring corrections and working procedures into its permanent instructions
  and show the line. An agent that says it has remembered a rule repeats the mistake next session. A
  correction about one case belongs in that case's note.

## Delegating to sub-agents

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Notes and images given to an AI agent or sub-agent can name living people and send their data to a third party; answer the privacy gate in `SKILL.md` before handing them over.

- Have every delegate write findings to a named file after each small unit of work, and check that
  the file exists. Delegates cut off by a limit lose whatever stayed in their final message.
- Treat a delegate's facts, counts and confidence labels as leads. Open the cited record, compare
  names with the source rows and recompute totals from the saved files.
- Test a shared brief on one item before dispatch. Quote the researcher’s decisions and name the people each decision clears or holds. Give all workers the same citation convention, source list and hold list.
- Give each item one owner. Let one agent write to the tree and one agent make requests to a fragile
  site.
- Ask for read, uncertain, unread and failed items separately against the assigned list. A failed
  reply is never a negative, and several delegates retrying one pattern are one test.
- Retain every raw row when ranking names. Include one-off mentions in the review; frequency alone cannot eliminate a person.
- Attach citations while drafting, from the saved text of pages actually opened. Search snippets
  and URLs in a brief are unverified hints.

### Reading your own transcript index

This is a text-reading pass over an existing transcript, not a new transcription of the images.
Use lean text readers with the tools they need, and carry the relevant evidence and privacy rules
in their brief. The privacy checkpoint above applies to the index and older notes too. The workflow
and its linked source-reading rule are Kinprove's authored synthesis from the reported observations
below; details such as stable entry identifiers and gap/overlap checks are procedure, not measurements.

A Kaluga parish project reported that a pattern-based village list included outsiders whose surname or village resembled the search term [S10]. Read every index entry, including nonmatches, and check possible misreadings against the images.

1. **Assign every entry.** A script may count, split and wrap the text; it must not decide which
   entries a reader sees. Keep the original index unchanged, give entries stable identifiers and
   assign contiguous portions against the full inventory. Preserve continuation text and original
   act numbers separately from those identifiers, since an act number can repeat.

2. **Test what the reader actually receives.** Make a wrapped derivative with continuation marks
   and lines at most 1,800 characters long, then test the actual brief and file-reading tool on the
   portion containing the longest original line. Confirm that the last fields of each entry arrive,
   especially godparents and sureties. If they still get cut, shorten the portions or lines and
   retest. Count original entries, not wrapped lines.

   The issue reports that its file-reading tool silently cut lines over 2,000 characters, losing the
   tails of six entries in one probe. It recommends wrapping at 1,800 characters or less with a
   continuation mark. Those limits describe that setup, not a guarantee for another tool. [S10]

3. **Reconcile three checks.** Each reader ends with `entries read: N, first: …, last: …`, using
   the assigned entry identifiers. Sum the receipts against the full index size and reconcile
   portions for gaps and overlaps; an equal total alone can hide both. Compare the findings with
   acts already known, investigating every miss or number mismatch. Separately compare the clerk's
   annual totals for each village with the acts found. Preserve disagreements and their reasons;
   never change entries just to make the totals match.

   The Kaluga project attributed seven known-act number mismatches to four errors in its comparison list, two duplicate act numbers and a fragment without parents [S10]. Reconcile each discrepancy before using the comparison as a measure of coverage.

Check reader findings against the corresponding images before using them in an identification [S10].

Keep delivery, execution coverage and accuracy separate. A complete set of reader receipts does
not establish that the transcript captured every original entry or read its names correctly.
Reconcile earlier readings and doubts using
[archival-image coverage](archival-image-coverage-verification.md#report-coverage-as-pages--targets)
before replacing an older extraction with this index.

## Read and audit a Gramps Web tree

**Privacy gate:** <!-- privacy-gate: link, third-party-tool --> A Gramps Web connection gives the agent access to the records its account can read. Names, places, dates, notes and relationships about living people can reach the configured model provider and anyone with access to the session, even with a self-hosted tree [S35 @2026-12-12], [S30 @2026-12-12]. Answer the privacy gate in `SKILL.md` before connecting or querying.

For a shared-credential MCP setup, create a dedicated Gramps Web account with the Guest role
[S35 @2026-12-12], [S37 @2026-12-12]. Guest can read non-private records. Use Member only if
private records are needed and the gate covers everything the account can see [S37 @2026-12-12].
Inspect the account's visible records in Gramps Web before connecting. Living people's records are
visible to Guest until marked private. Check the visibility of their events, notes, media and family
records separately [S38 @2026-12-12]. If the role exposes data outside the cleared scope, use a tree
whose visible records are within scope.

Set `GRAMPS_READONLY=true` in `gramps-web-mcp-rs` for agent research. The setting hides write
tools. The Gramps Web account role still governs API access [S36 @2026-12-12]. After clearing
the gate, connect the agent through the configured account and confirm the intended tree. Have
the researcher make approved corrections in desktop Gramps [S35 @2026-12-12].

Give the agent one standing set of rules for place names, personal names, citations and media
filing. Use those rules for this audit and later work on the tree [S35].

Within the cleared scope, ask the connected agent to audit the approved records for possible
duplicate places, events without citations, conflicting dates and likely typos [S35]. Report the
Gramps record IDs checked and any omissions. Call it a whole-tree audit only when the agent read
the full tree. Keep flagged entries on a worklist for the researcher to review.

Update the local research plan by person ID from that audit. Separate events with citations,
events still missing citations and events the agent did not inspect. Record how far each person's
research got and where it paused [S35].

## Writing to a tree

**Privacy gate:** <!-- privacy-gate: publish --> Writing to an online tree can publish living people's data to other members; answer the privacy gate in `SKILL.md` before writing.

- Read approval at its literal scope, tied to the exact people and destination reviewed. "Use your
  judgement" delegates what to propose, not permission to write.
- While extracting, create a parent or spouse link only from what the source states. An extracting
  agent's own identification never becomes a structured link, and if a source names one parent, the
  child stays single-parent. A link proved by reasoning across sources needs the written argument in
  [evidence-proof-judgment](evidence-proof-judgment.md) and the researcher's approval.
- Derive every relationship by walking actual parent-child links to a named anchor, and count
  generations from the anchor for both people in both directions.
- Identify the tree and account before looking up a person ID, then verify the name and a second identifying detail. According to Kinprove’s project records, nearly all IDs shared by two tree files referred to different people [S1†].
- Before creating anyone, check for duplicates in the local export and then in the live tree. A
  person missing from an export is not a finding until the current tree has been checked.
- Test new ways of updating a tree on a throwaway tree first. After adding a partner, check the existing children’s parent links. After editing an event with an empty date, check that the event still exists.
- Read back each write field by field. After an ambiguous failure compare the live record, and never
  resend blindly.
- Do not add an unproved inferred link to the tree. Keep it, with its reasoning, in the research
  notes or a separate worksheet ([evidence-proof-judgment](evidence-proof-judgment.md)). When the
  tree already holds such a link, entered earlier or by someone else, mark it as tentative on the
  tree itself and write the reason in the notes: removing it is a change to the tree that needs
  approval, and an unmarked link reads as proved. Apply the mark only to that link, not to
  descendants or to every source conflict.
- Give uncertainty a dedicated place, such as a research note on the person, with a reason, author
  and date. Name fields that hold research
  notes, and invented people that hold gaps, are later read as facts. Label placeholders and exclude
  them from counts of real ancestors.
- Change an existing name only with approval. List conflicts with the old value, new value and source.
- Close each bulk import with per-row receipts. Reconcile the links sent and acknowledged with the links stored. Reopen the relationships to check that each parent link survived.
  Report a receipt check as exactly that: receipts matched against the plan show what was sent
  and acknowledged, not what each person's page shows now. Report a read-back only for the people
  whose pages you reopened.
- When one field is empty for a whole imported group, check how the import was run before
  treating the gap as missing from the records: an option or a column mapping can drop a field for
  everyone.
- Treat a full re-import as destructive replacement. Keep a restorable copy, confirm the file's
  identity first, and never report zero people imported as success.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Profile details, search queries and record images can disclose names, dates, places and tentative relationships about living people to the AI service or the genealogy or archive site receiving them. Answer the privacy gate in `SKILL.md` before sending them. Keep the GEDCOM file local.

**Search for one person's parents per run.** Choose a deceased person with unresolved parentage in
the local GEDCOM. Clear the gate before sending profile details, queries or images. Use genealogy
sites for leads and search the relevant online civil registers. Transcribe the relevant entries
and save approved parent links in the local file with the supporting citations [S24], [S25].

**Review the saved GEDCOM before following another generation.** Reopen the file after each run
that can change it and check its structure [S25]. Compare the new people and parent–child links
with the approved changes and follow each citation to the entry that supports the link [S24].
When a run finds no usable entry, record the scope searched and leave the parentage open.

Before writing any surname into a tree, a bulk fill of empty fields included, sort each value into
one of four kinds and keep the kind in the batch plan: printed for this person in the source;
inferred from a parent; a place name, title or patronymic; or unknown. Only the first is a
transcription.

- **Inferred from a parent.** Copying a father's surname to a child claims two things: that this
  is his child, and that the family used that surname as a hereditary name in the child's
  generation. Where a book prints the surname for the father and for one son, it is still an
  inference for the other children. Write it only with a research note on the person that says it
  is inferred and from whom, and never count it as transcribed.
- **Inferred through a "possibly".** Where the source marks the parentage as possible, a surname
  derived through it is conditional too. Carry the source's qualifier into the person's research
  note; never put it inside the name field.
- **Identify values that are not surnames.** Keep a place designation such as “of Dubrovny,” a title such as “Besht,” and a patronymic distinct from an inherited surname. Check the original naming form before copying a value to children. Where the
  family used patronymics, a child's name comes from the father's given name, not from his
  surname field ([Scandinavian patronymic and farm names](scandinavian-patronymic-farm-name-record-recovery.md)).
  Moving such a value out of the parent's own field is a name change and needs approval.
- **Unknown.** Where nothing establishes the surname, leave the field empty. An empty field keeps
  the question open; an invented surname reads as a fact.
- **Birth and married surnames are separate fields.** Never move a value from one to the other: a
  woman's married surname does not go into her birth-surname field, and her birth surname does not
  go into her married-surname field. A wife printed under her husband's surname gives her married
  surname; it does not by itself give her birth surname.
- **Exceptions.** Before a bulk fill, hold back every person whose source value is not a plain
  surname or whose parentage is marked possible. Resolve each one separately on its own evidence;
  never fill it with the surname of the only male relative in view.

**Several printed surnames for one person.** A peasant family's surname can change from record to
record, and each printed form is a transcription from its own source. Keep every form as a separate
name tied to the record that prints it. Never write "X aka Y" into one surname field, and never keep
one form and drop the others. Gramps keeps such forms as alternative names on the person's Names
tab, and each can carry its own name type and date range [S14]. If the program allows one surname only and the evidence does not select one, keep the field empty and record every documented form with its citation in the person’s notes [S13].

## Deleting, moving and backing up

**Privacy gate:** <!-- privacy-gate: upload, publish --> A backup or off-site copy on a drive the
user controls stays local. A copy held by a backup service, a cloud folder or a shared folder moves
the originals and notes, and the living people in them, to that destination and to whoever can open
it. Answer the privacy gate in `SKILL.md` before creating or extending such a copy. Opaque handles
for living people reduce what the copy exposes; they do not replace permission.

- Before deleting a file, check which claims still depend on it. Include negative kinship conclusions: removing their only supporting record would leave the conclusion in circulation without its basis.
- Delete source files only with separate approval, from a frozen list, after the copies at the
  destination are verified. Decide duplicates by hash, then by comparing images, and leave a choice
  between differing copies to the researcher.
- Before reorganising remote material, copy, verify and only then move.
- Store human judgments and hand-entered people outside any block that a generator replaces. Compare the identities present before and after regeneration.
- Keep the original capture of every source on storage you control. An attachment on someone else's
  site does not preserve the master [S5]. Map what each backup covers, keep one copy off-site, and
  prove a restore works [S2, S3, S4, S6].
- Assume research on real families will leak into shared files. Use opaque handles for living people
  from the start. Treat exact dates, URLs and filenames as personal data, and never put a password
  in a note.

## Review before a note counts

Have an independent reviewer re-read the original source, not your summary or transcription table.
Give the reviewer a list that samples both flagged and apparently confident findings. According to Kinprove’s private project records, serious errors appeared among the unflagged findings [S1†]. Keep the reviewer’s verdict and the source for each item. Plan and code reviews cannot establish a genealogical conclusion.

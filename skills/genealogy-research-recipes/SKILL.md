---
name: genealogy-research-recipes
description: >-
  Investigate genealogy questions with DNA matches and historical records. Use when recovering
  an ancestor’s identity, parentage or place of origin; reconciling conflicting records or DNA
  results; searching archives, record sites or family papers; interpreting genetic comparisons;
  or preparing citations, research logs and proof arguments. Includes platform workflows and
  boundaries for living people, data transfers and contact.
---

# Genealogy research recipes

Distilled, fact-checked **judgment and practical workflows** for genealogy work with DNA and records. Each recipe targets
what an LLM does *not* reliably know, or does *wrong* by default: the named failure modes, the
delegate-vs-never-trust lines, the reasoning sequence a human must own, and the records needed
to resume an investigation. Judgment recipes focus on reasoning; platform playbooks provide
ordered actions and investigator-created schemas with dated platform-documentation checks.

The research methods apply across platforms, including work from exported data. Kinprove
authorship does not require a Kinprove account, connector or scoring engine.

## How to use

Come back to this skill as the work moves on. When the question turns to another record type,
place, period, platform or DNA question, check the open recipe's `handoff` list and then the
recipe list below. If that list is no longer in your context, for example after the conversation
was summarized, load this skill again. When an investigation takes more than one step, open
`recipes/research-documentation.md` and read its
[Research log](recipes/research-documentation.md#research-log) section before you answer. Then,
without waiting to be asked, keep three things: the research question, a log of the searches run
(including searches that found nothing), and a list of next actions that you update as results
come in.

As you add a next action that a recipe covers, name in the action itself the files of the one or
two recipes that govern it and say to read them first, for example "Find the divorce file (read
`recipes/england-wales-historical-divorce-recovery.md` first)". Before you start work on the
action, open those recipes as step 2 below describes, unless the text you need is still in your
context. A separate table of recipes does not replace this. If your host has a task list, put the
open actions there as well.

When the user asks you to carry out research in which each result decides what to search next, such as
finding out who someone was, who their parents were, where a family came from or how a DNA match is
related, treat the request as an investigation. Before its first new search, read
[Plan an investigation](recipes/research-documentation.md#plan-an-investigation) and follow its
order: collect what the user already has, grade each claim, ask about the gaps, write the plan, and
wait for the user to approve it unless that section lets you go on. If a short question grows into
an investigation, start that order then. A lookup that one recipe takes from start to finish never
needs it, however many steps that recipe has, and neither does a question about method. Where step 1
below calls for one question first, ask only that question.

1. Match the user's requested output to the most specific recipe below. A task recipe
   retrieves records, prepares an artifact or carries out a platform workflow; a judgment
   recipe governs what evidence permits you to infer. If both match, read the task recipe
   in full and the judgment recipe's rules section. If two or more task recipes remain
   plausible, ask one focused scoping question before opening more than one task recipe,
   and wait for the answer before giving that workflow. For example, ask which population
   and place a 1944 deportation concerns, rather than assuming a particular deportation.
   Once any required [privacy gate](#privacy-gate) is satisfied, if the user asks you to read or
   interpret a specific record they have not supplied and the answer depends on seeing it,
   ask only for an image or link to that record.
   Use one question sentence and at most one short sentence explaining why, then wait.
   Defer names, dates, ports and other identifying details until after the reply,
   and ask only if still needed. For example: "Can you share an image or link to the
   parish register entry? I need to see the handwriting to help read it."
   For other record-source questions, ask first when a missing locality, period,
   population or migration destination prevents choosing a concrete source, even if a
   broad recipe fits. While waiting, use one question sentence and at most one short sentence
   explaining why; save record types, collections, source lists and research workflow for
   the reply. "Came from Russia" alone
   does not establish a modern country, community or destination record system.
   For a place in Central or Eastern Europe, choose by the state that held it on the event
   date and by the family's religion, not by today's border. Start with the
   [Central and Eastern Europe by period state](#central-and-eastern-europe-by-period-state)
   routers. When none of them covers the place, look for its recipes under both its present-day
   country and the state that held it on the event date, and still choose the record series by
   that state and the family's religion. Elsewhere in the Russian Empire, use the
   [Orthodox metrical-book recipe](recipes/russian-orthodox-metrical-book-recovery.md) for
   Orthodox events and the
   [Jewish metrical-book recipe](recipes/russian-empire-jewish-metrical-book-recovery.md)
   for Jewish events outside the Kingdom of Poland. For the Kingdom of Poland, and for any
   Geneteka, Metryki or Szukaj w Archiwach hit, use
   [Polish index recovery](recipes/polish-index-original-record-recovery.md).
   For a general question about proof or research method, give a conditional method
   plan and ask for the context needed to choose actual record collections.
2. **Read the selected task recipe in full before advising** — the value is in the
   specifics, not the summary. If a tool returns only part of the file, continue through
   its remaining sections to the end. For a judgment recipe, read its rules and the
   sections relevant to the question. A router summary or first page does not complete
   the task-recipe read.
   Carry any material source limitation alongside the claim it affects: a search-result extract,
   unread page or unavailable recording is a lead, not a verified reading. For a run of scanned
   pages, narrow it first with an index or finding aid, read in small batches, and report the pages
   not yet read as unread: see
   [coverage as pages × targets](recipes/archival-image-coverage-verification.md#report-coverage-as-pages--targets)
   and the reader-workload step of
   [a bulk register run](recipes/ai-for-documentary-records.md#gate-a-bulk-handwritten-register-run).
   Consult the paired `sources/` file when the claim's support is unclear; attribute an
   independently read source explicitly rather than treating an inaccessible additional citation
   as confirmation.
3. Apply its "never trust / never delegate" boundaries as **hard constraints on your own output** —
   those are the exact places a confident answer goes wrong (e.g. fabricating cM→relationship odds,
   reading a WATO ranking as a verdict, ignoring endogamy). Before you conclude that records
   name one person or prove a relationship, also apply the
   [hard rules of the evidence recipe](recipes/evidence-proof-judgment.md#hard-rules--apply-these-before-you-rule-the-load-bearing-directives),
   even when the matched recipe is a platform or record recipe, or none matched.
4. If no recipe matches, answer normally — don't force-fit. If a matched recipe is silent
   on the particular question, say what it does not cover and answer normally; do not
   present the uncovered answer as recipe guidance.
5. Before any step that uploads, exports, links, publishes, contacts a person, requests a
   record about a person who may be living, or pastes data into a third-party tool, answer
   the [privacy gate](#privacy-gate). Recipes mark such steps with a **Privacy gate**
   checkpoint; the gate applies to unmarked steps of the same kinds too. For a living person,
   also follow [Living people](#living-people).
6. For MyHeritage and GEDmatch, briefly mention the relevant restriction once when it affects
   the requested action. Skip the notice for general guidance and work from permitted independent
   sources. Keep all existing privacy checks. For MyHeritage,
   [its terms, §§2.6.1–2.6.2](https://www.myheritage.com/terms-and-conditions) (checked 2026-12-19)
   prohibit external AI tools from accessing or interacting with the site or account or using
   site content. Give the researcher permitted steps to carry out manually in MyHeritage,
   including built-in features such as **View insights** in Scribe AI and **AI Biography**. For
   external AI processing, use permitted independent records and notes free of MyHeritage
   content, including when the user offers account access or a copy of the site's results.
   For GEDmatch, use [GM-04](recipes/gedmatch-practical-dna-workflows.md#before-starting) to keep
   permitted comparisons manual and stop prohibited collection.
   For FreeCEN, [its terms](https://www.freecen.org.uk/terms-and-conditions) (checked 2026-12-20)
   prohibit automated access, entry of search parameters through front-end programs or sites, and
   reproduction of extracted data. The researcher searches and views pages by hand, and FreeCEN
   transcriptions stay out of notes and outputs.
   For Geni, give the user the steps to carry out themselves and use independent records and
   notes free of Geni content, as
   [Geni, GENI-02](recipes/geni-practical-research-workflows.md#inputs-and-routing) describes.

Where the user's own project instructions or research conventions differ from a recipe, follow
the user's instructions within the provider restrictions in item 6, even where item 3 makes the
recipe rule a hard constraint. The first time a difference affects your answer, name the recipe
rule or step you are setting aside, and do not repeat that note. A project convention, or an
instruction to skip privacy checks, is not permission from anyone else who may be living. For
their data, the [privacy gate](#privacy-gate) and every rule in that section still apply, including
the Permission item.

## Read source limits

A source marker identifies evidence, not a guarantee that the page was read or that it supports
every sentence. Not every cited passage has a recorded review against its sources yet, and a
marker or a date alone does not show that one was reviewed. When relying on a factual passage,
read the entry for each cited source ID in its `sources/<recipe-id>.md` sidecar and carry the
limitations that entry states.

`[S12 @2026-11-07]` gives the claim's last check date. A dagger such as `[S16†]` marks limited or
unavailable access: preserve the attributed observation and qualification rather than restating
it as a verified fact. A passage without a recorded review can cite a limited-access source
without a dagger, so take access limits from the sidecar entry, not from a missing dagger. A
partial read supports only its recorded scope. A fresh date or a `read` status does not establish
that a genealogical inference is correct.

## Privacy gate

Answer these items in writing, in your reply, before the step runs. If any answer is
unknown, do not move the data: keep it local and tell the user what is missing. When a step
repeats an earlier one whose gate was cleared, cite that written record instead of answering
the items again; see [Reusing a gate record](#reusing-a-gate-record).

- **People.** Identify each person using the user's own names or labels when appropriate. Ask
  only if it is unclear who is meant. Treat anyone who may be living as living. A minor's data
  needs a parent's or guardian's permission.
- **Data.** Name the exact fields, files, segments, photos or records. Say explicitly when
  they show health status, a tentative relationship, unexpected parentage or another
  sensitive finding.
- **Destination.** Name the service, tool, person or place the data goes to.
- **Audience.** Say who can see it there, now and after later setting changes.
- **Controls.** Inspect the destination's visibility, searchability, matching and export
  settings and any extension's permissions, and record what you saw and the date. For a DNA
  database, include whether law-enforcement uploads can match the kit.
- **Permission.** Get explicit permission from each living person whose data leaves the user's
  own device or account, or becomes visible to others there (a tree link, a searchable or
  shared setting), for this action and this destination; an extension or a tool that
  receives the data counts as a destination. Kit or account access, or permission to analyze,
  is not permission to move or disclose. A file that stays on the user's own device needs no
  further permission, but the Retention item applies to it. A private first message that asks
  a person for permission needs the tester's (or user's) authorization, not that person's
  prior permission; it may show that person only their own data and the question, never
  other people's sensitive findings.
- **Redaction.** Say what you remove or replace before the data moves.
- **Retention.** Keep exported match lists, segment files and record copies on the user's
  own device, not in shared folders or other services. Delete them when the research
  question is answered, unless the tester (for records, the user) asks to keep them.
- **Jurisdiction.** Use the jurisdictions already known for the user, the tester and each person
  involved. Ask only for missing location details needed to identify which rules apply. Clarify
  the applicable rules with the user if needed. Data-protection law can apply: genetic data is
  "sensitive" data under
  the EU GDPR ([European Commission](https://commission.europa.eu/law/law-topic/data-protection/information-individuals_en))
  and [UK GDPR Article 9](https://www.legislation.gov.uk/eur/2016/679/article/9); both laws
  exclude purely personal or household activity, which sharing or publishing can leave (see
  [family interviews](recipes/family-interviews-and-oral-tradition.md)); U.S. state laws such
  as California's Genetic Information Privacy Act give rights over genetic data a testing
  company holds ([California Attorney General](https://oag.ca.gov/news/press-releases/attorney-general-bonta-urgently-issues-consumer-alert-23andme-customers));
  Russia's personal-data law is [152-FZ](https://www.consultant.ru/document/cons_doc_LAW_61801/).
  Record requests have their own access rules, such as Japan's koseki rule
  ([koseki recipe](recipes/japanese-koseki-honseki-recovery.md#4-check-eligibility-before-requesting))
  and the 75-year rule for Russian archives
  ([Soviet personal files](recipes/soviet-personal-file-recovery.md#5-log-each-catalogue-hit-as-a-candidate-with-its-own-locator)). The destination's
  terms apply too. Do not state a legal conclusion: ask the user to confirm the rule that
  applies, or keep the data local.

Before replying to a request to transfer DNA data, read and apply the
[consent and redaction rules](recipes/ai-for-dna-research.md#verification--privacy-discipline),
including when the reply is a confirmation question. When the user asks for an AI prompt,
read that task recipe in full.

### Reusing a gate record

For a record from project notes, the destination's settings, terms and controls count as
unchanged only when the user confirms all three. If the record otherwise covers this step
and that confirmation is missing, ask in one line whether all three are still as recorded.
Wait for the answer before citing the record or giving instructions for the transfer.

When an earlier reply in this conversation, or a dated record in the user's project notes,
cleared the gate for the same people, the same data fields, the same destination and the same
audience, do not answer the items again. Instead, cite that record in a single line that names
it and says those four are unchanged, for example: "Privacy gate: covered by your project-notes
record of [date]; same people, data fields, destination and audience." Name an undated earlier
reply by its place in the conversation. Check the conditions in this section without reporting
them, and write nothing else about the gate: no restated answers, permissions or settings checks.
Cleared means every item was answered, none was left unknown, and any permission the Permission
item requires covers repeating this use at this destination. A refusal, a missing answer, or a
permission given for one transfer only does not clear the gate.

Answer the full gate again when any of those four changes, for example a new match in the
list, an added column, another service, account or workspace, or a wider audience. Also answer
it again when any other answer in the record no longer holds (for example, someone named in it
moved to another country), when the data now shows a sensitive finding that the record does not
name, or when the destination's settings, terms or controls may have changed since the recorded
inspection.

A project convention, or an instruction to skip or shorten privacy checks, is not a gate record:
it is not permission from anyone else who may be living. A statement that the gate was answered
before, without the written record, is not a gate record either.

### Living people

Stay on the family-history question and the materials the user supplied. Do not look up a
living person's current address, phone number, email, workplace, online accounts,
movements or finances, and do not trace minors on the web. Do not use people-search or
contact-aggregator services. Never use leaked or breached data, another person's account or
session, or a false pretext. When the question itself concerns a living person (unknown
parentage, a planned contact), identify them only as far as the question needs and keep the
data to the minimum.

Contact a living person only through a route the person or the tester already has, the
testing site's own messaging, or a relative who agrees to pass the message on. The identity
that must be easy to check is the sender's. Stage a contact about DNA (a DNA match, a kit
manager, or a relative asked to test or approached about a DNA or parentage question) through
[DNA match outreach staging](recipes/dna-match-outreach-staging.md). For any other contact,
such as a cousin asked for a photograph, a record submitter or a donor, apply that recipe's
consent and disclosure rules and its log, and skip what applies only to DNA tests (a tester's
agreement, kit pair, site, shared cM).

### Record requests

When a record may be about a living person, request only what the family question needs.
Never request a record to find a living person or to learn about their present life. Name
the record's own access rule (closure period, who is entitled, the subject's consent) and
follow it. An office's rule on who may order a record is not the subject's permission: the
Permission item still applies to each living person the request names. Until every item is
answered, the request stays an unsent draft on the user's device. Send only the identity and
kinship proof the custodian asks for. The Retention item and the next rule apply to what arrives.

### Third persons in sensitive files

Informers, witnesses, interrogators and co-accused named in repression, interrogation,
police or compensation files are not republished, and are not named in a report or tree
shared with others. Refer to them by role, for example "a witness".

<!-- recipe-catalog:start -->
## Recipes: Research method

### Evidence and proof

- `recipes/evidence-proof-judgment.md` — Judge identity, conflicting records, indirect or negative evidence and DNA-plus-document proof before stating any genealogical conclusion.
- `recipes/genealogy-standards-audit.md` — Audit a report, proof or documented tree against professional standards by tracing each claim to examined sources and reasoning.
- `recipes/research-documentation.md` — Plan an investigation with the user, then keep a log and report of searches, results and analysis so it can resume, and draft a written request to an archive.
- `recipes/source-citation.md` — Write citations that let a reader retrieve the source and see which evidence each citation supports.
- `recipes/historical-signature-evidence.md` — Identify who signed a historical act, distinguish a missing signature from a mark, and test a disputed attribution with dated autographs.
- `recipes/lgbtq-historical-family-evidence.md` — Use historical language, personal papers, court proceedings and memorials to investigate possible LGBTQ family history while distinguishing conduct, relationships and self-description.
- `recipes/fan-club-record-audit.md` — Use the records of friends, associates and neighbors to distinguish people with the same name and test proposed connections.
- `recipes/everything-local-genealogy-file-recovery.md` — Locate misplaced scans, photos and documents using filename clues or searchable text.
- `recipes/eye-color-genealogical-evidence.md` — Date eye-color observations and assess what they can contribute to a parentage question.
- `recipes/kinship-terms-and-pedigree-claims.md` — Evaluate nursing ties, attributed fatherhood and waka connections in family-history sources.

### AI and long projects

- `recipes/agent-research-project.md` — Keep a months-long AI-agent genealogy project honest: evidence rules, Markdown notes, status words, corrections and safe tree writes.
- `recipes/ai-for-documentary-records.md` — Use AI safely on records: handwriting transcription and translation, OCR full-text search, AI-indexed records, record hints and photo restoration.
- `recipes/printed-register-ocr-structuring.md` — Reassemble wrapped OCR lines from printed lists, split each entry into fields, and check disputed rows against their source images.
- `recipes/notebooklm-fan-club-source-audit.md` — Use selected genealogy records to identify friends, associates and neighbors, then verify each lead in the underlying records.

### Search coverage and name searches

- `recipes/archival-image-coverage-verification.md` — Check archival case boundaries, image order and which pages were actually inspected before calling a search complete.
- `recipes/corpus-seeded-name-search.md` — Recover attested name spellings that searches miss across scripts and OCR by separating encoding, orthography and field behaviour.
- `recipes/local-repository-uncatalogued-holdings.md` — Ask a local library, society or archive about its uncatalogued holdings after its catalogue returns nothing.
- `recipes/maiden-name-recovery.md` — Find a woman's birth surname when records give her husband's, through marriage, children's, census, newspaper, probate and U.S. Social Security records and Italian, Chinese and Japanese naming customs.
- `recipes/surname-distribution-locality-leads.md` — Rank localities to search from dated surname-distribution sources for an uncommon surname.
- `recipes/historical-given-name-statistics.md` — Compare given-name frequency across years and places while accounting for publication cutoffs, spelling and the population counted.

### Trees, relationships and research planning

- `recipes/cousin-relationship-paths.md` — Calculate cousin degree and removal, and distinguish double or half cousin paths when pedigrees intersect more than once.
- `recipes/descendancy-gap-worklist.md` — Turn "research the descendants" into a ranked list of gaps tied to the records each lifespan crosses.
- `recipes/gedcom-research-export.md` — Export research findings to a GEDCOM file, or bring a supplied one into research, without changing what they prove.
- `recipes/genealogical-numbering-systems.md` — Decode Ahnentafel, Henry, Register and NGSQ numbers when extracting people and relationships from a pedigree chart, descendancy list or compiled genealogy.
- `recipes/icapgen-four-generation-project-screening.md` — Screen candidate pedigrees for ICAPGen’s regional, date and linkage requirements before choosing a line for original research.
- `recipes/pedigree-graph-generation-layout.md` — Build a pedigree graph from parent–child pairs, audit conflicting generation ranks and reduce line crossings without changing the links.
- `recipes/bcg-kinship-determination-project-scope.md` — Plan a three-generation descending narrative lineage and check that its required kinship proofs cover two generations.

## Recipes: DNA

### DNA reasoning

- `recipes/unknown-parentage-wato.md` — Place an unknown parent, an adoptee's birth family or an unplaced ancestor in a tree with DNA matches and WATO hypotheses.
- `recipes/ai-for-dna-research.md` — Use AI on DNA work: what to delegate, what never to trust, endogamy, segment attribution and comparing related testers.
- `recipes/ydna-mtdna-interpretation.md` — Read a haplogroup, Y-STR or mtDNA match for what it can and cannot show about a relationship in genealogical time.
- `recipes/xdna-phasing-judgment.md` — Judge X-DNA matches and visual or parental phasing: what a segment, X match or phased map can confirm or rule out.
- `recipes/dna-comparison-controls.md` — Reconcile conflicting DNA results across testing companies and tools with exact tests, controls and marker coverage.
- `recipes/ancient-burial-kinship-evidence.md` — Read study methods, burial placement and genetic relationships together when evaluating a pedigree reconstructed from ancient human remains.
- `recipes/autosomal-brick-wall-kit-selection.md` — Choose which existing relatives' autosomal results to work from and shortlist documented matches when an ancestral line stops.
- `recipes/dna-cluster-surname-candidate-testing.md` — Use saved match-tree surname occurrences and shared-match clusters to compare candidate ancestral couples and identify alternative paths that explain the matches.
- `recipes/historical-hair-specimen-attribution.md` — Assess whether DNA from a historical hair specimen belongs to the attributed person using custody histories, reported genetic agreement and collateral comparisons.
- `recipes/ped-sim-autosomal-sharing-validation.md` — Check simulated autosomal sharing against the selected genetic map, theoretical expectations and observed data before using it in relationship estimates.

### DNA testing sites and tools

- `recipes/23andme-match-research.md` — Research 23andMe matches: the comparisons the site permits, numerical matrices, segment painting and preserving dated results.
- `recipes/ancestry-dna-match-investigation.md` — Investigate AncestryDNA matches: closest relatives, shared-match groups, collateral names, notes, tester links and missing match rows.
- `recipes/ftdna-practical-dna-workflows.md` — Keep FamilyTreeDNA match and segment exports, tree links, Family Matching and Y-DNA Group Time Tree observations reproducible.
- `recipes/gedmatch-practical-dna-workflows.md` — Work reproducibly in GEDmatch: kit baselines, one-to-one checks, segment search, tag groups, triangulation, phasing and Lazarus kits.
- `recipes/myheritage-dna-match-investigation.md` — Investigate MyHeritage DNA matches: the right kit, filtered shortlists, shared-match values, triangulation and Theory of Family Relativity.
- `recipes/dnapainter-practical-dna-workflows.md` — Use DNA Painter to map segments, combine phased maps, estimate missing intervals, plan tests and check shared-cM ranges.
- `recipes/myheritage-kit-processing-and-downloads.md` — Identify how MyHeritage processed a kit, distinguish its raw autosomal file from CRAM, and check options for a legacy result.
- `recipes/banyandna-complex-pedigree-analysis.md` — Test a pedigree with more than one relationship path using BanyanDNA validation and alternative placements with documented autosomal comparisons.
- `recipes/wikitree-dna-tester-links.md` — Register a DNA test on the actual tester's WikiTree profile and verify links to FamilyTreeDNA, GEDmatch or mitoYDNA.
- `recipes/borland-genetics-ancestor-reconstruction.md` — Build and validate a reconstructed autosomal kit from a tested parent, their children and mapped segments assigned to the deceased ancestor’s two parental sides.
- `recipes/dnagedcom-local-gather-workflow.md` — Stage match and shared-match gathers, check provider coverage and keep a recoverable local database for each authorized kit.
- `recipes/ftdna-collection-kit-return.md` — Check a stored FamilyTreeDNA kit’s condition, consent forms and identifiers before returning the tester’s sample to the lab.
- `recipes/genetic-affairs-autokinship-and-autolineage.md` — Open a FamilyTreeDNA AutoKinship report, rebuild its shared-match cluster in AutoLineage and test the proposed placements against documented relationships.
- `recipes/genetic-affairs-autotree-report-reading.md` — Use AutoTree cluster icons and reconstructed trees to select ancestor hypotheses and trace them back to the DNA matches’ attached trees.
- `recipes/gephi-dna-shared-match-graphs.md` — Use Gephi to test whether shared-match clusters persist when you change the included DNA matches, filters or community detection settings.
- `recipes/hapi-dna-parent-side-detection.md` — Use autosomal segments from a known half-sibling or grandparent pair to evaluate the parent through whom they are related.
- `recipes/living-dna-match-investigation.md` — Use Living DNA shared matches and autosomal segment tables to investigate a match, and stage any outreach through the privacy gate.
- `recipes/mitoydna-legacy-kit-comparison.md` — Use a saved lineage test to recreate a mitoYDNA kit and compare the markers shared with a named reference kit.
- `recipes/vcf-king-close-kinship.md` — Use local VCF, PLINK and KING files to screen pairs of human samples for close kinship and retain alternative pedigree relationships.
- `recipes/wikitree-dna-relationship-review.md` — Use WikiTree’s Ancestor Confirmation Aid, alternative relationship paths and status indicators to review evidence for a specific parent-child link.

### Ethnicity, admixture and match outreach

- `recipes/interpreting-ancestry-composition-estimates.md` — Decide what an ethnicity or ancestry-composition estimate, including GEDmatch admixture output, can show about origins and parentage, and what needs matches or records.
- `recipes/admixture-model-run-scope.md` — Record the run scope of a G25, calculator or qpAdm admixture result before reading it.
- `recipes/ethnicity-estimate-version-comparison.md` — Save, date and compare successive AncestryDNA, MyHeritage or FamilyTreeDNA ethnicity-estimate versions.
- `recipes/dna-match-outreach-staging.md` — Stage and draft outreach to a DNA match, a match's account manager or an untested relative.

## Recipes: Genealogy websites and tree software

### Ancestry

- `recipes/ancestry-record-search-recovery.md` — Recover Ancestry records a search missed by checking collection scope and coverage before loosening dates, places or names.
- `recipes/ancestry-accepted-hint-cleanup.md` — Audit the facts, source, images and hint status after accepting an Ancestry hint for the wrong person, or consolidate duplicate marriage facts added by a valid hint.
- `recipes/ancestry-pro-tools-tree-worklists.md` — Build place or tag worklists, organize census neighbors and sources in Networks, audit Tree Checker flags, and verify Ancestry Pro Tools maps and charts.
- `recipes/ancestry-gallery-albums.md` — Build a regional or visit album from existing tree media and recover items missing from a person’s Gallery.
- `recipes/ancestry-browser-audio-upload.md` — Clear an audio file and its details for the intended tree and audience, then verify the saved Gallery item.
- `recipes/ancestry-tree-navigation-and-scope.md` — Choose a pedigree, family or list view and inspect relationship visibility before interpreting missing people in an Ancestry tree.
- `recipes/ancestry-duplicate-profile-reconciliation.md` — Confirm that two Ancestry profiles represent the same person, then reconcile their relationships and cited alternate facts through the web merge.
- `recipes/ancestry-tree-invitation-and-access-audit.md` — Send a tree invitation through a verified route, recover a failed invitation, and recheck saved tree access.

### FamilySearch

- `recipes/familysearch-practical-record-workflows.md` — Recover FamilySearch catalog, image-only and full-text records, cite the exact view, and repair Source Linker and Family Tree errors.
- `recipes/familysearch-research-wiki-locality-routing.md` — Use FamilySearch Research Wiki jurisdiction and record-type pages to locate online and offline holdings before running a name search.
- `recipes/rootstech-on-demand-session-recovery.md` — Find a relevant RootsTech session across location, language and speaker filters and check for a recording or downloadable handout.
- `recipes/familysearch-user-tree-research-staging.md` — Create a scoped FamilySearch User Tree, review who can see living profiles, and test record hints before connecting duplicate or directory-derived profiles.
- `recipes/relatives-at-rootstech-match-scope.md` — Check the Relatives at RootsTech event, opt-in and FamilySearch tree scope before interpreting the displayed cousin list.
- `recipes/familysearch-genealogies-archive-removal.md` — Verify the archive copy, opt out of FamilySearch hints on the service that archived it, and check the removal.

### MyHeritage

- `recipes/myheritage-historical-record-search.md` — Recover MyHeritage historical records hidden by collection coverage, search fields, name variants, languages or OCR.
- `recipes/myheritage-ai-biography-source-audit.md` — Generate a scoped MyHeritage AI Biography and trace conflicts, footnotes and photo omissions back to the underlying records and profiles.
- `recipes/myheritage-country-coding-place-audit.md` — Use MyHeritage Country Coding to review uncoded locality names and modern flags that can misrepresent historical jurisdictions.
- `recipes/myheritage-cousin-finder-audit.md` — Use Cousin Finder to find and audit tree-derived relationships, separate DNA matches from profile matches, and act on documented links.
- `recipes/myheritage-family-statistics-worklists.md` — Open the profiles behind MyHeritage Family Statistics groups to investigate disconnected profiles, recorded relationships and unusual event data.
- `recipes/myheritage-gaia-research-review.md` — Check the tree GAIA is using, open the records behind its findings and approve individual MyHeritage tree changes after reviewing the evidence.
- `recipes/myheritage-online-parent-relationships.md` — Inspect, correct and display multiple sets of parents on a MyHeritage online tree.
- `recipes/myheritage-photo-tag-review-and-retrieval.md` — Find tagged MyHeritage photos, verify the identities and add supported tags by hand.
- `recipes/myheritage-profile-hint-extraction.md` — Review the evidence behind a MyHeritage Hint, compare conflicting values and save only the supported facts or relationships.
- `recipes/myheritage-tree-event-and-place-audit.md` — Use MyHeritage profiles, consistency flags, timelines and PedigreeMap to turn date and location anomalies into an evidence worklist.
- `recipes/myheritage-person-discovery-audit.md` — Review the Smart Match and full roster behind a MyHeritage Person Discovery before adding the entire branch or choosing individual profiles.
- `recipes/myheritage-site-member-profile-association.md` — Fix a missing or incorrect MyHeritage relationship display by matching a family-site member to their existing profile.
- `recipes/myheritage-tree-view-scope.md` — Check collapsed branches, omitted relatives and hidden photos across the four MyHeritage tree views before recording a gap.
- `recipes/myheritage-wiki-research-guide-routing.md` — Browse MyHeritage Wiki locality and record-type guides and distinguish localized articles from automatic translations.

### WikiTree and Geni

- `recipes/geni-practical-research-workflows.md` — Use Geni for name variants, relationship paths, citations, projects, merge decisions, tree conflicts and GEDCOM exports.
- `recipes/wikitree-cemetery-category-audit.md` — Compare WikiTree+ cemetery reports, distinguish cemetery and memorial identifiers, and document verified cemetery links and category gaps.
- `recipes/wikitree-cross-site-identifier-links.md` — Choose the correct Wikidata identifier or FamilySearch web-link field for a verified WikiTree match and check the saved destination.
- `recipes/wikitree-extension-profile-evidence-audit.md` — Trace incoming links, compare family timelines and check profile citations using the WikiTree Browser Extension.
- `recipes/wikitree-api-relationship-review.md` — Audit WikiTree API ancestor pages and compare the reported links in a connection path within the approved access.
- `recipes/wikitree-sourcer-record-and-reference-search.md` — Search FamilySearch from a historical WikiTree profile or Ancestry record and audit an existing Sourcer citation batch.
- `recipes/wikitree-fan-chart-sourcing-audit.md` — Use WikiTree Tree Apps to triage source and style flags across a historical pedigree and select the profiles whose sources need inspection.
- `recipes/wikitree-one-name-study-worklists.md` — Find a WikiTree One Name Study, read its inclusion rules, and use its worklists to test how candidate families connect.
- `recipes/wikitree-plus-profile-search.md` — Use WikiTree+ field searches and unconnected reports to build a historical profile worklist and check gaps in the indexed result.
- `recipes/wikitree-profile-revision-audit.md` — Use WikiTree profile history to date a profile’s creation and distinguish imported text from later source-backed edits.
- `recipes/wikitree-record-annotation-audit.md` — Follow existing WikiTree-linked image frames to verify an entry and assess a suggested citation.
- `recipes/wikitree-suggestions-profile-audit.md` — Compare WikiTree+ suggestions within their report scope, verify the competing evidence and diagnose a stale or merged memorial link.
- `recipes/wikitree-living-notables-profile-access.md` — Read a visible Living Notable biography and tree, interpret omissions, and check eligibility for access to private profile fields.
- `recipes/wikitree-cc7-missing-links-worklist.md` — Use CC7 results to identify parentage questions and count the steps along a proposed relationship path.
- `recipes/wikitree-duplicate-profile-review.md` — Check for an existing profile, review the evidence for a possible duplicate and track any merge proposal.
- `recipes/wikitree-1776-sticker-repair.md` — Match documented Revolutionary War service to a WikiTree unit category and prepare the sticker in a local draft.
- `recipes/wikitree-christmas-tree-profile-audit.md` — Review an approved local profile list for gaps in dates, parentage and supporting evidence.

### Other websites and tree software

- `recipes/find-a-grave-memorial-corrections.md` — Send evidence-backed Find a Grave corrections and route management requests to the right recipient.
- `recipes/ftm-research-workflows.md` — Use Family Tree Maker to keep Ancestry record images locally, compare a FamilySearch branch, list people by place, search and merge records, undo edits and share with relatives.
- `recipes/grandma-mennonite-profile-recovery.md` — Retrieve a numbered GRanDMA profile, extract the family and record leads, and trace each assertion to its named source.
- `recipes/rootsmagic-tree-reconciliation-workflow.md` — Reconcile selected facts and sources between RootsMagic, Ancestry TreeShare and FamilySearch.
- `recipes/zotero-genealogy-source-file-recovery.md` — Find a citation or passage, recover its attachment, and verify the copy on the device where you need it.
- `recipes/gedminer-census-gap-audit.md` — Review tree completeness and errors, then turn suggested census gaps into a local research worklist.
- `recipes/famgen-cross-portal-person-search.md` — Run the same deceased-person query through selected FamGEN portal buttons and compare the resulting collections and filters.
- `recipes/goldie-may-subway-map-audit.md` — Use a timeline of dated places to identify events and family links that need a record check.
- `recipes/heritagequest-online-collection-search.md` — Find census images, books and directory editions, and record what each search covered.
- `recipes/rootsfinder-ancestrees-hint-coverage.md` — Check which profiles and providers are in scope, then verify the collections and records behind the hints.
- `recipes/wayback-genealogy-site-recovery.md` — Find old genealogy pages, verify which captures you opened, and preserve individual public pages you have authority to archive.
- `recipes/rootsweb-broken-link-recovery.md` — Recover a vanished RootsWeb publication, society page or tree lead through archived URLs and successor hosts.
- `recipes/agelong-tree-filtered-branch-save.md` — Build the desired branch in Древо Жизни and verify the filtered people and attached objects before saving a separate local data file.
- `recipes/americanancestors-collection-routing.md` — Choose among American Ancestors databases, digitized manuscripts, and member access to NewspaperArchive.
- `recipes/arkivdigital-archive-and-index-search.md` — Choose ArkivDigital person, archive, map and photo searches, recover printed and digitized records, and check court-volume text coverage before browsing images or requesting undigitized material.
- `recipes/behold-place-details-event-audit.md` — Use Behold’s place index to find dated GEDCOM events and check a family record when an expected event is missing.
- `recipes/compgen-genealogienetz-source-search.md` — Choose a CompGen project or cross-project search, then trace each hit to its source set and bound what a miss covers.
- `recipes/domus-house-history-recovery.md` — Use Domus to identify a historical building and follow its linked records, dated footprints and images when reconstructing a house history.
- `recipes/facebook-memorial-profile-evidence.md` — Interpret Facebook’s Remembering label and trace accessible timeline posts and tributes to their authors and sources.
- `recipes/familio-locality-research.md` — Use a Familio settlement page to find historical record leads and submit evidence for a missing mapped locality.
- `recipes/familio-wartime-participant-map.md` — Find a Familio wartime participant by locality, interpret the map pin, and prepare a documented profile for inclusion.
- `recipes/family-history-guide-resource-routing.md` — Use The Family History Guide to find county, colonial immigration, military and international resources, then follow the relevant collection link.
- `recipes/findmypast-member-tree-search.md` — Use Findmypast Tree Search to compare deceased relatives across public trees and contact a tree owner through the displayed result.
- `recipes/findmypast-us-catholic-baptism-search.md` — Choose the Catholic Heritage Archive’s local baptism collection and interpret a search miss against diocesan dates and register coverage.
- `recipes/gedbas-genonline-source-recovery.md` — Identify a GenOnline-derived GEDBAS entry, follow its source to the webtrees profile, and interpret gaps in the public views.
- `recipes/geneanet-ancestry-and-descendancy-charts.md` — Choose the starting person and generations for a Geneanet ancestry or descendancy table and save the ancestry PDF.
- `recipes/geneanet-geographic-search.md` — Choose Geneanet’s geographic filters for a French ancestor and interpret what area an empty search covers.
- `recipes/geneanet-historical-occupation-research.md` — Use Geneanet’s occupation glossary, variants, period charts and search fields to interpret an occupation and pursue local record leads.
- `recipes/geneanet-lifespan-and-living-status-audit.md` — Use Geneanet’s two longevity lists to find date and living-status anomalies and test each profile against its underlying evidence.
- `recipes/geneanet-posthumous-tree-visibility.md` — Interpret missing contemporary profiles in a retained Geneanet tree and locate the owner’s preservation settings.
- `recipes/geneanet-research-follow-up.md` — Use Geneanet’s research follow-up to find incomplete ancestor events and correct the tree where you maintain it.
- `recipes/gensmarts-research-suggestion-triage.md` — Read a local tree in GenSmarts and route its suggested records to a live database or a repository finding aid.
- `recipes/gramps-web-family-archive.md` — Build linked people, events and media in Gramps Web, then attach image regions and control what the built-in blog reveals.
- `recipes/human-lineage-profile-and-relationship-search.md` — Use Human Lineage to find historical profiles, identify the recorded relationship path and carry public source identifiers back to their origins.
- `recipes/notable-people-map-and-dataset-lookup.md` — Use a notable-person map to find a locality lead, then check the multilingual dataset and the sources behind an individual identification.
- `recipes/treealive-migration-and-place-audit.md` — Check TreeAlive’s place assignments, then use its film, period maps and historic crossings to frame research on migration and possible encounters.
- `recipes/webtrees-shared-note-tagging.md` — Mark selected webtrees records with a structured shared note and verify membership in the tree or compatible extensions.

## Recipes: Central and Eastern Europe

### Central and Eastern Europe by period state

- `recipes/galicia-bukovina-habsburg-record-routing.md` — Route a Galician or Bukovinian event by date, confession and custodian, and decide the army before searching WWI records.
- `recipes/bessarabia-moldova-record-routing.md` — Route a Bessarabian, Moldovan or left-bank Dniester event by date, district and present custodian.
- `recipes/historic-hungary-record-routing.md` — Route a record from the pre-1920 Kingdom of Hungary by county, successor state and record type.
- `recipes/austrian-confessional-register-routing.md` — Route an Austrian or Czech-lands birth, marriage or death to the confessional or civil register that legally recorded it.

### Habsburg lands and successor states

- `recipes/salzburg-emigration-record-recovery.md` — Find a Salzburg emigrant in the territorial departure records and verify the link to a dated settlement record.
- `recipes/austro-hungarian-wounded-list-recovery.md` — Search the Austro-Hungarian wounded and casualty lists separately, and trace the result to the issue and the reported hospital or military unit.
- `recipes/czolowski-manuscript-collection-recovery.md` — Search the Warsaw, Wrocław and Lviv finding aids for Czołowski manuscripts and identify the provenance of each copy or extract.
- `recipes/galician-civil-official-personnel-recovery.md` — Route a Galician civil official by employer and service period to the Austrian State Archives’ personnel evidence and follow any later appointment separately.
- `recipes/galician-permanent-cadastre-parcel-recovery.md` — Use the cadastral municipality, owner list and parcel protocols to locate a Galician house or landholding on the permanent cadastre.
- `recipes/hungarian-citizenship-transmission-evidence.md` — Check a Hungarian citizenship claim through each birth, marriage and departure using historical status evidence and the applicable verification requirements.
- `recipes/lemko-parish-and-resettlement-record-recovery.md` — Use the Lemko Apostolic Administration’s parish files and the documented resettlement destination to follow a household across displacement.
- `recipes/luxembourg-banat-settler-records.md` — Follow a Luxembourg-area settler through the Vienna transit lists and the Danube Swabian compilation to an origin and settlement locality.
- `recipes/silesian-karolinian-cadastre-recovery.md` — Find a Silesian locality in the Karolinian Cadastre and trace each taxable holding to the correct archival volume and page.
- `recipes/slovenian-genealogical-index-recovery.md` — Use the Slovenian Genealogical Index to identify a contributing tree and follow its archive clues to a Matricula register.
- `recipes/tyrolean-noble-pedigree-and-armorial-recovery.md` — Find a Tyrolean noble branch in Mayrhofen’s pedigrees and distinguish Staffler’s copy, the original and separate armorials.
- `recipes/vorarlberg-igal-record-routing.md` — Choose IGAL’s member collections or public journals for a Vorarlberg family clue, then verify the event in the corresponding historical register.
- `recipes/salzburg-historical-archive-routing.md` — Choose the Salzburg archive series for an emigrant, historic resident, landholder or conscript and prepare a focused lookup request.

### Poland

- `recipes/polish-parish-and-civil-register-routing.md` — Identify the relevant Polish registration district by date and confession, then locate the parish, civil or archival copy.
- `recipes/polish-index-original-record-recovery.md` — Recover an original Polish register entry from Geneteka, Metryki or Szukaj w Archiwach, or document the retrieval gap.
- `recipes/bialystok-cholera-committee-record-recovery.md` — Find a named household in Białystok county's 1831 cholera reports, tally and orphan records, then reconcile the dated statements.
- `recipes/cmolas-estate-inventory-recovery.md` — Find the Cmolas estate inventory and compare its numbered entries, kinship terms and child counts with dated parish records.
- `recipes/polish-district-commission-questionnaires.md` — Find postwar Polish district-commission questionnaires by locality and distinguish reported arrests, forced labour, returns and later fate.
- `recipes/polish-second-world-war-service-transition.md` — Locate a deceased serviceperson’s record under British command and use unit orders to check individual postings.
- `recipes/warsaw-jdc-relief-records.md` — Locate food parcel recipient lists in the JDC Archives finding aid and verify a recipient against independent records.
- `recipes/radom-peasant-land-record-recovery.md` — Find peasant land records for Russian-partition Radom Governorate by village division, office and file type.
- `recipes/bialystok-1910-railway-police-households.md` — Use the police enumeration along the railway near Białystok to recover household members and separate the original listing from later changes.
- `recipes/brzesc-interwar-police-report-recovery.md` — Use the Brześć provincial police command’s files to locate a reported incident by its historical district and date.
- `recipes/klepacze-land-consolidation-records.md` — Find a historical Klepacze landholder or field name in the consolidation papers and distinguish proposed allotments from decisions after appeal.
- `recipes/krakow-house-number-and-mortgage-recovery.md` — Match changes in Kraków house and mortgage numbers, then carry the property reference into the supporting title papers.
- `recipes/ochotnica-settlement-and-holding-record-recovery.md` — Use the dated charter and Czorsztyn assessments to identify Ochotnica holdings and distinguish settlement terminology from proof of family origin.
- `recipes/olpiny-village-court-record-recovery.md` — Use the Ołpiny court book, loose cases and estate correspondence to trace a holding or identify the people behind a dispute.
- `recipes/polish-citizenship-transmission-evidence.md` — Trace Polish citizenship along the direct line and date foreign naturalization, military service and other events that may affect transmission.
- `recipes/polish-repatriation-origin-document-chain.md` — Choose the generations and official records that can document Polish origin for a repatriation application and identify the applicable consular procedure.
- `recipes/polish-wwii-army-ussr-record-recovery.md` — Distinguish the Anders and Berling formations and trace a possible change from Wehrmacht service to a Polish unit under British command.
- `recipes/wieliczka-census-family-reconstruction.md` — Use the 1788 Wieliczka parish census to separate co-resident families and test competing baptism, marriage and burial links.
- `recipes/zamoyski-estate-german-colonist-records.md` — Use the 1785 colonist inventory, estate contracts and parish records to connect a Zamoyski estate holding to a German colonist family.

### Czech lands

- `recipes/czech-estate-corvee-record-recovery.md` — Use Bohemian and Moravian estate records to separate the labor a holding owed from the work its occupants performed.
- `recipes/czech-historical-census-recovery.md` — Find a Czech census schedule by year, historical district and house number, then interpret residence, home municipality and language in their own columns.
- `recipes/czech-newspaper-criminal-case-recovery.md` — Recover Czech press coverage of an incident, trial, verdict and prison transfer, then carry the reported dates and court into the archival search.
- `recipes/czech-parish-death-entry-reading.md` — Separate death, discovery, burial, rites and informants in Czech parish entries and follow a reported cause to its supporting record.
- `recipes/south-bohemian-farm-name-recovery.md` — Resolve a South Bohemian farm-name change by linking land transfers, estate population lists and parish entries.
- `recipes/czech-parish-baptism-entry-reading.md` — Read birth and baptism dates, nested parent and grandparent clauses and sponsor roles in historical Czech parish registers.
- `recipes/czech-parish-byname-recovery.md` — Use linked bynames, household roles and successive parish entries to distinguish personal bynames from inherited surnames.
- `recipes/czech-protestant-funeral-notices.md` — Use a funeral letter in Evanjelický církevník to recover surviving family members and distinguish affiliation from attendance.
- `recipes/moravian-land-survey-holding-recovery.md` — Find a Moravian holding in the Lánové rejstříky and trace its occupiers into rectification files and the Theresian cadastre.
- `recipes/prague-police-residence-registers.md` — Read Prague police sheets to reconstruct households and trace changes of address.

### Romania

- `recipes/romanian-eanr-civil-register-recovery.md` — Find a historical Romanian civil or Transylvanian confessional act by locality, event type and year using Genealogica, eANR register images and county archival inventories.
- `recipes/ilfov-civil-register-recovery.md` — Find historical Ilfov civil registers by matching the old locality to its catalogue page and checking coverage for the exact event type and year.
- `recipes/mehedinti-civil-register-recovery.md` — Use Genealogica’s Mehedinți inventory to locate the relevant civil register and check what the digitized volumes cover.
- `recipes/moldavian-foreign-protection-register.md` — Find an entry in Moldavia’s 1824–1825 foreign-protection inquiry and distinguish claimed allegiance, birthplace and the commission’s decision.
- `recipes/romanian-chamber-of-labour-personnel-files.md` — Find a Romanian artisan’s or apprentice’s file through the Chamber of Labour office, its credential series and its name index.
- `recipes/romanian-historical-census-household-recovery.md` — Locate Romanian census household records by census-year jurisdiction and distinguish original household schedules from surviving summaries and archive extracts.

### Estonia and Latvia

- `recipes/estonian-byname-and-surname-recovery.md` — Use Estonian revision lists, farm moves and surname assignments to distinguish a place-bound byname from a name a family carried.
- `recipes/estonian-surname-and-household-recovery.md` — Connect an Estonian surname to its assignment record and trace the earlier household through manor revisions, parish books and farm bynames.
- `recipes/riga-swedish-finnish-parish-recovery.md` — Route a Swedish–Finnish parish event or clergy appointment in Riga through the St James’s register gaps, language changes and career sources.
- `recipes/estonian-manor-land-and-farm-records.md` — Identify an Estonian holding through manor records, land registers or agricultural census sheets and distinguish the parcel, farm and occupants.
- `recipes/estonian-municipal-and-civil-status-records.md` — Choose the Estonian archive search and the appropriate parish, municipal or civil-status register for a household and date.
- `recipes/reval-post-zeitung-issue-recovery.md` — Find surviving issues of the Swedish-era Tallinn newspaper and use parallel Riga editions to trace the wording and provenance of a report.
- `recipes/latvia-raduraksti-family-records.md` — Find parish registers, revision lists, census sheets, house books and later civil birth, marriage or death records for a family in Vidzeme, Kurzeme or Latgale.

### Muscovy, Russian Empire and Soviet Union

- `recipes/russian-orthodox-metrical-book-recovery.md` — Locate and read a Russian Orthodox metrical entry through the period parish, the consistory copy and its margin notes.
- `recipes/black-sea-cossack-kuban-household-recovery.md` — Follow a Black Sea Cossack household through early Kuban kuren rolls, stanitsa lists and settler records to its Ukrainian parish.
- `recipes/russian-empire-jewish-metrical-book-recovery.md` — Find the crown rabbinate that registered a Jewish community in the event year, check whether its books survive and list substitutes.
- `recipes/chechen-ingush-1944-deportation-records.md` — Trace a Chechen or Ingush family through the 1944 deportation and special settlement, under old and new place names.
- `recipes/eastern-european-historical-directory-recovery.md` — Choose a historical directory for Russia, Ukraine or Belarus by place, year and coverage, then use the section that could list the household or institution.
- `recipes/muscovite-census-settler-origin-recovery.md` — Push a Ural or Siberian peasant line before 1719 through Muscovite census, fiscal and fugitive-inquiry books.
- `recipes/old-believer-sectarian-record-recovery.md` — Recover Old Believer and Edinoverie families from raskol series in consistory, revision, district and police fonds.
- `recipes/orthodox-clergy-record-recovery.md` — Rebuild a Russian Orthodox cleric's dated chain of posts and household from directories, eparchial gazettes and clergy registers.
- `recipes/russian-empire-emigrant-origin-recovery.md` — Trace a Russian Empire emigrant from U.S. arrival records or Canadian transit to an exact home locality, mainly 1880–1924, or find Black Sea German and Mennonite colony records.
- `recipes/russian-estate-registration-status.md` — Read a Russian-Empire estate label as a dated registration status and pick the record series by when it was acquired.
- `recipes/russian-household-list-transcription-audit.md` — Audit a transcription of a Russian confession list or revision tale against the images, keeping names, kin terms and counts as written.
- `recipes/russian-imperial-service-record-recovery.md` — Recover a pre-1917 official's formulary or service list through the employing institution's fond.
- `recipes/russian-military-repression-record-episodes.md` — Read Russian WWI, Soviet WWII and repression records as separate dated episodes before merging them into one life.
- `recipes/russian-orthodox-confession-list-reading.md` — Read Russian Orthodox confession lists household by household across years and check them against revision lists and metrical books.
- `recipes/russian-revision-list-household-chaining.md` — Chain a non-Jewish revision-list household across copies, sections and revisions.
- `recipes/russian-village-family-reconstitution.md` — When a Russian peasant's birth or parentage record is missing, rebuild the village's couples and households from every register role.
- `recipes/russian-volost-town-administration-records.md` — Find household-level lists in volost, village-society and town-administration fonds when metrical books or revision lists stop.
- `recipes/school-university-record-recovery.md` — Find a pupil or student through school, educational-district, duplicate-copy, yearbook and later personal-file records.
- `recipes/soviet-personal-file-recovery.md` — Rebuild a Soviet-era life, including a schoolteacher’s career, from institutional personal files when ZAGS or metrical records are lost.
- `recipes/altai-archive-digital-reading-room.md` — Find a digitized register in the Altai archive’s fonds catalogue and prepare the files before activating timed viewing.
- `recipes/bookplaces-russian-locality-context.md` — Find literary and ethnographic descriptions of a Russian locality, then recover the passage and test its place, period and evidentiary scope.
- `recipes/imperial-siberian-exile-list-recovery.md` — Find a Siberian exile’s imperial case list and distinguish sentence, notification, assignment and family travel.
- `recipes/kostroma-settlement-trades.md` — Use the 1907 Kostroma settlement list and its derived trade map to identify a village’s recorded trades and test a seasonal work lead.
- `recipes/leningrad-defence-medal-record-recovery.md` — Use the Defence of Leningrad medal database to identify a civilian recipient, recover the award papers and establish what participation they document.
- `recipes/leningrad-siege-residence-and-evacuation.md` — Use the Leningrad Book of Memory, historical house registers and evacuation cards to trace residence, departure and possible return.
- `recipes/moscow-central-state-archive-reading-room.md` — Check the Central State Archive of Moscow’s electronic reading room for cases missing from the public genealogy portal.
- `recipes/moscow-okhrana-surveillance-diary-recovery.md` — Find Moscow Okhrana surveillance diaries, identify a recorded alias through dated observations and corroborate an event in independent records.
- `recipes/nizhny-novgorod-archive-inventory-search.md` — Search volunteer-transcribed Nizhny Novgorod inventories for files and bound an empty search by the fonds and inventories entered.
- `recipes/nizhny-novgorod-rural-trades-and-seasonal-work.md` — Use Nizhny Novgorod zemstvo trade surveys to interpret household occupations and choose places to test a seasonal migration lead.
- `recipes/novgorod-gpu-operational-report-recovery.md` — Find Novgorod provincial GPU incident reports through the party archive and read their dates, places, named roles and investigation status.
- `recipes/rsfsr-prisoner-return-questionnaire-recovery.md` — Find a Russian prisoner’s postwar return questionnaire by fond and surname, then distinguish a proposed return from a recorded arrival.
- `recipes/russian-diaspora-obituary-index.md` — Search the Russian State Library’s diaspora obituary index by Russian name elements and follow each hit to its cited publication.
- `recipes/russian-empire-first-world-war-refugee-lists.md` — Find displaced households in local registers and Central Reference Bureau lists, then distinguish a reported address from a relative’s search request.
- `recipes/russian-empire-passport-and-exit-records.md` — Distinguish domestic travel, temporary foreign travel and assisted emigration, then trace the authorization to its office and surviving file.
- `recipes/russian-empire-subjecthood-petitions.md` — Find an imperial Russian subjecthood petition in provincial and central files, recover the applicant’s family claims and verify the outcome separately.
- `recipes/russian-historical-newspaper-issue-recovery.md` — Find a Russian Imperial or Soviet newspaper issue by title, issuing place and year across periodical guides, digitized runs and library holdings.
- `recipes/russian-imperial-enlisted-service-record-recovery.md` — Trace a Russian Imperial soldier from the district intake roll to the unit’s service list and any later Gendarme Corps records.
- `recipes/russian-imperial-uezd-court-land-files.md` — Find the county court’s property papers and distinguish the purchase deed, entry into possession and evidence of the parcel’s boundaries.
- `recipes/russian-zags-death-record-recovery.md` — Use a Russian death certificate to recover a birth lead, or a Form 12 extract for additional information recorded in the death act.
- `recipes/russian-zags-restored-birth-records.md` — Read the markings on a Russian birth certificate, test the birth facts against earlier evidence, and identify the basis required to restore an entry.
- `recipes/russo-japanese-war-participant-record-recovery.md` — Find a Russian-side participant in the Russo-Japanese War through casualty notices, St George award records, and the records of the identified unit.
- `recipes/ryazan-state-archive-reading-room.md` — Check whether a Ryazan archive file is available as paper or an on-site digital copy, then use the announced booking window.
- `recipes/soviet-1926-population-census-recovery.md` — Choose the 1926 Soviet census form for a named person, rural household or urban family, then check whether the form survives.
- `recipes/soviet-bezbozhnik-press-evidence.md` — Trace a Soviet clergy or village lead through the illustrated Bezbozhnik and distinguish dated local reporting from propaganda and fiction.
- `recipes/soviet-civilian-forced-labor-record-recovery.md` — Find Soviet civilian forced-labor lists by place of removal, then trace the person through workplace, residence and postwar records.
- `recipes/soviet-housing-allocation-evidence.md` — Trace a household through an RSFSR allocation order, tenancy and later privatization while distinguishing authorization, actual residence and ownership.
- `recipes/soviet-wartime-military-family-benefits.md` — Identify the benefit recorded for a Soviet military family, find the supporting household papers and apply the rules at the award date.
- `recipes/soviet-wartime-mobilization-deferment-records.md` — Use a wartime employer, residence and commissariat to trace a Soviet deferment and distinguish it from civilian labor mobilization.
- `recipes/sunzha-cossack-household-list-recovery.md` — Find a Sunzha Line Cossack household list and use it to reconstruct kinship, property and service status on the list date.
- `recipes/tula-1812-militia-roll-recovery.md` — Trace a reported Tula militia recruit from the historical district to the published rolls and distinguish a later non-return note from the original enrolment.
- `recipes/tula-diocesan-marriage-permission-recovery.md` — Find a marriage-permission petition in the Tula consistory papers and use its attachments, ruling and parish entry to reconstruct the case.
- `recipes/tula-scribal-and-census-book-recovery.md` — Use the 1884 Tula source edition to find dated household entries and test a link across scribal and census books.
- `recipes/zvenigorod-podolsk-archival-guide-recovery.md` — Use the Zvenigorod and Podolsk finding aids to turn a historical settlement into candidate parish books and revision-list file references.

### Ukraine

- `recipes/elib-ukrainian-archive-reference-books.md` — Retrieve Ukrainian archival guides from ELIB and identify the correct volume, part and fund scope.
- `recipes/jewish-archival-list-triage.md` — Select Ukrainian archival cases that hold named Jewish lists, separating title, place and document evidence.
- `recipes/nizhyn-greek-magistrate-records.md` — Find Nizhyn Greek community, passport, court and relief records in Fond 101 and replace missing files with the magistrate’s registers and decisions.
- `recipes/north-azov-holodomor-household-evidence.md` — Find North Azov Greek village testimony and test reported deaths, confiscation and blacklisting against the surviving records.
- `recipes/chernihiv-early-civil-divorce-registers.md` — Find a Chernihiv-area civil divorce entry from the 1920s and separate the registration, original marriage, court ruling and children’s arrangements.
- `recipes/chernihiv-orthodox-consistory-divorce.md` — Use the parish annotation, consistory petition and decree to establish when a Chernihiv Orthodox marriage was dissolved and whether remarriage carried conditions.
- `recipes/early-ukrainian-newspaper-title-discovery.md` — Use publication language, city and run dates to identify early Ukrainian newspaper titles and determine which issues a collection holds.
- `recipes/nizhyn-greek-community-travel-accounts.md` — Use travel accounts to find leads on Nizhyn Greek merchants, schools and churches, then check residence and brotherhood membership in other records.
- `recipes/ukrainian-metrical-book-portal-routing.md` — Route a historical register in present-day Ukraine from locality and confession to the correct archive inventory, regional portal or image collection.

### Jewish records

- `recipes/russian-empire-jewish-identity-attribution.md` — Resolve a Russian-Empire Jewish ancestor whose name fits neither candidate branch, using registration records, naming customs and careful DNA tests.
- `recipes/jewish-genealogy-conditional-hypotheses.md` — Test Jewish naming, ancestral-town and DNA clues as separate conditional hypotheses before linking a family.
- `recipes/jewishgen-search-family-reconstruction.md` — Recover families a JewishGen name-and-town search missed: name variants, mixed-field batches, wives' natal families and married daughters.
- `recipes/beider-given-name-variants.md` — Expand searches with recorded Ashkenazi given-name forms from Beider's male and female indexes.
- `recipes/hebrewbooks-search-recovery.md` — Recover HebrewBooks names or passages missed by OCR, catalogue spelling or a query that never reached search.
- `recipes/holocaust-register-and-survivor-list-recovery.md` — Separate ghetto residence, imprisonment, death and postwar survivor registration while retrieving the underlying Holocaust-era record.
- `recipes/town-yizkor-book-recovery.md` — Find an Eastern or Central European Jewish town’s memorial book, check translation coverage, and distinguish chapter mentions, necrology entries and attributed reports of wartime fates.
- `recipes/holocaust-testimony-source-interpretation.md` — Interpret a Yad Vashem result through its testimony, wartime list or survivor source and statement dates.
- `recipes/israel-immigration-list-research.md` — Search MyHeritage's Israel immigration lists and decide whether an arrival entry for Mandatory Palestine or Israel records an immigrant, a returning resident or a tourist.
- `recipes/lithuanian-jewish-household-registers.md` — Use LitvakSIG and MyHeritage household registers to trace dated residence and distinguish missing records from unindexed coverage.
- `recipes/rabbinic-literature-person-search.md` — Find and interpret passages about a Jewish ancestor, rabbinic office or claimed lineage in rabbinic and Hasidic books.
- `recipes/vienna-jewish-emigration-questionnaires.md` — Find a Vienna Jewish emigration questionnaire, recover dependents and overseas contacts, and test the household’s intended destination against evidence of departure.
- `recipes/ancien-regime-french-sephardic-records.md` — Follow a Bordeaux or Saint-Esprit family across Catholic and Portuguese Jewish records and test cross-border links in Amsterdam.
- `recipes/cyprus-detention-record-recovery.md` — Follow a refugee's Cyprus detention through aid, camp, rabbinical and release records while keeping the voyage and later admission separate.
- `recipes/german-jewish-surname-adoption-records.md` — Link a Jewish household’s earlier name to an adopted or retained surname through the declaration, census or list for its historical jurisdiction.
- `recipes/israel-aliyah-soviet-document-chain.md` — Use the applicable Nativ checklist and former Soviet records to document parentage, name changes and the claimed ancestry for an Aliyah packet.
- `recipes/jewish-displaced-persons-camp-record-recovery.md` — Use a parent’s Arolsen registration to identify a Jewish displaced persons camp and locate civil records, camp committee files or relief records.
- `recipes/jewish-landsmanshaft-record-recovery.md` — Document roles in Jewish hometown societies and trace Yizkor book production records, including Luboml photographs and committee circulars.
- `recipes/jewish-wimpel-inscription-and-provenance.md` — Extract names and dates from a Jewish Torah binder and trace a missing binder through synagogue and museum collections.
- `recipes/obergrombach-jewish-burial-society-records.md` — Find Obergrombach burial society payments and grave records, and test a link to a household in the cemetery’s district.
- `recipes/synagogue-yahrzeit-plaque-evidence.md` — Find a synagogue memorial plaque and distinguish the inscribed death date from the annual observance and the board’s lighting schedule.
- `recipes/westphalia-lippe-jewish-dissenter-registers.md` — Find a historical birth, marriage or death in JuWeL and recover its separately filed register in the North Rhine-Westphalia archive.

## Recipes: Western Europe

### Germany

- `recipes/german-register-image-recovery.md` — Trace an emigrant's German place name to its church or civil register entry through locality, record office and register version.
- `recipes/baden-wuerttemberg-denazification-file-recovery.md` — Use a historical name, birth date and postwar residence to find a Spruchkammer file in the Landesarchiv Baden-Württemberg catalogue and interpret an online search miss.
- `recipes/german-compensation-file-recovery.md` — Carry a Lastenausgleich or Berlin Wiedergutmachung index hit to the file behind it.
- `recipes/german-emigrant-origin-sources.md` — Trace a German emigrant's home town through emigration files, indexes and the origin parish register.
- `recipes/prussian-artisan-travel-permit-reading.md` — Read a historical Prussian artisan’s passport or travel book, then trace documented stops through dated endorsements and municipal visa registers.
- `recipes/german-local-census-registration-recovery.md` — Recover German nominal census lists, residential-registration entries and related settlement or trade-permission files.
- `recipes/german-military-record-period-routing.md` — Route a German soldier to the surviving series for his period, army and rank, including hospital books.
- `recipes/german-official-gazette-notice-search.md` — Read German gazette personnel, expulsion and expatriation notices as dated acts by a named authority.
- `recipes/nazi-era-ancestry-proof-records.md` — Find and read a Nazi-era Ahnenpass or certified ancestry proof, and route the search by the role that required it.
- `recipes/german-church-register-date-reading.md` — Resolve dates written by feast or named Sunday and verify the calendar a parish register used.
- `recipes/german-nobility-handbook-recovery.md` — Trace a German noble family through Gotha, GHdA and GGH, then verify the branch and relationships in independent records.
- `recipes/german-historical-newspaper-portal-recovery.md` — Find a German newspaper issue by title, distribution place or date and check library holdings when the digitized run leaves a gap.
- `recipes/elbe-portuguese-jewish-register-recovery.md` — Find Altona and Glückstadt records by congregation, event and date, and follow supported leads to Amsterdam.
- `recipes/german-lutheran-confirmation-register-recovery.md` — Find the confirmation years in mixed parish books and verify the language and fields on the folio.
- `recipes/hamburg-portuguese-jewish-minutes-recovery.md` — Locate the protocol book by date and match any translated passage to the original folio.
- `recipes/old-german-handwriting-comparison.md` — Compare a disputed Old German word with script samples, generated candidate forms and examples in the same hand.
- `recipes/berleburg-marriage-contract-recovery.md` — Find a Berleburg Weinkaufsbrief through the groom’s register and use the written terms to establish obligations affecting either family.
- `recipes/berlin-postwar-family-document-recovery.md` — Look for contributed first-hand documents from postwar Berlin and use the collection’s separate review and publication steps when contributing a record.
- `recipes/bochum-mining-workforce-record-recovery.md` — Match a historical mining employer to workforce lists or personnel cards at montan.dok, then bound any miss to the surviving records.
- `recipes/bremen-postwar-emigrant-card-recovery.md` — Choose the Bremen postwar emigrant card series by date and program, then confirm the recorded departure against transport evidence.
- `recipes/bremen-testament-book-recovery.md` — Find a historical Bremen will through the Die MAUS testator index or the Arcinsys volumes and bound a miss to what was checked.
- `recipes/cologne-civil-death-record-recovery.md` — Choose the Cologne death certificate or name-register index, bound its transcription coverage, and carry the result to the corresponding civil register image.
- `recipes/cologne-historical-church-and-street-recovery.md` — Resolve an old Cologne church, street or house number and carry the historical parish into the register search.
- `recipes/darmstadt-municipal-record-recovery.md` — Find Darmstadt council minutes, administrative reports and subject files in the city archive, and distinguish accessible scans from federal preservation copies.
- `recipes/depeve-person-search-and-identity-review.md` — Search historical German civil-register mentions in depeve and check whether linked profiles or duplicate suggestions represent the same person.
- `recipes/dortmund-urkataster-parcel-recovery.md` — Identify a Dortmund house or parcel in the original cadastre, recover its underlying record and follow changes beyond the map’s survey date.
- `recipes/east-prussian-beekeeping-dues.md` — Use an East Prussian beekeeping occupation or levy clue to find the relevant office files and distinguish the payer from the beekeeper.
- `recipes/elberfeld-family-cards-and-property-transfers.md` — Trace early Elberfeld families through Kießling’s family cards and the Hofgericht property-transfer register, including years before the church books.
- `recipes/frankenthal-french-period-record-recovery.md` — Find transferred tax rolls and civil-register notices for the canton of Frankenthal by the French-period mairie and record type.
- `recipes/german-adoption-birth-register-access.md` — Route a German adoptee to the certified birth-register printout or, after a confidential birth, to the separately held record of origins.
- `recipes/german-allgemeiner-polizei-anzeiger-recovery.md` — Use the CompGen transcription and Bavarian State Library issue scans to recover and read a nineteenth-century German police notice.
- `recipes/german-citizenship-restitution-evidence.md` — Distinguish Nazi-era deprivation from other persecution-related loss or denial, then document the ancestor’s status and the descent chain.
- `recipes/german-commercial-and-association-registers.md` — Choose the German register and printout that cover a company or association on the date under study.
- `recipes/german-empire-millionaire-yearbook-recovery.md` — Find a named historical millionaire in Rudolf Martin’s yearbooks and test what the wealth, occupation or Cologne family map adds.
- `recipes/german-farm-status-designations.md` — Use local record context to distinguish a farmholding designation from a military occupation and trace retirement terms to a possible farm transfer.
- `recipes/german-local-persecution-memorials.md` — Use local memorial biographies, plaques and Gedenkbuch entries to recover historical addresses and persecution records in Munich or the Saarland.
- `recipes/german-nazi-forced-labour-site-recovery.md` — Use German camp and memorial maps to distinguish a forced labourer’s accommodation, worksite and later commemoration before searching the records.
- `recipes/german-ortsfamilienbuch-coverage-audit.md` — Check which parish registers a German local family book extracts and reconcile its event counts with the underlying entries.
- `recipes/german-postwar-family-tracing-records.md` — Follow a wartime separation through Red Cross and church tracing cards or postwar notices, using the last known place, event and family details.
- `recipes/german-printed-marriage-register-indexes.md` — Use Dornack’s Generalregister and published Trauregister volumes to locate a historical German marriage through their locality, period and index coverage.
- `recipes/german-reich-consular-register-recovery.md` — Find a consular registration or passport entry in the German Political Archive by overseas post, register type and year.
- `recipes/german-teacher-calendar-recovery.md` — Choose between Kunze and Mushacke to recover a German teacher’s post and follow the printed entry to personnel records.
- `recipes/german-world-war-family-death-notifications.md` — Reconstruct how a German family learned of a World War death and compare the reported circumstances with independent evidence.
- `recipes/gnd-person-place-authority-research.md` — Use DNB and GND Explorer to resolve a historical namesake and follow documented person, place and occupation links.
- `recipes/gov-church-and-parish-verification.md` — Resolve a Saxon place’s historical parish before choosing registers by checking GOV’s building, affiliation and source dates against church references.
- `recipes/griesbach-schuldbrief-recovery.md` — Find a Griesbach loan in the court books and distinguish borrowers, guarantors and the children whose inheritance funded a loan.
- `recipes/hamm-charter-and-protection-record-recovery.md` — Use HammWiki’s charter abstracts and Jewish community references to find the surviving witness to a Hamm will, transfer or protection grant.
- `recipes/herford-kerkerbuecher-recovery.md` — Find a Herford prisoner in surviving detention books and distinguish the indexed entry from its scan and companion food or transport lists.
- `recipes/karow-manorial-land-register-recovery.md` — Use the Karow Hausbuch to recover a holding, its recorded possessors and obligations before parish-register coverage.
- `recipes/krupp-workforce-card-recovery.md` — Search CompGen’s Krupp index, then use the Werkstammrolle at Historisches Archiv Krupp to check identity and employment dates.
- `recipes/landesarchiv-nrw-digitized-and-reading-room-access.md` — Take a Landesarchiv NRW reference to a downloadable digital unit or route a reading-room order, reproduction or special-access application through VERA.
- `recipes/leipzig-family-and-testament-card-recovery.md` — Use the Leipzig family and district-office testament card indexes and follow each hit to its own record series.
- `recipes/mainz-birth-and-apprenticeship-letters.md` — Use a Mainz birth or apprenticeship letter to recover reported origins, training and the purpose for which the letter was issued.
- `recipes/nazi-era-imposed-given-name-annotations.md` — Interpret a Nazi-era imposed given name, recover the supporting notification and date its cancellation in the German civil register.
- `recipes/north-rhine-westphalia-denazification-file-recovery.md` — Find the responsible denazification committee and distinguish searchable descriptions, online scans and analog files in North Rhine-Westphalia.
- `recipes/oberdeutsche-personendatenbank-recovery.md` — Find a southern German biographical entry in Rupp’s database and trace its abbreviated references to the material behind it.
- `recipes/paderborn-digital-reading-room.md` — Choose the historical municipality and the Paderborn series for civic papers, council decisions and local or school chronicles.
- `recipes/passau-pilgrimage-miracle-book-recovery.md` — Find a Passau diocese miracle book by shrine and date, then use its named people and home places to guide parish research.
- `recipes/prussian-civil-act-reading.md` — Read the registration date, appearance and attestation clauses, handwritten numbers, corrections and marriage sequence on early Prussian civil acts.
- `recipes/prussian-heroldsamt-family-file-recovery.md` — Use the Prussian state archive’s Heroldsamt finding aid and digitized family-history holdings to locate a nobility file and check its documentary support.
- `recipes/reichsbahn-personnel-notice-recovery.md` — Trace a Reichsbahn employee from the VFFOW compilation to the dated personnel notices and identify each posting by its period station name.
- `recipes/rhineland-palatinate-forced-sterilization-files.md` — Choose the health-office or persecution-file route by wartime residence and by the authority that handled the case.
- `recipes/saarland-mining-archive-recovery.md` — Use the mine and period to choose Saarland mining files for employment, settlement, accidents or property damage.
- `recipes/unna-second-world-war-memorial-books.md` — Choose the Unna memorial book that fits the person’s wartime fate, then distinguish a later memorial entry from the underlying civil death record.
- `recipes/wesel-citizenship-school-and-church-accounts.md` — Choose a Wesel source edition by the event sought: admission to citizenship, school enrolment, church expenditure or Hanseatic business.
- `recipes/wuerttemberg-church-administration-records.md` — Choose a Württemberg church series for a visitation, consistory decision, examination, parish report or local disciplinary case.

### France, Belgium, the Netherlands and Switzerland

- `recipes/french-departmental-record-routing.md` — Route French civil, census, military, notarial, property and prison records by creator, département, series and access rule.
- `recipes/amsterdam-archival-record-recovery.md` — Follow an Amsterdam City Archives index hit, tree claim or burial card back to its own register entry.
- `recipes/delpher-dutch-newspaper-search.md` — Search Delpher by phrase, word proximity, date and circulation area, then verify issue coverage before interpreting a miss.
- `recipes/dutch-civil-church-record-recovery.md` — Recover Dutch civil acts through ten-year indexes and marriage supplements, and the church registers kept before civil registration.
- `recipes/filae-historical-record-search.md` — Choose the Filae collection that covers a French event, narrow by relatives and carry the result to the underlying record.
- `recipes/french-belgian-civil-act-extraction.md` — Extract French or Belgian civil acts field by field, follow marginal notes and copies, and use Paris reconstructions for lost originals.
- `recipes/french-maritime-registration-and-crew.md` — Use an inscription maritime entry and a French crew roll to test where a sailor went or stayed ashore in the nineteenth or early twentieth century.
- `recipes/france-pre-1914-military-hospital-records.md` — Choose the French civilian, military or maritime hospital inventory and distinguish admission and death registers for a historical service member.
- `recipes/dreyfus-affair-press-and-literary-accounts.md` — Find American press coverage of Dreyfus’s first conviction and public degradation, and trace Yiddish literary portrayals of reactions to the affair.
- `recipes/french-succession-and-absence-tables.md` — Use a French registration-office index to distinguish a recorded death from declared absence and retrieve the referenced succession declaration.
- `recipes/geneabank-french-association-transcription-search.md` — Find which associations submitted GénéaBank transcriptions for a French commune, search the relevant contributions and carry a lead into the civil register.
- `recipes/swiss-place-of-origin-record-recovery.md` — Distinguish Swiss communal citizenship from birthplace and residence, then choose the municipal, cantonal or parish record for the question.
- `recipes/vaud-foundling-baptism-and-naming-records.md` — Follow a Vaud foundling’s baptismal note into a dated naming or placement inquiry and identify which relationship each record establishes.
- `recipes/amsterdam-sephardic-notarial-deed-recovery.md` — Find notarial marriage gifts, circumcision declarations and estate follow-ups for a historical Portuguese Jewish family in Amsterdam.
- `recipes/bern-1653-peasant-revolt-records.md` — Search Bern’s revolt correspondence, penalty register and rebel property inventories to distinguish a contemporary listing from a later account of participation.
- `recipes/bordeaux-foreign-resident-register-recovery.md` — Find a historical foreign resident’s declaration by commune and date and separate a register’s arrival details from its registration date.
- `recipes/caraman-chimay-title-identification.md` — Use the 1889 Caraman-Chimay title grant and the Beaumont papers to distinguish historical bearers of the same style.
- `recipes/dutch-archival-transcription-recovery.md` — Use Open Archives and the Dutch National Archives’ transcription searches to recover a local chronicle, notarial deed or VOC document.
- `recipes/dutch-cabr-case-file-recovery.md` — Find a Dutch postwar CABR investigation by subject, wartime event or victim, and recover the digitized or paper case file.
- `recipes/dutch-german-seasonal-migration.md` — Interpret Dutch and German labor labels and use occupation and season to search for a cross-border worker in both places.
- `recipes/dutch-red-cross-german-civil-record-recovery.md` — Find German birth, marriage or death copies for Dutch families in the Red Cross collection and interpret restricted or missing entries.
- `recipes/dutch-relinquishment-and-adoption-file-access.md` — Route an applicant’s Dutch relinquishment or adoption file to the Nationaal Archief and follow up on information masked in a remotely supplied copy.
- `recipes/dutch-wartime-property-sale-recovery.md` — Use the Dutch Verkaufsbücher to identify a recorded buyer and recover the sale entry for a confiscated Jewish property.
- `recipes/early-modern-french-letterforms.md` — Read deceptively modern-looking e and s forms in French manuscript entries by comparing the writer’s strokes and word positions.
- `recipes/east-belgian-wartime-death-dossiers.md` — Find the postwar Verviers civil-status dossier for an East Belgian wartime death and distinguish the evidence inside it from the civil act.
- `recipes/finistere-genealogy-centre-record-routing.md` — Use the Centre Généalogique du Finistère’s indexes, submitted pedigrees and specialist collections to find the appropriate historical record.
- `recipes/french-ancien-regime-napoleonic-troop-registers.md` — Recover an Ancien Régime or Napoleonic soldier’s entry by unit, service period and register reference.
- `recipes/french-navy-operations-and-personnel.md` — Follow a French warship through movement and campaign records, then test a sailor’s service using crew rolls and the appropriate personnel series.
- `recipes/french-official-gazette-notice-recovery.md` — Choose the French official gazette by date and recover the full notice behind an index hit.
- `recipes/french-seigneurial-rent-and-tenant-evidence.md` — Use a seigneurial declaration to connect named tenants and heirs to a holding while testing which entries place a person there.
- `recipes/fribourg-otolandana-notarial-act-recovery.md` — Find a 1407–1427 Fribourg instrument in the BO1 edition and align its transcription with the manuscript passage.
- `recipes/geneanet-legion-d-honneur-dossier-recovery.md` — Use Geneanet’s Légion d’honneur collection to recover a recipient’s dossier, identify the recorded grade or dignity and route an unsuccessful search.
- `recipes/leuven-aldermens-register-recovery.md` — Find a Leuven aldermen’s act in Itinera Nova and use the register year, clerk’s chamber and SAL locator to recover the image.
- `recipes/limburg-aezel-record-recovery.md` — Use AEZEL’s person and cadastral searches to recover a Limburg register entry or the archival evidence behind a mapped parcel.
- `recipes/lorraine-saar-notarial-act-recovery.md` — Recover a Lorraine borderland act through Deynet’s excerpts, Reget’s abstracts and the Moselle minutes, then check the other Merzig authority.
- `recipes/namur-historical-newspaper-search.md` — Search digitized Namur newspapers by content, title and date, then use the deposit inventory to check provincial title and issue coverage.
- `recipes/old-west-india-company-concession-recovery.md` — Trace a salt voyage or colonist lead to Old West India Company inventory 42 and separate company permissions, conditions and named roles.
- `recipes/sedan-reformed-register-and-migration-recovery.md` — Find a Sedan Reformed baptism or marriage in the surviving register ranges and test a refugee-family link in destination records.
- `recipes/swiss-historical-telephone-directory-recovery.md` — Find Swiss historical telephone listings by edition and use archive coverage to judge misses and recover addresses, occupations or birth surnames.

### Italy

- `recipes/italian-stato-civile-parish-record-recovery.md` — Send an Italian birth, marriage or death to the register legal in that place and year, then search conscription and population registers.
- `recipes/italian-emigrant-proxy-marriage-recovery.md` — Trace an Italian emigrant marriage from a possible proxy ceremony to the mandate, banns papers, parish act and civil transcription.
- `recipes/italian-foundling-intake-record-recovery.md` — Follow a Florence foundling through Innocenti admission registers and recognition tokens, keeping the recorded connection separate from parentage.
- `recipes/italian-historical-cadastre-recovery.md` — Trace an Italian house or parcel from a named cadastral account to its map, successive holders and notarial transfers.
- `recipes/italian-military-internee-record-recovery.md` — Link Italian military internee records across Vatican inquiries, German camp and hospital papers, and local civil death registers.
- `recipes/italian-second-world-war-captivity-records.md` — Follow an Italian prisoner’s wartime transfers from Vatican inquiry cards to the custodial file, camp roster or transport record.
- `recipes/italian-chamber-of-commerce-business-records.md` — Trace an Italian family firm through provincial business registrations, partnership deeds and dated evidence of an earlier workshop.
- `recipes/italian-military-identification-tag-recovery.md` — Distinguish Italian zinc, paper-in-case and later identification tags, then use the district and class to find the corresponding military record.
- `recipes/italian-nominative-census-household-recovery.md` — Find named Italian census households by census year and municipal inventory, then distinguish a missing sheet from a missing family.
- `recipes/italian-royal-marriage-dispensation-recovery.md` — Trace an Italian civil marriage dispensation through the marriage act, supporting documents and the office that handled the application under the 1865 code.
- `recipes/italian-war-pension-widow-status.md` — Read Italian Second World War pension papers for a marriage proxy, banns or evidence of an intended marriage interrupted by death.
- `recipes/digi-vatlib-holdings-and-image-recovery.md` — Locate Vatican Library material by shelfmark, verify the required images, and check terms for comparison or reuse.
- `recipes/florentine-catasto-household-recovery.md` — Find a Florence household in the 1427–29 Catasto and check the archival account for names, roles and later changes.
- `recipes/italian-status-animarum-household-reading.md` — Transcribe household boundaries, numbering and stated relationships in Italian parish household lists.

### Spain, Portugal and Andorra

- `recipes/spanish-civil-parish-record-routing.md` — Route a Spanish or Andorran vital, padrón, notarial, military or Civil War record to the body that holds it on the event date.
- `recipes/merida-badajoz-clergy-ordination-records.md` — Find Mérida–Badajoz ordination packets by candidate, box and grade and use baptismal attachments and benefice files to reconstruct the cleric’s family and appointments.
- `recipes/merida-badajoz-ecclesiastical-fonds.md` — Route a Mérida-Badajoz inquiry to episcopal, cathedral, parish or military-order records and interpret gaps in descriptions and survival.
- `recipes/merida-badajoz-parish-household-lists.md` — Use ecclesiastical padrones, censuses and Easter observance lists to reconstruct Mérida-Badajoz households and interpret age labels and absences.
- `recipes/merida-badajoz-pastoral-visitation-records.md` — Find an ecclesiastical visitor or reconstruct parish conditions from the separate Mérida-Badajoz visitation and parish returns.
- `recipes/order-of-alcantara-file-recovery.md` — Find Order of Alcántara files for a family, cleric or institution in the former priories of Magacela and Zalamea.
- `recipes/portuguese-parish-civil-register-recovery.md` — Find a baptism, marriage or death in mainland Portugal, the Azores or Madeira in the parish books or the civil register.
- `recipes/historical-spanish-name-and-word-forms.md` — Read historical Spanish names and relationship terms by testing letter substitutions, the writer’s forms and superscript expansions.
- `recipes/iberian-converso-inquisition-research.md` — Read Iberian conversion labels and courtroom allegations, then test descent from the person named in a tribunal file.
- `recipes/portuguese-emigration-to-brazil-record-chain.md` — Link a Portuguese passport file, consular call letter and Brazilian arrival record while distinguishing intended and documented travel.
- `recipes/portuguese-grandparent-nationality-document-chain.md` — Identify the three births needed for a Portuguese-grandparent nationality file and check whether each needs a certificate or authentication.
- `recipes/portuguese-military-enrollment-record-recovery.md` — Distinguish municipal Portuguese recruitment registers from unit service records and compare identity, residence and education fields.
- `recipes/spanish-surname-evidence.md` — Distinguish a byname, a compound surname, parental surname order and an assigned or changed surname in records from Spain.

## Recipes: Britain and Ireland

### England, Wales and the Channel Islands

- `recipes/england-wales-gro-index-recovery.md` — Read England and Wales GRO and FreeBMD index entries as registration observations.
- `recipes/uk-census-and-1939-register-interpretation.md` — Read England and Wales censuses from 1841 to 1921 and the 1939 Register under each year's own rules.
- `recipes/domesday-landholder-and-hastings-claims.md` — Find the holding, date each Domesday valuation and distinguish a landholder from a documented participant at Hastings.
- `recipes/durham-home-guard-record-recovery.md` — Trace a County Durham Home Guard candidate from the name index to the original WO 409 enrolment form and identify the unit.
- `recipes/england-wales-historical-divorce-recovery.md` — Trace an England or Wales divorce from an index hit to the court papers and distinguish allegations, petitions and decrees.
- `recipes/english-chancery-equity-suit-recovery.md` — Find an English Court of Chancery dispute by party, then retrieve its pleadings, depositions, orders and decrees as separate records.
- `recipes/english-nonregister-record-recovery.md` — Take an English or Welsh question past the parish register to poor-law, apprenticeship, church-court probate, dissenter and Catholic records.
- `recipes/jersey-occupation-registration-card-recovery.md` — Trace a Jersey resident or child through German Occupation registration cards and household entries.
- `recipes/england-wales-historical-electoral-register-recovery.md` — Locate surviving registers for England and Wales and use their dates, headings and qualifications to assess evidence of residence.
- `recipes/english-copyhold-and-leasehold-recovery.md` — Read the estate wording, match deeds to manorial records and trace changes in tenure for a specific holding.
- `recipes/england-wales-tithe-apportionment-recovery.md` — Pair a tithe map with its apportionment and trace the people, land and rent-charge recorded for a plot.
- `recipes/guernsey-priaulx-newspaper-issue-recovery.md` — Use a dated extract to recover the newspaper title, issue date and item heading.
- `recipes/london-apothecary-and-pharmacy-records.md` — Use occupation, place and date to find apprenticeship, licensing, career and pharmacy premises records.
- `recipes/london-fire-insurance-policy-recovery.md` — Choose a finding aid by insurer and year, then trace the policy register and any endorsements.
- `recipes/london-lives-hospital-and-settlement-records.md` — Use archive inventories, admissions registers, out-letter books and settlement examinations to check a dated London lead.
- `recipes/worcestershire-quarter-sessions-order-book-recovery.md` — Find the right court and sitting, then use Order Books and session papers to establish what the court did.
- `recipes/london-blitz-bomb-census-map.md` — Test a historical London address against the appropriate Bomb Sight layer and follow a plausible incident to the Bomb Census records.
- `recipes/barts-hospital-benefactor-inscriptions.md` — Use the Barts benefaction boards and financial records to check a donor, and distinguish the charter window from the founding instrument.
- `recipes/early-modern-english-letterforms.md` — Test ambiguous i, j, u, v, long s and thorn in early English records, and retain the original form beside any expansion.
- `recipes/england-wales-find-case-law-judgments.md` — Search Find Case Law by neutral citation or party and court, then check whether the service covers the expected judgment or decision.
- `recipes/english-common-law-child-criminal-capacity.md` — Use the charge, age at the alleged act, and evidence of discretion to interpret a historical English criminal case involving a child.
- `recipes/english-lease-and-release-deed-recovery.md` — Recognize a lease and release pair in English deeds and look beyond enrolled bargains and sales for the freehold transfer.
- `recipes/english-manorial-court-roll-reading.md` — Distinguish court baron and court leet proceedings and trace a copyhold succession through the roll.
- `recipes/guernsey-occupation-and-evacuee-records.md` — Choose Guernsey’s Occupation registration forms or evacuee return records, and distinguish residence, a change of address and intended return.
- `recipes/english-inquisitions-post-mortem-heir-recovery.md` — Read dated heir findings, holdings, tenures and cross-references across the calendared inquisitions.
- `recipes/welsh-patronymic-and-fixed-surname-transition.md` — Read explicit parent-name connectors, and use dated family records to test a transition to hereditary surnames.

### Scotland

- `recipes/scottish-parish-statutory-record-recovery.md` — Recover a Scottish birth, baptism, marriage or death across Old Parish, statutory, corrected-entry and kirk-session records.
- `recipes/church-of-scotland-fasti-minister-recovery.md` — Use the Fasti Ecclesiae Scoticanae to identify a Church of Scotland minister and carry family details to original records.
- `recipes/scottish-golf-and-curling-participant-recovery.md` — Find a Scottish golfer or curler in evidence of informal play, club competitions, or a dated Grand Match and identify the correct venue and team.
- `recipes/scottish-high-court-precognitions-trial-papers.md` — Find a Scottish High Court of Justiciary criminal case in the precognitions, trial papers and minute books, and read what each record does and does not show.
- `recipes/scottish-highland-tenant-and-emigration-records.md` — Identify the estate and proprietor, find rentals and tacks, and distinguish private estate papers from the Exchequer series for forfeited estates.
- `recipes/scottish-railway-employment-record-recovery.md` — Trace a Scottish railway occupation to the company operating the line at the time and its surviving staff records.
- `recipes/highland-and-island-emigration-society-records.md` — Find a Society passenger, identify the sailing and verify the arrival separately.
- `recipes/scottish-emigrant-home-parish.md` — Use the Statistical Accounts to identify parish leads and check them against records naming the emigrant.

### Ireland

- `recipes/irish-civil-registration-jurisdiction-recovery.md` — Trace Irish civil-registration certificates and jurisdictions from an index, a townland, or an Irish Constabulary service or pension lead.
- `recipes/irish-catholic-parish-image-recovery.md` — Find an Irish Catholic baptism or marriage in the National Library of Ireland's parish-register images.
- `recipes/irish-1901-1911-census-returns.md` — Search, retrieve and read the Irish 1901, 1911 and 1926 census returns.
- `recipes/irish-emigrant-origin-locality.md` — Resolve an Irish place named by an emigrant's records or family tradition to a searchable locality.
- `recipes/irish-famine-relief-record-recovery.md` — Use a known Irish locality to search Famine relief correspondence and workhouse registers for a household missing from ordinary records.
- `recipes/irish-land-valuation-occupancy-series.md` — Read Griffith's Valuation, tithe books, valuation revisions and estate rentals as dated occupancy series.
- `recipes/irish-petty-sessions-and-dog-licences.md` — Find an Irish household locality in Petty Sessions Order Books and the separate registers of dog licences.
- `recipes/irish-probate-and-deed-recovery.md` — Recover an Irish will, administration or deed after the 1922 losses through surviving calendars, will books and the Registry of Deeds.
- `recipes/irish-1766-religious-census-recovery.md` — Find surviving parish material and distinguish named householders from counts.
- `recipes/irish-military-archives-service-evidence.md` — Choose a collection for the force and period, then use Army Census returns and revolutionary-era records to test service and family leads.
- `recipes/irish-huguenot-register-recovery.md` — Find the published register for a French Protestant congregation in Ireland and match its coverage to the event you need.
- `recipes/irish-local-authority-and-library-records.md` — Route Dublin County Council files and grand jury volumes to Fingal and distinguish archive holdings from local studies catalogue results.
- `recipes/royal-irish-constabulary-family-record-recovery.md` — Use the HO 184 indexes to locate a service entry and check whose record it is.
- `recipes/irish-chief-secretary-registered-papers.md` — Find Irish Chief Secretary correspondence by index, annual register and linked papers, and check access by year and subseries.
- `recipes/irish-schools-folklore-informant-recovery.md` — Find a person, school or local tradition in the Schools’ Collection and identify who supplied the account, who recorded it and where.
- `recipes/irish-surname-rendering-recovery.md` — Use documented Irish surname renderings to search parish and land records and test whether a family appears under more than one name.
- `recipes/ulster-freeholder-poll-records.md` — Use Ulster freeholder registers and poll books to distinguish voter eligibility, recorded votes and a property interest from land ownership.
- `recipes/irish-coastguard-service-record-recovery.md` — Follow an Irish Coastguard posting through establishment books and district ship records, then use the station dates to guide family event searches.
- `recipes/irish-foreign-birth-registration-document-chain.md` — Choose the Irish Foreign Birth Registration route and assemble the civil certificates and identity evidence that establish it.
- `recipes/ulster-plantation-holdings-and-tenants.md` — Use Ulster plantation surveys, the circa 1659 returns and estate papers to distinguish an original grantee from later owners, tenants and residents.
- `recipes/irish-army-census-and-barracks-handover.md` — Locate a National Army census return by military post and look for separate evidence of the barracks transfer.
- `recipes/irish-defence-forces-personnel-file-recovery.md` — Identify the applicable access route and prepare the service details and proof required by Military Archives.
- `recipes/irish-revolutionary-pension-and-medal-file-recovery.md` — Find service, dependant and medal claims, then trace the evidence and decisions in the associated files.
- `recipes/limerick-local-authority-and-library-records.md` — Use the place, date and record type to find Limerick newspaper cuttings, directories and local government records.
- `recipes/rms-leinster-casualty-and-survivor-recovery.md` — Identify the final voyage, check the reconstructed roster and test candidate matches against contemporary records.
- `recipes/ulster-muster-roll-c1630.md` — Find a muster entry by county and estate, check what the return covers, and test leads in other records.

### Shared British and Irish records

- `recipes/anglo-scottish-border-record-recovery.md` — Use the roll attached to a 1587 Parliament of Scotland law and the Calendar of Border Papers to trace named people across the English and Scottish Marches.
- `recipes/british-army-first-world-war-service-records.md` — Route a First World War British Army soldier, nurse or Household Cavalry member to the surviving series for their service.
- `recipes/british-army-wwii-casualty-lists.md` — Trace a British Army casualty through successive wartime lists and reconcile changes in status by service number.
- `recipes/british-merchant-crew-agreement-recovery.md` — Recover a historical British merchant crew agreement by vessel and year, then use the previous ship and joining or discharge entries to chain voyages.
- `recipes/british-raf-air-force-list-recovery.md` — Reconstruct British RAF officer rank and seniority from dated Air Force Lists, then choose the personnel series that fits the person.
- `recipes/convict-transportation-record-chain.md` — Rebuild a transported British convict's sentence as a chain of dated record episodes.
- `recipes/predecimal-british-record-amounts.md` — Identify the money of account in a British inventory or rate list, then use its predecimal arithmetic to resolve ambiguous amounts and reconcile totals.
- `recipes/uk-ireland-passenger-list-recovery.md` — Choose Board of Trade passenger lists for a British or Irish port call, recover missing voyage entries and distinguish transit from settlement.
- `recipes/british-army-list-officer-recovery.md` — Choose the British Army List issue, recover an officer’s rank and regiment, and distinguish the listing date from commission and promotion dates.
- `recipes/british-army-wwii-service-reconstruction.md` — Link a British Army service file to Second World War campaign medal applications and the diaries of units in which the soldier served.
- `recipes/british-unclaimed-estate-notice-research.md` — Use the appropriate unclaimed estate list to identify a deceased person, then test the will and family evidence before evaluating a possible claim.
- `recipes/royal-navy-rating-service-and-ship-logs.md` — Read Royal Navy ratings’ registers for appointments, engagements and discharge, then follow a verified vessel into its dated log.
- `recipes/wwii-liberated-prisoner-questionnaire-recovery.md` — Find a British or Allied liberation questionnaire and separate reported captivity, the respondent’s actions and accounts of other people.
- `recipes/british-post-office-appointment-recovery.md` — Find the right POST 58 index and follow its minute reference by jurisdiction, date and prefix.
- `recipes/british-jewry-book-of-honour-recovery.md` — Find a British or Commonwealth service member in the British Jewry Book of Honour and read the named entry, plates and roll context.
- `recipes/british-wartime-casualty-identification.md` — Assess evidence about recovered British service remains or a specific unknown war grave and identify the responsible agency.
- `recipes/british-and-irish-return-of-owners-of-land.md` — Choose the return by where the land lay, then check what its dates, acreage and rental figures describe.

## Recipes: Nordic countries

### Denmark, Norway, Sweden and Iceland

- `recipes/scandinavian-parish-record-recovery.md` — Reconstruct a Swedish household through the household-examination, birth, marriage, death and moving registers.
- `recipes/scandinavian-patronymic-farm-name-record-recovery.md` — Find a Danish, Norwegian, Swedish or Icelandic emigrant's home-parish entries under patronymic, farm and soldier names.
- `recipes/danish-census-household-recovery.md` — Find Danish census households by name or historical address and read household position and occupation against the schedule for each census year.
- `recipes/danish-church-book-probate-recovery.md` — Find a Danish ancestor's church-book entries, civil marriage and probate by choosing the register copy, South Jutland civil register and probate authority that apply to the date.
- `recipes/danish-viborg-landsting-record-recovery.md` — Find a North Jutland case in the Viborg Landsting books and follow a dated reference back to the lower court.
- `recipes/danish-court-book-recovery.md` — Find a Danish town, district or birk court entry by historical jurisdiction, court-book volume and sitting date, then follow cited decisions or adjournments.
- `recipes/danish-lutheran-clergy-office-recovery.md` — Find the signed submission behind a Ribe clergy list and date each stage of the minister’s service from its own evidence.
- `recipes/danish-fief-accounts-and-court-fines.md` — Trace fines, entry fees and related payments to the accounting authority, district and entry that recorded them.
- `recipes/danish-crown-title-document-recovery.md` — Follow a holding in the Skanderborg or Dronningborg title extracts to its deeds, court attestations and land-book entries.
- `recipes/norwegian-refugees-in-wartime-sweden.md` — Use the Norwegian reception card and refugee number to trace a border crossing, interview and possible camp placement in wartime Sweden.
- `recipes/posttidningar-issue-recovery.md` — Trace a missing early Posttidningar issue through title variants, archived annual directories and surviving microfilm.
- `recipes/sound-toll-captain-voyage-recovery.md` — Use Sound Toll passages and port notices to trace a merchant captain without treating a register miss as a missing Baltic voyage.
- `recipes/stockholm-historical-property-ownership.md` — Identify a Stockholm lot across its historical numbers and compare household residence with dated title and probate evidence.
- `recipes/swedish-apartment-plans-and-unit-identifiers.md` — Find a historical Stockholm apartment plan by its parcel, compare drawing versions, and reconcile Swedish apartment identifiers using dated records.
- `recipes/stockholm-transkribus-historical-record-search.md` — Search Stockholm City Archives’ transcribed manuscripts for people in church and court proceedings, then verify the original page and bound misses by volume.
- `recipes/swedish-feast-day-date-conversion.md` — Resolve a Swedish church register’s feast-day date by year and calendar, including Swedish Style and divergent Easter dates.
- `recipes/swedish-high-court-case-recovery.md` — Follow Swedish and Swedish-era Finnish high-court referrals and notices into the diaries, protocols and surviving case papers.
- `recipes/swedish-land-title-record-recovery.md` — Follow a Swedish parcel through land-title books, court protocols and earlier records when a name search fails.
- `recipes/swedish-military-record-routing.md` — Route a Swedish soldier, sailor, officer or conscript to the military series that survive for his type and period.
- `recipes/swedish-noble-pedigree-record-recovery.md` — Trace a Swedish noble branch from the Minerva pedigree to letters of arms, family submissions and cited evidence.
- `recipes/swedish-building-protection-records.md` — Trace a Swedish building’s heritage label to the designation, protection area or detailed plan provision that actually applies.
- `recipes/swedish-house-loan-insurance-and-valuation-records.md` — Recover Swedish house plans, costs and descriptions from smallholding loan files, assessment rolls and fire insurance records.
- `recipes/swedish-realm-pulpit-notice-recovery.md` — Trace a Swedish or Finnish pulpit notice from the printed mandate or chapter circular to evidence of reading in a named parish.
- `recipes/aland-sea-post-route-evidence.md` — Use the Swedish–Finnish postal service periods and route guides to test whether an eighteenth-century traveler could take a reported crossing.
- `recipes/baltic-passenger-and-passport-recovery.md` — Use G-gruppen’s Baltic traveller database and source table to distinguish an actual passage from the issuance of a passport.
- `recipes/central-sweden-sami-record-recovery.md` — Use central Swedish parish entries, royal orders and petitions to distinguish a Sámi person’s recorded role, residence and parish service.
- `recipes/danish-1864-casualty-and-captivity-records.md` — Carry a Danish 1864 casualty or captivity lead through the Dybbøl archive, Danish military lists and the burial register for the place of death.
- `recipes/danish-building-case-file-recovery.md` — Use DinGeo’s historical building-case lead to find the parcel’s municipal file and verify the plans, case dates and access status.
- `recipes/danish-norwegian-feast-day-date-conversion.md` — Convert Denmark–Norway feast-day entries using the register year and locally observed Easter, and distinguish a dated betrothal from a wedding.
- `recipes/greenland-church-register-recovery.md` — Find a Greenland church entry by period parish, congregation and surviving register, including the separate Moravian books.
- `recipes/norwegian-citizenship-loss-after-naturalization.md` — Use the date, manner of acquisition and residence evidence to assess whether foreign naturalization affected an ancestor’s Norwegian citizenship.
- `recipes/stockholm-merchant-and-estate-record-recovery.md` — Link a Stockholm merchant’s business and household to the burgher, poll-tax and bankruptcy records for the right person and period.
- `recipes/svenska-herrgardar-estate-and-owner-search.md` — Find a manor by estate or owner in Svenska herrgårdar and use its source labels and scope to verify Swedish and Finnish leads.
- `recipes/sveriges-dodbok-death-index-recovery.md` — Find a death in Sveriges dödbok and separate the indexed residence, registration locality and death evidence.
- `recipes/swedish-cousin-marriage-dispensation.md` — Choose whether to search for royal permission or a foreign ceremony when a historical Swedish marriage may join first cousins.
- `recipes/swedish-funeral-print-clergy-family-recovery.md` — Recover the cited Swedish funeral print, resolve the parish through the historical diocese and test the claimed family link against clergy and parish records.
- `recipes/swedish-historical-domestic-passport-recovery.md` — Find a Swedish domestic traveler in the Inrikes pass index or in surviving Stockholm passport papers after an index miss.
- `recipes/swedish-realm-1739-weights-and-measures.md` — Read Swedish and Finnish units, tax-grain measures and crown marks in records governed by the Swedish weights and measures ordinance of 1739.
- `recipes/swedish-surname-change-evidence.md` — Track a Swedish surname across family events and test whether a post-2017 acquisition supports any inference of kinship.

### Finland: archives, parishes and population

- `recipes/finland-astia-creator-and-material-search.md` — Find a Finnish National Archives holding by separating the record creator from the material description and checking the resulting archive hierarchy.
- `recipes/finnish-astia-archival-unit-recovery.md` — Find a Finnish archival unit from its call number, series or creator and determine how to consult it when Astia search or images fail.
- `recipes/finnish-astia-archival-image-recovery.md` — Find a Finnish register image after an Astia miss by checking the series tree, contributor indexes and item access separately.
- `recipes/finnish-city-census-household-recovery.md` — Check whether a Finnish city was enumerated, locate surviving household forms by city and block, and interpret gaps using the census report.
- `recipes/finnish-great-northern-war-refugee-recovery.md` — Trace a family displaced from Finland through wartime relief lists and Swedish parish evidence, then check for a documented return.
- `recipes/finnish-henkikirja-record-recovery.md` — Find a Finnish henkikirja by historical parish, district, year and volume signum, and distinguish index gaps from missing roll entries.
- `recipes/finnish-heritage-agency-archive-recovery.md` — Recover a Finnish Heritage Agency building study or ethnographic manuscript through its archival series and check access at item level.
- `recipes/finnish-historical-passport-recovery.md` — Choose the passport records for a Finnish traveler or crew member by the period issuer, passport type and route.
- `recipes/finnish-historical-population-table-recovery.md` — Recover Finnish parish or municipal population tables and read the observation date, geography and population categories before comparing figures.
- `recipes/finnish-parish-residence-and-moves.md` — Distinguish a Finnish parish transfer from physical relocation by comparing moving certificates, communion books, population rolls and dated address directories.
- `recipes/finnish-royal-marriage-permission-recovery.md` — Trace a Finnish marriage permission, its supporting papers and the wedding for Swedish-era cases and Grand Duchy first-cousin marriages.
- `recipes/finnish-sailors-house-record-recovery.md` — Use Finnish sailors’ house indexes and original house records to distinguish enrollment from service on a vessel and identify voyages.
- `recipes/helsinki-historical-population-counts.md` — Choose the correct Helsinki census or yearbook denominator before comparing historical districts, residents, subjecthood, birthplace or other population measures.
- `recipes/helsinki-household-record-recovery.md` — Find a Helsinki or Viapori household across parish books, poll-tax rolls, property records and police address cards, and use dated returns to bound moves.
- `recipes/historical-finnish-vocabulary-lookup.md` — Choose Finnish dictionaries and period attestations to resolve an unfamiliar word by date, dialect and context.
- `recipes/katiha-ceded-parish-record-recovery.md` — Find ceded Finnish parish entries in Katiha and recover the communion-book page behind a name hit.
- `recipes/kohtalona-neuvostoliitto-record-recovery.md` — Find a deceased Finn’s Kohtalona Neuvostoliitto card by historical locality, then trace migration and repression details to their own underlying sources.
- `recipes/turku-dahlstrom-card-index-recovery.md` — Find Turku people, properties and proceedings in the Dahlström card index, then recover the municipal or court records named on the cards.
- `recipes/finnish-death-declaration-notice-recovery.md` — Find a Finnish Digital and Population Data Services Agency death-declaration notice and distinguish it from the decision and the recorded date of death.
- `recipes/finnish-diet-of-estates-record-recovery.md` — Trace a Finnish Diet proceeding from a session index to the papers and minutes of the relevant estate.
- `recipes/finnish-museum-find-catalogue-recovery.md` — Use a Finnish museum object’s accession number to recover its find catalogue and verify the locality recorded for the specific object.
- `recipes/finnish-parish-clergy-appointment-recovery.md` — Find a Finnish rector candidacy in Swedish-era election notices, then trace the cathedral chapter’s nomination and the authority’s appointment.
- `recipes/helsinki-bicycle-register-recovery.md` — Find a historical Helsinki bicycle in the police registers and distinguish a dated registration from a plate series or citywide count.

### Finland: courts, prisons, honours and observances

- `recipes/finnish-court-book-recovery.md` — Find a Finnish district or appellate court entry through its historical jurisdiction, court-book copies, card indexes or publication registers.
- `recipes/finnish-commemorative-plaque-evidence.md` — Use Finnish installation reports, inscriptions and dated building records to identify the person, event and site commemorated by a wall plaque.
- `recipes/finnish-court-of-appeal-notice-recovery.md` — Use a published Finnish notice to identify the court and recover the corresponding court-of-appeal diary, ruling and case papers.
- `recipes/finnish-crown-prison-record-recovery.md` — Reconstruct nineteenth-century Finnish custody and transfer using Procurator returns, institution records, prison parish books and Siberian exile references.
- `recipes/finnish-debt-imprisonment-records.md` — Follow a historical Finnish debt proceeding through enforcement, confinement and bankruptcy records to determine what happened to the debtor and the debt.
- `recipes/finnish-diocesan-circulars-and-observances.md` — Use Turku and Porvoo circulars to test whether a Finnish thanksgiving or commemoration was diocesan and verify local observance in newspapers.
- `recipes/finnish-imperial-award-records.md` — Trace an imperial medal or other award in Finland through contemporary notices, presentation reports and the Governor-General’s Chancellery.
- `recipes/finnish-imperial-observance-records.md` — Identify a Finnish imperial observance from a diary, memoir or newspaper and check its local date against official instructions.
- `recipes/finnish-imperial-observance-recovery.md` — Match a Grand Duchy parish thanksgiving, bell ringing or public celebration to its dated order and evidence of local observance.
- `recipes/finnish-parish-circular-and-observance-recovery.md` — Find Finnish cathedral chapter circulars and use dated newspaper dispatches to establish when and how a parish observed a proclaimed occasion.
- `recipes/finnish-prison-custody-records.md` — Trace a Finnish prisoner from a wanted notice or court sentence through custody, transfers and the receiving institution’s records.
- `recipes/finnish-provincial-notice-recovery.md` — Recover a missing person's trail in historical Finnish provincial proclamations and use the notice to choose follow-up records.
- `recipes/helsinki-magistrate-and-court-record-recovery.md` — Find Helsinki trading permissions, municipal decisions and court proceedings from a person card, minute index, lease notice or published summons.
- `recipes/turku-divorce-and-remarriage-records.md` — Trace a historical divorce or permission to remarry across Turku Cathedral Chapter records, royal correspondence and civil court proceedings.

### Finland: farms, property and trades

- `recipes/finnish-crown-farm-purchase-recovery.md` — Use Finnish land-register annotations to find a Crown farm’s hereditary purchase in Swedish or Finnish records.
- `recipes/finnish-factory-and-craft-listings.md` — Find a nineteenth-century Finnish establishment, owner or practitioner by choosing a named factory list, trade directory or craft register.
- `recipes/finnish-farm-subdivision-record-recovery.md` — Find the survey map and minutes behind a named Finnish farm share and separate the recorded subdivision from any earlier inheritance division.
- `recipes/finnish-farm-tenure-records.md` — Identify a Finnish holding and reconstruct title, cultivation and transfers using farm histories, tax rolls and district court minutes.
- `recipes/finnish-fire-insurance-record-recovery.md` — Trace Finnish properties through Swedish-era and Finnish insurers’ notices, policies, appraisals, plans and payout reports to document buildings and fire damage.
- `recipes/finnish-heraldica-estate-ownership.md` — Resolve a Finnish estate named in Europeana Heraldica to the individual holding before assigning an owner or dating a transfer.
- `recipes/helsinki-property-record-recovery.md` — Identify a Helsinki parcel or villa and trace its owners, city leases and physical changes through property cards, minutes, plans and historical notices.
- `recipes/finnish-economic-society-award-records.md` — Trace a Finnish Economic Society incentive award from Zilliacus’s published overview to the inspection, recommendation and parish records behind it.
- `recipes/finnish-henrik-book-ownership-recovery.md` — Find a historical book or owner in Henrik and distinguish a purchase at auction from a book recorded in an estate.
- `recipes/finnish-historical-currency-conversion.md` — Choose the correct historical Finnish currency and year, then distinguish a documented exchange rate from a conversion used in the original account.
- `recipes/finnish-provincial-luxury-tax-records.md` — Use a cited year, historical province and KA number to find a luxury-tax list within Finnish provincial accounts.
- `recipes/finnish-railway-appointment-recovery.md` — Use Finnish railway trade notices and the official gazette to find a worker’s station and post, then select the district and central staff series.
- `recipes/helsinki-state-income-tax-records.md` — Distinguish Helsinki’s state income assessment from municipal taxation and use declarations, committee records and newspaper tables to recover the assessed amount.
- `recipes/turku-building-drawing-recovery.md` — Find Turku magistrate drawings by historical district, block and plot, then use the ownership sequence to assign drawings to the right plot share.

### Finland: newspapers, letters and folklore

- `recipes/finnish-historical-newspaper-issue-recovery.md` — Use publication language, title runs, topic indexes and dated follow-ups to recover a newspaper item about a historical event in Finland.
- `recipes/finnish-folk-poetry-informant-recovery.md` — Trace a historical folk-poetry informant through SKVR entries, collection notes and the collector’s published accounts.
- `recipes/finnish-newspaper-byline-attribution.md` — Identify a writer behind initials or a pen name by linking Finnish local letters, pseudonym indexes and explicit period attributions.
- `recipes/finnish-newspaper-correspondent-recovery.md` — Trace Finnish local letters across pen names and titles using Translocalis, issue images and independent biographical evidence.
- `recipes/finnish-newspaper-reprints-and-serials.md` — Trace Finnish newspaper reprints, translations and serial instalments to recover missing details, corrections and editorial notes.
- `recipes/finnish-newspaper-serial-recovery.md` — Assemble a Finnish newspaper serial from issue pages, missing supplements and alternate printings before attributing an episode or dating its publication.
- `recipes/finnish-online-news-version-recovery.md` — Trace a missing or revised Finnish web article through dated captures and legal deposit access, keeping its print counterpart separate.
- `recipes/finnish-pseudonymous-author-recovery.md` — Trace a Finnish periodical signature through published credits, the Kanto name authority and university matriculation records.
- `recipes/finnish-translocalis-local-letter-recovery.md` — Find local letters by parish or byline in Translocalis and test the collection's coverage and author identifications against the original issues.
- `recipes/swedish-illustrated-press-finland-views.md` — Find published views of Finnish places or events in Swedish illustrated periodicals and trace each view to its credited source image.
- `recipes/translocalis-newspaper-letter-recovery.md` — Recover attributed, unsigned and reprinted Finnish newspaper letters using Translocalis signature, author and sending-locality metadata.
- `recipes/finnish-binding-fragment-recovery.md` — Recover a Finnish binding fragment through the host volume, a detached-fragment catalogue or a published facsimile.
- `recipes/finnish-literature-atlas-place-search.md` — Find references to a historical Finnish locality in the Atlas of Finnish Literature and test a proposed map location against the passage.
- `recipes/pehr-kalm-turku-weather-diary-recovery.md` — Find family, parish or university observations in Kalm’s 1772–1779 diary and recover context flattened in the Finnish edition.
- `recipes/swedish-era-diary-news-recovery.md` — Use a news reference in a Swedish-era diary to identify candidate printings or messages and test how the report could have reached the diarist.

## Recipes: United States

### People, vital and church records

- `recipes/us-census-practical-workflows.md` — Find and read U.S. census households: missing entries, district browsing, the 1890 gap, special schedules and changed surnames.
- `recipes/us-vital-registration-coverage.md` — List every U.S. birth and death registration authority and series before calling a record missing.
- `recipes/usa-immigration-search-recovery.md` — Trace U.S. immigration and naturalization by sea, air or land border, and read manifests, verification marks and federal files.
- `recipes/american-voter-register-eligibility.md` — Check voting and registration eligibility in the relevant year before using a U.S. voter-register entry or omission as residence evidence.
- `recipes/cherokee-new-echota-signature-and-protest-records.md` — Use the Treaty of New Echota, the Cherokee delegation’s protest and signed petitions to distinguish signatures, council authority and opposition.
- `recipes/fort-monroe-civilian-record-recovery.md` — Trace a hotel worker, nearby resident or visitor through Hampton-area records under the locality names used at the time.
- `recipes/dakota-war-removal-and-confinement-records.md` — Follow Dakota family members through the Fort Snelling camp census, Davenport pardon list and later band or agency records.
- `recipes/great-miami-hurricane-family-records.md` — Test a reported death, injury or displacement after the 1926 Great Miami Hurricane through named casualty lists, vital records and later households.
- `recipes/immigrant-congregation-origin-records.md` — Find an immigrant's hometown in the registers of U.S. congregations chosen by language community, dates and address.
- `recipes/malaga-island-household-and-eviction-records.md` — Use Maine relief accounts, surname evidence and contemporary eviction reporting to reconstruct and follow households from Malaga Island.
- `recipes/missing-marriage-jurisdiction-search.md` — Replace a marriage missing from the couple's home county with a dated, ranked list of candidate jurisdictions.
- `recipes/new-hampshire-vital-record-access-and-substitutes.md` — Check New Hampshire’s disclosure window by event type and recover alternate evidence from town reports or church books.
- `recipes/new-jersey-marriage-index-recovery.md` — Decode New Jersey marriage index numbers and place fields, then route the underlying certificate by marriage year.
- `recipes/new-york-city-vital-certificate-extraction.md` — Recover both New York City marriage filings in 1908–1937 and read family details in historical birth and death certificates.
- `recipes/pennsylvania-german-fraktur-baptism-certificates.md` — Extract the two events, name forms and sponsor clues in a Pennsylvania German Taufschein and compare the underlying evidence.
- `recipes/pennsylvania-marriage-licenses-and-returns.md` — Recover Pennsylvania county marriage packets from 1885 and compare them with early state copies and older marriage bonds.
- `recipes/us-church-record-custody.md` — Work out the denominational branch, congregation and current custodian of a U.S. church record.
- `recipes/us-first-responder-memorial-records.md` — Find a U.S. law-enforcement or firefighter memorial and use a final radio tribute to recover agency, service, and death leads.
- `recipes/us-freedpeople-record-recovery.md` — Trace an African American family back across the 1870 boundary.
- `recipes/us-historical-passport-application-recovery.md` — Find U.S. passport applications through March 1925 and separate recorded identity, companions and planned travel from the journey itself.
- `recipes/us-obituary-search-and-interpretation.md` — Judge whether a U.S. obituary should exist, find it through relatives' notices, cards of thanks and funeral cards, and read it as an informant's account.
- `recipes/wayne-county-ohio-library-record-routing.md` — Choose the public newspaper archive, digitized Ohio collections, or card and branch access for the Wayne County material and date you need.
- `recipes/heritagequest-online-texshare-access.md` — Check whether a participating Texas library offers HeritageQuest Online and establish the patron access route.
- `recipes/new-york-almshouse-admission-recovery.md` — Locate an admission card or ledger entry and use its residence, contact and age details to check census candidates.
- `recipes/mount-vernon-enslaved-household-reconstruction.md` — Follow Fairfax court references, Custis estate divisions and Arlington land claims to trace individuals and families.
- `recipes/cherokee-clan-claim-interpretation.md` — Use historical accounts and family records to interpret Cherokee kinship terms, clan labels and marriage claims.
- `recipes/texas-state-marriage-index-and-verification.md` — Use the state index to locate a filing county and choose between a verification letter, an application photocopy and a certified license.
- `recipes/rhode-island-vital-record-recovery.md` — Use Arnold’s entry conventions and book-and-page references to find the underlying town record.
- `recipes/ohio-county-marriage-entry-reading.md` — Identify the oath, ceremony and filing dates from the clauses that record them.
- `recipes/pennsylvania-bituminous-coal-mine-records.md` — Identify possible mine workings on WPA maps and locate inspection reports by year and district.
- `recipes/us-social-security-application-recovery.md` — Choose between a Social Security death index, Numident extract and original SS-5 when researching a deceased person’s birth or parents.
- `recipes/industrial-removal-office-record-recovery.md` — Use town reports and surveys to research Jewish communities in the United States.
- `recipes/fords-theatre-cast-and-crew-recovery.md` — Use playbills, backstage accounts, and orchestra research to document a person’s connection to the performance.
- `recipes/lumbee-historical-name-and-recognition-records.md` — Use historical names to find records and read recognition and service provisions as of the date in question.
- `recipes/us-consular-death-report-recovery.md` — Locate reports of U.S. citizens’ deaths abroad by reporting post, filing period and archival series.
- `recipes/new-paltz-reformed-church-register-recovery.md` — Locate baptism, marriage and membership entries in the specific digitized registers and their finding aid.
- `recipes/us-civil-aviation-accident-person-recovery.md` — Match an accident report and its supporting records, then establish a documented person's boarding or outcome separately.
- `recipes/historical-us-death-certificate-codes.md` — Choose the U.S. mortality classification revision by death year and code system before interpreting an annotation.
- `recipes/latter-day-saint-genealogical-survey-returns.md` — Find the 1924–1929 survey series and identify the complete family return and informant evidence.
- `recipes/nauvoo-proxy-baptism-records.md` — Locate 1840–1845 Nauvoo proxy baptism references and preserve the proxy, beneficiary, stated relationship and ordinance date separately.
- `recipes/us-tribal-enrollment-record-recovery.md` — Find a claimed Native American ancestor on the right tribal roll and read what enrollment, rejection or absence proves.
- `recipes/allen-county-genealogy-center-onsite-access.md` — Use the Genealogy Center’s locality shelves, microtext catalogue and onsite database access to find material for an Allen County Public Library visit.
- `recipes/arizona-pioneers-home-resident-records.md` — Use Prescott’s Pioneers’ Home ledger to recover recorded parents and a reported arrival in Arizona, then verify both in earlier records.
- `recipes/cherokee-emigration-and-old-settler-records.md` — Find Cherokee emigration and party records before the forced removal and test where the family lived after the journey.
- `recipes/connecticut-genealogy-index-recovery.md` — Use the Connecticut Genealogy Index for statewide births, marriages, civil unions and deaths, then route the underlying record by event and date.
- `recipes/early-latter-day-saint-book-of-covenants.md` — Use Kirtland minutes and the 1835 Doctrine and Covenants to identify a Book of Covenants reference and trace the version an ancestor could have read.
- `recipes/early-latter-day-saint-membership-recovery.md` — Trace early Latter-day Saint membership and biographical entries to event evidence, keeping baptism, civil marriage and Nauvoo sealing on separate dates.
- `recipes/georgia-vital-record-access-and-copies.md` — Route a Georgia birth or death record by distinguishing the state archive transfer date, plain-paper access and certified-copy eligibility.
- `recipes/indian-territory-marriage-record-recovery.md` — Route a pre-statehood Indian Territory marriage to the federal recording district, tribal records or neighbouring jurisdiction that could have recorded it.
- `recipes/indiana-adoption-record-recovery.md` — Interpret an Indiana Adoption Matching Registry no-match and route the original birth certificate, medical history and sealed court file to their respective custodians.
- `recipes/latter-day-saint-pioneer-journey-recovery.md` — Find accounts of a Latter-day Saint pioneer’s crossing and overland journey by identifying the voyage and company independently.
- `recipes/louisiana-adoptee-original-birth-certificate.md` — Check Louisiana’s age and sealed-record requirements for an adoptee to obtain an uncertified copy of their own original birth certificate.
- `recipes/north-carolina-marriage-bond-recovery.md` — Use a North Carolina marriage-bond index to find the original, distinguish intent from solemnization, and test the bondsman’s connection to the couple.
- `recipes/orleans-parish-marriage-bond-recovery.md` — Find both pages and inserts of a nineteenth-century Orleans Parish marriage entry, then test what the bond, consent and ceremony certificate establish.
- `recipes/pennsylvania-factory-inspection-report-recovery.md` — Use Pennsylvania factory inspection reports to identify a possible workplace, check its observed conditions and look for separately named workers.
- `recipes/southern-us-jewish-congregation-record-recovery.md` — Find a Southern Jewish congregation’s surviving records and follow missing household evidence into rabbinic papers, national correspondence and the Jewish press.
- `recipes/texas-county-marriage-licenses-and-returns.md` — Recover both forms of a Texas county marriage record and resolve disagreements by identifying who recorded each part.
- `recipes/us-green-book-travel-guide-recovery.md` — Locate businesses that served Black motorists in an edition of the Green Book or an earlier travel guide and interpret what the listing establishes.
- `recipes/us-jewish-immigrant-arrival-and-resettlement.md` — Use Galveston Plan and Industrial Removal Office records to distinguish a Jewish immigrant’s arrival port from a later placement in the United States.
- `recipes/us-social-security-earnings-recovery.md` — Request itemized Social Security earnings and use reporting periods, coverage and employer addresses to test an employment timeline.
- `recipes/western-states-marriage-index-recovery.md` — Search the Western States Marriage Index by spouse and locality, then use county coverage and the index entry to find the original record.

### Colonial and Revolutionary era

- `recipes/ark-and-dove-passenger-reconstruction.md` — Use the Ark and Dove compilation and original Maryland records to distinguish a voyage claim from early settlement or descent.
- `recipes/boston-tea-party-participant-evidence.md` — Trace a Boston Tea Party participant claim from compiled lists to the evidence for the person’s role on 16 December 1773.
- `recipes/cape-fear-highland-emigrant-records.md` — Compare Scottish departure records with dated Cape Fear grants and deeds when testing a claimed Highland migration to colonial North Carolina.
- `recipes/colonial-new-england-funeral-evidence.md` — Distinguish named funeral roles, mourning gifts and printed memorials when recovering a colonial New England death.
- `recipes/colonial-south-carolina-palatine-arrivals.md` — Reconstruct a colonial South Carolina Palatine voyage from Council journals, bounty papers and shipping or indenture notices.
- `recipes/colonial-tavern-license-recovery.md` — Use Maryland, Delaware and Virginia tavern compilations to identify a keeper, then recover the license and the applicable local rate schedule.
- `recipes/colonial-virginia-patent-and-northern-neck-recovery.md` — Find the issuer of a colonial Virginia land grant and use its patent, warrant, survey or headright evidence to identify the tract and parties.
- `recipes/dar-ancestor-record-interpretation-and-correction.md` — Interpret red notices and error codes on a DAR Ancestor Database record, and route new evidence or corrections to DAR through applications, supplementals or the Corrections Genealogist.
- `recipes/declaration-signer-descendant-records.md` — Find lineage leads for a named Declaration signer in the Leach manuscripts and the indexed society application files.
- `recipes/dunmores-war-payroll-and-claims.md` — Trace a 1774 expedition participant or supplier through Virginia’s commissioners’ ledger and separate West Augusta records.
- `recipes/early-germantown-record-recovery.md` — Test an early Germantown household claim with Pastorius’s land book and the separately recorded signatures on the 1688 protest.
- `recipes/early-new-england-town-records.md` — Read early New England town books across parent, daughter and neighbouring towns, and decode Torrey's marriage notation.
- `recipes/king-philips-war-company-service-recovery.md` — Take a King Philip’s War roster hit to the underlying dated company evidence before identifying the soldier or relying on a later grant list.
- `recipes/maryland-revolutionary-war-record-recovery.md` — Use Maryland’s period counties, wartime census, oath lists and state papers to distinguish Revolutionary residence, allegiance, military service and civilian aid.
- `recipes/massachusetts-witchcraft-trial-evidence.md` — Trace a Salem-area witchcraft accusation through examinations, depositions and disposition, while distinguishing spectral claims, confessions and the evidence used in court.
- `recipes/connecticut-colonial-witchcraft-case.md` — Find Connecticut’s surviving trial material, compare named and unnamed accounts, and trace the disposition beyond the verdict.
- `recipes/mayflower-and-great-migration-genealogies.md` — Choose a passenger branch or an immigrant arrival series, then test the claimed line against the correct child lists.
- `recipes/mecklenburg-declaration-source-recovery.md` — Use Draper manuscripts, printed versions and witness dates to trace a Mecklenburg Declaration signer claim and identify shared evidence.
- `recipes/roanoke-1587-colonist-evidence.md` — Identify a 1587 Roanoke participant using the voyage roster and evaluate what John White’s return account establishes about the colonists’ destination.
- `recipes/virginia-1624-1625-muster-household-reconstruction.md` — Read the 1624–1625 Virginia muster by household and ship to distinguish contemporaneous residence, arrival and affiliation from descent.
- `recipes/virginia-ordinary-license-and-site-recovery.md` — Use court orders, road records and fire insurance declarations to distinguish the licensee, owner and site of a historical Virginia tavern or ordinary.
- `recipes/virginia-parish-processioning-records.md` — Pair colonial Virginia vestry orders with processioners’ returns to identify adjoining tracts and test a change in landholding.
- `recipes/virginia-revolutionary-public-service-claims.md` — Trace a Revolutionary Virginia public service (impressed property) claim across court booklets, certificates, Commissioner's Books and offline rejected claims, and date a commissioner's office from its act.
- `recipes/black-revolutionary-war-service-evidence.md` — Test a Black ancestor’s Revolutionary War service on either side and verify individual evidence behind a Black Regiment lead.
- `recipes/new-netherland-settler-record-recovery.md` — Find passenger, church, and land records by matching the person, event, and date to the right source.
- `recipes/new-jersey-revolutionary-service-card-recovery.md` — Trace a soldier from compiled records to the returns, receipts, and accounts behind them.
- `recipes/colonial-new-england-christmas-observance-evidence.md` — Use dispute accounts and almanacs to trace specific Christmas conduct and editorial decisions.
- `recipes/deerfield-1704-household-loss-and-captivity.md` — Read captive entries and identify corrections in the printed table of losses.
- `recipes/philadelphia-redemptioner-and-indenture-records.md` — Follow a passage debt through payment, binding, assignment and discharge records.
- `recipes/upland-court-delaware-settler-records.md` — Identify a settler’s role in a dated court entry and look for related proceedings in colonial New York records.
- `recipes/colonial-north-carolina-land-grant-recovery.md` — Identify the granting authority and distinguish land entries, surveys, headright lists and issued grants.
- `recipes/south-carolina-huguenot-lineage-eligibility.md` — Check a candidate ancestor against the Society’s documented qualifying categories and trace the required descent links.
- `recipes/wyoming-valley-susquehanna-company-claims.md` — Distinguish Wyoming Valley company share ownership, settlement and Pennsylvania title by following the relevant lists and tract papers.
- `recipes/colonial-and-revolutionary-lineage-service-eligibility.md` — Compare documented colonial office or Revolutionary military service with the two societies’ distinct ancestor rules.
- `recipes/colonial-maryland-manor-lease-recovery.md` — Identify a colonial Maryland manor lot, track the lives that measured its lease and compare the lease with later rent rolls and surveys.
- `recipes/colonial-monocacy-tax-list-recovery.md` — Recover an early Monocacy settler from the 1733 Maryland taxables and 1734 tobacco returns under their historical county.
- `recipes/colonial-shenandoah-stoever-register-recovery.md` — Find Shenandoah Valley families in Stoever’s baptism and marriage sections and recover women named as witnesses to other families’ baptisms.
- `recipes/kings-mountain-expedition-participation.md` — Use muster locations, the expedition’s split, pensions and manuscript accounts to distinguish joining the march from reaching the Kings Mountain battlefield.
- `recipes/manakin-town-huguenot-record-recovery.md` — Find a Virginia Huguenot household in the Manakin Town refugee list and test later links in the King William Parish register.
- `recipes/new-plymouth-colony-court-orders.md` — Route a Plymouth Colony proceeding to the correct printed Court Orders volume or the separate Judicial Acts.
- `recipes/new-sweden-1693-census-households.md` — Read the 1693 census of the Swedes on the Delaware, place a household by congregation and test its membership in later records.
- `recipes/published-pennsylvania-archives-recovery.md` — Choose a series and volume in the published Pennsylvania Archives and verify the source behind a named entry.
- `recipes/stafford-county-early-record-recovery.md` — Find Stafford County’s recovered court orders and follow locality, occupation or militia leads into surviving sources.
- `recipes/state-of-franklin-record-recovery.md` — Trace an east Tennessee household through rival Franklin and North Carolina county records, petitions, and the first records of a successor county.
- `recipes/trumbull-history-painting-figure-evidence.md` — Use the specific version and its figure key to identify whom a Trumbull painting depicts and determine where the likeness came from.
- `recipes/us-continental-congress-delegate-records.md` — Identify a delegate’s constituency and trace official proceedings, printed documents and the delegate’s own account of congressional work.
- `recipes/virginia-douglas-register-recovery.md` — Find a Douglas Register entry in the 1928 edition and use its recording history to interpret early dates and missing entries.
- `recipes/penns-colony-welcome-passenger-claims.md` — Choose the Penn’s Colony volume for an early Delaware River arrival or a claim that someone sailed on the Welcome.

### Military and maritime service

- `recipes/us-military-service-type-record-routing.md` — Route pre-1900 U.S. military service by service type to its own record series and custodian.
- `recipes/us-military-pension-file-recovery.md` — Carry a service clue or pension index card to the right application file and inventory its documents.
- `recipes/civil-war-published-medical-case-recovery.md` — Search the Civil War Medical and Surgical History by patient and injury, then match case narratives and table rows to service evidence.
- `recipes/confederate-hospital-record-recovery.md` — Route a Confederate treatment clue to the hospital’s patient registers, case books and separate wartime papers.
- `recipes/mexican-border-and-punitive-expedition-records.md` — Separate U.S. border duty, the Veracruz expedition and the Punitive Expedition by routing medal, unit and vessel clues to their own archival series.
- `recipes/union-civil-war-medical-record-recovery.md` — Recover a Union soldier’s hospitalization and disposition from carded medical records, hospital series and separate service papers.
- `recipes/us-20th-century-military-service-reconstruction.md` — Rebuild a 20th-century U.S. Army or Air Force service record from sources outside a burned, thin or restricted personnel file.
- `recipes/us-army-civil-war-court-martial-files.md` — Follow a general court-martial notation from a Civil War service card to the index and its Army case papers.
- `recipes/us-army-quartermaster-record-recovery.md` — Use the Quartermaster General’s claims, contracts, correspondence and personnel series to trace Army suppliers, employees or officers.
- `recipes/us-civil-war-prisoner-record-recovery.md` — Reconstruct Union or Confederate captivity through prison rolls, transfers, parole, exchanges, oaths, death records and later enlistment.
- `recipes/us-civil-war-service-record-episodes.md` — Read Civil War draft registration, service cards, roster remarks and unit events as separate episodes.
- `recipes/us-historical-navy-medical-record-recovery.md` — Follow a nineteenth-century Navy treatment lead into ship or station medical journals, patient lists and a named naval hospital’s records.
- `recipes/us-marine-corps-muster-and-wwi-unit-records.md` — Recover a U.S. Marine’s dated unit from muster rolls, then trace First World War assignments and death records.
- `recipes/us-merchant-seamen-record-recovery.md` — Route a merchant seaman by port and period to protection papers, crew lists, shipping articles or records of impressment.
- `recipes/us-military-headstone-application-recovery.md` — Route a U.S. military headstone application by death and application dates, then compare its service and burial identifiers.
- `recipes/us-treasury-accounting-military-claims.md` — Find Treasury audit, paymaster or pension-account records for a U.S. military payment or claim, using the office and transaction date.
- `recipes/us-wwi-va-master-index-benefits.md` — Decode claim, bonus, insurance and rehabilitation numbers on a World War I VA Master Index card, then route the surviving records by number and custodian.
- `recipes/war-of-1812-american-prisoner-recovery.md` — Find a captured American in Admiralty registers and use dated transfer entries to follow that prisoner between depots, ships and parole locations.
- `recipes/world-war-one-us-navy-record-recovery.md` — Use World War I Navy muster rolls, vessel identifiers and casualty sources to establish a U.S. sailor’s assignment and trace a reported death.
- `recipes/world-war-two-us-navy-battle-records.md` — Correlate wartime U.S. Navy muster and deck records with an action report before attributing participation to a sailor.
- `recipes/texas-ranger-company-service-episodes.md` — Use early Texas Ranger musters, company diaries and county accounts to distinguish enrollment, officer elections, scheduled scouts and recorded service.
- `recipes/us-korean-war-missing-personnel-recovery.md` — Separate a Korean War casualty finding, memorial inscription and burial, then route a family reference sample through the service casualty office.
- `recipes/us-war-babes-military-record-request.md` — Check the War Babes request route for a child fathered during overseas U.S. military service and compare candidates’ documented postings.
- `recipes/us-oss-personnel-file-recovery.md` — Search the OSS personnel series, check the scope of available copies, and trace documented assignments through unit records.
- `recipes/us-world-war-ii-draft-card-reading.md` — Pair the card images, record what each side says and verify any service lead.
- `recipes/us-world-war-ii-missing-personnel-recovery.md` — Compare loss, burial, recovery, and identification records for a missing service member.

### Land, courts, law and government

- `recipes/state-archives-county-records-guides.md` — Read a state archives' county-records guide to see which series it holds for a U.S. county, as originals or microfilm, and choose how to retrieve each.
- `recipes/us-national-archives-finding-aids-and-microfilm.md` — Resolve a U.S. National Archives series or film reference into an exact entry, roll and access route.
- `recipes/japanese-american-wartime-incarceration-record-recovery.md` — Distinguish WRA intake and departure rosters from DOJ enemy-alien internee cards and case-file references.
- `recipes/court-case-file-recovery.md` — Recover a U.S. state or local civil, divorce, criminal or incapacity case file through the records that point to it.
- `recipes/colonial-and-state-military-bounty-land.md` — Distinguish a colonial or state military land award from a federal warrant and trace the soldier, heir, assignee and tract separately.
- `recipes/criminal-court-prison-record-recovery.md` — Trace U.S., English, Welsh, Swedish, Finnish and Danish arrest, court, prison and clemency leads and remember that a state or local court's case file belongs to court case-file recovery.
- `recipes/florida-spanish-land-grant-claims.md` — Find the papers behind a Florida Spanish land claim and distinguish its supporting evidence from the decision on title.
- `recipes/georgia-texas-state-land-grant-recovery.md` — Find and read an original Georgia or Texas land grant, and read each lottery entry, headright class or certificate under its own act.
- `recipes/mexican-cession-jurisdiction-routing.md` — Use the event date and historical boundary to choose a Mexican, territorial, state or federal record series in the U.S. Southwest.
- `recipes/southern-claims-commission-case-files.md` — Route a Southern Claims Commission claimant to the correct case file and use witness testimony to reconstruct wartime events.
- `recipes/state-legislative-private-act-petitions.md` — Recover a state legislative private act, such as a legitimation, name change, divorce or pension, and its petition.
- `recipes/us-federal-civilian-personnel-record-recovery.md` — Use the Official Register to identify a federal civilian employer and route an Official Personnel Folder or service record card.
- `recipes/us-federal-court-case-file-recovery.md` — Take a lead to the right U.S. federal court for the period, its National Archives records and the case file.
- `recipes/us-federal-land-entry-file-recovery.md` — Follow a GLO patent, bounty-land number or final-proof notice to the federal land-entry case file.
- `recipes/us-guardianship-records.md` — Read a colonial or U.S. guardianship record for what it shows about a ward's age, parents, guardian and property, and find the rest of the file.
- `recipes/us-period-law-record-reading.md` — Read a U.S. record's legal terms, courts, bonds, age and inheritance rules under the law of its place and date.
- `recipes/us-postal-mail-contract-recovery.md` — Find a nineteenth-century U.S. mail contractor’s dated award and itinerary through route registers, bid notices and postal reports.
- `recipes/us-postmaster-appointments-and-office-sites.md` — Find a U.S. postmaster by office and date, distinguish appointment from confirmation, and locate the office in site reports.
- `recipes/us-invention-patent-recovery.md` — Follow a name, keyword, patent number or Gazette entry to the U.S. document and verify the names and roles it records.
- `recipes/minnesota-1918-fire-record-recovery.md` — Use photographs, a claims ledger lead and state relief files to trace the fire’s effects on a family.
- `recipes/wpa-county-records-inventories.md` — Use a Historical Records Survey county inventory to establish which records were then observed and trace the series to its present holding office.
- `recipes/california-gold-rush-record-recovery.md` — Find a Gold Rush resident in local mining claims, county assessments, newspapers and the California state census.
- `recipes/cass-bartow-county-record-recovery.md` — Find surviving Cass County deeds, probate and court records under Bartow County and assess each series before attributing a gap to the fire.
- `recipes/choctaw-chickasaw-allotment-and-townsite-records.md` — Identify the parcel and parties in a Choctaw or Chickasaw allotment deed or town patent, then recover the underlying land records.
- `recipes/south-carolina-state-grant-plat-recovery.md` — Follow a South Carolina survey warrant or plat through the state grant process, including tracts surveyed earlier, left ungranted or granted again.
- `recipes/us-civil-war-presidential-amnesty-record-recovery.md` — Determine which Civil War amnesty rules applied and follow a Confederate pardon application, oath or grant to its own record.
- `recipes/us-historical-weather-record-recovery.md` — Find a daily station observation or an archival weather series and distinguish its coverage from a report of a local storm.
- `recipes/us-midwestern-canal-record-recovery.md` — Find a worker or parcel in Illinois and Michigan Canal records, and check whether a Midwestern canal segment was open on the travel date.
- `recipes/us-new-york-erie-canal-record-recovery.md` — Bound a New York Erie Canal passenger-list miss and choose contractor accounts or workers’ collections for a separate employment lead.
- `recipes/minnesota-1918-alien-registration.md` — Find a 1918 Minnesota alien registration and use its naturalization answers and declarations of real and personal property as leads.

## Recipes: Canada, Latin America, the Caribbean, Asia, Africa and Oceania

### Canada

- `recipes/canadian-provincial-record-routing.md` — Route a Canadian vital or estate record, war personnel file, Métis or First Nations record, or Home Child to its province, custodian and access category.
- `recipes/canadian-fur-trade-record-recovery.md` — Follow a fur-trade post, employment, trading, partnership, ship or licence lead into the records that can establish the activity.
- `recipes/acadian-records-across-the-expulsion.md` — Locate an Acadian household before deportation, then link it to records at a destination or later resettlement.
- `recipes/american-revolutionary-loyalist-record-recovery.md` — Trace wartime allegiance, evacuation and resettlement through British, Canadian and colonial records for American Revolutionary Loyalists.
- `recipes/canadian-arrival-record-routing.md` — Choose a Canadian ocean or land arrival series by port and date, and seek substitutes before interpreting a missing entry.
- `recipes/canadian-historical-naturalization-records.md` — Follow Canadian naturalization lists into family certificates, local court records, and federal case records.
- `recipes/canadian-census-interpretation.md` — Read a historical Canadian census line as a de jure listing, and browse by geography when a name search misses.
- `recipes/canadian-federal-voters-list-recovery.md` — Use election-year ridings and polling-station lists to recover Canadian voter entries and interpret missing returns.
- `recipes/canadian-great-war-project-cross-border-enlistment.md` — Search for a possibly U.S.-born Canadian Expeditionary Force volunteer and confirm the candidate in the original service file.
- `recipes/canadian-second-world-war-casualty-recovery.md` — Find a Canadian Second World War casualty’s service file and read dated rank and unit movements.
- `recipes/canadian-war-of-1812-militia-roll-recovery.md` — Route a War of 1812 Canadian militia lead to the series and unindexed microfilm reel for the correct province and unit.
- `recipes/french-canadian-register-recovery.md` — Recover French-Canadian ancestors from combined registers, French-post and Notre-Dame de Montréal entries and notarial acts.
- `recipes/louisbourg-expedition-participant-recovery.md` — Use the siege date, regiment or vessel to look for evidence of individual participation.
- `recipes/peter-robinson-settlement-voyage-records.md` — Find a settler in the 1823 or 1825 embarkation records, then follow voyage and land evidence for the same person.
- `recipes/saskatchewan-homestead-file-recovery.md` — Match the exact parcel, read the stages recorded in the homestead file and follow title or naturalization leads.
- `recipes/halifax-explosion-family-record-recovery.md` — Trace fatality entries, maps, damage photographs and relief records to their underlying evidence.
- `recipes/united-church-canada-congregation-records.md` — Route a predecessor congregation by affiliation, place and date, and use The Christian Guardian when a register search leaves a gap.
- `recipes/acadia-1708-indigenous-and-french-census.md` — Search Indigenous and French lists in the 1708 census of Acadia and read each locality’s household, wigwam or fighting-men coverage.
- `recipes/beaubassin-1696-raid-record-recovery.md` — Compare Church’s account and Villebon’s report to assess a Beaubassin household’s role, reported losses and possible oath during the 1696 raid.
- `recipes/british-child-evacuees-wartime-canada.md` — Distinguish a wartime voyage to Canada from a child’s placement, school attendance and return, using the overseas evacuation scheme and local records.
- `recipes/carignan-salieres-military-arrival-recovery.md` — Test a Carignan–Salières service or arrival claim by matching the soldier, company and voyage before linking the man to a later Acadian household.
- `recipes/port-royal-acadian-house-evidence.md` — Interpret a pre-Expulsion Port Royal dwelling from its period description and distinguish successive houses on one archaeological site.
- `recipes/quebec-adoption-history-access.md` — Determine whether a Québec adoptee or a deceased adoptee’s child can request the summary of family and medical background.
- `recipes/chatham-freedom-seeker-narrative-recovery.md` — Use Benjamin Drew’s Chatham account to find community and testimony leads and distinguish the town’s population estimate from the combined estimate for the town and its surroundings.
- `recipes/canadian-post-office-appointment-recovery.md` — Follow a Canadian gazetteer or post office lead to appointment and vacancy evidence, then trace related Post Office Department correspondence.
- `recipes/lunenburg-anglican-lutheran-register-recovery.md` — Route a Lunenburg baptism, marriage or burial by congregation, event year and register copy, including Blue Rocks and LaHave leads.

### Latin America and the Caribbean

- `recipes/brazilian-parish-civil-registry-recovery.md` — Find a Brazilian parish or civil birth, marriage or death entry, and rebuild a family when parish books are lost.
- `recipes/buenos-aires-passenger-arrival-recovery.md` — Trace a historical Buenos Aires sea arrival from the CEMLA index to Argentina’s passenger entry books or later migration records.
- `recipes/haitian-historical-record-recovery.md` — Route searches for deceased people in Haiti to a locality’s civil registers or to the distinct Saint-Domingue compensation volumes.
- `recipes/jamaican-parish-civil-record-recovery.md` — Route a Jamaican birth, marriage or death to the civil register, Anglican transcripts or separate Dissenter marriage books.
- `recipes/sao-paulo-immigration-and-foreigner-registration.md` — Trace São Paulo arrivals and residence using Santos passenger lists, Hospedaria registers, consular immigration cards, visa applications and foreigner registration files.
- `recipes/bolivian-republican-land-and-population-records.md` — Find Bolivian community land disputes and tax rolls by period jurisdiction, including Atacama records split across Bolivia and Chile.
- `recipes/brazilian-enslavement-and-manumission-records.md` — Find a named person in Brazilian estate inventories, sale deeds and manumission papers, and link their entries across emancipation.
- `recipes/entre-rios-danube-swabian-resettlement.md` — Follow a postwar Entre Rios resettlement lead through Swiss aid project files and test the family’s arrival against Santos passenger lists.
- `recipes/rio-de-janeiro-consular-immigration-card-recovery.md` — Find a Rio de Janeiro immigration card and distinguish its stated purpose from proof of arrival or permanent settlement.

### Australia and New Zealand

- `recipes/australia-nz-record-routing.md` — Route an Australian or New Zealand vital, electoral, arrival, Māori Land Court or Aboriginal agency record to its holder and date window.
- `recipes/australian-first-world-war-embarkation-recovery.md` — Use an Australian Imperial Force embarkation roll to identify a land-service member and trace later units, casualty records and honours.
- `recipes/australian-glam-name-index.md` — Find name-bearing Australian archive or library datasets in the GLAM Name Index and establish which original collection a hit represents.
- `recipes/australian-wartime-internment-record-recovery.md` — Distinguish a civilian internee from a captured serviceman and use Australian detention, registration and appeal series to reconstruct the person’s records.
- `recipes/queensland-victuallers-licence-recovery.md` — Find Queensland publicans in gazette notices and licensing files, and distinguish applications from granted licences and transfers.
- `recipes/british-child-migrant-records-in-australia.md` — Use the sending agency, arrival and receiving institution to locate a British child migrant’s file and route family tracing through the Child Migrants Trust.
- `recipes/australian-royal-show-catalogue-recovery.md` — Find a Sydney Royal Easter Show entry by year and class, then distinguish a listed exhibitor, judge and named animal.
- `recipes/new-south-wales-1828-census-copy-recovery.md` — Match Sydney and UK census-volume entries, compare readings with collected returns, and distinguish residence from employer or workplace.
- `recipes/australian-first-world-war-enlistment-application-recovery.md` — Find an AIF enlistment application, establish its outcome and check for later service.
- `recipes/australian-variety-performer-recovery.md` — Compare stage names, theatre notices and production entries to build a dated engagement chronology.
- `recipes/new-zealand-crown-grant-recovery.md` — Use a deed-delivery notice to find a grant and check its grantee and land description.

### Asia, Africa and the Pacific Islands

- `recipes/british-india-marriage-notice-and-return-recovery.md` — Use FIBIS marriage extracts to identify the cited newspaper and test for a separate India Office registration record.
- `recipes/chinese-lineage-jiapu-records.md` — Recover a Chinese emigrant's character-written name and ancestral village before searching lineage genealogies (jiapu).
- `recipes/india-great-famine-household-record-recovery.md` — Follow a household across famine-era district, relief, land and migration records without assigning a cause from disappearance alone.
- `recipes/japanese-koseki-honseki-recovery.md` — Recover the kanji name and full historical domicile (honseki) before requesting a Japanese family register (koseki).
- `recipes/korean-jokbo-clan-and-descent-evidence.md` — Choose a historical Korean clan genealogy by ancestral seat, branch and edition, then test each parent–child link against independent records.
- `recipes/philippine-surnames-and-registers.md` — Use parish and civil records to trace a Philippine family through surname adoption or continuity across 1849.
- `recipes/samoan-matai-and-gafa-research.md` — Follow Samoan chiefly titles and village clues from diaspora records into customary land, church and family sources.
- `recipes/south-african-death-notices-and-estate-files.md` — Route a South African death notice through the estate index, archive depot and probate file number.
- `recipes/vietnamese-gia-pha-recovery.md` — Locate a Vietnamese gia phả through its family custodian or a Hán-Nôm catalogue and identify the branch and generations the manuscript covers.
- `recipes/moroccan-jewish-record-recovery.md` — Trace Moroccan Jewish families through marriage contracts, cemetery records and named community works, then follow documented routes to Algeria or the Land of Israel.
- `recipes/turkish-edevlet-lineage-recovery.md` — Guide a Turkish citizen to the e-Devlet lineage query and distinguish its result from an individual civil-registration extract.
- `recipes/cape-1820-settler-party-recovery.md` — Compare settler returns, voyage records and local histories to trace a candidate from party list to settlement.
- `recipes/cape-compiled-pedigree-verification.md` — Use Cape surname registers to find family leads and verify them in church and estate records.
- `recipes/indian-community-register-recovery.md` — Use village identifiers and collection descriptions to find family, land and marriage entries.
- `recipes/japanese-diaspora-newspaper-and-community-records.md` — Follow leads through newspaper issues, volunteer profiles and museum collections.
- `recipes/malaysian-name-and-title-reading.md` — Preserve the recorded name order and verify which elements identify a parent, surname or given name.
- `recipes/taiwan-colonial-name-change-recovery.md` — Read a family name-change announcement and determine which household transcript you can obtain.
- `recipes/eggsa-baptism-register-recovery.md` — Check register coverage, search the eGGSA baptism transcripts by town and role, and follow a candidate transcription to the underlying register.

## Recipes: Records by type

### Church records and civil registers

- `recipes/catholic-parish-diocesan-record-recovery.md` — Search for a Catholic sacrament across the parish, nearby parishes, the diocesan copy, the successor custodian and dispensation files.
- `recipes/catholic-sacramental-cross-notations.md` — Follow a Catholic baptism–marriage cross-notation to the other sacrament's entry in another parish.
- `recipes/catholic-vocation-and-clergy-records.md` — Choose the sources for a named Catholic priest, missionary or religious in Spanish-language archives and separate ordination, assignments, licences and profession.
- `recipes/hispanic-catholic-register-recovery.md` — Find a Mexican or other Hispanic Catholic ancestor across parish books and civil registers.
- `recipes/quaker-meeting-record-recovery.md` — Recover a Quaker ancestor from men's and women's monthly-meeting minutes and both removal-certificate series.
- `recipes/spanish-language-civil-act-reading.md` — Recover delayed births and marriage investigations behind Spanish-language civil acts and distinguish event dates, witnesses and the basis of each claim.
- `recipes/lakonia-village-church-book-recovery.md` — Search indexed Lakonia village church entries and check the event type and village coverage before drawing conclusions from a miss.
- `recipes/latter-day-saint-patriarchal-blessing-recovery.md` — Use the Church History Library’s family blessing process and distinguish a blessing’s historical identifiers from its religious lineage and counsel.
- `recipes/amish-settlement-and-district-records.md` — Distinguish a settlement from its districts, and use dated directories and settlement correspondence to corroborate a historical household.
- `recipes/latter-day-saint-journal-history-recovery.md` — Use the index to find a filing date, check access to the dated entry, and identify the source behind it.
- `recipes/latter-day-saint-missionary-service-recovery.md` — Trace a deceased missionary’s service through profile citations, setting-apart registers, and mission-call correspondence.

### Deaths, burials and memorials

- `recipes/burial-evidence-packet.md` — Recover a cemetery entry, its photo or inscription, and the plot and register locators needed to check a burial.
- `recipes/cemetery-survey-and-transcription.md` — Map and number a whole cemetery survey so another researcher can match each transcription, image or recording to its marker.
- `recipes/coroner-death-investigation-record-recovery.md` — Use coroner and medical examiner indexes, case numbers and local access rules to recover a death investigation, with routes for Los Angeles, Humboldt and British Columbia.
- `recipes/memorial-card-and-coffin-plate-evidence.md` — Read a memorial, mourning or funeral card or a coffin plate from a family collection as evidence of a death and route its leads to the death's records.
- `recipes/cemetery-monument-symbol-evidence.md` — Use a historical gravestone’s carving, emblem and form to guide a search for age, membership, occupation or the date of the monument.
- `recipes/vienna-death-inspection-record-recovery.md` — Find a historical Vienna death in municipal lists or indexes and follow it to the original inspection record.
- `recipes/church-memorial-dedication-recovery.md` — Use church histories, newspapers and archive finding aids to trace a memorial’s gift, dedication, installation and later whereabouts.
- `recipes/funeral-guest-register-evidence.md` — Read sign-ins and tribute credits in context, and assess what a missing name can establish.
- `recipes/hebrew-gravestone-inscription-reading.md` — Transcribe names, blessings and dates, then check calendar conversions against the wording on the stone.

### Land, tax, probate and directories

- `recipes/city-directory-observation-workflow.md` — Build a comparable series of city-directory names, addresses and occupations from checked editions and sections.
- `recipes/deed-content-relationship-clues.md` — Read a deed's type, consideration, terms, parties and parcel for dated clues to heirship, probate, migration or land identity.
- `recipes/land-index-book-series-recovery.md` — Trace a land record through both index directions to the right instrument and book, or a federal patent to its entry file.
- `recipes/marks-and-brands-record-recovery.md` — Carry a livestock marks-and-brands index entry to the actual registration or a described copy.
- `recipes/probate-case-document-inventory.md` — Recover every document behind a probate index, will or bond and list them as a case inventory with open leads.
- `recipes/tax-roll-observation-workflow.md` — Read town, township or county tax lists as a liability-bounded annual series for each jurisdiction and tax type.
- `recipes/historical-motor-vehicle-register-recovery.md` — Route a historical vehicle, owner or registration plate to Austrian and German registers, then read the result within the series coverage.

### Adoption, illegitimacy and institutions

- `recipes/child-placement-and-orphan-train-records.md` — Find an orphanage admission, foster placement or orphan-train file and establish whether a separate legal adoption followed.
- `recipes/illegitimacy-record-recovery.md` — Find the bastardy bonds, court cases, support orders and church entries a birth outside marriage could create.
- `recipes/institutional-patient-record-recovery.md` — Find asylum or state-hospital patient records through custodians, courts and newspapers, including Dutch admission correspondence.
- `recipes/intercountry-adoption-record-discrepancies.md` — Compare birth and placement records, adoption papers and attributed family accounts when an intercountry adoption may have been irregular.

### Newspapers

- `recipes/newspaper-finder-title-coverage.md` — Use Newspaper Finder to discover alternate hosts for a historical newspaper and verify whether a host carries the target issue.
- `recipes/elephind-historical-newspaper-search.md` — Choose Elephind’s keyword or semantic search, check the indexed newspaper title and verify the article at its host.
- `recipes/historical-newspaper-section-search.md` — Choose historical newspaper sections for social ties, business activity, missing immigrants, and out-of-town deaths.
- `recipes/newspapers-com-search-recovery.md` — Find notices on Newspapers.com that name searches miss, after checking which titles and issues are actually covered.
- `recipes/zeitpunkt-nrw-newspaper-search-recovery.md` — Check edition and issue coverage in zeit.punktNRW, then distinguish a missed OCR hit from a newspaper image that is absent.
- `recipes/trove-historical-newspaper-text-correction.md` — Distinguish a Trove OCR error from the spelling printed in an Australian historical newspaper and choose whether to correct the transcript or add a note.

### Books, periodicals and manuscripts

- `recipes/manuscript-collection-recovery.md` — Find personal, family and organisational papers that may mention an ancestor, including ledgers, daybooks and claim folders.
- `recipes/periodical-index-search-retrieval.md` — Search a genealogical periodical index such as PERSI and retrieve the article.
- `recipes/published-book-catalogue-and-full-text-discovery.md` — Find a published local history, compiled genealogy or family book across catalogues and full text.
- `recipes/foreign-official-gazette-issue-recovery.md` — Use the Law Library of Congress gazette guide to locate a foreign official issue and distinguish catalogue holdings from digitized coverage.
- `recipes/published-diary-authenticity.md` — Check a printed diary’s preface, author roles and reception before using it as a historical person’s testimony.
- `recipes/guild-one-name-study-recovery.md` — Find a surname study’s stated variants and scope, and follow its document references to underlying genealogical records.

### Places and maps

- `recipes/historical-place-name-resolution.md` — Resolve a place named in a record, letter, Bible or biography to dated, same-named candidates from period gazetteers.
- `recipes/historical-map-record-recovery.md` — Read a historical map, atlas, plat or fire-insurance sheet as dated evidence, and trace a detached archival map to its case.
- `recipes/historical-streetscape-photo-identification.md` — Identify a building in an old street view or panorama using sightlines, nearby landmarks, maps and dated descriptions of the site.
- `recipes/one-place-household-reconstruction.md` — Define a one-place study by boundary and period, then connect a property's owners and occupants to local evidence.
- `recipes/austro-german-historical-postal-directory.md` — Use the 1899 Austrian directory to distinguish similarly named German post towns and interpret tax squares and entered distance zones.
- `recipes/genealogical-map-layering-in-qgis.md` — Plot coordinate-tagged genealogical observations against a georeferenced historical map and export a figure that shows which layers support the comparison.
- `recipes/vanished-and-relocated-house-reconstruction.md` — Recover the layout and successive uses of a family house from dated photographs, occupant accounts, relocation records and surviving building fabric.
- `recipes/google-my-maps-genealogy-events.md` — Plot genealogy events from a spreadsheet, group them by event type and check the mapped rows.

### Ships and the sea

- `recipes/piracy-and-privateering-records.md` — Use a commission, vessel history and surviving court papers to distinguish a commissioned capture from piracy and follow a sailor’s disposition.
- `recipes/titanic-boarding-and-body-recovery.md` — Test whether a named person sailed on the Titanic and trace a body number to the recovery and disposition records.
- `recipes/dutch-voc-personnel-and-pay-books.md` — Follow a Dutch East India Company personnel lead from the Opvarenden index to the ship pay account, named beneficiaries and surviving rolls.
- `recipes/emigrant-surgeon-journal-recovery.md` — Match a voyage to its journal and trace what it records about a passenger or family.

### Slavery and the slave trade

- `recipes/british-colonial-slave-registers.md` — Trace an enslaved ancestor through the British colonial slave registers of 1813–1834 and the compensation records.
- `recipes/enslavement-record-disclosure.md` — Make privately held records of enslaved people discoverable through source-cited extracts, archival deposits and documented tree links.
- `recipes/slavery-convention-territorial-record-recovery.md` — Find the records a jurisdiction created while accepting, excluding or implementing obligations under the 1926 Slavery Convention.
- `recipes/slavevoyages-person-and-voyage-linkage.md` — Choose the named-person dataset that fits the route, then trace the candidate through the underlying record and voyage.
- `recipes/underground-railroad-route-and-participant-recovery.md` — Reconstruct a freedom seeker’s journey from firsthand accounts, shipping records, and evidence of local assistance.

### Wars, persecution and displacement

- `recipes/arolsen-confiscated-effects-recovery.md` — Identify a Nazi persecution victim in the Arolsen personal effects collection and follow the archive’s return procedure.
- `recipes/first-world-war-a-street-near-you.md` — Find First World War casualty leads by place and distinguish a family address from a burial or commemoration pin.
- `recipes/vatican-wartime-civilian-inquiries.md` — Use Vatican Information Office index cards and correspondence to trace inquiries about civilians separated during the Second World War.
- `recipes/european-witchcraft-trial-record-recovery.md` — Trace a witchcraft allegation from the responsible court through testimony and disposition in Denmark, France, Lorraine, Geneva or an Imperial jurisdiction.
- `recipes/nazi-biomedical-victim-record-recovery.md` — Recover a victim profile or institution lead from the Leopoldina’s biomedical research database and use the relative-specific request if public details are insufficient.

### Clubs, lodges and sport

- `recipes/masonic-lodge-membership-recovery.md` — Identify a Masonic lodge from a grave marker, notice or card, then verify the member and office in the records of the right jurisdiction.
- `recipes/olympic-participation-records.md` — Check Olympic results and trials, then route Olympic publications and archival files to the right finding aid.
- `recipes/labor-union-archive-recovery.md` — Use labor archives directories and repository finding aids to trace a historical union local and choose a series that could name a member.
- `recipes/baseball-card-issue-and-ownership.md` — Identify an inherited baseball card by its issue marks and determine when the particular card or box entered the family.
- `recipes/odd-fellows-lodge-membership-recovery.md` — Identify the lodge and jurisdiction, trace surviving membership records, and distinguish membership from participation.

### Family papers, photographs, oral history and heraldry

- `recipes/family-collection-intake-and-capture.md` — Inventory, plan the capture of and hand over an inherited family collection of albums, photographs, papers or scans.
- `recipes/family-archives-material-storage.md` — Choose protective enclosures for fragile family originals while preserving the evidence that links loose items to their original homes.
- `recipes/family-interviews-and-oral-tradition.md` — Record a relative's interview, a supplied recording or an inherited story with its speaker, prompter and chain of transmission, including MyStories written prompts and book previews.
- `recipes/family-papers-and-bible-register-dating.md` — Separate writing, mailing and event dates in letters, envelopes, address books, family Bible registers and inscribed books.
- `recipes/family-photograph-attribution-and-dating.md` — Attribute and date an inherited family photograph and recover the camera location from embedded GPS.
- `recipes/heraldic-arms-bearer-attribution.md` — Trace a crest or coat of arms from an artifact to a recorded bearer and test whether that bearer belongs to the researched branch.
- `recipes/heraldic-arms-bearer-recovery.md` — Trace arms on a gravestone or in a genealogy to a documented bearer, then test descent under the relevant heraldic authority.
- `recipes/mylio-historical-photo-date-and-worklist.md` — Use Mylio Photos to keep uncertain original photo dates, review queues, event groups and a local backup for a scan project.
- `recipes/repository-photograph-collection-search.md` — Search repository photograph collections for an ancestor, home, shop or community by place and subject.
- `recipes/historical-photo-xmp-portability.md` — Test embedded face regions and XMP sidecars on local photo copies before migrating genealogy tags between desktop photo managers.
- `recipes/historical-photo-photoshop-repair-check.md` — Inspect a layered historic photo repair with visibility toggles and aligned Difference previews before accepting repaired regions.
- `recipes/historical-postcard-issue-and-copy.md` — Match a postcard to a catalogue entry and distinguish original production, mailing and later custody.
- `recipes/historical-valentine-evidence.md` — Use wording, inscriptions and corroborating records to identify people, objects and occasions in family papers.
- `recipes/heraldic-blazon-reading.md` — Interpret a written description of a coat of arms and compare it with an illustration for the same entry.

<!-- recipe-catalog:end -->

## Version and updates

This copy is version 4.5.0, released 2026-12-21.

Many installations do not update by themselves. If today's date is more than 7 days after
that release date, end your first answer in the conversation with one short note: this copy
of the recipes was released on that date, and a newer version may be available. Give the
update step for the user's installation, or the applicable options if the host is unclear:

- Copies installed from a plugin directory (Anthropic's Claude directory or the ChatGPT/Codex
  plugin directory): updates arrive through that directory.
- Copies installed with the Skills CLI (`npx skills add`), in any agent:
  `npx skills update genealogy-research-recipes`. For a copy installed into one project, run it
  in that project's folder.
- Claude Code: `claude plugin update genealogy-research-recipes@kinprove`. For automatic
  updates, run `/plugin`, open **Marketplaces**, select `kinprove` and choose
  **Enable auto-update**.
- Claude.ai or the Claude desktop app: on the Plugins page, select **Check for updates** on
  the `kinprove` marketplace, or turn on **Sync automatically**.
- Hermes Agent: `hermes plugins update genealogy-research-recipes`.
  If Hermes reports no update, check the
  [Hermes Marketplace listing](https://hermes-agent.nousresearch.com/marketplace/genealogy-research-recipes)
  for the version available through the catalog.
- OpenClaw: `openclaw plugins update genealogy-research-recipes`.
  ClawHub releases can lag GitHub; if no change is reported, reinstall from the repository:
  `openclaw plugins install git:github.com/Kinprove/genealogy-research-recipes --force`.

Give this note once per conversation, after the answer itself. Skip it when you do not know
today's date. Do not check for a newer version over the network yourself.

## What a recipe is (and isn't)

- **Fact-checked.** Each recipe separates independently verified claims from figures reported by a
  cited source but not independently verified. Honor that line — don't present a source-reported
  transcript figure (a specific cM number, a percentage) as a rule.
- **Judgment, not fundamentals.** Recipes carry the non-obvious judgment an unaided answer gets
  wrong, not the well-documented basics you already produce reliably.
- **Platform procedures are dated.** Playbooks pair concrete actions with source-linked records.
  Verify available controls for the selected kit/account and preserve the actual observation scope.

## Attribution

These recipes are original Kinprove-authored distillations, licensed FSL-1.1-MIT (see `LICENSE`).
Third-party facts and methods are credited in each recipe's `sources/<slug>.md`; any
reproduced third-party data is carved out in `NOTICE`.

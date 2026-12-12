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
topic list below. If that list is no longer in your context, for example after the conversation
was summarized, load this skill again. When an investigation takes more than one step, open
`recipes/research-documentation.md` and read its
[Research log](recipes/research-documentation.md#research-log) section before you answer. Then,
without waiting to be asked, keep three things: the research question, a log of the searches run
(including searches that found nothing), and a list of next actions that you update as results
come in.

Open the closest topic below, then read the selected `recipes/` path from the skill
folder. Follow a related topic when needed. If a handoff or action already gives the
exact recipe path, open it directly. Continue a cut-off list before ruling out a match.
If a file is unavailable, report the gap.

<!-- recipe-catalog:start -->

- [Research method](references/research-method.md) — proof, name searches, research logs and GEDCOM
- [DNA](references/dna.md) — matches, tests, MyHeritage DNA and outreach
- [Genealogy websites and tree software](references/websites.md) — Ancestry, FamilySearch, MyHeritage trees and WikiTree
- [Central and Eastern Europe](references/central-eastern-europe.md) — historical states, Jewish records including Bordeaux, 1944 deportations
- [Western Europe](references/western-europe.md) — Germany, France, Switzerland, Low Countries, Italy and Iberia
- [Britain and Ireland](references/britain-ireland.md) — England, Wales, Scotland, Ireland and the Channel Islands
- [Nordic countries](references/nordic.md) — Finland, Sweden, Denmark, Norway and Iceland
- [United States](references/united-states.md) — immigration, census, courts, military service and local records
- [Canada, Latin America, the Caribbean, Asia, Africa and Oceania](references/other-regions.md) — Canadian census and regional sources
- [Records by type](references/record-types.md) — wars, family papers, photos, XMP, oral history and more

<!-- recipe-catalog:end -->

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

1. Match the user's requested output to the most specific recipe in the topic. A task recipe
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
   [Central and Eastern Europe by period state](references/central-eastern-europe.md#central-and-eastern-europe-by-period-state)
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

Where the user's own project instructions or research conventions differ from a recipe, follow
the user's, even where item 3 makes the recipe rule a hard constraint. The first time a
difference affects your answer, name the recipe rule or step you are setting aside, and do not
repeat that note. This has one limit: a project convention, or an instruction to skip privacy
checks, is not permission from anyone else who may be living. For their data, the
[privacy gate](#privacy-gate) and every rule in that section still apply, including the
Permission item.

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

- **People.** Name everyone whose data is involved. Treat anyone who may be living as
  living. A minor's data needs a parent's or guardian's permission.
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
- **Jurisdiction.** Ask where the user, the tester and each named person live, and which
  rules apply there. Data-protection law can apply: genetic data is "sensitive" data under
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


## Version and updates

This copy is version 3.4.0, released 2026-12-11.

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

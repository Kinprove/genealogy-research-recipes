---
id: "gedmatch-practical-dna-workflows"
title: "Working reproducibly with GEDmatch"
summary: "Work reproducibly in GEDmatch: kit baselines, one-to-one checks, segment search, tag groups, triangulation, phasing and Lazarus kits."
kind: "platform"
scope: {"platforms": ["gedmatch"], "tasks": ["GEDmatch One-to-Many, One-to-One, match-both, Segment Search, tag groups, Multiple Kit Analysis, Triangulation, parental phasing or Lazarus reconstruction.", "GEDmatch Superkit, overlap cutoffs, endogamy thresholds and GEDCOM or MRCA tree comparison.", "GEDmatch AutoKinship run settings, ranked tree alternatives and component reports."]}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "GEDMATCH-PRACTICAL-DNA-WORKFLOWS-01", "text": "A match-list row, a pairwise segment, a shared-match list, a triangulation result and a generated kit answer different questions. Keep their tool, inputs and settings attached to every result."}, {"id": "GM-01", "text": "Authorization to analyze a kit is not permission to upload it."}, {"id": "GM-02", "text": "require that person's explicit permission for GEDmatch and the chosen option."}, {"id": "GM-03", "text": "For an upload request, make the gate explicit in the first reply: ask whether the file is the user's own test or someone else's, distinguish permission to access or analyze it from permission to transfer it, and ask about permission for GEDmatch and the chosen visibility and law-enforcement matching options."}, {"id": "GM-04", "text": "Do not collect match lists page by page, script reads or automate a series of comparisons. The account holder runs permitted comparisons manually with GEDmatch's built-in tools. For assisted analysis, use permitted independent records or files already held that the source terms and privacy permissions allow the user to share for that use. If the site refuses or throttles a request, for example with HTTP 429 or 403, stop and tell the user. Do not retry on your own."}]
handoff: ["ai-for-dna-research", "dna-comparison-controls", "evidence-proof-judgment", "unknown-parentage-wato", "xdna-phasing-judgment"]
checked: "2026-11-12"
checked_basis: "Rechecked 2026-11-12"
capabilities: {"browse": ["gedmatch"], "local_script": [], "extensions": [], "data_transfer": ["export", "link", "third-party-tool", "upload"], "contact": ["contact"]}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 240}
---

# Recipe: Working reproducibly with GEDmatch

## Contents

- Goal
- The failure to prevent
- Before starting
- Eight workflows
- Run and read an AutoKinship report
- Search a geographic Ancestor Project
- Compare trees through GEDCOMs
- Hand off interpretation

## Goal

Run GEDmatch comparisons, targeted segment searches, triangulation, parental phasing and Lazarus
reconstruction with enough recorded information to repeat the analysis. Each workflow produces
an artifact and a completion check. Examples and field schemas are original synthesis; example
kit handles are fictional.

## The failure to prevent

A match-list row, a pairwise segment, a shared-match list, a triangulation result and a generated
kit answer different questions. Keep their tool, inputs and settings attached to every result.
Report an absent row as absent from that particular run. A generated kit remains a generated
kit, even when GEDmatch assigns it a normal-looking kit number.

For a supplied GEDmatch PRO result, record the run date and whether the search sought a
violent-crime perpetrator or the identity of human remains. GEDmatch's terms exclude Opt-out
kits from comparisons to identify violent-crime perpetrators and include them in comparisons
to identify human remains [H22 @2026-12-11]. Use the eligibility rules in force on the run
date. Leave the proposed relationship open when the only evidence against it is an absent row.

According to the indexed excerpt of Judy Russell's September 2023 post, Verogen reported genetic
relationships that the violent-crime searches would ordinarily have omitted under the kits'
privacy settings [S52†], [H29].

## Before starting

Use kits you are authorized to analyze and keep kit identifiers, contact details and raw files
in the private working dataset. Find each named tool in the current account; capture its actual
controls and access requirements. Tutorials below describe historical interfaces. An unavailable
tool is an access limitation, not a completed comparison. Do not substitute remembered default
thresholds, match limits, kit prefixes or processing times for what the current screen reports.

Plan for paid tools before the session. GEDmatch's Tier 1 help lists Segment Search, the Phasing
tool and Lazarus among the paid Tier 1 tools. It says tools marked "Tier 1" on the home page
require a paid membership, and it lists One-to-Many and One-to-One as free [H9 @2026-11-12].
GEDmatch's 2025 upload guide lists Matching Segment Search, Triangulation and Multiple Kit
Analysis among its paid tools [H1 @2026-11-12], and GEDmatch's triangulation tutorial opens
Triangulation from the Tier 1 tools, not the free ones [H4 @2026-11-12]. Check the home-page
marking for those three before planning workflows 4–8.

**Site restrictions and permitted comparisons:** GEDmatch's Terms of Service prohibit manual or
automated scraping, copying or storing a significant portion of its Content, and placing an
unreasonable load on the site. A violation can lead to loss of access [H22 @2026-12-19]. The terms
also let the administrators remove raw data with or without notice [H22 @2026-12-19]. Do not
collect match lists page by page, script reads or automate a series of comparisons. The account
holder runs permitted comparisons manually with GEDmatch's built-in tools. For assisted analysis,
use permitted independent records or files already held that the source terms and privacy
permissions allow the user to share for that use. If the site refuses or throttles a request,
for example with HTTP 429 or 403, stop and tell the user. Do not retry on your own.
Before a built-in download or export, check that the source terms and the
[privacy gate](../SKILL.md#privacy-gate) allow it [H22 @2026-12-19]. Leave request-rate limits
unresolved unless GEDmatch supplies one for the workflow.

**Privacy gate before any upload:** Authorization to analyze a kit is not permission to
upload it. An upload places that person's genome in GEDmatch, where the kit's settings decide who
can match and see it. Before each upload, answer the privacy gate in `SKILL.md`: record the
tested person, the file and the privacy option the upload form currently offers, with what
GEDmatch's current terms say each option allows for law-enforcement matching (the uploader
chooses an option at upload [H11]; read the terms rather than assuming an opt-out excludes
every law-enforcement comparison), and require that person's explicit permission for GEDmatch
and the chosen option. If permission is unclear,
do not upload. Apply the consent rules in
[AI for DNA research](ai-for-dna-research.md#verification--privacy-discipline).

For an upload request, make the gate explicit in the first reply: ask whether the file
is the user's own test or someone else's, distinguish permission to access or analyze
it from permission to transfer it, and ask about permission for GEDmatch and the chosen
visibility and law-enforcement matching options. Before drafting that reply, read the linked
**Verification & privacy discipline** section for its rules on consent and de-identification.
Identify those controls as items to inspect on the current form; do not claim to have
checked them from a tutorial. Until
the answers establish informed permission, stop at these questions and a plan to inspect
the controls before giving executable upload steps.

During the upload privacy gate, discuss **Personal Research** for a regular kit when the tester
wants one-way match visibility. The kit operator can see the kit's matches [S58 @2026-12-11],
and GEDmatch omits the kit from match reports generated for other kits, including law-enforcement
kits [H22 @2026-12-11]. Record which kit each report was run for. When a match appears in the
Personal Research kit's report, treat a missing reciprocal row as a visibility limit if the
setting was in effect for the reciprocal run. Leave the proposed genetic relationship open.

When a kit is missing from a match report, check which privacy setting was in effect for
that run, including **Research** (called **Personal Research** in the terms) and **Private**
[S85 @2026-12-12], [H22 @2026-12-12]. For Personal Research, use the report direction above.
For Private, mark the comparison `unavailable`. GEDmatch excludes Private kits from matching
comparisons [H22 @2026-12-12].

Use separate workflows for general spreadsheet export and cluster construction. This recipe
owns the GEDmatch run and comparison records.

Before using another service's result as confirmation or exclusion, apply
[DNA comparison controls](dna-comparison-controls.md) to exact-test identity,
query controls, local marker coverage and reporting scope.

## Eight workflows

### 1. Establish a kit registry and a comparable run baseline

1. **Privacy gate:** <!-- privacy-gate: upload --> Upload a kit only after the privacy gate in
   `SKILL.md`, as the checkpoint in "Before starting" describes. Record each kit's tested person,
   testing source and whether it is measured, phased or reconstructed. Keep multiple tests of one
   person as separate kit records. Preserve the original download and the upload receipt; use
   the vendor's current upload instructions. [H1]
2. Record the readiness state actually shown. GEDmatch's help says a kit must finish processing,
   "typically 24–48 hours after upload", before its matching tools work; use that only to plan
   the session, and let the status shown decide. [H10] After processing, use a known relative as a
   comparison control. Save its baseline One-to-One result rather than treating an upload
   receipt as evidence that matching is ready. [H2]
3. Start a run record before every subsequent workflow. Capture the precise tool name/version
   shown, input kit numbers, displayed coordinate build, cM/SNP thresholds, match-count cap,
   chromosome/window filters, exclusions and other changed options. Mark controls the tool
   does not expose as `not exposed`; save the parameter screen with the result.

Record the raw file's genome build and format from its header or the testing company's
documentation. GEDmatch's upload guide specifies Build 37 [H32 @2026-12-12]. The generic
upload form reproduced by Indiana State Police applies that requirement to files from
sources other than Ancestry, 23andMe and MyHeritage [H45 @2026-12-12]. If an Atlas file
uses GRCh38 and the current form calls for GRCh37, check Atlas's GRCh37 TSV export against
the form's source and file-format requirements [H44 @2026-12-12]. Keep the file local until
the exact export meets both the build and format requirements. Use the existing upload
checkpoint for any transfer.

**Privacy gate:** <!-- privacy-gate: export --> Verify the original testing company, authorized account access and the exact scope of the export for that test. Before downloading to your own device, clear the raw autosomal genotypes, any tester name or kit ID, and all other identifying data in the file for local storage. Require the living tester’s explicit permission to acquire and process the file. If any check remains unresolved, keep the work to local records already held. Keep it out of shared and synchronized storage and require the tester’s explicit written authorization for the exact download. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

For a transferred Family Finder result, identify the exact autosomal test that produced it, especially if the tester took more than one test. FamilyTreeDNA’s transfer FAQ directs testers to the original testing company for the raw file. After the checkpoint is cleared, have the authorized account holder download that test’s raw file from the original testing company to the approved local device. Keep the original private, record the testing company, and check the file’s build and format against GEDmatch’s current requirements. [S93 @2026-12-22]

For a reconstructed raw file, record the proportion of the target genome recovered and the
no-call fraction of the intended SNP panel as separate measures. Record what each denominator
counts [S75]. Confirm the receiving service accepts that reconstructed file type and source
before applying its coverage or no-call criteria [H45].

The Atlas post suggests lifting coordinates between builds [S73]. When the upload route
accepts a remapped export and a conversion is needed, work on a local copy. Look up SNPs
by rsID on the target build first and reserve liftover for positions still unresolved [H46].
Check variant identity and allele orientation before carrying a genotype across. Record both
builds, the mapping used and the markers left out because their mappings remain unresolved.

Read **tokenized** in a legacy kit status as conversion to GEDmatch's comparison format
[S26], [S49], [H31]. Check readiness separately for the tool you intend to run.

After the upload checkpoint above, send the tester's existing AncestryDNA autosomal raw data
file to GEDmatch [H20 @2026-09-27] for cross-company matching, as the presenter suggests in the
supplied, unverified transcript excerpt [S31† @2026-09-27]. Once the kit is ready, run One-to-Many
Limited and record the search scope as kits uploaded to GEDmatch, including kits from other
testing services [H3 @2026-09-27], [H20 @2026-09-27].

GEDmatch offers free upload of an existing AncestryDNA file [H21 @2026-12-18] and free basic
matching in One-to-Many Limited [H3 @2026-12-18].

GEDmatch’s offer page, retrieved December 20, 2026, advertised free uploads from major testing sites. Confirm that the exact export qualifies for free upload and check the fee for the intended analysis tool separately. [H21 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: upload --> Use the recipe’s upload checkpoint. Verify the GEDmatch destination, authorized account access, and exactly who can see or match the kit and which result fields they can receive under the selected visibility and law-enforcement options in the current terms. Before submission, clear the original FamilyTreeDNA raw autosomal genotypes, any names or kit IDs in the file or form, and every other identifying field for transfer to GEDmatch. Require the tester’s explicit permission to process and transfer that file for the chosen options and result scope. Keep the file local if any check remains unresolved. Obtain the tester’s explicit written permission for this file and both options and clear the separate user approval before the transfer. Until the mandatory first-reply questions are answered, stop at those questions and a plan to inspect the controls before providing executable upload steps. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

GEDmatch lists FamilyTreeDNA as an autosomal upload source. For a test run by FamilyTreeDNA, check the exact export’s source, build and format against the current signed-in upload requirements. Complete the mandatory first-reply questions and upload checkpoint in Before starting. Only after each answer is established and the tester has given explicit written permission for this file, service and selected visibility and law-enforcement options, upload the compatible original FamilyTreeDNA autosomal raw file to GEDmatch for database matching. Check that the resulting kit shows as ready before moving to the matching workflow. [S94 @2026-12-20]

Never combine raw files from different people into one uploaded kit. A merged file can carry
more than two alleles at a position, so the matcher may report sharing that no single genome
supports. Coverage gained this way is not a measured relationship. Combine only one person's own
tests, and register the result as a derived kit that lists every source file. Represent an
untested person through workflows 7–8 and keep the role label. When one person has several
uploads, record which kit is active for matching and which are held aside, and name the active
kit as that person's baseline. In the cited interview, several active uploads could produce repeated
kit rows for one tester; verify the current matching controls and the rows actually returned. Match lists can also differ by source, so record the kit actually used in
every run. The [sibling walkthrough](https://www.youtube.com/watch?v=-C6gmmx8nr0) and
[interview answer](https://www.youtube.com/watch?v=zvZhuusSROY) motivate this. Current upload
validation, and the matching setting's name and effect, remain unverified.

**Privacy gate:** <!-- privacy-gate: upload --> A Superkit is a new kit of one person's genome in
GEDmatch's database: generate it only after the privacy gate in `SKILL.md`, with that person's
explicit permission for the Superkit and its privacy option, exactly as for an upload.
GEDmatch's own route for combining one person's tests is the Tier 1 tool "Combine multiple kits
into 1 Superkit", which its help scopes to results from different testing companies for the same
individual [H9 @2026-11-19], [H15 @2026-11-19]. Never select another
person's kit as an input. Register the Superkit as derived with its source kits, and name one kit
as the active baseline, as above. Compare the candidate separately with the source kit and the
Superkit. Record the SNP overlap, shared cM and segments for each run. In GEDmatch's tutorial,
one match went from roughly 194,000 comparable SNPs to almost 400,000 with identical shared cM.
Another went from 12.40 to about 21.60 cM [H19 @2026-11-19]. A kit can add comparable positions
across testing companies [S26 @2026-11-19]. Report the measured change for this pair.

When parental relatedness affects the interpretation, run the parental-relatedness check on the
relevant selected kit and store the result, its thresholds, the output it reports and its
limitations in the kit registry. The check reads only that tester's own data, so no parent kit is
required. Do not copy this kit's detected-run result to another relative; interpret its relevance
through documented shared parents, and retain each kit's own detection limits. Interpreting any run
of shared material belongs to `xdna-phasing-judgment.md` and the endogamy guidance in
`ai-for-dna-research.md`. The
[presenter's tool-order walkthrough](https://www.youtube.com/watch?v=PBL_T2TY93U) motivates the
per-kit step.

In **Are Your Parents Related?**, read a run of homozygosity (ROH) as agreement at consecutive
tested markers on the tester's two copies of a chromosome. Use the run's minimum length in cM
and minimum SNP count to distinguish flagged runs from short patches in the chromosome view
[H23 @2026-12-11]. Treat a short patch as possible chance agreement [S32 @2026-12-11].

In the two-tier AYPR graphic, use blue in the lower tier to locate runs counted in the total.
The documented display marks these runs green above and blue below, with a 7 cM length minimum
alongside the SNP minimum [H23 @2026-12-11]. Grey below means the report counted no run there,
whether the green above is a tiny chance fleck or a longer stretch worth checking against the
thresholds shown [S42 @2026-12-11].

Read run lengths and their distribution across chromosomes alongside the summary. Keep distant
shared ancestry open when the summary finds no sign of recent parental relatedness and the
chromosome view still shows scattered short stretches [S32]. Use several long runs as a lead to
investigate recent shared ancestry between the parents and leave the exact relationship open
[S32], [S33].

If AYPR reports no qualifying runs, check each parent's pedigree locally for repeated ancestors.
Collapse within either parent's line remains possible because the tool compares the tester's
maternal and paternal chromosome copies [S64], [H23].

Check older reports for long green stretches at chromosome ends above a grey lower tier. Larkin
reported that AYPR could omit these runs and that GEDmatch fixed the problem on August 27, 2025.
Rerun the same kit when an older total informed a parentage conclusion. Compare the old and new
tallies and reopen any relationship exclusions that depended on the old total [S42].

If the AYPR report displays **AYPR ciM** estimates, record the model name, its candidate
probabilities and the ROH total it used. Keep these estimates separate from any estimates based on
Cooper's fourfold ROH estimate and DNA Painter's Shared cM Tool [S45], [S46]. The methods can
rank candidates differently. Use the estimates to prioritize corroboration. Keep a candidate
relationship open if the model alone would rule it out [S42].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Entering an ROH total or candidate
relationships in an external calculator discloses a potentially living tester's genetic or
family information to the calculator provider. Answer the privacy gate in `SKILL.md` before
using an external calculator. Keep names and kit IDs in the private run record.

If the suspected undercount cannot be measured by rerunning the kit, test the relationship
ranking with plausible higher ROH totals in the same model. To test a fractional undercount,
divide the reported total by the fraction assumed to have been counted. Label each input
hypothetical and record which relationships change rank or return to consideration [S42].

If an authorized, available lookup tool accepts a retained exact kit ID, email or GEDCOM
ID, query that key and record its type and the actual lookup scope. Preserve the returned
aliases, associated kits/GEDCOMs and manager roles the comparison needs; do not copy contact
details beyond what the kit already shows to matches (Living people, in `SKILL.md`). One
email's kits need not represent one tested person. Verify tested-kit provenance separately before comparison.
Keep an empty, inaccessible or unavailable lookup unresolved under its observed scope;
it does not establish that a person or kit does not exist.

Historical example: Family History Fanatics, [User Lookup](https://www.youtube.com/watch?v=1QMQ9EgJcK0)
(2019-04-16), demonstrating Genesis; current tool, field and visibility behavior remain unverified.

When One-to-Many rows show the same masked email, leave common kit management unresolved
from that clue alone [S82], [H48]. Use kit records already available to distinguish the
tester from the manager. Handle contact information under [Living people](../SKILL.md#living-people).

When inspecting a supplied combined AutoKinship report, record which component reports
actually have results. Keep each group label with its run and report type: an AutoCluster
number and an AutoSegment number identify different groups, even when the numbers match.
Preserve every reported membership for a kit rather than forcing one group per person.
An AutoSegment member may lack AutoCluster membership in that report. In Estes's report,
AutoCluster 136 contained five segment clusters. Bill appeared in only one of them, AutoSegment
185 on chromosome 3 [S19]. Record the component, group and kit together when following a match.

For a crosswalk, retain `run_id, report_type, reported_group, kit_id, membership, result_ref`
and any supplied interval fields. Link entries through verified kit identities while retaining
each report's original labels and scope; an unresolved identity or unavailable component stays
unresolved. The crosswalk records tool output, not an ancestral assignment, a validated
predicted tree or a checked triangulation result. Use the later comparison workflows for
the pairwise evidence actually needed. This register is synthesis, not an import format. [S19]

**Artifact:** private kit registry: `kit_id, person_handle, source, kit_type, input_kits,
upload_receipt, readiness, baseline_run_id`. Run manifest: `run_id, retrieved_at, tool_label,
input_kits, build, cm_min, snp_min, match_cap, chromosome, window_start, window_end, exclusions,
other_options, parameter_capture, result_file, row_count, outcome`.

**Complete when:** each used kit has an identified origin and readiness observation, and the
known-relative control has a saved result. Record unavailable controls explicitly.

### 2. Follow a One-to-Many candidate into One-to-One

1. Run One-to-Many for the focal kit and preserve the candidate row, including the match kit,
   total/longest-segment values, source and reported overlap when present. Use kit IDs as keys;
   display names are labels. [H3]
2. **Privacy gate:** <!-- privacy-gate: export --> The saved table holds a living match's segment
   data; keep it on the user's device and delete it when the question is answered, as the
   privacy gate in `SKILL.md` says. Open the candidate's direct comparison, or enter the two kit
   IDs into One-to-One. Save the position table and, when useful, the graphics. Historical tutorials demonstrate using the
   match-list link to prefill the pair and a positions-only view for copying. [S1, H2]
3. Record every reported segment: kit pair, chromosome, start/end, cM and SNP count, with its
   run ID. Keep X comparisons in separately labeled rows.
4. When reports disagree, first verify the kit pair, exact tool/algorithm label, build, thresholds,
   segment-splitting options (hard-break prevention, mismatch bunching), match-list scope and
   readiness. Re-run with comparable exposed controls; retain both original reports. Do not lower
   the threshold simply to recover a desired match.

For an AncestryDNA or 23andMe match already in the research file, look for a counterpart in
the authorized One-to-Many results when segment coordinates would help, as Estes suggests
[S76 @2026-12-12]. Use the **Testing Company** field where displayed
[H17 @2026-12-12] to narrow the candidates. Treat matching names as leads. Apply
[DNA comparison controls](dna-comparison-controls.md) to verify the exact test before using
its GEDmatch segments with the original match's evidence, including any associated tree.
Leave the pairing unresolved if the name and vendor are all that agree.

For a legacy **Migration** value in the testing-company field, read the final letter.
Use **A** for AncestryDNA, **M** for 23andMe, **H** for MyHeritage and **F** or **T** for
FamilyTreeDNA [S76], [S77]. Preserve the middle version code verbatim [S76]. It can recur
across vendors, as in `Migration-F2-A` and `Migration-F2-T` [S70]. Use the company name
directly when the row supplies one [S76], [S77].

For a kit first seen in an AutoKinship report, look up the same kit in the authorized
One-to-Many results and use the displayed testing source where present. The Genesis tutorial
shows a separate testing-company field and two-letter prefixes that do not encode the vendor
[H24], [S19]. For a known pre-Genesis kit with no source field, use the historical prefixes
as leads: A for AncestryDNA, F or T for FamilyTreeDNA, M for 23andMe and H for MyHeritage
[S19], [S70]. If provenance stays unclear, record the source as unresolved.

When a documented paternal relative has no Family Finder match row, confirm the exact tests
and check matching participation and visibility through
[DNA comparison controls](dna-comparison-controls.md). Record the absence for the list checked.
Family Finder evaluates the longest shared segment and total shared cM when identifying matches
[H35 @2026-12-12], [H36 @2026-12-12]. Leave the reason for the absent row open when the only
additional evidence comes from GEDmatch.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The pairwise runs send both testers' kit IDs to GEDmatch
and compare their autosomal data there. Clear the gate in `SKILL.md` for both testers before
running the comparisons.

If both exact tests already have authorized GEDmatch kits, run a direct autosomal One-to-One
comparison at the displayed defaults [H2 @2026-12-12]. To look for shorter segments
[S65 @2026-12-12], make a separate run with a lower cM minimum and the same SNP settings where
the form offers that control [H25 @2026-12-12]. Keep both results through step 2 and record the
settings for each. Treat segments seen only at the lower minimum as leads and leave their
ancestral source open.

In legacy One-to-Many, open the linked **Largest** or **Largest Segment** value to prefill
the two kits in One-to-One [S26], [S49]. The legacy Tier 1 **Total cM** link opens the
relationship estimate [H31]. If the largest-segment value has no link, enter the pair in
One-to-One as in step 2.

Select **Autosomal** for chromosomes 1–22 and **X-DNA** for the X chromosome. Check the mode
even when the two kit IDs are prefilled. The 2019 Genesis walkthrough uses separate tools
[S1 @2026-12-11], [H25 @2026-12-11]. In the redesigned interface, select the mode in the combined
One-to-One tool where that form is offered [S44 @2026-12-11], [H27 @2026-12-11].

Where the One-to-One form offers **Graphics and Positions**, use it to inspect a segment table
alongside the chromosome graphic and read the colors against that run's legend. Use **Graphic
Only** for a quick scan [S1], [H25], [S43]. Adjust the window width to fit whole bars on the
screen. To locate an individual mismatch, use **Full Resolution** where offered and read the
megabase scale below the graphic. At this resolution each tick represents a SNP [S1], [H25].

When a One-to-One Autosomal segment row shows **SNP Density Ratio**, record it for that
interval. GEDmatch's 2023 release notes define the ratio as the pair's aligned SNP count
divided by the template SNP count in that interval [H26]. As Cooper suggests, use low
density to flag sparse coverage [S26]. Leave untested positions unresolved even when a
reported segment spans them.

If a segment disappears after a One-to-One settings change, check both its cM length and its SNP
count against the applied minima. Passing one minimum is insufficient [S1], [H25], [S43]. If the
report supplies a dynamic SNP minimum or bunch limit for that segment, use the values in its
row when comparing it with the other run [H26].

For an endogamous pair with many short segments, raise the One-to-One minimum length in a
separate run to see which reported segments drive the total. Use the higher minimum to focus
the review and keep the original result [S1], [H25].

For a low-overlap pair, a separate diagnostic run with both the SNP and cM minima lowered can
show which intervals are sensitive to filtering. Keep newly reported short segments as leads
pending independent corroboration. Lower minima can also admit chance matches, including in
pairs with ample overlap [S1], [H25], [S43].

When two nearby mismatch ticks split a half-matched region, inspect the reported bunch limit.
The Genesis demonstration bridges an isolated mismatch and can split the call when a second
falls inside the bunching limit [S1], [H25]. The legacy form set the default limit to half the
SNP evaluation window [S43]. Where the form exposes **Mismatch Bunching**, rerun
with the SNP threshold fixed and only the bunch limit reduced. If the calls join, record the
boundary as sensitive to that setting. Keep assay error and nearby recombinations open as
alternative explanations for the mismatch [S1], [H25].

For a gap between widely spaced SNPs, check whether a hard break split the call. The legacy
form described automatic breaks above 500,000 base positions [S1], [H25], [S43]. Keep the
baseline and rerun with **Prevent Hard Breaks** where offered, holding other settings fixed.
If the calls join, record which setting joined them and leave the unobserved span unresolved
even when both flanks are fully matched [S1], [H25].

Before preparing outreach based on a GEDmatch One-to-Many row, use the direct comparison to
identify the reported segment that makes the match worth pursuing [S1], [H25]. Take that result
to [DNA match outreach staging](dna-match-outreach-staging.md).

Before following a candidate, read the focal kit's whole match-list profile. When a kit returns
many rows with large shared totals whose longest segments stay small, open several of its top
matches' own One-to-Many lists. If those show no comparable inflation, mark the kit
`profile anomalous` and do not convert its totals into relationships. Record each kit's vendor
and export format with the observation. An
[anomalous match-list thread](https://forum.molgen.org/index.php/topic,14468.0.html) and a
[vendor-upload discussion](https://forum.molgen.org/index.php/topic,10116.0.html) motivate the
check. Neither establishes a cause (population background, chip or file artifact, or altered
data) or sets any threshold, and neither verifies which vendors' files are unsuitable.

If the top matches' own lists show the same inflation, or the tester's ancestry comes from a
documented intermarrying community, read each row's largest segment beside its total. A large total
made of small segments, with a small largest segment, is a recognized sign of endogamy and does not
support the close relationship the total alone suggests [S28 @2026-11-19]. Keep the default run.
Where the current form offers a minimum-segment setting, re-run One-to-Many with a higher minimum
as a separate recorded run. GEDmatch's 2026 guide describes the minimum as typically 7 cM,
recommends adjusting it when endogamy is suspected and gives 10–15 cM as a raised setting
[H17 @2026-11-19]. Legacy Tree recommends recalculating totals at GEDmatch under higher thresholds
and comparing the results [S30 @2026-11-19]. Cooper used 12 cM in an endogamy search
[S26 @2026-11-19]. Keep both runs and compare the largest segment with the total for the
surviving candidates. Multiple distant relationships can inflate the total. Use the endogamy
guidance in `ai-for-dna-research.md` before assigning a relationship.

For endogamy, prioritize One-to-Many candidates by their longest segment, as Dyer suggests
[S53 @2026-12-11]. Where the view offers column sorting, sort the autosomal **Largest** or
**Largest Segment** column in descending order [H17 @2026-12-11], [S44 @2026-12-11]. Verify that
the highest values appear first and read total cM alongside the ranking.

Keep every displayed match-list column as reported, but mark any estimated generation or
relationship column as derived from the shared total. A derived value is not a second
observation. Do not add it to the cM figure as corroboration, and do not convert it into a cousin
level by a fixed offset, because one total is consistent with several relationship ranges. Record
the total and let `ai-for-dna-research.md` and `unknown-parentage-wato.md` handle relationship
ranges. The [presenter's analysis of the generation column](https://www.youtube.com/watch?v=V9hvINBzZmc)
motivates this; his plotted figures are his own and are not reproduced here.

When the question turns on identity state rather than amount, also record whether each reported
region is half-identical or fully identical, and which tool reported it. Sibling-type questions
whose totals fall in an overlapping relationship range depend on this state. A segment list of cM
and SNP counts cannot supply it, and vendor exports may omit it. The
[presenter's sibling answer](https://www.youtube.com/watch?v=U27k4R4rUkY) motivates recording the
state. It does not set any threshold for how much fully identical material a relationship
requires. Send the recorded regions to `ai-for-dna-research.md` (its fully-identical-regions step) for the
relationship assessment.

To see identity state at GEDmatch, use One-to-One with graphics. Practitioner guides describe its
green bars as DNA identical on both copies of the chromosome and yellow bars as identical on one
copy [S21 @2026-11-12], [S22 @2026-11-12]. Estes (2023) names GEDmatch and 23andMe as the services that show it, not
FamilyTreeDNA, MyHeritage or AncestryDNA; a 2019 overview likewise names only 23andMe and GEDmatch
[S21 @2026-11-12], [S23 @2026-11-12]. For a pair tested at those other companies, the GEDmatch graphic is therefore the
view to use. Long green runs point to DNA shared through both parents, but small scattered green
spots also occur between half siblings: a few green spots are not evidence of full siblingship
[S21 @2026-11-12], [S22 @2026-11-12].

Where a match list reports an overlap figure, record it per row with each kit's testing source and
version. Overlap describes which positions both kits were assayed at, not shared ancestry. Keep a
missing or NA overlap value as unexplained, not as zero overlap or as evidence of no
relationship. Separately, a One-to-One shared-SNP percentage is not evidence of relatedness or
ancestry: unrelated pairs commonly show similar percentages. If you cite one, record an
unrelated-pair comparison under the same settings as a baseline and rely on the reported
segments. The [overlap discussion](https://www.youtube.com/watch?v=Ypfn6mzRbOc) and
[ancient-sample answer](https://www.youtube.com/watch?v=GEc8JVzCX5o) motivate this. Neither sets a
threshold or an expected range, or explains why values are missing.

Record the overlap cutoff each One-to-Many run applied and whether a row's overlap is
colour-flagged. GEDmatch's One-to-Many page says a pink overlap value may indicate a less accurate
match [H3 @2026-11-19]. Its tutorials raise the cutoff to drop low-overlap kits and list a
changeable cutoff among the Tier 1 features [H16 @2026-11-19], [H18 @2026-11-19]. A 2022 guide
advises against ignoring low-overlap matches outright [S29 @2026-11-19]. Cooper cautions that
overlap under 100,000 SNPs can be less accurate [S26 @2026-11-19]. Treat that as her caution.
GEDmatch's cited guides do not establish it as a cutoff. Check each flagged row in One-to-One
before relying on the total, and keep the flag in the ledger.

When One-to-Many Limited or Tier 1 shows mtDNA and Y-DNA haplogroup columns, read them as
uploader entries [H24 @2026-12-11], [S37 @2026-12-11]. Record a blank as `unreported` and
leave the kit's haplogroup unresolved.

To look for carriers of a deceased ancestor's known haplogroup, use the Tier 1 haplogroup
filter where the account offers it [H17 @2026-12-11]. Check compatible subclades in the
returned rows. If the filter matches exact labels, check more specific labels separately.
Open an attached GEDCOM in GEDmatch and trace the required paternal or maternal path using
the tree checks below. Estes's subclade hit led to a tree outside the target line
[S37 @2026-12-11].

**Artifact:** candidate-to-comparison ledger: `candidate_run_id, pair_run_id, kit_a, kit_b,
chromosome, start, end, cm, snps, comparison_type, status, discrepancy_reason`.

**Complete when:** each investigated candidate has a saved direct result, an explicit
`no segment reported under these settings`, or `unavailable`. A blank ledger cell is unfinished.

### 3. Turn a match-both lead into a checked three-kit comparison

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The shared-match shortcut sends both
testers' kit IDs to GEDmatch for comparison there. Clear the gate in `SKILL.md` for both kits
before opening the prefilled form or submitting the pair.

Where One-to-Many shows an **ICW** column, choose **Match** in the candidate's row to prefill
the focal and candidate kit IDs in **Matches One or Both** [S82 @2026-12-12], [H48 @2026-12-12],
[S83 @2026-12-12]. Check both IDs before running step 1. Use workflow 2 for a direct segment
comparison.

1. **Privacy gate:** <!-- privacy-gate: export --> The membership list names living testers;
   keep it on the user's device and delete it when the question is answered, as the privacy
   gate in `SKILL.md` says. Use the current match-one-or-both/shared-match tool to collect
   candidate C for focal kits A and B. Save that run's settings and the original membership
   list. [S2]
2. Run A–B, A–C and B–C One-to-One comparisons. The membership list does not supply the
   three chromosome-level results. [S3, H4]
3. For intervals on the same chromosome and coordinate build, record their common core:
   `core_start = max(pair_starts)` and `core_end = min(pair_ends)`. Require a nonempty interval
   in all three saved comparisons. Compute base-pair overlap only; do not convert its fraction
   into a guessed cM value or claim that a segment threshold applies to the core itself.
4. Record the status as `three pairwise intervals overlap`, `no common core`, `pair missing`
   or `unavailable`. Send the measured intervals to the interpretation recipe before assigning
   an ancestor. [H4]

If A and B share a segment but no third comparison kit is available, retain the saved A–B
segment and mark triangulation `unavailable` with the reason `no third kit` [S86], [H4].

The match-both tool's two cM thresholds, for the largest segment and for the total, decide which
people qualify as matches; they do not remove individual segments, and both were described at a
10 cM default in 2021 and 2022 (Brons, Who Are You Made Of?, last updated 2021-04-20 [S24];
Kessler, Behold Blog, 2022-11-12 [S25]). Do not lower them to equal a segment-level setting in a
later tool, such as Double Match Triangulator's 7 and 15 cM segment limits: those apply to
segments, so the two need not match [S25]. Lowering the largest-segment threshold only admits more
people whose best segment is small; with endogamy, or a long shared-match list, raise it instead
[S24], [S25].

When B is the unplaced match, look for A's documented relatives in the results for kits
matching both. Use those relatives' documented branches to decide which paths to investigate
first [S82]. Check the three pairs and the pedigrees before attributing a segment to a branch
[S67].

When A and B are the tester and a documented first or second cousin, use their shared
grandparents or great-grandparents as the first branch to investigate, as Lee suggests
[S4], [H37]. Keep the match-both rows as leads. The matches can connect through different
ancestors or segments, so check the three pairs before assigning an interval to that branch [S67].

When overlapping matches fall into two ancestral groups, tabulate the start and end positions
from every pair's comparison table and record the testing source for each kit. In one worked
case the presenter compared exact endpoints between groups that looked similar on the graphic
[S10]. Different chips can shift reported boundaries. A shared start is a reason to check the
actual overlap and all pairs. It cannot identify a parental side or a common ancestor.

**Artifact:** triplet table: `kit_a, kit_b, kit_c, ab_run, ac_run, bc_run, chromosome, build,
pair_intervals, core_start, core_end, status, interpretation_ref`.

**Complete when:** all three pair results and the common-core check are present. An unchecked
B–C comparison cannot be replaced by two overlaps with A.

### 4. Search one locus, then investigate the overlapping candidates

1. Choose a saved segment, then enter its focal kit, chromosome and coordinate window in
   Segment Search. Capture the display build, match cap, thresholds and exclusions shown. [H5]
2. **Privacy gate:** <!-- privacy-gate: export --> Segment Search results list living matches'
   kits and segments; keep them on the user's device and delete them when the question is
   answered, as the privacy gate in `SKILL.md` says. Save the returned CSV when offered;
   otherwise preserve the table and report with their run manifest. Treat every returned interval as a candidate: the search can return a segment
   that overlaps only part of the requested window. Its display color is not a pairwise test. [H5]
3. Sort by chromosome/start/end and record the actual overlap with the target window. Select
   useful candidates for Multiple Kit Analysis or workflow 3; retain the selection list. [H5]
4. If a known direct match is absent, check the run's cap, exclusions, thresholds and tool label
   against its saved One-to-One result. Compare that exact pair again. Keep an unresolved
   absence as `not returned by this search`, with both run IDs.

Legacy Segment Search reports can exclude matches above 2,100 cM [S78], [H5], [S79]. When
a close relative is missing, check the run's exclusion notice against the same pair's total
shared cM in One-to-Many [S81]. Use workflow 2 for the direct comparison and keep its
segments with the pair result.

Use the legacy Segment Search colors to scan for rough groups. Read the actual starts and
ends before shortlisting kits. Include overlapping rows that share an endpoint across color
groups, as Lee suggests [S78], [H5]. Check the shortlisted pairs over their common interval
through workflow 3 [H32].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A wider Segment Search run sends the
focal tester's kit ID and settings to GEDmatch and compares their segments with a larger pool
of living testers' kits there. Clear the gate in `SKILL.md` for the wider comparison first.

To look for more overlaps in the same window, increase the Segment Search closest-match cap
where offered, as Lee suggests [S78], [H5], [S79]. Keep the focal kit, chromosome, bounds,
build and thresholds fixed. Record both caps with their results.

To look for segments from a particular great-grandparent couple, use workflow 2 to compare
the focal kit with a documented second cousin in One-to-One, as Cooper suggests [S26]. In
that workflow's private ledger, record the couple as a candidate source for each interval
and note both descent paths. Check for additional shared lines before assigning a segment
to the couple [S60].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A fixed-roster segment comparison sends the selected living testers' kit IDs and comparison settings to GEDmatch and uses their segment data there. Clear the gate in `SKILL.md` before submitting the roster or running its pair comparisons.

From a legacy **Segment Search** or **Ancestor Projects** result, tick the rows for the
intended kits and open **Multiple Kit Analysis** where offered [S78], [H5], [S79], [S80].
Verify the roster in **Visualization Options** before proceeding through workflow 5.

In legacy **Visualization Options**, set and record the **cM Value** on the row for the
view you run when that row offers the control [S90 @2026-12-12], [H7 @2026-12-12]. Keep this
setting separate from the original **Segment Search** minimum [H5 @2026-12-12].
According to the supplied transcript excerpt, Elder suggests raising the view's minimum to
focus on longer segments [S89† @2026-12-12].

Chart the focal tester and documented matches from different testing companies on one local
diagram, as Elder suggests according to the supplied transcript excerpt [S89†]. Trace each
descent through the relevant child of the proposed couple [S62]. To test the couple as the
source of a segment, keep the closer reference match and choose a documented descendant
through a different child of the couple than the focal tester and closer match [S62]. Run the
three pairwise checks in workflow 3. Record the couple as a candidate source for the verified
common core and keep any other shared paths open [S63].

When a closer cousin's segment points to a recent couple, choose a more distant documented
cousin whose descent reaches an older couple on that line by a path that bypasses the
recent couple [S62]. Use the focal kit and both cousins as a fixed roster in workflow 5's
group **Segment Search** where offered, and locate the target interval [H7]. Check all three
pairs through workflow 3 even when the group view is unavailable [H32]. Record the older
couple as a candidate source only for the verified common core, with competing descent
paths still open [S62], [S63].

When an interval is already attributed to a branch, use it as the Segment Search window,
as Estes suggests [S59]. For a returned candidate, check the focal kit, the reference match
for that interval and the candidate through workflow 3 [H32]. Inspect the available trees
of candidates who triangulate there for the families under investigation [S59], [H32].

To test whether one partner in the assigned couple inherited the segment from a proposed
father, look among matches who triangulate on the interval for pedigrees that reach him
through a proposed sibling or paternal half-sibling of that partner, as Elder suggests [S62].
Check the collateral descent and any other shared lines. Keep pedigrees that pass only
through the couple's children as leads for the couple-level assignment [S63].

If a candidate's tree is unavailable, keep the segment result and mark the pedigree check
`unassessed: tree unavailable` in the private locus-search ledger [S59], [H3].

**Artifact:** locus-search ledger: `search_run_id, focal_kit, chromosome, build, target_start,
target_end, match_kit, returned_start, returned_end, overlap_start, overlap_end, followup_run_id,
status`.

**Complete when:** the search scope and output are preserved and every selected candidate has
its follow-up result or explicit access limitation. Do not call a bounded search exhaustive.

### 5. Freeze a tag group before Multiple Kit Analysis

1. Create a tag group for a specific comparison question, or select a fixed kit subset from a
   result table. Record the exact roster in its displayed order and mark its first kit: several
   group tools compare every kit only to that first kit, while others compare all pairs. A color
   or group name alone does not preserve the roster. [S4, H7]
2. Open the matrix view for that roster. Capture the autosomal matrix and, for
   cross-source comparisons, the SNP-overlap matrix when offered. These report shared-DNA amounts and
   common assayed-marker counts respectively; neither replaces chromosome-level pair results.
   Save row/column kit identities with the matrix. [H6]
3. Use the group's chromosome/segment views to select direct pairwise checks. Its Segment
   Search is restricted to the group rather than the broader search roster. Record that scope
   difference before comparing results with workflow 4. [H7]
4. If the group changes, give the new roster a revision and preserve the old matrix. Re-run the
   affected comparison rather than pasting fresh cells into an older snapshot.

To run an existing tag group in legacy Tier 1 **Multiple Kit Analysis**, select it in
**Tag Group Selection**, choose **Visualize**, and open **Matrices** [S38], [H6], [S41].

For a custom roster in legacy **Multiple Kit Analysis**, type the kit numbers or select from
the kits you manage on the entry form [S47], [H7]. From Tier 1 **One-to-Many**, select the match
rows and open **Visualization Options** [S47], [H7], [S48], [S49]. For an existing tag group,
let **Tag Group Selection** fill the roster and open **Chromosomes & Segments** after
**Visualize** [S47], [H7], [S48].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Tag-group changes send living testers'
kit IDs and any group labels to GEDmatch. Clear the gate in `SKILL.md` before submitting a
selection or saving changes. Check who can see the roster and labels in the account.

In legacy GEDmatch, open **Profile Management**, then **Tag Group Management**, to name
an empty group without opening Tier 1 **Multiple Kit Analysis** [S4], [H37]. Use
**Manually Add Kits** to fill it, using the number of entry slots shown. The demonstrated
form takes up to five kit numbers at a time [S4], [H37].

To identify tagged kits in legacy **One-to-Many**, display tag groups and use the group's
color as a membership cue [S4], [H37], [H18]. Change it under **Edit Group Attributes**
[S4], [H37]. Read the actual roster before relying on a color.

In legacy **Visualization Options**, check the full kit list at the top. Under **Tag Groups**,
name the group and choose **Add Tag Group with Kits** to save that selection [S4], [H37].
For an existing group, use **Add Kits** or **Remove Kits** only after checking the same list.
Each button acts on the entire selection [S4], [H37].

Open **Display/Edit Tag Group** to inspect the legacy roster. Use **Delete Kit** on the
individual member's row when removing just that kit [S4], [H37]. For a focal-kit comparison,
use **Move to First** on the intended reference and verify the resulting first kit [S4], [H37],
[H7]. An all-pairs tool uses the whole roster regardless of which kit comes first [H7].

To build a roster from legacy match-both results, select candidates from the list that matches
both focal kits. Leave known close relatives out of the selection if the question concerns
more distant matches. Submit these shared-match rows to **Multiple Kit Analysis** and use
**Visualization Options** → **Tag Groups** to save them in a new or existing group [S4], [H37].

In legacy **Chromosomes & Segments**, use the **Compact Segment Mapper** to scan a chromosome
for kits with overlapping matches to the focal kit. Use the **2D Chromosome Browser** to view
those same focal-kit comparisons by segment size and location [S47], [H7], [S48]. Send the
overlaps to workflow 3 to check whether the other kits also match each other there.

Use the legacy **3D Chromosome Browser** for comparisons among all selected pairs, including
pairs that exclude the focal kit. Choose the chromosome and rotate the graph on its X and Y
axes to inspect the pairs. For exact reported values, read the accompanying tables for total
shared cM, segment counts and segment counts by chromosome [S47], [H7], [S49].

According to the supplied transcript excerpt, Elder suggests using browser colors as length
cues [S89†]. Read the size bands against the legend in the legacy **2D Chromosome Browser** [S91]
and in **3D Chromosome Browser** views that color-code size [H7]. Use the reported values for
exact cM. In **Compact Segment Mapper**, use color or shading to identify the match kit [H7].

In the legacy group **Segment Search** graphic, use the colored mark on each black chromosome
track to locate that row's match to the focal kit, as shown in Ullrich's screenshots [S90]
and described by Elder according to the supplied transcript excerpt [S89†]. Read exact cM
from the row.

In legacy group **Segment Search**, compare chromosome, start, end and cM in the table when the
graphic shows a shorter segment overlapping a longer one. Flag the overlapping interval for
the three-pair check in workflow 3 [S47], [H7]. In the group's **Triangulation** output, read
the reported location of the match between the two kits that both match the focal kit. Use
that location to check the common core in all three pairwise comparisons [S47], [H7], [S48].

**Privacy gate:** <!-- privacy-gate: export --> A group Triangulation export takes living
testers' kit identifiers, any displayed names and segment results from GEDmatch to the user's
device. Answer the gate in `SKILL.md` first, keep the copy local and delete it when the question
is answered.

Preserve the group **Triangulation** report's trios and intervals, as Elder suggests
according to the supplied transcript excerpt [S89† @2026-12-12]. Download the report's CSV
when offered [H39 @2026-12-12]. Otherwise copy the rows to the private research log.
Keep the saved result with the run manifest.

To run an existing group through Tier 1 **My Clipboard** where offered, select it under
**Tags** and verify the **Search List** before opening the Matrix tool. Record the roster
the matrix actually used, including any truncation [S39 @2026-12-11].

For a custom **My Clipboard** roster where offered, select managed kits under **My Kits** or
enter kit numbers under **External Kits**. From Tier 1 **One-to-Many**, select the match rows
and use **Add to My Clipboard**. For a focal-kit comparison, set the **Primary Kit** and
verify it and the roster in the **Search List** [S39 @2026-12-11].

Read each **Autosomal Matrix** intersection as the pair's reported shared cM [S38], [H6], [S41].
The diagonal is the same kit against itself. In a completed matrix, record a blank off the diagonal as
`no sharing reported in this run`.

**Privacy gate:** <!-- privacy-gate: export --> A matrix download takes living testers' kit
identifiers, any names and pairwise DNA values from GEDmatch to the user's own device. Answer
the privacy gate in `SKILL.md` before downloading and delete the copy when the question is answered.

For manual clustering, download the Autosomal Matrix if the account offers a download and
open it in a local spreadsheet. Keep the original with its run settings. In a working copy,
reorder both axes in the same kit order to bring pairs that share DNA together, retaining
the numeric cM values [S38], [H6].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A clustering run sends the focal kit
selection to GEDmatch and uses living testers' kit identifiers and shared DNA values. Answer
the privacy gate in `SKILL.md` for the focal tester and affected matches before the run.

Run GEDmatch clustering for the authorized focal kit when the form offers adjustable lower and
upper shared-cM bounds [S55 @2026-12-11], [S51 @2026-12-11], [H30 @2026-12-11]. Record both
bounds and the kit cap. To see which memberships depend on the range, change one bound at a
time and compare the rosters. Scope an absent kit to that run's settings.

When the ordinary cluster chart shows one dense block of interconnected endogamous matches,
rerun the authorized focal kit with **AutoCluster Endogamy** where GEDmatch offers it
[S61 @2026-12-12], [H33 @2026-12-12], [H34 @2026-12-12]. If the form offers presets, select and record one
[S61 @2026-12-12]. Keep the original result, compare kit membership across the two runs,
and use any smaller groups as leads for pairwise checks.

Read **Generations Matrix** cells as estimates of generational distance. Use blocks of populated cells to
nominate clusters and return to the same pairs in the Autosomal Matrix for the measured cM.
Keep the estimates out of any count of independent evidence for a specific relationship
[S38], [H6].

For a focused **X-DNA Matrix**, use a roster drawn from the focal tester's reported X matches.
Scope blank cells to the pair's X comparison under that run's settings [S38], [H6].

When high autosomal cM totals fit both parent–child and duplicate-kit hypotheses, compare the
same pairs in the **Fully Identical SNP Matrix**. It reports the fraction of compared SNPs
that are fully identical. Flag near-complete agreement for a kit-identity check and keep
identical twins in consideration. Use the fraction from a documented parent–child pair in
the same run as a control when one is available [S38], [H6].

Use the **Fully Identical cM Matrix** to compare the total cM of reported fully identical
regions. Substantial regions across part of the genome fit a full-sibling hypothesis.
Near-genome-wide sharing fits duplicate tests or identical twins [S38], [H6], [S40].
A parent–child pair can have a blank cell in this matrix [S38], [H6]. Keep it in the comparison
using the autosomal total and SNP fraction. Check the One-to-One graphics through workflow 2
and verify kit identity before treating two uploads as one tester.

**Artifact:** group manifest: `group_id, roster_revision, kit_ids, selection_basis, created_at,
matrix_run_ids, segment_run_ids`. Matrix cells retain `row_kit, column_kit, value, metric,
run_id`; missing/unavailable cells remain explicit.

**Complete when:** the saved matrix has a fixed identifiable roster, labeled metrics and a
recorded scope. A matrix cluster remains a lead for pairwise investigation.

### 6. Preserve and check a triangulation run

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Triangulation run sends the focal
tester's kit ID and run settings to GEDmatch and compares living testers' genetic data there.
Clear the gate in `SKILL.md` for the testers and comparison scope before running it or changing
which kits it can draw on. A One-to-One check sends both selected testers' kit IDs to GEDmatch
and compares their segment data there. Clear the gate for both testers before running that check.

1. Enter the focal kit in Triangulation. Capture the maximum kit count, upper close-match
   cutoff, minimum segment setting, chromosome, build and cross-matching option actually used.
   Start with one chromosome when investigating a specific interval. [H4]
2. Decide explicitly whether close relatives belong in this run. Excluding them can reduce
   repetitive groups; retaining a documented side-specific relative serves a different question.
   Save the chosen cutoff and excluded roster where available. A tutorial's cutoff does not
   reliably exclude every member of a relationship category. [H4]
3. Preserve the original result rows and grouping display. For a triplet you intend to use,
   collect the three direct pair results through workflow 3. Before treating a larger set as
   one all-pairs group on a common core, check every unordered pair on that core; connected
   triplets and similar coordinates alone do not establish that property. [S3, H4]
4. Store a candidate ancestral path separately from the tool result. Naming the ancestor
   requires the documented pedigrees and interpretation review.

Use the focal kit's match list to choose the closest-match cap [S66], [H4], [H39]. If the
displayed cap leaves out matches needed for the question, raise the match-count cap in a separate
run where offered. Record the wider scope with that result.

Where the form offers an upper close-match cutoff, use each kit's observed total shared cM
with the focal tester to choose it [S66], [H4], [H39]. If close-relative groups crowd the
output, start with a lower upper cutoff and raise it in a separate run if it excludes a kit
needed for the question. Check actual inclusion where the output identifies the roster.

For an endogamous pedigree with many short segments, keep the baseline and run a higher
minimum segment length where offered, as Lee suggests [S66], [H4]. Use the longer results
to prioritize follow-up and keep the ancestral assignment open [S68].

When several reported trios overlap the target interval, prioritize longer reported segments
for follow-up, as Elder suggests according to the supplied transcript excerpt [S89†]. Keep
shorter hits in the saved run. Apply the same pair and pedigree checks to any hit used as
evidence [S92], [H32].

In the legacy display, sort by chromosome and segment start to inspect an interval and
by kit number to follow a match across intervals. Choose both views when doing both checks
[S66], [H4], [H39]. With cross-matching off, read each row as a reported trio comprising the
focal kit, **Kit 1** and **Kit 2**. Use its coordinates and length to locate the segment the
tool reports for the trio before checking the three pairs [S66], [H4], [H39].

To look for groups larger than a trio, rerun with **Cross Match** where offered, keeping the
other settings fixed [S66], [H4], [H38]. Keep the reported group labels with their rows.
If the display uses color, read it against that run's legend or group labels. Keep overlapping
rows in their reported groups until the common-core and all-pairs checks support a merger
[S66], [H4], [H38].

When two triangulated intervals adjoin, keep their bounds and memberships separate [H38]. In the
local triangulation ledger, record which shared-match clusters supplied confirmed members for each
interval. Mark any documented descendant's segment that falls within an interval or spans the
boundary [S74].

When verified trios A–B–C and A–C–D overlap on the same chromosome and build, reuse the five
saved pair results. Check B–D in One-to-One if its result is missing. Join the trios only over
the interval shared by all six pairs [S71], [H38], [H32].

When a candidate matches most of a group but some pairs report no segment, inspect whether the
available overlaps are short near the segment ends. Check the length minimum for the runs with
no segment reported. As Lee suggests, a pair's own segment may be too short to report. Leave
the candidate's membership open [S71], [H38], [S72].

If a candidate matches only part of the group, leave the confirmed roster as it stands. Consider
matches on the candidate's two parental copies, as Lee suggests. For a proposed separate group,
check any untested pairs in One-to-One. Require a common core across all its pairs and leave
the parental side open for interpretation [S71], [H38], [S72].

When the pair results have no common core, leave the shared-ancestor hypothesis open. Relatives
can inherit different segments from the same ancestor [S66], [H4], [S63].

If a checked trio contains a tester, their grandfather and one match on the same inherited
segment, keep the trio and count the grandfather-to-match comparison as one line of evidence.
The grandchild's copy adds no independent descent path to the candidate ancestor [S66], [H4], [S68].

**Artifact:** triangulation ledger: `triangulation_run_id, focal_kit, group_label, member_kits,
chromosome, build, reported_interval, checked_pair_run_ids, common_core, unchecked_pairs,
candidate_path_ref, status`.

**Complete when:** the claimed group property is supported by the saved pair checks; otherwise
retain only the verified triplets and label the larger set `partially checked`.

### 7. Make a parental-phasing experiment reproducible

**Privacy gate:** <!-- privacy-gate: upload --> Phasing creates kits from the child's genetic data
in GEDmatch using the child's and tested parents' kit IDs. Clear the gate in `SKILL.md` for the
child and each tested parent before generating the kits. Cover the derived kits and their
visibility in that permission.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Phasing comparisons send the selected
kit IDs to GEDmatch and compare living testers' genetic data there. Clear the gate in `SKILL.md`
for the comparison scope and the testers involved, including the match in a One-to-One run.

When the Phasing form accepts a single parent, use that parent's kit with the child's kit
if the other parent's kit is unavailable. Include both tested parents' kits when available
and authorized to cross-check the parental assignments [S6], [S5], [H49].

1. Supply the child and its actual tested parent(s) to the current Phasing tool. Identify the
   parent roles from the input pedigree and tool output. Save the submitted form and generated
   kit IDs; do not infer the roles from a remembered prefix convention. [S5, S6]
2. Register each output as `phased`, with the input kits and parent role attached. The output
   represents an inferred parental contribution to that child, not a measured full parental kit.
   Keep the original child's kit as the comparison baseline. [S5]
3. Compare the original and generated kits against documented relatives from each parental
   side using recorded One-to-One settings. Preserve missing and contradictory results along
   with positive ones; send them to `xdna-phasing-judgment.md` for assessment. [S6]

When reconciling a legacy Phasing ID, read its initial `P` as the phased-kit prefix, the middle
as the child's original kit ID and the final `M1` or `P1` as maternal or paternal, respectively
[S6], [S5]. Confirm the role against the saved generation report.

To screen candidates by parental side, run One-to-Many for the child's original kit and both
phased outputs when they are ready for matching. Use comparable settings and record each run's
match cap. Join candidates from the original list to the phased lists by match kit ID. Record
maternal, paternal, both or absent from both runs. Use list hits to prioritize a branch and
leave segment assignment open until checked in One-to-One [S6], [H49], [S88].

If the same match appears in an original and a phased run, compare the two kits with that exact
match kit in autosomal One-to-One using the same exposed settings. Keep both cM totals with their
run IDs. Check which segments account for a change before revising a relationship hypothesis
[S6], [S87].

**Artifact:** phasing experiment: `experiment_id, child_kit, maternal_input, paternal_input,
tool_options, output_kit, output_role, baseline_run, control_kit, documented_side,
output_comparison_run, observed_result, unresolved_issue`.

**Complete when:** every generated ID has its inputs and role, plus saved control comparisons
or an explicit `no independent control available` limitation. Generating an ID alone does not
validate the phased data.

### 8. Trial a Lazarus reconstruction with an input-group ledger

Choose the target and verify the input groups on the form. Log each input's relationship,
branch and any additional paths. A shared surname alone leaves a kit's role unresolved.
Set the target's sex where the form uses it to determine the X-chromosome count. Record
the setting and the reconstruction thresholds [S54], [H8].

For **Group 0**, prefer the tested spouse who is the other parent of the descendants used,
especially when relatives connect to both sides. If the spouse's kit is unavailable, use
relatives of that spouse who are unrelated to the target. Start **Group 1** with at least one
descendant and represent each available child branch. Prefer a child's kit and use grandchildren
to represent an untested child. If the target's parents and siblings are unavailable, prioritize
a second child branch before adding more kits from a branch already represented [S54], [H8], [S56].

For **Group 2**, start with available parents and siblings of the target, even if only one is
available. Use other non-descendant relatives, including distant matches with evidence of a path
to the target and no known path through the spouse. Record an unresolved exact relationship.
If close relatives are unavailable, try adding supported distant matches in batches and check
the coverage gained from each batch [S54], [H8].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Lazarus and its comparison tools receive
living testers' kit identifiers and use their genetic data within GEDmatch. Lazarus also receives
the group assignments. Answer the privacy gate in `SKILL.md` before submitting kits or generating
a profile. Before full processing, clear the gate for use of that profile in GEDmatch's matching
database. Verify who may compare against it or see its results.

To nominate Group 2 candidates, compare a child with the child's tested other parent in the
match-one-or-both tool from workflow 3. Start with the child-only list. A missing row for the
other parent leaves that relationship open. Check the target-side path before adding a kit
to Group 2 [S54], [H8].

Submit the authorized Lazarus roster in **Trial Run** first, where offered. Compare reconstructed
cM and retained intervals across runs, changing one input or setting at a time. For endogamy,
try a higher segment minimum. For exploratory runs, a lower minimum can surface additional
intervals. Label those intervals provisional. Use total cM to describe coverage [S54], [H8].

When choosing processing, use **No Batch Processing** for a kit intended for One-to-One only,
where offered. If One-to-Many is unavailable, check the selected mode, reconstructed total and
processing status. The documented legacy batch minimum was 1,500 cM. Below that, check whether
the kit is available for One-to-One. Select **Full Processing** only if the kit manager expressly
requests database matching, the gate covers that use and the kit meets the requirements shown
[S54], [H8], [S56].

**Privacy gate:** <!-- privacy-gate: export --> The report and input file take living testers' kit
identifiers and segment details from GEDmatch to the user's device. Keep the files local and
delete them when the question is answered, as the privacy gate in `SKILL.md` says.

Save the generation tables and summary while the report is open. If offered, download the
roster file as a separate record of the inputs [S54], [H8]. In the demonstrated report, use
Group 1 vs. Group 2 for contributions and the resulting segments table for retained intervals
[S54], [H8], [S57]. When Group 0 is supplied, check its comparison with Group 2 for intervals
marked for removal [S54], [H8], [S56]. Look up contributing kits by chromosome and start in the
final table [S54], [H8]. Keep the report with the settings from that run.

**Privacy gate:** <!-- privacy-gate: upload --> Reusing a roster file sends the input testers'
kit IDs and group assignments from the user's device to GEDmatch. Clear the gate in `SKILL.md`
for the file and every input tester before reusing it.

Upload the saved roster file for a revision when the Lazarus form offers that option. Check
the loaded groups before changing an input. Use the saved generation report to inspect the
earlier results [S54], [H8].

When a tested target is available for a control experiment, compare that measured kit with
itself, then compare the reconstruction with the measured kit using the same One-to-One
settings. Record half-identical and fully identical results separately. Check the report's
one- and two-allele SNP counts. Extensive one-copy agreement can coexist with no reported
fully identical intervals [S54], [H8].

Otherwise, use a documented relative held out of the construction and record what the comparison
can check. Without a control, mark the output `unvalidated`. Register it as `reconstructed` and
review genotype quality through `xdna-phasing-judgment.md` before using it as research evidence.

Treat a Lazarus match as a lead. An apparent segment can join reconstructed pieces from the
target's two parental sides. Check the interval against measured kits before assigning a side.
If at least one of the target's parents has tested and the question concerns one parental side,
prepare a separate trial roster with Group 2 restricted to relatives on that side. Label the output
with the intended side and keep the held-out control [S54], [H8].

**Artifact:** reconstruction ledger: `experiment_id, target_handle, input_kit, group,
documented_relationship, branch, additional_paths, settings_capture, trial_run, coverage_report,
input_file, output_kit, validation_control, validation_runs, validation_status`.

**Complete when:** each input has a justified role, the trial is preserved and validation limits
are stated. Full database processing requires a separate explicit decision by the kit manager;
the recipe does not change anyone's kit visibility or permissions.

## Run and read an AutoKinship report

### Choose the AutoKinship run and open its files

GEDmatch and Genetic Affairs list **AutoKinship** under GEDmatch Tier 1 [H40 @2026-12-12],
[H42 @2026-12-12]. Check the controls in the account before choosing settings. Use the legacy
report labels below when they match the output in hand.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> An AutoKinship run sends the focal kit
selection and settings to GEDmatch and uses living testers' genetic data and any linked tree
data there. Clear the gate in `SKILL.md` for the testers and comparison scope first.

Where the form offers a denser cluster setting, choose it for tree reconstruction [S19], [H41],
[S70]. Record the effective total-cM bounds and the closest-match cap. A match can clear the cM
bounds and still fall below the last included match. The 2022 walkthrough describes a maximum
of 500 and an upper default of 400 cM [S19], [S70]. Use the bounds and cap of the actual run to
explain an omission.

Keep the upper bound low enough to keep close relatives out when investigating distant groups.
To place particular close matches together, raise the upper bound to admit those kits and
limit the run to a small roster. Estes suggests starting with the closest 25 or 50 [S19].
Submit the authorized focal kit for AutoKinship and check that every target kit made the
selected roster before comparing ranked trees.

For a control run, choose settings that include kits for already documented relatives where
they are available. Compare the returned placements with the known relationships, including
which are supported by lower-ranked trees or omitted [S19], [H42].

**Privacy gate:** <!-- privacy-gate: export --> AutoKinship files take living testers' kit details,
genetic matches and relationship or tree information from GEDmatch to the user's own device.
Apply the gate in `SKILL.md`, keep the files local and delete them when the question is answered.

Download the AutoKinship ZIP where offered. If its main HTML opens but the component links fail,
extract the full archive first. On Windows, use **Extract All**, then reopen the HTML from the
extracted folder [S19], [S69].

In the legacy HTML, read the run summary below the chart for the match count, cM bounds and
minimum cluster size. Check the separate list of unclustered matches and use the member list to
count a group's kits. A scaled block can look small, and a qualifying match can lack other
qualifying connections [S19], [S69].

If the biggest clusters lack trees after a wide run, check for incomplete processing. Estes's
2022 walkthrough describes a ten-minute report timeout with large clusters processed last
[S19], [S70]. Record which components actually finished, using the crosswalk in workflow 1.

### Compare the trees and pairwise values

In the legacy results grid beneath **Explanation**, filter by surname to locate clusters to
inspect [S19]. Use **Common Ancestor Clusters** for the report-wide view and its cluster column
to locate a group. Use the row's **Ancestors** icon for that cluster alone, then open the
ancestor or tree link to see whose pedigrees share the entry [S19], [H43], [S69]. When only
matches share the ancestor, follow their collateral paths as leads and leave the tester's
connection open [S19].

Use the **Common Locations** table to find a tester under other places, then open the linked
tree to see which ancestors were recorded there [S19], [H43], [S69]. In a cluster's **Locations**
view, prioritize an entry that also includes the focal tree when available. Verify the ancestor
and locality in the underlying trees before proposing a shared line [S19].

Open the cluster's **AutoTree** and select an ancestor or couple to inspect the submitted
descent paths. Similar first names, surnames and birth or death years can surface a possible
identity. Verify it through the tree comparison below [S19], [H42], [H43]. When the focal tester's
tree is unavailable, inspect the matches' existing GEDCOMs for connections among them [S19], [H43].

Open the anchor icon in the legacy **AutoKinship** column and scroll through the ranked trees
[S19], [S69]. The ranking uses autosomal sharing with the focal tester and between matches.
Keep tied and near-tied placements in consideration. Evaluate X evidence and any supplied Y-DNA
or mtDNA haplogroups separately. For sibling hypotheses, check fully identical region evidence
where the report supplies it [S19], [H41], [H42], [S69].

Read AutoTree and AutoKinship cM badges as sharing with the focal tester. In AutoTree, read the
small numbers beside the badges as cluster identifiers and retain every displayed membership.
Select any haplogroup icon to see the uploader-supplied value. In AutoKinship, select a match
to see pairwise cM with other matches and the relationships predicted for those pairs in the
displayed tree [S19], [H42].

In **AutoKinship Tree**, trace the links drawn from submitted GEDCOMs and mark the placements
of matches without trees as inferred from shared DNA. Use those placements to choose a branch
for documentary follow-up. Keep the two types of link distinct in the tree-comparison ledger
[S19], [H41], [H43], [S69].

**Privacy gate:** <!-- privacy-gate: export --> A relationship matrix download copies living
testers' match identifiers, pairwise genetic values and relationship predictions from the
GEDmatch report to a spreadsheet on the user's own device. Answer the gate in `SKILL.md` first,
keep the spreadsheet local and delete it when the question is answered.

In the legacy **DNA Relationship Matrix**, inspect the reported pair relationships below the
trees [S19], [S69]. Use **Download Relationship Matrix** where offered for local spreadsheet
review [S19].

### Check the segment groups and match report

Use an AutoCluster as a lead to an ancestral line. Keep each pair's most recent common ancestor
open, even when some pairs in the block already have documented relationships. Allow the ancestor's
generation to vary across clusters. Check a segment in AutoSegment before inferring that AutoCluster
members share it [S19], [H43], [S69].

Read AutoSegment groups against the minimum overlap in cM used for the run and its triangulation
evidence. In **Individual Segment Cluster Information**, read each bar as the match's interval
with the focal tester. Record the chromosome, start and stop, and the cM and SNP count for each
interval [S19], [S69]. Use workflow 3 to confirm the same interval across the focal tester and
two matches before assigning the segment to a line.

Check the pileup report for the target interval if the archive includes it. The 2022 combined
analysis retained known pile-up regions [S19], [S70]. Record a flagged interval as such and
check which filtering the run actually used.

Select the numbered chromosome icon to see the segment's reported matches. If a close match
has no icon, check the segment reports for its intervals. In the segment-cluster table, a blank
AutoCluster column means the kit lacks that AutoCluster assignment [S19].

Open **AutoSegment** for a cluster and hover over the dark bars in the legacy chromosome view
for match details. Compare the segment groups listed wholly inside that AutoCluster with those
only partially linked to it before attributing the segment to the full shared-match roster [S19].

For one kit, open its match-focused report from the AutoCluster member list. Sort by cluster,
shared-match count, cM with the focal tester or name as the question requires. In **AutoCluster
Cluster member Information**, use the selected match's pairwise cM with other members to prioritize
follow-up for that match. In the 2022 match view, orange bars marked segments shared with the
focal tester outside a segment cluster. A clustered interval reports triangulation among the
focal tester, the selected match and at least one other tester. Check the three pairs before
using that interval as evidence for a shared line [S19], [S69].

## Search a geographic Ancestor Project

According to the supplied post excerpt, the author suggests looking for DNA matches in a group
focused on the locality under study [S34† @2026-12-11]. In GEDmatch **Ancestor Projects**, check
which places the project covers and what its admission criteria require [S35 @2026-12-11],
[S36 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: link --> A membership request can disclose the tester's
kit ID and the ancestry details supplied to GEDmatch and the project's administrators
[S36 @2026-12-11]. Check what project members could see or compare after admission and answer the
privacy gate in `SKILL.md`, including explicit permission for the data and audience. Once the
gate is cleared, submit the tester's kit for project membership.

If the project row lacks **Join**, check the project card for its published application route
[S78 @2026-12-12], [H5 @2026-12-12], [S36 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: contact --> A private membership inquiry discloses the
user's sender identity and interest in the project to its administrator. Clear the gate in
`SKILL.md` before sending it.

If the tester needs to ask how to apply, send a private membership inquiry only through a
route allowed by the Living people rule in `SKILL.md`. Stage it through
[DNA match outreach staging](dna-match-outreach-staging.md) and keep kit IDs and segment
results out of the inquiry.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A project segment search sends the
focal tester's kit ID and filters to GEDmatch and compares their segments with participating
testers' kits there. Clear the gate in `SKILL.md` before running the search.

When the project offers **Segment Analysis**, run it for an authorized kit admitted to that
project [S80 @2026-12-12]. For a known locus, set the chromosome and lower and upper positions
where offered [S78 @2026-12-12], [H5 @2026-12-12]. Choose the segment threshold and sort order
where offered and record them with the project name [S35 @2026-12-12], [S80 @2026-12-12]. The
comparison searches the project's participating kits [S35 @2026-12-12], [S36 @2026-12-12]. Check
selected pairs in One-to-One through workflow 2. Treat project matches as leads for comparing
documented pedigrees in the locality. Keep the shared branch and locality unresolved until the
evidence supports them. Scope a missing match to this project run.

When interpreting few or zero hits, record the displayed project kit count when available
and count the distinct returned kits separately. Read both counts within the project's
membership and the settings used for that run [S78], [H5], [S80].

## Compare trees through GEDCOMs

A tree comparison proposes a common ancestor for a DNA match; it does not test one. Use these
steps to make the proposal and then test it.

For one existing match, check the **Ged** column in **One-to-Many Limited** for an attached
GEDCOM or WikiTree pedigree [S76 @2026-12-12], [H3 @2026-12-12]. Use an available pedigree as
a lead for the ancestor and descent-path checks in step 4. If the column displays no link,
record that for the view you checked and leave other tree availability open.

1. **Privacy gate:** <!-- privacy-gate: upload, link --> A GEDCOM upload places a family tree, linked to
   a tested person's kit, on GEDmatch, where other users' tree tools search it [H12 @2026-11-19].
   Before uploading, answer the privacy gate in `SKILL.md` for the tree's living people and the
   linked tester. Export ancestors only, as Cooper recommends [S26 @2026-11-19].
   Remove anyone who may be living unless that person permits the upload.
   GEDmatch's help says people marked living are hidden from everyone except the GEDCOM's owner,
   and that the upload takes a plain-text `.ged` file [H14 @2026-11-19]; hidden people's data
   still leaves the user's device. Record the GEDCOM number assigned and the kit linked to the tested person's place in the tree;
   the common-ancestor search needs that link [S27 @2026-11-19].
2. Choose the tool for the question and record its inputs. GEDmatch's tutorial describes a
   two-GEDCOM comparison that takes two GEDCOM numbers and checks only those trees, a search of one
   GEDCOM against all uploaded GEDCOMs, and GEDCOM + DNA matches, which limits a kit's match list
   to matches with an attached tree [H12 @2026-11-19]. Its most-recent-common-ancestor (MRCA) tool
   searches the trees of a kit's DNA matches and takes the number of kits searched, a minimum cM
   and a match score [H13 @2026-11-19]. A 2022 guide calls that search a Tier 1 tool
   [S27 @2026-11-19]. Cooper also described the pairwise comparison and the subscriber search
   across matches' trees [S26 @2026-11-19]. Check the current home-page marking.
3. **Privacy gate:** <!-- privacy-gate: export --> The MRCA result lists living matches' kit
   numbers, names and email addresses [S27 @2026-11-19]. Keep it on the user's device, do not
   copy match email addresses into the research record (Living people, in `SKILL.md`), and delete
   it when the question is answered, as the privacy gate in `SKILL.md` says. Save each run's tool,
   GEDCOM numbers, linked kit, kit count, minimum cM and match score with the result.
4. Compare a proposed ancestor's birth date, birthplace and relatives in both trees. In the
   GEDmatch tutorial, a pair sharing 35 cM returned the same ancestor name but the birth date
   and birthplace differed [H13]. Keep the candidates separate until records link them. Even
   a documented common ancestor may represent only one of several relationships [S27]. Check
   the pair in One-to-One and verify every generation on both paths. In another single-segment
   case, Cooper's tree comparison reached thirteenth-century Norway. She suspected a closer
   undocumented connection [S26]. Leave the segment's source unresolved and send competing
   paths to `evidence-proof-judgment.md`.

**Privacy gate:** <!-- privacy-gate: upload --> A direct FamilySearch import sends relatives'
pedigree data, potentially including living people, from FamilySearch to GEDmatch. Inspect the
requested access, people, fields and destination visibility before authorizing the transfer.
Answer the privacy gate in `SKILL.md`. If you cannot limit the transfer to the cleared data,
use the ancestor-only file route in step 1.

Where **Add Data** offers a FamilySearch import, use that route for the cleared pedigree
[S82 @2026-12-12], [S84 @2026-12-12]. Check the scope for descendants as well as ancestors.
The original release included a generation of descendants for each imported ancestor
[H33 @2026-12-12]. After clearing step 1's link checkpoint, associate the imported tree with
the intended kit and verify the tested person's place in that tree.

If an imported entry for a deceased ancestor shows `?` followed by the surname, compare the
name fields with the original FamilySearch profile. Check the source middle name for
characters missing from the import. Keep the original spelling in the research record and
leave the cause of the discrepancy open [S82].

For common-ancestor leads within clusters, open **AutoTree Clustering** where offered in
GEDmatch Tier 1 [S51 @2026-12-11], [H28 @2026-12-11]. The legacy sidebar labels it **Clusters
With AutoTree, Closest to Single Kit Version** [S50 @2026-12-11], [S51 @2026-12-11]. Select the
focal GEDmatch kit and enable **AutoTree**. In the results, open **AutoTree AutoCluster Analysis**
to inspect leads from the cluster members' linked GEDCOMs [S51 @2026-12-11].

A common ancestor in two matches' trees may be off the line they share with the focal tester.
Check the proposed ancestor and each path using step 4, and keep cluster members without linked
GEDCOMs in the research roster [S51].

In the ancestor-only GEDCOM prepared under step 1, keep documented places for deceased ancestors
when using the resulting AutoKinship location report to compare where the pedigrees intersect [S19].

**Artifact:** tree-comparison ledger: `run_id, tool_label, gedcom_a, gedcom_b, linked_kit,
match_kit, settings, candidate_ancestor, generations_a, generations_b, match_score, pair_run_id,
path_check, status`.

**Complete when:** each candidate ancestor has a saved pair result from workflow 2 and a checked
documentary path, or is marked `tree overlap only`. A returned name is not a confirmed common
ancestor.

## Hand off interpretation

Use `genealogy-research-recipes` → `xdna-phasing-judgment.md` for segment trust, triangulation, X,
phasing and reconstructed-kit quality; `ai-for-dna-research.md` for endogamy, multiple descent
paths and selecting relatives; `unknown-parentage-wato.md` for placement hypotheses; and
`evidence-proof-judgment.md` for documentary identity and conclusions. Pass the preserved
run records with those requests.

**Privacy gate before painting:** <!-- privacy-gate: third-party-tool --> The measurements carry other testers' segment data. Before
passing them to DNA Painter, answer the privacy gate in `SKILL.md`: require
explicit permission covering this action, this destination and each person's data, and strip
identifiers the map does not need, as
[AI for DNA research](ai-for-dna-research.md#verification--privacy-discipline) requires. If
permission is unclear, keep the measurements in the local run records. With that permission, pass
verified measurements to the painting workflow in DNA Painter.

When mapping X sharing, use the same pair's separate X-DNA result from workflow 2. Once the
painting gate covers both testers' X coordinates, send the verified X segment rows to DNA Painter
as Estes suggests [S76 @2026-12-12]. Keep them labeled X and confirm that the map places them on
the X chromosome [H47 @2026-12-12].

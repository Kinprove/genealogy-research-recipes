---
id: "dna-comparison-controls"
title: "DNA comparison controls across services"
summary: "Reconcile conflicting DNA results across testing companies and tools with exact tests, controls and marker coverage."
kind: "judgment"
scope: {"platforms": [], "tasks": ["an absent match, raw-file X coverage, PAR/build ambiguity or doubled totals."]}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "DNA-COMPARISON-CONTROLS-01", "text": "If the expected positive is missing, investigate the query, selection and processing before interpreting an empty list."}]
handoff: ["ai-for-dna-research", "gedmatch-practical-dna-workflows", "xdna-phasing-judgment"]
checked: "2026-10-18"
checked_basis: "checked 2026-10-18"
capabilities: {"browse": [], "local_script": [], "extensions": [], "data_transfer": ["export", "third-party-tool", "upload"], "contact": []}
router: {"section": "DNA", "group": "DNA reasoning", "order": 200}
---

# Recipe: DNA comparison controls across services

## Contents

- Goal
- Resolve the tests and the search
- Establish what could have been observed
- Reconcile rows before interpreting totals
- Handoff

## Goal

Decide what agreement, an absent match, or a changed shared-cM total can establish
when comparing services or exports. Use before treating another service as a control
for a reported pair. These are measurement checks; segment validity and ancestral
attribution remain separate questions.

## Resolve the tests and the search

Identify both actual tests, their tested people, source/generation and selected kit
IDs. A person may have several tests; an available test of that person does not show
that the requested test was uploaded, processed or selected. Repeated downloads or
uploads of one test do not provide independent tested relatives.

A lab can attach another person's genotypes to the expected kit number [S31, S32]. If a
result conflicts with a documented close relationship, check whether the data fit the named
tester using already available results from a separately collected test of that tester or
comparisons with independently identified close relatives. Leave the attribution unresolved
if that evidence is inconclusive.

A surname search can retrieve an ancestral surname rather than the tested person's
name. MyHeritage documents both as search targets. Inspect the returned card's own
person and kit, and use spelling or script variants as leads rather than identity
proof. A search miss with unresolved kit identity leaves the control unavailable. [H1]

When looking for the same match on another service, review the displayed names in the
authorized list for variants already known for that tester [S22 @2026-12-12]. AncestryDNA can show a
username [S24 @2026-12-12], and 23andMe can show initials [S25 @2026-12-12]. Use the
available kit and pedigree evidence to confirm the pairing. If only the name search failed,
record the search miss and leave the match's presence on that list unresolved.

When a same-surname Y-DNA match appears too distant for the proposed relationship
and the families lived near each other, check the autosomal results already available
for the same two testers, following the advice reported in the transcript excerpt [H44†].
Use the amount of autosomal sharing to assess whether a closer relationship fits [H45].
Require segment and pedigree evidence before assigning the autosomal sharing to the
direct paternal line [H46].

Check the query or comparison with a known positive on the same selected kit and
scope. Choose a control that exercises the operation being relied on: retrieving a
close relative does not establish sensitivity to a small segment, X coverage, or
correct behavior for every other kit. If the expected positive is missing,
investigate the query, selection and processing before interpreting an empty list.
This control procedure is original methodological synthesis, not a vendor guarantee.

When autosomal match lists differ in size or in which branches they cover, check what is
known about the size of each service's tester database and its representation of the
ancestral population under study [S27, S28]. Leave relative assay or matching sensitivity
unresolved when you have only list counts.

If a surname search yields no lead or you can assign matches to only one parental side, check
the tester's available match lists on another service [H52]. Repeat the surname search there or
look for matches you can assign to the missing side. Record the service, kit, date and search
scope for each list, and report a miss only within that scope.

One researcher reported that only one of the services she tried surfaced the surname [H50], and
another reported maternal-side leads in a later database after identifying matches on only her
paternal side in two earlier tests [H51].

Check the tester's kit history for a prior transfer before recommending another autosomal
test at that service, following advice reported in Bardige's transcript excerpt [S43†].
Use the transfer's existing match list if it answers the question [H53, H55]. If a direct
test shows a possible self or identical-twin match, verify who took each original test.
Record both kit IDs under one tester when the kit history confirms a self-match [H32].

**Privacy gate:** <!-- privacy-gate: upload --> A raw DNA transfer sends the tester's genotype file
to the receiving matching service. Answer the privacy gate in `SKILL.md` before transfer or before
sending the tester's sample to a new testing company.

If the tester has no usable list on the second service, check whether it accepts the exact raw file
version for matching before uploading the tester's raw DNA file. If transfer is unavailable, consider
a separate test with that service under the privacy gate. FamilyTreeDNA lists supported file versions
for transfers into Family Finder [H53 @2026-11-22]. MyHeritage has closed new uploads
[H54 @2026-11-22]. An eligible prior upload can still provide a match list [H55 @2026-11-22].

If the search depends on distant Family Finder matches, consider taking FamilyTreeDNA's
own test under the privacy gate even when the tester has an eligible transfer file. This
follows Estes's advice to test with the service where you plan to use the match list
[S11 @2026-12-11]. FamilyTreeDNA says coverage differences can leave a transfer with
fewer matches than its own test, mainly among distant relatives [H53 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Running known-unrelated pairs through a
comparison tool moves the genetic data of those testers, who may be living, into that tool;
answer the privacy gate in `SKILL.md` first.

When sharing appears only under relaxed settings, add a known negative. Run the same tool
and lowered minimum segment size on pairs documented as unrelated within the time frame of
interest. If those pairs show similar summed small-segment totals, the relaxed total does
not distinguish a genealogical connection. Do not turn it into a predicted relationship, or
assign it to a tree line without records or segments above the usual minimum. The
[unrelated-pair demonstration](https://www.youtube.com/watch?v=ZqK9b2Vt6gQ) motivates this
check; its pairs are anecdotal, not a measured false-positive rate or a vendor threshold.

## Establish what could have been observed

Keep the tool, date, exact pair, readiness, chromosome scope, coordinate build and
exposed reporting/filter settings with the result. Check usable shared markers in
the interval being tested. GEDmatch's SNP-overlap matrix describes common marker
coverage across the kits; a genome-wide count does not establish local coverage or
whole-test equivalence. No-calls are not observations of a matching genotype. The
Family Finder 5.0 white paper explicitly distinguishes genotyped/imputed calls and
does not count a no-call as a matched SNP. [H2, H3]

When the two reported parent–child totals differ slightly, check the vendor and chip
generation of all three kits [S15]. Compare the usable shared markers for each pair on
the autosomes contributing to the gap [S16]. Keep the cause unresolved if the available
data cannot isolate a coverage or reporting difference.

For a result labeled next-generation sequencing (NGS), identify the exact test and
whether it used a targeted panel or whole-genome sequencing (WGS). Check a panel's
documented target regions for the locus in question. Treat a locus outside those
regions as outside the test's scope, even when the panel has deep coverage. [H59, H60]

Record whether a test's mean sequencing depth is averaged over the whole genome or
over its target regions. Individual sites within that scope can have more reads, fewer
reads or zero reads [H67, H68]. When read quality and calling methods are comparable,
give a genotype more weight when more usable reads support its alleles [H68].

Inventory each raw file before using it as comparison input. Record its download or generation
date, header, any lab batch or results date shown, and per-chromosome counts of rows, calls and
no-calls, including X, Y and MT. A vendor name, format label or header method tag does not fix
the marker set. Downloads of one kit at different times can differ, and assay generations change
under one label. Before using one file in place of another, compare the two directly for SNPs in
common and SNPs unique to each. Zero rows for a chromosome make that input unavailable, not a
negative result. Keep the file's own counts separate from the usable or slimmed counts a tool
reports after upload. The [raw-file SNP-count comparison](https://genarchivist.net/showthread.php?tid=2449),
[re-download header discussion](https://genarchivist.net/showthread.php?tid=1739),
[method-tag discussion](https://genarchivist.net/showthread.php?tid=1999),
[added-rsID download comparison](https://genarchivist.net/showthread.php?tid=729) and
[Family Finder generation discussion](https://genarchivist.net/showthread.php?tid=2412) motivate
this. They establish no vendor policy, batch cutoff or effect on matching. [H12, H13]

For a saved AncestryDNA file, check the header for the test method or array version. For
a saved 23andMe file, check its filename for a version tag [H53 @2026-12-12]. For the
result currently shown in an authorized 23andMe profile, check **Account Settings →
Personal Information** [S23 @2026-12-12]. Leave the version unknown when you cannot tie
it to the specific result under comparison [S22 @2026-12-12].

When an array result omits a SNP, check the exact chip version's marker list, including any
custom markers added by the testing company. Mark loci without a probe as untested by the
array. If the design includes the locus and the file has no usable call, leave the genotype
unresolved. If the marker list is unavailable, leave assay coverage unresolved. [H59, H61, H62]

Check for imputation across chip versions even when both kits come from the same vendor.
Family Finder Matching 5.0 imputed to a common marker set across supported chip types and
versions [H3]. Give a segment less weight when its support depends heavily on imputed calls,
especially across a long gap in directly observed markers [H64, H65]. If imputation leaves a
marker without a usable call in one kit, keep that locus unresolved even when the other kit
has a measured call [H3, H64].

For a Family Finder match, record whether each kit came from the targeted sequencing panel,
an earlier chip or a transfer [H64 @2026-12-11]. The panel reduces reliance on imputation,
and FamilyTreeDNA still uses imputation to bridge transferred results across platforms
[H66 @2026-12-11]. Check the older or transferred kit's coverage before counting the interval
as directly observed in both kits.

For a transferred Family Finder kit, confirm which results had posted when each match list
was generated. A completed Family Finder NGS upgrade supplies newly sequenced panel data
[S13 @2026-12-11]. The legacy autosomal transfer unlock uses the transferred data
[S14 @2026-12-11]. Date any saved pre-upgrade list separately from the post-upgrade list
even if both have the same kit ID.

Read Family Finder's sequencing depth over the targeted panel [H67 @2026-12-11].
FamilyTreeDNA documents about 280 million targeted bases, including the earlier GSA
chip's markers. For compatibility, its autosomal download still reports substantially
the same SNP set as the chip [H69 @2026-12-11]. Use the calls present in both files for
the comparison.

If a locus is missing from a saved Family Finder NGS file, record it as unreported
in that file. The panel targets more sites than the autosomal download reports
[H69 @2026-12-12], even when the upgraded file contains more SNPs than the earlier
microarray file [S49 @2026-12-12]. Use read evidence at the locus to establish whether
it was sequenced.

For X, distinguish raw-data coverage from the service's displayed matching scope.
The presence of X-labeled markers does not establish usable coverage of a particular
non-PAR interval. Identify PAR using
the test's actual build: the Genome Reference Consortium lists different boundaries
for GRCh37 and GRCh38. Ordinary no-father-to-son X routing concerns non-PAR; PAR can
recombine between X and Y. Check the parent's and child's usable coverage of the
same interval before treating an absent parental segment as a contradiction. [H4, P1]

When a GEDmatch kit's sex label conflicts with the tester information, verify which upload
produced the label. Use any saved GEDmatch results from separately collected AncestryDNA tests
of the same tester to check whether the discrepancy recurs. Inspect the source file locally
[S34] and use autosomal comparisons to check for a possible kit swap.

In a saved AncestryDNA export that uses numeric sex-chromosome labels, look for X under `23`
and Y under `24` [S34, S35]. Treat `0` in an allele column as a no-call [S36]. Read `D` as a
deletion call in that format [S35].

For this check, tally differing allele pairs among usable non-PAR X calls. A mix of same-base
and different-base calls can fit two X copies, and same-base calls throughout can fit one
[S34, S37]. Tally usable calls across the full non-PAR Y block, including after any run of
no-calls, and record where they cluster [S34, S37]. Keep a missing Y block distinct from a
present block with no usable calls. Use the patterns to check the input and leave chromosome
structure unresolved.

| Observation | Supported report |
| --- | --- |
| Exact test not identified, not uploaded, or inaccessible | Control unavailable |
| Failed query, failed comparison, or processing incomplete | No completed comparison result |
| Relevant interval has no usable shared input | This input cannot test the interval |
| Tool omits the chromosome or requires another qualifying result | Claim outside this tool's observable scope |
| Completed comparable run reports no qualifying segment | No segment reported within the recorded scope and limits |

When checking an AncestryDNA shared-match cluster against existing segment reports from
another service, keep the full AncestryDNA cluster roster. Mark each member without a
verified kit or usable comparison on that service as `untested` for that check [S41].
Limit segment findings to the pairs and intervals the reports cover [S42].

Two documented examples show why scope matters. MyHeritage's app browser describes
autosomal chromosomes; its silence does not test an X-only claim. FamilyTreeDNA's
X-Matches list requires qualifying autosomal sharing, so absence from that list can
occur despite X sharing. These are documented tool behaviors, checked 2026-10-18;
recheck the actual service rather than extending them to every raw-file generation
or future interface. [H5, H6]

This table, checked 2026-11-06, shows how five services report X-DNA. Use it to decide
whether an absent X match is an observation and whether a vendor total must have X removed
before it is combined with another service's autosomal total.

| Service and view | What it reports about X | X in the main shared total? |
| --- | --- | --- |
| 23andMe DNA Relatives | Compares autosomes and X; an X segment counts among shared segments (a male shares 23 segments with his mother) | Help does not say whether the percentage includes X. For shared cM, see [the 2022 convention](#reconcile-rows-before-interpreting-totals). |
| FamilyTreeDNA Family Finder | X Match column, only for matches that meet the autosomal minimum | No: X cM do not count toward overall shared cM |
| GEDmatch One-to-Many and One-to-One X | One-to-Many "(X-DNA) Total cM" and "(X-DNA) Largest" columns; a separate One-to-One X tool | Reported in separate columns; help does not say outright that the autosomal total leaves X out |
| AncestryDNA | No X match data; its 2025 matching white paper describes matching steps on the autosomes only | Not applicable |
| MyHeritage | Matching uses autosomal DNA; the chromosome browser does not show X | Not applicable |

A service's lack of X reporting does not establish that the raw file lacks usable X
markers; check the file itself before treating X as unavailable. Recheck a row before
relying on it. [H6, H23–H28]

**Privacy gate:** <!-- privacy-gate: upload --> Uploading a raw file gives GEDmatch the tester's
genome and, under its settings, shows the tester in other users' match lists; answer the privacy
gate in `SKILL.md` for each tester whose file would go.

AncestryDNA and MyHeritage report no X matches, but Estes (2023) notes that their raw files
included the X [H29 @2026-11-12]. To compare X for a pair tested there, upload both raw files to
GEDmatch, which accepts both companies' files, and run its One-to-One X, which compares only the X
chromosome [H30 @2026-11-12], [H31 @2026-11-12]. Check each downloaded file for X rows before
uploading it: GEDmatch notes that MyHeritage changed its raw-data download from 31 December 2025
[H30 @2026-11-12].

A result below a reporting floor need not appear. The smallest match in an old
export does not establish the service's current admission rule. Differences in
marker coverage, maps, phasing, imputation, joining and filters offer possible
explanations for disagreement; the discrepancy alone does not select its cause.
Family Finder 5.0 is one documented example of processed output, not an unfiltered
reference instrument. [H3]

When a tool applies both a genetic-length minimum and a matching-SNP minimum to a
segment, check both before interpreting a missing row [S15, S2]. If the report gives a
row-specific SNP threshold, use that value [S17]. Record which minimum the segment
misses, or leave the filter effect unresolved if a required value is unavailable.

When a pair is missing from a match list, check whether the service requires one segment
to reach a qualifying length. For a listed pair, check which shorter segments count toward
its total, following the distinction reported in Southard's article excerpt [S33†]. Family
Finder Matching 5.0 required at least one 7 cM segment for match admission, with a threshold
that could be higher depending on the endogamy score [H3]. Segments as short as 6 cM could
contribute to a listed match's reported total [H3].

For conflicting match reports, consult each service's white paper for the matching
workflow, following the advice reported in Shannon Combs-Bennett's interview excerpt [H48†].
Record the paper's date or version and the processing step that could affect the result.
For example, Figure 1.4 of AncestryDNA's 2025 matching white paper places Timber filtering
after segment matching [H49]. Leave the processing effect unresolved when the documented
workflow cannot be tied to the report.

When the missing match is a tested relative documented as a second cousin or closer, do not stop
at reporting floors and settings. First confirm that the comparison exists: both kits are in the
same database, both take part in matching, and neither match is hidden. A confirmed zero in
autosomal sharing at that distance is then a strong signal that the documented relationship is
wrong or that a kit is not its tester's own; beyond that distance, read the missing match only as a
clue. An absent X match alone carries no such signal: X follows its own inheritance path, and a
father passes no non-PAR X to his son (see [X and phasing judgment](xdna-phasing-judgment.md)).
Locate the break with relationship-specific DNA evidence before recording misattributed parentage,
as
[family-level DNA reasoning](ai-for-dna-research.md#what-to-never-trust-or-delegate-verify-or-dont)
describes.

If the competing pedigrees predict fourth cousins and a close half relationship for the same
pair [S55], treat a verified autosomal non-match as strong evidence against the half-sibling,
half-niece or half-nephew, or half-great-niece or half-great-nephew path only if the comparison
could reliably detect sharing typical of that relationship [S56]. Keep the fourth-cousin path
open for pedigree confirmation because fourth cousins can share no autosomal segments [S57].

When a documented cousin is missing from one service's list, check the same two testers
in an already authorized list from another service, following the comparison reported in
Bardige's transcript excerpt [S43†]. If the second service lists the verified pair,
record the shared cM there. Keep `not shown` for the first service, leave its cM blank,
and leave the reason for the omission unresolved [S44, S45].

When one match person appears under several kits (different chips, a self-converted file, a
sequencing extract), keep a separate row for each kit against the same tester. Record its
platform, any conversion before upload, any imputation by the receiving site, and the
compared-SNP overlap. Do not adopt the highest or first-listed total; record the spread across
kits as unresolved variation for this pair. A
[multi-platform kit comparison](https://forum.molgen.org/index.php/topic,10116.0.html) and a
[converted-upload discrepancy report](https://forum.molgen.org/index.php/topic,10423.0.html)
motivate this step. Neither shows which value is correct or establishes the cause. [H18, H19]

Before assigning a parent or sibling, compare tester names, managers, original vendors and prior uploads. Estes reports that a tester’s earlier test appeared to be a parent match and that one person’s two vendor uploads appeared to be two sisters [H32 @2026-11-12]. GEDmatch flags an identical upload, but accepts two vendors’ kits for the same tester [H33 @2026-11-12]. Where identity-state data are available, a self-match or identical twin should be fully identical across almost all comparable autosomal regions. A parent and child typically share one copy across those regions. Resolve the kit identities before recording the relationship.

For degraded, forensic, artifact or heirloom-derived kits, record the reported call rate or
processing status with each result, and treat segment count, endpoints and total cM as
uncertain readings rather than full-coverage input for relationship prediction; the
[investigative-genealogy discussion](https://www.youtube.com/watch?v=3xodviufcG4) and the
[heirloom-kit example](https://www.youtube.com/watch?v=lMnm4UjIO60) motivate this but supply
no validated call-rate cutoff, SNP-density threshold or error bound.

When an AFMES-AFDIL SNP-capture report compares degraded remains with a reference
tester, read the autosomal prediction as based on genotype likelihoods [S52, S54].
Record the predicted relationship, its reported likelihood ratio and posterior
probability, and the number of overlapping autosomal SNPs used after filtering [S53].
When comparing with a shared-cM report, compare the relationship hypotheses each
result supports. Leave shared cM blank for the likelihood-based result.

**Privacy gate:** <!-- privacy-gate: upload --> A retest sends the tester's sample to the new testing
company. Uploading the replacement file sends that tester's raw genotypes to GEDmatch. Answer the
privacy gate in `SKILL.md` for each transfer.

If poor genotype data make a GEDmatch **Are Your Parents Related?** (AYPR) result unusable,
leave parental relatedness unresolved [S4, S5]. Use a usable test from another company for the
same tester. If none is available, check the proposed test's raw-file compatibility with
GEDmatch before retesting the same person with another company [S7]. If the replacement test
has no GEDmatch kit, upload its raw file. Run AYPR on the replacement kit and keep each result
tied to its own kit ID [S4, S6].

Before treating DNA from a licked stamp or envelope as the presumed writer's, establish whose it
is. Another person may have moistened it, such as a child asked to do it or the postmaster, or a
sponge may have been used [H34]; the item can also carry DNA from someone else as contamination
[H35]. Compare the result with a known close relative of the presumed person, and record the
depositor as `unconfirmed` until the result fits that relationship.

When a sequencing report omits a variant or supplies an imputed genotype, inspect the
aligned reads already available locally at that locus. Record the site's read depth and mark
a zero-read site as uncovered, even if the report supplies an imputed call. Keep the imputed
estimate and any read support for its alleles separate. Leave read depth unresolved if the
aligned reads are unavailable. [H59, H63]

For a kit derived from whole-genome data, treat the FASTQ or BAM/CRAM as the source and each
uploaded chip-style file as a separate derived input. Record the alignment build, the extraction
template and its build, the conversion tool, and which derived file went to which service.
Extract in the comparison data's build instead of relying on a liftover. A variant-only VCF omits
reference-matching positions, so a missing position is not a measured reference call, and a BAM
rebuilt from such a VCF adds no coverage. Before reading matches or an empty list, check the
summary statistics: no-call share, autosomal heterozygosity, and X/Y calls against known sex. An
all-no-call file or implausible heterozygosity marks the derived file as unusable input, whether
from the derivation or the source data; report the control as unavailable. The
[WGS-extraction discussion](https://forum.molgen.org/index.php/topic,14971.0.html),
[WGS-to-chip conversion discussion](https://genarchivist.net/showthread.php?tid=1345),
[conversion-before-upload advice](https://genarchivist.net/showthread.php?tid=939) and
[sequencing-file quality warning](https://genarchivist.net/showthread.php?tid=106) motivate this.
They give no thresholds, liftover error rate or measured loss, and the symptoms do not identify a
cause. [H14, H15, H16, H17]

For a chip-style WGS conversion, measure the missing-call share against the autosomal sites
in the exact extraction template. Count absent sites and no-calls before any gaps are filled
[S12]. Keep inferred values separate from the observed calls [H3]. If the template or the
original calls are unavailable, record the missing-call share as unknown. Leave match
evidence unresolved where it depends on substituted calls whose support cannot be checked.

Treat WGS data and reformatted files as ineligible for FamilyTreeDNA's autosomal transfer.
Its rules require an original file from a supported test [H53 @2026-12-11].

Use a low-pass WGS genotype file alongside a microarray file for autosomal SNP comparison
at markers with usable calls in both files. Identify imputed calls where the information is
available. If the comparison requires multiple reads supporting a variant, count usable
reads for that allele at the locus in the sequencing data. [H59, H63]

When a MyHeritage comparison cites about 700,000 SNPs, confirm that the kit used the legacy
GSA chip before recording that figure as its design count [H47, H38]. Use the kit's own calls
to establish coverage in the interval under comparison.

Check whether the MyHeritage raw-file header identifies a chip or a whole-genome sequencing kit. MyHeritage reports using 2× mean sequencing depth with imputation [H36 @2026-11-14], [H37 @2026-11-14], and offers the standard genotype file and a separate CRAM for WGS kits, including new samples processed from January 2026 [H38 @2026-11-14]. A mean of two reads leaves some sites unread and others with only one read. Even at a heterozygous site, two independent reads can sample the same allele [H39 @2026-11-14], [H41 @2026-11-14]. In one kit, Kessler found no no-calls in the autosomal export and 99.25% agreement with his earlier chip among 584,174 shared SNPs [H40 @2026-11-14]. That is a comparison of one tester’s files. A filled-in genotype alone cannot establish which alleles were read at that site. Before using a genotype conflict for phasing, verify the locus independently. Keep imputed calls out of health conclusions and report the observed comparison coverage.

Estimate a sequencing upgrade's effect on a match list using evidence from the service's
matching workflow and the relevant kit types. The study Larkin cites [H67] estimated a 5–15%
gain in detection power for distant relationships in simulated pedigrees. The authors
compared whole-genome markers with a high-density array subset using ERSA 2.0 and masked
regions prone to spurious sharing [H70].

When using the 1× sequencing result Kennett cites [S46], take Petter et al.'s 2020 preprint
as a benchmark for agreement with arrays among its 19 testers. Both methods recovered
every match above 200 cM. At 100 cM or more, 1× sequencing recovered 85% of the array
matches [S47]. Treat the study's third-cousin reference point as an approximate sharing
level. Check the actual kit types and matching workflow before generalizing the result.

## Reconcile rows before interpreting totals

Keep the original reports. Identify the pair and interval behind each row before
summing: A's report of sharing with B and B's report of the same sharing with A are
two reports of one comparison. Repeated exports add no sharing. Different endpoints
or cM values require reconciliation; approximate overlap alone is insufficient to
declare records identical. This follows from the pairwise measurement definition,
not an empirical relationship cutoff.

When the same tester has several kits, compare the same identified matches from each parental
side across the existing lists. Hold the match's kit fixed where you can verify it and record
any change on that side of the comparison.
Put each focal kit's reported shared cM and segment count side by side for each match
[S22, S26]. Mark a match that is absent from a searched list as `not shown` and leave its cM
and count blank. When a direct kit and a transfer disagree, check the original assay, test
date and documented matching workflow before attributing the difference to the transfer
[S22, H53]. Leave relative accuracy unresolved if all you have are different totals or counts.

Use Kennett's proposed comparison when a tester has authorized MyHeritage match lists
from a direct array test, a legacy AncestryDNA transfer and a whole-genome sequencing
test, and both tested parents' lists are available [S46]. Use the same two parental kits
and comparable list dates and filters throughout. Verify match identities across the
lists. For each focal kit, record the total match count and divide the number of its
matches listed for neither parent by that total. Leave the percentage unavailable if a
required list is incomplete or the focal list is empty. Use the percentage to describe
list discordance [S48]. Check segment evidence before classifying individual matches.

**Privacy gate:** <!-- privacy-gate: upload --> A fresh test sends the grandchild's DNA sample
to the testing company. Answer the privacy gate in `SKILL.md` before sending the sample.

If an unexpectedly low grandparent–grandchild total leaves a possible problem with the
grandchild's sample or genotype data unresolved, look for a separately processed test of
the grandchild. If none is available and the check would affect the next research step,
retest the grandchild with a fresh sample under the privacy gate [S30]. Compare the two
autosomal cM totals against the same grandparent kit using the same matching workflow and
reporting scope. If the low total recurs, record it as repeatable under those conditions.
Verify both parent–child links with separate evidence before assigning the relationship [S29].

Before aligning GEDmatch One-to-One endpoints with another report, verify the other report's
coordinate build. If One-to-One offers that build as a display option, select and record it
[S1, S2, S3]. In the Genesis tutorial, switching the display among builds 36, 37 and 38 shifted
the endpoints while the segment cM and SNP count stayed the same [S1, S2]. Leave endpoint
alignment unresolved if you cannot establish a common build.

When one provider's row overlaps several rows in another report, retain a one-to-many
crosswalk: original row IDs, endpoints, cM and SNP counts for every reported fragment.
Preserve internal gaps and unresolved splitting/joining after checking the actual tests,
build and reporting scope. Close endpoints or similar summed cM do not justify filling a
gap, merging rows or declaring equivalent inherited tracts. This applies the
[fragment-comparison example](https://www.youtube.com/watch?v=3vWBeFUBVdg) without adopting
its proposed endpoint tolerance or inferring the cause of a provider difference.

If one Family Finder report splits an interval shown whole in another report for the same
pair, check whether the break aligns with a striped **SNP Poor** region. FamilyTreeDNA
evaluates the flanks separately when assessing a segment that crosses such a region
for identical-by-descent sharing [S26 @2026-12-12]. Keep the gap unresolved and require
segment and pedigree evidence on both flanks before assigning them to the same ancestral
couple [S22 @2026-12-12].

When reports label a metric SNP density, record its units and denominator. Estes describes
cM per matching SNP, so a larger value means fewer matching SNPs per cM [S15]. GEDmatch's
February 2023 One-to-One update defines its ratio as aligned SNPs divided by template SNPs
for a segment [S17]. Compare values only when the metric and interval scope agree.

For cross-service triangulation, check each tool's exact kits, interval and exposed filters
before reconciling its calls [S15]. Read the available evidence for all three pairs over
the common interval. Overlap in two pairs against the focal tester leaves the third pair
unresolved [S20, S21].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The sibling comparison sends both
testers' profile selections to 23andMe and compares their segment data there. Answer the
privacy gate in `SKILL.md` for both testers before running it.

When MyHeritage leaves a pair unresolved in an autosomal triangulation check, look for an
already tested full sibling of one member who can be compared with the other member at
23andMe [S38 @2026-12-12]. Under the privacy gate, compare the sibling with the other member
in **Advanced DNA Comparison** if the authorized 23andMe account can select that pair
[S39 @2026-12-12]. Check the same interval on a common build. Full siblings can inherit
different segments [S40 @2026-12-12], so use the result as a lead and resolve the original
pair from its own evidence.

Compare totals using the same autosomal/X scope, minimum-segment inclusion and FIR
counting convention. A suspiciously doubled total is a reason to inspect reciprocal
rows, not to apply a universal cM ceiling or divide every result by two. Preserve a
changed algorithmic measurement separately from any inferred change in relationship.

When the same full-sibling pair shows about 37.5% on MyHeritage [S51 @2026-12-12]
and about 50% elsewhere, check whether the other report counts fully identical
regions twice. MyHeritage counts those regions once [S50 @2026-12-12]. If the
other report's rule is unknown, leave the discrepancy unresolved.

For a 23andMe report using the shared-cM convention Estes described in 2022, account for both
X sharing and the two counts of each fully identical region [H56]. Use the pair's available
chromosome breakdown and half/full IBD labels [H57, H58]. For comparison with an autosomal-only
total, remove the X contribution. If the other service counts fully identical regions once,
also remove the extra count for the fully identical autosomal intervals. Record the reported
and adjusted totals. Leave the difference unresolved if the report's convention or the needed
segment details are unclear.

The same segment can carry different cM at different services, because each converts positions
to cM with its own genetic map and method; GEDmatch's figures differ from HapMap-based estimates
that track 23andMe's and MyHeritage's [H43]. In Kessler's 2022 check against one HapMap-based map,
FamilyTreeDNA's and GEDmatch's segment values had standard deviations of 1.2 to 1.7 cM, about
±3 cM in 95% of segments, and GEDmatch's differed from the map by 1.1 cM on average [H42]. Do not
read a gap of a few cM between two services' rows with matching endpoints as different sharing;
such a gap can also move a segment across a 7 or 15 cM cutoff at one service and not another.

**Privacy gate:** <!-- privacy-gate: export --> A segment-level export holds the DNA match data
of each match, who may be living; answer the privacy gate in `SKILL.md` before exporting it.
Keep the file on the user's own device.

If the match summary omits the SNP count, check the detailed view or a saved segment CSV
for the exact pair and interval [S15 @2026-12-11]. MyHeritage's Chromosome Browser shows
a per-segment SNP count and offers a CSV [S18 @2026-12-11] with the `SNPs` column shown in
the Gramps format example [S19 @2026-12-11]. If the service offers an export and you need
it to check the count, download only the needed segment data under the export gate.
Leave the count unknown if the available detail and file both omit it.

Small-segment inclusion is a second reason, besides reciprocal rows, why one service's total
may be much larger. To compare totals from services with different minimum-segment rules,
recompute from each match's segment-level export. Drop rows below the chosen common minimum,
sum what remains, and keep the reported total and the recomputed total as separate labelled
values. Some difference may remain after recomputing; it does not select a cause. The
[vendor-total explanation](https://www.youtube.com/watch?v=ecwbM9Lc-Gg) and the
[threshold comparison](https://www.youtube.com/watch?v=W278DGiDKq0) motivate this step; their
per-vendor thresholds are not verified here and may be out of date.

For Ancestry, keep the Timber-adjusted total and the unweighted total as separate labelled
values. Compare the unweighted amount, segment count and longest segment with another service's
figures. A Timber reduction is the vendor's weighting, not a disagreement in measured sharing.
Posters suspect weighting can also push an expected match below a list threshold. A direct
comparison of the same raw files in another tool is then a separate measurement with its own
thresholds, not a correction. The
[Timber cross-vendor comparison](https://genarchivist.net/showthread.php?tid=137) and a
[multiple-test Timber discussion](https://genarchivist.net/showthread.php?tid=905) motivate this.
Even unweighted figures still differ between vendors, and the threads do not establish when a
match is dropped. [H20, H21]

When a low AncestryDNA total puts parent–child and full sibling in contention, compare the
service-generated label with any already available single-total result from DNA Painter's
Shared cM Tool for the same pair and cM amount [S9 @2026-12-11]. Give the AncestryDNA
prediction more weight as a lead. Its 2025 white paper describes using sharing on both
copies (IBD2) alongside total sharing to distinguish close relationships [H49 @2026-12-11].
Where a chromosome comparison is already available, check for one inherited copy across
each reliably compared autosome, the expected parent–child pattern. Full siblings with
unrelated parents typically have stretches sharing zero, one and two copies [S10 @2026-12-11].
Keep the relationship unresolved when the available chromosome and pedigree evidence cannot
distinguish the candidates.

In a 2023 comparison, the original Shared cM Tool ranked full sibling first for two low-sharing
parent–child pairs that AncestryDNA classified correctly, before the tool's probabilities were
revised [S8].

## Handoff

Report the matched observation or bounded absence, the control's scope, unresolved
coverage/settings and the decision it supports. Agreement between algorithms can
support a measured pattern; it does not prove a named ancestral connection. Continue
with [X and phasing judgment](xdna-phasing-judgment.md),
[family-level DNA reasoning](ai-for-dna-research.md), or the appropriate platform
workflow. For GEDmatch's run manifests and direct pair checks, use
[its practical workflows](gedmatch-practical-dna-workflows.md).

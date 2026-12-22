---
id: "dnapainter-practical-dna-workflows"
title: "Practical DNA Painter maps, matrices and tree worklists"
summary: "Use DNA Painter to map segments, combine phased maps, estimate missing intervals, plan tests and check shared-cM ranges."
kind: "platform"
scope: {"platforms": ["dna-painter"], "tasks": ["Paint a new match, map duplication/CSV transfers, Common Segment Generator, Inferred Segments Generator, Distinct Segment Generator, Coverage Estimator, Cluster Auto Painter annotations, ancestral-tree reports, sourced numeric pair matrices, Shared cM histograms and two-value range screens, or Library of Matches segment-pattern comparisons."]}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "DNAPAINTER-PRACTICAL-DNA-WORKFLOWS-01", "text": "A copied segment belongs to its original comparison; an intersection is coordinate geometry; an inferred interval is a deduction; the Coverage Estimator is a pedigree-based estimate. Keep those outputs distinguishable."}]
handoff: ["unknown-parentage-wato", "xdna-phasing-judgment", "ydna-mtdna-interpretation"]
checked: "2026-11-12"
checked_basis: "Rechecked 2026-11-12"
capabilities: {"browse": ["dna-painter"], "local_script": [], "extensions": [], "data_transfer": ["export", "link", "publish", "third-party-tool", "upload"], "contact": []}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 260}
---

# Recipe: Practical DNA Painter maps, matrices and tree worklists

## Contents

- Goal
- Inputs and routing
- 1\. Paint a measured match and inspect the saved result
- 2\. Copy or merge map data without changing whose DNA it represents
- 3\. Remap inherited intervals with the Common Segment Generator
- 4\. Calculate provisional missing intervals with the Inferred Segments Generator
- 5\. Combine overlapping comparisons with the Distinct Segment Generator
- 6\. Plan the next descendant's test with the Coverage Estimator
- 7\. Annotate a cluster-derived map without assigning the whole cluster
- 8\. Turn a direct-ancestor tree into a bounded research worklist
- 9\. Audit a numeric pair matrix against its measurements and relationships
- 10\. Inspect Shared cM histograms and a two-value range screen
- 11\. Compare segment patterns in the Library of Matches
- Prompt pattern

## Goal

Build a reusable chromosome-map packet and perform the right operation on it: paint an observed match, move existing data, intersect inherited intervals, infer missing intervals, combine overlapping coordinates, or plan another descendant's test. Use a direct-ancestor tree separately when the next task is to inspect pedigree gaps or repeated paths. Use a numeric tester-pair matrix to audit sourced shared amounts beside documented relationships. Use Shared cM histograms and a two-value range screen to inspect sourced pair amounts.

The failure to prevent is treating everything DNA Painter draws or calculates as an observed match. A copied segment belongs to its original comparison; an intersection is coordinate geometry; an inferred interval is a deduction; the Coverage Estimator is a pedigree-based estimate. Keep those outputs distinguishable.

## Inputs and routing

If you are unsure which workflow fits, use DNA Painter's [Start here guide](https://dnapainter.com/help/new-to-dna-painter/showall).
Select the testing provider and open the relevant feature card to check its required inputs
[H17 @2026-11-22]. Choose by the result you need and the data you have, following the
advice from the available excerpt of the interview [S42 @2026-11-22].

Use the Shared cM lookup in section 10 and the Coverage Estimator in section 6 without a
DNA Painter subscription [S97 @2026-12-12], [H27 @2026-12-12], [H51 @2026-12-12].

Use a named focal tester, authorized segment tables, known relatives and a specific question. A segment table needs chromosome and start/end positions; retain reported cM and SNP counts when available. Raw genotype files and a match's total cM alone are not chromosome-painting inputs. [S1, S2]

AncestryDNA match results lack the pairwise coordinates needed for painting [H16 @2026-11-22].
Record those coordinates as unavailable. Check for an authorized segment comparison of
the same pair at a provider that reports them, the alternative from the available excerpt
of the interview [S42 @2026-11-22]. Log the provider and report date of that comparison.
Leave the match off the map while the coordinates are unavailable.

For the ancestral-tree workflow, use a named root and an authorized pedigree or GEDCOM; it does not require segment data.

For the numeric-matrix workflow, use identified tester pairs, sourced shared cM amounts and
separate relationship evidence. An ICW cluster membership or pasted list of names supplies
no missing pairwise amount.

Provider download procedures belong to the relevant provider's documentation; provider investigation belongs to its own recipe. For segment validity, triangulation, X-DNA and phasing judgment use [X-DNA and phasing judgment](../../genealogy-research-recipes/recipes/xdna-phasing-judgment.md). For unknown-person placement use [Unknown parentage and WATO](../../genealogy-research-recipes/recipes/unknown-parentage-wato.md). This recipe owns the subsequent DNA Painter operations.

Keep a small operation register beside the map:

| Field | Record |
| --- | --- |
| Operation | Paint, copy, intersect, subtract, union, coverage estimate, cluster annotation, ancestor-gap worklist, numeric-pair audit or Shared cM histogram/range screen |
| People | Focal tester and both members of each source comparison |
| Inputs | Saved tables, provider, retrieval date, genome build and filters |
| Assignment | Maternal/paternal/unknown and named ancestor, couple or provisional group |
| Output | Saved map, tree or matrix, exported table and notes |
| Status | Observed coordinates or amounts, inferred assignment, provider population estimate, planning estimate or documentary worklist |

This register is a recommended research artifact; it is not a DNA Painter import format. A person's map is a container for research about that person's chromosomes. Do not reuse another person's coordinates merely because their map is convenient.

## 1. Paint a measured match and inspect the saved result

When starting a map for a brick wall, select the highest-total-cM matches whose
relationships are documented and whose segment rows are available for painting.
Make that selection separately for each provider [S94, H11].

**Privacy gate:** <!-- privacy-gate: export --> Copying a provider's segment rows moves the focal tester's and living match's DNA data from the testing account to the user's own device. Answer the privacy gate in `SKILL.md` first.

For one authorized comparison, copy the pair's numerical segment rows into a local table,
even if a whole-list export is unavailable. At 23andMe, for a permitted Premium comparison,
use the table below the **Advanced DNA Comparison** chromosome display
[S48 @2026-12-11], [H16 @2026-12-11], [H19 @2026-12-11]. At FamilyTreeDNA, open
**Detailed Segment Data** for the selected match [H16 @2026-12-11], [H20 @2026-12-11].
At MyHeritage, select one match in the **One-to-Many Chromosome Browser** and expand the
shared-segment details below the display [H16 @2026-12-11], [H21 @2026-12-11].

At Living DNA, open the selected match's **Shared DNA** tab and click **Copy segment data**.
Keep the copied rows with the focal tester and selected match, then use the painting step
below for that comparison [S60 @2026-12-11], [H16 @2026-12-11], [H31 @2026-12-11].

After the export gate clears, copy the selected Living DNA match's segment rows from the
table view as an alternative to the clipboard button. Keep the table's column order and
use the rows as input to step 2 [S105 @2026-12-12], [H16 @2026-12-12].

For an authorized GEDmatch **One-to-One Autosomal DNA Comparison**, select **Position only**
to get a single table. **Graphics and Position** also supplies the coordinates
[H32 @2026-12-11]. Once the export gate clears, copy only the pair's segment rows as input
for the gated painting step below, following the handoff from the available excerpt of
Andy Lee's tutorial [S64 @2026-12-11],
[H16 @2026-12-11].

If you already map the focal tester's segments, follow up a Family Finder Matrix lead
by painting the measured match, as Estes suggests [S51 @2026-12-11].
Open **Compare Chromosome Browser** for the selected matches [H24 @2026-12-11]. In
**Detailed Segment Data**, identify the rows for the focal tester and the match you intend
to paint [H20 @2026-12-11]. Keep the Matrix cells as leads and use only that pair's
segment rows in the gated painting workflow below [H16 @2026-12-11].

1. Create or open the focal tester's chromosome map. Select one identified relative with a usable pairwise segment table. Preserve the original table before editing or pasting. Require the incoming intervals and any existing painted intervals to use one verified genome build before painting. Convert differing coordinates to that common build outside DNA Painter and retain the originals and conversion record; stop if a build is unknown.
2. **Privacy gate:** <!-- privacy-gate: third-party-tool --> Pasting the segment table and match identity puts a living match's DNA data into DNA Painter; answer the privacy gate in `SKILL.md` first. Open **Paint a new match**, paste the segment table and use **Preview**. Compare the parsed chromosomes and interval endpoints with the original. Record the selected cM filter; parsing successfully does not mean every source row survived it. DNA Painter's documented ordinary painting default is 7 cM, adjustable in the form. [S1, S2]
3. Enter the match identity and assign the supported parental side and ancestor or couple. If the connection is unresolved, use a provisional group. A group label describes your interpretation; it does not establish it. Save the match. [S1]
4. Click a chromosome's number to open it and inspect all painted segments. In the closed view, groups higher in the key cover lower groups at overlapping positions. Dragging a group changes the visible layer, not its coordinates or evidential strength. [S3]
5. Preserve a note explaining the assignment and its source comparison. For an apparent contradiction, inspect the underlying intervals and provider comparison before recoloring anything. DNA Painter cannot compare raw DNA between two matches; a visual overlap is a reason to investigate, not a triangulation result. [S2]

To find candidates for that investigation, click one of the match's segments, choose **View match** and turn on the overlay's switch that shows overlapping segments; the overlay also lists matches who appear to share DNA with this one [S35 @2026-11-12], [H10 @2026-11-12], [H12 @2026-11-12]. Both views are built only from the coordinates entered in this map, so a match never painted cannot appear. Treat every name there as a candidate for the provider's own shared-match or triangulation check, never as a triangulated match.

When saving in step 3, use a unique match label that includes the provider of the
segment rows, for example `Match A — Living DNA` [S98, H22]. Clear the full label
under the step 2 privacy gate before saving.

Repeat the gated painting workflow on the same map for the focal tester's autosomal
comparisons from other providers in the verified build from step 1
[H11 @2026-12-12], [H16 @2026-12-12]. Clear the step 2 privacy gate for each comparison.
Reuse the supported ancestral couple's existing color group across providers, following
Elder's advice from the available excerpt of her video
[S109 @2026-12-12], [S110 @2026-12-12], [H22 @2026-12-12].

To highlight all of a match's painted segments in place, select its name in the map search
or click one of its segments and choose **Highlight this match**
[S76 @2026-12-12], [S35 @2026-12-12], [H18 @2026-12-12].
Press **Escape** to exit highlighting or use
**clear** in the search panel after a search [S76 @2026-12-12], [S35 @2026-12-12],
[H18 @2026-12-12].

Expand the chromosome to compare the highlighted intervals with other painted segments
[S35 @2026-12-12]. Follow any shaded track down the full stack of rows to spot overlaps.
Check the same coordinate span in **unknown or both** when it contains painted segments
[S76 @2026-12-12], [S35 @2026-12-12].

When a match has several bar colors, use the map key to read the saved group for each
segment [S35 @2026-12-12]. Check which ancestor or couple each group names and where
they sit in the pedigree. Keep each label tied to its own interval [S87 @2026-12-12].

If a chromosome-map screenshot appears to omit rows, open the DNA Painter share link
the map owner authorized you to use [S67 @2026-12-11], [H10 @2026-12-11]. Expand the
chromosome by clicking its number and inspect the same interval for additional painted
matches [H10 @2026-12-11]. If only the screenshot is available, leave the presence of
other matches unresolved.

For an unresolved match in step 2, use **Preview these segments** to overlay its intervals
on the saved map before committing them. Inspect the striped intervals against existing
assignments. Save through step 3 if you want to retain the match, or choose **Clear** to
dismiss the preview [S59 @2026-12-11], [H10 @2026-12-11], [H18 @2026-12-11].

Compare the preview overlaps on both parental copies while the side is unresolved.
When independent evidence places the path you are testing on one side, focus on that
side's overlaps to choose branches for follow-up [S69 @2026-12-12], [H10 @2026-12-12].

When the parental side is established and the grandparent is unresolved, check for overlaps
with documented cousins from both grandparental lines. If neither line has a painted cousin
segment overlapping that span, keep the grandparental assignment provisional. A neighboring
cousin segment that stops short of the interval leaves both branches in play [S98, H10].

When painting autosomal matches in endogamy research, consider raising the minimum in
step 2 from the default 7 cM to about 10–15 cM [H11 @2026-12-11], [S68 @2026-12-11].
Keep the original segment table for follow-up. The higher cutoff can omit segments
inherited from the common ancestor, and retained segments still need evidence for an
ancestral assignment [S69 @2026-12-11].

For an endogamous match with short overlaps on competing branches, compare the branch
leads before and after setting the shortest segments aside. If the short overlaps are
scattered across branches and the remaining intervals give no clear lead, leave the
match unplaced and keep multiple distant paths open. Test any remaining branch lead
with segment and pedigree evidence. [S69, H10]

**Screen a suspected pileup against a known cousin.** Choose a reference interval
assigned to the branch under study through a documented cousin [S96, H11]. From the
focal tester's segment tables, select matches whose longest reported autosomal segment
is on that chromosome [S96]. After clearing the step 2 privacy gate for each new pair,
paint the cousin's reference interval if it is missing, then paint the selected matches
in provisional groups [S96, H10]. Inspect where the painted intervals stack against
the reference [H10]. Record the selection rule and treat any stack as a lead for the
[pileup checks](xdna-phasing-judgment.md) before assigning a candidate interval to the
branch [S96].

To compare selected groups, click the colored square in the key to toggle each group's
visibility. Use **None** to start with a blank view and turn on only the groups under
review, or use **Paternal** or **Maternal** to inspect one side. Restore **All** before
assessing overall coverage [S59 @2026-12-11], [H18 @2026-12-11].

To inspect an ancestral couple's painted matches and assigned segments, click the
couple's group name in the map key. Enable **Show match names on segments?** to label
the bars with the matches' names [S94 @2026-12-12], [S35 @2026-12-12], [H18 @2026-12-12].

For a brick wall on that branch, rank the group's individual autosomal segments by
their reported cM. Start with the matches carrying the longest segments [S94, S95].
Require segment and pedigree evidence before refining an ancestral assignment.

In the settings cog's **Options**, enable **Show keylines on expanded chromosomes**.
Expand a chromosome and move the cursor across it to line up segments at the approximate
base-pair position shown by the guide [S59 @2026-12-11], [S61 @2026-12-11],
[H18 @2026-12-11]. Enable **Show cM values next to names in expanded chromosomes** to
see the values beside names in expanded views, including group and match overlays
[S59 @2026-12-11], [H18 @2026-12-11].

If a map's largest totals are crowded with matches sharing many short segments, open
**Settings → Reports → All matches** and sort by **Average segment length** to surface
other candidates. Open the segment rows for those candidates and apply the same interval
checks as for any other match [S59 @2026-12-11], [H18 @2026-12-11].

When Living DNA and 23andMe show same-named matches to the focal tester, compare their
saved pairwise segment patterns across chromosomes in a common build. Use concordance
across several intervals to flag a possible duplicate. Confirm the tester's identity
from authorized kit or pedigree information before combining the entries. Carry a
prior ancestral assignment forward only for the interval it supports. [S60, H16, H31, H19]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Saving group and interval assignments sends the focal tester's and living matches' inferred ancestry and relationships to DNA Painter. Answer the privacy gate in `SKILL.md` before editing the map. Keep uncleared assignments in local notes.

Save cleared assignments per interval with **Edit Segment**. Keep the original comparison
and the basis for the revised label in your notes. Move a whole match only when its
segments all have support for the same assignment [H22 @2026-12-11].

To move several cleared intervals with the same supported assignment, open **Mass edit mode**
in an expanded chromosome, group overlay or match overlay. Select the intervals by clicking,
holding Ctrl or Command for multiple selections, or dragging a box. Verify the selected
intervals, choose or create the destination group, and click **Move selected segments**
[S59 @2026-12-11], [H18 @2026-12-11].

For cleared assignment or note edits across several rows, open **Settings → Reports → Inline segment editor**.
Click the cells to enter the supported assignments or notes. Verify the match and interval
on each edited row before closing the overlay, which saves the edits
[S59 @2026-12-11], [H18 @2026-12-11].

When assigning an interval of a multiply related match to a provisional group, use
**Edit Segment** to set a low **Confidence level** and record the separate relationship
paths in **Notes for this segment** [S52 @2026-12-11], [H18 @2026-12-11], [H22 @2026-12-11].

Use a pale segment as a cue to inspect its saved confidence setting. The shading
reflects the certainty entered for the segment [S52 @2026-12-11], [H22 @2026-12-11].

If the map's painted percentage rises after you add a previously unpainted interval
with two possible sources, record the increase as painted coverage. Keep the
interval's ancestral source unresolved [S52 @2026-12-11], [H18 @2026-12-11].

If different segments of an unidentified match overlap groups assigned to separate
ancestral lines, extend the match's pedigree on all lines and check for additional
common ancestors. Use the overlaps to choose paths to test. Require segment and
pedigree evidence before assigning either interval [S52, H22]. For a longer segment
or an unresolved choice of ancestors, use the [multiple-path workflow](ai-for-dna-research.md#untangle-multiple-paths-without-discarding-the-useful-evidence).

**Refine a branch assignment.** If a match's segment is already assigned to a branch,
extend the match's tree along that branch. Refine the segment's label to the ancestor or
couple when both the descent paths and segment evidence support that assignment. Use an
assigned segment as a reference for other matches at that interval. When a candidate
triangulates with the reference there, group that interval provisionally with the branch
and check the candidate's descent before giving it the same ancestor label. [S50, H22]

When an unidentified match repeatedly overlaps intervals assigned to the same ancestor,
check triangulation with the documented reference matches on the same parental copy [H22].
If the comparisons support that branch, test descent from the mapped ancestor and a
connection through an older ancestor on that line [S106]. Keep both hypotheses open
until the pedigrees distinguish them.

After triangulation with a documented cousin from another descent path supports a more
specific ancestral assignment, revisit unidentified matches already painted across that
interval [S110]. Use the refined assignment as a branch lead and keep any competing
branch suggested by the map open, following the example from the available excerpt
of Elder's video [S109]. Require segment and pedigree evidence for the unidentified
match before changing its label [H22].

**Trace an interval through successive generations.** On the supported parental copy,
use available comparisons with documented cousins to test which grandparent contributed
each interval. Within an interval assigned to one grandparent, look for a cousin whose
descent distinguishes that grandparent's two parents and check whether the cousin
triangulates with the reference match over the span you want to refine. Keep the broader
branch label wherever the evidence cannot narrow the source [S87, H22].

On a local chromosome-map illustration and pedigree chart, use matching colored brackets
for the same supported branch. In the pedigree, nest each older assignment inside the
more recent branch through which that interval passed. Label each bracket with the
ancestor or couple and mark where the assignment stops [S87].

**Separate parental copies.** If two reliable autosomal matches overlap on the tester's
map, check their comparison with each other over that same interval. A reliable non-match
across a well-covered overlap supports an opposite-copy hypothesis. Leave the sides open
if the comparison is unavailable or the overlap is below the reporting threshold. Use
`Side A` and `Side B` when the two copies are distinguished but their parents are unknown.
Trace one anchor match to a common ancestor on a known parent's side. Use the path and
segment evidence to label that copy. Label the other copy only when the evidence supports
the opposite-copy assignment. Use the anchor match's segments on other chromosomes to
find more candidates. Verify the side of each new interval before using it as a reference,
especially if the match has more than one path to the tester. [S50, H22, H23]

**Narrow a brick wall to candidate intervals.** If a segment traces through a known child
and either parent could have contributed it, label it with both parents' names. Compare
those intervals with matches whose descent isolates one parent. Reassign only the span
that triangulates with such a match. Keep the remaining spans under both names and revisit
them as new matches appear. Trace matches sharing those spans for leads to the brick-wall
ancestor's parents. [S50, H22]

When one spouse’s parents are documented and the other spouse’s origins are unresolved, look in the available pedigrees for DNA matches who descend from those parents through a sibling of the known spouse. Check the same interval in authorized comparisons already on hand and look for other shared paths. Set aside from the other spouse’s search only the spans that triangulation and documented descent isolate to the known spouse’s line. Keep unresolved spans under both names. [S48]

**Test a possible longer inherited segment.** If two separated intervals on one autosome
point to families from the same locality, keep open the possibility of a longer tract on
one parental copy even when the original matches share no DNA with one another. Search
authorized segment tables for focal-tester matches that reach into the gap. Where a new
match overlaps either flank, check whether it also shares that interval with the original
match there. Trace the new match's descent to see whether a descendant of both candidate
couples can connect the groups. Keep the link across generations open until the segment
and pedigree evidence supports it. Preserve the two original measured intervals. [S50]

**Artifact:** source segment table, saved match and assignment note. **Checkpoint:** every retained painted interval can be traced to the correct focal-tester/match comparison; hidden layers have been inspected.

**Map the children of an ancestor being reconstructed.** Check the account before
starting. Creating chromosome maps beyond the first in the same account requires
an active subscription [H27 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Creating and populating a
reconstruction map sends the living child's map name and sex, the child's and living
matches' segment data, and inferred grandparent assignments to DNA Painter. Answer
the privacy gate in `SKILL.md` before creating or populating each map.

Build a separate chromosome map for each tested child after the gate clears
[S91 @2026-12-12], [H11 @2026-12-12].

On each child's map, work on the autosomal intervals inherited from the ancestor
being reconstructed. Use mapped matches, visual phasing and inferred mapping as the
available comparisons allow to label supported intervals with that ancestor's
father or mother. Record the basis for each label and leave unresolved intervals
unassigned [S91].

To investigate the possible ancestral source of a chromosome copy at a trait marker,
open the map settings and enable **Show traits and medical SNPs** [H18 @2026-11-22].
Using the method from the available excerpt of the interview, click the marker and
compare its position with the supported assignments on both parental copies
[S42 @2026-11-22], [S46 @2026-11-22]. Record the overlapping assignments as leads for
the origin of those chromosome copies. Leave unassigned copies blank and preserve
couple-level assignments [S46 @2026-11-22]. The overlay supplies a position.
Leave the tester's marker value and any inference about an ancestor's trait unresolved
from this view alone, especially for traits influenced by multiple loci [S46 @2026-11-22].

**Privacy gate:** <!-- privacy-gate: export, third-party-tool --> A provider's segment file for the whole match list names every match and holds their segment data; answer the privacy gate in `SKILL.md` before downloading it or importing it into DNA Painter.

To review the whole map rather than one match at a time, download a provider's segment file and import it with **Import segment data**, which needs an active DNA Painter subscription. On 2026-11-12 DNA Painter's import help accepted FamilyTreeDNA's chromosome-browser **Download All Segments** file, a GEDmatch **Segment Search** CSV, a DNA Painter map's CSV export and a file built on its template, and listed no whole-match-list segment downloads from 23andMe and MyHeritage [H9 @2026-11-12]. A 2024 post also lists 23andMe and MyHeritage files downloaded in late 2023 or before, and the output of DNA Painter's Bucketing tool [S10 @2026-11-12]; the current help page does not mention those older files, so check the imported result before relying on one. By default the import leaves out matches sharing more than 2,000 cM and matches already imported from that company under the same name [H9 @2026-11-12]. The 2023 subscriptions post also describes restricting an import to one chromosome or to matches above set thresholds [S29 @2026-11-12]. Record each filter and the imported match count: a stretch with few segments in a filtered import can be the filter's doing. Use the imported map to find stretches where few matches land, apparent personal pileups where more matches stack than elsewhere, and other matches on a segment whose source you have identified [S29 @2026-11-12]. A stack of matches on one interval is a reason to run the pileup and false-match checks in [X-DNA and phasing judgment](xdna-phasing-judgment.md), not a cluster, and an overlap is still not triangulation (step 5).

For Geneanet, start with an archived match-list CSV of the kind described in the
2022 bulk-import walkthrough [S58]. Geneanet ended its DNA service on 2023-12-20 [H30].

Verify the archived file's focal tester and build and preserve the original.
After the whole-list privacy gate clears, convert the verified rows to DNA Painter's
custom CSV template, keeping its header intact, and import the converted copy using
**Import segment data** [H9 @2026-12-11]. Leave **Side** blank where the source gives no
supported parental assignment. The template places those rows in **unknown or both**
[H9 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Importing FTDNA segment and bucket
files moves the tester's and named matches' DNA data into DNA Painter; answer the privacy
gate in `SKILL.md` first.

If an FTDNA segment map already exists, keep any later import of parental-side information
as a separate operation. Jonny Perl's September 2024 tutorial describes importing a second
file containing FTDNA's match-level maternal/paternal bucket information after the segment
file. Preserve both dated files and check that they concern the same kit and matching
identities. Use that route only if the actual importer and its identity mapping can be
inspected; ambiguous matches remain unresolved. Keep the reported bucket label separate
from your evidence for a segment's parental side or ancestor. If the tool would silently
turn a match-level label into an unsupported interval assignment, retain the label in your
external match notes instead. Save which labels were added, left unassigned or could not
be mapped. [S10]

**Privacy gate:** <!-- privacy-gate: link --> Linking a kit or entering a haplogroup exposes
a tester's Y or mtDNA result in the map; answer the privacy gate in `SKILL.md` first.

For a map's optional Y/mt panel, keep three fields distinct: the reported haplogroup and
its tester/test level, an authorized kit link, and the documented direct-line ancestor
selected for display. A known lineage can be recorded while its haplogroup remains unknown;
choosing an ancestor group does not supply a test result. Check the saved panel and linked
kit before sharing. The chromosome-map panel and an ancestral tree's haplogroup fields are
different objects: record which was edited. If a tree propagates a label to other people,
inspect those annotations and preserve the original tester and the conditional lineage
basis; propagation does not mean those ancestors were tested. Use the
[Y/mt workflow](ydna-mtdna-interpretation.md) to assess the underlying result. [S19, S20]

On a U.S. Ancestry account with a family history membership, open **DNA → Origins
→ By parent → View chromosome painter** to identify the tester's population segments
[H35 @2026-12-11]. Use the separate export below for the coordinates [S27 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: export, third-party-tool --> The bookmarklet, the
downloaded CSV and the DNA Painter tools all handle the tester's Ancestry population
segments. A CSV download moves the coordinates to the user's own device. Pasting into
ACPS gives DNA Painter the contents of the tester's Chromosome Painter page. Importing
the coordinates or creating a map saves the tester's population segments in DNA Painter.
Answer the privacy gate in `SKILL.md` first.

Ancestry's Chromosome Painter shows population segments without coordinates. To get them,
use Kevin Borland's bookmarklet, linked from DNA Painter's [ACPS tool page](https://dnapainter.com/tools/acps):
drag it to the bookmarks bar, open the Chromosome Painter page and click it to download a
CSV. Its own page states build 37 output. The older ACPS copy-and-paste route still works,
but since August 2025 it needs a line of JavaScript in the browser console, and it does not
work in Firefox; ACPS estimates positions from build 37 chromosome lengths. Follow the
current steps on the tool page. Import the CSV with **Import segment data**, or paste only
the rows you need into **Paint a new match**; apply the build check in step 1 before adding
them to a map that already holds match segments. For segment sizes, paste chromosome,
start and end rows into the [cM estimator](https://dnapainter.com/tools/cme) and use
**Get centimorgans for a batch**; it takes up to 20 segments at a time and uses build 37.
[S27, S28, H6, H7, H8]

After extracting segments with ACPS, choose **Download Segments** for a local CSV
[S27 @2026-12-11], [H6 @2026-12-11]. To save a separate population map, sign in and
choose **Create new chromosome map** [S27 @2026-12-11], [H6 @2026-12-11]. If Ancestry
shows only **Parent 1** and **Parent 2**, use the CSV and leave parental sides open.
ACPS assigns those unlabeled groups to paternal and maternal respectively when
creating the map [H6 @2026-12-11].

Put each painted population region in its own group labeled as a provider estimate, for
example `Ancestry region — Devon & Somerset`. Never use such a group as a parental-side or
ancestor assignment; ACPS itself warns that Ancestry's split between parents may not be
accurate. Use it only as a clue: compare it with intervals already assigned through
identified matches and with a tested parent's own region segments. When a region segment
lies on DNA assigned to a documented ancestor from elsewhere, the region label loses; it is
not evidence against the documentation. Treat a trace region on one parent's side that is
missing from that parent's own report but fits the other parent's ancestry as a suspected
side error. A region broad enough to cover both branches cannot tell them apart. Leave any
portion the provider does not attribute unassigned. [S27, H6]

Before interpreting a missing overlap, check which known cousins from each of the
grandparent's two branches are painted at the interval. If few cousin segments are
mapped for a branch, leave intervals without a supporting match unresolved. Use the
region label as a tentative lead when deciding which unknown matches to investigate
[S27, H10].

**Privacy gate:** <!-- privacy-gate: export, third-party-tool --> The 23andMe ancestry CSV moves the tester's chromosome-level population assignments to the user's own device. Pasting the CSV moves those assignments into DNA Painter. Answer the privacy gate in `SKILL.md` before either step.

For the same tester's AncestryDNA and 23andMe population estimates, use one DNA Painter
map per provider. Create the AncestryDNA map through the gated workflow above
[H6 @2026-12-12]. Download the tester's **Ancestry Composition** CSV from 23andMe and
record its confidence level and NCBI Build 37 [H43 @2026-12-12]. In the second map,
paste the 23andMe ancestry coordinates into the dedicated ancestry composition importer
[H18 @2026-12-12]. Apply the build check in step 1 before comparing coordinates.

Give comparable population groups similar colors and keep both providers' original labels.
When the parental copies are identified, align both maps with paternal above maternal.
Compare the same chromosome and coordinate span on the same parental copy. Leave the
side-specific comparison open wherever a copy's parental side is unresolved. Read the
original labels before treating matching colors as agreement. [S80]

**Privacy gate:** <!-- privacy-gate: export, third-party-tool --> FamilyTreeDNA's painted-segment file holds the tester's own DNA data; answer the privacy gate in `SKILL.md` before downloading it or importing it into DNA Painter.

Read FamilyTreeDNA's myOrigins Chromosome Painter segments, downloaded with **Download Segments**, as provider estimates in the same way, with two further limits. FamilyTreeDNA paints by super population or by continental region; its population clusters are listed in the sidebar but not painted [H15 @2026-11-12]. For example, the developer’s table listed Ireland while his painted segments were labelled Western Europe [S34 @2026-11-12]. FamilyTreeDNA also paints each chromosome's maternal and paternal copies in an arbitrary order [H15 @2026-11-12], so never read its haplotype 1 and haplotype 2 labels as parental sides, even when a parent has tested there. The developer found his father’s Ashkenazi Jewish ancestry labelled on both haplotypes. Retain the unknown or both assignment on import [S33 @2026-11-12].

When a tested mother and child have overlapping population estimates on a verified
inherited copy, use the child's existing map to inspect that span alongside measured
maternal cousin segments in the same build. Record the oldest documented ancestor or
couple each overlapping comparison supports for that span [S92, S33]. Use available
mtDNA from a documented direct maternal descendant of the last known woman to assess
the proposed maternal line [S92, H48]. Keep the autosomal assignment at the last ancestor
or couple supported by the segment comparisons and pedigrees, even when the mtDNA is
consistent with the older line.

## 2. Copy or merge map data without changing whose DNA it represents

**Privacy gate:** <!-- privacy-gate: export --> Copying or exporting map data moves matches' segment data and identities into the clipboard, a CSV file or another map. A groups-only copy puts the source map's ancestor and group labels into a new map in the same DNA Painter account. Answer the privacy gate in `SKILL.md` first.

Choose the smallest transfer that answers the question. Duplicate the map for an alternative analysis; copy one match for a focused comparison; export a filtered subset for an ancestor; export the unfiltered table for a whole-map transfer. Use these as alternate maps of the same focal tester. [S4]

1. Duplicate through the settings cog if you need a working copy. Edit or remove groups in that copy.
2. For one match, click one of its segments, choose **View match**, then **Copy match segment data to clipboard**. Paste into the destination's **Paint a new match** form.
3. For one interval, click the segment, then the chromosome number inside its popup; the clipboard receives that segment's data.
4. For a map or subset, open settings → **All segment data**. Set or clear table filters deliberately, then choose **CSV file**. That CSV contains the table currently displayed. Import it through **Import segment data** where available. [S4]
5. Record the source and destination map names, filters and expected row count. Before pasting or importing into a nonempty map, require the incoming and existing intervals to use one verified genome build; convert differing coordinates outside DNA Painter with a retained conversion record, or stop if a build is unknown. Check the imported interval count, identities and assignments against the exported table; inspect duplicate-looking intervals rather than assuming import deduplicated them.

To reuse the group labels and colors for another relative, open the settings cog above
chromosome 1 and choose **Duplicate**. Select **Duplicate the groups only, not the segments**,
then choose **Duplicate this chromosome map** [S76 @2026-12-12],
[H18 @2026-12-12]. Check that the copied map has the expected groups and no painted
segments. Identify the relative as the focal tester and paint their own authorized
comparisons through workflow 1.

**Privacy gate:** <!-- privacy-gate: export --> A map backup moves the focal tester's and
living matches' segment data and map annotations from DNA Painter to the user's own
device. Answer the privacy gate in `SKILL.md` before saving it.

For a spreadsheet-readable record of the whole map's segment rows, use the unfiltered
CSV from step 4. To keep the map's dedicated backup, choose **Data backup file** in
**All segment data** and save it on the user's own device
[S59 @2026-12-11], [H18 @2026-12-11].

**Artifact:** original map, working copy or destination map, dated CSV and transfer register. **Checkpoint:** the subset is intentional and the destination still describes the correct tester. To derive a child's map from a parent's phased map, use the next workflow rather than copying the whole map.

## 3. Remap inherited intervals with the Common Segment Generator

Use this when the intervals' chromosome copies are already known. The [Common Segment Generator](https://dnapainter.com/tools/csg) intersects coordinates; it does not compare genotypes or establish that overlapping matches share the same DNA. [S5, H1]

1. Select a phased ancestral interval set for a tested parent and the child's measured inheritance through that parent. For example, intersect a child's match to a grandparent with the relevant parent-map intervals assigned to the child's great-grandparent.
2. Save both input sets and document why they refer to the same inherited chromosome copy. Require both sets and the destination child map to use one verified genome build before intersecting their coordinates. If builds differ, convert the coordinates to that common build outside the generator and retain the originals and conversion record. If either build or chromosome copy is unknown, stop this remapping operation.
3. **Privacy gate:** <!-- privacy-gate: third-party-tool --> These sets carry a parent's and a child's DNA match data into the generator; answer the privacy gate in `SKILL.md` first. Paste the two sets into the generator and record the cM cutoff. Generate the common intervals. The blog's low 3 cM default was chosen for phased known-family data; it is not a general threshold for trusting small matches. [S5]
4. Inspect output endpoints: each interval must lie inside an interval from both inputs. Check X results against the documented X-inheritance path and the input coordinates. The developer discarded X intervals he judged false even in phased family data. [S5]
5. Paint the output on the child's map, naming the ancestral assignment and recording both inputs. Repeat separately for the other ancestral groups.

**Artifact:** paired inputs, intersected intervals and child-map entries. **Checkpoint:** the common genome build, chromosome copy and inheritance path are documented before any ancestral label is carried forward.

## 4. Calculate provisional missing intervals with the Inferred Segments Generator

Use subtraction when a close relative shares a known match on DNA the focal tester did not inherit. This requires the relationship path and grandparents' independence assumed by the method; coordinate subtraction alone cannot establish the ancestor. [S6]

1. Choose a match whose relevant relationship runs through one grandparent and establish that the relevant grandparents are unrelated. For example, use your sibling's comparison with a cousin who descends from your paternal grandfather's sibling. Retrieve two complete, comparable pairwise segment tables: focal tester–match and close relative–match. Record provider thresholds, genome build and comparison completeness. Require both tables and the destination map to use one verified genome build before subtraction; convert differing coordinates outside the generator and retain the conversion record, or stop if a build is unknown. A missing export or unavailable comparison is not a negative result.
2. **Privacy gate:** <!-- privacy-gate: third-party-tool --> Both tables carry living testers' and the match's segment data into the generator; answer the privacy gate in `SKILL.md` before pasting them. In the [Inferred Segments Generator](https://dnapainter.com/tools/isg), put the focal tester–match intervals in **box 1** and the close relative–match intervals in **box 2**. It returns box 2 minus box 1. A partial overlap can split or shorten an interval; reversing the boxes answers another question. [H2]
3. Save the generated intervals. Their cM values are recalculated; do not expect exact agreement with the provider's original values. [H2]
4. For a suitable parent/sibling comparison, a missing interval associated with one grandparent can support a provisional assignment to the other grandparent on that parental side. With a first cousin, the inference may only exclude a particular great-grandparent. Full-aunt/uncle segments can span fully identical regions and include DNA from both grandparents, so do not apply the simple whole-interval rule indiscriminately. [S6]
5. Keep all inferred intervals provisional. Paint using a match name such as `Match A — inferred`; put exclusions in segment notes instead of inventing a positive assignment. Compare with observed intervals before promoting any inferred label. A small shared subset below a provider's reporting threshold can explain an apparent discrepancy. [S6]

Preview inferred intervals before you save them. Paste the generator's output into **Paint a new match**, lower the cM filter below the 7 cM default so that short inferred pieces are kept, and click **Preview these segments** to overlay them without saving; then filter the map to the parental side the inference concerns [S30 @2026-11-12], [H10 @2026-11-12], [H11 @2026-11-12]. The developer lowers the filter to 6 cM in a full-aunt example because inferred intervals are often small parts of larger measured segments [S30 @2026-11-12]. Use the lower filter for inferred output only; it is no reason to paint small ordinary matches.

For the specific tested-grandparent scenario, box 1 can contain your measured match to that grandparent and box 2 can be populated with a full chromosome set to infer the other grandparent's contribution on that parental side. Use this shortcut here for autosomes: remove X from the populated second field before generating and handle X through the linked X-inheritance recipe. Missing X comparison data or a male's paternal-grandparent path otherwise risks an erroneous full-X inference. The built-in full set accounts for unsampled starts on chromosomes 13, 14, 15, 21 and 22; do not replace it with hand-made `1–end` intervals. [S7, H2]

**Artifact:** both pairwise tables, generated intervals and visibly inferred map labels. **Checkpoint:** verify the common genome build, distinguish `no reported interval` from demonstrated absence of inherited DNA, and retain the limited conclusion justified by the relative used.

## 5. Combine overlapping comparisons with the Distinct Segment Generator

Use the [Distinct Segment Generator](https://dnapainter.com/tools/dsg) when several relatives share segments with the same target match and you want the distinct coordinate span represented across their comparisons. Pasting multiple sets returns merged distinct intervals and recalculated cM; the tool assumes build 37. [S8, H3]

1. Save one pairwise table for each relative–target comparison. Label the people and require all input coordinates to be verified build 37 before combining sets. Convert other builds outside the generator and retain the originals and conversion record; stop if a build is unknown. [H3]
2. **Privacy gate:** <!-- privacy-gate: third-party-tool --> Several relatives' segment tables with the target match go into the generator; answer the privacy gate in `SKILL.md` first. Paste the selected sets into the single input box and generate distinct segments.
3. Save the output and total. Inspect an overlapping chromosome to confirm that the shared span is not counted repeatedly.
4. Keep the original per-person tables. The combined output is a coordinate union across these comparisons, not a measured match between an untested ancestor and the target, and not a single relative's ordinary pairwise cM total.
5. Use it to prioritize a match for further tree research while recording the proposed transmission paths and remaining alternatives. The developer presents this use as experimental, not a definitive relationship-identification method. [S8]

**Artifact:** labeled source tables, distinct intervals and a prioritization note. **Checkpoint:** no relationship or ancestral-genome coverage claim is inferred solely from the union total.

Treat the union total as a minimum for what the untested ancestor shared with the target
match only if every interval came through that ancestor and no other path connects the
testers and the target. If you divide the union by a Coverage Estimator percentage
(workflow 6), compute that percentage for exactly the testers whose comparisons formed the
union. Label the quotient a modeled estimate and keep it beside the observed union; a low
percentage magnifies every error in the union. A Shared cM Project lookup from that
estimate is a hypothesis for tree research. The 2022 Legacy Tree article ranks this
estimate as stronger evidence of the relationship than any single tester's pairwise
amount; that ranking is not adopted here, because the quotient carries the coverage
figure's uncertainty while the pairwise amounts are measured. [S25]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Each sibling's segment table with the match goes into the Shared cM Investigator; answer the privacy gate in `SKILL.md` first.

When the testers are full siblings and the untested person is their parent, use the [Shared cM Investigator](https://dnapainter.com/tools/sci) to estimate that parent's total with the match. Paste each sibling's segments with the match into a separate field. For a sibling who tested and shares nothing with the match, tick **Sibling has tested but shares no segments of DNA with the match**: a blank field leaves that sibling out of the calculation, which raises the estimate [S37 @2026-11-12], [H13 @2026-11-12]. The tool needs valid data from two or more siblings with at least two distinct segments. It totals the siblings' distinct segments and divides by 1 − (½)^S, the average share of a parent's DNA that S siblings carry between them (75% for two) [H13 @2026-11-12], [S38 @2026-11-12].

Label that result a modeled estimate, never a measured cM, before you take it to the Shared cM tool or WATO. It runs low when the tested siblings between them carry less of the parent's shared DNA than the average share the divisor assumes, as when a large segment reached no tested child, and high when they carry more, as when all of it reached them, most of all with only two siblings [S37 @2026-11-12], [S38 @2026-11-12]. It runs high under endogamy, pedigree collapse or related parents, because it assumes the shared DNA came through one parent [S37 @2026-11-12], [S38 @2026-11-12]. In a four-sibling comparison, one estimate was 50 cM against a measured 62.6 cM [S37 @2026-11-12]. The discrepancy in that family gives no general error margin.

## 6. Plan the next descendant's test with the Coverage Estimator

Use the [Coverage Estimator](https://dnapainter.com/tools/coverage) for a different question: how much of an ancestor's autosomal DNA is expected to be represented by tested descendants? It takes a descendancy tree and tester marks, not a segment union. [S9, H4]

When investigating a tester's own parentage from their accessible autosomal test, skip the
descendant estimate. Count their own test as full coverage of that person for this planning
decision and start with their results in the [unknown parentage workflow](unknown-parentage-wato.md)
[S72, S73].

For coverage of a parent, start at 50% for one tested child. Each additional child of that
parent adds an expected half of the coverage still missing. Use the shrinking percentage-point
gain to decide whether another sibling's test is worth the cost [S72, S73].

For coverage of a grandparent, start at an expected 25% for one tested grandchild. If all
tested grandchildren descend through one child of the grandparent, estimate their coverage of
that child first and halve it. Coverage through that child tops out at 50% of the grandparent's
autosomal DNA [S72, S73].

When no child of the grandparent can test, prioritize grandchildren through different children
of the grandparent. In the simple model with one descent path per tester, each new branch with
one tested grandchild adds an expected quarter of the coverage still missing. The model gives
57.8% for three grandchildren on separate branches, 48.4% for five siblings and 76.3% for five
grandchildren on separate branches [S72, S73, S75].

In a mixed group, combine siblings within their branch before adding its contribution to the
grandparent's estimate. For three grandchildren on separate branches and a sibling pair on a
fourth, the pair covers an expected 75% of their parent. Apply half of that (37.5%) to the
42.2% still uncovered by the first three branches. The fourth branch adds about 15.8 percentage
points [S72, S73, S75].

**Privacy gate:** <!-- privacy-gate: upload, export, third-party-tool --> The descendancy tree holds living descendants' names, testing status and willingness. Entering or importing these details puts them into the DNA Painter tool, a transfer sends a descendant's DNA results to the receiving database, and a tree download moves the tree to the user's device. Answer the privacy gate in `SKILL.md` before any of these steps.

1. Start a tree with the ancestor as root; add the documented descendants or import a GEDCOM and select that ancestor. Back up an existing tree before GEDCOM import, which replaces its contents.
2. Mark the descendants whose tests you can use. Check every tester's descent paths to the root: a tester related to the root more than once must appear on each documented path and be marked as tested at each occurrence. These are occurrences of the same tester, not additional independent tests. Record database access; realizing the full represented coverage requires access to the tests in the same database. A mixed-database tree is not automatically an accessible combined research dataset. [H4]
3. Mark deceased people and known testing willingness. Note the current estimate, request next-tester suggestions and compare feasible candidates. Suggestions exclude people marked willing as well as unwilling, so compare willing candidates manually too. A tested child of an already-tested parent does not add coverage in this model. [S9]
4. Record the proposed tester, the request the suggestion implies and the expected change, then compare feasibility with the research question. A suggested descendant may already have tested in another database or without sharing results with you; for that person the suggestion calls for access to the result or, where the research database accepts uploads, a transfer, not automatically a new test. This is a planning estimate based on typical inheritance; actual inherited DNA can differ. [S9, S25]
5. Save to the account where available and download the Coverage tree text file as a recoverable artifact. A browser-local tree can disappear when browser data is cleared. [H4]

Run step 2 separately for each database. Hover over each descendant whose results you can use
there and choose **Mark as tested**. Read the updated estimate at the upper left and record it
with the database and tester roster [S72 @2026-12-11], [H37 @2026-12-11].

To estimate the gain from testing the remaining grandchildren, keep the current coverage
and actual tester roster in local notes. After clearing the same privacy gate for a
working tree, keep the same database and available tests and mark every remaining grandchild
in the proposed roster as tested. Record the gain in percentage points and label the second
figure as the modeled ceiling for that roster if all its results are accessible in that
database [S104 @2026-12-12], [H37 @2026-12-12].

Two siblings with one accessible kit each in different databases give 50% coverage of their
shared parent in each database. Count the expected 75% only in a database where both kits are
accessible [S72, S73].

MyHeritage no longer accepts new DNA uploads from other testing services. Rule it out as a
destination for a new transfer in step 4 [H38 @2026-12-11].

Before requesting next-tester suggestions, open **Add/Edit Details** for the relevant person.
Enter a known death year or select **Deceased** if the year is unknown to exclude that person
from suggestions [S72 @2026-12-11], [S74 @2026-12-11], [H37 @2026-12-11]. Record a known
refusal or willingness in the same form to surface the next eligible candidates. For someone
willing whose results are pending, leave them unmarked as a tester until the results are available
for this run [S72 @2026-12-11], [S74 @2026-12-11], [H37 @2026-12-11].

If the next-tester list is empty, check that **Show next tester suggestions** is on and look
for eligible descendants omitted from the tree. Read the coverage percentage separately. The
list can be empty while estimated coverage is still partial [S72 @2026-12-11], [H37 @2026-12-11].

For a planned ancestral reconstruction, rank candidate descendant tests by the modeled gain
over the set of tests already available for that reconstruction. Use that gain to choose which
descendant results to prioritize in the plan [S72, S73].

**Artifact:** descendant tree, accessible-tester inventory, saved tree file and next-test decision. **Checkpoint:** the displayed percentage remains an estimate; the tree and available tests are checked before interpreting lack of useful matches as evidence against the ancestral hypothesis.

## 7. Annotate a cluster-derived map without assigning the whole cluster

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Cluster HTML, shared-segment CSVs and
the generated map name living matches and carry the tester's and matches' segment data.
Answer the privacy gate in `SKILL.md` before importing or annotating them in DNA Painter.

When an existing cluster result needs annotations, preserve its original HTML, focal tester,
database, run date and filters. The January 2020 Cluster Auto Painter walkthrough describes
supported cluster HTML and, for its GEDmatch/MyHeritage inputs, a separate shared-segment CSV.
Check the actual importer's requirements before generating a separate working map; a cluster
matrix without matching coordinates is not itself a segment table. [S11]

For a supplied GEDmatch **AutoKinship** report with triangulation results, take the
group ID, chromosome, interval and members from **AutoSegment** [S83, H44]. Use
**AutoTree** common-ancestor leads to trace those members' descent. Leave the interval
unassigned until the segment and pedigree evidence support the same source [S83, H44].

After the gate clears, load a compatible AutoSegment cluster HTML containing the group
in **Cluster Auto Painter**. Supply the matching segment CSV if requested and generate
a separate working map [S84 @2026-12-12], [H45 @2026-12-12]. Check the painted members
and intervals against the reported triangulation group. If compatible files are
unavailable, use the gated painting workflow in section 1 for the group's verified pairwise rows.

1. Inspect the generated map's available match report and find an identified match. Check the
   match's source comparison and the cluster it was placed in before annotating it.
2. Record the documented relationship and its source as a match-level note. Assign a parental
   side or ancestor to an interval only when that interval has its own support; leave uncertain
   intervals unassigned. Retain the original cluster membership in the notes or operation register.
3. Review other matches individually and save the annotated map beside the original cluster
   output. Keep the relationship evidence distinguishable from imported cluster membership.

On one cluster overlay, two matches overlapped and one had a known maternal assignment [S11]. Before assigning the other to that side or to a particular ancestor, look for independent evidence such as phased inheritance or mutual segment matching. An overlap visible on the tester’s map alone cannot establish triangulation.

**Artifact:** original cluster inputs, annotated working map and assignment evidence.
**Checkpoint:** a documented relationship has not silently assigned all of the match's
segments or every member of its cluster to one parental side or ancestor.

## 8. Turn a direct-ancestor tree into a bounded research worklist

An ancestral tree starts with the person whose ancestors are being examined. It differs from
the descendancy tree used by the Coverage Estimator in workflow 6. The tutorials describe
GEDCOM root selection, tree completeness and repeated-path views, and a separate Brick Walls
report. Treat their button names, limits and defaults as dated descriptions. [S12, S13, S14]

Check the account's tree allowance before planning a separate tree for another root. A free
account can create its first ancestral tree. Creating additional ancestral trees requires a
subscription [S97 @2026-12-12], [H27 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: upload, export, publish --> A pedigree or GEDCOM may include living people; importing saves their permitted pedigree details to DNA Painter, exporting moves their report rows to the user's device, and a shared view exposes pedigree details and annotations to anyone with its link. Answer the privacy gate in `SKILL.md` first.

1. Preserve the input tree and identify the intended root. In the available import or manual
   entry view, record the included generation depth, notes and living-person handling. Check
   the resulting root and known ancestors against the input before interpreting gaps.
2. Inspect the tree's available completeness and repeated-path views. Distinguish a missing
   ancestor within the imported scope from a generation omitted by the import or view. Repeated
   appearances are paths to a person in the supplied pedigree, not independent proof of that
   person's identity or of DNA inherited along each path. [S12, S14]
3. Build a worklist from the available ancestor-gap report or visible tree. Record the displayed
   generation filter and preserve the shown rows when exporting; the December 2024 tutorial
   describes a default recent-generation subset and a CSV of the displayed table. Keep each
   gap or surname clue tied to its branch and label unproved clues as hypotheses. [S13, S14]
4. Keep source-backed annotations separate from inherited colors or automatically propagated
   labels. Before sharing, inspect the actual view and its living-person/notes scope; if that
   scope cannot be checked, keep the worklist local. The output selects documentary follow-up,
   not a new ancestral or genetic conclusion. [S12, S14]

**Privacy gate:** <!-- privacy-gate: export --> A WikiTree GEDCOM moves the focal tester's and relatives' profile names, dates, places, family links and any included notes from WikiTree to the user's own device. Answer the privacy gate in `SKILL.md` before downloading.

For a pedigree kept in WikiTree, download the authorized WikiTree GEDCOM from its
[GEDCOM download page](https://www.wikitree.com/wiki/Special:DownloadGedcom) after
the export gate clears and the user is signed in [H49 @2026-12-12], [H50 @2026-12-12].
Check that the file includes the focal tester and the parent links needed to reach
the branch under study. If a link is missing, record the export gap before drawing
conclusions from the chart.

Use the gated **Ancestral Trees** import below to display the focal tester's direct
pedigree as a snapshot of the export [S93 @2026-12-12], [H25 @2026-12-12]. Check the
documented path against the ancestor or couple labels on the tester's chromosome map.
Use section 1 for any new measured match segments.

After the gate clears, open **Ancestral Trees** → **Create a new tree** on a computer.
Choose **Load GEDCOM**, drop or browse for the file, and select the intended root from
the name results. Check **Import Settings** and choose **Import ancestors** to save that
person's direct pedigree [S14 @2026-12-11], [S12 @2026-12-11]. The GEDCOM is read on
the user's device and DNA Painter saves the extracted pedigree [H25 @2026-12-11].

If the imported pedigree ends at the fourth great-grandparents, check the account and
the import setting before logging a gap. Import through that level on a free account.
Importing more generations requires a subscription [S14 @2026-12-11], [H27 @2026-12-11].
To extend the tree manually, select the last documented person, choose **Add parents**,
and fill in supported earlier ancestors in the new nodes [S14 @2026-12-11], [S12 @2026-12-11].

Read **Living** in the imported tree as the default placeholder for someone DNA Painter
classified as living. The default omits their other details. Choose **Import the names
and details of living people as is** only for data and people cleared for storage in
DNA Painter [S14 @2026-12-11], [S12 @2026-12-11], [H26 @2026-12-11].

Open **Reports** → **Tree completeness** to see how much of each generation is filled.
If the import detects repeated ancestors, open **Pedigree collapse** in the same menu
to see which people recur and how often [S14 @2026-12-11], [S13 @2026-12-11],
[H26 @2026-12-11]. Read both reports within the imported generation depth.

For a pedigree-collapse tally, count each person listed in **Pedigree collapse** once.
Keep the number of people, each person's occurrence count and the imported generation
depth in the local worklist [S100 @2026-12-12], [H26 @2026-12-12].

In **Fan**, hover over a recurring ancestor to trace the path to the root. Use the label
above the trail to spot multiple relationships, then check each displayed path against
the source pedigree [S76 @2026-12-12], [S14 @2026-12-12], [H26 @2026-12-12].

In a match's shared tree, use **Search** for names and places of deceased ancestors
from the documented pedigree. Treat a hit as a lead to check in both trees. If the
search finds no plausible overlap, switch to **Fan** and use the shortest branches to
identify lines to extend past their last documented ancestor. Keep the connection open
where either pedigree ends too early [S14 @2026-12-11], [H26 @2026-12-11].

Under **DNA filters**, use **Show X-DNA path** on the focal tester's tree to narrow the
possible source branches before checking shared matches. Treat highlighted ancestors as
candidates and evaluate the X match through [X-DNA and phasing judgment](xdna-phasing-judgment.md)
[S14 @2026-12-11], [H26 @2026-12-11].

Use **Show Y-DNA path** or **Show mitochondrial DNA path** for the relevant line in
both testers' pedigrees. If the proposed ancestor is on both paths, compare the
reported haplogroups [S14 @2026-12-11], [H26 @2026-12-11]. Use the
[Y/mt workflow](ydna-mtdna-interpretation.md) to compare test resolution and tree versions
[H28 @2026-12-11], [H29 @2026-12-11]. When the haplogroups agree, record lineage
compatibility and keep the ancestor's identity subject to the pedigree evidence.

To audit saved labels, open the settings cog and under **Display options** choose
**mt haplogroups**, **Y haplogroups** or **Both mt & Y haplogroups**. Read the labels
in **Tree** or **Text**, or hover over the person in **Fan**. Choose **Ahnentafel
numbers** to identify the pedigree position when the same person appears on several
paths [S78 @2026-12-12], [S79 @2026-12-12], [H26 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: link --> Following a haplotree link sends the selected person's haplogroup to FamilyTreeDNA. Answer the privacy gate in `SKILL.md` first for living people's data.

Open the person overlay to inspect the saved haplogroup [S78 @2026-12-12]. After
the gate clears, follow the FamilyTreeDNA haplotree link if present. Use the linked
branch as a reference and check the original result to identify the tester and verify
the label [S78 @2026-12-12], [H39 @2026-12-12], [H40 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Saving tree annotations sends the tester's and living relatives' inferred ancestral relationships, branch clues, haplogroups or other labels to DNA Painter. Answer the privacy gate in `SKILL.md` first and keep uncleared details in local notes.

Save a cleared haplogroup on the tested person's entry and inspect where the label
appears. For a Y haplogroup, check the man's direct paternal ancestors and any direct
male-line descendants in the tree. For a mitochondrial haplogroup, check the person's
direct maternal ancestors and, for a woman's entry, any children in the tree. In pedigree collapse,
check those paths from every occurrence of the person [S78 @2026-12-12],
[S79 @2026-12-12], [H26 @2026-12-12]. Keep the original result with the tester
and label propagated entries as lineage inferences.

**Privacy gate:** <!-- privacy-gate: link --> Associating a mitoYDNA kit sends the living tester's kit ID and its link to their pedigree to DNA Painter. Tree viewers can follow the link and send that ID to mitoYDNA. Answer the privacy gate in `SKILL.md` before linking or opening the kit.

To link a cleared mitoYDNA kit, open the tree settings cog and choose **Add/edit
mitoYDNA info**. Save the ID in the mitochondrial DNA field or the Y-DNA field when
that field is shown. Check the link in the root person's overlay and in an overlay
on the corresponding inheritance path [S78 @2026-12-12], [H26 @2026-12-12],
[H41 @2026-12-12]. Inspect which kit details the link exposes to the intended
audience before sharing the tree [H42 @2026-12-12].

Use **Mark as a genetic ancestor** when a close autosomal match and documented descent
support inheritance through the ancestor [S14 @2026-12-11], [S56 @2026-12-11],
[H25 @2026-12-11]. If the evidence reaches a child on the tester's line but leaves the
contributing parent unresolved, mark that child. Mark each parent only when the evidence
supports transmission from that parent. Check the marks that DNA Painter adds to
intervening ancestors against the supported path [S56 @2026-12-11].

If the only evidence for transmission from a known common ancestor is a small segment
with a distant cousin, leave that ancestor's genetic mark unset while other paths could
explain the segment. Apply the [small-segment checks](xdna-phasing-judgment.md) before
using it to mark a line [S14, S56, S57].

Apply **Show genetic ancestors** to audit the marks. In **Fan**, use the faded branches
to find lines still to corroborate [S14 @2026-12-11], [S56 @2026-12-11].

For each uncorroborated line, consider limited testing among descendants, little or no
detectable DNA inherited through the line and an error in the pedigree. Keep the branch
in the documented tree while investigating [S14, S57].

At a brick wall, open **Edit or add notes** for the last documented person. Put tentative
family leads in **Notes** and suspected surnames in **Surname clues**. Label the leads as
unproved and leave the missing ancestor's name field unresolved [S14 @2026-12-11],
[H26 @2026-12-11].

To color-code one direct branch, edit the person where it starts, open the color palette,
and apply the chosen color to that person's direct ancestors. Use the color to identify
the branch in the view and keep its evidence in the annotations [S14 @2026-12-11],
[H25 @2026-12-11], [H26 @2026-12-11].

In a shared tree, account for the default living-person mask when a name or details
are missing. The mask checks through great-great-grandparents and masks people with
both death date and death place blank [H25 @2026-12-11]. Before enabling sharing,
check for living people and identifying notes outside that mask. Enable **Show the names
and details of living people** only after the gate clears all people and fields exposed
by that setting [S14 @2026-12-11], [H25 @2026-12-11], [H26 @2026-12-11].

Once the audience and fields are cleared, open **Share**, enable sharing and copy the
link for the intended **Tree**, **Fan** or **Text** view. Inspect the read-only view
before using the link. Anyone with the link can see the shared tree, and the owner can
disable sharing to revoke the link [S14 @2026-12-11], [H25 @2026-12-11], [H26 @2026-12-11].

**Artifact:** root and import-scope note, preserved tree, branch-specific ancestor-gap worklist.
**Checkpoint:** every gap is interpreted within the observed tree scope; the percentage or
color of a tree view has not become a measurement of inherited DNA.

When using an available **Dimensions** view, name the category and retain the tree fields
from which its values were generated. Compare generated values with the person's source
facts, especially a country inferred from free-text birthplace. Correct a value only with
support and keep unresolved values unknown. A custom category needs a source for each
person's entry; a propagation checkbox supplies none for that person's ancestors. Save
the checked category view with its root and scope. Religion, cause of death and other
personal facts must not spread through a pedigree merely because a shared color is useful.
The 2021 tutorial supplies category creation and per-value editing; its limits and privacy
defaults require checking in the actual interface. [S21]

For a **Places** view, retain the original birthplace wording beside the generated location
and the root, generation and lineage filters shown. Check ambiguous placements against the
person's supported locality. Where the actual interface offers text-based re-geocoding or
a coordinate selector, save the proposed correction and its evidence, inspect the resulting
placement and keep the original wording. Leave an unresolved place unresolved; a country
default or a map search result does not establish it. A root location omitted by living-person
privacy is missing input, not evidence of an unknown birthplace; do not disclose it merely
to make a map render. The displayed connections link pedigree birthplaces, not observed
travel routes or the transmission of a particular DNA segment. [S22]

To assess regions attributed to a grandparent in AncestryDNA's **Regions by Parent
and Grandparent** view [H36 @2026-12-11], use a county-of-birth **Dimensions** category
in the existing ancestral tree [S21 @2026-12-11], [S27 @2026-12-11]. In its **Places**
view, select the lines for each of that grandparent's parents in turn to inspect
their documented birthplaces [S22 @2026-12-11]. Compare the birthplaces with the area
shown for each region. If a region covers birthplaces on both branches, keep both
branches open [S27 @2026-12-11].

## 9. Audit a numeric pair matrix against its measurements and relationships

**Use when:** you have pairwise shared amounts and want to check their entry or compare them
with separately documented relationships. This is a numeric audit, not an ICW graph analysis.

**Privacy gate:** <!-- privacy-gate: third-party-tool, publish --> The matrix holds identified
living testers' shared cM amounts; answer the privacy gate in `SKILL.md` before entering them
or sharing or exporting a view.

1. Give each tester a distinct identifier and retain each pair's provider, report date,
   supplied amount and source. Keep unknown amounts blank. Names copied from a cluster
   do not supply cM values; the November 2025 example explicitly leaves those for manual
   entry. Use only an import or manual-entry route actually available for the supplied
   data, then compare the saved cells with their sources. [S15, S18]
2. Enter relationships separately from measurements and retain their documentary basis.
   Leave an unresolved relationship unknown or in a hypothesis note. If a sibling-clone
   control is available, check every copied relationship for that new tester, including
   half relationships or multiple paths; enter the new tester's own measured amounts.
   The August 2025 example copies relationship labels but leaves cM blank. [S15, S17]
3. Inspect one tester's pair values at a time. Where relationship-based percentile or
   standard-deviation views are offered, retain the selected mode, displayed relationship
   and reference-data label beside the raw amount. Use an unusual display to recheck
   the input, tester identity and relationship evidence. A percentile describes position
   in the referenced distribution; it is not a probability that the relationship is true.
   No SD cutoff, exclusion threshold or reference-model validation is supplied here.
   If the display's basis is unavailable, retain it as an unexplained provider output. [S16, S17]
4. Preserve the original matrix and a correction log. Reopen the saved result after edits;
   do not assume that a historical edit-mode save/cancel behavior still applies. A symmetric
   pair shown twice remains one comparison. Keep any shared/exported view within the
   permissions and fields actually inspected. [S16]

**Privacy gate:** <!-- privacy-gate: export --> A matrix export file holds identified living testers' shared amounts and relationships; answer the privacy gate in `SKILL.md` before saving or sharing it.

When you preserve the matrix, export it in a form that keeps the relationships. On 2026-11-12 the example matrix offered **Export matrix as CSV**, **Export matrix as CSV with relationships** and **Export matrix JSON data**; a JSON file loads back through **Load** and overwrites everything in the matrix, so export the current matrix before loading one [H14 @2026-11-12]. The launch post describes the plain CSV as testers and shared amounts only, and pasted FamilyTreeDNA or GEDmatch data as bringing no relationships [S15 @2026-11-12]. Relationships come from your own entries or from a CSV that includes them [H14 @2026-11-12].

**Artifact:** an identified pair table with source amounts, independently sourced relationships,
observed display mode, discrepancies and correction history.
**Checkpoint:** no pasted name, copied relationship, blank cell or display outlier has become
a measured amount or a new relationship conclusion.

## 10. Inspect Shared cM histograms and a two-value range screen

Use the available Shared cM Project view to inspect a reported amount against a named
relationship's reference observations. Preserve the tester pair, provider, date, total
definition and displayed project version. These totals do not supply painting coordinates.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Shared cM Project lookup sends living testers' pairwise shared cM amounts to DNA Painter. The percentage field sends the pair's reported shared-DNA percentage to DNA Painter. Answer the privacy gate in `SKILL.md` before entry and keep names and kit identifiers local.

If the privacy gate remains unresolved, use the chart to compare the sourced amounts locally.

Enter one match's sourced total in the Shared cM Project's total-cM field and retain the
highlighted candidate relationships [H5 @2026-11-22]. For branch work, screen each pair
separately, following the one-match lookup from the available excerpt of each presentation
[S42 @2026-11-22], [S43 @2026-11-22], [S44 @2026-11-22], [S45 @2026-11-22]. Keep each
result with its own amount and pair. Keep a set of relationship hypotheses open for the
pedigree checks below.

If the source reports only a percentage on the 23andMe scale, enter the reported shared-DNA
percentage using **or enter %**. Record the original percentage and label the result as
converted using the tool's 7,440 cM baseline. Leave percentages on a different or unknown
scale out of this field [S49 @2026-12-11], [H5 @2026-12-11].

When endogamy is documented or suspected, use the displayed ranges as a reference.
Check additional descent paths that could raise the total and make a relationship
look closer. A single high total cannot diagnose endogamy. The tool's reference
statistics do not account for endogamy or pedigree collapse
[S49 @2026-12-11], [S47 @2026-12-11], [H5 @2026-12-11].

Look up an already proposed relationship by name in the Shared cM Project chart, using
the lookup from the available excerpt of each tutorial [S43 @2026-11-22], [S44 @2026-11-22].
Read the single number in its box as the mean and the limits below it as the displayed
99th-percentile range. Click the box to see the histogram of submissions [H5 @2026-11-22].
Use the histogram check from the available excerpt of the interview to decide whether
a total near either end warrants follow-up [S42 @2026-11-22]. If an amount is near or
outside the displayed range, recheck the tester pair, the source total and both descent
paths before ruling out the relationship. A reference range can omit genuine outliers.

For each proposed relationship, read the mean and standard deviation below its
histogram [H5 @2026-12-12], [S31 @2026-12-12].

Compare an above-mean total with the mean plus one standard deviation for that
relationship [S102]. In Shared cM Project 4.0, use 116 cM as that comparison point
for third cousins (73 cM mean + 43 cM standard deviation) [S55]. Use the bin counts
to judge how uncommon the total is [S31].

Keep a pedigree-supported second relationship path in play even when the shared total
fits the single-relationship distribution [S102]. In Elder's example, double third cousins
shared amounts between the third-cousin mean and one standard deviation above it
[S102, S55]. For an unusually high total among close cousins or cousins with several
plausible shared ancestral couples, investigate the additional paths before favoring a
closer single relationship [S102].

If the total sits in a sparsely populated histogram tail, keep an outlier on the
proposed path in play and test other pedigree-compatible relationships [S90, S31].
Above the upper end of the displayed range, test for a closer relationship and
check both pedigrees for an additional shared line [S90, S32].

Use the Shared cM Project 4.0 chart locally to compare two illustrative totals with the first-cousin range of 396–1,397 cM. At 870 cM, the ranges also fit a great-grandparent and great-grandchild or a half-aunt or half-uncle and half-niece or half-nephew. At 1,800 cM, above the first-cousin range, the ranges fit a grandparent and grandchild, an aunt or uncle and niece or nephew, and full or half siblings. Use birth years and documented parent links to test each placement and establish who is in which generation. If the pedigree supports a first-cousin path at 1,800 cM, keep it open while checking the source total and any additional shared line. [H5]

Keep a pedigree-supported grandparent–grandchild hypothesis open below the 984 cM
lower limit displayed in Shared cM Project 4.0 [H5 @2026-12-12]. If the intervening
parent has tested, use the available DNA comparisons to check both parent–child links
[S81 @2026-12-12].

In one case supported by chromosome comparisons, a paternal grandmother and grandchild
shared about 658 cM [S81, S82].

For a proposed parent, compare the measured total with the **Parent** entry, following the
chart example from the available excerpt of Jenny Rappaport's talk [S63 @2026-12-11].
In Shared cM Project 4.0,
read 3,485 cM as the mean and 2,376–3,720 cM as the displayed 99th-percentile range
[H5 @2026-12-11]. Check the parent histogram before treating a total near either limit
as typical.

If a shared-cM predictor labels a match as a parent, keep a maternal-aunt hypothesis
open when the match could be the tester's mother's identical twin. Require independent
evidence of the parent–child link before assigning either twin as the parent [S101, H52].

For a permitted comparison with a proposed father's full sister, check the pair's total
locally against the **Aunt / Uncle** entry from the child's perspective [S99 @2026-12-12],
[H5 @2026-12-12]. Shared cM Project 4.0 displays 1,201–2,282 cM for both **Aunt / Uncle**
and the reciprocal **Niece / Nephew** entry. Their displayed means are 1,741 cM and
1,740 cM respectively [H5 @2026-12-12].
Keep any candidate fathers who would predict the same relationship in play for the
documentary checks [S99 @2026-12-12].

When the Shared cM Tool ranks full siblings first for an unusually low AncestryDNA total,
keep parent–child in play even if the table omits it or gives it a low probability.
In a May 2023 report, the original cutoff led to a full-sibling call for a parent–child
pair, and the corrected model still gave the pair only 6% for parent–child [S65]. Check
the original AncestryDNA match category, the testers' ages, family history and other DNA
matches before choosing between the two [S65, H33].

When comparing totals above the mean across documented relationship types, calculate
100 × (observed cM − mean cM) ÷ mean cM for each pair using its own relationship mean.
Keep the observed total and reference mean beside the result. Use the percentage only
to describe how far the pair sits above its own mean. [S49, H5]

For a proposed second cousin, compare the total to the Shared cM Project 4.0 reference
range of 41–592 cM and check the overlapping ranges for removed cousins [H5 @2026-11-22].
Verify both descent paths to the proposed common ancestors before settling on the
second-cousin label [S41 @2026-11-22].

At an illustrative 200 cM, the Shared cM Project 4.0 ranges fit second cousins, third cousins, half first cousins once removed, first cousins twice removed, and a great-great-aunt or great-great-uncle with a great-great-niece or great-great-nephew. Use the chart locally and trace the parent links each placement requires in both pedigrees. Keep other pedigree-supported placements open. [H5]

When a fourth-cousin path competes with a half-sibling, half-niece or half-nephew,
or half-great-niece or half-great-nephew path, compare the same sourced total with
each reference range [S107 @2026-12-12]. Shared cM Project 4.0 displays 0–139 cM for
fourth cousins, with a 35 cM mean among pairs sharing detectable DNA. The closer
relationships' ranges start at 1,160, 492 and 184 cM respectively
[H5 @2026-12-12]. Use the range fit to guide the pedigree checks.

Keep a supported third-cousin path in the research worklist even when the provider reports
no detectable match. A detection study found that some simulated third cousins fell below
its threshold [S47]. Use the documented pedigree to order relationships by distance, as
the comparison from the available excerpt of the interview illustrates [S42]. The published
second- and third-cousin ranges in Shared cM Project 4.0 overlap, so a larger total can
belong to the more distant path [H5].

Where the view also shows relationship probabilities, record the basis it states for them;
if none is stated, record the basis as unknown. A basis drawn from AncestryDNA simulations
or probabilities fits Ancestry's Timber-weighted totals most directly. On 2026-10-23
DNA Painter's Shared cM Project tool credited its probabilities to "stats from The DNA
Geek"; the 2024 Legacy Tree article traces those to AncestryDNA's white paper. Before
using such a probability with another company's total, state that mismatch in the note;
do not present the figure as calibrated for that company. [S26, H5]

When comparing saved Shared cM Tool and WATO results, record the probability set used
by each. The Shared cM Tool's original probability table and WATO's 2016 set both draw
on Figure 5.2 of the 2016 AncestryDNA Matching White Paper [S66 @2026-12-11],
[S32 @2026-12-11], [H34 @2026-12-11]. Figure 5.2 uses cM before Timber adjustment,
so verify the total's definition even for an AncestryDNA result [H33 @2026-12-11].
WATO Plus defaults to the 2020 set compiled from probabilities on Ancestry's website
[H34 @2026-12-11]. When both tools use the same pair amount and probability set, count
their agreement once.

Use **Most distant common ancestors** in the single-value Shared cM Tool to plan how far
back to search when a single relationship path is plausible and neither endogamy nor
pedigree collapse is suspected [H5 @2026-12-11]. Keep closer candidates in play and
leave deeper connections open. When the displayed generation has a dotted underline,
hover over it to see the probability cutoff and an example relationship behind the
estimate [S70 @2026-12-11]. At launch, the tool used the most distant relationship
that met a 1% probability cutoff [S70 @2026-12-11]. The 70 cM example showed the
eighth-great-grandparent level, with sixth cousin twice removed among the possibilities
[S70 @2026-12-11], [S71 @2026-12-11].

For a 50 cM match, allow for a connection older than the available records, particularly
where endogamy could make the relationship look closer [S70, S47]. Leave the common
ancestor unresolved if the available pedigrees cannot establish the connection.

For a proposed cluster placement, write down the relationship it predicts for each
tester–match pair. Once the gate clears for that pair, use the one-match lookup above
to check its sourced total against the prediction [S62 @2026-12-11], [H5 @2026-12-11].
Treat a compatible total as support and seek independent evidence for the placement.
If the probability table is available, flag a predicted relationship for follow-up when
its group has a very low probability or the table omits it [S62 @2026-12-11],
[S32 @2026-12-11]. Recheck the pair's total and both descent paths and consult the
Shared cM Project range before changing the placement. The probability model can give
a zero for a total inside that range [S32 @2026-12-11].

1. Open the histogram for a relationship being considered and retain the entered cM,
   bin and displayed number of submissions. A value inside the published range does
   not establish the relationship. Where percentages below and above the entered value
   are shown, record which relationship's distribution they describe. The August 2022
   tutorial uses approximate interpolation within histogram bins; these percentages
   are not probabilities that one relationship is true rather than another. [S23]

   In the probability table, a probability given for a group of genetically equivalent
   relationships belongs to the whole group: do not report it as the chance of one label
   in that group, such as second cousin when the group also holds first cousin twice
   removed. The histograms are per relationship and come from separate reference data;
   keep the two outputs apart. [S26]
2. For an available two-value view, identify both measured tester–match pairs first.
   Check that the two testers have the same genealogical relationship to the match
   under the hypothesis being examined. Full siblings are the tutorial's starting
   example; same-generation cousins need additional path checks. Extra relationships
   through an unshared ancestor or different generations can invalidate this screen.
   Preserve each total's definition; an unavailable comparison is not a measured zero.
   Do not choose between filtered and unfiltered totals to favor a hypothesis. [S24]
3. Enter the two eligible amounts and save the displayed relationship ranges that
   accommodate both. This is a range screen, not a joint probability calculation or
   relationship proof. The November 2022 tutorial's histogram percentages describe
   the **first** input: check the actual view's labels, and swap the order if needed
   to inspect the other amount. Keep the original pair labels with both views. [S24]
4. If using the highest and lowest of several eligible relatives' amounts, retain
   the full measurement set and eligibility checks. The relatives' results are not
   independent evidence. A surprising screen result sends you back to the inputs,
   paths and reference scope; it does not by itself reject a documented relationship.

For two first-cousin testers, use a proposed common ancestor with the match in the
testers' shared grandparents' generation or farther back. Trace both paths and use
the pair only when both predict the same relationship to the match, including degree,
removal and whether the relationship is full or half [S108, S24].

When more than two pairs qualify, start with the lowest and highest comparable totals
[S108 @2026-12-12], [S24 @2026-12-12]. Keep eligible sibling comparisons even when
their totals differ sharply. If one pair shares detectable DNA and another eligible
comparison confirms no detectable sharing, retain the latter's 0 cM total
[S108 @2026-12-12], [S24 @2026-12-12].
After the gate clears for both pairs, enter 0 cM in **First shared cM amount** and the
other eligible total in **Second shared cM amount** [S108 @2026-12-12],
[H53 @2026-12-12]. Check that the screen uses both values. If the screen drops either
value, check both amounts against each reference range locally. Keep pedigree-compatible
candidates whose ranges fit both amounts, including the zero [S24 @2026-12-12].

If the histogram omits the zero, use a temporary 1 cM entry for the histogram display
after the same gate clears [S108 @2026-12-12]. Open the relationship selected in the
original screen [H53 @2026-12-12]. Read the arrows as positions of the entered amounts
and check which values the graph marks [S24 @2026-12-12], [S31 @2026-12-12]. Keep 0 cM
in the pair record and restore it for range screening.

When the pedigree predicts the same relationship to a match for two cousins, keep
that relationship in play if both totals fit its reference range, even when the
totals differ sharply [H5]. Allow for variation from recombination and segregation
[S86], following the advice from the available excerpt [S85].

Read each histogram bar by its upper label: a bar labelled 600 holds the submissions from 501 to 600 cM, so a bar covers the amounts above the previous bar's label up to its own [S31 @2026-11-12], [S23 @2026-11-12]. The relationship box gives the low-to-high range at the 99th percentile [H5 @2026-11-12]; before treating an amount near either end as typical, see where most submissions fall. The 2020 parent/child histogram showed most submissions at 3,300–3,900 cM despite the reported 2,376 cM lower bound. The developer could not distinguish outliers from possible input errors at that end [S32 @2026-11-12]. For relationships more distant than half second cousin, the box average counts only pairs that shared detectable DNA [H5 @2026-11-12]. Do not use the fifth-cousin average of 25 cM as the amount any fifth cousin is expected to share: the same post estimates that only about 10–30% of fifth cousins share detectable DNA, so a missing match does not by itself count against a distant relationship [S32 @2026-11-12].

Judge the tails of a Shared cM Project 4.0 histogram by the submission count for that
relationship and the counts in the relevant bins. Give sparsely sampled tails limited
weight. The project removed obvious errors, and the self-reported relationships and cM
totals can still contain mistakes [S66, S55].

Keep a pedigree-supported fifth-cousin hypothesis in play when a reported match falls below
the 25 cM mean [S54, S55]. In the March 2020 Shared cM Project 4.0 histogram, 11–20 cM was
the largest bin (353 of 1,130 submissions), followed by 21–30 cM (246) [S55].

For a possible full or half sibling, compare the pair's sourced total locally against both Shared cM Project 4.0 reference ranges [S40 @2026-11-20]. The chart gives 1,613–3,488 cM for full siblings and 1,160–2,436 cM for half siblings [H5 @2026-11-20]. Within the 1,613–2,436 cM overlap, keep both hypotheses open and look for independent evidence of whether the pair shares one parent or both.

When the two descent lines share one ancestor through that ancestor's different spouses,
compare the pair's sourced total locally with the Shared cM Project 4.0 half-cousin range
for the degree and removal on that path [S77, H5].

If the proposed relationship lacks reference statistics, keep the observed cM in the
local pair record and mark the range and standard deviation as unavailable. Shared cM
Project 4.0 omits half fourth cousins once removed [S103 @2026-12-12], [H5 @2026-12-12].
Keep the hypothesis open while checking both descent paths and shared matches for the
proposed line.

Compare half and full relationships using the group means in Shared cM Project 4.0.
Half first cousins average 449 cM versus 866 cM for full first cousins. Half nieces
and nephews average 871 cM versus 1,740 cM for full nieces and nephews. With one
removal, the first-cousin means fall from 449 to 224 cM for half cousins and from
866 to 433 cM for full cousins [H5 @2026-12-11]. Use the similar proportional change
to compare the two sets of means. Evaluate each parent's and child's measured total
against its own relationship range [S53 @2026-12-11].

In the same chart, the full first-cousin range overlaps the half first-cousin range
at 396–979 cM and the full first-cousin-once-removed range at 396–980 cM
[H5 @2026-12-11]. Keep each pedigree-compatible relationship in the overlap in
play even when its mean lies farther from the measured amount [S53 @2026-12-11].

Relationships that share one expected amount can put the common ancestor at different depths. In one band of Estes's generation chart, which counts generations back from the tester, the common ancestor with a half 1C3R is in the grandparents' generation, with a 2C2R or half 2C1R in the great-grandparents', and with a 3C in the great-great-grandparents' [S36]. Several relationships share the same expected amount and cannot be told apart by the amount alone [S39]. For a removed cousin the common ancestor also sits deeper in the younger person's tree than in the older person's, by the number of removals. For each relationship the amount allows, search the generation it implies in both trees. Take which of you is in the older generation from the pedigree; where the pedigree cannot tell yet, search both depths and use birth years only to test plausibility. Do not search only the same-generation depth.

If the available evidence suggests the match is one generation younger than the testers,
start the pedigree search with once-removed placements. Keep same-generation and
twice-removed placements open while the generation estimate is provisional [S108].
To order follow-up within that shortlist, compare where the same measured total falls
in each relationship's histogram. Give a sparsely populated tail lower priority and
retain the relationship when the pedigree still supports it [S108, S31].

**Artifact:** sourced pair amounts, relationship hypothesis and eligibility checks,
saved histogram/range views, reference version and interpretation note.
**Checkpoint:** a distribution percentage, missing comparison or two-input range fit
has not become a relationship probability or an inferred measurement.

## 11. Compare segment patterns in the Library of Matches

Open **Tools → Library of Matches** to see a public reference map of anonymized
segment examples for known relationships [S88 @2026-12-12], [H46 @2026-12-12],
[H47 @2026-12-12]. Keep the focal pair's segment data in its own local view.

Find the example nearest the focal pair's shared cM in the right-hand key and inspect
other examples with similar totals. Click **None**, then toggle each example's colored
square on and off to compare one pattern at a time [S88 @2026-12-12], [H46 @2026-12-12].
Use the nearest example to start the search and keep other pedigree-compatible
relationships in play [S89 @2026-12-12].

To inspect examples of a specific relationship, enter its abbreviation in **Search
groups** in the key. Use `1C1R` for first cousins once removed [S88 @2026-12-12],
[H46 @2026-12-12].

Compare the autosomal segment count, lengths in base pairs and count per chromosome.
Keep X segments out of these counts. Use the pattern to rank possibilities for
follow-up with the pedigree [S88, S89].

Use Ely's 2022 sample ranges as overlapping reference observations. Paternal
grandparent matches had 19–27 autosomal segments, mostly long, usually up to two per
chromosome. Maternal grandparents and paternal half siblings had 22–43, mostly long
or medium with some short segments. Maternal half siblings and aunts or uncles on
either side had 35–56, with many short and medium segments and multiple segments on
the same chromosome. Keep hypotheses open when a count falls outside its sample
range [S88].

To inspect recombination on one parental copy, show the two grandparent groups on
that side with the same initial letter in parentheses. Use a paternal pair for
male recombination and a maternal pair for female recombination. Show one such pair
from each side together to simulate a fully phased map. Match the letters within
each side and label the combined map as simulated [S88 @2026-12-12], [H46 @2026-12-12].

Show one paternal and one maternal half-sibling example together to simulate a
full-sibling match and inspect the regions shared on both copies. Use the same
approach with one second-cousin example from each side to simulate second cousins
through both parents. Choose the corresponding side-specific examples for any other
two-sided relationship the Library can illustrate [S88 @2026-12-12], [H46 @2026-12-12].

Ely's two-sided second-cousin simulation shows fully identical regions. Keep a
pedigree-supported two-sided cousin hypothesis open when such regions appear [S88].

For the documented grandparent-phased full-sibling example, look below the divider
at the bottom of the key. When both side-specific groups are present, display them
together and hover over segments to read the grandparent labels [S88 @2026-12-12],
[H46 @2026-12-12].

## Prompt pattern

“For focal tester A, perform only [operation]. Inputs are these labeled tables/tree and these documented relationships. Preserve originals. Return an operation register, the resulting intervals, matrix or tree, and the checkpoint result. Keep observed, inferred and estimated outputs distinct. Do not turn an overlap, coordinate union or coverage percentage into a new measured match.”

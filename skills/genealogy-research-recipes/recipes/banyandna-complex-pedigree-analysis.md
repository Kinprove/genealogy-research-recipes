---
id: "banyandna-complex-pedigree-analysis"
title: "Test a complex pedigree in BanyanDNA"
summary: "Test a pedigree with more than one relationship path using BanyanDNA validation and alternative placements with documented autosomal comparisons."
kind: "platform"
scope: {"platforms": ["banyandna"], "tasks": []}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "BANYANDNA-COMPLEX-PEDIGREE-ANALYSIS-01", "text": "Read the result as conditional on the paths represented in the project."}]
handoff: ["ai-for-dna-research", "cousin-relationship-paths", "dna-comparison-controls", "unknown-parentage-wato"]
checked: "2026-11-22"
checked_basis: "Opened 2026-11-22"
capabilities: {"browse": ["record catalogues and documentation"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "upload"], "contact": []}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 280}
---

# Test a complex pedigree in BanyanDNA

Use this recipe when documented pedigree collapse, double cousins or other multiple paths make a single-path shared DNA estimate an unsuitable test. Sketch the paths and plausible alternatives locally before opening a project.

## Set up the pedigree and comparisons

Before building a project you need to revisit, confirm how many people, projects and calculations the intended account can retain. The American Ancestors class slides list one saved project of up to 50 people and one saved calculation for Free [S20 @2026-12-12]. For Premium they list up to 50 saved projects, each with up to 500 people and 10 saved calculations [S20 @2026-12-12]. Use an account-free session only for work that needs no saved project or calculation, following the account guidance reported in Your DNA Guide [S18† @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before entering data, clear the [privacy gate](../SKILL.md#privacy-gate) and follow the [DNA consent and redaction rules](ai-for-dna-research.md#verification--privacy-discipline) for the living testers’ relationship paths, labels and pairwise shared cM sent to BanyanDNA. Check the project’s visibility and use the minimum agreed data.

**Privacy gate:** <!-- privacy-gate: upload --> Before selecting a file for import, clear the [privacy gate](../SKILL.md#privacy-gate) for the living relatives’ names, dates, places, relationship links and any notes in the GEDCOM sent to BanyanDNA. Prepare a local copy with only the agreed people and fields.

To start a project from an existing tree, check for GEDCOM import in the Premium account, as recommended in the setup advice reported in Your DNA Guide [S18† @2026-12-12] and documented in Larkin’s handout [S3 @2026-12-12]. If the import is missing, check whether the account requires enabling the opt-in GEDCOM beta [S19 @2026-12-12]. Upload the minimized GEDCOM to the project. Verify that the imported branches contain the relationship paths needed for the calculation before entering shared cM.

When a tester has collateral matches through both members of an ancestral couple, sketch both branches in the same local pedigree. Trace the documented paths through each partner’s siblings and cousins [S7].

If you have access to AncestryDNA Enhanced Shared Matches, use it to collect the cM reported between two matches for the local comparison list [S7 @2026-12-11] [S8 @2026-12-11]. Leave pairs the view does not report unmeasured.

Use the shared-match views available to your authorized kit to fill the local comparison list even when neither match’s full list is accessible [S23 @2026-12-12]. In MyHeritage’s **Shared DNA Matches**, read the amount on the reviewed match’s side [S24 @2026-12-12]. In 23andMe’s **DNA Relatives Clustering**, hover over the off-diagonal cell for the two matches [S25 @2026-12-12]. In the FamilyTreeDNA **Family Finder Matrix**, select the two matches and read their intersection in the shared cM view [S26 @2026-12-12]. Record the amount for the two matches and leave the pair unmeasured if the view gives no usable cM total.

Enter the permitted pedigree and pairwise cM in BanyanDNA. Represent each known relationship in the project. Enter each measured pair under the two people compared, including pairs involving additional testers when permitted. Keep a local record of the provider and reporting basis for each value. According to the developer interview, comparisons from several testing sites can be entered into the same project [S1† @2026-11-22]. Check their reporting basis with [DNA comparison controls](dna-comparison-controls.md) before combining them [S3 @2026-11-22].

In the local comparison list, include permitted pairs from different descendant branches even when neither tester is focal, according to the supplied Claire Bradley excerpt [S5†]. Add available pairs with a documented close relationship, such as siblings, as checks of those represented paths.

When two documented branches share DNA and the link is unknown, prepare one local comparison list with permitted pairs within each branch and pairs that cross between them, following the advice reported in the supplied discussion excerpt [S6†]. Draw each plausible connection as a separate hypothesis for the validation below.

When pedigree lines overlap, use distinct line colors for the two ancestral branches, descendants of the couple, collateral matches with paths through both branches and proposed parentage links. Follow the links in the diagram to check which paths connect each match [S16 @2026-12-11] [S17 @2026-12-11].

## Validate a proposed pedigree

In the Calculations panel, run validation against the proposed pedigree. Compare each pair’s observed cM with the simulated average and spread. Read flags as a cue to inspect the comparison and its documented paths. Recheck the entered value, the two profiles and the relationships represented, especially where more than one pair challenges the same placement [S2 @2026-11-22] [S3 @2026-11-22].

Start routine Validation runs with 1,000 trials. Each trial simulates DNA inheritance through the drawn pedigree. When you need greater simulation precision, increase the count up to 10,000 if the trial selector allows it [S7 @2026-12-11] [S3 @2026-12-11] [S9 @2026-12-11].

In each Validation row, check the listed relationships against the documented paths for that pair. If an expected path is missing from the list, inspect the links in the drawn pedigree before using that row’s cM fit [S7 @2026-12-11] [S10 @2026-12-11].

Read **Common cM Range** as the simulated average plus or minus one standard deviation (SD). **Num. SDs** gives the size of the difference from the expected average in SD units. Compare the observed cM with **Avg. cM** to see whether the pair shares more or less than expected [S7 @2026-12-11] [S3 @2026-12-11].

Start the review with pairs whose close relationships are documented. Then check their comparisons with the other testers branch by branch [S7].

Group the Validation rows by tester. If a row is just outside its common range, check the other rows for both testers. Give an isolated small deviation low priority when their other comparisons fit [S7] [S3]. Investigate rows more than two SDs from the expected average for input or pedigree errors. If most rows for one tester fall outside the common range, retrace that branch for a skipped generation or descent through another spouse [S7].

According to the supplied April 2025 presentation excerpt, a purple cube with a DNA helix marked entered match information in the presenter’s working view [S4† @2026-11-30]. If your project shows that marker, inspect the displayed information and check the flagged pair and value against your local comparison record.

In Larkin’s July 2024 walkthrough, selecting a tester displayed their entered cM amounts in purple flags at the upper left of the other testers’ nodes [S7 @2026-12-11]. If those values appear when you select a tester in your project, read each as the comparison between that tester and the person on the flagged node.

Read the result as conditional on the paths represented in the project. Where endogamy likely created paths beyond the oldest documented ancestors, leave those paths unresolved. Record whether the model accounts for the extra sharing before using the result to choose a placement [S2].

When expected sharing exceeds the usual range for the closest documented relationship alone, check whether additional modeled paths account for it. In the Habsburg simulation, additional paths brought the expected sharing of Charles II’s parents, an uncle–niece pair, to full-sibling levels [S13] [S15].

For a partial pedigree, report the number of distinct documented paths in the results as a minimum [S13].

## Estimate sharing for untested ancestral pairs

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before sending the ancestral pedigree to BanyanDNA, clear the [privacy gate](../SKILL.md#privacy-gate) and follow the [DNA consent and redaction rules](ai-for-dna-research.md#verification--privacy-discipline) for any living relatives’ labels and relationship paths included in the pedigree. Send only the agreed fields.

Build the permitted ancestral pedigree in BanyanDNA. For each untested couple you want to compare, enter a temporary **1 cM** match to request a comparison. Run **Validation** and check that each requested pair appears in the results [S13 @2026-12-11] [S14 @2026-12-11].

Record **Avg. cM** as the simulated average for the modeled pedigree. Disregard the placeholder and any deviation or fit flags calculated from it. Remove the temporary entries before using the project to assess measured matches [S3 @2026-12-11] [S13 @2026-12-11] [S14 @2026-12-11].

## Compare plausible placements

Before running the comparison, make a local table of each measured tester pair’s relationship paths under each placement [S21]. In the match-by-match review, start with pairs whose paths change, even if their closest relationship stays the same [S21] [S3]. Record which placements each pair’s observed cM helps distinguish and which it leaves unresolved [S21] [S3]. Keep pairs with unchanged paths for pedigree validation and for scoring that accounts for correlations among comparisons [S3] [S22].

Create separate hypotheses for the proposed positions of the person whose placement is uncertain, and run the hypothesis calculation. Compare the relative scores only across the placements tested in that run. Investigate the higher-scoring placements using records or independent comparisons that could distinguish them. Keep the tested alternatives and the unresolved relationships with the run notes [S3 @2026-11-22].

Expand each hypothesis in the calculation results. For each match, compare **Shared cM** with **Avg. cM** and **Common cM Range** for the paths modeled under that placement [S16 @2026-12-11] [S3 @2026-12-11] [S12 @2026-12-11]. Read a smaller **Num. SDs** as a closer fit to the modeled expectation for that match [S16 @2026-12-11] [S3 @2026-12-11].

When a cousin shares unexpectedly little, consider a low-sharing full cousin and a half cousin if both paths are plausible [S3]. List the paths through full siblings and half siblings in the local table. Review the low-sharing pair alongside the cousin’s cM with a documented relative whose path to that cousin changes between the two models [S3] [S23]. A close fit to the full-cousin model keeps it in play. If the measured pairs fit both models, leave the link unresolved and repeat the comparison when the project contains more permitted pairs that could distinguish the paths [S23] [S27].

When a GEDmatch **Are Your Parents Related?** (AYPR) total suggests a relationship between the parents, keep plausible closer relationships in play if an undercount of runs of homozygosity (ROH) could change which candidates fit [S11]. Compare the candidate pedigrees using pairwise cM from other permitted matches already in the BanyanDNA project [S11] [S3] [S12]. If the AYPR total alone would determine whom to name or exclude as a biological parent, keep the parentage unresolved [S11].

When the represented paths fit the comparisons but the founders’ exact relationships remain unresolved, preserve the alternatives that still fit. According to the supplied Claire Bradley excerpt, the presenter’s example left both three brothers and two brothers with a first cousin possible [S5†]. Record the evidence that could distinguish those pedigrees.

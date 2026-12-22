---
id: "interpreting-ancestry-composition-estimates"
title: "Interpret an ancestry-composition (ethnicity) estimate"
summary: "Decide what an ethnicity or ancestry-composition estimate, including GEDmatch admixture output, can show about origins and parentage, and what needs matches or records."
kind: "judgment"
scope: {"platforms": ["MyHeritage DNA", "23andMe", "AncestryDNA", "FamilyTreeDNA", "GEDmatch"], "tasks": ["small or trace ethnicity percentages", "expected German ancestry missing from an estimate", "parent, child or sibling estimates that differ", "unexpected Ashkenazi Jewish share", "choosing and reading admixture calculators"]}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "INTERPRETING-ANCESTRY-COMPOSITION-ESTIMATES-01", "text": "An ethnicity estimate is a lead about where DNA resembles reference populations, not proof of any ancestor, origin or relationship."}, {"id": "INTERPRETING-ANCESTRY-COMPOSITION-ESTIMATES-02", "text": "A share of a few percent is a question, not a finding."}, {"id": "INTERPRETING-ANCESTRY-COMPOSITION-ESTIMATES-03", "text": "Do not reject a documented German line because the German-labelled category is low or missing."}, {"id": "INTERPRETING-ANCESTRY-COMPOSITION-ESTIMATES-04", "text": "Never use the size of a percentage difference between relatives as evidence for or against a relationship."}, {"id": "INTERPRETING-ANCESTRY-COMPOSITION-ESTIMATES-05", "text": "Never average calculators, or a calculator and a company estimate, and never choose the calculator whose result fits the expectation."}, {"id": "INTERPRETING-ANCESTRY-COMPOSITION-ESTIMATES-06", "text": "Record it as a parentage lead, not a conclusion, and keep it private."}]
handoff: ["ai-for-dna-research", "dna-match-outreach-staging", "evidence-proof-judgment"]
checked: "2026-11-16"
checked_basis: "read 2026-11-16"
capabilities: {"browse": ["ethnicity-estimate help pages and published method papers", "the tester's own estimate and match list"], "local_script": [], "extensions": [], "data_transfer": ["upload", "third-party-tool"], "contact": ["contact"]}
router: {"section": "DNA", "group": "Ethnicity, admixture and match outreach", "order": 302}
---

# Interpret an ancestry-composition (ethnicity) estimate

Use this recipe when a user brings an ethnicity or ancestry-composition estimate from a testing company, or admixture output from GEDmatch, and asks what it shows: whether a listed origin is real, why an expected origin is missing, why a parent's or sibling's estimate differs, or whether a result raises a parentage question. An ethnicity estimate is a lead about where DNA resembles reference populations, not proof of any ancestor, origin or relationship. Read it at the level it supports, and take every conclusion about a person, a line or a relationship to records and to shared DNA with matches.

Overlapping steps belong to sibling recipes. For match analysis, shared-cM comparisons and the consent and redaction rules for DNA, use [AI for DNA research](ai-for-dna-research.md). For any message to a match, a parent or a relative about DNA, use [DNA match outreach staging](dna-match-outreach-staging.md). For identity and kinship rulings, use [evidence/proof judgment](evidence-proof-judgment.md).

## Contents

- What goes wrong
- 1\. Record the estimate and read it at the level it supports
- 2\. Treat a small share as unconfirmed
- 3\. Expect German ancestry under neighbouring labels
- 4\. Do not test relationships with percentage differences
- 5\. Treat GEDmatch admixture as another model, not a check
- 6\. Follow up a large share the known parents cannot explain
- Return packet

## What goes wrong

- Accepting a share of a few percent as an established origin. MyHeritage's own help centre says small findings may be noise. [S3]
- Rejecting a documented German line because the German-labelled category is low or missing. German ancestry is often reported under neighbouring regions. [S7], [S8]
- Reading a difference between a parent's and a child's estimates, or between two siblings', as a sign about the relationship. [S3]
- Treating GEDmatch admixture output as a second opinion that confirms or overturns the testing company's estimate. GEDmatch itself says its results could vary from the company's. [S6]
- Dismissing a share of about half in a precisely detected population that the known parents cannot explain, or announcing a parentage conclusion from it. [S5], [S10]

## 1. Record the estimate and read it at the level it supports

Record each estimate as the site shows it: the platform (or the admixture project and calculator), the estimate's date or version, every region with its percentage, and any range or confidence setting displayed. Then read it at the level the method supports.

- **Continent first.** 23andMe's published method assigns each short stretch of DNA to the most specific population it can call with confidence. When it cannot tell, for example, Scandinavia from the British Isles, it falls back to a broader region, and a stretch it cannot place at all stays unassigned. Its cross-validation found precision above 97% and recall above 92% for continents at the lower threshold, with wider variation among finer populations. [S5]
- **Regions are not countries.** MyHeritage describes the boundaries between ethnicity groups as blurry and not confined by modern political borders, so a result may point to a neighbouring group with shared ancestry. [S3] Russell, comparing five companies, finds the numbers strong at the continental level and still problematic at the regional or country level. [S7]
- **Precision differs by population.** At the lower threshold, 23andMe's Ashkenazi Jewish population reached 99.3% precision and 98.6% recall; its Central & West Europe population reached 79.7% and 81.3%. These figures were measured on reference individuals of unmixed ancestry. [S5]

Before using a region label to place ancestry in an earlier period, check whether migration or population replacement changed who lived there. If continuity is uncertain, report resemblance to the present-day reference samples and leave the earlier location open. [S135] According to the submitted excerpt, Russell cautions that projecting estimates backward depends on how well living reference samples represent past populations. [S134†]

When southern Italian and eastern Mediterranean island labels appear together, allow for shared population history from Sicily through the Aegean islands to Cyprus. Require branch-specific evidence before assigning the labels to separate ancestors. [S101] [S103]

When reading a painted ancestry segment, allow for admixture hundreds of years earlier. Leave the date of the event open if the segment is your only evidence. [S59], [S60]

If a percentage estimate omits an expected place, check whether the testing company's reference panel covers the population you are investigating. A gap in reference coverage can explain the omission, according to Ancestry's documentation [S14] and the submitted extract from the Family Tree Magazine episode [S13†]. Keep the ancestry question open and test the line with records or matches.

For **myOrigins 3.0**, check FamilyTreeDNA's **Population Clusters** list for a distinct cluster covering the population under investigation. [S95 @2026-12-12] If the list has no such cluster, check related clusters for a possible substitute label. Read that label as a fit within the available reference set and leave the ancestral population unresolved. [S190 @2026-12-12] [S191 @2026-12-12]

When AncestryDNA omits a region associated with specific documented ancestors, look among existing DNA matches for other descendants of those ancestors, including matches whose estimates omit the region. Verify the descent paths and assess whether those paths explain the shared DNA. Even if the matches support the line, leave any genetic contribution from that region unresolved. [S148] [S149]

When checking for Acadian or Anabaptist endogamy, keep the possibility open if the percentage estimate or chromosome painting lacks a distinctive population label. Check the pedigree and use the [endogamous-match guidance](ai-for-dna-research.md#endogamous-matches-separate-prioritization-from-ancestral-attribution) to assess sharing through multiple lines. [S73], [S75], [S76]

When 23andMe **Ancestry Composition** paints a distinct label for the endogamous community on a proposed line, use Dyer's suggested check on an existing shared segment or one already mapped in DNA Painter. [S124 @2026-12-11] Compare the same chromosome and interval in the tester's painting after checking that the coordinates use the same genome build and units. See whether the label persists at a stricter confidence setting. [S100 @2026-12-11] Use a compatible label to prioritize a line only when it covers the shared copy and distinguishes the line from competing paths. Keep the proposed line open if the copy is uncertain or the label is missing or different. Test the line with shared DNA and records.

Dyer also suggests comparing the shared interval with FamilyTreeDNA **myOrigins Chromosome Painter**. [S124 @2026-12-11] Use it only if the painted **Super Population** or **Continent** is specific enough to distinguish the candidate lines. **Population Clusters** appear in the sidebar without their own paint. Establish the shared copy independently of the track order. [S99 @2026-12-11]

When comparing existing estimates from different providers, check the reported populations and reference panels for each estimate version before treating labels as equivalent. Look for a broader or differently named category when one label is missing. Keep each provider's percentage separate and confirm a recurring lead with records or DNA matches. [S42], [S58]

If the same tester's estimates differ across providers, record each kit's assay or chip version where known. Check the documented assignment methods and consider differences in the autosomal markers used by each estimate alongside differences in reference coverage. Leave the cause of the discrepancy open from the percentages alone. [S190] [S133]

When comparing existing AncestryDNA and 23andMe paintings for the same tester, use the same set of autosomes. For each painting, count the chromosome copies labelled as a single region end to end. Record both estimate versions and the 23andMe confidence setting. Use reference-region counts to describe the panels, the paintings to compare displayed segments and published validation to weigh accuracy. [S144 @2026-12-12] [S84 @2026-12-12] [S74 @2026-12-12]

When a region appears in only one provider's estimate, check each version's segment assignment method and reporting minimum. Allow for a broader label or an unassigned stretch when a call falls below the assignment confidence threshold. Keep the region's presence open when the estimated share could fall below the reporting minimum. [S127] [S5] [S84]

To compare the reported African share across existing estimates for the same tester, check which populations each total covers, including whether it includes North Africa. Use the reported total or sum the nonoverlapping categories that fall within the same scope. When the totals cover comparable populations, give the lowest and highest point estimates as the spread across those reports. Keep each provider's percentage and any uncertainty range it reports in the estimate table. [S125] [S126] [S5]

According to the submitted interview excerpt [S44†], Southard suggests comparing estimates across providers and checking which Jewish populations each reports. If a detailed Jewish label appears in only one estimate, compare the providers' category descriptions before reading the missing label as a difference in the underlying ancestry. [S22], [S37]

For a tester with Ashkenazi Jewish ancestry, keep a Living DNA **South Italy** result unconfirmed until records or matches support an Italian branch. Living DNA reports **South Italy** and omits Jewish ancestry percentages. [S110 @2026-12-11] [S111 @2026-12-11] Consider the genetic similarity observed between Ashkenazi Jewish samples and samples from parts of southern Italy. [S112 @2026-12-11] According to the submitted Q&A excerpt, Rappaport cited her southern Italian result when discussing the limits of Living DNA's panel. [S109† @2026-12-11]

For a line from England, Scotland, Wales or Ireland, use the subregions in the tester's existing Living DNA results to shortlist places for record searches. [S188 @2026-12-12] Open **Recent Ancestry**, select **Load Your Ancestry Results**, then select the subregion on the map. [S189 @2026-12-12] Keep both places in scope when a single label covers both, as with **Northern Ireland and Southwest Scotland**. [S111 @2026-12-12]

When a published table gives admixture percentages for Hispanic or Latino populations, use them as context for the groups sampled. Use the tester's own estimate and pedigree to assess their result. Variation within and between the sampled groups makes a group average unsuitable as an expected percentage for a tester. [S113] [S114]

Use the places highlighted in a DNA community or location report to choose localities for a historical record search, as the Family Tree Magazine search-result extract recommends [S11†]. Read the community timeline as group history [S12]. Establish when each ancestor lived there and for how long from records.

When comparing AncestryDNA and 23andMe locality reports, record which report supplied each place. [S170 @2026-12-12] AncestryDNA finds **Journeys** in networks of DNA matches and uses linked trees to describe those groups' origins and migrations. [S12 @2026-12-12] 23andMe assigns **Country Matches** and **Genetic Groups** from shared segments with reference individuals and uses self-reported origins or affiliations to describe the reference populations. [S171 @2026-12-12] Keep a locality in scope for record searches if only one report names it.

For places ancestors may have lived in the last few hundred years, start with 23andMe's **Country Matches** and **Genetic Groups**. Use its ancestry percentages for deeper population origins. Establish when a particular ancestor lived in a place from records. [S173 @2026-12-12] [S174 @2026-12-12]

Read a 23andMe **Country Match** or **Genetic Group** strength label as confidence in the assignment. It reflects how many reference individuals match and the total DNA shared with them, calibrated to the size of the reference group. Record the strength separately from the ancestry percentages. [S173 @2026-12-12] [S171 @2026-12-12]

### Read AncestryDNA Regions and Journeys

When reading AncestryDNA notes predating the 2024 update, match **Ethnicity Estimate** to **Ancestral Regions** and **Communities** to **Ancestral Journeys**. [S52] According to the submitted interview excerpt [S44†], Southard explains these names in the context of the 2024 update.

Open **DNA → Origins → Regions**, select the reported region and compare its map and percentage range with the place under investigation. Use the area shown when the name suggests a modern border. Use a macro-region to organize the nested estimates, and record the nested regions and their ranges. A macro-region has no separate reference panel or estimate. [S36 @2026-11-22] [S37 @2026-11-22] According to the submitted interview excerpt [S43† @2026-11-22], Southard suggests opening the map when the name could mislead.

Read the shaded edges of the 2026 region maps as smoothed approximations. Keep a documented locality just outside the shading in scope when checking the regional lead. [S97 @2026-12-11] [S84 @2026-12-11]

Before favoring a branch from an AncestryDNA region label, compare the region map with the documented birthplaces on each candidate branch. If the area fits more than one branch, keep each in play. When both grandparents have roots in the same or neighbouring populations, leave open which grandparent contributed each label. Keep a documented recent line in the comparison even if it has no distinct label. [S84] [S120]

In a 2022 AncestryDNA estimate, keep **Sweden & Denmark** as one share. If the paper trail stops at a birthplace in either country, keep both origins open and look for the ancestor's parents in records. [S89] [S90]

Use Ancestral Regions as leads to deeper population origins. Ancestry describes the typical horizon as 500–1,000 years. Leave the date that any particular ancestor lived in the region to records. [S83] [S85]

When evaluating an AncestryDNA reference panel, check who is represented in the kit's estimate version before using its sample count to judge coverage. [S83] [S84]

When deciding whether an AncestryDNA estimate can distinguish two neighbouring regions, compare the sample counts for the two regions where published. Use validation from the same estimate version to see whether samples from one region were assigned to the other. If only panel-wide results are available, leave the reliability of that distinction open. [S150] [S90]

In Figure 4.1 of AncestryDNA's 2022 white paper, start at the row for the reference population. Ancestry treats each sample in the row as having one origin for validation, including synthetic samples assembled for some regions. The diagonal cell shows the average share assigned to the source region. Read the other cells for the shares assigned elsewhere. [S90] Mathis uses those off-diagonal cells to compare how much the 2022 model confused regions such as **Germanic Europe** and **Ireland** with other populations. [S175] Use the named columns to identify which alternative labels to check in a 2022 estimate. [S90]

For a 2022 AncestryDNA estimate, consider overlap between **Hawaii** and **New Zealand Maori** if a label differs from the documented Polynesian origins. Keep any additional island origin unconfirmed until records or existing DNA matches support the branch. [S150] [S151]

For a Malta result, the 2024 white paper's count of 1,673 samples applies to the 2024 panel. The 2025 edition lists Malta without a sample count. Use the count only for the version it documents. [S79] [S81] [S82]

When a family story points to Sephardic ancestry, check both **Sephardic Jews in Northern Africa** and **Sephardic Jews in the Eastern Mediterranean** in the saved 2025 AncestryDNA estimate. [S193] [S82] If neither label appears, keep the proposed line open and test it with records and existing DNA matches. Ancestry's published validation figures for these two regions come from single-origin samples. [S82]

Read the two painted copies at the same chromosome interval independently. Each can receive a different region label. [S82] [S83] [S84] For the 2026 estimate, the finer call is made within the model's first-pass continental grouping. If the fine label falls on an unexpected continent, consider a wrong first-pass assignment before pursuing that locality. [S37] [S84]

If AncestryDNA paints several chromosome copies from one parent as single regions, check the documented origins of that parent's two parents. Flag the uniform calls if those origins make a mix plausible. Also flag a whole-copy call for a region absent from the documented tree if the only plausible contribution appears distant. Older ancestry tracts tend to be shorter. [S144] [S146] Consider smoothing between similar regional assignments before attributing the entire copy to one region. [S37]

When reading the 2026 reference comparisons, weigh patterns across markers. The classifier gives longer matching stretches more weight and can bridge occasional marker disagreements to allow for genotyping errors. Longer reference matches are consistent with more recent shared ancestry. Leave the identity and generation of any shared ancestor open. [S83] [S84]

Read each underlying 2026 share as the region's assigned genetic length divided by the total genetic length analyzed across both parental copies. The displayed percentages include redistribution of shares below the reporting minimum. In **Chromosome Painter**, those filtered stretches appear as **Unassigned**. Leave their regions unresolved when the painting and the percentages differ. [S37 @2026-12-11] [S83 @2026-12-11] [S84 @2026-12-11]

Limit the AncestryDNA **Chromosome Painter** comparison to the 22 displayed autosome pairs. Leave the sex chromosomes outside the comparison. Read **Not tested** as a stretch Ancestry skipped in its region analysis because it was difficult to read. Leave those stretches unattributed. [S17 @2026-12-12] [S167 @2026-12-12]

Read the 2026 range before weighing the point estimate. Give a wide range less weight when choosing among neighbouring populations. A range that includes zero leaves the region's presence open. [S37] [S83] [S84]

When a tester with Latin American or Caribbean roots gets a new or larger **Canary Islands** share in the 2026 AncestryDNA estimate, consider both Isleño ancestry and possible overassignment. Ancestry explains that a mix of Spanish and African ancestry can resemble the island reference population [S37]. According to the submitted livestream excerpt, the presenter questions the precision of the regional assignment [S129†]. Use validation for the specific region and estimate version to judge precision and recall [S84]. Require records or existing DNA matches before assigning the island lead to a family line.

For a recent migration, open **DNA → Origins → Journeys** and select the journey that includes a place where the ancestor is documented. In the map and timeline, work back from that place to earlier stops and use the places and periods to choose record searches. Treat the routes as group history. A finely named percentage region still belongs in **Regions**, even if its name sounds as specific as a Journey. [S12 @2026-11-22] [S37 @2026-11-22] According to the submitted interview excerpt [S44† @2026-11-22], Southard suggests using a later known place to look for earlier ones.

When several existing AncestryDNA Journey maps could fit a documented branch, compare the branch's documented towns with each mapped area, including overlaps at the edges. If several maps cover the same town, record it once as a locality lead for record searches. Leave the number of contributing family lines unresolved. [S194]

### Read MyHeritage Ethnicity Estimates and Genetic Groups

Before recording an ethnicity as absent, open **View full estimate** from **DNA → Overview** if the link is shown, or choose **Ethnicity Estimate** from the **DNA** menu. Check the percentage list there. The Overview can omit entries. [S106 @2026-12-11] [S107 @2026-12-11]

To follow up a label from the reveal, select the population in the full **Ethnicity Estimate** percentage list. Read its description and use the zoomed map to check which area MyHeritage associates with the label before choosing localities to investigate. [S128 @2026-12-11] [S25 @2026-12-11] [S108 @2026-12-11]

Read the **Ethnicity Estimate** percentages as population estimates. Use **Genetic Groups** as geographic leads to regions or cities. Record a Genetic Group by name without assigning it the percentage of the ethnicity under which it appears. [S21 @2026-11-20] [S22 @2026-11-20]

When choosing a test to investigate a specific Jewish community, consider MyHeritage if its population list for the estimate version distinguishes the community. [S147 @2026-12-12] In v2.5, check the named Ashkenazi and North African Jewish models and the **Iraqi Jewish**, **Persian Jewish and Kurdish Jewish** and **Yemenite Jewish** labels where relevant. The list includes **Ethiopian and Eritrean** without a distinct Ethiopian Jewish percentage model. [S141 @2026-12-12] In an existing kit, check for a relevant **Genetic Group** as a community lead and keep the question open if none appears. [S21 @2026-12-12]

Read a v2.5 ethnicity percentage as a genome-wide estimate. MyHeritage compares segments with reference populations and evaluates the segments together to estimate the proportions. Leave the locations of the contributing segments unresolved from the percentage alone. [S51] [S23]

Keep the v2.5 **Spanish, Catalan and Basque** percentage as one estimate and leave the share from each named population unresolved. MyHeritage attributes limits on the detail of its categories to genetic similarity and the quality and quantity of training samples. [S140 @2026-11-29] [S141 @2026-11-29]

When the Ethnicity Estimate raises a question about personal identity, record its labels as estimates of similarity to reference populations. Use the person's own description for their identity. [S101] [S102]

Read each Genetic Group as a membership assignment based on sufficient associated DNA segments. A group can include people of several ethnicities. When the tester has several groups, allow for DNA inherited from several founder populations and leave the transmitting lines open. [S21] [S86]

Record the confidence of each Genetic Group you use. MyHeritage bases it on the quality and quantity of associated segments. Leave the generation of descent open. If the report shows no groups, check **Low** on the confidence slider when available. If none appear, keep the geographic question open. The tester's ancestral population may be poorly represented or the signal may fall below the assignment threshold. [S86 @2026-12-11] [S87 @2026-12-11]

When comparing Genetic Groups across two existing kits, set both confidence sliders to the same level. Lower both sliders to look for additional groups. If you cannot compare the kits at the same confidence threshold, leave any difference in the displayed groups unresolved. [S130 @2026-12-12] [S87 @2026-12-12]

Read the heading above a Genetic Group as MyHeritage's choice based on the group's common ethnicities and the tester's estimate. Check **Additional Genetic Groups** at the bottom for assignments without a specific ethnicity heading. If all assignments appear together under **Genetic Groups**, read that list the same way. Use the group and its geographic details directly when deciding where to search. [S86 @2026-12-11] [S87 @2026-12-11]

Open the tester's Genetic Group from **DNA → Ethnicity Estimate**. Compare periods on the **Timeline Widget** to follow the group's migration. For the period under research, expand **Top Places** to shortlist localities for record searches. Use the period and places as group leads and establish the ancestor's residence from records. [S19 @2026-11-20] [S20 @2026-11-20] [S21 @2026-11-20]

If a MyHeritage Genetic Group points to a region of Norway, use the ancestor's documented locality and dates to look for accounts of local traditions. Require dated family evidence before attributing a custom to the ancestor. [S195]

For a kit already linked to a tree, open **DNA → Ethnicity Estimate** and select **Family tree events** on the map. Use the ancestral birth pins to compare the tree's localities with the estimate. Treat the pins as assertions from the tree and check the underlying records. [S23 @2026-11-20] [S24 @2026-11-20] [S25 @2026-11-20]

Include the ancestral death pins in that comparison where the tree has death locations. Use those places as leads for follow-up in records. [S106 @2026-12-11] [S108 @2026-12-11]

Compare the documented birth and death locations with a Genetic Group's **Top Places** for the periods of those events. Use agreement in place and period to prioritize a branch for record searches. Leave the line that connects the tester to the group open until shared DNA and records support it. [S108 @2026-12-12] [S152 @2026-12-12]

If the same tester already has a MyHeritage **Ethnicity Estimate** from a direct test and one from a past transfer, compare the two at the same estimate version where available. [S131 @2026-12-12] [S132 @2026-12-12] Record the original testing company for each kit. Check any region found on just one kit against documented ancestral places and leave it unconfirmed until records or matches support it. [S130 @2026-12-12] Different chip arrays can cover different markers and produce different estimates under the same model. [S133 @2026-12-12]

If a MyHeritage v0.95 assignment is unexpected, check which versions are available for that kit. Compare its v0.95 and v2.5 estimates using available or saved results, and check both against its Genetic Groups and documented genealogy. If the assignment disappears and the revised estimate fits the groups and records, treat model error as a possible explanation. [S22], [S26]

In MyHeritage's published comparison for one kit, an 8% Greek and South Italian assignment in v0.95 disappeared in v2.5. [S22]

### Assess a possible converso line

Read a MyHeritage founder-population estimate as a clue to where ancestors lived in more recent centuries. Leave proposed 14th- or 15th-century converso descent open until records connect the tester's line to a documented convert. [S136] [S135] [S137]

Dardashti suggests checking whether MyHeritage's Iberian and Mediterranean region labels overlap documented Sephardic migration routes. Use a label such as **Portuguese** or **Turkish** to shortlist places only where the route also fits evidence from the branch under study. Leave the family's route open until records place the family along it. [S136 @2026-11-29] [S137 @2026-11-29] [S141 @2026-11-29]

When a result shows an Ashkenazi, North African Jewish or Middle Eastern Jewish label, allow for shared ancestry between some of those populations and Sephardic populations. Keep the labelled population in play when checking possible sources of the signal. Use documented origins on the candidate branches to test a proposed Sephardic line. [S136] [S138] [S139]

### Read MyHeritage Ancient Origins

When the tester already has both reports, use the **Ethnicity Estimate** for modern population estimates going back a few hundred years. Use **Ancient Origins** for comparisons with ancient DNA samples and populations from the Neolithic through the late Middle Ages. Record which report and time frame each result came from. [S27 @2026-11-20] [S28 @2026-11-20]

In an existing **Ancient Origins Breakdown** or **Hunter-Gatherer and Farmer Breakdown**, select a population to open its details. Check the reference samples listed there and read the linked studies for the archaeological context of the population label. [S28 @2026-12-11] [S68 @2026-12-11]

In an existing **Ancient Origins Breakdown**, read the **Genetic Fit** score above the percentages as a measure of how closely the tester's DNA fits the full population model for the selected era. A lower score means a closer fit. [S169 @2026-12-12] [S28 @2026-12-12]

Read **Closest Populations** as the 50 highest-ranked single populations. In **Genetic Similarities**, compare the leading combination with other high-ranking entries among the 50 models in the selected **dual origin** or **triple origin** view. A lower **Genetic Fit** score means a closer fit in that comparison. Keep competing combinations open when different reference populations give a similar fit. [S27 @2026-11-20] [S28 @2026-11-20]

On a **Genetic Distance Map**, find the black **You** label and inspect nearby ancient population or sample points. Compare the points with one another for clusters and outliers. Read proximity on this plot as genetic similarity and require separate evidence of descent from any named population or individual. [S27 @2026-11-20] [S28 @2026-11-20]

When the tester plots near a single reference population, check whether combinations of other reference populations could occupy the same part of the plot. Keep multiple explanations for that proximity open. [S46] In one published Ancient Origins comparison, the tester reported that a combination of Ashkenazi Jewish and British Isles references fell near the North Italian points. [S45]

If the tester already has an **Ancient Origins** report, open **Notable Individuals** and read each genetic-fit result as proximity to that person's sample. Leave descent and family relationship claims open pending separate evidence. [S40 @2026-11-22] [S41 @2026-11-22]

### Read FamilyTreeDNA ancientOrigins

In an existing **ancientOrigins** report, read **Metal Age Invader**, **Farmer** and **Hunter-Gatherer** as estimated shares of autosomal DNA associated with three ancient migration groups in Europe. Keep those shares separate from **myOrigins**. If ancientOrigins reports 0% **non-European**, keep more recent origins outside Europe open. Use the ancient estimates for population context and leave individual descent unresolved. [S122 @2026-12-11] [S123 @2026-12-11]

### Read the 23andMe Neanderthal Ancestry Report

Record the variant count and the customer percentile as separate fields. Read the count as copies of Neanderthal-associated variants across the markers assayed. Check the chip version before comparing counts because the set of markers can differ. The percentile gives the share of 23andMe customers with fewer counted copies. Keep it separate from any reported percentage of the tester's genome. [S115 @2026-12-11] [S116 @2026-12-11] [S117 @2026-12-11]

If a result gives a share of the genome, use roughly 2% as population context for testers with predominantly European or Asian ancestry. Record the tester's share as stated in the result. [S115] [S118]

When **Neanderthal Traits** lists a trait, read it as an association with a specific variant and leave whether the tester has the trait unresolved. A total variant count cannot identify a specific trait. [S115 @2026-12-11] [S117 @2026-12-11] [S119 @2026-12-11]

### Follow up African and Native American origin leads

When a West African ethnicity estimate names a people, check the group's documented range for the period under study. Keep candidate localities in more than one present-day country where that range crosses borders. [S66 @2026-12-11] [S67 @2026-12-11] If AncestryDNA shows **Hausa & Fulani Peoples**, leave the specific group unresolved. [S63 @2026-12-11] If other evidence points to Fulani ancestry, keep relevant parts of the Sahel in scope, such as southern Niger and northern Nigeria. [S67 @2026-12-11]

When an estimate shows several neighbouring Central African population labels, keep two explanations open. They may reflect ancestry from several related populations or from one region represented by overlapping reference populations. Keep the labels as reported and leave the number of ancestral lines unresolved. [S61], [S62], [S3]

Compare the published distribution or migration map for an mtDNA lineage with the tester's autosomal region map. Check for overlap by continent and then by subregion. For L3e, use studies of the expansion of Bantu-speaking peoples to interpret the overlap. Record it as geographic consistency, keep any proposed shared source population in West Africa tentative, and leave individual autosomal regions and percentages unassigned to the haplogroup. [S69], [S71], [S72]

When AncestryDNA shows **DRC—Luba Peoples**, read it as an ancestral region. The ethnic groups listed on its detail page are groups represented in the reference panel for that region. [S63 @2026-12-11]

Use a Luba-labelled region as a lead to the southern part of present-day Democratic Republic of the Congo. [S61], [S64] When investigating a possible voyage to the Americas, use the Luba kingdom's historical links to Atlantic ports to identify routes worth checking in [SlaveVoyages](slavevoyages-person-and-voyage-linkage.md). Require person-level evidence linking the ancestor to a proposed ethnic group or voyage. [S65], [S30]

For an enslaved ancestor's African origin, use existing DNA matches with documented ancestral ties to African or diaspora communities to shortlist possible regions. Check the proposed line in plantation records, wills or bills of sale. Treat a match's present-day location as insufficient to assign an ancestral birthplace or voyage. [S29], [S30] To trace the line across 1870, use [US freedpeople record recovery](us-freedpeople-record-recovery.md).

When several descendants' estimates show an African share, leave its source open among their ancestors. To investigate African origins on a named ancestor's direct paternal line, compare existing Y-DNA from descendants with documented father-to-son paths through different sons where available. Use [Y-DNA and mtDNA interpretation](ydna-mtdna-interpretation.md) to weigh the shared Y branch at the resolution the results support. Keep the ancestor's birthplace and the source of the autosomal share open. [S155] [S156]

When a match cluster stalls in a search for the father of an enslaved ancestor, shortlist matches with substantially higher European estimates if the proposed paternal line could differ from the maternal line that way. Use an ethnicity filter if it can show that contrast. Keep the whole cluster in play, especially if both lines could have substantial European ancestry. Test the shortlisted branches with shared DNA and documented descent. [S78] [S88]

When testing descent from a specific Native American tribe, use an ethnicity estimate as a geographic lead. Use shared DNA to test the proposed family relationships and trace the line to a named ancestor in records for the relevant tribe or reservation. For a deceased ancestor, look for the appropriate historical reservation census or tribal roll through [US tribal enrollment record recovery](us-tribal-enrollment-record-recovery.md). [S31], [S32], [S33]

A consumer ancestry estimate leaves affiliation with a specific tribal nation and cultural identity unresolved. For a U.S. tribal citizenship question, read the named nation's current published enrollment criteria. [S196]

If a Native American estimate seems to fit an ancestor's known residence, use that place to look for records of the family's earlier generations. Keep the geographic source of the estimate open when the evidence only places the family at that later residence. [S179] [S180]

When interpreting an Indigenous origin lead, use existing family or community evidence to document ties formed through customary adoption or marriage. Keep those ties in the family history even when the estimate omits the region. [S104] [S105]

Keep a documented Native American ancestor in the tree when the tester's estimate omits Indigenous ancestry. Record the ancestor's generation, counting the tester as generation one. A distant ancestor can leave little or no detectable autosomal DNA. [S91] [S92] When a family account describes the ancestor as entirely Native American, allow for ancestry from several populations and leave the ancestor's proportions open. [S91] [S93]

In FamilyTreeDNA **myOrigins**, use an **Amerindian** population cluster as a geographic lead at the level of its reference population. [S91 @2026-12-11] [S95 @2026-12-11] The population estimate can reflect deeper ancestry than the relationships detectable through **Family Finder** matches. Use the match evidence for recent relationships and leave the age of the population contribution open. [S91 @2026-12-11] [S94 @2026-12-11]

Estes suggests comparing providers when investigating a Native American ancestry lead. [S160 @2026-12-12] Compare estimates the tester already has. MyHeritage has closed new uploads from other testing companies. [S132 @2026-12-12] A free FamilyTreeDNA transfer provides **Family Finder** matches and the **Family Finder Matrix**. Getting **myOrigins** on a new transfer kit requires a paid **Family Finder** upgrade that tests a new sample. [S161 @2026-12-12]

When a Native American estimate points to one parental side, leave the contributing ancestor unresolved. Use existing Y-DNA from a documented descendant on an unbroken father-to-son line from the candidate, or mtDNA from a documented descendant through an unbroken maternal line. Use [Y-DNA and mtDNA interpretation](ydna-mtdna-interpretation.md) to test the direct line and keep the autosomal attribution open. [S91] [S96]

For a possible Indigenous Caribbean line, check whether the provider's reference panel and region map distinguish the island under investigation. Read the estimate at the geographic level the panel supports. Check the proposed line in church records and historical accounts when the percentage is broad or missing. [S53], [S54]

## 2. Treat a small share as unconfirmed

The MyHeritage post behind this rule says a reported origin can be trusted even at 2%. [S1] That is not followed. MyHeritage's help centre says small percentages may be noise rather than an ancestral signal and may not indicate a meaningful heritage connection [S3], and its 2017 announcement of the ethnicity analysis warned of false positives, especially at very low percentages [S4].

A share of a few percent is a question, not a finding. Do not add an origin, a migration story or a search for an unknown ancestor on its strength alone. Keep it in the estimate table as unconfirmed until records, or matches with documented ancestry from that place, support it.

To explore a small **myOrigins** result, check the tester's existing **Chromosome Painter**. [S181 @2026-12-12] In **Filter**, select the relevant **Super Population** or **Continent** to locate its painted intervals. Use **Show Trace Results Only** to isolate trace calls. Record each interval with its painted label and leave the position of any finer **Population Cluster** unresolved. [S99 @2026-12-12]

For a newly reported Family Finder NGS **myOrigins** trace, compare the start and end positions with the same tester's existing local **23andMe Ancestry Composition** coordinates for that chromosome. Both providers document build 37 for these positions. Use the same units, compare labels at the level both reports support, and record the 23andMe confidence setting. [S99 @2026-12-11] [S100 @2026-12-11]

If the two paintings assign a compatible population over the same interval, mark the overlap as a provisional population segment on the local map. Use it to prioritize existing DNA matches that share the interval and check their documented lines. Leave the parental copy and contributing ancestor unresolved until the match evidence and records support an assignment. [S98]

If the tester has a small AncestryDNA region that neither tested parent shows, check the range and neighbouring labels in results from the same version. Allow for small contributions that reached detectability only in the child, a different regional label on similar DNA, or model noise. Keep the region unconfirmed. [S78] [S37] [S38]

When a region has a small share in the tester's estimate and a larger share in a full sibling's, compare existing results from the same provider and estimate version. Check any reported ranges before giving the larger share more weight. If the ranges overlap, leave the difference unresolved. [S37] Use the larger share to prioritize the region for historical record searches or for comparison with the documented ancestral places of existing DNA matches. Keep the ancestry unconfirmed until records or matches support it. [S77]

If a family story or the paper trail suggests a source for a small AncestryDNA region, name the ancestor, place, period and evidence that would test the proposed origin. [S157] For a direct maternal origin, verify each mother-to-child link from the ancestor to the tester with records, then ask whether an existing mtDNA result is consistent with that origin. Keep the source of the autosomal share open. [S157] [S158]

When an [mtDNA comparison](ydna-mtdna-interpretation.md) excludes the direct maternal origin proposed in a family story, keep the small autosomal share unconfirmed. A different ancestral line, including through the proposed maternal ancestor's father, and a mistaken region assignment both remain possible even when the reported percentage repeats. [S69], [S70], [S71]

## 3. Expect German ancestry under neighbouring labels

Do not reject a documented German line because the German-labelled category is low or missing. Family Locket's guide to German DNA research says neighbouring ethnicities are common on German results and that ethnicity is less reliable for German ancestors. [S8] Russell traced her father’s German ancestry for roughly 400 years, yet her Scandinavian estimates ran from 5.4% at 23andMe to 66.9% at MyHeritage [S7]. In 23andMe's cross-validation, Central & West Europe had the lowest precision of its European populations, and its recall fell to 64.4% at the stricter threshold. [S5]

Read the German-labelled share together with the neighbouring and broad north-west and central European shares as one block. Test the German line with matches whose ancestors come from documented German places, and with records [S8], not with the label. Do not open a new Scandinavian, French or East European line on the strength of a neighbouring label alone.

When using the Living DNA–CompGen project to interpret German origins, read the 2020 map as three broad search areas and keep candidate places on either side of a mapped boundary in play. CompGen reports that low participation limited the project's resolution. [S162] [S163] Treat the 24 areas named in the 2017 announcement as recruitment areas. [S164] For a later estimate, use the map for that release.

When using a published Slavic ancestry figure to interpret a German ethnicity estimate, check which present-day group the study modeled and what it used to represent Slavic ancestry. Keep the figure attached to that group and model. Leave the tester's own share and any count of Slavic ancestors unresolved. In the study behind CompGen's comparison [S153], the modeled share of ancestry related to early medieval Gródek samples was about 40% for sampled German speakers from Saxony and 88% for sampled Sorbs from Upper Lusatia. [S154]

In the *Family Tree Magazine* interview, Kitty Cooper describes German ancestry appearing under neighbouring European labels [S2].

## 4. Do not test relationships with percentage differences

A child does not inherit a parent's percentages. [S1] Each child receives a random half of each parent's DNA, so the share from each grandparent can differ from a quarter (MyHeritage's example is 30% and 20%), siblings can carry different proportions from the same ancestors, and a distant line can leave little or no detectable DNA. [S3] A child's share of a region can therefore be larger or smaller than a parent's, or missing. Russell reports that four siblings received the Scandinavian label and the fifth received North and West European [S7]. Record those labels with the individual results before comparing siblings.

When comparing existing **myOrigins 3.0** results for a child and both tested parents, check for a genetically similar cluster in the parents' reports if the child's label is absent from both. If the child's share for a cluster exceeds the sum of both parents' shares for that cluster, check whether the child's shortfall against the parental sum for a genetically similar cluster could account for the excess. [S190] In either case, allow for the model assigning inherited DNA to a different cluster. Leave any specific reassignment unresolved from the percentages alone. [S192]

In FamilyTreeDNA's launch example, siblings with similar overall myOrigins percentages had different painted intervals. [S176 @2026-12-12] When comparing siblings' existing paintings, check both copies at the same chromosome and positions using the same population level. Track order can vary between kits. Leave same-copy inheritance open from the paintings alone. [S99 @2026-12-12]

To compare the same two testers' Ashkenazi estimates across companies, first check that the categories cover comparable populations. Within each company, subtract the second tester's share from the first tester's share, keeping the tester order fixed. Record each difference in percentage points beside the two reported shares. Compare the direction and size of the differences as a pattern in the estimates and leave the contributing branch unresolved. [S142] [S126]

For a comparison using MyHeritage v2.5, calculate an Ashkenazi subtotal from each tester's nonoverlapping percentage entries labelled **Ashkenazi Jewish**. Keep the individual labels and values in the estimate table. Mark a subdivision missing from one tester's estimate as unreported and leave their ancestry from that subdivision open. [S142 @2026-11-29] [S141 @2026-11-29]

Compare the documented branches' places and average autosomal contributions with the estimate. Calculate the average forward using one-half per generation on a single descent path. Two descendants with the same expected share may have inherited different intervals. Leave the ancestor's own percentage unresolved when all you have is a descendant's result. Repeatedly doubling a descendant's reported share can give an impossible value, and a reported zero cannot establish a zero for the ancestor. [S78] [S79] [S80]

For a third-great-grandparent benchmark, make a local table with 32 pedigree positions, one per descent path. Mark assumed origins explicitly and keep unknown positions in the denominator. Divide each region's count by 32 and subtotal by parental side. Compare the expected shares with existing estimates at the geographic level each provider reports. [S148] [S150] [S149]

When comparing several descendants' results for a proposed origin, check for other ancestors who could have contributed the same signal. Document each route to the target ancestor and flag repeated descent before using any expectation calculated for one path. Similar percentages leave the contributing ancestor unresolved. [S79] [S80]

If available estimates from cousins on a documented branch omit a region you expected from that branch, keep the branch in the comparison. A cousin may have inherited none of the relevant DNA or too little for the model to report. Apply the same test when the region is missing in your own estimate and a cousin shows only a small share, which may be noise. Use shared DNA and documented descent to test the branch. [S49], [S50], [S51], [S54], [S3]

If **myOrigins** omits an expected population, keep the line open. Compare existing **myOrigins** results you have permission to view from a full sibling or a relative in an earlier generation on the branch under study. That relative may carry DNA from the branch that the tester never inherited. [S187] [S183] Use any reported population as a lead for checking records and shared DNA. Leave the contributing ancestor unresolved.

**Privacy gate:** <!-- privacy-gate: contact --> A private autosomal test request identifies the sender and discloses the family-history question to the living sibling or older relative. Limit the first message to the sender's identity, the recipient's own data and the test request.

If no suitable result is available, consider asking a full sibling or a relative in an earlier generation on the branch to take an autosomal DNA test when the comparison could guide a specific branch check. [S187] [S183] Stage the request through [DNA match outreach staging](dna-match-outreach-staging.md) and answer the [privacy gate](../SKILL.md#privacy-gate) in writing before sending.

When an existing AncestryDNA comparison with a documented first cousin shows a region in common, check the documented origins of the cousin's other parental line. If that line could also account for the region or its origins are unknown, leave the region unattributed. Prefer an existing cousin comparison where the other line's documented origins differ from those of the shared grandparents. [S148 @2026-12-12] [S36 @2026-12-12]

According to the submitted excerpt, Russell compared collateral cousins on each side of a grandparent and checked descendants through a second partner. [S182†] To follow up a small region, start with the closest existing matches you can document through siblings of each of the grandparent's parents. Compare their available estimates by branch. If the grandparent's known siblings are all half siblings through one parent, use their descendants for that side and look for matches descended from siblings of the other parent. [S184] When a candidate ancestor had children with different partners, compare existing estimates from descendants through those children. Use a recurring region to prioritize the shared parent's branch when the other lines offer no comparable explanation. Check the lead with shared DNA and records. [S185]

When two candidate families intermarried, use already visible **DNA Compare** results from cousins with documented descent from just one of the families. According to the submitted excerpt, Russell set aside cousins descended from other marriages between the families. [S182† @2026-12-12] Keep the doubly related cousins available for shared-DNA follow-up. [S184 @2026-12-12] Leave omissions unresolved because a match can limit which regions are visible. [S186 @2026-12-12]

If ethnicity results raise a full- versus half-sibling question on MyHeritage, open **DNA Matches → Review DNA Match** for the existing sibling match and record the total shared cM. Treat the displayed relationship as a hypothesis. A **Confirmed relationship** label records a user's prior selection. Test the relationship with shared DNA as described below. [S55 @2026-11-22] [S56 @2026-11-22] [S57 @2026-11-22]

To see which parental side AncestryDNA assigns a painted segment to, use the tester's existing results. With an Ancestry family history membership, open **DNA → Origins → By parent → View chromosome painter**. [S17 @2026-12-12] [S167 @2026-12-12] If the tester already has **AncestryDNA Plus**, check whether the kit shows **View chromosome painter**. Ancestry has closed Plus to new sign-ups. [S168 @2026-12-12]

Use **All** to see both copies. When the side names are shown, choose **Maternal** or **Paternal** to isolate one copy of each chromosome. In the numbered view, read the upper row as **Parent 1** and the lower row as **Parent 2**. [S17 @2026-12-12] [S167 @2026-12-12]

Select a region in the left panel with **All** showing. Check where the highlight appears and whether it is on one parental copy or both. [S17 @2026-12-12] [S167 @2026-12-12] The colours show estimated regions and can change when the estimate is updated. Read matching colours on two charts as matching region labels and use shared DNA to test relationships. [S17 @2026-12-12]

Keep the numbered labels Parent 1 and Parent 2 until you can identify a side, for example by checking where Ancestry placed a DNA match whose side you already know. [S18 @2026-12-12] Establish the mapping separately for each tester, including full siblings, before comparing their painted rows. [S166 @2026-12-12]

Read AncestryDNA's numbered sides as contributions estimated by SideView, even when neither parent tested. [S145 @2026-12-12] Compare the overall painted pattern on each numbered side with the documented maternal and paternal histories. Use a distinctive fit to propose a side and check it with a known-side match. [S144 @2026-12-12] [S18 @2026-12-12]

When a biological parent has tested, keep the parent's own regional estimate separate from the child's SideView breakdown. Treat the split as an inference from shared DNA with matches unless the method for that result establishes direct phasing against the parent's kit. [S148 @2026-12-12] [S38 @2026-12-12]

Read each AncestryDNA **By parent** region percentage as a share of the tester's total analyzed DNA estimated to come from that parent and region. [S172 @2026-12-12] [S38 @2026-12-12] Expect each parent's entries to total about 50%. Preserve the displayed rounding and any shares reported as less than 1% when recording the breakdown. [S38 @2026-12-12]

To assess how similar the tester's two parental sides look in AncestryDNA, compare the region labels and shares in both **By parent** views. Use overlap to identify origins to check on both branches. The shares describe the DNA estimated to have reached the tester from each parent. Leave the parents' full ancestry and any relationship between them open. [S143 @2026-11-29] [S38 @2026-11-29]

Before using a small region to investigate a particular branch, check both sides in **By parent**. The same region can be assigned to both parents. A result on the expected side gives you a branch to check with matches and records. An assignment on the other side leaves the proposed branch open. [S38 @2026-12-11] [S78 @2026-12-11] [S79 @2026-12-11]

According to the submitted excerpt, Russell checked a small region in the SideView results of a tested aunt and uncle who were full siblings. [S182† @2026-12-12] For two full siblings in the tester's parent's generation whose **By parent** results you already have permission to view, identify the sides in each kit. If the same grandparent's side is the only one that shows the region in both kits, check that grandparent's branch first. Keep the region unconfirmed until records or shared DNA support the lead. [S38 @2026-12-12] [S183 @2026-12-12]

When an AncestryDNA region has no counterpart in the documented tree, record which **By parent** side or sides show it after identifying each parent. Use the assignment to prioritize checks of existing matches and records on those branches. Leave the contributing ancestor unresolved unless those checks distinguish a line. [S177 @2026-12-12] [S38 @2026-12-12]

With AncestryDNA's 2026 method, leave a stretch's parent of origin tentative when few informative matches anchor that part of the chromosome. If the two region patterns appear to trade sides at the same point, consider a phasing switch. The procedure checks for switches before and after smoothing and uses SideView's parental assignments where available. Check the interval against known-side evidence before naming its parent. [S83] [S84]

When matching segment coordinates are unavailable, compare existing estimates for a substantial, distinctive continental signal as a way to prioritize matches. Keep any shared interval unresolved until there is segment evidence. [S17] [S78]

If the tester's AncestryDNA subscription and kit show **View regions by parent and grandparent**, open it from **DNA → Origins → By parent**. Read the shares as estimates of the DNA that reached the tester, including from untested grandparents. Keep the tool's labels until known-side matches or other evidence identify the branches, and leave any unassigned share open. [S37 @2026-11-22] [S38 @2026-11-22]

According to the submitted livestream excerpt, the presenter suggests using match counts to investigate an unassigned grandparent share. [S159† @2026-12-12] When **Regions by Grandparent** leaves a gap, compare the number and closeness of existing matches you can place on each documented grandparent line. Ancestry identifies few or distant matches as a possible reason for an incomplete split. Leave the gap unattributed. [S38 @2026-12-12]

When a single distinct region is expected to account for nearly all the DNA inherited from one known grandparent, compare its AncestryDNA percentage with the grandparent's share in the tester's existing chromosome map based on relatives' shared DNA. Check that the percentages cover the same chromosomes and use comparable measures of length. Check for unmapped intervals before weighing a difference. Use agreement as a consistency check and require segment evidence for assignments to that grandparent. [S120] [S84] [S121]

If you already have permission to view a tested grandparent's results, open **By parent** in that grandparent's kit. Read the two halves as estimates of the DNA that grandparent received from their own parents, the original tester's great-grandparents. Identify the sides from evidence specific to the grandparent's kit. [S89 @2026-12-11] [S38 @2026-12-11]

In an existing 23andMe+ Premium report, open **Parental Inheritance** to compare **Parent 1** and **Parent 2**, even without a connected parent. Check the confidence table at both stricter levels before assigning a region to a side and record any inconclusive result. Keep the numbered labels until independent evidence identifies the parents. [S39 @2026-11-22]

According to the submitted extract [S15†], the presenter suggests switching between the two parent views in the Family Tree Magazine episode's Tree Talk segment on Chromosome Painter [S16].

Never use the size of a percentage difference between relatives as evidence for or against a relationship. Test relationships with shared DNA through [AI for DNA research](ai-for-dna-research.md). The exception is §6: a share that neither known parent could have passed on.

## 5. Treat GEDmatch admixture as another model, not a check

GEDmatch's Admixture (Heritage) tool offers calculators from five projects, many of them with several calculators. GEDmatch says the results could vary from the testing company's estimate and advises choosing the project and calculator that fit your known ancestry; for example, it recommends Eurogenes K36 for mostly European ancestry and Eurogenes Jtest when there is also an Ashkenazi Jewish background. [S6 @2026-11-16]

- Choose the calculator from the documented tree before reading any result, and report the project and calculator with every figure.
- Never average calculators, or a calculator and a company estimate, and never choose the calculator whose result fits the expectation.
- A calculator figure neither confirms nor overturns a company estimate. Where they disagree, take the question to matches and records.

Cooper distinguishes regional estimates from matching relatives in the interview [S2]. Use shared DNA to test a proposed relationship.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The calculator runs send the tester's kit selection and calculator choices to GEDmatch and use the tester's uploaded autosomal DNA there. Clear the [privacy gate](../SKILL.md#privacy-gate) for these runs before submitting the kit selection.

When exploring ancestry with an authorized autosomal kit already on GEDmatch, run more than one admixture calculator, as Hill suggests. [S165 @2026-12-12] Hold the kit fixed and choose models whose population coverage suits the question. [S6 @2026-12-12] Compare which regional leads recur and which depend on the calculator. Check any lead with records or DNA matches before assigning it to an ancestor.

**Privacy gate:** <!-- privacy-gate: upload --> The tester's raw DNA file, the genetic data of the tester (the user, a parent or another relative, who may be living), leaves the user's device for GEDmatch, a matching database.

GEDmatch's calculators become available once a kit's upload is complete [S6 @2026-11-16]. If the tester's kit is not already there, uploading a raw DNA file to get another estimate is a data transfer to a matching database. Before it, answer every item of the [privacy gate](../SKILL.md#privacy-gate) in writing, including who can see and match the kit and whether law-enforcement uploads can match it, and get the tester's explicit permission for this upload to this destination. Apply the consent and redaction rules in [AI for DNA research](ai-for-dna-research.md#verification--privacy-discipline). If any answer is unknown, do not upload; read the testing company's estimate instead.

## 6. Follow up a large share the known parents cannot explain

Compare the estimate with what the documented parents could have passed on. A share of about half in a population that neither known parent belongs to, or a share of only about half when both known parents belong to it entirely, is not ordinary inheritance variation (§4). When the population is one the model detects precisely, treat it as a parentage lead. Ashkenazi Jewish ancestry is the clearest case: 99.3% precision and 98.6% recall in 23andMe's cross-validation. [S5]

When looking for an unknown close relative, use a large share to prioritize recent ancestry hypotheses. For an estimate near 50% Ashkenazi Jewish, consider one parent of entirely Ashkenazi Jewish ancestry or two such grandparents, including the possibility of one grandparent on each side. [S73], [S3]

For a substantial unexpected region, compare its range and neighbours first. If it still stands out, use it to shortlist close branches. A share near a quarter makes a grandparent one hypothesis. Several lines could contribute, so test the candidate branch with matches and records before revising the tree. [S37] [S78] [S80]

If the tester has an autosomal ancestry painting, compare the two copies at the same positions. A pattern with one copy painted for each population across chromosome pairs supports one population per parent. Repeated intervals where both copies show one population, and other intervals where both show the second, support contributions from both populations on both sides. Check phase before naming a side and test the pedigree with shared DNA and records. [S73], [S74]

When a substantial unexpected region recurs in existing results from siblings or across generations, compare the results with the documented origins of the branches those testers share. If a branch is unresolved, use the region to prioritize matches to that branch and test the connection with shared DNA and records. Keep the source of the estimate open until then. [S47], [S49], [S51]

Check the closest existing DNA matches before settling on historical population mixing as the explanation for a large unexpected share. In one published account, a close match pointed to an unexpected parent after the tester initially attributed her result to population history. [S48]

According to the submitted excerpt, Russell suggests comparing two DNA matches' estimates from the same testing company when looking for an unknown parent. [S134†] Use estimates already available to you. If both show a substantial share of the same distinctive population, use it to prioritize branches to investigate. Check shared DNA and records to establish which lines connect the matches to the tester. [S78]

When looking for an unknown parent's family, shortlist a country if it recurs among distant DNA matches and fits the broader ethnicity estimate. Check whether those matches share DNA with known relatives on either side, and verify the ancestral places suggested by their trees in historical records. Keep the country and parental side tentative until the matches and records support the proposed line. [S34], [S8]

When a broad AncestryDNA region and a more local **Ancestral Journey** point to the same area in an unknown-parent search, check the known parent's documented origins against existing cousin matches. If the known branches leave the lead unexplained, prioritize existing matches with documented ancestral ties to the Journey's places. Keep the parental side and the unknown parent's birthplace open pending evidence from shared DNA and records. [S178] [S12]

On MyHeritage, open **DNA → Overview** in the tester's account and check the existing DNA Matches breakdown. It groups matches by estimated relationship and by country of residence. Use the country breakdown to prioritize a lead and keep matches from other countries in the shared-DNA comparison. [S35 @2026-11-21]

In the published account, the close match that advanced the paternal search was in the United States while the family's initial lead was Denmark. [S34]

Compare the percentage lead with an actual relative match. In Greschler’s account, a 49.9% Ashkenazi estimate preceded a direct 23andMe match to the donor [S9]. In a separate case, four companies estimated a tester with four Jewish grandparents at about half Ashkenazi. She shared only 69 cM with her legal father’s brother, then 495 cM with a grandson of the proposed donor’s brother [S10]. Record which comparison tests each relationship.

Cooper also mentions donor conception after an unexpected half-Jewish estimate, without giving a match or shared-DNA amount for that account [S2].

- Record it as a parentage lead, not a conclusion, and keep it private. The estimate does not show which parent, which generation or which explanation applies; donor conception, another misattributed parentage and a parent's own unknown origins can all produce it.
- Test it with shared DNA: compare shared cM with known relatives on each side through [AI for DNA research](ai-for-dna-research.md), and take the kinship ruling to [evidence/proof judgment](evidence-proof-judgment.md).
- The finding is sensitive: it concerns unexpected parentage. Do not add it to a shared tree, a match note or a message.

**Privacy gate:** <!-- privacy-gate: contact --> A message from the tester or user leaves for a living parent, relative or DNA match; it concerns a sensitive parentage lead and may carry only that person's own data and the question.

Asking a parent or relative to test or to share results, or messaging a match about this lead, contacts a living person about a sensitive finding. Stage it through [DNA match outreach staging](dna-match-outreach-staging.md) and answer the [privacy gate](../SKILL.md#privacy-gate) in writing first. A first message may show the person only their own data and the question, never another person's sensitive finding.

**Living people.** Do not look up a possible donor's or biological parent's current address, phone number, email, workplace or online accounts. Identify a person only as far as the match evidence and the user's question require, as the [Living people](../SKILL.md#living-people) rule says.

## Return packet

- An estimate table: platform, or project and calculator; the estimate's date or version; each region and percentage; any range or confidence setting shown.
- For each region, the level read (continent, region or country) and a status: supported by records or matches, lead, or unconfirmed small share.
- An expected-versus-reported comparison against the documented parents and tree, with neighbouring-label shares read together (§3).
- For Genetic Groups, the group, period and places selected for record searches. For Ancient Origins, the report, time frame and alternative models considered.
- Any parentage lead, kept private, with the shared-DNA tests planned and their results.
- The written privacy-gate answers for any GEDmatch calculator runs, uploads or contact, or a note that none took place.
- Explicit gaps: no parent tested, calculator not chosen in advance, lead not yet tested with matches.

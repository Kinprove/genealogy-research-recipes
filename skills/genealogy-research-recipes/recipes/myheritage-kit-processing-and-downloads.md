---
id: "myheritage-kit-processing-and-downloads"
title: "Identify the processing and file type of a MyHeritage DNA result"
summary: "Identify how MyHeritage processed a kit, distinguish its raw autosomal file from CRAM, and check options for a legacy result."
kind: "platform"
scope: {"platforms": ["MyHeritage"], "tasks": []}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "MYHERITAGE-KIT-PROCESSING-AND-DOWNLOADS-01", "text": "Identify the kit’s processing method from the file header before interpreting it."}]
handoff: ["dna-comparison-controls", "ai-for-dna-research", "ydna-mtdna-interpretation"]
checked: "2026-11-18"
checked_basis: "Read 2026-11-18"
capabilities: {"browse": ["public catalogues, documentation and historical records"], "local_script": ["Samtools"], "extensions": [], "data_transfer": ["export", "link", "request", "upload"], "contact": []}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 270}
---

# Identify the processing and file type of a MyHeritage DNA result

Use this recipe if you need to distinguish an uploaded array result from a sequenced kit, or select a file for the research question. Identify the kit’s processing method from the file header before interpreting it. Apply the [DNA privacy rules](ai-for-dna-research.md#verification--privacy-discipline) before handling a kit.

Have the researcher carry out MyHeritage website and account steps manually. Use permitted independent records and notes free of MyHeritage content for external AI processing, as described in the [provider rules](../SKILL.md#how-to-use).

## Contents

- Activate and track a new kit
- Inspect the kit locally
- Interpret low-pass coverage, phasing and imputation
- Choose the file that answers the question
- Check access under the EU GDPR
- Check which results the kit can provide
- Check options for a legacy kit or outside test

## Activate and track a new kit

**Privacy gate:** <!-- privacy-gate: link --> The tester’s activation code, consent and any required name and date of birth go to MyHeritage. If a tree profile is selected, activation connects it to the tester’s kit. [S31 @2026-12-12], [S32 @2026-12-12] The account holder who activates the kit can manage the tester’s DNA results. [S31 @2026-12-12] Apply the [privacy gate](../SKILL.md#privacy-gate) before activation.

Choose the kit manager before activation. For an adult tester, start with MyHeritage’s recommendation that they activate on their own account. [S32 @2026-12-12] If the tester authorizes an existing manager to handle the kit, use the shared-account option from the available excerpt. [S52 @2026-12-12] After clearing the privacy gate for each tester, activate each additional kit separately under that manager’s account. If the manager bought the kit and has several accounts, use the one they bought it from. [S32 @2026-12-12]

Before mailing a standard MyHeritage DNA kit, follow the enclosed instructions to activate it with the code from its vial or activation card. Confirm that the kit is assigned to the person who provided the swab. [S30 @2026-12-11], [S31 @2026-12-11] When activating for someone else with their permission, select the tester’s existing profile if one is available or enter the tester’s details on the activation form. [S32 @2026-12-11] The lab can begin processing only after activation. [S31 @2026-12-11]

If the results are pending, open **DNA → Manage DNA kits** on the website. From the intended kit’s three-dot menu, select **Track kit** and follow the lab stages through extraction to results. [S30 @2026-12-11], [S33 @2026-12-11] Use the tracker’s **Received at the lab** stage as the lab check-in marker. [S34 @2026-12-11]

For a standard MyHeritage DNA kit, allow about 3–4 weeks from the tracker’s **Received at the lab** status. [S48 @2026-12-12], [S49 @2026-12-12] Count shipping time separately and keep the match search pending while the kit is processing. [S49 @2026-12-12]

Count transit from the mailing date. MyHeritage estimates 1–2 weeks from the United States and usually within a month from the EU or elsewhere, depending on the postal service. If the carrier shows delivery first, allow a few extra days for the lab to scan the kit and the tracker to show **Received at the lab**. [S34 @2026-12-20]

## Inspect the kit locally

Check that two-factor authentication is enabled before opening DNA results or downloading a raw file. MyHeritage requires it for accounts with a kit, including a legacy upload. [S24 @2026-12-11], [S25 @2026-12-11] For email setup on the desktop website, have the account holder open their name menu and choose **Account settings** → **Enable Two-Factor Authentication** → **Email**. Have them select **Continue**, enter the six-digit code from their registered email on the MyHeritage verification screen, and select **Continue** again. The MyHeritage mobile app also supports setup. [S26 @2026-12-11]

For a kit’s origin or status, start with **DNA → Manage DNA kits** on the website. Read the intended kit’s type and status, using the type to distinguish a MyHeritage DNA purchase from a legacy upload. [S39 @2026-12-11], [S40 @2026-12-11], [S41 @2026-12-11] Stop there if the kit list answers the question.

Confirm that the signed-in user is the kit manager before preparing a raw DNA download. [S50 @2026-12-12], [S2 @2026-12-12] In **Manage DNA kits**, look for **Download kit** in the intended kit’s three-dot menu once MyHeritage publishes its test results. For a legacy upload, the original testing service is the source of the raw file. [S2 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: export --> The tester’s raw genotype file leaves MyHeritage for the user’s own device. Apply the [privacy gate](../SKILL.md#privacy-gate) and its local retention rule.

If a copy is required, open **Download kit**, select **DNA data file** if the file chooser appears, and select **Continue**. Tick the box accepting responsibility for the copy and select **Continue** again. [S51 @2026-12-12], [S2 @2026-12-12] Download the regular raw DNA file to the user’s own device using the link sent to the kit manager’s registered email address. Have the manager enter their account password on the MyHeritage download page and select **Download**. [S2 @2026-12-12]

Open only the file header to check for the platform’s processing description. Record the method and kit date in the research log, keeping an ambiguous or missing header unresolved. [S1 @2026-11-18], [S4 @2026-11-18]

Use late-2025 processing dates as rollout context. [S6 @2026-11-20] Expect WGS for new samples sent to MyHeritage’s lab from January 2026. A kit upgraded to DNA Health before it reached the lab uses the older array. Confirm the tester’s processing method in the raw file header. [S4 @2026-11-20]

If the research requires inspecting genotype rows in desktop Excel, extract the text file on the user’s device if it came in a ZIP. Select the delimiter used in the file, such as Tab or Comma, and check the columns in the import preview. Keep the file on the user’s device. [S9 @2026-11-20], [S10 @2026-11-20], [S11 @2026-11-20]

## Interpret low-pass coverage, phasing and imputation

For the 2× low-pass implementation described by MyHeritage, read 2× as mean depth across positions. Individual sites can differ from that average. Treat an imputed genotype as a statistical estimate and distinguish it from a directly observed read when documenting your evidence. [S1]

MyHeritage reports about 700,000 assayed markers for its older GSA chip and describes a genomic span of about 3 billion base pairs for low-pass WGS. Once the file header identifies the processing method, check whether the GSA assay targeted the marker or use the local CRAM check below to verify WGS read depth at the locus on the matching reference build. The assay-wide figures leave the export row count and depth at any particular site unresolved. [S4]

Use phasing to group variants inherited together. [S9] Assign a phased group to the mother or father only when separate evidence establishes the parental side. [S12] Leave parental origin unresolved when the only clue is the order of alleles in a MyHeritage raw file. [S10]

## Choose the file that answers the question

Before choosing a WGS download, open **DNA → Overview** for the intended kit and check which available reports answer the question. [S27 @2026-12-11], [S18 @2026-12-11] If you need an outside report, use the receiving service’s documentation to confirm which MyHeritage file it accepts for that report. Check the regular raw file and the CRAM separately, and check whether the report requires a fee or subscription. Keep the file local during these checks. [S2 @2026-12-11], [S28 @2026-12-11]

Budget the download separately from any outside analysis. MyHeritage includes the CRAM download at no extra charge for kits it processed with WGS. [S54 @2026-12-12], [S2 @2026-12-12]

For matches from a MyHeritage file, rule out AncestryDNA and 23andMe because each requires its own test. [S42 @2026-12-11], [S44 @2026-12-11], [S45 @2026-12-11] Rule out FamilyTreeDNA’s autosomal transfer for both downloads from a MyHeritage low-pass WGS kit, including its regular raw genotype file. [S46 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: export --> The tester’s extended genomic data leaves MyHeritage for the user’s own device. Apply the [privacy gate](../SKILL.md#privacy-gate) to the export and assess any later transfer separately.

Choose the regular raw autosomal file when the task expects a genotype file. Choose the **Specialized Genomic CRAM File** for compressed, reference-aligned sequence reads from a MyHeritage kit processed with WGS. [S42 @2026-12-11], [S1 @2026-12-11], [S2 @2026-12-11] Budget disk space for a roughly 2 GB CRAM from a standard kit. [S2 @2026-12-11] Download the CRAM locally only when the research question requires it.

MyHeritage includes Y-chromosome data in the regular raw download for kits that have those data. For a specific Y-chromosome marker, start with the tester’s local copy cleared under the export privacy gate. Use the same-build marker check below to verify the chromosome and position and distinguish a missing row from an explicit no-call. [S2 @2026-12-20]

If local CRAM decoding requires an external reference, use a local FASTA with the sequence that matches the MD5 checksum in the CRAM’s `@SQ` header. Populate a private lookup directory with `seq_cache_populate.pl -root=/path/to/local/ref-cache -subdirs 2 /path/to/verified-reference.fa`. The tool creates checksum-named sequence files for HTSlib. For a CRAM that decodes with an embedded reference or without a reference, use an empty local lookup directory [S43].

**Check the required interval in a local CRAM.** Have the tester inspect a copy on their own device. Confirm that the target Y-chromosome or mitochondrial interval uses the same reference assembly as the CRAM alignment, then match the sequence name in the alignment header. Samtools regions use one-based, inclusive coordinates [S58]. For a nonempty BED interval `[start, end)`, use `start + 1` through `end`. For example, `[100, 101)` becomes `101-101` [S57] [S58]. Leave coverage unknown if you cannot reconcile the reference assembly or interval coordinates. Check for a matching local `.crai` index, or run `samtools index kit.cram` on a coordinate-sorted local copy [S56]. For local-only reference lookup, run `REF_PATH='/path/to/local/ref-cache/%2s/%2s/%s' REF_CACHE='/path/to/local/ref-cache/%2s/%2s/%s' samtools coverage -r '<reference>:<start>-<end>' kit.cram` with the actual local paths, reference name and interval coordinates [S43]. Check that the output row matches that interval, then record the filters, covered bases and mean depth. Leave coverage unknown if the interval lookup fails [S55].

**Compare one marker with the export.** For a single-base marker, repeat the local coverage check with `-r '<reference>:<position>-<position>'` for the one-based site. Check the output coordinates and record that site’s depth after the same filters [S55] [S58]. In the tester’s local export on the same reference build, have the tester look up the marker by rsID when supplied and verify the chromosome and position. If the identifier is absent or yields no row, check that chromosome and position before recording a missing row. Reconcile any alternate identifier and allele coding and leave an ambiguous match unresolved [S10]. Record a missing row, an explicit no-call, or the reported genotype separately from read depth. The export may include an imputed call even when the site has no reads [S1].

## Check access under the EU GDPR

**Privacy gate:** <!-- privacy-gate: request --> Confirm that the EU GDPR applies and verify MyHeritage’s exact access-request recipient, required fields and the tester’s access to that procedure. Verify that the private reply to the tester can be limited to confirmation about the specified locus for that kit and a copy of the tester’s personal data at that locus if processed. Before sending, clear all identifying information for that recipient, including any tester name, reply address, kit identifier, locus description and required identity verification details. Require the tester’s explicit authorization and any applicable permission from other living people whose details would be disclosed in addition to that clearance. Keep the draft local if the recipient, return scope, access or permissions remain unverified. Keep the existing genetic files on the tester’s device. Require the tester’s explicit written authorization and specific approval for the exact request. Keep the requested reply private, on the tester’s own device. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

If a needed Y-chromosome or mitochondrial marker or interval is missing from the available WGS downloads, record MyHeritage’s holdings for that kit as unresolved. Where the EU GDPR applies, Article 15 provides for a copy of personal data undergoing processing, subject to the rights and freedoms of others. After obtaining the tester’s explicit written authorization and the user’s specific approval of the exact request, have the tester ask MyHeritage through its verified access-request channel whether it processes the specified data for the kit and request a copy of those personal data if it does. Keep any copy on the tester’s own device and record the format received. If the tester declines, send nothing and leave the holdings unresolved. [S59 @2026-12-20]

## Check which results the kit can provide

Use the standard kit’s results for ancestry and relationship research and apply the same scope to its regular raw DNA file, following the guidance from the available excerpt. [S52 @2026-12-12], [S18 @2026-12-12], [S2 @2026-12-12] For health risk, check for a separate **DNA Health** report. [S53 @2026-12-12] For fitness or nutrition, check for a **DNA Traits** report. [S53 @2026-12-12] Leave those questions open if the only material available is the genealogy result or its raw file.

Use the Chromosome Browser to compare shared segments on the 22 autosomal chromosome pairs. Treat absent X-DNA or Y-DNA in the browser as a limit of the comparison. [S16 @2026-11-22], [S17 @2026-11-22]

Treat a missing mitochondrial DNA (mtDNA) report in the MyHeritage results tabs as a reporting limit. For a direct maternal-line question, use the [mtDNA interpretation recipe](ydna-mtdna-interpretation.md) to identify the separate evidence you need. [S16 @2026-11-22], [S18 @2026-11-22]

For a paternal haplogroup, open **DNA → Y-DNA** on the website and select the intended kit. Check that it belongs to a biological male, has finished processing, and has an active Complete or Omni plan on the kit. Wait if the Ethnicity Estimate is still pending. [S19 @2026-11-22], [S20 @2026-11-22]

If the status reads **The DNA kit is not eligible for Y-DNA reports**, check the explanation for that kit. An old upload can lack the required Y-chromosome markers, and an incompatible chip can also trigger this status. [S19 @2026-11-22], [S20 @2026-11-22]

**Privacy gate:** <!-- privacy-gate: request --> The tester’s consent goes to MyHeritage. [S20 @2026-11-22] MyHeritage uses the kit’s Y-chromosome data and shares the tester’s anonymous haplogroup code with FamilyTreeDNA. [S21 @2026-11-22] Apply the [privacy gate](../SKILL.md#privacy-gate) before generating the report.

With the tester’s explicit authorization, select **Generate Y-DNA results** as the kit assignee or authorized kit manager and accept the one-time consent prompt. Allow about 24 hours for the notification. When the report is ready, reopen the Y-DNA page or follow the email link. [S19 @2026-11-22], [S20 @2026-11-22]

## Check options for a legacy kit or outside test

If MyHeritage reanalyzes an existing array kit during the WGS rollout, interpret changes to its DNA Matches or Ethnicity Estimate as updates based on the kit’s existing genotype data. Keep the kit recorded as array-processed when either report changes. [S29 @2026-12-11], [S1 @2026-12-11], [S4 @2026-12-11]

Rule out a fresh raw DNA upload from another testing service when planning a MyHeritage match search. MyHeritage has closed the upload route described in older guidance. [S7 @2026-11-20], [S8 @2026-11-20]

If the tester already has results uploaded from another service, review that kit’s free DNA Matches before considering a new test for matching. [S13 @2026-11-21], [S14 @2026-11-21] Check what the user’s account already includes for that kit before relying on advanced tools such as the Chromosome Browser. Access can depend on the upload date, a subscription, or a per-kit unlock. [S15 @2026-11-21]

If a legacy upload and a lab-processed MyHeritage kit for the same tester disagree on a match, consider imputation as one possible cause. MyHeritage’s legacy cross-provider matching inferred missing genotypes before comparing kits. [S36], [S37] Keep a match found only on the upload as a lead and look for the same match in other results you already have. [S38]

**Privacy gate:** <!-- privacy-gate: upload --> The tester’s biological sample and kit identifiers would go to MyHeritage and its laboratory. Confirm the tester’s authorization and apply the [privacy gate](../SKILL.md#privacy-gate) before submission.

If the research requires WGS and the tester has only a legacy array upload or a lab-processed MyHeritage array result, plan to sequence a physical sample. [S42 @2026-12-11], [S1 @2026-12-11], [S4 @2026-12-11] For a lab-processed kit, check the BioBank option below. If no eligible stored sample is available, use a new MyHeritage cheek-swab kit for the tester’s physical sample. [S3 @2026-12-11], [S5 @2026-12-11] Keep the old result and the newly processed kit distinct in your log.

If MyHeritage flags an old upload as incompatible for Y-DNA and the research still needs the report, retest with a new MyHeritage DNA kit. [S19 @2026-11-22], [S20 @2026-11-22]

When planning a MyHeritage match comparison with a relative who tested elsewhere, check for an existing MyHeritage kit or legacy upload. If neither exists, use a new MyHeritage kit for the highest-priority consenting relative needed for the comparison. [S22 @2026-11-22], [S23 @2026-11-22]

Before recommending the new kit, check whether the intended tester can provide a fresh cheek swab. [S47], [S30] If a sample is unavailable, mark the proposed comparison with that tester as blocked. [S23]

Rule out hair or nails as substitutes for the cheek swab, including when the intended tester has died, following the sample distinction from the available excerpt. [S52 @2026-12-12], [S5 @2026-12-12]

When later analysis requires a physical sample, rule out reuse of a standard MyHeritage kit that produced results from a single vial. The lab consumes that sample during extraction. [S30 @2026-12-11], [S35 @2026-12-11] For a standard kit with two vials, verify that the tester enrolled in BioBank and that the backup vial is still stored before counting on it. MyHeritage destroyed backup vials from kits without BioBank enrollment. [S3 @2026-12-11], [S35 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: request --> The tester’s kit information and consent go to MyHeritage and its laboratory and authorize a new use of the stored sample. Apply the [privacy gate](../SKILL.md#privacy-gate) before requesting processing.

If the tester already has an eligible stored backup vial, request processing of the stored sample only after confirming that WGS is offered for that sample and country and obtaining the tester’s explicit consent. Record the new kit’s processing method from its own header. [S1 @2026-11-18], [S3 @2026-11-18]

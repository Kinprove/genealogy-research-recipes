---
id: "vcf-king-close-kinship"
title: "Estimate close kinship locally from human VCF genotypes"
summary: "Use local VCF, PLINK and KING files to screen pairs of human samples for close kinship and retain alternative pedigree relationships."
kind: "records"
scope: {"platforms": [], "tasks": ["variant call format", "KING kinship coefficient", "PLINK binary genotype files"]}
privacy: "none"
gates: []
guardrails: [{"id": "VCF-KING-CLOSE-KINSHIP-01", "text": "A kinship coefficient screens for a degree of relationship. Keep the pedigree path open."}]
handoff: ["dna-comparison-controls", "cousin-relationship-paths"]
checked: null
checked_basis: null
capabilities: {"browse": ["public software documentation"], "local_script": ["bcftools", "PLINK 1.9", "KING"], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 300}
---

# Estimate close kinship locally from human VCF genotypes

Use this for consented human genotype files that jointly call the samples you need to compare. Run the analysis on the user’s own device. Keep genotypes, identifiers and derived results there. A kinship coefficient screens for a degree of relationship. Keep the pedigree path open.

## Check the input calls

Read the sample identifiers after `FORMAT` in the VCF header. Read `GT` from the sample column using the field order in `FORMAT`. Allele code `0` means `REF`, codes `1` and above refer to alleles in `ALT`, and a dot means missing. To inspect one sample’s calls in an indexed file, use `bcftools view -O v -H -s SAMPLE -r REGION INPUT.vcf.gz` with that file’s sample ID and contig coordinates [S1] [S2] [S4].

Check the assembly and the caller’s ploidy configuration before interpreting non-pseudoautosomal X genotypes. Read one or two allele slots as encoded ploidy. A caller that assumes diploidy can emit two slots regardless of the sample’s chromosome complement. Treat Y-labelled calls within the X–Y pseudoautosomal regions as ambiguous for Y presence. Use the assembly’s own pseudoautosomal coordinates and leave sex unresolved if all you have is the allele-slot count or those Y-labelled calls [S1] [S2] [S3] [S4].

## Prepare the local genotype set

When using a defined autosomal marker panel, keep its version and rsID list with the run. To retain variants by ID, use `bcftools view -O z -i 'ID=@markers.txt' -o subset.vcf.gz input.vcf.gz`. Verify that the retained records and callable overlap are adequate for each pair before interpreting a coefficient [S1] [S4] [S6].

For KING, keep biallelic autosomal SNPs. Select biallelic SNPs with `bcftools view -m2 -M2 -v snps -O z -o snps.vcf.gz subset.vcf.gz`. If you are starting without a marker panel, substitute the joint VCF for the subset. Convert the result with PLINK 1.9 using `plink --vcf snps.vcf.gz --allow-extra-chr --autosome --double-id --make-bed --out study`. Keep `study.bed`, `study.bim` and `study.fam` together. Confirm the sample IDs in the FAM file and keep the VCF for FORMAT and INFO fields such as depth and genotype quality [S1] [S2] [S4] [S5] [S8].

## Read the kinship output

For the tutorial’s standalone KING workflow, run `king -b study.bed --kinship --prefix pairs`. For between-family rows, read `Kinship` by `ID1` and `ID2` in `pairs.kin0`. Keep the tool version, sample pair, jointly called marker count and estimate together [S1] [S6] [S7].

Use the approximate screening thresholds of 0.354 for duplicate or identical-twin candidates and 0.177, 0.0884 and 0.0442 as the lower boundaries for first-, second- and third-degree candidates respectively. Treat boundary values and third-degree calls cautiously, and leave weaker relationships open. KING’s `--kinship` output alone has limited resolution beyond second degree [S1] [S6] [S7].

For a first-degree pair, retain both parent–child and full-sibling possibilities from the coefficient alone. Use the pair’s opposite-homozygote rate and independent pedigree evidence to check which path fits. Leave a pair with an ambiguous or below-threshold result unplaced [S1] [S6].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/vcf-king-close-kinship.md).

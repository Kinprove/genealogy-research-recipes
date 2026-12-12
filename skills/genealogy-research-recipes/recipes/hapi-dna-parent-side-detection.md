---
id: "hapi-dna-parent-side-detection"
title: "Assess a shared parent’s side with the HAPI-DNA relative detector"
summary: "Use autosomal segments from a known half-sibling or grandparent pair to evaluate the parent through whom they are related."
kind: "platform"
scope: {"platforms": ["hapi-dna"], "tasks": ["CREST parent sex", "maternal versus paternal half-siblings"]}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "HAPI-DNA-PARENT-SIDE-DETECTION-01", "text": "Establish the relationship class before testing which parent connects the pair."}]
handoff: ["dnapainter-practical-dna-workflows", "unknown-parentage-wato", "ai-for-dna-research"]
checked: "2026-12-12"
checked_basis: "Opened 2026-12-12"
capabilities: {"browse": ["public source guides and historical records"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 297}
---

# Assess a shared parent’s side with the HAPI-DNA relative detector

Establish the relationship class before testing which parent connects the pair. For a preliminary pattern comparison across additional relationships, use the Library of Matches section in [DNA Painter workflows](dnapainter-practical-dna-workflows.md).

## Choose the pair and enter the segments

Use the detector for a half-sibling pair or a grandparent–grandchild pair. For half-siblings, the parent in question is the parent they share. For a grandparent and grandchild, it is the grandchild’s parent on the path to that grandparent. [S1 @2026-12-12] [S2 @2026-12-12] [S3 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The two testers’ shared autosomal segment coordinates go into the HAPI-DNA detector. Clear the [privacy gate](../SKILL.md#privacy-gate) for both testers and check the tool’s consent and retention terms before entering coordinates.

Paste the pair’s shared autosomal segments after the gate clears. Select the known relationship type and enter chromosome, physical start and physical end with spaces or tabs between columns. Omit names and kit IDs. Leave optional statistical reporting off unless the authorization covers it. [S1 @2026-12-12] [S2 @2026-12-12] [S4 @2026-12-12]

## Read the direction and evidence band

Read a negative signed score as favoring the paternal connection and a positive score as favoring the maternal connection. Use the magnitude for evidence strength and keep both paths open when the absolute score is below two. Treat the result as support for a tested path and check it against known-side matches or documented relationships before placing the person in the tree. [S1 @2026-12-12] [S2 @2026-12-12] [S3 @2026-12-12]

Record the selected pair type, signed score and the form’s displayed evidence band with the run date. Read the site’s evidence scale as a strength label for this comparison. [S2 @2026-12-12]

## Sources

[Bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/hapi-dna-parent-side-detection.md).

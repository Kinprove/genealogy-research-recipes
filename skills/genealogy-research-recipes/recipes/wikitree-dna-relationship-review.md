---
id: "wikitree-dna-relationship-review"
title: "Review a DNA connection and relationship status on WikiTree"
summary: "Use WikiTree’s Ancestor Confirmation Aid, alternative relationship paths and status indicators to review evidence for a specific parent-child link."
kind: "platform"
scope: {"platforms": ["wikitree"], "tasks": []}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "WIKITREE-DNA-RELATIONSHIP-REVIEW-01", "text": "Treat the green DNA check mark on the Descendants page as a status attached to a relationship."}]
handoff: ["wikitree-dna-tester-links", "dna-comparison-controls", "xdna-phasing-judgment"]
checked: "2026-12-12"
checked_basis: "Read 2026-12-12"
capabilities: {"browse": ["WikiTree DNA views and Relationship Finder"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 301}
---

# Review a DNA connection and relationship status on WikiTree

Use this when you need to check which alternative WikiTree paths could explain a comparison or audit a relationship already marked confirmed. Use [WikiTree DNA tester links](wikitree-dna-tester-links.md) to register tests and inspect propagated connections.

## Choose the tests and inheritance paths to review

Use **DNA Surname Connections** for candidates on a surname line. Check which test the profile records and whether the documented line fits the planned comparison. [S1 @2026-12-12] [S2 @2026-12-12]

In **DNA Ancestors**, read the X percentages as expected averages from the paths in the tree. Leave the amount actually inherited unresolved. [S1 @2026-12-12] [S2 @2026-12-12]

Use **My WikiTree → DNA Confirmation** to open the Ancestor Confirmation Aid and identify reported tests that might fit the planned comparison. Work from profiles already visible to the authorized viewer and apply the [Living people rule](../SKILL.md#living-people). [S1 @2026-12-12] [S2 @2026-12-12]

## Check the competing relationship paths

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The selected people’s WikiTree IDs go to WikiTree Relationship Finder. Clear the [privacy gate](../SKILL.md#privacy-gate) before submitting identifiers for living testers.

Enter the two permitted WikiTree IDs in Relationship Finder. Use **Explore more** to check other common ancestors where displayed. Use the **Advanced filter** to add a third person when checking the documented ancestry of a group. Keep that result as a tree path and evaluate DNA triangulation with the underlying comparison data. [S1 @2026-12-12] [S3 @2026-12-12]

For a result from a WikiTree API application, use the [API response review](wikitree-api-relationship-review.md) to check page coverage or read the reported links.

## Read the confirmation status

Treat the green DNA check mark on the Descendants page as a status attached to a relationship. Open the corresponding profile and inspect the cited evidence for the specific parent-child link before carrying the confirmation into a conclusion. [S1 @2026-12-12] [S3 @2026-12-12]

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1032dead0161990dfe4d9f177f2296873efda44e/skills/genealogy-research-recipes/sources/wikitree-dna-relationship-review.md).

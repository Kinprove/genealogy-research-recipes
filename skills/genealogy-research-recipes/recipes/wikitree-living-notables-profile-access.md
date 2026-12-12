---
id: "wikitree-living-notables-profile-access"
title: "Interpret privacy and editing access on a WikiTree Living Notable profile"
summary: "Read a visible Living Notable biography and tree, interpret omissions, and check eligibility for access to private profile fields."
kind: "platform"
scope: {"platforms": ["WikiTree"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "WIKITREE-LIVING-NOTABLES-PROFILE-ACCESS-01", "text": "Public visibility and edit access are separate."}]
handoff: ["wikitree-profile-revision-audit", "evidence-proof-judgment"]
checked: "2026-12-11"
checked_basis: "read 2026-12-11"
capabilities: {"browse": ["existing WikiTree profiles and public help"], "local_script": [], "extensions": [], "data_transfer": [], "contact": ["contact"]}
router: {"section": "Genealogy websites and tree software", "group": "WikiTree and Geni", "order": 601}
---

# Interpret privacy and editing access on a WikiTree Living Notable profile

Use this when a WikiTree profile the user already has is flagged as a Living Notable. Public visibility and edit access are separate.

## Read what the profile exposes

According to the WikiTreeDays panel, a visible Living Notable biography can be read even when the profile is locked for editing [S1† @2026-12-11]. Check the profile’s privacy level. **Private with Public Biography and Family Tree** permits reading the displayed biography and tree, while editing the private profile requires Trusted List access. An **Unlisted** profile is hidden from readers outside its Trusted List [S2 @2026-12-11] [S3 @2026-12-11].

According to the WikiTreeDays panel, living relatives may be omitted for privacy [S1† @2026-12-11]. When a spouse, parent or child is absent or shown as private, leave the relationship unresolved. If the profile displays a relationship or connection path, use the visible links as research leads and assess each link separately. Follow the [Living people rule](../SKILL.md#living-people) for any living person in the path [S2 @2026-12-11] [S3 @2026-12-11].

## Check eligibility before seeking access

According to the Source-a-Thon presenter, a specific research interest is the reason to approach the managing project [S4† @2026-12-11]. Apply the project’s eligibility rule first. Check whether the user qualifies as immediate family under the published list or is an approved member of a managing project. Keep the research to the visible material when the user has no eligible route [S3 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: contact --> The requester’s WikiTree identity, the profile reference and the minimum eligibility details for the requester and notable go to the WikiTree profile manager. Clear the [privacy gate](../SKILL.md#privacy-gate) before sending and omit unrelated living relatives’ information.

Use the profile’s Trusted List request link only when it is offered, the user is eligible and has authorized the message, and the checkpoint has cleared. State the qualifying relationship or project role and the narrow purpose [S3 @2026-12-11] [S5 @2026-12-11].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/wikitree-living-notables-profile-access.md).

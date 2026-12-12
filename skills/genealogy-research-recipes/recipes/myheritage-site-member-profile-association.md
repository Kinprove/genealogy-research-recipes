---
id: "myheritage-site-member-profile-association"
title: "Associate a MyHeritage site member with a tree profile"
summary: "Fix a missing or incorrect MyHeritage relationship display by matching a family-site member to their existing profile."
kind: "platform"
scope: {"platforms": ["MyHeritage"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "MYHERITAGE-SITE-MEMBER-PROFILE-ASSOCIATION-01", "text": "Use the family-site membership association to fix the display before changing any family relationship in the tree."}]
handoff: ["myheritage-online-parent-relationships"]
checked: "2026-12-11"
checked_basis: "read 2026-12-11"
capabilities: {"browse": ["MyHeritage family site"], "local_script": [], "extensions": [], "data_transfer": ["link"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "MyHeritage", "order": 502}
---

# Associate a MyHeritage site member with a tree profile

Use the family-site membership association to fix the display before changing any family relationship in the tree.

## Link or correct an existing profile

Check that you have the intended family site open. On **Home → Site members**, find the member already on that site. Compare the intended tree profile with the information the user supplied if several people have the same name. [S1 @2026-12-11] [S2 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: link --> The association links the member’s MyHeritage account to the selected person’s profile in MyHeritage and can disclose relationships involving both people and their relatives to the family-site audience. Answer the [privacy gate](../SKILL.md#privacy-gate) before entering the name or saving the link.

Associate the site member by entering the tree profile name in the **Relationship** field, selecting the matching profile and choosing **Apply**. [S1 @2026-12-11] [S2 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: link --> Correcting the link replaces the selected profile on the member’s MyHeritage account and can change which relationships are disclosed to family-site members. Answer the [privacy gate](../SKILL.md#privacy-gate) for the member, the profiles and any affected living relatives before entering the replacement name or saving it.

Correct an existing association with **More → Fix relationship** on that member’s row. Enter the correct profile name, select the profile and choose **Apply**. Reopen the row and verify the association before interpreting the displayed relationships. [S1 @2026-12-11] [S2 @2026-12-11]

## Sources

[Bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/myheritage-site-member-profile-association.md).

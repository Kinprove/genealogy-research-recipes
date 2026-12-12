---
id: "gedbas-genonline-source-recovery"
title: "Trace a GEDBAS entry back to its GenOnline tree"
summary: "Identify a GenOnline-derived GEDBAS entry, follow its source to the webtrees profile, and interpret gaps in the public views."
kind: "platform"
scope: {"platforms": ["gedbas", "genonline", "webtrees"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "GEDBAS-GENONLINE-SOURCE-RECOVERY-01", "text": "A GEDBAS extract and the public view of the originating tree can expose different details."}]
handoff: ["evidence-proof-judgment"]
checked: "2026-12-12"
checked_basis: "Read 2026-12-12"
capabilities: {"browse": ["GEDBAS and public webtrees pages"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 663}
---

# Trace a GEDBAS entry back to its GenOnline tree

Use this when a GEDBAS hit appears to come from GenOnline, or when a previously seen entry has disappeared.

## Identify the extract

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The deceased subject’s name and historical search terms go to GEDBAS. Leave out information about living people and clear the [privacy gate](../SKILL.md#privacy-gate) before submitting any such information.

Search GEDBAS for the deceased person. Look for an originating webtrees citation and check that the destination or dataset identifies GenOnline before assigning the hit to the arrangement. CompGen describes a periodic transfer from participating trees made available to visitors. A miss in the GenOnline extract leaves trees excluded from that transfer unsearched. [S1 @2026-12-12] [S2 @2026-12-12]

Open the hit’s dataset start page and source list if provided. Record the research scope and the named repositories as leads. Keep that list separate from sources attached to the person or event. [S1 @2026-12-12]

## Follow the citation and bound the gap

Follow the originating citation on the GEDBAS entry to the corresponding webtrees profile. Check the event and any attached photo or document in that view before recording its absence. A GEDBAS extract and the public view of the originating tree can expose different details. The tree’s visitor permissions can limit what the source link reveals. [S1 @2026-12-12] [S2 @2026-12-12]

When a field is blank, check the tree before inferring that the contributor lacked the information. CompGen describes transfer of names, births, marriages, deaths, occupations and religions, with scope that the member can extend. Apply that description to the participating extract only. [S1 @2026-12-12]

If a previously visible GEDBAS entry disappears, recheck the dated entry locator, the dataset and the original webtrees citation. A contributor can remove the GEDBAS copy. Keep the disappearance separate from the status of the underlying tree or evidence. [S1 @2026-12-12]

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/gedbas-genonline-source-recovery.md).

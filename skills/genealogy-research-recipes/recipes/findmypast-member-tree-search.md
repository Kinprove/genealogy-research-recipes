---
id: "findmypast-member-tree-search"
title: "Find and verify a Findmypast member-tree lead"
summary: "Use Findmypast Tree Search to compare deceased relatives across public trees and contact a tree owner through the displayed result."
kind: "platform"
scope: {"platforms": ["Findmypast"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "FINDMYPAST-MEMBER-TREE-SEARCH-01", "text": "Treat a member-tree match as a lead to evidence."}]
handoff: ["evidence-proof-judgment", "dna-match-outreach-staging"]
checked: "2026-12-11"
checked_basis: "read 2026-12-11"
capabilities: {"browse": ["Findmypast Tree Search and public help"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": ["contact"]}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 661}
---

# Find and verify a Findmypast member-tree lead

Use this when a Findmypast member tree may extend a deceased ancestor’s branch across Britain, Ireland and the United States. Treat a member-tree match as a lead to evidence.

## Search and interpret the member trees

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The ancestor’s name and vital details and any relative details in the query go to Findmypast. Use deceased relatives for the query. If the form has prefilled data about anyone who may be living, remove it before searching or clear the [privacy gate](../SKILL.md#privacy-gate) first.

According to the community post, use Tree Search to look for a shared ancestor and follow a possible transatlantic branch [S1† @2026-12-11]. Open **Search → Tree Search** and enter a deceased ancestor’s name, birth details and documented deceased relatives after checking the fields against the checkpoint. From the ancestor’s profile, **Search trees** can prefill data about immediate relatives [S2 @2026-12-11].

Read results as ranked candidates. Adding a parent or sibling can surface more matches. A private result limits inspection, and a blank relative box can reflect a living or unspecified status. Verify each proposed parent-child link and any move across the Atlantic using the underlying records [S2 @2026-12-11].

## Ask the owner for a specific source

**Privacy gate:** <!-- privacy-gate: contact --> The sender’s identity and the question about a deceased ancestor go to the selected tree owner through Findmypast messaging. Follow the [Living people rule](../SKILL.md#living-people) and clear the gate before sending.

When a result gives a plausible shared ancestor, select **Message Tree Owner** from the result after the checkpoint clears. Ask which record supports one specific event or link. Check **Already contacted** and review the existing inbox thread before sending again [S2 @2026-12-11].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/findmypast-member-tree-search.md).

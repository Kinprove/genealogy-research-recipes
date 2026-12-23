---
id: "wikitree-cc7-missing-links-worklist"
title: "Turn WikiTree CC7 gaps into a parentage worklist"
summary: "Use CC7 results to identify parentage questions and count the steps along a proposed relationship path."
kind: "platform"
scope: {"platforms": ["WikiTree"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "WIKITREE-CC7-MISSING-LINKS-WORKLIST-01", "text": "Use only approved public profiles of people known to be deceased, and keep the work local whenever an app’s complete response scope cannot be verified."}]
handoff: ["research-documentation", "evidence-proof-judgment"]
checked: "2026-12-21"
checked_basis: "Retrieved 2026-12-21"
capabilities: {"browse": ["public source guides and historical records"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "WikiTree and Geni", "order": 602}
---

# Turn WikiTree CC7 gaps into a parentage worklist

Use this workflow when reviewing missing parent links in CC7 results. Use only approved public profiles of people known to be deceased, and keep the work local whenever an app’s complete response scope cannot be verified.

## Check the starting profile

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before launching a Tree App or changing its query, verify the specific application, host, submitted profile ID and every possible return including related details. Only approved public profiles of people known to be deceased may be disclosed. Clear the exact inputs, destination and full response under the [privacy gate](../SKILL.md#privacy-gate). Keep the work local if a living, private or unknown-status profile could be exposed or if scope is uncertain.

For an approved public profile of a person known to be deceased, use the documented Tree Apps icon in Jump Links or the person’s pull-down menu where offered. After clearing the app checkpoint, open the CC7 app using its app selector and GO. In CC7 Views, check the Table view’s Missing Family and Missing Links options where available. Repeat the scope and privacy clearance before any filter change that submits a new query. Leave the worklist local when the app or the permitted scope cannot be verified. [S1 @2026-12-21] [S2 @2026-12-21]

## Work through parentage questions

Treat each missing parent link as a question for record research. If both parents are unresolved, log two questions. When records establish a parent of a deceased person whose profile is at degree two, the parent adds one step to the path through that profile. Count three steps along that path and check for a shorter path before interpreting the parent’s displayed degree. [S2]

## Sources

[Source bibliography and credits](../sources/wikitree-cc7-missing-links-worklist.md).

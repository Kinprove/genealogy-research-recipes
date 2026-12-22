---
id: "wikitree-christmas-tree-profile-audit"
title: "Audit WikiTree profiles using Christmas Tree flags"
summary: "Review an approved local profile list for gaps in dates, parentage and supporting evidence."
kind: "platform"
scope: {"platforms": ["WikiTree", "WikiTree Browser Extension"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "WIKITREE-CHRISTMAS-TREE-PROFILE-AUDIT-01", "text": "Keep the audit local unless extension access and the exact data sent to and returned by the WikiTree apps server are verified and authorized, with profile data limited to approved public profiles of deceased people."}]
handoff: ["wikitree-suggestions-profile-audit", "evidence-proof-judgment"]
checked: "2026-12-21"
checked_basis: "Retrieved 2026-12-21"
capabilities: {"browse": ["public source guides and historical records"], "local_script": [], "extensions": ["WikiTree Browser Extension"], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "WikiTree and Geni", "order": 603}
---

# Audit WikiTree profiles using Christmas Tree flags

Use the documented Christmas Tree categories to review a local list of approved public profiles of deceased people.

## Check the extension and the selected population

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the installed WikiTree Browser Extension, exact permissions, settings destination, app access and every field it may read or transmit. Clear the complete authorized scope, with all profile data limited to approved public profiles of deceased people and no living-person details. Obtain the user’s approval before enabling the feature. Leave it off when exact scope cannot be verified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

The December 2026 version 2.21 account used the toolbar search for Christmas and the **Christmas Tree** toggle, followed by WikiTree’s **Find** menu. It reported automatic shutoff after 7 January. If the current installed version, permissions and full access scope are verified, activate the cleared Christmas Tree feature. Keep the audit local if any profile or extension scope is uncertain. [S1]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the WikiTree apps-server destination, selected population, exact request and complete return scope before any load or sign-in. Clear all identifiers involved and exclude living/private profile information. Confirm separately the account holder’s authorized login and exact permissions; keep the population local if any condition remains unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

The account describes **CC7** and watchlist as separate populations and **Light the tree** as the action that loads the view; first use may ask for an apps-server sign-in. Choose a population only after confirming every possible returned profile is an approved public profile of a deceased person and the app cannot include living or private profile data. After clearing the checkpoint, load the approved population. Have the account holder complete a verified sign-in only when separately authorized. Record the intended population and leave it unreviewed after a failed load. [S1]

## Prioritize profiles for review

Keep the audit local unless extension access and the exact data sent to and returned by the WikiTree apps server are verified and authorized, with profile data limited to approved public profiles of deceased people. In the December 2026 account of version 2.21, each CC7 tier represented one step in a connection path, which could include marriage. If your approved local list includes those degrees, use them to order the review and verify each relationship from its own evidence. [S1]

## Turn flags into research tasks

In the December 2026 account, **Lost in the snow** meant both birth and death dates were missing, including approximate dates. **Left out in the cold** meant the recorded birth was more than 110 years ago and the death date was missing. Check both date fields, revisit the cited evidence and look for additional records. Verify that the person is deceased independently of the age flag, and record a date only at the precision the evidence supports. [S1]

The account used **Empty chairs at the table** when neither parent was entered. Check both parent fields and any cited parentage evidence, leaving unsupported relationships open. For **Christmas folk**, check whether the recorded birth or death falls on 25 December. Add a local research task only if you find a missing, conflicting or unsupported detail. [S1]

## Sources

[Source bibliography and credits](../sources/wikitree-christmas-tree-profile-audit.md).

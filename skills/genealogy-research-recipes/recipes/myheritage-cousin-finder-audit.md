---
id: "myheritage-cousin-finder-audit"
title: "Audit MyHeritage Cousin Finder relationships against both trees"
summary: "Use Cousin Finder to find and audit tree-derived relationships, separate DNA matches from profile matches, and act on documented links."
kind: "platform"
scope: {"platforms": ["MyHeritage"], "tasks": []}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "MYHERITAGE-COUSIN-FINDER-AUDIT-01", "text": "Treat each Cousin Finder relationship as a hypothesis based on the two trees."}]
handoff: ["myheritage-profile-hint-extraction", "cousin-relationship-paths", "myheritage-dna-match-investigation", "dna-match-outreach-staging", "gedcom-research-export"]
checked: "2026-11-22"
checked_basis: "Checked 2026-11-22"
capabilities: {"browse": ["MyHeritage family site and documentation"], "local_script": [], "extensions": [], "data_transfer": ["link", "upload", "export"], "contact": ["contact"]}
router: {"section": "Genealogy websites and tree software", "group": "MyHeritage", "order": 440}
---

# Audit MyHeritage Cousin Finder relationships against both trees

Have the researcher carry out MyHeritage website and account steps manually. Use permitted independent records and notes free of MyHeritage content for external AI processing, as described in the [provider rules](../SKILL.md#how-to-use).

## Check the starting profile and matching scope

Use Cousin Finder to look for potential relatives even when the user has no DNA results. [S2 @2026-12-11], [S5 @2026-12-11]

On the MyHeritage website, open Discoveries → Cousin Finder in a desktop or mobile browser and identify the tree and starting profile. For another individual, look for Cousin Finder under More actions on that profile. Run the search even if the tree’s Smart Matches are still pending. Cousin Finder scans eligible matches automatically. A result requires a Smart Match that connects the starting profile and another tree-linked member through a shared direct ancestor. An omitted relative leaves the relationship open. Check whether a suitable tree, linked member, direct-ancestor match or matching setting is missing. [S1 @2026-12-12], [S2 @2026-12-12], [S12 @2026-12-12]

If the user manages the site, start from the target ancestor’s profile for a focused search. When the question also covers neighboring lines, run a separate pass from the user’s linked profile and filter to the side those lines share. [S2 @2026-12-11], [S10 @2026-12-11]

When Cousin Finder misses DNA matches on the target branch, open Shared DNA Matches for the highest-cM matches already documented on that branch. In the kit’s DNA Matches list, also make separate passes with Has Theory of Family Relativity and Has Smart Matches. Use [DNA match investigation](myheritage-dna-match-investigation.md) to check how each candidate connects to the target branch. [S6 @2026-12-11], [S8 @2026-12-11], [S9 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: link --> Tree profiles and relationships of the people included become eligible for MyHeritage matching with other family sites.

Enable Smart Matching for the chosen tree only after clearing the gate. Reopen Discoveries → Cousin Finder and record the tree and date shown in the account. [S1 @2026-11-22], [S2 @2026-11-22], [S4 @2026-11-22]

**Privacy gate:** <!-- privacy-gate: upload --> The selected relatives’ GEDCOM profiles, events and relationship fields go to the named MyHeritage family site.

Import a reviewed GEDCOM into the intended family site only if the relevant tree does not already exist there. Use Family Tree → Import GEDCOM, after reviewing the [GEDCOM export](gedcom-research-export.md) and clearing the gate. [S1 @2026-11-22], [S3 @2026-11-22]

**Privacy gate:** <!-- privacy-gate: upload --> New documented profiles and vital events for the relatives concerned go to the named MyHeritage tree.

Add supported profiles or events to the chosen tree only after clearing the gate. When few matches appear, identify the documented people, dates or places missing on the branch before adding any new tree detail. [S1], [S2]

## Audit the proposed connection

Treat each Cousin Finder relationship as a hypothesis based on the two trees. Under View relationship, identify which nodes the other tree supplied by their dashed borders and tree icons. Open those nodes and check each parent-child link across the proposed path, including a possible closer path. A Smart Match compares profiles. Use the separate DNA Match label to find an available genetic comparison and follow [DNA match investigation](myheritage-dna-match-investigation.md) for what it can support. [S1 @2026-11-22], [S2 @2026-11-22]

**Privacy gate:** <!-- privacy-gate: export --> Clear the tester’s and match’s shared DNA amount, its unit and any identifying data that ties the amount to either person before copying it from MyHeritage to the approved worksheet on the user’s device, with no external synchronization. Also obtain each living person’s explicit permission for the local copy of their data. If clearance or permission is unresolved, leave the amount in the authorized comparison. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

If the authorized Cousin Finder card offers **DNA Match**, have the researcher verify the account, exact match and the scope of data the comparison can display. The researcher opens the comparison themselves, and only when access and the tester’s permission cover that scope. If it is available, have the researcher record the displayed shared amount and its unit in the local worksheet under that genetic comparison after clearing the export checkpoint. Keep MyHeritage-derived worksheet data out of external AI processing. If the tester declines, leave the comparison unopened or the amount uncopied. Audit the proposed ancestral path separately. If the comparison is unavailable, retain the card as a tree lead and leave the person’s testing status open. [S6 @2026-12-20]

When screening a lead for a lineage test, trace the candidate’s descent from the target ancestor in the relationship diagram. For Y-DNA, require an unbroken father-to-son path. For mtDNA, require a mother-to-child link at every step. Either a son or a daughter can be the mtDNA tester at the end of that path. [S2 @2026-12-11], [S10 @2026-12-11], [S11 @2026-12-11]

Open More details on the card and follow the pending or confirmed match count to the relevant match list. Check the underlying evidence with [profile Hint extraction](myheritage-profile-hint-extraction.md). Reject matches only where the evidence supports rejection and the user authorized that change, then use Recalculate and compare the path before and after. [S1 @2026-11-22], [S2 @2026-11-22]

## Filter the existing leads

Filter to the target family branch and read each card’s shared ancestors and both relationships. Include spouses of cousins when weighing relatives by marriage as possible leads. Clear Show members of your site when the worklist should exclude people already on it. [S1 @2026-11-22], [S2 @2026-11-22]

If a Cousin Finder lead’s audited descent makes a DNA comparison relevant to an unresolved link, use only the person and relationship information already held in authorized local notes to list the person as a prospective tester and record which link the comparison could help evaluate. Leave the local list unchanged if the information is available only in Cousin Finder. Leave participation and results open. Apply the existing contact gate and staged outreach before any invitation, and stop if the person declines. The source description is based on the available excerpt. [S14] [S15]

On the filtered Cousin Finder page, use the browser’s Find command to look for the ancestral surname and the surnames of the ancestor’s daughters’ spouses. Check which common ancestor each matching card names before assigning a surname hit to the target branch. [S2 @2026-12-11], [S6 @2026-12-11], [S7 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: export --> The selected candidates’ displayed names and proposed shared ancestors go from MyHeritage to a spreadsheet on the user’s device. Keep the spreadsheet there under the privacy gate’s retention rule.

When screening a long results list, have the researcher copy only the relevant candidates’ displayed names and proposed shared ancestors into the local spreadsheet after clearing the gate. Resume candidate review from that shortlist. [S10]

**Privacy gate:** <!-- privacy-gate: contact --> The sender’s identity, the recipient’s own data and a minimal first question go to the selected recipient through the MyHeritage inbox. A photo inquiry includes the deceased ancestor’s name.

Use Contact on a displayed result only for authorized outreach through the route already available in the user’s account. Follow the [Living people rule](../SKILL.md#living-people) and use [outreach staging](dna-match-outreach-staging.md) for the consent, disclosure and log. Keep unverified relationship details out of the first message. [S1 @2026-11-22], [S2 @2026-11-22]

When looking for a photograph of a deceased ancestor, use the audited Cousin Finder paths to select a cousin on the target branch. Include leads without a DNA Match label. After clearing the contact gate, ask whether the cousin has a photograph of the named ancestor. [S2 @2026-12-12], [S13 @2026-12-12]

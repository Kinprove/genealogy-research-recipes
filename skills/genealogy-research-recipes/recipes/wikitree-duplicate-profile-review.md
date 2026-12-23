---
id: "wikitree-duplicate-profile-review"
title: "Review possible duplicate profiles on WikiTree"
summary: "Check for an existing profile, review the evidence for a possible duplicate and track any merge proposal."
kind: "platform"
scope: {"platforms": ["WikiTree"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "WIKITREE-DUPLICATE-PROFILE-REVIEW-01", "text": "Use approved public profiles of people known to be deceased. Keep a proposed association local until identity, authority, audience and the exact data scope are cleared."}]
handoff: ["wikitree-plus-profile-search", "evidence-proof-judgment"]
checked: "2026-12-21"
checked_basis: "Retrieved 2026-12-21"
capabilities: {"browse": ["public source guides and historical records"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "link"], "contact": ["contact"]}
router: {"section": "Genealogy websites and tree software", "group": "WikiTree and Geni", "order": 603}
---

# Review possible duplicate profiles on WikiTree

Use this workflow when you plan to add someone to WikiTree or need to review a match already recorded there. Use approved public profiles of people known to be deceased. Keep a proposed association local until identity, authority, audience and the exact data scope are cleared.

## Check for an existing profile

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the add-person form, the exact submitted fields, destination and every possible related profile returned by the automatic search. Use only approved public profiles of people known to be deceased, and clear the exact name, dates, places and related details under the [privacy gate](../SKILL.md#privacy-gate) before entry. Keep the work local if any living, private or unknown-status profile could be disclosed or the scope is uncertain.

WikiTree runs an automatic search while you add a person. Enter the cleared case details in WikiTree’s add-person form and review any suggested profiles. Compare a plausible candidate with the evidence for the person you intend to add. If the search is empty or inconclusive, leave identity unresolved and continue checking. Keep a new profile draft local until a separate creation and publication gate is cleared. [S1 @2026-12-21]

An App Store release note for the WikiTree Browser Extension records the addition of **Duplicate Finder** to **Apps**. Keep case details local while the installed menu path, the destinations, or the scope of data the extension and app can receive and return remain unverified. [S2]

## Propose a merge for a confirmed pair

**Privacy gate:** <!-- privacy-gate: link, contact --> Before proposing a merge, verify both approved public deceased profiles, your authority, the exact ID pair and any note or relationship data sent, the actual proposal audience and every possible returned profile. Clear all these through the [privacy gate](../SKILL.md#privacy-gate) before submitting. Keep the proposal local if any living, private or unknown-status profile could be disclosed or the scope is uncertain. Require the user’s specific approval of the exact merge proposal before submitting it. If approval by another person is required, the proposal sends an email to the relevant profile manager or managers. Verify the exact recipients, sender identity and notification contents, including any profile IDs and identifying details, and clear the contact under the same authorization.

Require evidence that the two profiles represent the same person before proposing a merge. Look for the merge shortcut under **Matches and Merges** on one of the confirmed profiles and verify both profile IDs. WikiTree’s FAQ explains that a proposal requiring another person’s approval sends a notification email to profile managers. If WikiTree invites you to propose the merge, after clearing both the association and any notification contact, submit the proposal for the confirmed pair. Record a submitted proposal separately from a completed merge. If the user declines, submit nothing. If a profile manager declines or rejects the proposal, leave the profiles unmerged and do not propose it again without new evidence and fresh approval. [S3 @2026-12-21] [S4 @2026-12-21]

## Review recorded matches and proposals

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before opening a match view for the approved public deceased pair, clear the destination, exact identifying values and every possible returned profile under the [privacy gate](../SKILL.md#privacy-gate). Keep the work local if the view could disclose living, private or unknown-status profiles or the scope is uncertain.

After proposing a merge, look for the pair among outstanding proposals in the **Browse Existing Matches** view you’re authorized to see. Read the pair’s recorded status to distinguish an outstanding proposal from an unmerged or rejected match. If the pair is absent from your view, leave the proposal status unresolved. [S4 @2026-12-21]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before opening the comparison URL, verify the destination, exact IDs and every possible returned profile or relationship. Use only approved public profiles of people known to be deceased. Clear both IDs and any other identifying values and the full response scope under the [privacy gate](../SKILL.md#privacy-gate). Keep the comparison local if any living, private or unknown-status profile could be disclosed or scope is uncertain.

For a pending pair with a comparison link, inspect the link locally. Check that `user1_name` and `user2_name` identify the intended profiles and that the link specifies `action=compare`. Open the comparison link and review the evidence for both profiles. Leave identity unresolved if you cannot check both profiles. [S4 @2026-12-21]

## Sources

[Source bibliography and credits](../sources/wikitree-duplicate-profile-review.md).

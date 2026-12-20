---
id: "ancestry-tree-invitation-and-access-audit"
title: "Recover Ancestry tree invitations and audit invited access"
summary: "Send a tree invitation through a verified route, recover a failed invitation, and recheck saved tree access."
kind: "platform"
scope: {"platforms": ["Ancestry"], "tasks": ["recover a failed tree invitation", "check an invitation link recipient", "audit or change invited access"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "ANCESTRY-TREE-INVITATION-AND-ACCESS-AUDIT-01", "text": "Record the tree setting and the invitee’s role as separate observations."}]
handoff: ["ancestry-tree-navigation-and-scope", "ancestry-dna-match-investigation"]
checked: "2026-12-20"
checked_basis: "Read 2026-12-20"
capabilities: {"browse": ["authorized tree settings and invitations"], "local_script": [], "extensions": [], "data_transfer": ["publish"], "contact": ["contact"]}
router: {"section": "Genealogy websites and tree software", "group": "Ancestry", "order": 372}
---

# Recover Ancestry tree invitations and audit invited access

## Check the tree and its invited audience

In the browser, open the tree you own and use **More** → **Tree Settings** → **Invitations**. Keep a dated local roster of the collaborator entries you can see. For each, record the displayed role and living-person access, leaving either field unverified if it is unclear. Editors can see living profiles automatically. For a Guest or Contributor, check whether separate access to living profiles was granted. [S1 @2026-12-20] [S2 @2026-12-20]

Check the tree’s public or private setting and search visibility separately from its Invitations roster. A public tree can be found independently of an invitation. A searchable private tree may expose limited details in search results or hints. Record the tree setting and the invitee’s role as separate observations. [S1 @2026-12-20] [S3 @2026-12-20]

## Send an invitation link to one recipient

**Privacy gate:** <!-- privacy-gate: contact --> An invitation may give the recipient access to tree details and living profiles permitted by the chosen role. Confirm the tree, intended recipient and Ancestry account, delivery channel, role and living-person access. Answer the [privacy gate](../SKILL.md#privacy-gate) before creating and sending the link. Keep it local if any of those checks are unresolved. [S1 @2026-12-20] [S2 @2026-12-20]

Before sharing the link, use the cleared private channel to have them confirm that they are signed in to the approved Ancestry account. If the account is different, repeat the privacy check and confirm the active account before continuing. In your approved tree, choose **More** → **Invite**. Choose the least role that meets the task and use **Invite link** → **Copy link**. Use a separate invitation for each intended recipient and send its link only through a private channel you have verified belongs to that person. After acceptance, check whether the intended tree opens from **Trees** in that same account. Record acceptance of the specific invitation and opening the tree separately. After acceptance, reopen the owner’s **Invitations** roster and locate the intended account. Compare the saved role and access to living people with the approval. Record them separately and mark missing or unclear settings unverified. If a mismatch appears, stop sharing and resolve it under the privacy gate. [S1 @2026-12-20]

## Recover a missing invitation

When a recipient reports a missing tree invitation, confirm the owner’s tree and whether the invitation was sent. Open **More** → **Tree Settings** → **Invitations** and find the exact row. Compare its email address or Ancestry display name with the recipient’s independently confirmed details. Record what you can verify about the invitation, and leave delivery or acceptance unverified until the recipient confirms it. [S1 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: contact, publish --> A retry can expose the same tree to a new address, account or link recipient. Clear the delivery destination, intended Ancestry account, tree audience, role and living-person access before resending. Verify the intended row and the user’s authorization before removing an incorrect entry. Answer the [privacy gate](../SKILL.md#privacy-gate) before removing or reinviting. [S1 @2026-12-20] [S2 @2026-12-20]

Before either direct retry, use the cleared route to ask the verified recipient to wait for your confirmation before accepting. Keep the retry pending until the recipient agrees.

If the row has the correct details, follow Ancestry’s linked email troubleshooting, then choose **Reinvite** from the row’s **Tools** when the retry is cleared. [S1 @2026-12-20]

If the row has incorrect details and the removal is authorized, choose **Remove from list** for that row. Reopen **Invitations** and verify that the incorrect row is gone before sending a replacement. If the row remains, keep the replacement pending and record the earlier access as unverified. A missing row still leaves an earlier link’s access unverified. After clearing the corrected destination, send a new invitation using the verified Ancestry display name or email address. Reopen **Invitations** for that corrected recipient. Compare the saved role and access to living people with the approved settings. Record the two settings separately and mark either one unverified if it is missing or unclear. [S1 @2026-12-20]

After either direct retry, reopen **Invitations** for that recipient and confirm both saved settings match the approval before giving the recipient the go-ahead. If the role or living-person access is unclear or broader than approved, keep acceptance pending and resolve it under the privacy gate. Then use the cleared route to confirm that the recipient is signed in to the intended Ancestry account. Give the go-ahead only after confirming the account and both saved settings. If the account changes, repeat the privacy check before proceeding. After acceptance, confirm that they opened the intended tree from **Trees** in that same account. Record acceptance of the specific retry and opening the tree separately. If the recipient cannot confirm access, keep it unverified. [S1 @2026-12-20]

If delivery still fails, use the [cleared link route above](#send-an-invitation-link-to-one-recipient) for the same verified person. Keep any earlier link’s outstanding access unverified until you can establish its state. [S1 @2026-12-20]

## Verify a saved access change

**Privacy gate:** <!-- privacy-gate: publish --> Changing someone’s role or ability to see living people changes what that person can view or edit in the tree. Clear the specific collaborator, requested changes, resulting audience and living-person access in the [privacy gate](../SKILL.md#privacy-gate) before saving. Leave the access change pending if authorization is unresolved. [S1 @2026-12-20] [S2 @2026-12-20]

For an authorized access change, open the exact collaborator row in **Invitations** and set the approved role or permission to view living people. Choose **Save Changes**, reopen **Invitations**, and check both settings on that same row. Record each visible saved value and mark any setting you cannot determine as unverified. Separate the owner-side readback from any access a recipient independently confirms. [S1 @2026-12-20] [S2 @2026-12-20]

## Sources

[Source bibliography and credits](../sources/ancestry-tree-invitation-and-access-audit.md).

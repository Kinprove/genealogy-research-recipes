---
id: "rootsfinder-ancestrees-hint-coverage"
title: "Check hint coverage in RootsFinder and American AncesTREES"
summary: "Check which profiles and providers are in scope, then verify the collections and records behind the hints."
kind: "platform"
scope: {"platforms": ["RootsFinder", "American AncesTREES"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "ROOTSFINDER-ANCESTREES-HINT-COVERAGE-01", "text": "Keep the work local unless you can verify where the data goes, exactly what comes back, who can access it, and that you have permission to share it."}]
handoff: ["research-documentation", "evidence-proof-judgment", "gedcom-research-export"]
checked: "2026-12-20"
checked_basis: "Retrieved 2026-12-20"
capabilities: {"browse": ["public source guides and historical records"], "local_script": [], "extensions": [], "data_transfer": ["upload", "third-party-tool", "request", "link", "publish"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 648}
---

# Check hint coverage in RootsFinder and American AncesTREES

If a profile has no hints, start with the settings and relationships recorded in that tree. When a hint appears, check whether it points to a collection or an individual record.

RootsFinder lists hints under **Free Forever** and the private-tree option under **Pro**. American AncesTREES offers tree import and hints on its free standard service with a Guest Membership or higher. Verify the selected plan’s import, hint and tree-visibility terms before preparing a copy for that service. [S6 @2026-12-21] [S7 @2026-12-21]

Keep your main tree in the site or software you already use. Use an already-cleared local GEDCOM copy for the hint trial. If no such copy exists, follow the [GEDCOM export workflow](gedcom-research-export.md) and its export checkpoint before creating one. Clear the entire selected file and effective audience under the upload checkpoint before any import. In February 2024, a researcher described testing RootsFinder’s free plan with a GEDCOM while doing most of their research on Ancestry. [S8]

## Prepare a RootsFinder GEDCOM

Before an assistant opens the file, confirm that it holds only content the assistant may process under the [provider restrictions](../SKILL.md#how-to-use). A file cleared for upload can still hold restricted site content, such as a MyHeritage or Geni export. If it does, or you cannot tell, the assistant leaves it unopened and you review it yourself.

Review the exact GEDCOM locally. RootsFinder says it cannot identify private information in notes. Remove private email addresses, phone numbers, home addresses, and similar details, then recheck the notes and other identifying content in the file selected for upload. Keep the work local unless you can verify where the data goes, exactly what comes back, who can access it, and that you have permission to share it. [S1]

A RootsFinder GEDCOM import creates a new tree. The FAQ lists limits of 75,000 people and 75 MB. Notes and sources import with the tree data. Image files are outside the GEDCOM import. [S2 @2026-12-20]

For a public RootsFinder tree, the FAQ limits access to living people’s data to the registered owner and the people that owner invites. [S2 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: upload --> Verify the new RootsFinder tree’s visibility and invitees. Clear all identifying data in the exact GEDCOM and the selected root for that tree and audience, confirm your rights to share any third-party material, and obtain permission from each living person whose data is included. Clear these details before selecting the file or supplying the root, and confirm the same scope before clicking GO. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

After clearing the checkpoint, choose the reviewed GEDCOM and supply the intended root person. If **GO** stays inactive, check that both are supplied. Verify the new RootsFinder tree’s visibility and invitees. Clear all identifying data in the exact GEDCOM and the selected root for that tree and audience, confirm your rights to share any third-party material, and obtain permission from each living person whose data is included. Click **GO** when it turns blue to upload the GEDCOM. After the confirmation email arrives, check the root, visibility and invitees of the imported tree. If the audience is wider than approved or cannot be verified, stop, tell the user and add nothing more until an approved correction is verified. [S2 @2026-12-20]

## Check who can receive hints

For a blank hint list, open **Hint Settings** near the bottom of the tree’s left menu. Check the selected group (**Direct ancestors only**, **People without parents**, or **Everyone in your tree**) and whether the provider is absent, listed and unselected, or selected. In RootsFinder, only read these settings and leave them unchanged in this workflow. In American AncesTREES, find the provider list under **WHERE DO YOU WANT HINTS FROM?**. Check the relationships as recorded in that tree. A sibling can fall outside the direct-ancestor group, and a profile with a recorded parent can fall outside the group for people without parents. Check whether the profile is tracked individually before attributing the blank list to the group setting. The guides leave actual processing counts and selection rules within **Everyone in your tree** unspecified. [S3 @2026-12-20] [S4 @2026-12-20] [S5 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> For other American AncesTREES hint changes, verify the tree, settings, and exact profile fields and values the change would send to American AncesTREES or each receiving provider. Verify the scope and visibility of returned hints, clear all identifying data for each destination, and obtain permission from each living person whose data would be sent. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Use the FamilySearch sharing procedure below for that connection. If you only read the settings, leave them unchanged and do not save. For another specific American AncesTREES change that the user approved and you cleared above, make only that change. Scroll to the bottom and click **SAVE**. If hints are still blank, recheck later. The guide says hints typically start appearing in under an hour. Whether a previously excluded profile gets a fresh review remains unverified. [S5 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: request --> Verify the exact tree and profile identifiers and tracking choice sent to RootsFinder or American AncesTREES. For a new request, also verify the exact profile fields and values sent to each receiving provider and the scope and visibility of returned hints. Clear all identifying data for each destination and obtain permission from each living person whose data would be sent. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

For an excluded profile you want to track, first check its current tracking state. Click the star below the profile header to start tracking, or, when explicitly authorized to stop active tracking, click it again. [S3 @2026-12-20] [S4 @2026-12-20]

## Search a suggested collection

On an already authorized American AncesTREES profile, choose **Research**, then **Search Hints**, from the toolbar below the profile header. Review the suggested databases and note the collection title. Leads to specific records appear in the profile’s **Hints** section. [S5 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: link --> Verify the receiving host and redirects, the exact terms the link would prefill or transmit on opening, and the page it would return and your access to it. Clear all identifying values for each recipient and obtain permission from each living person whose information would be sent. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

An American AncesTREES Search Hint can prefill a collection search or open collection results. Leave the link unopened if you cannot verify the handoff. Open the Search Hint and check the collection and filled terms on the destination page. [S5 @2026-12-20] [S4 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: link --> Verify the provider and collection reached from the RootsFinder Search Hint, including redirects, the exact query values and profile identifiers the link sends or prefills, the scope of the returned results and who can access them. Clear all identifying data for each recipient before opening the link and obtain separate permission from every living person whose information would be sent. Keep the work local if any of these checks remains unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Open the verified RootsFinder **Search Hint** and check the collection on the provider’s results page. [S3 @2026-12-21]

**Privacy gate:** <!-- privacy-gate: request --> Verify the receiving provider and its specific collection search form, the exact result scope and who can access it. Before submission, clear all identifying data in the revised query, including names, dates, places and relationships, for that provider and collection. Obtain separate permission from every living person whose information is included. Keep the work local if any of these checks remains unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

If an American AncesTREES Search Hint leads to the right collection and the results omit the target record, draft revised terms locally. Submit the revised terms in the provider’s collection search form. [S4 @2026-12-21]

**Privacy gate:** <!-- privacy-gate: request --> Verify the named collection’s search form, the scope of its results, and your access. Clear every identifying query value for that Ancestry collection, including any names, dates, places, or relationships, and obtain permission from each living person identified in the query. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

When American AncesTREES suggests an Ancestry collection for a deceased subject, use the title to identify the collection in Ancestry’s catalog. Submit the cleared terms in the collection’s search form. Compare any candidate record with the subject. If you find no candidate, record the collection, the terms you used, and the result. [S6 @2026-12-20] [S4 @2026-12-20]

## Inspect an individual record

**Privacy gate:** <!-- privacy-gate: link --> For a partner record link in either service, verify the receiving host and redirects, the exact identifying fields or identifiers the link carries, the item or page it returns, and your access. Clear all identifying data for each recipient and obtain permission from each living person whose data would be sent. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

In American AncesTREES, click the record hint’s title in the person’s **Hints** section to open its card. Open the partner record link and inspect the item. If the partner’s sign-in or subscription blocks access, mark the underlying record unchecked. [S4 @2026-12-20] [S3 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: link --> Verify the partner host and redirects from the RootsFinder record hint, the exact record or profile identifiers and other values the link carries, the exact item and view it returns, and who can access it. Clear all identifying data for each recipient before opening the link and obtain separate permission from every living person whose information would be sent. Keep the work local if any of these checks remains unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

On an authorized RootsFinder profile with the hint card already available in the cleared view, click the record hint’s title in **Hints** to inspect the card. Open the verified partner record link from the card and inspect the returned item. [S3 @2026-12-20]

For a blocked record hint in either service, keep the provider and whichever collection title, link or record locator the card shows in your local log. Leave the record unchecked until you can inspect it. Verify the person and event in the underlying record before treating the hint as evidence. [S4] [S3]

When a provider charges for a specific record and you lack its subscription, American AncesTREES offers a preview. Record the provider, collection, and item details that are visible and mark the lead **preview only**. Check the provider’s access terms for that item, including what your account can open as a transcription, full record, or image. Leave the full record unchecked until you inspect it. An American Ancestors guest account covers a portion of its databases. [S5 @2026-12-20]

## Review FamilySearch sharing

FamilySearch hints in American AncesTREES require agreement to share the tree with FamilySearch Genealogies. The guide describes view-only access to deceased people for FamilySearch users. Before agreeing, verify separately whether living people can be identified through profiles, relationships, or notes. [S5 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: publish --> Verify the intended American AncesTREES tree and FamilySearch account, the exact profiles, relationships, notes, and other fields that would go to FamilySearch Genealogies, and who could view them. Clear all identifying data for that archive and audience, and obtain permission from each living person whose data would be shared. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Review **FamilySearch** in American AncesTREES **Hint Settings**. If the user declines or has not approved sharing this tree with this audience, leave it unselected and stop this section: do not save the sharing choice or sign in. Only after that approval, select **FamilySearch** and its second, sharing checkbox, then click **SAVE**. If a save prompt returns you to the sharing checkbox, review the sharing terms again. [S5 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: third-party-tool, publish --> Verify that the prompt goes to FamilySearch’s sign-in or registration page for the intended account. Verify the exact account details that page receives, the exact fields the intended American AncesTREES tree would send to FamilySearch Genealogies, their audience, and what confirmation the sync returns. Clear all identifying data for each destination and obtain permission from each living person whose data would be shared. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Only if the user approved this sharing, use the verified prompt to sign in to the authorized FamilySearch account and sync the specifically approved tree. If an account is needed, have its intended owner create it. Confirm that setup completed for the intended tree and account. The American AncesTREES guide describes this setup as a one-time step. [S5 @2026-12-20]

## Sources

[Source bibliography and credits](../sources/rootsfinder-ancestrees-hint-coverage.md).

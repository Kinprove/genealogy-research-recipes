---
id: "myheritage-ai-biography-source-audit"
title: "Audit a MyHeritage AI Biography through its contributing sources"
summary: "Generate a scoped MyHeritage AI Biography and trace conflicts, footnotes and photo omissions back to the underlying records and profiles."
kind: "platform"
scope: {"platforms": ["MyHeritage"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "MYHERITAGE-AI-BIOGRAPHY-SOURCE-AUDIT-01", "text": "Use each biography statement as a lead and assign evidentiary weight to the contributing item."}]
handoff: ["ai-for-documentary-records", "myheritage-profile-hint-extraction", "evidence-proof-judgment"]
checked: "2026-11-22"
checked_basis: "Checked 2026-11-22"
capabilities: {"browse": ["MyHeritage family site and documentation"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "upload", "export"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "MyHeritage", "order": 420}
---

# Audit a MyHeritage AI Biography through its contributing sources

## Choose what the tool will use

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Profile facts about the deceased person and any living relatives included, plus any selected record details, go to MyHeritage AI Biographer for AI processing, including OpenAI as identified by MyHeritage. The generated PDF, which may include details about living relatives, goes to the user’s MyHeritage account email.

Generate a biography for the selected deceased person after clearing the gate. Open the person’s profile (or select their card in Family View) and choose Create AI Biography. Choose Standard for a profile-only run or Enhanced to bring in matching records, trees and web material. Check the options and audience in the user’s account and record the mode and input. [S1 @2026-11-22], [S2 @2026-11-22] [S3 @2026-11-22]

**Privacy gate:** <!-- privacy-gate: upload --> Documented profile fields about the deceased person and any living relatives named go to the selected MyHeritage tree.

Add documented occupation, education or immigration facts only if the biography control is disabled for a sparse profile and the additions are supported and authorized. Return to the profile and check whether generation is available. [S1 @2026-11-22], [S2 @2026-11-22]

## Retrieve the generated biography

Open the **Biography** tab of the deceased person’s desktop MyHeritage profile. Look there for the AI Biographer control or an existing AI Biography. For the audit, open the AI Biography itself. **Life story** and **Biography notes** are separate sections. [S4 @2026-12-11], [S5 @2026-12-11]

Use the profile route above when an older walkthrough sends you to the AI Record Finder chat [S6 @2026-12-12]. MyHeritage retired AI Record Finder on August 9, 2024 [S7 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: export --> The PDF can contain the deceased person’s and living relatives’ names, relationships, life events and photos. The download copies those details from MyHeritage to the user’s own device. Downloading the email attachment copies those details from the user’s mailbox to their own device. Apply the privacy gate, including retention, before downloading.

MyHeritage saves the generated biography as a family-site media item tagged to the person. Download the AI Biography PDF to the user’s own device if the audit needs a local copy. [S2 @2026-12-11], [S4 @2026-12-11]

If the generated biography is unavailable from the profile, open MyHeritage’s PDF attachment in the user’s account mailbox [S2 @2026-12-12]. Save the emailed PDF to the user’s own device only if the audit needs a local copy.

## Trace the statements and omissions

Open Consistency Issues if the biography shows it, and put each conflicting value in its own evidence row. Follow the footnotes to the contributing historical record, tree profile or web page, then inspect what the item actually says. Use each biography statement as a lead and assign evidentiary weight to the contributing item. Keep an unresolved value open when the cited item does not support the narrative. [S1 @2026-11-22], [S2 @2026-11-22]

For an unexplained move, read any **Historical Context** section for events such as war or political unrest that could explain the move [S2], [S6]. Verify the event’s date and place independently and compare them with the ancestor’s documented movements. Keep the proposed motive open until evidence links the event to the ancestor’s move.

Check the selected person’s tagged photos in the tree when a photo is absent from the narrative. The biography shows a selection of tagged photos. The omission leaves open what is present in the photo collection. [S1 @2026-11-22]

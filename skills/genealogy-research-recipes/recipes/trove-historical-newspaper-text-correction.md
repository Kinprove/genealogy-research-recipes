---
id: "trove-historical-newspaper-text-correction"
title: "Correct a misread name in Trove newspaper text"
summary: "Distinguish a Trove OCR error from the spelling printed in an Australian historical newspaper and choose whether to correct the transcript or add a note."
kind: "platform"
scope: {"platforms": ["Trove"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "TROVE-HISTORICAL-NEWSPAPER-TEXT-CORRECTION-01", "text": "Make the searchable text match the image."}]
handoff: ["australia-nz-record-routing"]
checked: "2026-12-19"
checked_basis: "read 2026-12-19"
capabilities: {"browse": ["Trove newspaper articles and page images"], "local_script": [], "extensions": [], "data_transfer": ["publish"], "contact": []}
router: {"section": "Records by type", "group": "Newspapers", "order": 3862}
---

# Correct a misread name in Trove newspaper text

Use this recipe when a name in a Trove newspaper transcript differs from the page image or from another historical record. Complete the [privacy gate](../SKILL.md#privacy-gate) before contributing to Trove. If the gate cannot be cleared, keep the proposed correction or annotation in local research notes.

## Correct the searchable text

Make the searchable text match the image. Compare the line in the article text panel with the same line on the page image. Preserve a surprising spelling that is actually printed. Leave the line unchanged if the name is illegible [S1 @2026-12-19] [S3 @2026-12-19].

**Privacy gate:** <!-- privacy-gate: publish --> The corrected line and the names it contains go to Trove's public searchable transcript [S1 @2026-12-19]. Get explicit permission before publishing any identifying details about someone who may be living.

If the OCR misreads a legible name, use **Match text** in **Article text** and enter the printed spelling. Publish the correction with **Save & Exit** [S1 @2026-12-19].

## Annotate a spelling printed in the paper

**Privacy gate:** <!-- privacy-gate: publish --> The printed and alternate names and any cited evidence go to Trove when saved as a note. Select **Keep my Note private** for a note visible only to your signed-in account. Leave it clear only when public sharing is authorised [S4 @2026-12-19]. Get explicit permission before publishing any identifying details about someone who may be living.

If a separate historical source supports the alternate spelling for the same person, preserve the printed form in the transcript. After the gate clears, choose **Add** in the article's **Notes** panel and enter a separate note identifying both spellings and citing the source for the alternate form. Save the note with **Save** once you confirm the intended visibility [S1 @2026-12-19] [S4 @2026-12-19].

## Check the saved item

Use the **Article identifier** in the viewer's **Cite** panel to reopen the article. For a text correction, compare the saved line with the page image. Keep the article identifier with the checked line in your local notes [S2 @2026-12-19] [S5 @2026-12-19].

Record the audience you selected for a note. Saved visibility still needs separate confirmation. The cited help describes the choice when saving [S4 @2026-12-19].

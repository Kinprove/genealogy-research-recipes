---
id: "printed-register-ocr-structuring"
title: "Turn OCR of printed historical lists into checked entries"
summary: "Reassemble wrapped OCR lines from printed lists, split each entry into fields, and check disputed rows against their source images."
kind: "judgment"
scope: {"platforms": [], "tasks": ["batch extraction from casualty lists, registers and directories", "train and test a field tagger on OCR text"]}
privacy: "none"
gates: []
guardrails: [{"id": "PRINTED-REGISTER-OCR-STRUCTURING-01", "text": "Identify entry boundaries before extracting fields."}]
handoff: ["ai-for-documentary-records", "russian-household-list-transcription-audit"]
checked: null
checked_basis: null
capabilities: {"browse": ["historical list images and sample implementation"], "local_script": ["local OCR field extraction and validation"], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Research method", "group": "AI and long projects", "order": 61}
---

# Turn OCR of printed historical lists into checked entries

Open this for a batch of OCR from printed lists with repeatable layouts. Work from page images and OCR together and keep a locator for every entry.

## Recover the entry boundaries

Identify entry boundaries before extracting fields. Check several images to see how an entry starts and whether the typesetter indented continuation lines. Join confirmed continuations and retain the page and line references. Zedlitz advises allowing fields to be absent or out of order. Use the meaning and layout of the entry to locate fields when commas are absent or misread [S1].

## Train and test on tagged entries

For a trained field tagger, hand-label a small set of complete entries and hold separately labeled entries back for testing. Have two readers independently label a shared sample and reconcile disagreements against the images. Zedlitz suggests starting with a small sample and adding checked corrections as work proceeds. Add corrections to training and keep an independent test set when measuring improvement [S1].

## Review the structured table

Sort or filter the local table to surface suspicious entries. For a list that gives one rank per entry, flag a second token labeled as rank and check whether it belongs to another field or entry. Check uncertain rows against the image and preserve blank fields the original leaves blank [S1].

Keep the joined entry text as a local intermediate file with source locators, so a revised extraction can run without redoing the page transcription [S1].

For an example to inspect before adapting a step, use Zedlitz’s **ocr4des** project [S2 @2026-12-11].

Return the verified table and a list of unresolved entries with the original text, proposed fields and image locators.

## Handoffs

- [Ai for documentary records](ai-for-documentary-records.md)
- [Russian household list transcription audit](russian-household-list-transcription-audit.md)

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/printed-register-ocr-structuring.md).

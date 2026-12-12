---
id: "predecimal-british-record-amounts"
title: "Read and reconcile pounds, shillings and pence in British records"
summary: "Identify the money of account in a British inventory or rate list, then use its predecimal arithmetic to resolve ambiguous amounts and reconcile totals."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "PREDECIMAL-BRITISH-RECORD-AMOUNTS-01", "text": "Copy the stated currency, or leave it open when the document omits it"}]
handoff: ["probate-case-document-inventory"]
checked: null
checked_basis: null
capabilities: {"browse": ["public finding aids, catalogues and historical record images", "MeasuringWorth UK calculator"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Britain and Ireland", "group": "Shared British and Irish records", "order": 1860}
---

# Read and reconcile pounds, shillings and pence in British records

## Identify the money of account

According to the presenters, a demonstrated probate inventory sets out pounds, shillings and pence from left to right, and d can indicate pence [S1†], [S2†]. Check the column labels or the wording around a figure before entering it. Scotland’s People shows eighteenth-century testaments using Roman numerals, Arabic numerals and amounts written in words. In a Scottish testament, look for a currency statement such as “sterling money.” Sterling and pounds Scots used the same units. Copy the stated currency, or leave it open when the document omits it [S3].

In colonial Virginia accounts, look for a heading or wording that identifies sterling or local Virginia currency. Both used pounds, shillings and pence, so the denominations alone leave the money of account open [S6], [S7].

## Decode abbreviated amounts

In a predecimal money column or entry, read `£` or a capital `L` as pounds, `s` as shillings and `d` as pence [S5]. When the account uses dots between three money figures, preserve the dots in the transcription and read the figures in that order [S6]. According to the presenter, `1.1.3` gives one pound, one shilling and three pence [S4†].

Read an unlabelled final figure as pence when the surrounding entries show that it occupies the pence position. In a shillings-and-pence entry, the slash marks shillings, so `5/2` gives five shillings and two pence [S5], [S6].

## Recompute the original total

According to the inventory presenter, total the pence column first [S1†]. Carry every 12 pence into a shilling, then carry every 20 shillings into a pound [S3]. According to the second palaeography presenter, pair sixpence entries to make shillings and use the sum to check an ambiguous digit. In the example reported by the presenter, two fourpence entries support a pence subtotal of eight even if the written digit looks like a two [S2†]. For a rate per dozen, halve it to check six items and carry the pence in the result. If your total still differs, keep it in a separate note beside your literal transcription.

According to the presenter, a farthing is a quarter of a penny and a halfpenny is half a penny [S4†], [S8]. Keep those fractions in the pence subtotal.

## Compare a sterling amount across years

**Privacy gate:** <!-- privacy-gate: third-party-tool --> MeasuringWorth receives the account holder’s recorded amount and year, plus the comparison year. Apply the privacy gate in `SKILL.md` before submitting and send only those figures.

For an amount established as sterling, open MeasuringWorth’s UK relative value calculator. Enter the record year first, then the decoded pounds, shillings and pence in the fields for 1270 through 1970. Enter any fractional pence as a decimal, set the comparison year and select **Calculate** [S9 @2026-12-11].

According to the presenter, the choice of measure depends on whether the question is what the sum could buy or what it represented as wealth [S4†]. For a household purchase, use Real Price. For an estate, use Real Wealth to compare the purchasing power of its assets or Relative Output to compare its size with the economy [S9]. Record the measure, comparison year and estimate beside the original amount.

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/predecimal-british-record-amounts.md).

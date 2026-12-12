---
id: "behold-place-details-event-audit"
title: "Audit a missing GEDCOM event in Behold Place Details"
summary: "Use Behold’s place index to find dated GEDCOM events and check a family record when an expected event is missing."
kind: "platform"
scope: {"platforms": ["Behold"], "tasks": []}
privacy: "none"
gates: []
guardrails: [{"id": "BEHOLD-PLACE-DETAILS-EVENT-AUDIT-01", "text": "Check the underlying family record before calling a marriage absent."}]
handoff: ["gedcom-research-export"]
checked: "2026-12-11"
checked_basis: "read 2026-12-11"
capabilities: {"browse": ["public documentation, catalogues and historical sources"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 654}
---

# Audit a missing GEDCOM event in Behold Place Details

Use this when a supplied GEDCOM contains an event tied to a place and Behold is the available viewer. Check the underlying family record before calling a marriage absent.

## Find the dated reference

In Behold 2.0, open **Place Details** in the **Everything Report** and select the place. Scan the reference dates from the year inward and follow the relevant hyperlink to the person or event context [S2 @2026-12-11] [S3 @2026-12-11]. Kessler illustrates the dated links in the 1.99 development build [S1 @2026-12-11].

## Read the displayed surnames

In the 1.99 development layout Kessler shows, read surnames in parentheses as earlier surnames. Check the GEDCOM name and event evidence before labelling any one of them the birth surname [S1].

## Check the family record

If Place Details shows individual events but omits an expected marriage or marriage licence, open the unchanged local GEDCOM and check the couple’s `FAM` record for the event and its `PLAC` line. Kessler traced the omission to a reverse-reference bug introduced with the Living People filter in 0.99 and showed the repair in a 1.99 development build. An `INDI` event appearing under the place does not clear a `FAM` event on the same report [S1].

Record the Behold version, the place as written, the GEDCOM record identifier and the event you located. Use [GEDCOM research export](gedcom-research-export.md) for missing fields after a transfer between programs.

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/behold-place-details-event-audit.md).

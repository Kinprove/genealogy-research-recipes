---
id: "wikitree-sourcer-record-and-reference-search"
title: "Find records and check citations with WikiTree Sourcer"
summary: "Search FamilySearch from a historical WikiTree profile or Ancestry record and audit an existing Sourcer citation batch."
kind: "platform"
scope: {"platforms": ["WikiTree", "WikiTree Sourcer", "Ancestry", "FamilySearch"], "tasks": ["Search FamilySearch with Sourcer", "same collection for the same record", "audit a Build All Citations result"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "WIKITREE-SOURCER-RECORD-AND-REFERENCE-SEARCH-01", "text": "Use this route for historical records of deceased people you are authorized to inspect."}]
handoff: ["ancestry-record-search-recovery", "source-citation", "evidence-proof-judgment"]
checked: "2026-12-20"
checked_basis: "Read 2026-12-20"
capabilities: {"browse": ["authorized historical profiles and record pages"], "local_script": [], "extensions": ["WikiTree Sourcer"], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "WikiTree and Geni", "order": 545}
---

# Find records and check citations with WikiTree Sourcer

Use this route for historical records of deceased people you are authorized to inspect.

## Search FamilySearch from a WikiTree profile

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Sourcer can read the open WikiTree page, and the search sends selected name, date, place or relative terms to FamilySearch. Before enabling Sourcer on the page or choosing a search, clear the extension’s access to the page and the fields for this destination. If you cannot establish what would be sent before launch, keep the extension search off and enter only approved terms in a manual search. [S2 @2026-12-20] [S8 @2026-12-20]

On the approved historical WikiTree profile, use the Sourcer popup in read mode. After clearing the chosen query, select **Search FamilySearch** for its default search when offered. Use the arrow beside it to see narrower options. Check the destination and terms for the chosen option before launching it. [S1 @2026-12-20]

## Look for the same entry from an Ancestry record

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Sourcer can read the open Ancestry record. The selected FamilySearch search receives the collection and the query terms built from the record. Before enabling Sourcer on the record or launching the search, check that the source terms permit the extension and clear the record, recipient and actual fields. If the access or fields are unresolved, leave the extension search off. Recheck the privacy gate before submitting a revised field set. [S1 @2026-12-20] [S2 @2026-12-20] [S7 @2026-12-20] [S8 @2026-12-20]

From a single approved historical Ancestry record in a supported collection, choose **Search the same collection for the same record** and select FamilySearch if Sourcer offers it. If place wording seems to block the match, inspect the difference and try a cleared manual search without that place filter. Use the [original-locator comparison](ancestry-record-search-recovery.md#13-carry-the-original-locator-beyond-ancestry) to determine whether the hit refers to the same entry. [S1 @2026-12-20]

## Audit an existing FamilySearch citation batch

Work from an existing, authorized **Build All Citations** result. Keep its clipboard output in local notes for review. [S3]

FamilySearch’s Terms of Use require prior written permission before using software to bulk download, scrape or harvest material from the site. [S6 @2026-12-20]

In Sourcer’s **Build All Citations** options, check the FamilySearch settings that applied to the batch. Look for the separate **Exclude sources that reference a FamilySearch image page** setting where available. Compare the output with the authorized source list you already have. Record excluded entries and retrieval failures separately when results report them, and keep an unexplained omission open. [S3 @2026-12-20] [S4 @2026-12-20] [S5 @2026-12-20]

Based on the available excerpt, Sourcer 2.2.5 documented an option in **Build All Citations** to merge birth, birth registration and baptism narratives. If your existing batch combines these events, check each claim against its underlying entry. In your local notes, tie the baptism citation only to the person, event and details the entry supports. This guidance is based on the available excerpt. [S9]

Before reusing a generated citation, compare its person, event and original entry locator with the underlying record you can inspect. Check each child individually when baptisms share a date. If only an index or extract is accessible, label that source level and keep the original-image check open. [S3] [S4]

## Interpret FamilySearch reference icons

Sourcer 3.4.7 documented a separate indicator for an image cited outside the current FamilySearch profile and a red circle with a diagonal line for an IP block. Check the installed version’s icon meanings before interpreting an indicator already visible on an authorized historical record. Leave the referring profile unresolved from the image indicator alone. If the lookup was blocked, record that outcome locally and leave the profile’s citation status open. [S10]

## Sources

[Source bibliography and credits](../sources/wikitree-sourcer-record-and-reference-search.md).

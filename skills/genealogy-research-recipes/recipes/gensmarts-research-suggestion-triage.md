---
id: "gensmarts-research-suggestion-triage"
title: "Triage online and repository research suggestions from GenSmarts"
summary: "Read a local tree in GenSmarts and route its suggested records to a live database or a repository finding aid."
kind: "platform"
scope: {"platforms": ["GenSmarts"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "GENSMARTS-RESEARCH-SUGGESTION-TRIAGE-01", "text": "Treat the suggestion as a proposed search and keep it outside the evidence log until you locate a record."}]
handoff: ["gedcom-research-export", "evidence-proof-judgment"]
checked: "2026-12-11"
checked_basis: "read 2026-12-11"
capabilities: {"browse": ["public documentation, catalogues and historical sources"], "local_script": [], "extensions": [], "data_transfer": ["export", "third-party-tool"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 670}
---

# Triage online and repository research suggestions from GenSmarts

Use this for an existing GenSmarts installation and a specific unanswered question in the user’s tree. Treat the suggestion as a proposed search and keep it outside the evidence log until you locate a record.

## Choose a local input file

Open a supported desktop tree file locally in GenSmarts. Check the installed version against the developer’s supported file formats before relying on a program name alone [S2 @2026-12-11] [S3 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: export --> Names, dates, places and relationships in the user’s online tree, including any data about people who may be living, leave the tree service for a GEDCOM on the user’s own device.

According to the community author, use a GEDCOM when the tree lives solely online [S1† @2026-12-11]. Export a local GEDCOM from a tree the user controls, applying the [GEDCOM export and privacy instructions](gedcom-research-export.md), and open the file in GenSmarts with the network disconnected. Its desktop analysis can run offline [S2 @2026-12-11].

## Follow an online suggestion

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The subject’s name and any identifying dates, including any data about someone who may be living, go to the record provider opened by GenSmarts.

According to the community author, carry the online suggestion into the named database and search for the missing fact [S1† @2026-12-11]. Follow the suggestion’s online link only after checking the destination and being ready for GenSmarts to enter the subject’s name and submit the search automatically. If the link fails, use the database title and coverage from the suggestion to find its current catalogue entry [S2 @2026-12-11].

## Follow an offline suggestion

According to the community author, take the place and record type in an offline suggestion to the relevant repository [S1†]. Match the proposed date and jurisdiction to a finding aid before visiting. Record the series and any volume or call number you establish. The GenSmarts inventory includes both genealogy websites and library holdings [S2] [S3].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/gensmarts-research-suggestion-triage.md).

---
id: "swiss-historical-telephone-directory-recovery"
title: "Find a subscriber in historical Swiss telephone directories"
summary: "Find Swiss historical telephone listings by edition and use archive coverage to judge misses and recover addresses, occupations or birth surnames."
kind: "records"
scope: {"platforms": [], "tasks": ["historic.localsearch", "PTT Archive telephone directories"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "SWISS-HISTORICAL-TELEPHONE-DIRECTORY-RECOVERY-01", "text": "A directory miss leaves residence open."}]
handoff: ["city-directory-observation-workflow", "swiss-place-of-origin-record-recovery"]
checked: null
checked_basis: null
capabilities: {"browse": ["historic.localsearch and the PTT Archive"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Western Europe", "group": "France, Belgium, the Netherlands and Switzerland", "order": 1436}
---

# Find a subscriber in historical Swiss telephone directories

## Locate an edition

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The historical name and any entered place or date go to historic.localsearch. Answer the privacy gate in `SKILL.md` before proceeding.

According to the available CompGen excerpt, the project offers a historical search for 1880–1950 [S1† @2026-12-12]. Search a confirmed deceased subscriber by name in *historic.localsearch*. Check *Bestand* for the locality and year, the pages covered and whether the volume supports field search or only full text. If field search misses, try full text. Check the directory page before concluding that it omits the subscriber [S2 @2026-12-12] [S3 @2026-12-12].

## Read the listing and bound a miss

The 1880 Zürich list names subscribers without giving telephone numbers. Use the subscriber name and copy any address and occupation the entry supplies. In later editions, record a married woman’s birth surname if the listing gives it. A directory miss leaves residence open. Read the directory as a list of subscribers for that place and edition [S4].

For a year outside the online coverage, check the print series held by the PTT Archive. Use the actual edition label for the date. The archive describes its series as running through a final printed exemplar dated 2023 [S2 @2026-12-12] [S5 @2026-12-12].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/swiss-historical-telephone-directory-recovery.md).

---
id: "connecticut-genealogy-index-recovery"
title: "Find the right Connecticut vital-event index and record"
summary: "Use the Connecticut Genealogy Index for statewide births, marriages, civil unions and deaths, then route the underlying record by event and date."
kind: "records"
scope: {"platforms":[],"tasks":["Connecticut town vital records","Connecticut civil union index"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id":"CONNECTICUT-GENEALOGY-INDEX-RECOVERY-01","text":"Treat a hit as an index entry. Follow it to the record held by the issuing office."}]
handoff: ["us-vital-registration-coverage"]
checked: null
checked_basis: null
capabilities: {"browse":["Connecticut Genealogy Index and Connecticut State Library vital-record guides"],"local_script":[],"extensions":[],"data_transfer":["request","third-party-tool"],"contact":[]}
router: {"section": "United States", "group": "People, vital and church records", "order": 2744}
---

# Find the right Connecticut vital-event index and record

Treat a hit as an index entry. Follow it to the record held by the issuing office.

## Search the series that covers the event

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Connecticut Genealogy Index receives each searched person’s name and any dates or places entered. Clear the gate before searching with data about anyone who may be living.

According to Genealogy’s Star, start with the free [Connecticut Genealogy Index](https://www.connecticutgenealogy.org/) [S1† @2026-12-11] [S2 @2026-12-11] [S3 @2026-12-11]. Select the event type. Its posted statewide coverage lists births from July 1897 through 1917, marriages and deaths from mid-1897 through 2017, and statewide civil-union registration beginning in October 2005 [S2 @2026-12-11]. Enter the subject’s name in the index only after checking that the date and event fit. Earlier town entries and years outside the published span need a separate search [S2 @2026-12-11] [S4 @2026-12-11].

After a miss, use the place and a tight date range if the given name could be missing in pre-1925 data. For marriages and deaths from 1969 through 1979, try the recorded name prefix when a full given name misses. Reclaim The Records documents truncated given names in those years [S3 @2026-12-11].

## Carry the index hit to the original record

**Privacy gate:** <!-- privacy-gate: request --> A certificate request sends the named person’s event details and any required applicant identification or relationship proof to the town registrar or state vital-records office. Clear the record-request gate for everyone who may be living.

Record the event type, name as indexed, date and town. Check the State Library’s guide for the applicable town or state holding and access route. Request the certificate from the eligible office only after confirming the applicable access rules [S2 @2026-12-11] [S4 @2026-12-11].

## Handoffs

- [Audit the authorities and series searched](us-vital-registration-coverage.md)

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/connecticut-genealogy-index-recovery.md).

---
id: "gedminer-census-gap-audit"
title: "Audit census gaps with GEDminer"
summary: "Review tree completeness and errors, then turn suggested census gaps into a local research worklist."
kind: "platform"
scope: {"platforms": ["GEDminer"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "GEDMINER-CENSUS-GAP-AUDIT-01", "text": "Use a synthetic GEDCOM until every transfer from a real file is verified and cleared."}]
handoff: ["descendancy-gap-worklist", "evidence-proof-judgment"]
checked: "2026-12-20"
checked_basis: "Retrieved 2026-12-20"
capabilities: {"browse": ["public source guides and historical records"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "export"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 644}
---

# Audit census gaps with GEDminer

Use GEDminer to identify entries that need an evidence check and census years worth investigating.

## Start with a synthetic file

Use a synthetic GEDCOM until every transfer from a real file is verified and cleared. In the privacy policy and guide retrieved December 20, 2026, GEDminer says the original GEDCOM is parsed in the browser. Tree Health automatically sends four health percentages, individual and family counts, a tree fingerprint derived locally from hashed identity signals, and rate-limiting information even when signed out. The policy describes contributions as privacy-preserving rather than proven anonymous. It also says signed-out place lookups transmit normalized place text to its own place database, with street-level details removed, and return a standardized name and coordinates. External map-tile providers can receive the visible area coordinates and connection information. Before any real file is opened, verify the scope, recipients and retention of every such transfer, including automatic contributions, signed-out lookups, map tiles and sanitized error reporting. [S1 @2026-12-20] [S2 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Review the entire synthetic `.ged`, including its filename, metadata and record fields, before opening it in GEDminer’s signed-out browser analyzer. Include derived place fields and any Tree Health percentages, counts and fingerprint in the transfer review. Use invented data throughout. Before any identifying data is submitted, verify the exact service destination, recipients, access and return scope, clear all identifying data for those recipients, and separately obtain any required living-person permission. Keep real files local while any part of that check is unresolved. Include all normalized place text, the visible map area, connection information, fingerprint, rate-limit identifier and error reporting in the check. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

GEDminer documents guest access. On the analyzer page, stay signed out, select **Upload GEDCOM file** and open the synthetic `.ged`. Check whether **Overview** and **Census Toolbox** both open in that session. If the flow stops, record the last page you reached. [S3 @2026-12-20] [S4 @2026-12-20] [S5 @2026-12-20]

For a one-session review, stay signed out. In **Settings**, check **Remember anonymous changes** and leave it off for session-only notes and dismissals. GEDminer’s privacy documentation retrieved December 20, 2026 says enabling it keeps those changes in that browser, basic preferences such as theme can persist either way, and closing the signed-out tab or browser clears the parsed tree from memory. [S1 @2026-12-20] [S2 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before any account storage begins, review the entire GEDCOM and the complete parsed analysis, including every name, date, place, family relationship and associated metadata that would be sent. Verify the exact GEDminer account and managed storage destination, effective recipients and access, what the account can retrieve, and retention. Obtain the user’s authorization and clear all identifying data for that scope before submission, with any required living-person permission as an additional condition. Keep the analysis local if any part is unresolved. Clear shared gazetteer contributions, place memberships, all automatic metrics, map and error exchanges as well as account storage. Verify the registration flow before it starts and do not register or save while any permission or return scope remains unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Leave account registration and saving off by default. The guide retrieved December 20, 2026 describes a save you choose, while the privacy policy describes cloud storage in terms of registration. The policy also describes signed-in contributions of normalized place names to a shared gazetteer. Account deletion removes account-linked place memberships, while the shared names remain. The policy describes the Tree Health score row as retained until the scores have been unchanged for 12 months and separate rate-limit records as deleted after two days. Before registering or saving, verify exactly when each transfer begins, what deleting an analysis removes, and the continued retention of shared contributions. If the user specifically approves that exact account and all transfers are cleared, save the parsed analysis to the approved account. [S1 @2026-12-20] [S2 @2026-12-20]

## Review the findings before editing

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before opening a real export, verify the exact signed-out GEDminer session, full content and filename of the approved GEDCOM, normalized places, automatic metrics, fingerprint, map tile and error reporting exchanges, all recipients, access, return scope and retention. Clear every identifying detail for each destination and obtain required living-person permission separately. Obtain the user’s specific authorization for this exact file and these transfers. Keep the real file local if any condition remains unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before opening.

After clearing that checkpoint, open the approved real GEDCOM export in the verified signed-out analyzer. Verify that the displayed tree matches the intended export. If clearance is incomplete, stop at the synthetic demonstration.

Read **Overview** for tree-wide completeness indicators and potential issues. Use the birth-year chart to find periods with few recorded births. Check the underlying entries before treating a dip as a research gap. [S4 @2026-12-20]

In one April 2026 analysis, sourcing and citations were 98–99%, completeness was 73%, and the overall score was 88.79%. The writer expected lower completeness because crucial dates were missing. If your results show a similar pattern, inspect known gaps in date fields. [S6]

An April 2026 walkthrough reports that selecting an issue in **Overview** revealed more detail. If your session offers that control, use the explanation to identify the entry and evidence to check. [S6]

For record-level review, open **Integrity → Errors** and read the named person, problem and any conflicting values. For a birth shown after death, reconcile both dates against their sources before changing either. For a marriage flagged under age 16, check the records and retain the age if supported. Treat an **Info** item as a lead to investigate a missing field. [S7 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: export --> Before exporting, confirm the exact records, names, dates, places, relationships, notes, sources and metadata included in the export and the destination file in a private folder on the user’s device that is not synced, shared or included in any off-device backup. Clear all identifying data for that local export and obtain any required living-person permission separately. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Clear each new analysis separately. Review the entire fresh `.ged`, its filename and metadata, any derived place fields, and Tree Health percentages, counts and fingerprint. Verify each transfer, the exact GEDminer service destination and signed-out access, the recipients, return scope and retention. Confirm the user authorizes the transfer and clear all identifying data before submission. Obtain any required living-person permission separately. Keep the export local while any part is unresolved. Include normalized place lookups, external map tiles, rate-limiting identifiers and error reporting; use a synthetic file while any actual transfer is unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

GEDminer describes its analyzer as read-only for the input file. Find the flagged entry in your genealogy editor and check its evidence. Apply a supported correction only after the user authorizes the exact edit, and only in a local tree that is not synced or shared. If your usual tree is online or synced, record the proposed correction locally. Making it there is a separate step that needs its own privacy clearance. Export a fresh GEDCOM to a local file. After clearing every new transfer in the signed-out flow, open the fresh export in the signed-out GEDminer analyzer and check the same finding again. [S3] [S7] [S1] [S2]

## Build a census worklist

With the analysis open, choose **Discovery → Census Toolbox**. Copy the suggested census years, names, age ranges and locations into a local worklist. [S5 @2026-12-20]

GEDminer lists the UK, Ireland, the USA and Canada for its census and BMD gap tools. The publisher’s country list leaves year, jurisdiction and schedule coverage to be checked. [S3 @2026-12-20]

For each lead, check whether the person was eligible to appear, then confirm the jurisdiction, census year, schedule and surviving holdings before choosing a collection. If the toolbox gives no suggestion, keep the question open until you establish the relevant coverage. [S5] [S3]

## Sources

[Source bibliography and credits](../sources/gedminer-census-gap-audit.md).

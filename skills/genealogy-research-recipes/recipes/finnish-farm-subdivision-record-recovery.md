---
id: "finnish-farm-subdivision-record-recovery"
title: "Recover Finnish farm subdivision minutes under the parent holding"
summary: "Find the survey map and minutes behind a named Finnish farm share and separate the recorded subdivision from any earlier inheritance division."
kind: "records"
scope: {"platforms": [], "tasks": ["Maanmittaushallituksen uudistusarkisto", "halkominen", "lohkominen"]}
privacy: "none"
gates: []
guardrails: [{"id": "FINNISH-FARM-SUBDIVISION-RECORD-RECOVERY-01", "text": "A missing share name in the survey index leaves the subdivision unresolved."}]
handoff: ["historical-place-name-resolution", "scandinavian-parish-record-recovery", "historical-map-record-recovery"]
checked: null
checked_basis: null
capabilities: {"browse": ["Finnish parish images and historical survey records"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Nordic countries", "group": "Finland: farms, property and trades", "order": 2370}
---

# Recover Finnish farm subdivision minutes under the parent holding

Use this recipe when a historical Finnish source names part of a farm and you need the recorded land division and the parties it affected.

## Find the parent holding and case

Check the communion books for the share under its parent holding. Copy the share name and any manttaali figure with the page and register span. Keep the manttaali figure separate from any ownership fraction stated in a division document [S1].

In Astia, browse *Maanmittaushallituksen uudistusarkisto* → *Uudistuskartat ja -asiakirjat* by historical province, municipality and village. A missing share name in the survey index leaves the subdivision unresolved. Check the land register by village and parent holding, then browse the parent holding’s survey map and associated papers for the division minutes [S1 @2026-11-22], [S2 @2026-11-22], [S3 @2026-11-22], [S4 @2026-11-22].

Kyläkoski reports following Kokemäki to the papers for its parent holding at `A25:1/61-65 Alahonkajoki, N:o 13 Ristiluoma`, where a copy of the minutes accompanied the map [S1].

## Separate the division events

When a poll-tax roll (*henkikirja*) lists shares of a farm separately, compare the entries with an *isojako* survey description (*tilusselitys*) from the same period [S6], [S7]. Check for the farm under its attested names in any neighboring village’s survey that covers it [S6]. Record the roll’s shares separately from the survey’s treatment of the holding. If the description lists one holding and expressly says it required no action, limit that finding to the proceeding. Date a formal subdivision from the records of that division [S6], [S2].

If the survey minutes recite an earlier inheritance division, extract its date, parties and fractions received or retained. Keep the recited event separate from the date, parties and parcel identifiers of the survey proceeding. Record whether you inspected a copy or the original minutes [S1], [S2], [S3].

## Read the division book

If an *isojako* map shows a village lot without internal plot boundaries, look for individual allocations in the accompanying division book (*jakokirja*) [S2], [S5]. Check the book for a relocation entry and plot sizes. If both are missing, record those gaps and leave the effect of the division on the village plots unresolved [S5].

Record which allocation figures cover the plot alone and which include a cabbage garden. Keep the combined totals separate from plot-only figures when comparing plot sizes. Leave the unit and what it measures unresolved unless the record establishes them [S5].

Estimate an allocation’s area only after establishing that the book’s figures are proportional to area and that the full set of allocations covers the same ground as the mapped village lot, including any gardens counted in the book. Divide the allocation’s figure by the sum of those figures and multiply by the mapped area. Mark the result as a map-based estimate [S5].

## Handoffs

- [Resolve same-named historical places](historical-place-name-resolution.md)
- [Reconstruct the parish household by farm](scandinavian-parish-record-recovery.md)
- [Read and date the survey map](historical-map-record-recovery.md)

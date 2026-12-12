---
id: "sound-toll-captain-voyage-recovery"
title: "Recover a merchant captain's voyage in the Sound Toll Registers"
summary: "Use Sound Toll passages and port notices to trace a merchant captain without treating a register miss as a missing Baltic voyage."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "SOUND-TOLL-CAPTAIN-VOYAGE-RECOVERY-01", "text": "A voyage entirely within the Baltic need not appear in the Sound Toll Registers."}]
handoff: ["swedish-military-record-routing", "historical-newspaper-section-search", "posttidningar-issue-recovery", "archival-image-coverage-verification"]
checked: null
checked_basis: null
capabilities: {"browse": ["historical record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Nordic countries", "group": "Denmark, Norway, Sweden and Iceland", "order": 1940}
---

# Recover a merchant captain's voyage in the Sound Toll Registers

Use when a merchant captain turns up in a parish source, port notice or newspaper item and you need to check a proposed voyage. For a military sailor, use [Swedish military records](swedish-military-record-routing.md).

## Decide whether the passage belongs in the toll accounts

Read *coopvardiekapten* as a merchant captain in the cited Swedish usage. Copy the name as printed, departure and destination ports and the best-supported date window. Before searching, decide whether the route calls for passage through the Sound between Denmark and Sweden [S1], [S2], [S3], [S4].

A voyage entirely within the Baltic need not appear in the Sound Toll Registers. The surviving toll accounts span 1497–1857 with earlier gaps. Keep an in-Baltic voyage in scope for port records and shipping notices even if no toll entry was found [S1], [S2].

## Look up a candidate passage

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The voyage query sends a deceased captain's name and any date or port terms to the Sound Toll Registers Online service. Apply the privacy gate in `SKILL.md` before submitting the search.

From the Groningen dataset description follow the link to Sound Toll Registers Online. Use Database 1 for years before 1634 and Database 2 from 1634 onward. Have the user verify which search entry point opens. Search by the historical captain's name where supported. Compare candidate passages by captain, ports and direction. Follow the register reference before relying on a detail from the database reconstruction [S1 @2026-11-22], [S2 @2026-11-22], [S3 @2026-11-22].

After matching the outward passage, look for a later passage by the same captain from the same departure port [S16]. If the original entry confirms the captain sailed from that port, record that he was back there by the later Sound passage date. Leave the exact return and sailing dates open unless a source dates them [S17]. For a Finnish crew member, check a reported desertion in the [sailors’ house records](finnish-sailors-house-record-recovery.md) [S18].

## Check newspaper ports and dates

Look for arrivals and departures under each likely port and compare the stated cargo, origin or destination when given. Keep the issue date separate from the sailing or arrival date. Carry same-name captains as alternatives until the route or other records support the match [S1].

When scanning shipping notices for a captain, look for initials and abbreviated given names alongside full names. Keep the printed name form and any vessel name with each dated entry [S12], [S13], [S14].

Read the verb in the shipping notice. Record an arrival as a reported arrival. Enter loading for a destination or waiting for cargo or passengers as preparations. Leave the departure date open until a source dates the sailing [S12], [S14].

When a death notice names a candidate merchant, check the death against the parish death and burial register. Compare the death date with the activity dated in the shipping notices. Exclude that candidate from later movements and leave earlier notices open if they still fit more than one person [S12], [S15].

For voyages to or from Turku (Åbo) in 1761–1762, browse the local shipping roundups in *Inrikes Tidningar*. Start under *Sjöfarande* where that heading appears [S1], [S10].

For a mid-eighteenth-century Finnish captain's arrival abroad, browse the foreign dispatches in *Posttidningar*. Include dispatches relayed through another port and record the dateline's place and date separately from the reported arrival [S1], [S11].

When a toll search misses a Finland–Copenhagen voyage from 1759 through the end of the eighteenth century, browse *Adresse-Avisen* and *Berlingske Tidende* by issue date in Mediestream [S6 @2026-12-12], [S7 @2026-12-12].

In *Adresse-Avisen*, check beyond the shipping notices for reports of the shipmaster's death and advertisements offering the vessel for sale, as in the examples reported in Kyläkoski's post excerpt [S5†], [S8], [S9]. Record the proposed sale and leave the outcome open [S8].

## Return

Give the vessel or captain lead, route, date range, the database or newspaper runs inspected, and any passage or original-register locator.

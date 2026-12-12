---
id: "gnd-person-place-authority-research"
title: "Trace a historical person or place through GND authority records"
summary: "Use DNB and GND Explorer to resolve a historical namesake and follow documented person, place and occupation links."
kind: "platform"
scope: {"platforms":["Deutsche Nationalbibliothek catalogue","GND Explorer"],"tasks":[]}
privacy: "none"
gates: []
guardrails: [{"id":"GND-PERSON-PLACE-AUTHORITY-RESEARCH-01","text":"Keep an absent family link unresolved."}]
handoff: ["historical-place-name-resolution","evidence-proof-judgment"]
checked: "2026-12-11"
checked_basis: "read on 2026-12-11"
capabilities: {"browse":["public catalogues, guides and historical records"],"local_script":[],"extensions":[],"data_transfer":[],"contact":[]}
router: {"section": "Western Europe", "group": "Germany", "order": 1338}
---

# Trace a historical person or place through GND authority records

Use this workflow for historical people, especially a writer or professional who may have an authority record, or for a historical place with several possible namesakes.

## Start with the person's authority record

Search the Deutsche Nationalbibliothek catalogue for the person, then open the linked GND authority record or find the candidate directly in GND Explorer. Record the GND identifier, preferred and variant names, life dates, occupations and cited sources. Compare those fields across same-name candidates before choosing one. [S1 @2026-12-11] [S2 @2026-12-11]

## Read the type of link before following it

Open the person or place in GND Explorer and expand the network around the documented link. For a person, inspect links to places and occupations. For a place, keep birth, death and activity connections in separate groups. Narrow the view again if expansion mixes unrelated branches. [S1 @2026-12-11] [S2 @2026-12-11]

Keep an absent family link unresolved. Check the DNB catalogue and the GND record's cited sources for other relationships. Use the underlying evidence to decide whether the relationship holds. [S1] [S2]

## Return packet

Return the selected GND identifier, alternate candidates, typed links and source leads. Carry unresolved place names to [historical place-name resolution](historical-place-name-resolution.md).

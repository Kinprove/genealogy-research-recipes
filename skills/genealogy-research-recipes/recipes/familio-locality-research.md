---
id: "familio-locality-research"
title: "Trace a historical settlement in Familio Places"
summary: "Use a Familio settlement page to find historical record leads and submit evidence for a missing mapped locality."
kind: "platform"
scope: {"platforms": ["familio"], "tasks": ["Находки", "Источники", "#хочуНП"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "FAMILIO-LOCALITY-RESEARCH-01", "text": "A surname or profile missing from the page leaves residence and family relationships open."}]
handoff: ["historical-place-name-resolution", "russian-orthodox-metrical-book-recovery"]
checked: "2026-12-12"
checked_basis: "read 2026-12-12"
capabilities: {"browse": ["familio", "historical maps"], "local_script": [], "extensions": [], "data_transfer": ["link", "publish"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 658}
---

# Trace a historical settlement in Familio Places

## Match the historical settlement

Search **Места** for the place name. Put the candidate district, uezd or volost in **Где искать**. Compare the place page's dated administrative entries with the jurisdiction in the historical record before selecting a same-named settlement [S2 @2026-12-12] [S3 @2026-12-12].

## Follow the locality's record leads

Read **Находки** for references to documents and contributed indexes that mention the place. Open a relevant index and carry its underlying source locator into the record search. A hit establishes what the linked index covers [S3 @2026-12-12] [S4 @2026-12-12].

Check **Источники** for archival references attached to the locality. Where it lists an archival case, record the fond, inventory and file numbers where given. Check the original description and the entry for the settlement and period [S3 @2026-12-12] [S5 @2026-12-12].

## Read contributed surnames and people

Check **Фамилии** for surnames contributed for the locality and **Люди** for linked historical profiles. Open a relevant profile and identify the event that links it to the place. A surname or profile missing from the page leaves residence and family relationships open. Follow the [Living people rule](../SKILL.md#living-people) for anyone who may be living [S2 @2026-12-12] [S3 @2026-12-12] [S5 @2026-12-12] [S6 @2026-12-12].

## Link a documented event

**Privacy gate:** <!-- privacy-gate: link --> The profile's identity, event and locality go to Familio. The link can disclose the person and their associations to users who can see the profile. Check visibility and clear the privacy gate in `SKILL.md` before saving a link that may identify a living person.

Use the locality's **Люди** tab to attach an existing profile for a documented event, or create the profile in **Древо** and link that event to the settlement. Keep the event type and its source when you make the link [S6 @2026-12-12].

## Submit a missing settlement

**Privacy gate:** <!-- privacy-gate: publish --> The historical place names, coordinates and public source references go to the Familio chat and its members. Check what the sender's account shows and keep living people's details, family notes and private addresses out of the message. Clear the privacy gate in `SKILL.md` before posting.

According to the community author's advice, use a historical map to locate the missing settlement and include the specific map link with the name variants and coordinates [S1† @2026-12-12]. After checking for the place under its alternative names, post **#хочуНП** in a chat from Familio's Help directory. Give the historical names and jurisdiction, the latitude and longitude, and the map and public references that establish the identification. Check the resulting place page before using it as a locator [S2 @2026-12-12] [S7 @2026-12-12].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/familio-locality-research.md).

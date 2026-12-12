---
id: "wikitree-plus-profile-search"
title: "Build and audit a WikiTree+ profile search"
summary: "Use WikiTree+ field searches and unconnected reports to build a historical profile worklist and check gaps in the indexed result."
kind: "platform"
scope: {"platforms": ["WikiTree", "WikiTree+"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "WIKITREE-PLUS-PROFILE-SEARCH-01", "text": "A WikiTree+ result describes indexed profile data and needs a check against the live profile."}]
handoff: ["evidence-proof-judgment"]
checked: "2026-12-09"
checked_basis: "Read on 2026-12-09"
capabilities: {"browse": ["WikiTree", "WikiTree+"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "publish"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "WikiTree and Geni", "order": 570}
---

# Build and audit a WikiTree+ profile search

## Build the query from the relevant event fields

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A profile query sends the entered names, profile identifiers and event or locality terms to WikiTree+. Apply the [privacy gate](../SKILL.md#privacy-gate) before submitting case data.

A WikiTree+ result describes indexed profile data and needs a check against the live profile. If an unqualified surname and locality search finds candidates, examine which event field supplies the place. Build a query with the birth or death field that matches the question. Once the checkpoint is clear, submit the field-specific query to WikiTree+. The published Cornwall worklists show field-qualified birth and death locations [S1 @2026-12-09].

For births in Cornwall, the published worklist pairs `birthregion=Cornwall` with `birthcountry=England`. Pair a subdivision with its country if several places share the name. Use the event that the subdivision describes and check the wording on a sample of the underlying profiles [S1 @2026-12-09].

When both a birthplace and a place of death define the question, preserve their separate conditions in the same query. The Cornwall worklist combines birth conditions with a `deathcountry` condition and uses individual `not deathcountry` terms to separate broad United Kingdom wording from named constituent countries. Check how a blank or broad death location affects a candidate before interpreting the subset [S1 @2026-12-09].

## Check index coverage and search a Connect-a-Thon cohort

For a missing recent profile, compare its creation date with the database dump date shown below the search log. If the dump predates creation, record the miss as a coverage gap. Treat an event window that extends past the dump as incompletely covered [S9 @2026-12-11]. According to the January 2024 livecast excerpt, the upcoming release would omit late-event additions, and a separate event search was planned [S8† @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> WikiTree+ receives the public event token and any names or profile identifiers entered for people in the case. Apply the [privacy gate](../SKILL.md#privacy-gate) before submitting case data.

When a Connect-a-Thon has a prepared profile list, use that list to define the cohort. Once the checkpoint is clear, submit the prepared event query in **Text search** using its `profilelist` term, such as `profilelist="ConnectAThon\202401"` for January 2024. For surname counts by last name at birth, choose `LNAB` in the **Group** field below the results. Record any grouping-limit notice alongside the counts [S9 @2026-12-11].

## Find a WikiTree Challenge profile for parentage research

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The prepared link sends WikiTree+ the public challenge cohort token and missing-parent filter. Keep names and profile identifiers for people in the case out of the query.

According to the kick-off presenter, the prepared no-parents query gives participants a starting point [S10† @2026-12-12]. If the active challenge’s free-space page offers the query under **Resources**, open the prepared challenge query once the checkpoint is clear. Keep the challenge’s profile list and `noparents` together to limit the worklist to profiles in that cohort with neither parent linked in the index [S9 @2026-12-12]. Choose a deceased candidate for parentage research and confirm the missing links on the live profile.

## Identify the unconnected group to investigate

Open the unconnected report for the research locality and record its visible issue date or update notice and the linked tree token. The project guidance explains that a locality report can include a branch on the strength of a member’s reported birth or death there. Identify the event and person that supply the locality. Check candidate relationship links on live profiles and use [the proof workflow](evidence-proof-judgment.md) to evaluate an independently documented connection [S2 @2026-12-09] [S3 @2026-12-09].

For research scoped to the U.S. Black Heritage Project, use the `USBH` entry in the WikiTree+ unconnected-report index. Select the appropriate report in that folder and record its scope before using it as a worklist [S4 @2026-12-09].

To connect a notable, use the [Unconnected Notables worklist](https://www.wikitree.com/wiki/Space:Notables_Project_Unconnected_Profiles) listed on Notables Misc Project [S6 @2026-12-11], following the approach reported in the supplied livecast excerpt [S5† @2026-12-11]. Verify the candidate’s connection status on the live profile.

**Privacy gate:** <!-- privacy-gate: publish --> WikiTree and viewers allowed by the profile settings receive the deceased relatives’ names, dates, places, source citations and proposed relationship links. Those links may disclose family connections of living people. Apply the [privacy gate](../SKILL.md#privacy-gate) before publishing.

Trace a documented path from a deceased relative in the unconnected branch to a profile already connected to the Global Tree. Check which relatives on the path already have profiles and leave unsupported relationships unresolved. Once the checkpoint is clear and the user approves the edit, publish sourced WikiTree profiles for the missing deceased relatives with their documented relationship links along that path [S7].

## Inspect the group before refining a locality

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A branch search sends the report’s tree token and any entered event or locality terms to WikiTree+. Apply the [privacy gate](../SKILL.md#privacy-gate) before submitting case data.

Once the checkpoint is clear, open the report’s linked tree search using its current token. Start with the unqualified group and compare its birth and death fields before narrowing to an event or locality. Inspect blank or broad locations before treating a restricted result as the entire branch. Retrieve the token from the current report when returning to an older worklist [S2 @2026-12-09].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/wikitree-plus-profile-search.md).

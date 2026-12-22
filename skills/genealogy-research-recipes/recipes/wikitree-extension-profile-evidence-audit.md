---
id: "wikitree-extension-profile-evidence-audit"
title: "Audit WikiTree profile evidence with the browser extension"
summary: "Trace incoming links, compare family timelines and check profile citations using the WikiTree Browser Extension."
kind: "platform"
scope: {"platforms": ["WikiTree", "WikiTree Browser Extension"], "tasks": ["Source Previews", "What Links Here", "Auto Bio"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "WIKITREE-EXTENSION-PROFILE-EVIDENCE-AUDIT-01", "text": "Treat extension output as a view of the profile and a lead to the sources."}]
handoff: ["source-citation", "evidence-proof-judgment"]
checked: "2026-12-09"
checked_basis: "Read on 2026-12-09"
capabilities: {"browse": ["historical WikiTree profiles and their sources"], "local_script": [], "extensions": ["WikiTree Browser Extension"], "data_transfer": ["third-party-tool", "publish"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "WikiTree and Geni", "order": 540}
---

# Audit WikiTree profile evidence with the browser extension

## Read a citation beside its statement

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The WikiTree Browser Extension can access the open profile biography, cited details and linked profile identifiers. Apply the [privacy gate](../SKILL.md#privacy-gate) before opening a historical profile with the extension enabled.

Treat extension output as a view of the profile and a lead to the sources. Enable **Source Previews** and hover over the inline reference number to read its citation [S1 @2026-12-09]. Open the cited record and check whether it supports the statement next to the reference.

## Verify a connection path

Before relying on a connection path already displayed, check a reliable source for each relationship along it. Leave a step open if either person's identity or the stated relationship remains uncertain. Keep the path open until every step is verified. [S6]

## Trace incoming references

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The WikiTree Browser Extension uses the selected profile identifier to look up incoming profile and page links. Apply the [privacy gate](../SKILL.md#privacy-gate) before using this feature.

With **What Links Here** enabled, open it from the profile's **Find** menu or its optional section. Check which linked profiles and Free-Space pages mention the person, and record the relevant page and context [S2 @2026-12-09].

## Compare the family chronology

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The WikiTree Browser Extension can read event and relationship fields for the subject and immediate family. Apply the [privacy gate](../SKILL.md#privacy-gate) before using this feature.

Open **Family Timeline** below the profile tabs to compare the subject's events with births, marriages and deaths in the immediate family [S3 @2026-12-09]. If two researchers see different layouts, compare which optional extension features each has enabled [S1 @2026-12-09]. Verify a consequential date from the cited record.

## Check a generated statement against its citation

According to the presenters in the available excerpt, the feature can produce generated text pairing a birth statement with a census citation [S4† @2026-12-09]. In an existing **Auto Bio** draft, check whether the cited census states a birth date or gives an age used to infer a year. Keep your correction in research notes while you verify the source.

## Verify a citation from a relative's profile

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The WikiTree Browser Extension can read the chosen relative’s profile identifier and source details. Apply the [privacy gate](../SKILL.md#privacy-gate) before using this feature.

When a relative's citation appears in **Shareable Sources**, open the underlying record and check that it names or otherwise identifies the target person before reusing the reference in local notes. The extension's family selector displays source information from the chosen relative [S5 @2026-12-09].

## Check the view before screen sharing

**Privacy gate:** <!-- privacy-gate: publish --> Verify who can see the Google Meet presentation and exactly what the selected tab, window or screen will show, including the subject's and relatives' visible names, dates, places, relationships, profile identifiers and citation details. Clear all identifying details for everyone in the meeting and separately obtain permission for any details that identify someone who may be living. Keep the audit in your own view if you cannot verify the audience, visible contents, access or permissions. Restrict admission or pause sharing before admitting new attendees and clear the whole visible view for the new audience before resuming. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

If host or administrator controls disable sharing in Google Meet, keep the audit in your own view. After clearing the checkpoint and confirming the host permits presentation, share the cleared tab, window or screen in Google Meet. Keep any additional field outside the shared view until it clears the same check for everyone currently in the meeting. Prevent new attendees from joining while sharing, or pause sharing before admitting them. Recheck the entire visible view and all permissions for the expanded audience before resuming. [S7 @2026-12-20]

## Sources

[Source bibliography and credits](../sources/wikitree-extension-profile-evidence-audit.md).

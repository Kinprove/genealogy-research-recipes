---
id: "translocalis-newspaper-letter-recovery"
title: "Find Finnish newspaper letters by signature, author and place"
summary: "Recover attributed, unsigned and reprinted Finnish newspaper letters using Translocalis signature, author and sending-locality metadata."
kind: "records"
scope: {"platforms": [], "tasks": ["Translocalis clippings", "paikalliskirjeet", "Finnish reader letters"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "TRANSLOCALIS-NEWSPAPER-LETTER-RECOVERY-01", "text": "A signature search alone cannot close an inventory of a writer’s letters."}]
handoff: ["historical-newspaper-section-search", "evidence-proof-judgment"]
checked: null
checked_basis: null
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "export"], "contact": []}
router: {"section": "Nordic countries", "group": "Finland: newspapers, letters and folklore", "order": 2520}
---

# Find Finnish newspaper letters by signature, author and place

Use this recipe to find a letter printed in the nineteenth-century Finnish-language press or to test
an attribution or suspected reprint. For an article outside the project’s scope, use [newspaper
section search](historical-newspaper-section-search.md).

## Search signature and author separately

Start with the National Library of Finland’s [Translocalis
collection](https://digi.kansalliskirjasto.fi/collections?id=742). Use it for local readers’ letters
in the Finnish-language press through 1885 [S2 @2026-11-22], [S3 @2026-11-22], [S4 @2026-11-22].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The signature and author searches send the identifying terms you enter to the Digi Translocalis collection. Apply the privacy gate in the skill instructions before submitting a signature, name or other identifying term.

In the collection keywords, search `translocalis_104` for the printed signature, including an
initialled form or pseudonym. Run a separate `translocalis_105` search for the attributed writer’s
name. In a general clipping keyword list, use the Translocalis field code to identify the matching
metadata rather than reading a similarly worded keyword from another collection as a Translocalis
attribution [S3 @2026-11-22], [S4 @2026-11-22].

When you know only the printed pseudonym, open the Translocalis clipping that matches the letter
and read its `translocalis_105` author keyword if present [S3 @2026-12-12], [S4 @2026-12-12],
as in the attribution reported by Kaisa Kyläkoski [S9† @2026-12-12].

A signature search alone cannot close an inventory of a writer’s letters. Compare the abbreviated
signature and the reported locality with the proposed writer’s names and known locality. Record the
catalogue attribution as a lead and keep the identification provisional while corroboration is
missing. According to the community author, the attributed-name field recovered letters whose
signatures omitted the full surname [S1†].

## Look for reprints and unsigned versions

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The full-text fallback sends the chosen excerpt from the letter to Digi. Check the phrase for identifying or private details before submitting it. Prefer a distinctive non-identifying phrase and apply the privacy gate in the skill instructions before submitting any identifying text.

Read *toisinto* as a reprint. If the author keyword misses, search Digi’s newspaper text for a
distinctive phrase from the letter, then compare wording and publication dates across newspapers [S2],
[S3]. According to the community author, a reprint found by word search had no author metadata [S1†].

Browse the Translocalis sending-locality keyword (`translocalis_101`) for unsigned versions and
reprints. For a place in Finland, start with the project’s 1860 municipality label. Try the 1885 label
under `translocalis_102` if the municipality changed [S4 @2026-11-22].

On a known Digi issue page, turn on **Korosta leikkeet** and check whether the letter itself is
highlighted. Verify the collection on a matching clipping before counting it as Translocalis coverage
[S4 @2026-11-22], [S5 @2026-11-22]. According to the community author, a known letter had no
highlighting in the 2023 interface [S1† @2026-11-22]. Check the issue in the current viewer and keep
the letter in the research even if no Translocalis clipping is visible.

## Group contributors by sending locality

**Privacy gate:** <!-- privacy-gate: export --> The download copies the selected historical letters’ clipping rows, including any indexed signatures and author names, from Digi to the user’s device. Apply the privacy gate in the skill instructions before downloading and keep the spreadsheet and working copy on that device under its retention rule.

To look for recurring contributors, check your Translocalis locality results for the spreadsheet
export documented in the collection guide. If available, download the locality results to the
user’s device [S4 @2026-12-12].

If the export bundles keywords into one column, use Find and Replace in a working copy to remove
only the leading locality tags shared by the rows. Sort the rows by the cleaned keyword column to
group recurring signatures and inspect the author information attached to them [S10]. Use the
groupings as leads for checking individual clippings.

## Record the issue and clipping credits

Return the issue date, title, page and clipping locator for each printing, with its literal signature,
who supplied any author attribution and the evidence linking the printings. Keep a recorded reprint
distinct from independent reporting.

When citing a Translocalis clipping’s descriptive metadata, treat Heikki Kokko’s name in the 2023
clipping citation example as project credit [S4]. Research assistants entered descriptive metadata
for the project [S7], [S8]. Leave the individual contributor unidentified unless a source documents
who entered that clipping’s metadata. In your local citation, follow Kaisa Kyläkoski’s suggestion to
credit Kokko and the working group together [S6].

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/translocalis-newspaper-letter-recovery.md).

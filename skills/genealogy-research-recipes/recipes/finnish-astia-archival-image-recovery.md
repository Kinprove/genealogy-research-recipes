---
id: "finnish-astia-archival-image-recovery"
title: "Recover a Finnish archival image through Astia and Digihakemisto"
summary: "Find a Finnish register image after an Astia miss by checking the series tree, contributor indexes and item access separately."
kind: "platform"
scope: {"platforms":["Astia","Digihakemisto"],"tasks":["repair a Finnish Digital Archive locator","find an unindexed henkikirja volume"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id":"FINNISH-ASTIA-ARCHIVAL-IMAGE-RECOVERY-01","text":"An empty search leaves the volume unresolved. Check the series, index coverage and image access separately."}]
handoff: ["archival-image-coverage-verification","scandinavian-parish-record-recovery"]
checked: "2026-11-22"
checked_basis: "read 2026-11-22"
capabilities: {"browse":["record catalogues and original images"],"local_script":[],"extensions":[],"data_transfer":["third-party-tool"],"contact":["contact"]}
router: {"section": "Nordic countries", "group": "Finland: archives, parishes and population", "order": 2050}
---

# Recover a Finnish archival image through Astia and Digihakemisto

Use this recipe for a known Finnish locality, court, parish, military unit or archive when
a catalogue search, contributor index or old bookmark fails to reach a historical record image.
Use public catalogue terms and deceased subjects in the open searches. Keep any living
person's details local until the privacy gate for the service has been answered.

An empty search leaves the volume unresolved. Check the series, index coverage and image access separately.

## Contents

- Browse the creator and series
- Search the contributor index and browse the volumes
- Verify the image and repair an old link
- Check restricted search visibility
- Report image and access problems
- Return

## Browse the creator and series

In Astia, open **Selaa aineistoja** and find the archive under the first letter of its
catalogue name. Use the browser's Find within that list, then open the series and the
unit for the target year. Check the unit card's description and open **Tarkastele
digitaalisena** when offered. Search the card metadata by creator, record type and
year, using the catalogue wording or a truncated stem if the exact term fails
[S1 @2026-11-22] [S2 @2026-11-22] [S3 @2026-11-22] [S8 @2026-11-22].

If a search limited to digital material misses the target, remove the digital restriction,
find the series and check the item card for a digital view. A researcher reported
recovering the digitized Narva court books in 2022 by removing this filter. Check the same
filter and item in your own session before drawing a coverage conclusion
[S3 @2026-11-22] [S4 @2026-11-22].

If an Astia parish-register entry has no digital view, check **Liittyvät toimijat**
for the **Arkistonmuodostaja** (archive creator) [S15 @2026-12-11]. Browse that
creator's series by parish, register type and years. Check the candidate's digital
view even if its *signum* differs, and verify the locality and years on the images
before planning a reading-room visit [S16 @2026-12-11].

According to Kyläkoski's August 2024 example, look for Kuopio's city-parish
*I Aa:1 Rippikirja (1780–1785)* through *Kuopion maa- ja kaupunkiseurakunta*
[S14† @2026-12-11] and check the digitized *Rippikirja (1780–1785)* that Finna
lists under that creator's archive [S16 @2026-12-11].

## Search the contributor index and browse the volumes

Use Digihakemisto's text search for a surname, place or property in the contributed page
descriptions. Search within the known archive when possible. For an estate inventory,
start with the surname in the court's archive. For a poll-tax roll, try the place or
property and collect the candidate volume locators. If the index misses, use the archive
tree and browse the volume at the village, property or street block. Check the applicable
contributor indexes for the settlement register (SAY), court books and poll-tax rolls
before turning to the volumes themselves [S3 @2026-11-22] [S4 @2026-11-22] [S5 @2026-11-22]
[S6 @2026-11-22] [S13 @2026-11-22].

For the Kokemäki settlement register (SAY), use Digihakemisto's dated catalogue rows
when Astia's unit labels leave the years unclear, following Kyläkoski's suggested
shortcut [S35 @2026-12-12]. Choose the 1634–1653 or 1654–1673 unit under
*266 Kokemäki (1634–1673)* [S36 @2026-12-12]. If that route fails, browse
*Kokemäen asutuksen yleisluettelo* in Astia and check the matching unit for images
[S35 @2026-12-12] [S19 @2026-12-12].

For a Finnish poll-tax roll (*henkikirja*), look up the parish's period province and
district in *pitäjähakemisto* 120:1 and use the province and year to choose the series.
For a town, identify its own listing by town and year. For Swedish-period rolls, start
with *voudintilit* for 1634 or *läänintilit* for 1635–1808 [S7 @2026-11-22].

If Astia's collection listing is incomplete, check Digihakemisto's lower-level listings before
ruling out a historical Helsinki poll-tax volume, a route reported by Kyläkoski after the
31 December 2023 listing error [S20† @2026-12-11]. Browse to the volume for the target year
and district, then use any block and street-address descriptions to locate a candidate page
[S21 @2026-12-11].

If Astia's creator listing leaves digital coverage unclear, open the named archive
in Digihakemisto. For *Jyväskylän seminaarin arkisto*, use the tree's digitization
markings to choose branches, as Kyläkoski did [S26 @2026-12-11]. Record a block notice
as an access restriction [S27 @2026-12-11]. Confirm digitization and viewing access
separately for the exact unit in Astia [S28 @2026-12-11].

## Verify the image and repair an old link

Check the page displayed in your Astia session when you open an old link [S18 @2026-12-11].
If the link opens the correct volume at the first page, as reported in an excerpt from
Kyläkoski's March 2026 post [S17† @2026-12-11], use the cited page or spread number to
find the intended image within that volume [S19 @2026-12-11].

If the exact unit has no images in Astia, record the date you checked and leave
digitization unresolved until you have separate evidence. Allow for a lag between
digitization and publication, as Kyläkoski suggests [S32 @2026-12-12] [S33 @2026-12-12]
[S34 @2026-12-12]. If an archive announcement confirms digitization for that unit,
record the confirmation and recheck the unit card for images.

If an Astia image shows only a blue border, check whether the exact unit is awaiting
replacement scans. Kyläkoski's October 2024 post relays a blue-border complaint about
provincial accounts and quotes a separate archive reply explaining the gap between
withdrawal and publication of scans [S29 @2026-12-11]. Leave the cause unresolved if
the border is the only clue. When replacement is confirmed, record the images as
temporarily unavailable and recheck the unit card for publication. For provincial
accounts, use the province links in the *Läänintilit* guide to reopen the series
[S30 @2026-12-11].

When scans from the originals replace a microfilm digitization, recheck Digihakemisto
hits in Astia. According to an excerpt from Kyläkoski's June 2024 post, the
replacement can disrupt contributed indexes [S24† @2026-12-11]. A Suku Forum reply
describes how page numbers can shift after rescanning [S25 @2026-12-11]. Use the
folio or the index entry's heading to find the intended page and record its image
number in the replacement set.

Read the official item's contents note as well as the series and volume titles. For
Pori burials in 1768, check I C1:3 alongside the town burial listing I F1:4 because
the official description of I C1:3 lists burials for both the town and rural parishes
under a title for births and baptisms [S10 @2026-11-22] [S11 @2026-11-22] [S12 @2026-11-22].

For that Pori burial search, count the Astia town burial listing and its Digihakemisto
copy as one catalogue source when assessing parish coverage
[S10 @2026-12-12] [S37 @2026-12-12] [S38 @2026-12-12].

Recover the archive, series, year and archival reference from the old citation before
building a new locator. If a Sotasampo war-diary link fails, search Astia by military
unit and the diary's dates. Open the candidate card and image, checking that the unit,
dates and reference match. A numeric suffix from the retired Digital Archive is only a
clue [S4 @2026-11-22] [S8 @2026-11-22].

## Check restricted search visibility

If Astia shows a purpose declaration after a public search, record that the public
results may omit descriptions containing personal information. A visible catalogue
description and clearance to view the record are separate findings
[S1 @2026-11-22] [S2 @2026-11-22] [S9 @2026-11-22].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Astia receives the researcher's verified identity, declared purpose and any personal search terms for this session. Check permission for anyone whose details would be sent.

Have the user complete Astia's sign-in and purpose declaration when needed for the
permitted query. Rerun it in their authorized session and check access on the
item card [S2 @2026-11-22] [S9 @2026-11-22].

## Report image and access problems

If an Astia access restriction on a historical image looks erroneous, flag it
for review, as Kyläkoski suggests [S1]. Treat the restriction as in force
while it is under review.

**Privacy gate:** <!-- privacy-gate: contact --> National Archives of Finland staff receive the public unit reference, restriction notice and any reply details the user supplies. The form also passes along the page URL where the researcher opened it [S22 @2026-12-11] [S23 @2026-12-11]. Clear the gate before using the form and keep personal search terms, family details and record images out of the report.

Report the suspected restriction error through **Feedback** on the National
Archives website. Select Astia, give the public unit reference and restriction
notice, and explain why the restriction looks wrong [S22 @2026-12-11] [S23 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: contact --> The feedback sends public unit references, gap dates and the originating page URL to National Archives of Finland staff, along with any reply details the user supplies [S22 @2026-12-12] [S23 @2026-12-12]. Clear the gate before sending and keep personal search terms, family details and images out of the feedback.

Report missing images in historical series through the same feedback form for
Astia [S22 @2026-12-12] [S23 @2026-12-12]. Give each isolated missing unit's
public reference and ask for corrective digitization (*korjausdigitointi*).
For a whole missing period, give both the dates and the unit range as a
digitization suggestion (*digitointitoive*). The archive handled these two
types of gap separately in the May 2026 reply quoted by Kyläkoski [S31 @2026-12-12].

## Return

Return the creator, series, unit reference, year and folio or image locator. State
which index and volume you checked and whether the image was seen. If the gap
remains, use [archival image coverage](archival-image-coverage-verification.md) to
bound it. Use [parish record recovery](scandinavian-parish-record-recovery.md) for
the household chain.

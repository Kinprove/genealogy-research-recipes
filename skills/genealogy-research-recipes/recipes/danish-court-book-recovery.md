---
id: "danish-court-book-recovery"
title: "Recover historical Danish lower-court entries"
summary: "Find a Danish town, district or birk court entry by historical jurisdiction, court-book volume and sitting date, then follow cited decisions or adjournments."
kind: "records"
scope: {"platforms": [], "tasks": ["historical byfoged, herredsfoged and birkedommer", "Tingbog and Justitsprotokol", "published court-book abstracts"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "DANISH-COURT-BOOK-RECOVERY-01", "text": "Keep the published abstract, the court-book entry and any document quoted or summarized in it separate."}, {"id": "DANISH-COURT-BOOK-RECOVERY-02", "text": "When reporting a finding, identify who made each claim, who testified to it and what the court actually ordered."}]
handoff: ["danish-viborg-landsting-record-recovery", "danish-church-book-probate-recovery", "land-index-book-series-recovery", "archival-image-coverage-verification"]
checked: "2026-12-19"
checked_basis: "Read 2026-12-19"
capabilities: {"browse": ["public court-book catalogues, images and historical jurisdiction maps"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Nordic countries", "group": "Denmark, Norway, Sweden and Iceland", "order": 1912}
---

# Recover historical Danish lower-court entries

Start with the historical locality, approximate case date and any court name in the lead. Use this route for court sittings of a town *byfoged*, a district *herred* or a *birk*. For a regional appeal, use the [Viborg Landsting route](danish-viborg-landsting-record-recovery.md) where applicable. Route a death inventory or division of an estate through the [Danish probate authority](danish-church-book-probate-recovery.md). For a property register called *tingbog*, use the [land register route](land-index-book-series-recovery.md).

## Identify the creator and open the volume

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A place search sends the historical locality and any date filter entered to DigDag. Apply the [privacy gate](../SKILL.md#privacy-gate) before submitting. Use historical place information only and keep person names local.

If the court is unknown, look up the historical locality in DigDag and check the judicial district for the case period. Retain the place as written in the lead alongside the jurisdiction you identify. Rigsarkivet's lower-court guide routes by *byfoged*, *herred* or *birk* [S1 @2026-12-19].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A catalogue query sends the creator, series terms and any period filter to Rigsarkivet. Apply the [privacy gate](../SKILL.md#privacy-gate) before submitting. Limit the query to public archival descriptions and keep case names and allegations local.

In Rigsarkivet's *Søg i Samlingerne*, search for the court as *arkivskaber* (creator) and *Tingbog* or *Justitsprotokol* as *arkivserie* (series). The [Arkivalieronline court-book list](https://arkivalieronline.rigsarkivet.dk/da/other/other-collection/35) also groups the digitized series by creator. Open the creator's series and choose the item that covers the sitting date. If the date is outside the online items, record what spans are listed and check the catalogue for other holdings. [S1 @2026-12-19] [S2 @2026-12-19]

## Carry an abstract into the original

Keep the published abstract, the court-book entry and any document quoted or summarized in it separate. Record the edition's locator and the sitting date before browsing images. Use the date and neighbouring entries to find the passage, then copy the archive, creator, series, volume dates, page or folio if visible, and image number. Use an abstract marker as a search aid until it agrees with the manuscript numbering. If you have only the published abstract, cite it and mark the original entry as unchecked.

For Hids, start with [Hids Herredsfoged, Justitsprotokol](https://arkivalieronline.rigsarkivet.dk/da/other/index-creator/35/522202/20279974), item **1663–1665**. Nørgaard-Pedersen's abstract puts the end-of-year formula for 1664 at (156) and starts the 10 January 1665 sitting at (157). Use those two landmarks to locate the turn of the year within the listed item before assigning an undated passage to a year. [S3 @2026-12-19] [S4 @2026-12-19]

## Follow a cited decision or resumed sitting

Read the surrounding sittings and follow an adjournment by the parties, matter and cited dates. Rigsarkivet's guide describes the court books as chronological minutes that can refer to the same criminal case on several court days. It lists *Justitsdokumenter* and *Justitssager* separately for surviving written submissions. [S1]

In the Randers abstract, the 16 December 1650 entry between (483) and (484) orders Peder Nielsen Worm to pay the contribution arrears and recites a town-court decision of 12 August and a *landsting* decision of 25 September. Open [Randers Byfoged, Justitsprotokol](https://arkivalieronline.rigsarkivet.dk/da/other/index-creator/35/522373/24316459), item **7 January–23 December 1650**, for the December entry and the August town-court lead. Treat 1650 as the working year for the earlier dates and verify their years from the separate decisions. Carry the cited regional decision to the appropriate *landsting*. Keep the payment order and evidence of any actual payment separate. [S5 @2026-12-19] [S6 @2026-12-19]

At Skanderup Birk, the 26 March 1686 abstract at (138) records a request for the pledged linen and 3 sletdaler 10 mark, followed by a six-week adjournment. The 8 May entry at (151) refers back to 26 March and records an award of the linen, 3 sletdaler 1 mark and costs. Read both sittings in [Skanderup Birkedommer, Justitsprotokol](https://arkivalieronline.rigsarkivet.dk/da/other/index-creator/35/522927/20146064), item **1684–1687**, before recording the amount granted. [S7 @2026-12-19] [S8 @2026-12-19]

When reporting a finding, identify who made each claim, who testified to it and what the court actually ordered. Keep an unresolved claim open when the surviving pages do not show the decision. For an unsuccessful search, state the series, dates and images examined and use the [image coverage route](archival-image-coverage-verification.md) for missing or unreadable pages.

## Sources

[Source bibliography and credits](../sources/danish-court-book-recovery.md).

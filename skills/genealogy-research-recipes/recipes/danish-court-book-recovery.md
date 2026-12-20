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

## Contents

- Identify the creator and open the volume
- Carry an abstract into the original
- Follow a cited decision or resumed sitting
- Separate dated facts within the case
- Check unfamiliar court-book terms
- Sources

## Identify the creator and open the volume

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A place search sends the historical locality and any date filter entered to DigDag. Apply the [privacy gate](../SKILL.md#privacy-gate) before submitting. Use historical place information only and keep person names local.

The University of Copenhagen dates DigDag’s judicial coverage from 1660 [S9]. Check the selected layer’s date range before choosing a court. If the court is unknown and the layer covers the case date, look up the historical locality in DigDag. For a case before 1660 or outside the selected layer’s range, confirm the jurisdiction in an archival finding aid or catalogue entry that covers the case year. Retain the place as written in the lead alongside the jurisdiction you identify.

Rigsarkivet’s circa 1500–1800 guidance for lower-court criminal cases routes by *byfoged*, *herred* or *birk*. For cases outside that range, use guidance or archival finding aids specific to the case period. [S1 @2026-12-19]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A catalogue query sends the creator, series terms and any period filter to Rigsarkivet. Apply the [privacy gate](../SKILL.md#privacy-gate) before submitting. Limit the query to public archival descriptions and keep case names and allegations local.

In Rigsarkivet's *Søg i Samlingerne*, search for the court as *arkivskaber* (creator) and *Tingbog* or *Justitsprotokol* as *arkivserie* (series). The [Arkivalieronline court-book list](https://arkivalieronline.rigsarkivet.dk/da/other/other-collection/35) also groups the digitized series by creator. Open the creator's series and choose the item that covers the sitting date. If the date is outside the online items, record what spans are listed and check the catalogue for other holdings. [S1 @2026-12-19] [S2 @2026-12-19]

## Carry an abstract into the original

Keep the published abstract, the court-book entry and any document quoted or summarized in it separate. Record the edition's locator and the sitting date before browsing images. Use the date and neighbouring entries to find the passage, then copy the archive, creator, series, volume dates, page or folio if visible, and image number. Use an abstract marker as a search aid until it agrees with the manuscript numbering. If you have only the published abstract, cite it and mark the original entry as unchecked.

For Hids, start with [Hids Herredsfoged, Justitsprotokol](https://arkivalieronline.rigsarkivet.dk/da/other/index-creator/35/522202/20279974), item **1663–1665**. [S3 @2026-12-19]

Nørgaard-Pedersen's Hids abstract puts the end-of-year formula for 1664 at (156) and starts the 10 January 1665 sitting at (157). Use those two landmarks to locate the turn of the year in the court book before assigning an undated passage to a year. [S4]

## Follow a cited decision or resumed sitting

Read the surrounding sittings and follow an adjournment by the parties, matter and cited dates. Rigsarkivet's guide describes the court books as chronological minutes that can refer to the same criminal case on several court days. It lists *Justitsdokumenter* and *Justitssager* separately for surviving written submissions. [S1]

In the Randers abstract, the 16 December 1650 entry between (483) and (484) orders Peder Nielsen Worm to pay the contribution arrears and recites a town-court decision of 12 August and a *landsting* decision of 25 September. Treat 1650 as the working year for the earlier dates and verify their years from the separate decisions. Carry the cited regional decision to the appropriate *landsting*. Keep the payment order and evidence of any actual payment separate. [S6]

For the December entry and the August town-court lead, open [Randers Byfoged, Justitsprotokol](https://arkivalieronline.rigsarkivet.dk/da/other/index-creator/35/522373/24316459), item **7 January–23 December 1650**. [S5 @2026-12-19]

In Nørgaard-Pedersen’s published Skanderup Birk abstract, the 26 March 1686 passage at (138) reports a request for the pledged linen and 3 sletdaler 10 mark, followed by a six-week adjournment. The abstract for 8 May at (151) refers back to 26 March and reports an award of the linen, 3 sletdaler 1 mark and costs. Verify the amount granted against the original before recording it as a manuscript finding. [S8]

For both Skanderup sittings, open [Skanderup Birkedommer, Justitsprotokol](https://arkivalieronline.rigsarkivet.dk/da/other/index-creator/35/522927/20146064), item **1684–1687**. [S7 @2026-12-19]

## Separate dated facts within the case

Treat a numbered call on the *sandemænd* as a step toward their oath. Match later entries by
people and incident. In the Skanderup abstracts, the tree-damage notice of 27 March 1663 and
the call over a tithe-collection incident on 28 August 1668 identify distinct proceedings. For the drowning at
Gesing mill, follow the first call of 12 August 1664 to the inspection and sworn finding of
9 September. The second call beside the first concerns a different case. Cite the oath and
any inspection under the entry that records each one. [S8]

When a sitting has several people called in the same proceeding, check each person's
appearance, any excuse the court accepted and the individual disposition. In the Kolding
abstract for 4 September 1678, the court fined Rasmus Buchholt for disobedience and cleared
Johan Ravn on the basis of lawful excuse. Keep a continuance under its own date and follow
it to the relevant ruling. [P4]

When a *skudsmål* describes an officeholder, record the witness groups, conduct and any
stated period of service as of that sitting. The Hads abstracts distinguish the twenty-four
men who testified about a bailiff’s conduct on 13 May 1661 from the two groups who testified
about a clerk on 22 December 1662. The latter report twenty-seven years of service. Look for
a dated appointment instrument before entering a start date. [P1]

In a *stokkenævn*, recover the listed attesters and attribute each statement to the person
or group that gave it. The Jerslev abstract for 4 November 1652 gives the subject’s service,
birthplace and parents and signals a list of twenty-four men. The 6 September 1655 entry
records a father obtaining a panel for an absent son. Keep statements of parentage,
residence and character separately, and check the original for the speakers and their basis
for knowledge. [P2]

When a court seeks an older debt from a relative, record each person’s stated role and
residence. Follow accounts and judgments separately. The Århus debt list names a daughter
in Holme in relation to her father’s debt in Viby and cites a 5 March 1632 account and a
27 May 1648 Viby birketing judgment. [P5] For a tenant’s arrears, likewise keep predecessors’
reported annual payments separate from the obligation the current ruling imposes. The
Smidstrup entry points to two Børglum birketing testimonies on different dates. Verify which
claim each supports. [P6]

Keep a principal, representative and act on separate fields. In the Århus abstracts,
Jørgen Nielsen conveyed three booths on Maren Clemendsdatter’s behalf under expressly stated
authority. In the 25 August 1701 case, Peder Sørensen appeared for Rasmus Værn and had used
a written summons. The latter identifies the representative and a procedural paper. Look
separately for the *fuldmagt* and whether the entry says it was produced or requested. [P3]

Date residence statements to the sitting that reports them. The 11 September 1665 Randers
abstract distinguishes Las Tistrup’s former residence in Kristrup from his residence in
Tåning in Voer herred. On 24 February 1668, the abstract places Christen Jensen in Hove near
Mariager and records earlier occupancy of the provost’s farm in 1660–1664. Keep both places
and any stated occupancy dates. Enter a move date only if the evidence supplies one. [S6]

When minutes cite a care or schooling agreement, take the promised terms from the
instrument and use separate testimony for what occurred. The 30 March 1685 Randers abstract
cites a 28 January 1668 undertaking and a 22 August 1668 probate document at (57)–(58).
The following testimony reports that Oluf Rasmussen was removed from school and took up
herding at Aldrup. Keep the promised schooling, board and clothing distinct from the actual
attendance or residence the testimony describes. [S6]

Copy a named demand, the respondent’s argument and the operative order separately. The
Framlev abstract for 4 May 1670 names *prinsessestyr* as the demand and reports the
respondents’ argument that the contract omitted it. The ruling uses a broader phrase for
royal taxes and burdens. Read the cited contract and the original ruling before treating
every claimed charge as separately adjudicated. [P7]

When the court reads an ordinance, keep the sitting date, the stated instrument date and
its effective period or event separate. Kolding’s 17 February 1675 abstract records a
planned commencement on 31 May. Its 23 December 1674 entry gives an issue date of 7 December
and the governed year as 1675. For Bogense, preserve the abstract’s 2 September 1674
heading, the stated 6 September instrument date and the annual 10 September market date.
Check the manuscript and proclamation before interpreting the apparent reversal. [P4]

When reporting a finding, identify who made each claim, who testified to it and what the court actually ordered. Keep an unresolved claim open when the surviving pages do not show the decision. For an unsuccessful search, state the series, dates and images examined and use the [image coverage route](archival-image-coverage-verification.md) for missing or unreadable pages.

For a Danish case involving imprisonment, prison administration or a pardon, follow the [Danish prison and clemency leads](criminal-court-prison-record-recovery.md#denmark-follow-court-prison-and-clemency-leads).

## Check unfamiliar court-book terms

Use Nørgaard-Pedersen’s alphabetic *Ordbog til tingbøgerne* to find candidate meanings for
an unfamiliar term. Keep the form as written, the complete clause and the court-book locator.
Check the candidate reading against the clause and the relevant sitting before indexing it. [S10]

Distinguish a summons (*citat* or *citation*) from an appearance (*komparere*). If the
entry names proceedings by hearings (*høringsdele*), follow any sittings it identifies.
A *nederfaldsdom* points to a default judgment. For *nederfældig*, check both attendance and
the ruling because the term can refer to an adverse finding or nonappearance. Record the
party, the procedural step and the disposition from the relevant entries. [S10]

Check why a witness was challenged. For *bagvidne*, check when the witness came forward
and how the ruling treated the timing. A *stuevidne* can point to testimony taken at home.
Look for confirmation in court and its treatment in the ruling. For *sankevidne*, attribute
the allegation of unreliability or false testimony to whoever made it. Record any court
finding separately. [S10]

A call to submit to debt-related custody (*indmane*) gives a lead to an *indlager* entry.
Check the demand, the order and any record of actual custody separately. If the record
uses *hægte*, determine from the act and any later entry whether it concerns giving security,
arrest, imprisonment or another restraint. [S10]

When a minute names an *udregt* or *udendregt*, look for the full record from which the
extract was made. For *forsæt*, look for a written submission among the identified case
papers. Check who submitted it and keep a defence (*forbed* or *forbeding*) with the party
who made it. The glossary describes a *bænkebrev* as issued at home and treats it as lacking legal
validity. Check the original instrument, if identifiable, and what the court actually
accepted. [S10]

Keep *hjon* open to spouses or members of a household until the clause or another record
identifies the relationship. Treat *blodsforvandt* as a lead to blood relationship and
*frænke* as a lead to a female relative. Record the people to whom the term applies and
look for separate evidence of the relationship or its degree. [S10]

Transcribe a period or named day before calculating a deadline. The glossary gives one
year and six weeks for *år og dag* and the thirtieth day for *trønding*. Verify the
applicable rule and starting event before calculating an end date. For *fardag*, find
which changeover day applied at the place and date. Keep any calculated date separate
from the date as written. [S10]

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/24c2364237fb46cc81dee9105050b75a67e1d25b/skills/genealogy-research-recipes/sources/danish-court-book-recovery.md).

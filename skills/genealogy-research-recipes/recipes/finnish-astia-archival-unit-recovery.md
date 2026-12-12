---
id: "finnish-astia-archival-unit-recovery"
title: "Recover a Finnish archival unit in Astia"
summary: "Find a Finnish archival unit from its call number, series or creator and determine how to consult it when Astia search or images fail."
kind: "platform"
scope: {"platforms": ["Astia"], "tasks": ["Finnish archive hierarchy", "archival call number (signum)", "digitized versus paper access"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "FINNISH-ASTIA-ARCHIVAL-UNIT-RECOVERY-01", "text": "An empty digital-only search leaves the archival unit's availability unresolved."}]
handoff: ["archival-image-coverage-verification", "scandinavian-parish-record-recovery", "local-repository-uncatalogued-holdings"]
checked: "2026-11-22"
checked_basis: "read 2026-11-22"
capabilities: {"browse": ["Astia and Arkistojen Portti catalogues", "public archival images"], "local_script": [], "extensions": [], "data_transfer": ["request"], "contact": ["contact"]}
router: {"section": "Nordic countries", "group": "Finland: archives, parishes and population", "order": 2040}
---

# Recover a Finnish archival unit in Astia

Find a Finnish archival unit from its call number, series or creator and determine how to consult it when Astia search or images fail.

## Start with the creator and unit

For a citation with a call number (*signum*), search Astia with the archive title and the exact call number together. If the combined query misses, try the archive title alone and verify each hit's parent collection before using it. [S1 @2026-11-22] [S3 @2026-11-22]

When a collection title gives too many hits in Astia, add a place-name prefix followed by `*` to allow for inflected forms. [S33 @2026-12-12] For Helsingin pitäjä, search *Suomen asutuksen yleisluettelo* with `Helsing*`, then open the parish entry and check its units for the target year. [S32 @2026-12-12] [S34 @2026-12-12]

When the citation lacks the unit title, find the creator or collection in **Selaa aineistoja** (browse holdings). Expand the collection, series and subseries to the target unit. Check the unit card's identifier and inclusive dates before opening its images. Use the record-type finding aid in Arkistojen Portti to identify the creator or series when the archive name is uncertain. [S2 @2026-11-22] [S4 @2026-11-22]

If a search that combines the committee and municipality misses the 1901 household returns, open the [Tilattoman väestön alakomitea collection card](https://astia.narc.fi/uusiastia/kortti_aineisto.html?id=1694564879). [S17 @2026-12-11] [S18 @2026-12-11] Browse *E Saapuneet asiakirjat* → *Ea Kuntien lähettämät tiedot ruokakunnistaan ja niiden taloudellisesta tilasta*. [S16 @2026-12-11] In the boxes for the historical province, check the unit descriptions for the municipality before choosing a call number. [S17 @2026-12-11]

When a cartographer's name search in Astia misses a map reproduced in a book, look in the book for the map's original title and the repository. Search the web with distinctive words from the title and use the recovered call number to verify the unit in its collection and series. [S10] For Kocke's 1810 Helsinki plan, try *Plan Ritning öfver Helsingfors Stad* and check *Kaupunkikartat (kokoelma)* → *Ic\* Helsingin kartat* → *Helsinki Ic\* 29/-*. [S10] [S11]

## Recover from a digital search miss

An empty digital-only search leaves the archival unit's availability unresolved. Remove the digital and year filters, open the parent collection or creator card, and inspect the relevant series and unit cards. Use each card's date range and access information to decide what to inspect. Apply a digital filter again only after identifying the collection. [S1 @2026-11-22] [S2 @2026-11-22] [S3 @2026-11-22]

Before excluding a year, compare the card's coverage dates with any years stated in the unit title or description. [S16 @2026-12-11] If the coverage dates are blank or disagree, keep a year-filtered miss unresolved and browse the unit cards with the year filter cleared. [S19 @2026-12-11]

If Astia keyword search misses a cited bailiff's or provincial account (*voudintili* or *läänintili*), use [Digihakemisto](https://digihakemisto.net/). [S16 @2026-12-11] [S20 @2026-12-11] Under *Voudin- ja läänintilit*, browse the bailiwick or provincial archive to the cited signum, then confirm the account's year and title in Astia. [S21 @2026-12-11]

If the catalogue title leaves the sheet unclear for the 1740 Finnish road map, use the Digihakemisto route descriptions Kyläkoski lists. Look for Turku–Porvoo in segment 1 or Vihti–Hamina in segment 2. [S38 @2026-12-12] In Finna, match `Yleisk. Ia* 3/- -` under *Yleiskartat (kokoelma)* → *Ia\* Yleiskartat* before selecting the numbered segment (*Jakso*). [S39 @2026-12-12]

Check Digihakemisto for a contributed contents list before browsing an Astia image set. Use its entries to reach a candidate image, then cite the archive unit and the page or image you actually inspected. For parish books, distinguish a microfilm-derived scan from images made from the paper original when the description identifies the source. [S7 @2026-11-22] [S9 @2026-11-22]

## Choose a route to a known unit

On the unit card, distinguish a public image, a restricted digital image and an undigitized holding. If earlier image links fail, look up the unit again by call number. Check the archive's microfilm and microfiche lists for a surviving surrogate while replacement images are pending, and note the format and reading-room route that remain available. Use the access instructions for that unit when a permit or on-site consultation is required. Digitized or microfilmed material is generally supplied through the available surrogate. [S5 @2026-11-22] [S6 @2026-11-22] [S8 @2026-11-22] [S9 @2026-11-22]

For a unit formerly held in Hämeenlinna, check the archive's transfer updates for the unit's location and access route. Customer service at Hämeenlinna ended on 26 November 2026. [S28 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: contact --> Astia feedback sends the public unit reference or title, a description of the catalogue gap or image failure and any reply contact details the user supplies to the National Archives of Finland. The form also passes along the URL of the page where you open it. [S22 @2026-12-12] Clear the gate before using the form. Keep personal search terms, family details and record images out of the report.

If the images still fail to open from the public unit card, use **Palaute** (Feedback) in Astia and give the unit reference. [S22 @2026-12-11] Ask what the earlier scans were made from and whether the unit has been flagged for corrective digitization. Record the archive's answer and keep the cause and any replacement date open until confirmed. [S8 @2026-12-11]

If another finding aid identifies the register and the Astia series omits the unit card, give the exact public title in Astia feedback. [S22 @2026-12-12] Ask staff to check whether the catalogue description has been approved for publication. The archive identified an unapproved description for a missing register in Kyläkoski's May 2026 account. If staff confirm a correction, recheck Astia after the interval they give. [S23 @2026-12-12]

Before relying on digital delivery, check that the exact holding has an Astia entry you can add to the order basket. [S14 @2026-12-12] If the archive confirms there is no Astia entry for the scans, record digital delivery through Astia as unavailable and use the [uncatalogued holdings workflow](local-repository-uncatalogued-holdings.md#check-older-finding-aids-and-separate-collections) to find another access route. [S25 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: request --> An Astia record request sends the user's account details and any subject identifiers in the request to the National Archives of Finland. [S5 @2026-12-12] A reading-room booking also sends the user's appointment details to the archive. [S24 @2026-12-12] For anyone who may be living, keep the draft local until the [record-request gate](../SKILL.md#record-requests) is cleared.

Before submitting a digital delivery request in Astia, confirm whether the resulting scan will be viewable remotely. [S14 @2026-12-11] Even a public unit without a restriction marked in Astia can acquire a viewing restriction at digitization, as in a case reported in March 2026. [S12† @2026-12-11] [S13 @2026-12-11] If the archive limits viewing to its internal network, use a customer terminal at a National Archives reading room that can provide access to the unit. [S5 @2026-12-11] [S15 @2026-12-11]

When one unit may identify the next, allow a separate delivery interval for each link in the chain, a constraint Kyläkoski highlights. [S26 @2026-12-12] At participating branches, the free digital delivery service allows one outstanding unit order at a time. [S14 @2026-12-12] [S31 @2026-12-12] Read the delivered unit for the next exact reference, then submit the next digital delivery order.

If a reading-room consultation or a copy is needed for a unit you can order in Astia, submit the Astia request with the exact archival unit reference and only the details the archive requires. [S5 @2026-12-12]

For a paper unit ordered through Astia, confirm the consultation site before travelling. [S5 @2026-12-12] In Kyläkoski's January 2024 account, Astia suggested Helsinki for a unit staff located in Mikkeli after she placed the order. [S35 @2026-12-12] If the site remains unclear after the order, ask staff through Astia feedback to check where the unit can be consulted. Open the form from the public unit card and give its reference. [S22 @2026-12-12]

Count the folders you need before choosing between a visit to the holding branch and an inter-branch loan (*kaukolaina*). [S35 @2026-12-12] Check whether the units can be sent to the intended reading room and compare the charges for the full shipment with the cost of the visit. [S36 @2026-12-12] [S37 @2026-12-12]

If staff determine that an undigitized unit cannot be delivered digitally, check the holding branch's schedule for an open reading-room day (*tutkijasalipäivä*). [S26 @2026-12-12] [S27 @2026-12-12] [S29 @2026-12-12] [S31 @2026-12-12] If the branch accepts advance orders for the day, order the unit for that reading-room day in Astia. [S5 @2026-12-12]

When on-site consultation is available, check a folder with an inconclusive catalogue description in the reading room before spending a digital delivery order on it. If you already have a page or date in a thick volume, go straight to that target. Kyläkoski highlights both cases where inspecting the unit on site can save a whole-unit digitization wait. [S26 @2026-12-12] [S31 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: request --> Any name or reply details the applicant supplies, the research purpose, requested period and any record-subject identifiers included in the self-service application go to the National Archives of Finland. [S30 @2026-12-12] [S31 @2026-12-12] Clear the [privacy gate](../SKILL.md#privacy-gate) before submitting. Follow the [record-request gate](../SKILL.md#record-requests) if the records concern anyone who may be living.

If digital delivery and open reading-room days fall short of the research need, check whether the holding branch offers discretionary self-service access (*harkinnanvarainen itsepalveluasiointi*). [S30 @2026-12-12] Apply in advance for discretionary self-service access at that branch. Explain the research need, why the ordinary routes fall short and the period needed. [S26 @2026-12-12] [S27 @2026-12-12] [S31 @2026-12-12] Funded research, business activity, official duties and other substantial grounds can qualify. Check the approved access period before arranging a visit. [S30 @2026-12-12]

If the research question requires examining the original of a unit scanned through digital delivery, explain what you need to inspect and request a reading-room consultation of the original. [S9 @2026-12-12] Treat access to the original as pending until the archive confirms it. [S5 @2026-12-12]

During the Rauhankatu renovation, for originals the archive can supply at the National Library's special reading room, order the unit and book the visit through the appointment form in the Astia order basket. [S9 @2026-12-12] [S24 @2026-12-12]

## Return the locator and access status

Record the creator, collection path, series, call number, unit title, inclusive dates and stable card link. Add the page and image number when read. For a miss, record the filters tried, the collection and series browsed, and the next access route. Use [archival image coverage](archival-image-coverage-verification.md) to test a gap within an image set and [Scandinavian parish records](scandinavian-parish-record-recovery.md) to continue a household trail.

---
id: "familysearch-practical-record-workflows"
title: "FamilySearch record recovery and Tree maintenance"
summary: "Recover FamilySearch catalog, image-only and full-text records, cite the exact view, and repair Source Linker and Family Tree errors."
kind: "platform"
scope: {"platforms": ["familysearch"], "tasks": ["FamilySearch howtos, Catalog/film/DGS crosswalks, unindexed images, Full Text or Simple Search, Source Linker cleanup, profile repair and Source Box reuse."]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "FAMILYSEARCH-PRACTICAL-RECORD-WORKFLOWS-01", "text": "Confirm candidates from the image and context. A name appearing in text does not establish the candidate's identity."}]
handoff: ["ai-for-documentary-records", "evidence-proof-judgment", "gedcom-research-export", "research-documentation", "rootsmagic-tree-reconciliation-workflow"]
checked: "2026-11-12"
checked_basis: "Rechecked 2026-11-12"
capabilities: {"browse": ["familysearch"], "local_script": [], "extensions": ["goldie-may"], "data_transfer": ["export", "link", "publish", "third-party-tool", "upload"], "contact": ["contact"]}
router: {"section": "Genealogy websites and tree software", "group": "FamilySearch", "order": 380}
---

# Recipe: FamilySearch record recovery and Tree maintenance

## Contents

- Goal
- The failure to prevent
- Before starting
- Nineteen workflows
- Find user-contributed Memories
- Organize and write Memories
- Find and maintain Family Tree profiles
- Common working table
- Hand off interpretation

## Goal

Produce a repeatable FamilySearch research packet through missed name searches, image-only holdings,
ambiguous group labels, access restrictions and collaborative Tree corrections. Each workflow saves
an artifact and ends with a check. Start with the historical event, locality and year being researched.

## The failure to prevent

Records, Full Text, Images, Catalog, Wiki and Family Tree serve different purposes. A name-search
miss does not exhaust the holdings; an image ordinal depends on viewing scope; detaching a source
does not necessarily remove facts copied from it. Keep the search surface, identifiers and
inspection coverage with every finding or limitation.

## Before starting

For help reading a record, choose the FamilySearch Community research group for its country or language. The Library’s FAQ directs users to **Groups > Research Groups** and a group’s **Ask a Question** route [S95 @2026-11-16]. **Privacy gate:** <!-- privacy-gate: publish --> Before posting a document link, excerpt or question to FamilySearch Community, answer the privacy gate in `SKILL.md`; the material can name living people. Share only material permitted for that audience. Include the record’s existing image link, locality/date, the precise reading problem and what you have read so far. Keep the reply as an assisted reading to compare with the image [S99 @2026-11-16].

Use authorized access and keep working copies and living-person information private. Before sharing
a report, choose its audience and prepare a redacted version as needed; workflow 17 records and
checks the visibility choice. The cited tutorials date from 2014–2026; confirm the current interface
labels when running a workflow. The artifact columns and checks below are the durable procedure. Tree changes require
an established identity or correction basis; unresolved candidates stay in the working packet.

Based on the available excerpt, before editing a shared Family Tree profile, check whether it is marked read-only and whether the intended edit is available to you. If contributor editing is blocked, keep the proposed correction, the supporting evidence and the intended person ID in your local worklist. This guidance is based on the available excerpt. [S378], [S208]

FamilySearch's Terms of Use (updated 2023-09-01) forbid using software to bulk-download, scrape or
harvest the site's content without prior written permission, and separately forbid circumventing
its controls or usage rules [S60]. So when asked to check every entry in a film, read it image by
image in the user's own session. Do not script retrieval of result lists or image ranges, and do
not use a tool that harvests in bulk. Community-built FamilySearch connectors, such as MCP servers
and API wrappers, are third-party tools. Read a connector's tool schema before relying on a filter, because a
server can drop an argument it does not support, such as a DGS, collection, date or relative,
without warning. Log an empty reply or a lone first page as an interrupted search, not as NIL (see the
[research log](research-documentation.md#research-log)). Use the website for anything the connector lacks; a connected server
does not show that a book is indexed or fully viewable. Check how a connector authenticates: one
that replays the website session may breach the terms. [S60]

**Privacy gate:** <!-- privacy-gate: export --> Syncing Family Tree data into a local file copies the
details of any living relatives in it; answer the privacy gate in `SKILL.md` first.

FamilySearch.org has no GEDCOM export of the shared Family Tree: its own export page says GEDCOM
export is no longer supported there and points to compatible tree-management apps [S71]. Never send
a user to a website "Export GEDCOM" menu. Tree data reaches a local file only through
FamilySearch-compatible software that syncs with the Tree, such as RootsMagic or Ancestral Quest:
import the tree or the ancestral lines into a local file, then match and reconcile individual
records [S74], [S75]. Then run the destination check in
[RootsMagic tree reconciliation § 4](rootsmagic-tree-reconciliation-workflow.md), and build the file
with [GEDCOM export](gedcom-research-export.md). Do not offer the API as a route either. It is
closed to the general public and is not a self-service personal key: beta and production keys need
a compatibility review and signed agreements, and apps that simply copy data out of FamilySearch may not be approved
[S72], [S73].

When a vital assertion lacks expected support in the profile’s ordinary source list, inspect the
contributor’s reason or explanation for that assertion. If that text is collapsed and an
expansion control is available, reveal it. Record any cited book title and page or census year
with the profile/assertion and available contributor/date context. Treat each reference as a
retrieval lead: obtain and inspect the cited page before using its statement, and keep unread or
unavailable pages unresolved. This check does not require changing the profile. [S76]

## Nineteen workflows

### 1. Resolve the event's historical jurisdiction

**Trigger:** You know a place and approximate year, but not which authority kept the records.

1. Follow the Research Wiki country page into the relevant state, county, city or parish.
2. Record the authority responsible in the event's year, the series' start date and the custodian.
3. Follow the locality's record-type links to candidate collections.
4. When formal recording began after the event, queue the locality's named substitutes, such as church, burial or cemetery records.

For early Canadian church or civil records, open **Search > Records > Search by Place** and choose
the standardized province [S133 @2026-11-20], [S134 @2026-11-20]. Inspect its record collections.
Use **Browse all collections** with the province and collection type if you need to narrow the list
[S135 @2026-11-20]. Check the collection's actual locality and dates before recording coverage.

When recording a Tree event, keep the church or cemetery in the place text and choose a standard whose date range covers the event [S21], [S22], [S23]. An English civil registration district such as Ormskirk contained more than the town of that name. Check the record for the parish. Use alternate spellings and nearby names as search leads [S20]. Cite the record and explain the choice before treating two place names as equivalent.

**Artifact:** An event → year → historical jurisdiction → custodian → series/substitute table.

**Check:** The target year fits the actual series. A modern county name or broad collection title does not establish coverage.

**Sources:** [S10](https://familylocket.com/using-the-familysearch-research-wiki-part-2-understanding-locality-pages/), [S11](https://familylocket.com/understanding-the-familysearch-research-wiki-part-4-case-study/).

### 2. Audit holdings after a failed name search

**Trigger:** Records search finds nothing suitable, or you need to know what remains unsearched.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before entering the query, verify that only the public historical place name goes to FamGEN Ortssuche and its stated GeoNames lookup route, and verify the exact place information the route returns. Clear all identifying data before submission and obtain permission from each living person whose information would be disclosed. Keep person names, private locations, person-linked coordinates and identifying results local. If any destination, field, response scope or clearance is unknown, keep the comparison local. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

For an ambiguous historical locality, enter its public place name in a blank FamGEN **Ortssuche** form and select **Ortsname prüfen**. Compare the GeoNames candidates by country, state and county. Keep plausible matches in your local worklist until you can verify the jurisdiction at the event date. Leave the map and Catalog handoffs pending while their destinations or transmitted fields are unverified. [S374 @2026-12-22] [S375 @2026-12-22]

1. Search the Catalog by the standardized locality of a known event.
2. Check parent and historical jurisdictions separately; expand each relevant record category.
3. Inspect each entry's creator, language, notes, dates and individual volume/film rows.
4. Record indexed search, browsable images, digital books and physical holdings as separate access routes.
5. Cross-check Images for relevant groups that have not reached the Catalog.

In **Search > Records > Search by Place**, choose the standardized jurisdiction or select it
through **Browse Places**. Use the place page’s Records form for a locality-wide index search,
then check its image-only sets and Catalog entries separately when making the holdings inventory
[S143 @2026-11-21], [S134 @2026-11-21].

In a Catalog entry’s **Film/Digital Notes**, use the magnifying glass on the relevant film row to
search its indexed entries. It can represent a partial index. If the search misses, browse the
same film’s images when authorized and record the range examined [S143 @2026-11-21], [S144 @2026-11-21].

For the first Catalog inventory, use **Place** and leave **Availability** set to **Any**.
Switch to **Online** only for a digital-access pass, and check each result's access separately.
The **Online** filter can include items whose images are restricted at home [S141 @2026-11-20].

For a U.S. county, try the county name and state and select the suggestion marked **County**
for the period you need. If the query with the word “County” gives no match, retry with the
name and state alone [S225 @2026-12-11], [S226 @2026-12-11].

If the Catalog’s **Place** search offers the same county under both historical and modern
jurisdictions, run each suggestion separately. Open the relevant record categories and compare
the entry links. Count an entry once if both searches reach it [S235 @2026-12-11], [S236 @2026-12-11].

If a Catalog search under a former district misses the series, check the successor jurisdictions. For
Pendleton District deeds, try Anderson County according to the lead in the supplied transcript
excerpt [S312† @2026-12-12]. Use the Anderson County Library System’s link to the conveyance books
in Catalog entry 296924 [S313 @2026-12-12]. For archival holdings, check the Pendleton District
conveyance books under series L 53001 in the South Carolina Department of Archives and History
guide [S314 @2026-12-12].

To find titles without an online listing, run the same Catalog place query with **Any** and
**Online**. Expand subjects whose **Any** count is higher, compare the titles in the two runs,
and open the additional entries. Use the counts to choose where to look. Decide whether the
specific volumes need an onsite visit from their copy and film rows [S225 @2026-12-11],
[S226 @2026-12-11], [S204 @2026-12-11].

According to the supplied *Genealogy Tip of the Day* excerpt, the Catalog has separate fields
for text clues and identifiers [S203† @2026-12-11]. When a citation gives a call number or a film, fiche or DGS
number, start with **Call Number** or **Film/Fiche/Image Group Number (DGS)** as appropriate.
Enter film, fiche and DGS numbers without leading zeros. For a known work, use **Titles** or
**Author**. For a family history, try **Surnames**. For a topic, compare **Subjects** and
**Keywords** [S204 @2026-12-11]. Check the result for the intended work, film or image group.

According to a 2022 transcript excerpt, the county inventory demonstration uses **Any** before
working out where each item can be viewed [S140†].

A Catalog place search lists items catalogued at that jurisdiction level, so town registers inside a
county, or a family history catalogued under another locality, may not appear. Also run keyword or
subject searches pairing the county or territory with a record subject (Jewish records), an
occupation term in the record's language (Schäfer) or a surname. For localities with national
letters, search native and plain-letter spellings (ø/o); a Swedish Catalog note filed å, ä and ö
after Z. Record each search in the ledger. A thin entry under one form does not show missing
holdings, a keyword hit shows co-occurring terms rather than the same family, and an extraction index
still needs its original entry. Sources: [Jewish genealogy](https://www.youtube.com/watch?v=VFT8ppcDzWA),
[German periodicals](https://www.youtube.com/watch?v=W_IeM93Lcn4),
[search function](https://www.youtube.com/watch?v=qU4k2sm3crA),
[Danish places](https://www.youtube.com/watch?v=iA8SSSgUzyc),
[Sweden](https://www.youtube.com/watch?v=T_fRRUa4lYY); their 2017–2022 search fields may differ now.

For a U.S. congregation, open **Church Records** in the county or town’s Catalog **Place**
results when it appears [S223 @2026-12-11]. Read the entry’s title and description for a
transcriber or translator. When a digitized item is a transcription, log the copy you
examined and keep the original register outstanding until you inspect it [S220 @2026-12-11],
[S224 @2026-12-11].

If a vestry book is missing from **Church Records**, check **Land and Property** in the same
Catalog **Place** results [S235 @2026-12-11], [S237 @2026-12-11]. Open the matching item and
check its copy location or film row before planning a lookup [S204 @2026-12-11].

For English parish chest records, enter the parish and county in the Catalog’s **Place** search
[S204 @2026-12-11], [S246 @2026-12-11]. In **Church Records**, look for titles such as *Poor law
records*. Also check any separate poor-law subject in the place results [S246 @2026-12-11],
[S247 @2026-12-11]. Record the film number for the relevant series and use workflow 6 to test
viewing access for that row.

For Tula Governorate metrical books, search the Catalog under both the period parish and its
district (uyezd) seat, according to the community author's advice [S285† @2026-12-12],
[S204 @2026-12-12]. If the parish listing misses the year, check the district title, such as
«Венев (уезд)», for multi-parish files. Match film and item across the two listings before
counting coverage [S286 @2026-12-12].

For a Ukrainian locality, check FamilySearch for civil registration (ZAGS) separately from
metrical books and revision lists, according to the community author’s advice
[S290† @2026-12-12], [S291 @2026-12-12]. Keep civil registers in the coverage audit for 1930s
events. The State Archive of Poltava Oblast identifies Soviet-era civil registers among its
FamilySearch copies [S292 @2026-12-12]. For the 1935 Kriukiv district register (fond Р-9126,
inventory 6, file 45), try DGS 109330169 in **Images** [S293 @2026-12-12]. Confirm the
registering office, event type and year on the volume before marking it covered.

When a citation supplies a FamilySearch Catalog entry number, try the English Catalog address ending in that number. Match the title and volume range before opening a film or image group. In a December 2022 demonstration, number 660634 retrieved Stephen B. Weeks’s index to volumes I–XXV of the *Colonial and State Records of North Carolina* [S105]. The Catalog entry inspected on 18 November 2026 identified the same index [S106]. Use the index to find the volume and page of the underlying record. If direct access fails, keep the entry number and search for the full title.

Treat the coverage ledger as an inventory of FamilySearch's holdings, not of the records that survive
for the place. FamilySearch describes the Catalog as a guide to the records and resources it has
collected, covering materials available in its libraries and centers, physically or as online
digital files [S100 @2026-11-16], [S101 @2026-11-16]. Enter every series and custodian found in workflow 1.
Mark a series the Catalog does not list as not catalogued, not as not held: an image group can
reach Images before the Catalog, so search Images for it first (workflow 2, step 5), then look for
it in the custodian's own catalogue; never log it as nonexistent or as searched. A
[Just Genealogy talk](https://www.youtube.com/watch?v=H4SDdOicYjQ) builds a locality guide from this
search, according to a community reader's extracted quotations; only its title and channel were
rechecked, and its claim that the outline lists everything known to exist is narrowed here to
FamilySearch's holdings [S102† @2026-11-16].

After a reported U.S. county courthouse fire, check a county or state archives loss description
for the affected volumes and years [S254 @2026-12-11]. According to the supplied transcript
excerpt, the presenter recommends checking the county’s Catalog entries for surviving deed
books [S253† @2026-12-11]. Match the affected series and volume numbers to the Catalog entry’s
film rows and date ranges [S255 @2026-12-11]. In the coverage ledger, record whether each
original volume survived intact, was partly damaged, was destroyed or remains unaccounted for.
Record the listed copy and its access separately. For a damaged volume, check whether the
available copy includes readable pages for the target dates. Leave survival unresolved when the
only evidence is a missing Catalog row.

When a post-fire Catalog listing gives a count for loose records such as marriage bonds, log
the count alongside the date span. If the span covers the target year but lists only a few
items, flag the series for a check against the courthouse or state archives inventory before
deciding what survived [S347], [S254].

When an inspected entry offers Locality Subject or Subject links, save the exact label and entry
URL and follow a relevant link to related items. Check each candidate's creator, place, dates,
record type and access before adding it to the coverage ledger. A subject heading describes
catalogued material; it does not show that an ancestor appears in it. A search with no useful
result does not exhaust the holdings.

For a book or an onsite holding, open **Browse the Library Catalog** on **Search > Catalog**.
Search the separate Salt Lake City Library Catalog alongside the main Catalog. Record the physical
copy’s locator and any Digital Library link for the edition you need [S158 @2026-11-22], [S159 @2026-11-22].

In a Catalog entry’s **Notes**, follow any link to the digitized book or searchable Records
collection. Check which volumes and years that link actually reaches before marking the filmed
series searchable [S158 @2026-11-22], [S160 @2026-11-22].

For published cemetery lists, expand **Cemeteries** in the locality’s Catalog **Place** results
when offered [S347 @2026-12-12], [S348 @2026-12-12], [S204 @2026-12-12]. Open promising titles
in the **Any** results and verify digital viewing access or the listed location of a physical
copy for the edition you need [S204 @2026-12-12], [S349 @2026-12-12].

If the county results list deed books or court minutes without a separate index title, open
the series entry. Look for an index volume among its **Film/Digital Notes** rows
[S315 @2026-12-12], [S316 @2026-12-12], [S317 @2026-12-12]. Match the index to the recording
office or court and the years you need before using its book and page references.

In **Search > Books**, start with one distinctive word, such as a surname. A hit can come from
the book description or its text. If the keyword returns too many unrelated titles, turn on
**Advanced Search** and use **Title** or **Author** for a known book or creator
[S225 @2026-12-11], [S227 @2026-12-11], [S234 @2026-12-11].

For a digital-book lead, use Books search when available and record the title/edition of the volume
you actually open. Search within that volume; distinguish next-book/result navigation from page
navigation. Confirm the volume and printed page before saving a passage and attaching its citation
to supported facts. Record the item's actual viewing and downloading state in the coverage ledger.
The [Books demonstration](https://www.youtube.com/watch?v=1hPFe9IHyKQ) illustrates the handoff;
use the controls and access information actually available for the item.

If the book is restricted, record that as an access state and look for the same edition at another
holder before citing it; cite the copy you read. Sources:
[digital books 2016](https://www.youtube.com/watch?v=akqZPDs0E8w),
[500,000 books](https://www.youtube.com/watch?v=lqYLQJICzDY).

For a book marked **Protected (search only)**, try a distinctive term in Books search and
inspect any matching snippets as leads to the full volume. Confirm the passage in the copy
at the owning institution before citing it [S225 @2026-12-11], [S228 @2026-12-11],
[S229 @2026-12-11].

**Artifact:** A coverage ledger: jurisdiction, series, volume dates, Catalog URL, film/DGS/item, access route, index status and examined/unexamined.

**Check:** Relevant image-only holdings remain outstanding after a negative name search. Never calculate indexing coverage by dividing or subtracting record counts and image counts.

**Sources:** [S12](https://www.youtube.com/watch?v=MMe67JLgS08), [S14](https://www.youtube.com/watch?v=XOnRrT771CY), [S08](https://familylocket.com/finding-your-family-in-familysearch-images/), [S58](https://www.youtube.com/watch?v=LaqAID03XqM), [S59](https://www.familysearch.org/en/help/helpcenter/article/how-do-i-use-the-catalog-to-learn-more-about-the-collections-in-historical-records).

**Sources:** [S100](https://familysearch.org/en/help/helpcenter/familysearch-catalog-learning-center), [S101](https://articles.familysearch.org/hc/en-us/articles/40890974066971), [S102†](https://www.youtube.com/watch?v=H4SDdOicYjQ) (title and channel only; its transcript could not be retrieved).

### 3. Use a photographed index to browse an unindexed register

**Trigger:** The right material is digitized, but a usable searchable name index is missing.

1. Narrow Images by locality, then by town, parish or institution.
2. Look for a separate index group and a photographed index within the volume.
3. Check the index's covered years; carry its entry/page reference to the correct original volume.
4. Browse directly where the index is absent or incomplete, noting relevant relatives and neighboring entries.
5. Log every examined image range and the ranges still outstanding.

Sign in and open **Search > Images** after a name-search miss to find image-only collections.
Start with the standardized place and leave optional filters broad. In **Help me find a
collection**, add the standardized date range only when useful. Check and adjust it in **Filters**
on collection results or **Refine Search** on image-group results [S137 @2026-11-20],
[S138 @2026-11-20]. If a dated small-place search returns zero, rerun it with the dates cleared.
When the period must stay fixed, keep the date range and rerun the search for the surrounding
jurisdiction. Inspect each candidate group's actual creator and locality [S137 @2026-11-20],
[S138 @2026-11-20].

When revisiting a locality after a previous search, open **Search > Images > View recently added
images**, then use **Refine Search** for the target place, dates and series. Record the newly
listed groups you actually inspected [S169 @2026-11-22], [S168 @2026-11-22].

When a broad jurisdiction returns too many groups, choose a smaller place under
**Refine Search > Places Within**. Under **Show Advanced Search**, try a keyword that describes
the image group or use **Creator** or **Custodian** if the relevant organization is known.
Add one filter at a time, click **Update** and compare with the broader results [S154 @2026-11-21].
The same narrowing is recommended in the January 2024 interview, according to its transcript
excerpt [S153† @2026-11-21].

Use **Life Event** first when looking for an event across several kinds of records. A marriage may
be in a volume described as parish records or vital records. Add **Record Type** after identifying
the series you want [S139 @2026-11-20].

For a known Historical Records collection, open **Browse All Images** when offered, or find
**Browse Images** beside the title in **Browse all collections**. Follow the collection’s waypoints
by the divisions it actually shows, such as place, volume or surname range. Save that path in the
browsing log before opening the relevant group [S143 @2026-11-21], [S104 @2026-11-21].

Scan thumbnails at the beginning and end of each volume for a title page, contents or index.
Enlarge the opening pages and read the headings to tell entries from an index [S104 @2026-11-20].

Use the amount of writing to choose which film thumbnails to open first. According to Calzareth’s
advice in the supplied transcript excerpt, check frames with little text for a title or index and
sample denser runs for register entries [S361† @2026-12-12], [S362 @2026-12-12]. Enlarge the
selected frames to confirm the page type [S287 @2026-12-12]. Count only images read at a legible
size as inspected.

When a Tula district film contains several archive files (dela), use the thumbnail grid to find
the target file’s title sheet [S287 @2026-12-12], [S289 @2026-12-12]. According to the community
author’s advice, look near that boundary for an internal parish inventory (опись), even when
the file begins well into the film [S285† @2026-12-12], [S288 @2026-12-12]. If the inventory
gives a leaf number for the parish, go there and verify the church and year on the leaves.

If the register includes both event and recording dates, sample entries to establish which date
governs the sequence [S104]. Continue beyond the target event date when entries run by recording
date, following the 2023 advice reported in a transcript excerpt [S136†].

According to Katie Merkley’s advice, determine the arrangement before browsing individual images
[S103† @2026-11-18]. Sample headings and entries to see whether the current item runs by surname,
by date, or by one within the other. Use thumbnails or the image-number field to jump near the
target, then step through the surrounding images individually. Check the ordering again after an
item break [S104 @2026-11-18].

**Artifact:** A browsing log with group/item, index coverage, original page reference, image range, names, findings and remaining work.

**Check:** Inspect the original entry. A photographed book index and FamilySearch's searchable index are different finding aids.

**Sources:** [S08](https://familylocket.com/finding-your-family-in-familysearch-images/), [S12](https://www.youtube.com/watch?v=MMe67JLgS08), [S14](https://www.youtube.com/watch?v=XOnRrT771CY).

### 4. Check the contents behind a misleading image-group label

**Trigger:** A group's title or date range looks irrelevant or ambiguous.

1. Narrow to a tractable locality and retain plausibly relevant groups with uncertain descriptions.
2. Inspect the group's identification image and internal title/divider pages.
3. Survey its image sequence for actual dates and changes of record type; record how much you inspected.
4. Map the ranges containing the target period or series.
5. Search those ranges in detail; base exclusions on inspected contents.

**Artifact:** A group-content map: image ranges, actual dates, internal titles, record types and inspection depth.

**Check:** The tutorial warns that groups labeled as births may also contain marriage or burial material. Inspect the contents before rejecting the group.

**Sources:** [S13](https://www.youtube.com/watch?v=0Qor-XLujh4).

### 5. Carry a Catalog reference into Images and Full Text

**Trigger:** You have a film reference or a known series and want to search its digital group precisely.

1. From the Catalog entry, record physical film number, item and Image Group Number/DGS separately.
2. For an Images identifier search, use the labeled DGS/Image Group Number field rather than the physical film number.
3. Check whether that particular group is available in Full Text; image availability alone does not establish this.
4. Search Full Text with the DGS and a name/keyword; the dated sources also describe comma-separated group numbers.
5. Record both item-view and complete-group image positions when they differ.

In **Film/Digital Notes**, use the document icon with sparkles in the **Format** column of the
target row when offered [S335 @2026-12-12], [S336 @2026-12-12]. Check that the resulting Full Text
search shows that row’s DGS. Check each relevant row when a volume spans several image groups.

Match the external index’s archive, series, accession and file number against the Catalog description. In the Groß Lichterfelde probate search for Klara Ritter, the index specified Landesarchiv Berlin, Rep. 45, Acc. 1232, file 2567, court reference 6 IV 65. The first R volume ran from 14090 to 14135. The researcher reported finding file 2567 after switching to Catalog 286393 [S54]. Check the file’s own identifiers and record any locked images as an access limit (workflow 6).

**Artifact:** A crosswalk: Catalog URL, series/years, physical film/item, DGS, image URL, viewing scope and exact Full Text query.

**Check:** Each DGS belongs to the intended series and period. Confirm the document from its visible heading, date and original page content.

**Sources:** [S15](https://www.youtube.com/watch?v=BGu3IyZTvzU), [S07](https://www.youtube.com/watch?v=4M3h-bSiQGM), [S01](https://www.youtube.com/watch?v=mZc2-Z-TROw), [S09](https://familylocket.com/citing-digitized-records-on-familysearch/).

### 6. Diagnose restricted viewing separately from disabled downloading

For a NARA microfilm publication found through FamilySearch, do not plan a NARA rental: that programme ended 31 July 2009. NARA lists onsite viewing and purchase alternatives [S94 @2026-11-16]. Use the publication title, publication number and reel when seeking a NARA or library copy, and record the actual holder and access outcome [S98 @2026-11-16].

**Trigger:** An image is blocked at home, a restriction symbol appears, or Download is disabled.

1. Save the exact image message (the one shown when the image opens) and the film/DGS/item; distinguish blocked viewing from disabled downloading. The image messages and their access classes are listed after these steps.
2. Inspect Catalog notes and availability information for the authorized route.
3. Confirm that route for the specific item before arranging a library or center visit.
4. Reopen that same item through the permitted route and record the actual outcome.
5. If viewing works but downloading is disabled, inspect and transcribe the displayed record and preserve its citation.

**Privacy gate:** <!-- privacy-gate: export --> A local record download copies the selected image from FamilySearch to the user’s device. The image can name living people. Answer the privacy gate in `SKILL.md` before downloading and keep the copy on that device.

According to the presenter’s advice in the supplied excerpt, try reading a local copy when blue
outlines obscure a register entry [S324† @2026-12-12]. Use the image viewer’s **Download** control
when permitted [S327 @2026-12-12]. Match the downloaded page to its image locator and check whether
the obstruction is gone [S328 @2026-12-12].

FamilySearch's Help Center lists these image messages and their access classes [S86]:

- **"Images Available", at a FamilySearch center or an affiliate library:** sign in at either.
- **"Images Available", at a FamilySearch center only:** an affiliate library will not show the image.
- **"Images Available", at a third-party subscription site or the legal record custodian:** look there; fees may apply.
- **"Unable to Display Image":** FamilySearch lacks permission to share the image, usually because of the
  record's creator or custodian or privacy law; ask the custodian.
- **"Image Unavailable":** usually temporary, while permissions are updated; retry later.

The Catalog's restricted icon (a camera with an alert sign; older pages describe a key) and its hover
text only flag a restriction [S87]; plan a visit from the image message, not from the icon. Before a
trip to an affiliate library, check that the image message names affiliate libraries: by contract, FamilySearch cannot share every image with them [S88].

In **Film/Digital Notes**, sign in and open the plain camera on the target row to test home
viewing. A reel points to a physical film or fiche at the location listed on that row. Check
the DGS for digital access and confirm the physical holder before planning a visit
[S225 @2026-12-11], [S204 @2026-12-11], [S232 @2026-12-11].

Once the image message identifies the permitted facility type, use FamilySearch’s center and
affiliate locator to identify a matching site. Check the listing’s facility type before planning a
visit [S161 @2026-11-22], [S162 @2026-11-22], [S167 @2026-11-22].

If Fort Wayne, Indiana, is practical and the image message permits affiliate viewing
[S334 @2026-12-12], try reopening that image at the Allen County Public Library Genealogy Center,
as Diana Elder suggests [S332 @2026-12-12]. FamilySearch lists the Genealogy Center as an affiliate
library [S333 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: contact --> A call or email can disclose the user’s contact details to center staff. Answer the privacy gate in `SKILL.md` before the inquiry. Keep family names, images and record links out of it.

Open the center’s **More Information** listing for its hours and public contact details
[S200 @2026-12-11]. If the listing leaves hours or access help unclear, use the center’s
published phone or email to confirm opening hours and whether a volunteer can help open
center-restricted images during the visit [S199 @2026-12-11], [S200 @2026-12-11]. If you cannot
confirm a usable visit, try another center permitted by the image message. Keep the item
unexamined until the image opens.

If Provo is practical and you need help opening a center-restricted image, consider the BYU
Library Family History Center [S199 @2026-12-11], [S201 @2026-12-11], [S202 @2026-12-11].
Check volunteer hours for your visit as well as library hours, especially around holidays and
semester breaks [S201 @2026-12-11].

For physical film, confirm the copy by film number with the specific holder’s inventory. Plan
to view it where the copy is held. The FamilySearch microfilm circulation service has ended
[S163 @2026-11-22], [S164 @2026-11-22], [S165 @2026-11-22].

For a Salt Lake City lookup list, put copies that require the FamilySearch Library first.
Queue material you can open from home or at a verified local facility for separate sessions.
For each onsite book, record the title, author, exact volume or edition, Catalog entry link
or title number, and the copy's call number and shelf location [S225 @2026-12-11],
[S230 @2026-12-11], [S231 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: contact --> A storage inquiry gives FamilySearch Library staff the title, volume or call number and can reveal the user’s research interests and contact details. Answer the privacy gate in `SKILL.md` before the inquiry. Give staff only the bibliographic details they need.

For a book listed as **Storage**, ask the FamilySearch Library before a trip planned around
that volume whether it can be made available during the visit. Request it at **Guest Services**
on the main floor and keep the lookup pending until staff confirm availability
[S225 @2026-12-11], [S230 @2026-12-11].

If the Catalog entry offers a WorldCat link for other copy locations, follow it and retain
the matching title, creator, edition/volume and listed institutions as retrieval leads.
Check the prospective holder's own catalog or item-specific response for the needed volume,
dates and permitted access before planning a visit or request. Keep an unverified listing
separate from confirmed holdings and an inspected copy. The [Catalog demonstration](https://www.youtube.com/watch?v=0mxyz1mPVpQ)
shows this alternate-copy route; it does not establish that another institution can supply
the particular record or remove the original item's restrictions. [S56]

If the entry has no WorldCat link, search WorldCat directly by title and creator. Match the
edition and volume and confirm local access before travelling [S158], [S160].

**Artifact:** An access packet: Catalog URL, identifiers, restriction message, attempted location, permitted route and outcome.

**Check:** An access failure leaves the record unexamined. Some restrictions remain even at center/library computers, as the tutorials warn and the Help Center's classes show.

**Sources:** [S14](https://www.youtube.com/watch?v=XOnRrT771CY), [S13](https://www.youtube.com/watch?v=0Qor-XLujh4), [S86](https://articles.familysearch.org/hc/en-us/articles/41693898891931-What-are-the-image-restrictions-in-Historical-Records), [S88](https://articles.familysearch.org/hc/en-us/articles/41653513329435-Our-affiliate-library-needs-access-to-restricted-images).

### 7. Save a locator that survives item-view renumbering

**Trigger:** You save, cite, transcribe or attach a digitized image.

1. Preserve the complete image URL, including its ARK identifier and viewing query string.
2. Add the relevant people, event date, original page and docket/entry number to the supplied citation.
3. Record film/item and DGS separately.
4. Label each image ordinal with its viewing scope: individual item or complete group.
5. Reopen the saved link and compare the actual document; test both scopes when useful.

Label each saved ARK by type. A record ARK (`…/ark:/61903/1:1:…`) points to an indexed record
[S62], [S63]. An image ARK (`…/ark:/61903/3:1:…`) opens the image viewer, whose index panel can
report that no indexes are available for that image [S61]. An image ARK does not show that an
index entry exists. Never construct a record ID for a line that has no index entry.

In **Images**, open the viewing-scope drop-down and choose **View image group** when offered.
Match the image ARK and DGS across the item and group views before recording their positions
[S09 @2026-12-11], [S256 @2026-12-11].

When a saved image ARK includes `view=explore`, try the alternate viewer by opening a copy of
the link with the question mark and query string removed. Check that the same page opens and
read the alternate viewer’s image counter before using that locator. Keep the complete URL
for the view cited [S09 @2026-12-11], [S257 @2026-12-11], [S258 @2026-12-11].

In your citation for a FamilySearch image, name the specific volume and label a cited cover
as **front cover**. Give the image URL, access date, DGS and the image number and total from
the same viewer counter. Include the item number for an item-only view. If the suggested citation
mixes the two scopes, use the pair from the view you inspected. Name the identified holder of
the original separately from FamilySearch as the image provider [S09], [S259].

In the new viewer, open **Information** in the upper right (the circled **i** on a small
screen). Under **Details**, read the **Image Group Number** and pair it with the image number
and total from that view [S273 @2026-12-11], [S258 @2026-12-11].

If a deed hit lists several possible books, save its image number and viewing scope before
opening the thumbnail grid. Use the grid to find the start of the book containing the deed
and read its filmed title page. Jump back to the saved number in the same scope and read the
page number from the deed image [S273 @2026-12-11], [S104 @2026-12-11].

When FamilySearch displays a later county name for a deed, cite the recording office with the
verified county name at the time of recording. Keep the displayed county name with the
FamilySearch locator [S273], [S274].

When a county marriage-book hit opens on the entry, browse backward to the start of that volume
and read its number and date range from the filmed identification pages [S264 @2026-12-11],
[S265 @2026-12-11], [S104 @2026-12-11]. Return to the entry and zoom into its part of the frame
if the scan shows several pages. Cite the printed page with its verified volume and keep the
viewer image number separate [S265 @2026-12-11], [S266 @2026-12-11].

**Artifact:** A citation with an identifier crosswalk and any permitted local image/transcription.

**Check:** Save the same document under both viewing scopes. In the Russell County, Alabama, Orphan’s Court docket, image group 005175954, the cover is item 5 image 2 of 158 and complete-group image 830 of 1,138 [S09]. Reopen the citation and match the cover or actual entry. Include the item number or the group total whenever you give an image ordinal.

**Sources:** [S09](https://familylocket.com/citing-digitized-records-on-familysearch/).

### 8. Recover a person missed by indexed Records search

**Trigger:** Records returns no useful match, although relevant material may exist.

Before moving to Full Text, rerun indexed **Records** from the **Search** panel on the results
page. Remove a field the index may omit and change one criterion per pass. Search separately under
known maiden and married surnames. In **More Options**, try a documented spouse, parent or other
person in the corresponding field. Run a separate pass without that relative so entries that omit
the relationship remain in scope [S143 @2026-11-21], [S144 @2026-11-21], [S146 @2026-11-21],
[S150 @2026-11-21].

When the broad results contain too many unrelated matches, turn on **Show Exact Search** and
check only the reliably indexed field you want to tighten. Run a companion search with that
checkbox cleared where the spelling, place or year can vary [S143 @2026-11-21], [S147 @2026-11-21].
For an event-specific pass, click the relevant filter above the results, such as **Birth** or
**Residence**, and apply the documented place or year range [S148 @2026-11-21], [S149 @2026-11-21].

If a citation supplies an indexing batch number or a film/DGS number, use the matching
**Add Record Options** field in Records. Keep the **Batch Number** and
**Film/Fiche/Image Group Number (DGS)** queries distinct. A batch identifies an index grouping.
For a film-scoped search that misses, take the film number to the Catalog and check its image
groups (workflow 5) [S143 @2026-11-21], [S150 @2026-11-21], [S151 @2026-11-21].

**When the browser and connector disagree, use the same search surface.** Compare Records
with Records or Full Text with Full Text. Wait for the browser results to finish updating and
check the applied filters shown in the results [S149]. Confirm the collection, query spelling,
dates, place and exact-match settings across the two routes. Use an accessible record known to be
in the same collection and index as a control query. If the routes still disagree or one cannot
apply a needed filter, log the coverage you verified on each route.

When a patronymic is unreliable but a given name is distinctive, run a given-name-only search
within the indexed film for the reported home parish. Verify that the film search control is
offered in the user’s account. If it is absent or the index misses, browse the parish volume
so the later parish’s results do not stand in for a search of the childhood household [S177].

For a plausible hit, use the paper icon to open the indexed details and citation. Use the camera
icon when available to inspect the linked image for fields the index omits. Record which view
supplied each fact [S143 @2026-11-21], [S144 @2026-11-21].

When a FamilySearch baptism index for a deceased person names a Surrey parish but has no image,
try Findmypast’s **Surrey Parish Registers Browse** [S338 @2026-12-12], [S339 @2026-12-12]. Use the
indexed parish and year to choose the baptism register, then turn to the indexed baptism date.
Compare the entry and the index before citing the register.

When a FamilySearch index hit for a historical Stockholm marriage lacks a register image,
try the parish marriage books in ArkivDigital [S345 @2026-12-12], [S346 @2026-12-12]. Use the
indexed locality, year and any register reference to choose the volume. Compare both spouses’
names and read the year on the register image before assigning the entry.

When a baptism index presents two given names as one person’s name, inspect the register for a
conjunction or a symbol such as an ampersand between the names and a plural relationship word.
Read those details together to decide whether the entry names two children [S338].

When a FamilySearch indexed marriage date differs from the parish register, record the indexed
date and the date written in the entry with their locators [S248], [S249]. If a year appears in
pencil or in a different hand, record its wording and position as a possible annotation. Compare
the handwriting with nearby entries and keep the year open if it rests on the annotation alone
[S248], [S250].

When a Records result for a deceased person shows the **Family Tree hints** icon, open it to
see the suggested Tree profile in Source Linker [S209 @2026-12-11], [S210 @2026-12-11]. Treat the
profile as an identity lead. Compare its dates, places and relatives with the record before
accepting the match.

When a MyHeritage or Findmypast hint credits FamilySearch for a historical-record index, use the
collection title and the deceased subject’s indexed details to find the corresponding entry in
FamilySearch Records [S192 @2026-12-11], [S193 @2026-12-11]. Match the event and any film or page
reference, then check for the image. Count the shared index entry once across both sites.

If you still need to search a specific record set, use **Search > Records > Find a Collection**
with its title or keywords. If the title is uncertain, use **Browse all collections** and filter
by collection type, place and date. Open the collection page and use its own search fields, if
offered, to keep the indexed query scoped to that collection [S143 @2026-11-21], [S144 @2026-11-21],
[S135 @2026-11-21].

Based on the available excerpt, when a subscription site lists a record you need, compare its locality, years and record type with the FamilySearch collection listing. Use any volume and entry references to check that the same entry is present. Record separately whether you found an index entry and whether the corresponding image opened through authorized access. This guidance is based on the available excerpt. [S376]

Read the collection description and open **How to Use This Collection** for its Research Wiki
guide. Check which series, places and years are included. Use any search tips and sample images
provided to choose fields or browsing waypoints. Record the collection URL and its relevant
coverage before interpreting a miss [S142 @2026-11-21], [S143 @2026-11-21], [S145 @2026-11-21].

If an index finds one child’s baptism but misses a sibling expected at the same congregation,
keep the missing baptism open [S220 @2026-12-11], [S221 @2026-12-11]. Use the hit’s linked image
or film and item reference to identify the register. Browse the congregation’s register volume
that covers the missing child’s likely baptism years [S222 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Full Text sends the historical subject’s name, search terms and selected filters to FamilySearch. Answer the privacy gate in `SKILL.md` before submitting details about anyone who may be living.

1. Open Full Text from the main Search menu, or from the full-text icon in a Catalog entry. It has been a standard search tool since 30 August 2025; it started in FamilySearch Labs in 2024, so older tutorials may show it there [S87], [S89].
2. Start with a surname or distinctive documented name.
3. Compare keyword search with the Name field; recognized-name search can miss words present in the transcript.
4. Try documented initials, abbreviations, spelling variants and name order.
5. Temporarily remove a group restriction, then add place and time filters incrementally.

After saving a broad Full Text query, narrow its results using **Collection**, **Year**,
**Place** or **Record Type** in the sidebar [S90 @2026-12-12]. Select the county in the **Place**
results filter when the goal is to limit collection geography [S337 @2026-12-12],
[S176 @2026-12-12]. The filter uses collection metadata. The **Place** search field can also
match locality mentions in the transcript [S176 @2026-12-12].

For a deceased person with a distinctive full name, run the same Full Text name query for each
county where the person lived or transacted business [S354 @2026-12-12]. Set the **Place** results
filter to each county in turn [S90 @2026-12-12]. Look for judgments in available court collections
alongside the deeds and other transactions [S354 @2026-12-12], [S323 @2026-12-12].

After a full-name pass in a known historical court order book, run a separate given-name-only
query within the same image group [S335 @2026-12-12]. Put the single name in **Keywords** to
search the transcript [S176 @2026-12-12]. Compare the additional results with the full-name
hits using the court session and the roles shown on the page.

Switch from Full Text back to indexed Records for the parish and parent searches that follow. For a common surname in English parish registers, search the whole parish through the first census naming everyone. Try the observed spellings and a one-character wildcard, leaving the given name and relatives blank [S50]. Include burials when reconstructing children. A burial explicitly recorded that a child had never been baptized, explaining why a baptism-only reconstruction had missed him [S128]. Group entries provisionally by household and inspect the images before treating identical rows as twins or duplicate filming.

For a couple’s children, search indexed Records with the principal name blank. Enter the father’s name, the mother’s given name and the locality [S28], [S29]. Test place and collection filters separately [S30]. If an exact relative field produces no results, release one field at a time and inspect the indexed spellings [S31]. Compare each candidate’s dates, residence and siblings with the family. Rerun the search when an index gains parent fields [S127], and check for an existing Tree entry before adding a family [S29].

**Artifact:** A query matrix with exact query, search surface, scope, observed count, image links and rejected identities.

**Check:** Confirm candidates from the image and context. A name appearing in text does not establish the candidate's identity.

**Sources:** [S01](https://www.youtube.com/watch?v=mZc2-Z-TROw), [S03](https://www.youtube.com/watch?v=NUwBg94RXdk), [S89](https://www.familysearch.org/en/blog/full-text-search-leaves-familysearch-labs).

### 9. Test Full Text operators with a baseline

**Trigger:** A common name produces excessive results, or spelling is uncertain.

1. Save a plain-query baseline.
2. Compare a quoted name/phrase with that baseline.
3. Test every intended required keyword with its own plus prefix, for example `+John +Smith +Ohio`, as Sorensen describes.
4. Test exclusions and wildcard variants separately, such as `-Ohio` or `Jens?n`; keep wildcards outside quotation marks.
5. After each change, inspect representative hits and record what the syntax actually required.

When a quoted full name narrows the search [S337 @2026-12-12], read the matched words before
recording an exact name match. The quoted **Name** search can return the surname first. A quoted
**Keywords** search can include an intervening word between the name parts [S176 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before submitting to FamilySearch Full Text Advanced Search, verify and clear the exact quoted terms, including any names, and all active place, year, collection and record-type filters. Clear every identifying detail and obtain additional permission from each living person whose information would be disclosed. Keep the query local if its scope or clearance is unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Based on the available excerpt, a *Family Tree Magazine* article tried joining quoted terms with `AND` to narrow a Full Text query. With the filters fixed, run the quoted `AND` query in **Advanced Search**. Compare it with the saved plain and individually plus-prefixed runs. Read the matched passages, note hits containing only one term, and record what happened for that query. This guidance is based on the available excerpt. [S376]

When a word may end several ways, put an unquoted `*` after its stable beginning and compare
the hits with the plain query. Read the matching passages to see whether the broader endings
added relevant records [S175 @2026-11-22], [S176 @2026-11-22].

**Artifact:** An operator comparison table: exact syntax, counts, sample image links and observed behavior.

**Check:** Compare a single required word with every intended term prefixed individually. In Cross’s demonstration, a search for George Stephenson with only `+Mary` returned records mentioning Mary alone [S01]. Sorensen demonstrated a separate plus for each required term [S07]. Inspect matching text beyond the first hits and record what the quoted and unquoted versions returned.

**Sources:** [S07](https://www.youtube.com/watch?v=4M3h-bSiQGM), [S01](https://www.youtube.com/watch?v=mZc2-Z-TROw), [S03](https://www.youtube.com/watch?v=NUwBg94RXdk).

### 10. Turn a page hit into the complete document

**Trigger:** A useful Full Text hit has difficult handwriting, a continuation or an appealing AI summary.

1. Save the original image, citation, DGS and image number before extracting text.
2. Inspect images before and after the hit for continuations and connected pages that omit the search name.
3. Mark the document's start/end and distinguish separate transactions on the same page.
4. Compare material names, dates and legal roles in the AI transcript with the image; preserve uncertain readings.
5. Build any summary from the corrected reading of that document.

When a declaration search in Full Text lands on the volume’s photographed front index, find
the name under its surname heading and use the written page reference to open the declaration
in the same volume [S242 @2026-12-11], [S245 @2026-12-11]. If the images skip that page, log the
jump in written page numbers and keep the declaration outstanding [S242 @2026-12-11]. For Utah
County’s *Declarations of Intention*, vol. 1 (1859–1865), use DGS 100536681 [S244 @2026-12-11].

Open the result and scroll the transcript pane to the highlighted passage. Use the viewer’s
translation or summary, when offered, to locate a passage for closer reading. Check names,
dates and legal roles against the original image, including the adjoining page where the
passage continues [S172 @2026-11-22], [S175 @2026-11-22], [S176 @2026-11-22].

If the matching line is hard to locate on the page, turn on **Show Keywords** when offered.
Use the highlight on the image to find the line and read the words in the original
[S251 @2026-12-11], [S176 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: export --> Saving a transcript copies names, dates and relationships that may concern living people from FamilySearch to the user’s device. Answer the privacy gate in `SKILL.md` before taking a local copy.

Use the transcript’s own copy or download control to save an unedited working copy on the
user’s device. Label it machine-generated and keep it with the matching image locator [S175 @2026-11-22], [S176 @2026-11-22].

Open plausible text hits even when the displayed record types omit the document you seek, as in
Kaisa Kyläkoski’s February 2025 account of an insurer’s deceased-customer list filed under
*North Carolina Supreme Court Case Files* [S178].

Check whether the two sides of a spread were filmed in separate runs. In a baptism-register discussion, a contributor paired image 412 with images 293 and 294 for the pages before and after it. The contributor could not view the baptism itself on FamilySearch and suggested checking Archion [S55]. Use headings, written page numbers and entry sequence to verify each join. Cite each image used.

**Artifact:** An image sequence, document-boundary map, original/corrected transcript and source-linked summary.

**Check:** Every material claim traces to an image. A page summary can combine several documents, and a deed-book entry may be a clerk's copy. FamilySearch's Help Center says transcript editing is disabled while Full Text is updated and may stay unavailable afterwards [S90 @2026-11-12], so no editing button is required by this workflow.

**Sources:** [S01](https://www.youtube.com/watch?v=mZc2-Z-TROw), [S03](https://www.youtube.com/watch?v=NUwBg94RXdk), [S07](https://www.youtube.com/watch?v=4M3h-bSiQGM), [S05](https://familylocket.com/ai-and-familysearch-full-text-search-working-together-to-make-discoveries/).

### 11. Search roles, associates and property clues

**Trigger:** The principal name index omits a woman, witness or person who was not the main party.

1. Search documented name variants in relevant probate, deed and other Full Text material.
2. Record occurrences as daughter, witness, trustee, appraiser or wife releasing dower.
3. Search associated people, distinctive land descriptions, waterways and neighboring property names.
4. Expand into historically relevant adjoining jurisdictions or migration destinations.
5. Keep each person's exact role and pursue separate documents for a proposed relationship.

When a historical deed found in Full Text names the subject as an heir, enter the former
landholder and everyone the deed names as that landholder’s heir in the role table, including
people whose surnames differ from the subject’s [S294], [S295].

When Latin American parish records leave a gap, search **protocolos** by the person’s name and
the relevant locality. Check that Full Text covers the notarial series before querying. For
example, the *Mexico, Protocolos Notariales, 1600–1909* collection includes wills, guardianship
records and mortgages from several states. Check the locality and years in the series you open
[S172 @2026-11-22], [S173 @2026-11-22].

For a document copied into a notarial volume, search the person or place without enforcing the
original event’s year on the host volume. Cite the host volume and record the date stated on
the enclosed document separately [S172].

When tracing someone before their first documented appearance and their origin is unknown,
run the name in **Full Text** for the known county first. For the pre-arrival search, keep
the same name query and clear both the **Place** search field and any **Place** results
filter. Compare earlier hits with the known person's records before assigning them
[S233 @2026-12-11], [S90 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The residence query sends the spouse’s name and estimated marriage years to FamilySearch. A surname follow-up there sends the other spouse’s maiden surname and the county. Answer the privacy gate in `SKILL.md` before submitting details about anyone who may be living.

When a historical marriage record is missing and one spouse’s parentage is unknown,
search Full Text for the other spouse’s name around the estimated marriage date. Leave
the county open [S176 @2026-12-12]. If a dated record places that spouse in a new county,
look there for families with the first spouse’s known maiden surname [S360 @2026-12-12].
Log those families as parentage candidates and leave the marriage location open.

To find a historical locality mentioned in records kept elsewhere, enter its name in
**Keywords** under **Full Text > Advanced Search**. Leave the **Place** search field blank
and clear any **Place** results filter [S235 @2026-12-11], [S90 @2026-12-11], [S238 @2026-12-11].
Try abbreviated and spelled-out place names in separate queries. Compare quoted phrases with
unquoted searches [S235 @2026-12-11], [S238 @2026-12-11]. Read each matching passage to see
what the named place refers to.

When an emigrant’s surname yields no usable hit, search the documented home locality as a keyword
in the destination’s available naturalization or court records. Use the destination as the search
scope and inspect the pages to see whose origin the place names [S178], [S174].

When a deceased emigrant has a documented German home town, run a separate **Keywords** search
for the town in the relevant U.S. probate collections [S251 @2026-12-11], [S238 @2026-12-11].
Read the estate distribution papers to see whom the town name refers to and record each stated
relationship. Keep an heir’s residence separate from the decedent’s birthplace
[S251 @2026-12-11], [S252 @2026-12-11].

For a historical naturalization search, use workflow 5 to run a name query in the court’s general
minute books even when dedicated naturalization volumes exist. Read each hit in context. Record
jury-list appearances and other court business with their dates and the roles shown. Require an
entry documenting the naturalization stage before recording that event [S242], [S243].

**Artifact:** A role/FAN table: person, documentary wording, role, date, jurisdiction, image link and next research question.

**Check:** Association is not automatically kinship. Keep stated relationships separate from inferred ones.

**Sources:** [S05](https://familylocket.com/ai-and-familysearch-full-text-search-working-together-to-make-discoveries/), [S06](https://www.legacytree.com/blog/familysearch-full-text-search-finding-hidden-records-with-ai), [S03](https://www.youtube.com/watch?v=NUwBg94RXdk).

### 12. Make Simple Search match the expected record

**Trigger:** A natural-language search is excessive, sparse or irrelevant.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The query sends the subject’s name and any dates, places or relatives’ details to FamilySearch. Answer the privacy gate in `SKILL.md` before submitting details about anyone who may be living.

1. Describe person, full geographic location, event and approximate date/range in one concise query.
2. Add relatives or distinguishing facts only when they would plausibly appear in that record.
3. For excessive results, add one relevant detail or apply a record-type filter.
4. For sparse results, remove detail; for irrelevant results, revise the query to match the document.
5. Try historical vocabulary explicitly when semantic matching fails, such as cordwainer alongside shoemaker.

For a distinctive full name, run a separate Simple Search using the name alone. Leave dates
and places out of the query [S04 @2026-12-12]. Then narrow the results from the sidebar with
**Collection**, **Year**, **Place** or **Record Type**. Use **Place** to isolate hits labeled
for the locality you want to review [S04 @2026-12-12], [S90 @2026-12-12].

When namesakes appear, keep screening later results within the chosen filters. Elder’s Simple
Search returned both namesakes and additional records for her subject on later pages [S04].

If a Simple Search still misses the expected record, switch to **Advanced Search** and enter
the known name, place and year range in their own fields. Compare the two runs before adding
a collection or record-type filter [S172 @2026-11-22], [S174 @2026-11-22].

**Artifact:** Query versions, filters, retained image links and a table separating same-named candidates.

**Check:** Inspect the image and compare identities. A second spouse need not occur in a first-marriage record. S02's PID-only search suggestion was untested and is excluded.

**Sources:** [S02](https://www.youtube.com/watch?v=_szy7VbYPjE), [S04](https://familylocket.com/tips-for-using-the-new-familysearch-simple-search-tool/).

### 13. Classify zero results and leave a repeatable retry

**Trigger:** Several sensible query variants still find nothing useful.

1. Check the Full Text collection list for the relevant place, series and period.
2. Cross-check Catalog holdings and separate absent holdings, images without Full Text, restricted access and recognition/query failures.
3. Use indexed Records or browse the image group when the material exists outside Full Text.
4. Save exact queries, filters, groups and a dated coverage observation.
5. Set a revisit date and rerun the saved searches when material may have been added or processed.

Full Text covers only part of FamilySearch's image collections, and more are added over time. For step 1,
use the tool's Find a Collection field or Browse all collections option [S89], [S90].

For cemetery records, start with a keyword and locality, according to the presenter’s advice in the
supplied excerpt [S322† @2026-12-12]. In **Search > Full Text > Advanced Search**, enter `cemetery`
in **Keywords** and the target locality in **Place**. Leave **Name** blank for this pass
[S323 @2026-12-12], [S90 @2026-12-12]. Inspect the page to distinguish a cemetery record from a
mention of a cemetery in another series. Keep the holdings search open after a miss.

If Full Text misses within a county will or court book, browse the same volume’s images even when
its group is searchable [S211 @2026-12-11], [S130 @2026-12-11]. For a will, find the testator in the
photographed volume index and turn to the book page it cites (workflow 3). If a court book has no
usable index and the question warrants it, read the relevant range line by line. If you stop after
Full Text, log the unbrowsed range as outstanding [S211 @2026-12-11].

On a revisit, check **Search > Records > Browse all collections** and sort **Last Updated**
newest first. On a narrow screen, open the combined **Records & Last Updated** control first.
Filter for the target area and series. Inspect actual coverage before rerunning the saved
query, because the list’s update date applies to a collection [S166 @2026-11-22], [S167 @2026-11-22], [S168 @2026-11-22].

When revisiting a missing historical county marriage after an index update, also check
**Research Help** on each established spouse’s profile for new record hints
[S300 @2026-12-12], [S301 @2026-12-12]. Open the underlying marriage entry for any plausible hint
and keep the county search open if no hint appears [S296 @2026-12-12], [S297 @2026-12-12].

Where Full Text offers an option to include limited-access content, record its displayed
label and state with the query. The [July 2026 demonstration](https://www.youtube.com/watch?v=gX-d5Szg9XY)
shows restricted items appearing in the result list while their images remain blocked.
Compare the same query with the option changed when useful; a zero in a view excluding
those results does not establish absent holdings. This records visible result scope,
not which material the backend searched. Save any restricted hit's displayed details
and locator as an unviewed lead, then use workflow 6 to check its actual access route.
The hit does not establish the person's identity or the document's contents. Confirm
the control actually offered; the demonstration is not a current interface guarantee. [S57]

When the image message permits viewing on site (workflow 6), sign in at the permitted FamilySearch
center or affiliate library and rerun the same Full Text query for the deceased subject against
the same image group [S264 @2026-12-11], [S265 @2026-12-11], [S267 @2026-12-11]. Record whether the
group returned hits and whether the target image opened as two separate outcomes. If Full Text
still misses but the images open, browse the group before closing the search.

**Artifact:** A coverage/retry log: attempted surfaces and queries, available groups, access state, inspected range, outstanding work and revisit date.

**Check:** Zero hits record a query or coverage limitation. They do not establish that the person or document is absent.

**Sources:** [S02](https://www.youtube.com/watch?v=_szy7VbYPjE), [S01](https://www.youtube.com/watch?v=mZc2-Z-TROw), [S03](https://www.youtube.com/watch?v=NUwBg94RXdk), [S05](https://familylocket.com/ai-and-familysearch-full-text-search-working-together-to-make-discoveries/), [S89](https://www.familysearch.org/en/blog/full-text-search-leaves-familysearch-labs), [S90](https://articles.familysearch.org/hc/en-us/articles/41171158944667-How-do-I-use-Fulltext-Search).

### 14. Attach a family record by changing Source Linker's focus

**Trigger:** A proven relative is present in the record but absent from the displayed Tree side.

1. Compare the record image with the intended Tree IDs before accepting the alignment.
2. Align an unmatched name with the established person; do not create a duplicate merely because the person is not displayed.
3. Change the focus person to expose the relevant family: for example, from groom to bride to reach her father.
4. Compare and attach each established match, supplying a reason statement.
5. Recheck the attached people by ID; changing focus alone does not move an existing attachment.

Before using Add, or creating a profile for a name-only person (a bride's father, a tree-extending
hint, a census household member), research them: full name, birth year, a birthplace below country
level, relatives, a married woman's maiden surname and unindexed details on the image. Then search
the Tree yourself and add any existing profile by PID. An empty Possible Duplicates list is not a
negative. Matching uses only the data present. Presenters report that Source Linker checks the
indexed name and does not rerun after corrections. Sparse, married-name or misindexed profiles may
go unsuggested. Vary spouse, parents, place level and name forms. For siblings or a married
woman's children, search surname, place, birth range, father's full name and mother's given name. Log
a record already attached to relatives under other PIDs as a duplicate lead. Hits remain candidates
until records compare them. Sources: [data](https://www.youtube.com/watch?v=90K2gSBXwnI),
[duplicates](https://www.youtube.com/watch?v=I5fM1NbPnWw),
[flags](https://www.youtube.com/watch?v=6jKakuqa6iI),
[merging](https://www.youtube.com/watch?v=1T0bnDx_Ya0),
[prevention](https://www.youtube.com/watch?v=MmtHSlQ34h4),
[Source Linker](https://www.youtube.com/watch?v=48yoEQ0t0ow),
[hints](https://www.youtube.com/watch?v=cCehdMnGJgM),
[skills](https://www.youtube.com/watch?v=ShK2QJAfdN0),
[adding](https://www.youtube.com/watch?v=x270_BdSHaA),
[placeholders](https://www.youtube.com/watch?v=XZp1tyYAJc4),
[Holtby](https://www.youtube.com/watch?v=XcGpE1bxzV8),
[extraction duplicates](https://www.youtube.com/watch?v=pdqsz950wnc),
[misindexed family](https://www.youtube.com/watch?v=EQu60tXwvvA).

Before acting on an unfinished attachment, check what the indexed row represents. A lodger can be a real person outside the family, while an employer or a stray number can be indexed as a person by mistake [S43]. Leave plausible relatives unattached while their identity or living status remains unresolved. A sibling’s recent birth is a reason for caution and supplies no evidence of the other person’s death.

Never set Deceased, a birth year or another required field without evidence just to make an add or
attach succeed. A profile marked deceased normally becomes public in the shared Tree, where any user
can see and edit it [S64], [S65]. The user can set it back to living only if they created the record
and no one else has contributed: Edit → Living → Save makes it private again. Otherwise Save opens a
request form; the user explains the change and submits it, and a FamilySearch system administrator
reviews it [S85].
If the tool cannot express the record or the chosen scope, keep the change queued in the working
packet, and never switch to another tree or scope to make the write succeed.

Before any write, check which tree holds the profile. An uploaded GEDCOM becomes a separate user
tree whose people have their own person IDs; editing them does not change the shared Family Tree
[S78]. Open the person in the uploaded tree and in the shared Family Tree, for example in two tabs,
and compare the IDs. A different ID means a separate copy that changes only that tree. The shared
Family Tree's ID means the edit changes the shared tree. Person IDs distinguish records, not
visibility: check the selected tree, its privacy settings and the person's living or confidential
status before describing an edit as private. Living people in a family group tree are separate records from your own
private copies, and the two cannot be merged [S81]. [S77]

A family group tree does not shield deceased ancestors. Deceased people in it are the public
Tree's profiles, so any user can edit them and those edits show in the group tree; a deceased
ancestor cannot be moved into group-only view. The exception is confidential people copied from
your private list, who are visible only to the group [S82]. What the group adds is shared access
to living people: every member can see and edit living relatives that other members add, and
their stories, photos and recordings can be restricted to the group by setting each Memory
to Private and selecting that group [S82], [S83]. Do not use a group tree
to protect research from outside edits. [S77]

**Privacy gate:** <!-- privacy-gate: link --> Linking a Full Text result sends the record reference, any source notes and the profile association to FamilySearch and the profile’s audience. The linked record can disclose living people. Answer the privacy gate in `SKILL.md` before attaching it.

For a confirmed Full Text hit, open the result's document view and attach the image as a source to
the verified Tree PID. Use that view's attachment control without waiting for an indexed record or
a Source Linker match. Use Source Box if staging the citation for later [S129 @2026-11-20],
[S130 @2026-11-20]. Reopen the intended profile's **Sources** and verify the image and locator.

**Artifact:** An attachment checklist: record/image URL, named person, documentary role, Tree PID, attachment and reason.

**Check:** The right person is attached, not merely a same-named person on the visible screen. The transcript's focus controls are a 2024 observation.

**Sources:** [S16](https://www.youtube.com/watch?v=48yoEQ0t0ow).

For an indexed household record, distinguish the display title from each named participant's
attachment to a Tree PID. Retitling the source does not correct a wrong participant link;
use the identity and copied-fact checks below. This distinction comes from the
[person-page sources demonstration](https://www.youtube.com/watch?v=0G7cwls5N8U), without
adopting its speculation about hint algorithms or a universal source-object structure.

### 15. Detach a wrong source and inspect copied facts

For a compiled-family lead, search the title *Family Group Record Collection—Archive Section, 1942–1969*. FamilySearch’s 2013 guide describes sheets arranged by family surname and then head of family [S93]. Follow the current catalogue or collection entry to the sheets actually available and preserve the submitter and references. Keep the sheet’s family assertions separate from the records it cites [S97].

For an oral-history pedigree in FamilySearch Genealogies, save its locator and cite it as a derivative of an interview. Cite the recording for a passage only after matching it to the derivative, confirming the speaker and hearing the passage under verified access and release terms for that listener and purpose, even if the narrator is deceased. If you have only the pedigree or a transcript, cite the version you examined and leave the speaker’s exact words and the reported relationship open for comparison. [S373]

When following an older CET discussion, look for **User Trees**: the official feedback group announces the retirement of the CET terminology [S92 @2026-11-16]. Use the User Tree route and its controls described below; the older label is not a separate current tree product [S96 @2026-11-16].

**Trigger:** A historical record has been attached to the wrong Tree person.

1. Compare birthplace, parents, dates and other identifying details; save the record URL and affected PID.
2. Detach the demonstrably wrong attachment with a specific explanation of the conflicting identities.
3. Inspect Other Information and other affected fields for facts copied while the source was attached.
4. For each copied fact, check whether other evidence supports it before removing or correcting it.
5. Inspect the remaining sources, facts and change trail.

Before weighing, detaching or rejecting near-identical or legacy sources, classify each one by film,
collection, provider and contributor. City, county and state registrations, or a register and its
bishop's transcript, are separate copies that may differ. Keep distinct applicable copies; detach a
demonstrably inapplicable attachment with the identity conflict recorded, and remove a redundant copy
only after preserving the locators it carries. A double extraction, provider indexes of one image,
or parallel registrations from one informant are not independent corroboration. Treat Ancestral File,
IGI, Pedigree Resource File, Genealogies hits, inherited GEDCOMs and Legacy sources as compiled or
derived claims. Follow an extraction to its register and a submission's patron film to its informant.
Compare a GEDCOM's people with existing profiles rather than bulk-loading it. These leads verify
nothing. Sources: [history](https://www.youtube.com/watch?v=Q4YYIXVwfGE),
[descendants](https://www.youtube.com/watch?v=9Q4qYeK5DTg),
[duplicate sources](https://www.youtube.com/watch?v=IkVGqNpzDUs),
[relationships](https://www.youtube.com/watch?v=PL3LBCW5D6c),
[sources](https://www.youtube.com/watch?v=W-FMXSswYAY),
[Source Linker](https://www.youtube.com/watch?v=48yoEQ0t0ow),
[Q&A #2](https://www.youtube.com/watch?v=Ab53jSpnN6g),
[genealogies](https://www.youtube.com/watch?v=V36wK8VQhu0),
[same name](https://www.youtube.com/watch?v=dlFJ4BKQyOg),
[IGI](https://www.youtube.com/watch?v=HrQhzcfNHmY),
[compiled](https://www.youtube.com/watch?v=1E6zygUP02I),
[Tree history](https://www.youtube.com/watch?v=8Q4gESv4aJ0),
[double extraction](https://www.youtube.com/watch?v=6K9ZF5aunMs). For exporting or importing a
GEDCOM, see [Export research findings to a GEDCOM file without changing what they prove](gedcom-research-export.md).

When an IGI clue is incomplete, search the indexed **International Genealogical Index (IGI)**
collection in Records and follow its **Contributed International Genealogical Index** link to
Genealogies for submissions. Log which route supplied the hit. For an indexed entry without an
image, copy the microfilm number from the record details and search it in the Catalog. Record the
underlying register and its locator if you can inspect it [S155 @2026-11-21], [S156 @2026-11-21],
[S157 @2026-11-21].

In an indexed IGI result, expand **Document Information** and record the **Indexing Batch**
number if present. Follow the number if linked or run the collection’s **Batch Number** search
to look for relatives or associates indexed in that batch. Identify the underlying register
before treating a neighboring hit as part of the same family [S170 @2026-11-22], [S171 @2026-11-22].

**Privacy gate:** <!-- privacy-gate: export, upload --> Exporting a GEDCOM from Ancestry or MyHeritage
and uploading it to FamilySearch moves everyone in the tree, including anyone who may be living;
answer the privacy gate in `SKILL.md` first and record the tree's Settings visibility.

For a tree on FamilySearch that only you control, upload a GEDCOM at **Family Tree > Manage
Trees**; export it from Ancestry or MyHeritage, or build it in desktop software [S79]. The upload
becomes a User Tree in the Genealogies collection. You and the people you invite can edit it, and
the shared Family Tree stays untouched [S78], [S84]. In Settings, mark it private to keep it out
of Genealogies search; a public tree shows its deceased, non-sensitive people in search. A private
tree becomes public after two years with no activity; signing in or a contributor's edit resets
that clock [S80]. The tree is a workspace, not evidence: it holds derived claims, like any
compiled tree. Use **Review Matches** as a list of people to compare with existing Family Tree
profiles, check each match against its sources, and do not push the tree's people into the Family
Tree in bulk [S79]. [S77]

Do not use the Help Center's GEDCOM upload route (Search > Genealogies > Upload Your Individual
Tree) for this tree: it adds the file to the Pedigree Resource File, where all FamilySearch users
can search and view it and others cannot change it [S91 @2026-11-12].

If the signed-in home page offers an **AI Research Assistant** suggestion, open its review
and read the record it uses. Compare dates, places and relatives with the established
person. Verify any proposed relationship in the record before sending it to the attachment
workflow [S181 @2026-11-22], [S182 @2026-11-22].

Do not enter tentative facts to generate hints. Hints match the data already on the profile, so a
hint that agrees with a guess or a merged-in fact is circular confirmation. Give each reviewed hint an
explicit disposition. Attach a confirmed match. Mark a wrong-person hint not a match, with a reason
naming the PIDs and two or three conflicting facts. If you cannot decide, leave the hint rather than
attaching it. If a detach warning says the record is attached to another profile, compare both
profiles, then merge established duplicates or detach and reattach; do not dismiss an applicable hint
to clear the warning. Review dismissed hints from time to time, because any dismissal reflects the
facts known then. Sources: [merging](https://www.youtube.com/watch?v=1T0bnDx_Ya0),
[record hints](https://www.youtube.com/watch?v=uz2GFqSdOe0),
[helper resources](https://www.youtube.com/watch?v=78j4yZg2a4A),
[best practices](https://www.youtube.com/watch?v=Ry_RUrAQEzw),
[Q&A](https://www.youtube.com/watch?v=cDFvH7i36xY),
[evaluating hints](https://www.youtube.com/watch?v=F_sCTFN-c0o). Labels date from 2017–2026; do not
assume a disposition trains future suggestions.

When a hint could fit same-named people from the same place and time, compare each candidate’s
documented siblings, aunts and uncles, neighbors and other associates [S296], [S297], [S210].
First cousins can share a name, approximate age, locality and grandparents. Keep the hint
unassigned while both households fit, and verify any parent–child link the hint would add.

Before keeping or counting a profile's alternate names, trace each one to a record. A stack of
alternate birth names with no separate birth sources may only reflect repeated submissions. Do not
cite them as several attested spellings, and do not choose among them before finding the birth or
christening record. Record a name the person actually used (nickname, alias, informal or legal
change) as an alternate name or name fact. Keep a clerk's phonetic renderings in a running note, not
as also-known-as names. Neither [Tanner's guide](https://www.youtube.com/watch?v=Y4vkJheOo80) nor the
[name building-blocks talk](https://www.youtube.com/watch?v=QeO_nPCPofI) gives a test for which
category a form belongs to.

**Artifact:** A correction log: record URL, PID, detachment reason, copied facts inspected, corrections and supporting evidence.

**Check:** The Source Linker webinar explicitly says detaching a source does not automatically delete a residence copied into Other Information. Detachment alone is not a complete correction.

**Sources:** [S16](https://www.youtube.com/watch?v=48yoEQ0t0ow).

### 16. Untangle a profile containing several same-named people

**Trigger:** Dates, spouses, children or places suggest that distinct people were merged.

**Privacy gate:** <!-- privacy-gate: link, publish --> Profile changes can send details, kinship links, source associations and notes about living relatives to FamilySearch and the shared Tree’s audience. Answer the privacy gate in `SKILL.md` before saving, and keep unapproved details in the working packet.

1. Load the full change history to its earliest entries and record surviving/deleted IDs for each merge.
2. Open each deleted person's history; reconstruct its earlier relatives and facts in a comparison table.
   If a nested history is incomplete or unavailable, reconstruct dated spouse/child groups from inspected
   records in a separate comparison. Check the men's identities as well as the women's: an apparent
   duplicate-wife problem may arise from conflated husbands. Repair an established husband conflation
   without treating it as a decision on any still-unresolved wife identity.
3. Research the proposed distinct identities before choosing which IDs to restore; true duplicates stay merged.
4. Using the available restore/unmerge route, restore only the established distinct identities, then allocate facts, sources and relationships to the correct profiles.
5. Add the reasoning/report and an alert note explaining the confusion; record final PIDs in the local comparison document.

On the website, open **Details > Latest Changes > Show All** for the surviving PID. Start with
the unfiltered history and keep scrolling until no older entries appear. Read the earliest
available entries before filtering for merges [S119 @2026-12-12], [S17 @2026-12-12],
[S302 @2026-12-12]. Work forward from the oldest merge and open the linked deleted person's
profile in a separate tab to compare its PID and name with the survivor [S17 @2026-12-12],
[S303 @2026-12-12].

In **Merge Analysis**, read the deleted profile’s pre-merge relationships and sources alongside
those of the survivor [S304 @2026-12-12]. If that comparison is unavailable or incomplete, use
the deleted PID’s own change log to look for earlier source entries as well as parent, spouse
and child links missing from the profile summary [S17 @2026-12-12], [S311 @2026-12-12].

Before merging, untangling or relying on a shared profile, read its change log back to the earliest
entries. Record the intended identity: creator, name, vitals, parents and the record it came from (a
marriage-only profile suggests an extracted marriage). Compare candidates and the current profile
against that baseline. Keep the relationships that fit it, and connect detached relatives to their
correct partner. Note when each parent set was added, and look for repeated vital edits without new
sources. Such churn marks a contested profile but does not show which version is right. The cited
presenters describe a 2012 entry credited to FamilySearch as migration from new.familysearch.org
with the contributor withheld, not as verification; check the actual history entry. They also
report that old-system combinations can appear at creation and that earlier-system changes are
absent from the visible log, so verify the history actually available. This baseline method is the
presenters' own practice, and the original identity can itself be wrong. Sources: [merge experience](https://www.youtube.com/watch?v=92Psj3REPs0),
[resolving](https://www.youtube.com/watch?v=lJSDH-L86oE),
[diagnosis](https://www.youtube.com/watch?v=JP3dSfdloK4),
[intended identity](https://www.youtube.com/watch?v=RZeqgY47zdA),
[sticky problems](https://www.youtube.com/watch?v=sxEZVAooC58),
[change log](https://www.youtube.com/watch?v=ZxMCU1RJuyk),
[Hepton](https://www.youtube.com/watch?v=_KXxDk7JNrM),
[double trouble](https://www.youtube.com/watch?v=emOfJia1vuc),
[same name](https://www.youtube.com/watch?v=D-PJUgIDY-M),
[competing parents](https://www.youtube.com/watch?v=9EmwqUrVPwA),
[change frequency](https://www.youtube.com/watch?v=FJD1nd2QOWY).

In the identity matrix, sort the attached records by the person each record supports. When the
earliest entries and the records establish the intended identity, keep the existing PID for that
person even if more attachments describe the other person [S260], [S261].

When a recovered profile links a father and son with the same distinctive middle name, check
both name forms and the relationship against records. Use the documented pair to distinguish
its branch from other namesakes in the identity matrix. Keep the shared name as a lead while
either name form or the relationship remains unsupported [S330], [S303].

If the split-out person is documented as deceased and has no restorable profile, search the Tree
manually for an existing match. An empty duplicate suggestion list still calls for a search.
Create a separate profile for the split-out person only after ruling out plausible existing profiles
[S260 @2026-12-11], [S261 @2026-12-11], [S262 @2026-12-11].

When a census gives a deceased person a distinctive given-name variant, search the Tree for the
recorded form. Open the family links on plausible matches and check the spouse and children for
their own duplicate PIDs against the census household and other records [S260], [S261].

Diagnose a contradiction before editing it. Any of these suggest a possible bad merge: children after
death, a christening before birth, several values for one event, or two same-year censuses linked to
one profile. One person can, however, be enumerated twice. Do not delete or re-estimate a value just
to clear a warning, because it may be right for one of the combined people. Filter the change log by
the conflicting field to find the edit or merge that introduced it. A relationship whose reason names
two PIDs probably came from a merge (an undocumented observation). In the demonstrated logs, linked
entries showed current names and dates, so reconstruct merge-time content from records, restored
profiles and text-only entries. Read an earlier 'same person' reason as the merger's belief. Cleared
warnings or a high quality score do not verify relationships. Sources:
[merge repair](https://www.youtube.com/watch?v=e3wVkWt581Y),
[diagnosis](https://www.youtube.com/watch?v=JP3dSfdloK4),
[ordinances](https://www.youtube.com/watch?v=EQu60tXwvvA),
[hinting](https://www.youtube.com/watch?v=be-zx7r_hE4),
[change log](https://www.youtube.com/watch?v=ZxMCU1RJuyk),
[conflicting dates](https://www.youtube.com/watch?v=cDFvH7i36xY),
[merge-added relationships](https://www.youtube.com/watch?v=iwYK_cO961s),
[quality score](https://www.youtube.com/watch?v=IYy1m6l8vUQ),
[change log 2020](https://www.youtube.com/watch?v=xvDgxulfroc); a newer log was said to fix the
display, so test it.

For two same-year census attachments, compare each entry’s recorded marital status and named
spouse and children with the documented household chronology before assigning either entry in
the identity matrix [S318], [S303].

When one candidate profile has no attached sources, look for records that test its places,
spouses and children. Investigate differences in place or family even when the approximate
birth years agree. If the records establish a single identity and the birth date is the only
conflict, treat the profiles as duplicates and keep any unresolved birth date in the working
packet [S282], [S283], [S261], [S284].

Correct known errors on both profiles first, then decide on the evidence. Merge an established
identity. Mark Not a Match only when distinct identities are proved. Otherwise cancel and leave an
alert note saying what was compared and what remains open. For complementary events, such as a birth
on one profile and a christening on the other, look for one record that states both. Write a reason
naming both full names and PIDs as they currently stand, the specific matching or distinguishing
facts, and why any flagged inconsistency is overridden. A reason that names only a data origin or an
action ('GEDCOM data', 'standardized the place', 'same person', 'minor conflicts') carries no
evidence. An automated 'no significant inconsistencies' result is not a reason either. Presenters
offer this as practice, not FamilySearch policy. Sources:
[merge experience](https://www.youtube.com/watch?v=92Psj3REPs0),
[Q&A](https://www.youtube.com/watch?v=6K9ZF5aunMs),
[change log](https://www.youtube.com/watch?v=iwYK_cO961s),
[common mistakes](https://www.youtube.com/watch?v=pbDOvdiSsjk),
[double trouble](https://www.youtube.com/watch?v=emOfJia1vuc),
[reason statements](https://www.youtube.com/watch?v=2NECPoDi-00),
[standards](https://www.youtube.com/watch?v=SjTkwLdqhXI).

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The merge comparison sends the candidate PIDs to FamilySearch. Answer the privacy gate in `SKILL.md` for the PIDs and any living people they identify before submitting the comparison.

If you already know both candidate PIDs, save them in the comparison table. On the FamilySearch
website, open **Details > Tools > Merge by ID** on one profile, enter the other PID and select
**Continue**. Compare the profiles and the proposed survivor in the new tab before deciding
whether to merge [S318 @2026-12-12], [S319 @2026-12-12].

When a sparse profile draws a **Merge Not Recommended** warning, investigate the specific
conflicts. Proceed only if **Continue** is available and the records and documented family links
establish the same identity and account for the flagged discrepancies [S318 @2026-12-12],
[S261 @2026-12-12], [S319 @2026-12-12].

The cited presenters describe undo or unmerge as offered only while nothing has changed since the
merge (check the repair route actually offered); otherwise restore the deleted person. Presenters
describe restoration as returning the deleted profile to its pre-merge state while the survivor
keeps the merged facts, sources, relationships and later edits; inspect both profiles after the
actual repair. Where a Merge Analysis link is offered, compare the before and after states. For
merges before 1 August 2016, which reportedly lack the analysis, use step 2 above. List every wrong item on both profiles, then repair in order: merges, relationships, then
facts and sources. Check the spouse, parents and children for newly exposed duplicates, and detach
wrong sources and Other Information from every affected profile. When merging, carry over relatives
whose PIDs differ. Record each affected PID. Sources:
[merge repair](https://www.youtube.com/watch?v=e3wVkWt581Y),
[integrity tools](https://www.youtube.com/watch?v=IYy1m6l8vUQ),
[merging](https://www.youtube.com/watch?v=9o6DTDhrDLo),
[merge talk](https://www.youtube.com/watch?v=1T0bnDx_Ya0),
[sticky problems](https://www.youtube.com/watch?v=sxEZVAooC58). These are 2020–2026 presenter
observations; confirm the current controls and do not assume one repair cleans both profiles.

For a verified bad merge with **Undo Merge** unavailable, open the deleted person’s name from
the merge entry or **Merge Analysis**, then choose **Person**. If the name link is unavailable,
look up the deleted PID with **Find by ID**. In the **Person Deleted** box, choose **Restore
Person** and state the evidence for the separate identity [S17 @2026-12-12],
[S303 @2026-12-12], [S305 @2026-12-12].

Reassign supported spouse and parent links individually during the split. When a child has one
wrong parent, use **Remove or Replace** under that parent in the child’s relationship editor.
Replace the incorrect parent by verified PID, then check that the other parent still appears
on the child’s profile. Repeat the check for each child [S260 @2026-12-11], [S180 @2026-12-11].

For a disputed child link, check which children the proposed parent’s will names and compare
the child’s dated residence with the reconstructed family. Treat omission from the will and
residence elsewhere as clues to investigate [S330], [S331], [S303]. If the evidence rules out
the link, explain how the relevant will and residence findings support removal in the reason
statement [S330], [S180].

If the evidence excludes one parent and the correct parent is unknown, choose **Remove** under
**Remove or Replace** for that parent. Use **Delete Relationship** below the child only when
the link to the entire parent set is wrong [S180 @2026-12-12]. In the reason statement, name the
records that rule out the link. Verify the child’s remaining parent links [S17 @2026-12-12],
[S180 @2026-12-12].

Complete the split, including moving the other person’s facts, sources and relationships, before
merging the retained PID with a verified same-person duplicate. Merge one verified pair at a time
and check the surviving profile after each merge [S260], [S261].

When the evidence supports only a birth-year range, enter the range in the birth field as
**From … to …** [S306 @2026-12-12]. Keep an existing single year only if it has separate
support. In the birth reason statement, summarize which records and assumptions set each bound
[S17 @2026-12-12], [S307 @2026-12-12].

Once the corrected profiles and their final PIDs are verified, add or update an alert note on the
corrected profile. Briefly explain the earlier conflation, name an evidence-backed distinction and
give the other deceased person’s final PID so later editors can find the right profile
[S260 @2026-12-11], [S263 @2026-12-11].

On the website, open **Collaborate > Notes**, choose **+ Add Note** and select **Alert note**
for a new warning. If the profile already has an alert, update that note. The profile allows
one alert note [S17 @2026-12-12], [S263 @2026-12-12].

**Artifact:** A before/after identity matrix, merge chronology, evidence links, restored PID list and correction log.

**Check:** After restoring a profile, verify names, dates, relationships and sources on both surviving and restored profiles. In the 2023 John West reconstruction the author left the Fauquier County man’s disputed birthplace blank and documented his birth-year range separately [S17]. Record the evidence for each correction. An alert note can explain the distinction to collaborators.

**Sources:** [S17](https://familylocket.com/?p=31567), [same-named wives case](https://www.youtube.com/watch?v=0tNC4c2HmQQ).

### 17. Reuse one documentary source across the people it names

**Trigger:** A deed or report belongs on several established profiles and you want a traceable attachment workflow.

**Privacy gate:** <!-- privacy-gate: link --> A manual source or Source Box attachment sends the record locator, excerpts, reason and profile association to FamilySearch and the profile’s audience. The record or notes can identify living people. Answer the privacy gate in `SKILL.md` before attaching or reusing the source.

For an examined record, including an unindexed deed or court image cited in a report, open
**Sources > Add Source > Add New Source** on the verified profile. Put the full citation to the
underlying record in **Citation** and its exact image link in **Web Page URL** when available.
Use the record’s date and a title identifying the specific record. Put the relevant passage or
details taken from that record in the notes [S17 @2026-12-12], [S206 @2026-12-12],
[S308 @2026-12-12].

For a verified record found through **Computer-Generated Trees**, locate the matching profile
in the shared **Family Tree** separately [S357 @2026-12-12]. After clearing the link gate above,
attach the underlying record manually to that profile and tag each event the document supports.
Use the record’s own citation and URL in the attachment [S206 @2026-12-12].

If a baptism index combined two children’s names, attach the register image link as a separate
source [S206 @2026-12-12]. Transcribe the full entry in the source notes, preserving the words
or marks that distinguish the children. In the attachment reason, point to that wording and
identify which child the profile represents [S338 @2026-12-12].

To reuse the citation, leave **Add Source to My Source Box** selected when saving and verify
the entry there [S309 @2026-12-12]. On the website, open the additional person’s **Sources > Add
Source > Attach from Source Box**. Select the saved entry and state why the record applies to
this person [S17 @2026-12-12], [S310 @2026-12-12]. Reopen the profile’s **Sources** to verify
the attachment and the person’s role.

1. **Privacy gate:** <!-- privacy-gate: publish --> Before adding a research report, choose who needs to read it and answer the privacy gate in `SKILL.md`, because the report and its summary may name living people. Keep the sensitive master private; prepare a shareable, redacted version when collaborators need the PDF. Before uploading any report containing interview text, apply the [interview release rules](family-interviews-and-oral-tradition.md#get-consent-before-recording-and-authorization-before-sharing), even if the narrator is deceased. Verify that the current terms cover each exact excerpt or transcript in the chosen PDF and its initial deposit on FamilySearch with the approved contributor-only setting. Keep the report local if the terms cannot be verified or do not cover the deposit.

2. Upload the chosen PDF to Memories and explicitly select **Private** with no Family Groups before finishing. Stop if that initial setting cannot be confirmed. Reopen the exact PDF in the contributor’s view and verify **Private** and no Family Groups under **Information > Visibility**. Run the [saved Memory restriction checks](#check-a-saved-memory-before-contacting-viewers) immediately if this readback is wider or unverified, even if the PDF will stay private [S18 @2026-12-20] [S190 @2026-12-20] [S366 @2026-12-20].

   In the contributor’s view, use the [saved Memory checks](#check-a-saved-memory-before-contacting-viewers) to compare every saved page with the exact approved report and each applicable saved title, description, date and place with the cleared details. Do this even when the PDF stays contributor-only. Mark a confirmed mismatch separately from any unreadable page or unverified detail. Keep attachment pending if the exact item, full contents, saved details or approved saved visibility differ from approval or cannot be verified. For a shared or unknown audience, use the same checks to address any mismatched or unverified content or details. Complete the saved Memory checks before allowing a wider audience.

   **Privacy gate:** <!-- privacy-gate: link --> Attaching a PDF as a Family Tree source exposes its profile association and visible citation fields. Clear the exact verified PDF, destination profile, association, visible source and reason fields and the audience that could reach each under the [privacy gate](../SKILL.md#privacy-gate) before attaching. Verify that scope separately even when the PDF stays contributor-only. For an interview PDF, verify that each current release covers reaching the exact excerpt or transcript through the proposed profile association for that audience. Check the specific linked profile and intended use even when the citation is anonymous or links a profile other than the narrator’s. Hold the attachment if the release terms for that profile route cannot be verified or do not cover it. For an interview PDF, confirm that the release covers any interview text in the visible citation or reason fields for their own purpose and audience. Verify that it also covers identifying the narrator from the proposed profile association or visible metadata, even if the fields contain no quoted text or the narrator is deceased. Omit uncleared details if the resulting fields and association are cleared. Otherwise hold attachment. Hold the attachment if the profile, visible fields or audience remain unverified or uncleared.

   On the intended Family Tree profile’s **Sources** tab, open **Add Source** and select the exact PDF through Add New Memory Source using **Select from Gallery** [S372 @2026-12-20]. Uploading or attaching a source does not establish public visibility.

3. If the PDF stays private, put a self-contained, shareable evidence summary and underlying citations in visible source/reason fields so collaborators can assess the correction without opening the PDF.

4. Reopen the exact saved attachment on each approved profile. Confirm the right person and documentary role, and compare the saved association, visible citation and reason fields with the precise values cleared for their audience. Verify that only approved identifying details are visible, even when the PDF stays contributor-only. Hold dependent sharing if the association or any saved field differs from approval or cannot be verified. Obtain separate authorization to correct each affected attachment or field.

5. For a report approved for wider access, first verify the complete saved PDF and its details, the saved profile and other associations, and the precise disclosure and interview permissions for the full approved audience on every affected route. Apply and verify that separately approved audience through the [saved visibility change and access checks](#change-saved-memory-visibility) before testing collaborator access to the exact attachment. Keep the report contributor-only when that is the approved final audience. Hold dependent sharing when a required change is unverified.

6. For the exact attachment, use the [current viewer check and contact gate](#use-a-current-viewer-access-result) to establish independent access from each intended audience through the verified route. Record separately whether the verified collaborator account can read the visible summary and whether it can open the report PDF. For a contributor-only PDF with a shareable summary, require a viewer who can read the cleared summary and receives a denial for the exact PDF. For an approved wider PDF audience, require the expected access to the exact report through the approved attachment route under its verified final settings. Clear the complete reachable scope before involving that viewer, even for an expected denial. Hold dependent sharing if either result differs from the intended access or remains unverified. For excess access, alert the user and obtain authorization for the applicable restriction or attachment correction. Verify the corrected result through the same applicable independent routes.

**Privacy gate:** <!-- privacy-gate: link --> An incidental attachment sends the record reference, any source notes and the deceased subject’s profile association to FamilySearch and the shared Tree’s audience. The record may identify living people. Answer the privacy gate in `SKILL.md` before attaching it.

With the user’s approval to share an incidental find, attach the record to the verified deceased
person’s existing shared Tree profile even if they are outside the user’s family. Use the person’s
PID and reopen **Sources** to verify the attachment
[S268 @2026-12-11], [S269 @2026-12-11], [S270 @2026-12-11].

Check the shared Family Tree person page for a **Read-Only** banner before adding a Memory.
FamilySearch restricts additions to those profiles [S208 @2026-12-11], including the blocked Memory
addition reported by James Tanner [S207† @2026-12-11]. If the banner is present, keep the item and
the intended PID in the working packet.

**Privacy gate:** <!-- privacy-gate: upload, publish --> An image, document, title, tag or comment can disclose the identities or relationships of living people to FamilySearch or to everyone who can see the Memory. Answer the privacy gate in `SKILL.md` before adding the material or associating it with a profile. Before selecting a photo or document that contains interview material, apply the [interview release rules](family-interviews-and-oral-tradition.md#get-consent-before-recording-and-authorization-before-sharing), even if the narrator is deceased. Verify that the current release covers the exact excerpt or transcript, its initial deposit and contributor-only audience on FamilySearch, and its association with the intended profile. Keep the file local if any of that scope is unknown or outside the release. If the item contains, depicts or links to interview material, also verify before entering any title, description or place that the current interview release covers identifying the narrator through that exact wording for its audience, even if the narrator is deceased. Leave the wording out or keep the item pending if it does not.

Upload an identified photo or document from the deceased subject’s **Memories > Add Memories**.
Give it a descriptive title and record where the item came from and what supports the identification.
You can contribute to a deceased person’s profile even if they are unrelated to you [S107 @2026-11-18].
Select **Private** with no Family Groups for the initial save and stop if you cannot confirm that setting. Reopen the
exact saved item and use the [saved Memory checks](#check-a-saved-memory-before-contacting-viewers) immediately to confirm
contributor-only visibility or correct a wider or unverified audience, even when no wider access is planned. FamilySearch documents a private default [S123 @2026-11-18].

Before treating the initial upload as complete or recording a baseline for any additional tag, verify the original profile association in both directions. From the exact saved Memory, open its saved profile link and match the person ID with the intended profile. From that verified profile, confirm that its Memories tab shows the same exact saved item. Compare the saved profile associations with the approved scope even if the Memory stays contributor-only and no additional tag is planned. For a wrong link, use the [authorized association correction](#remove-an-unsafe-memory-association). Keep the upload and dependent work pending if either direction or the full association scope is missing, unverified or outside approval.

Before each additional subject’s tag, record the [complete saved tag baseline and approved change](#verify-a-saved-memory-tag). For a document or photo that contains or gives access to interview material, apply the [interview release rules](family-interviews-and-oral-tradition.md#get-consent-before-recording-and-authorization-before-sharing), even if the narrator is deceased. Verify that every applicable release covers reaching the interview through that exact additional profile association, route and audience. Hold the tag if its reach or any required release term is unverified or outside approval.

Tag the same Memory for each additional identified subject whose profile it belongs on only after the
saved audience and applicable access checks are confirmed and the tag is separately cleared. Confirm the
profile for every tag, then use the [saved tag check](#verify-a-saved-memory-tag) immediately after each save before continuing. Use the tags on the
existing item so each person points to the same copy [S107 @2026-11-18], [S124 @2026-11-18].

Post a correction in the existing photo’s **Comments** when you have a basis for challenging a label.
Point to the specific figure and give the proposed name and basis. Attribute a recognition to the
person who made it. Disregard facial resemblance as evidence of identity and leave the tag unchanged
until independent evidence establishes the identification [S107 @2026-11-18], [S125 @2026-11-18].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A record page can send names, dates and relationships of living people to Goldie May and the selected AI provider. The saved source and profile association go to FamilySearch and the target tree’s audience [S131 @2026-11-20], [S132 @2026-11-20]. Answer the privacy gate in `SKILL.md` for both transfers before invoking the command.

With the authorized Goldie May extension already installed, confirm the destination tree and
person ID. Right-click the outside record page and use Goldie May's offered FamilySearch attachment
command [S129 @2026-11-20], [S131 @2026-11-20]. Check the generated citation and description against
the original, and reopen the intended PID's **Sources** to verify the saved link. If the command is
unavailable, use **Add New Source** as described above.

**Artifact:** A source-reuse map: source/image URL, cited passage, named roles, attached PIDs, report version, intended audience, saved visibility, redaction/summary version and reader-access check.

**Check:** Other Tree users can see a private Memory's source information without being able to read the Memory. Verify that the intended audience can inspect the evidence in the PDF or visible summary. Sharing a source does not imply every fact or conclusion applies to every named person. The report is an authored analysis; preserve its underlying evidence.

**Sources:** [S17](https://familylocket.com/?p=31567), [S18](https://www.familysearch.org/en/help/helpcenter/article/how-do-i-upload-photos-or-documents-to-memories), [S19](https://www.familysearch.org/en/help/helpcenter/article/what-are-private-memories).

### 18. Recover a missing Memory from an independent copy

If you know you uploaded a Memory and it is missing from a person’s **Memories** tab, open **Memories > Gallery** before preparing to upload again. Check **My Archive** there if the Memory was archived. If you find the original, use the [saved Memory checks](#check-a-saved-memory-before-contacting-viewers) below for the same item. If the contents are usable, keep its verified Gallery link in the local recovery record even when access or an association is unverified. If identity or full contents remain unverified, keep recovery pending. Both cases leave the replacement on hold. [S363 @2026-12-19] [S368 @2026-12-19]

Before opening a deleted interview candidate for audio comparison, follow the [interview playback check](#clear-playback-for-an-interview-check). Keep the player closed and recovery pending if the intended playback is unverified or outside approval. Before opening a deleted story, scan or PDF containing interview material, follow the [interview reading check](#clear-reading-for-an-interview-check). Keep the comparison pending if the reader, inspection purpose or applicable release cannot be cleared.

For a Memory you deleted, FamilySearch documents a 120-day window in **Memories > Gallery > Recently Deleted**. Before restoring, preserve the old Memory URL if available, the item reference, title, associated profiles or albums and surviving metadata. If you can open the candidate, compare its actual image, complete story or audio with the documented item. For a PDF, compare every page with the authorized version before restoring it. Keep recovery pending if you can see only a preview, the complete contents are inaccessible, or two candidates remain indistinguishable. A separate copy does not resolve uncertainty about the original. [S367 @2026-12-19]

**Privacy gate:** <!-- privacy-gate: publish --> Before restoring a deleted Memory, clear the item and its associations for the FamilySearch audience that may regain access. Use the preserved evidence to establish what that audience could reach through any returning profile, tag or album association. Keep restoration pending if the audience, reachable contents or clearance cannot be established before restoring. For every interview that could become reachable, apply the [interview release rules](family-interviews-and-oral-tradition.md#get-consent-before-recording-and-authorization-before-sharing) even if the narrator is deceased. Include both interviews in the item itself and interviews reachable through returning profile, tag or album associations, including after a photo restoration. Verify that the narrator’s release covers this exact recording or excerpt, its use on FamilySearch through the returning route, and everyone who may regain access. Keep restoration pending if the consent basis is unknown or the terms fail to cover that use or audience.

After clearing the audience and verifying any required interview release, open the deleted Memory you identified by its complete contents and choose **Actions > Move to My Memories**. Use the [saved Memory checks](#check-a-saved-memory-before-contacting-viewers) below on the restored item. FamilySearch documents removal from attached profiles on deletion. Check the restored profile and album associations separately from contents and access. A usable restored original ends the replacement route even if its old link cannot be used. [S367 @2026-12-19] [S368 @2026-12-19]

For each tag that returns on a restored Memory, compare the saved wording and exact profile association with what was cleared for the restoration. Use the [current viewer check and contact gate](#use-a-current-viewer-access-result) for each affected audience after the restoration. For a returned tag linked to a living or possibly living person, apply the [linked Tree profile access check](#verify-viewer-access-to-the-linked-tree-profile) to the separately cleared viewers. Record whether the Memory opens, whether the name is visible and whether the profile link is visible as separate results. Keep reliance on the identification and dependent sharing pending until each result is verified. For unexpected exposure, use the [tag visibility correction](#contain-unexpected-tag-visibility).

If restoration returns a Memory to an album, verify the approved complete saved membership. Then follow the [independent album checks from affected Memories](#verify-album-access-from-affected-memories) from the restored item and from each affected existing item whose viewers could find the album or restored Memory. Also follow the [previously distributed album link check](#verify-previously-distributed-album-links). Apply both checks even when no addition or album-link delivery is planned. Hold dependent sharing until the applicable results are verified and any unapproved access is resolved.

Use the replacement steps only after establishing that the original cannot be recovered through the Gallery, My Archive or Recently Deleted. If recovery is unresolved, keep the replacement pending. Preserve the old item’s reference, profile and album associations, and surviving title, tags or text. Locate an independently preserved copy. Before playing an interview in either copy, repeat the [interview playback check](#clear-playback-for-an-interview-check) for that exact recording, listener and comparison purpose. Keep the replacement pending if playback clearance is missing or unclear. Apply the [interview reading check](#clear-reading-for-an-interview-check) before opening either version to compare interview text, including text in a scan or PDF. Keep the comparison pending if reading is outside approval or cannot be cleared. Compare its complete image or story, every PDF page or the full recording with the authorized version. Keep the replacement pending if you cannot compare the complete contents or if the copy differs. Record what remains unrecovered.

For a native FamilySearch story, follow the [Write a Story workflow and its privacy gate](#write-a-story-with-photos). Recreate the story with the verified text and each cleared photograph. Use that workflow’s saved Memory checks for the story and each photograph. A photograph can have a narrower audience than the story [S191 @2026-11-23].

**Privacy gate:** <!-- privacy-gate: upload --> A replacement photo, PDF or audio file can disclose living people’s details. Answer the privacy gate in `SKILL.md` for the exact copy, identifying metadata and intended FamilySearch audience before selecting the replacement. Keep the copy local if that clearance is incomplete. Before selecting a replacement interview, apply the [interview release rules](family-interviews-and-oral-tradition.md#get-consent-before-recording-and-authorization-before-sharing) even if the narrator is deceased. Verify that the narrator’s release covers this exact recording or excerpt, its deposit on FamilySearch and the intended audience, including the initial contributor-only upload. Keep the replacement local and pending if the consent basis is unknown or the terms fail to cover that use or audience.

After clearing the exact replacement and verifying any required interview release, start a new file upload in **Memories > Gallery > Add Memories**. Select only the fully verified replacement file [S18 @2026-12-20].

**Privacy gate:** <!-- privacy-gate: publish --> The replacement file’s visibility and Family Groups determine who can see it and its identifying details. Clear the initial contributor-only upload through the [privacy gate](../SKILL.md#privacy-gate); use the saved Memory checks before any wider audience.

Choose **Private** with no Family Groups for the replacement file before completing the upload. Stop if that initial contributor-only setting cannot be established [S18 @2026-12-20].

Family History Fanatics’ media-recovery demonstration prompted this recovery check. Its details are in the source notes.

For a separately saved replacement file or story, keep its new link with the old reference. Apply the [saved Memory checks](#check-a-saved-memory-before-contacting-viewers) immediately after saving a replacement file to confirm its contributor-only audience or correct a wider or unverified result. For a replacement story, reuse its viewer results only if they meet the [current viewer check requirements](#use-a-current-viewer-access-result). Record the actual profile and album associations. Keep content recovery separate from saved visibility and independently confirmed access. [S190 @2026-12-19] [S366 @2026-12-19]

#### Clear playback for an interview check

Before opening a player or playing any interview recording or possible copy, apply the [interview release rules](family-interviews-and-oral-tradition.md#get-consent-before-recording-and-authorization-before-sharing), even if the narrator is deceased. Verify that the current terms permit the exact listener to hear the exact recording or excerpt for the intended inspection purpose on that route. Hold playback and leave the item unverified if that permission is missing, insufficient or unclear.

#### Clear reading for an interview check

Before opening any copy or route that can reveal interview text, verify from the current [interview release](family-interviews-and-oral-tradition.md#get-consent-before-recording-and-authorization-before-sharing) that the exact reader may inspect the exact excerpt, transcript or scanned text for that purpose. Apply this to text in a document, story or photograph, even when the narrator is deceased. Keep reading and the dependent content check pending if the current permission cannot be established or the exact use is outside the release.

#### Check a saved Memory before contacting viewers

For a saved interview, including an original found in Gallery or My Archive, verify from the current release that FamilySearch may continue storing the exact recording, excerpt or transcript on this item. Check storage separately from permission to play the recording or let viewers read the text. If storage terms are unverified, keep verification and dependent use pending. If the terms exclude continued storage, pause sharing, alert the user and seek separate authorization for removal of the exact item or affected material. Record what you can establish about its saved state, current reach and any authorized removal, and keep removal pending where the result cannot be established. Before any readback that could play an interview, apply the [interview playback check](#clear-playback-for-an-interview-check) for the exact route. Before opening a route that can display interview text, apply the [interview reading check](#clear-reading-for-an-interview-check).

For a Gallery original, restored item, replacement file, saved batch item or newly written story, first inspect **Information > Visibility** in the authorized contributor’s view. Compare the saved visibility and, for a Private item, the complete saved Family Group selection with the exact approved audience. For an upload or story initially saved contributor-only, make this check immediately after saving, even if no wider access is planned. Use that initial approval for this first readback, even if a wider audience is planned later. Confirm both **Private** and no Family Groups in the reopened item. For a story, check the story’s own settings for access to its text. On each attached photograph’s own Memory page, compare its saved setting and complete group selection, when applicable, with its own approved audience. Before any change, record the saved settings and selected groups locally. Record mismatches separately from settings or group lists you cannot verify [S190 @2026-12-20] [S366 @2026-12-20].

Before accepting a saved audience, compare the current release for every interview already reachable from the Memory with everyone who can already hear or read it through the current settings and actual routes. Include the contributor view, any Family Group or Public audience, and existing profile, tag and album routes as applicable. Check the exact listening or reading use even if the audience matches an earlier approval and no viewer contact or widening is planned. If any current audience exceeds the release or cannot be cleared, pause dependent use and alert the user. For possible unapproved access, use the authorized restriction and readback below for each affected item. Keep the approval and exposure pending if the actual reach or effect of the restriction remains unverified.

If the complete saved audience is verified and the only difference is missing approved access, keep the current setting and all approved groups already selected. This includes a verified contributor-only item awaiting an approved group. Record the missing access and hold actions that depend on it. If that audience is still needed, follow the [checks before widening access](#inspect-a-memory-before-widening-or-contacting-viewers) and obtain explicit approval to add it. Verify the complete saved setting after the addition. Keep the current narrower setting while contents, reachable associations, audience scope or clearance remain unresolved.

**Privacy gate:** <!-- privacy-gate: publish --> Changing a saved Memory’s visibility changes who can see that item and its associations. Answer the [privacy gate](../SKILL.md#privacy-gate) and obtain the user’s authorization to restrict the exact Memory or photo before changing its settings.

If any saved Family Group is outside the approved list or the saved audience otherwise exceeds approval, pause sharing and alert the user immediately. Treat an unapproved group as excess even when an approved group is missing or the group count matches. Also alert the user and pause dependent actions if a newly saved contributor-only item or a possible widening has an unverified saved audience. For excess access, an unverified audience that may already include viewers, an independently observed restriction failure, an item flagged by the content check below, an unverified part of a saved tag on a potentially shared item or an unsafe association requiring removal, apply the privacy gate above before changing visibility. Before any contributor-only reset, record the audiences it will remove and the prior access evidence for the exact item as described below. After authorization, restrict the affected item with the pencil beside **Visibility**. Set the exact Memory or photo to **Private** with no Family Groups selected. Reopen the same item in the authorized contributor’s view and read back its saved visibility and complete group selection. When this step calls for contributor-only access, verify both **Private** and no Family Groups. If the correction cannot be verified, keep viewer contact, further sharing, tagging and reattachment that depend on it pending [S190 @2026-12-20] [S366 @2026-12-20].

In the reset record, include each saved Family Group, any Public access and the overall access to be withdrawn. Preserve the pre-reset saved settings and mark any unknown settings or group lists as unverified. Use prior access evidence only for the same exact Memory and verified account that actually opened it. Attribute that prior access to an individual group only when the evidence isolates that group. Mark missing or inconclusive access evidence as unverified. Carry the pre-reset scope, its unknowns and outstanding removals through this reset and any later audience change, even if the current group list is empty. After verifying the contributor-only reset and completing the local content and association checks, use the [same-account rechecks](#recheck-previously-exposed-accounts) for every verified account previously recorded for unwanted access to this item. Check under the reset settings even when they are temporary. Keep the item contributor-only while any of those results is unresolved. After verifying the final saved settings, use the [access checks for removed audiences](#verify-access-after-changing-visibility) for those outstanding removals. Keep dependent actions pending while a required removal remains unverified.

Next, in the authorized contributor’s view, compare the saved contents with the full approved version. Inspect the complete photograph, the full story text with its expected photographs, every page of a PDF, or the complete recording.

Compare each applicable saved title, description, date and place with the exact cleared details for that item. Check the displayed saved values, including any copied or imported details. FamilySearch documents per-item details and the upload notes describe date and place autofill [S123 @2026-12-19] [S364 @2026-12-19].

Record missing, changed or unexpected contents and saved details separately from content or fields you could not verify. For a Memory or photo that is already shared or whose audience is unverified, stop further sharing and alert the user immediately if its contents or saved details include uncleared information, or if you cannot verify either for the saved audience. Apply the authorized contributor-only restriction and local readback above to the exact affected item. If the restriction cannot be authorized or confirmed, record it as unverified. Keep an item already confirmed as contributor-only at that setting while its contents or details remain unresolved. Keep viewer contact, tagging and reattachment pending until the complete contents and applicable saved details match what is cleared and any required restriction has been read back. For a story viewer, also confirm the contents, saved details and approved audience of each photograph they could reach.

After verifying a restored item in the Gallery, reopen its preserved URL in the authorized contributor’s view if a URL is available. Compare the item reference and full contents with the verified Gallery item. Reuse the old URL only if it opens that same item. If the URL is broken or opens a different item, record it as stale alongside the verified current Gallery URL. If the old URL is missing or its result is inconclusive, record the old locator as unverified. Use the verified current URL in either case. A stale or unverified old URL leaves a usable restored item in place and the replacement on hold. FamilySearch’s help does not say whether old URLs reopen the restored item [S367 @2026-12-19] [S368 @2026-12-19].

For an original with a record of unwanted access, including one found in Gallery or My Archive without restoration or a visibility change, use the [same-account rechecks](#recheck-previously-exposed-accounts) after verifying its current saved audience, complete contents and associations. Require a current denial from each verified account that remains excluded, even when the approved audience can already open the Memory. Apply the current-result rules to any previous denial, including after a change to the contents. Keep dependent sharing and any widening pending until every required result is verified.

#### Inspect a Memory before widening or contacting viewers

In the authorized contributor’s view, open the exact saved Memory. Before widening access, inspect the item for the proposed Public or Family Group audience. Before contacting a viewer, inspect the exact verified link for that recipient. In either case, check actual profile links, person tags and album associations against those approved. Check names and other identifying details that audience or recipient could reach through them, including album titles and other accessible Memories. FamilySearch documents tag visibility and the route from a Memory to other items in an album [S186 @2026-12-19].

For a story, include what the audience or recipient could reach through each photograph they can open. Repeat the check for each photograph link you propose to send separately. Record observed missing or unexpected associations separately from unverified reach. Local contributor access alone cannot verify another viewer’s access. If the reachable information cannot be established and cleared, keep the narrower setting and hold the link. If a required part of a saved tag is unverified or its profile or position is confirmed wrong, use the [saved tag check and correction steps](#verify-a-saved-memory-tag) on the exact affected item. To correct an unsafe tag or album membership, use the [restricted removal workflow](#remove-an-unsafe-memory-association). If the Memory or photo itself contains unapproved material, use the [saved-content restriction](#check-a-saved-memory-before-contacting-viewers).

Before widening access, confirm that the full saved contents and applicable details match the approved version, any required corrective saved restriction or unsafe association removal has been verified, and the proposed audience is cleared for all information it could reach. Carry outstanding audience removal checks forward to the final saved settings. Then use the [privacy checkpoint for changing saved visibility](#change-saved-memory-visibility), including when adding a previously intended Family Group back. Before involving viewers, read back and confirm that the saved setting and complete applicable group list match the approved audience. Leave access unverified if the approved audience cannot be cleared or confirmed.

##### Clear reachable interviews for a viewer check

Before sending a viewer any Memory, story photo or album locator, apply the [interview release rules](family-interviews-and-oral-tradition.md#get-consent-before-recording-and-authorization-before-sharing) to each interview the verified route could let the recipient open. Verify that the narrator’s release covers the exact recording or excerpt on FamilySearch for that viewer and this use, even for an expected denial and even if the narrator is deceased. If release terms are unknown or insufficient, or the route’s reachable interviews are unverified, withhold the locator and leave access unverified.

##### Use a current viewer access result

In the local record, note the time and outcome of each independent check, which verified account the viewer used, and the saved audience and relevant group memberships it tested. Reuse a grant or denial only for the same cleared viewer and verified account, exact Memory and verified locator, complete contents, reachable associations and saved audience. Use the latest conclusive applicable observation for that account and Memory. A later denial supersedes an earlier grant even if the saved settings and memberships stayed the same.

A reused grant or denial must postdate the latest restoration of the exact Memory, even if its locator, contents, associations, settings and memberships match their pre-deletion values. It must also follow the latest relevant change to its contents or identifying details, reachable associations, visibility, Family Group selection or relevant Family Group membership, including the viewer’s eligibility for the check. A change followed by a return to the same recorded state still requires a newer result. A reused denial must also follow the latest demonstrated unwanted access to that exact Memory by the same verified account, even if the saved settings and memberships stayed the same. If a later outcome or the order of applicable results and changes is unclear, leave access unverified until a fresh, separately cleared check.

**Privacy gate:** <!-- privacy-gate: contact --> A saved Memory access check can disclose the exact item link, its contents and family associations. Hold the link if the recipient’s reachable associations or identifying details cannot be established and cleared. Before contacting a viewer, answer the privacy gate in `SKILL.md` for the verified locator, full item and associated information that viewer could reach, even for an expected denial. Apply the [interview release check for this viewer and route](#clear-reachable-interviews-for-a-viewer-check) before contact, including for a Memory already in Gallery with no visibility change. Obtain the user’s approval for that exact recipient, channel and message. Send only the approved, verified locator and access question.

For an item approved and saved as Public, ask a cleared non-contributor outside the item’s Family Groups to open the exact item. For each approved Family Group on the saved item, ask a cleared non-contributor whose access can come only through that group to check the same item. For a story, ask each viewer to confirm they can read its text and record the text result for that audience separately from the photo results. Record each audience’s result separately. For an authorized restriction recheck, follow the [viewer isolation and authorization steps](#change-saved-memory-visibility) only after the content comparison and local settings check. Leave access unverified when a suitable viewer is unavailable or access cannot be isolated.

For a story photo, ask a cleared viewer to check the exact photograph under each of its own approved audiences once that photo’s own settings, contents and reachable associations pass the same checks. A viewer cleared to open the story needs separate clearance for the photo and must have access appropriate to the photo’s audience. Record missing or unverified photos and each photo’s audience results separately. An attached photo can remain private in a public story [S191 @2026-11-23].

For a public or group-shared story, use the same contact gate to verify from the story itself that each attached photo stays hidden from every applicable story audience without approved photo access. Apply this check whenever the audiences overlap only partly, even if some photo viewers cannot open the story. One story reader per audience is not enough when you know former viewers of the photo: also check through the story from every known former account that should stay excluded and can open it, and leave the result unverified for any such account you cannot check. Include recovered or restored stories even when the photo’s own saved setting is confirmed. Use a separately cleared viewer who can open the exact story and lacks access to that photo under its own approved audience. Verify the viewer’s effective access through relevant group memberships and other grants independently for the story and photo, and leave the result unverified if you cannot isolate the intended route. Clear what the viewer could reach if the photo is visible before requesting the check. After clearance, ask that story reader whether the exact photograph is visible through the story. Record whether the photo is hidden separately from access to the story text and the photo’s own access results. Keep the photo restriction and dependent sharing unverified if the check cannot be made safely or the outcome is inconclusive. For unexpected visibility, pause sharing and alert the user. If the photo’s saved audience matches approval and the story exposes it beyond that scope, seek separate authorization to restrict the exact story itself or to remove that exact photo from the story using a verified, supported control.

**Privacy gate:** <!-- privacy-gate: link --> Removing a photo from a story changes the saved attachment and what its readers can reach. Apply the [privacy gate](../SKILL.md#privacy-gate) and obtain separate authorization for the verified exact story, photo and association before making that change.

After approval, use the verified control to remove only that photo from the story. Leave removal pending if authorization or the supported control cannot be verified. Reopen the story after any approved correction and confirm the saved restriction or photo removal. Recheck the same story route from that verified account under the final saved settings. Keep dependent sharing pending until the exposure is resolved.

Record confirmed contents independently of visibility and viewer access. Add or reattach a profile tag or album association only after the saved settings and applicable actual access checks confirm the approved audience and the applicable [photo tag](#tag-a-person-in-a-photo), [story or audio tag](#tag-a-person-in-a-story-or-audio-file) or [album](#assemble-a-familysearch-album) gate is cleared.

#### Remove an unsafe Memory association

Hold release and routine viewer contact while an unsafe association remains unresolved. A [separately authorized read-only denial check](#recheck-previously-exposed-accounts) may be used solely to decide whether to detach a profile link when a living or possibly living person’s name could remain. For a corrected album membership, use the separate [former album viewer check](#verify-an-album-correction-from-a-formerly-exposed-account) for any applicable prior exposure.

##### Remove a tag or profile link

Before any removal, verify the exact saved tag or profile link and the grounds for removing it. Preserve each verified account known to have reached the unapproved association, the exact Memory and route, latest access time and what that account could reach. Keep uncertain exposure or account details unverified in the local record. Leave removal pending if either remains unverified. For a confirmed error that exposes no uncleared information, keep the saved audience when you can verify it is within the approval. If an unsafe association is shared or you cannot verify the audience, obtain authorization to restrict the exact Memory or photo under the [restriction gate](#check-a-saved-memory-before-contacting-viewers). Before removing that association, reopen the exact item and verify **Private** with no Family Groups. If a required contributor-only setting cannot be established, leave the removal pending.

**Privacy gate:** <!-- privacy-gate: link --> Removing a Memory tag or profile link changes the saved association on FamilySearch. Obtain the user’s approval under the [privacy gate](../SKILL.md#privacy-gate) for the exact Memory and tag or profile link to remove. Keep any optional removal reason free of uncleared identifying details.

FamilySearch limits a tag linked to a living person to viewers who can see that person in Family Tree. An unattached tag containing that person’s name is visible to everyone who can see the Memory [S186 @2026-12-20].

Before detaching a profile link for a living or possibly living person, establish whether a name tag will remain and its exact wording. Clear any wording that could remain for everyone in the full current saved audience. If you cannot establish what will remain or its wording is outside that approval, use the [restriction gate and local readback](#check-a-saved-memory-before-contacting-viewers) on the exact item. Obtain authorization to restrict it when needed and reopen it to verify **Private** with no Family Groups before continuing. Keep an item already verified as contributor-only at that setting. If a required authorization or saved restriction cannot be verified, keep Detach pending.

When Detach relies on a restriction to protect the name, identify every applicable withdrawal from the preserved audience record, including Public access, previously selected Family Groups and overall access. Include still-excluded audiences from an earlier reset even if no saved groups remain. Use the [withdrawal checks before Detach](#recheck-previously-exposed-accounts) under the verified restricted settings, with the tag still attached. This includes formerly approved access to the Memory when the living name was hidden. Keep Detach pending if a required withdrawal is unverified.

If detaching could leave a name for a living or possibly living person, review prior access to the exact Memory, even if the Memory is saved as **Private** with no Family Groups. Apply the [same-account recheck before Detach](#recheck-previously-exposed-accounts) to every known former account that remains excluded, including accounts whose prior access was authorized while the linked name was hidden. Require a denial for each account under the verified current settings, with the tag still attached. It must follow that account’s latest demonstrated access, including any unwanted access. Reuse an existing denial only if it meets the [current viewer check requirements](#use-a-current-viewer-access-result) and was separately cleared for the pre-Detach decision. Keep Detach pending when a required current denial is unavailable or the account can still open the item.

Record the [complete saved tag baseline and approved change](#verify-a-saved-memory-tag) before either removal or detachment.

For a separately approved removal of the entire tag on a Memory you uploaded, use **Tagged People > gear > Delete** for that exact tag. To remove only its profile connection, complete the checks above, then use the offered **Detach this tag** control and confirm **Detach**. Use these controls only when they are available to the authorized contributor [S365 @2026-12-20].

If the removal is unauthorized or the control is unavailable, leave it pending. With the verified audience settings kept in place, reopen the Memory in the authorized contributor’s view and confirm the exact tag or profile link is absent from its saved associations. Compare the complete tag set with the approved result under the [saved tag check](#verify-a-saved-memory-tag), even if no tag should remain. For a removed profile link, also check the former profile using the preserved authorized reference. The Memory’s absence from that view alone does not establish that the saved link was removed. If you cannot verify removal, record it as unverified and hold release and contact. Keep the narrower setting during this check. If detaching leaves a name tag, use the [saved tag readback](#verify-a-saved-memory-tag) to verify the exact remaining wording for the full saved audience. Carry forward each still-excluded account from the pre-Detach checks to the independent checks below, including viewers previously allowed to open the item while the name was hidden. Keep release and viewer contact pending if the remaining tag or its wording cannot be verified and cleared.

##### Check a removed tag from previously exposed accounts

After the complete saved tag check and readback of the approved final audience, verify the withdrawal for every known account that saw the unapproved tag or link. Apply this check also after correcting access to a tag whose saved wording, profile and placement were already correct. Use the same verified account, exact Memory and affected route, including the former profile route where applicable. If Detach left a name-only tag, include every still-excluded account from the pre-Detach checks. Require a fresh, separately cleared denial from each of those accounts after detachment and under the final verified settings. If the audience changes again, repeat the affected check under the latest verified settings.

**Privacy gate:** <!-- privacy-gate: contact --> Rechecking a withdrawn tag or link can expose the Memory locator, names and profile associations. Before asking, clear the exact account, verified Memory locator, affected route, private channel, message and everything reachable even if the removal failed. Apply the [interview release check for this viewer and route](#clear-reachable-interviews-for-a-viewer-check). Keep the request local if its scope or permission is unresolved.

After clearance, ask that exact account to check whether the withdrawn name or link is still visible. Keep the observation read-only. Ask for the access results alone without asking the viewer to repeat the name or association. Record whether they can open the Memory separately from whether the withdrawn name or link is visible. A successful opening alone or a result from before the tag change or under earlier settings leaves this withdrawal unverified. If the withdrawn association is visible, alert the user and obtain authorization for the applicable restriction or [association correction](#remove-an-unsafe-memory-association). Keep dependent sharing pending if the required result is unsafe to obtain or cannot be verified.

##### Remove a Memory from an album you manage

Before restricting the original or removing an unsafe membership, preserve the exact album locator and Memory reference locally. Record any account known to have reached unapproved album information, what it reached and when, and the known album and Memory routes. Preserve uncertainty when existing evidence indicates possible exposure but leaves an affected account or route unclear.

When you also contributed the Memory, first verify contributor-only visibility under the [restriction gate](#check-a-saved-memory-before-contacting-viewers). For another contributor’s Memory, the approval covers only its membership in the album you manage. Identify the exact album and saved item from the album’s listing and available references, even if the original’s visibility is unknown. If you cannot distinguish the intended membership from other entries, leave removal pending.

**Privacy gate:** <!-- privacy-gate: link --> Removing a Memory from an album changes its membership in that album. Answer the [privacy gate](../SKILL.md#privacy-gate) and obtain the user’s authorization for the exact album, exact Memory and membership removal before changing anything.

Before changing anything, record the exact album’s complete saved membership by verified Memory reference. Record the single approved removal and the expected membership after it. Before using Remove From Album, inspect the complete selection and verify that exactly one Memory is checked and its reference matches the authorized removal. Deselect every other item. Keep removal pending if the complete baseline, exact membership to remove or final selection cannot be verified.

For a Memory in an album you manage, open the exact album in **Memories > Gallery**, select the exact Memory and choose **Actions > Remove From Album** when offered. This album-only action also applies to a Memory uploaded by another contributor. Its contributor controls the original Memory’s visibility [S186 @2026-12-20] [S366 @2026-12-20] [S370 @2026-12-20].

Reopen the exact album in the authorized album manager’s view. Compare its complete saved membership by verified Memory reference with the baseline minus only the approved removal. Verify the approved Memory is absent and every retained Memory still appears, with no unexpected entries. A missing thumbnail or inaccessible original alone does not verify removal. If membership differs from the expected set or either list is incomplete, record the mismatch or uncertainty, keep the correction pending and hold dependent actions. If the control is unavailable or the saved membership result is ambiguous, keep the removal pending. Record the membership result separately from access to the original. Leave original access unverified without a separate authorized check.

After confirming either removal, repeat the [content and association checks](#inspect-a-memory-before-widening-or-contacting-viewers) for the proposed audience before considering wider access or a viewer request. Additions and reattachments still require the applicable actual access checks and separate approval. For album membership removal, use the [former album viewer check](#verify-an-album-correction-from-a-formerly-exposed-account) for applicable prior exposure before treating the correction as verified for release.

##### Verify an album correction from a formerly exposed account

After verifying the corrected saved album membership or the exact saved restriction of an affected original, use the preserved access record for every account known to have reached unapproved album information and still excluded from that information. Check the original album locator and each recorded affected route, including the route through the removed Memory if used. Check for denial of the formerly exposed information, including any title, items or associations outside the account’s approved scope, even if some access should remain. The saved membership and an access check of the original Memory leave this album access unverified.

**Privacy gate:** <!-- privacy-gate: contact --> A correction check can expose the album locator, title, Memories and family associations to a former viewer. Before involving anyone, answer the [privacy gate](../SKILL.md#privacy-gate) and obtain separate authorization for the exact verified account, private channel, message, locator, routes and read-only observation. Establish and clear the full album information and everything else the account could reach for each check even when denial is expected. Apply the [interview release check for each viewer and route](#clear-reachable-interviews-for-a-viewer-check). If any scope or permission is unresolved, keep the request and locator local.

After that clearance, ask the verified former viewer to recheck the exact album along the recorded routes from the same account. Use only a verified locator the account already has or one separately cleared for that route. Send only the cleared access question and the approved locator if needed. Ask for the access result only and keep the observation read-only. Record each result separately from the manager’s membership readback and access to the original Memory. Require a result after the latest of the membership correction, any change to reachable album information, and any demonstrated unwanted access by that account. Repeat the affected checks after any later change or unwanted access. If unwanted access remains or relevant exposure cannot be verified safely, alert the user and keep it unresolved. Hold dependent additions, routine viewer contact and sharing until the applicable former-account checks are verified.

**Artifact:** A recovery record with the item and copy references, the result of checking the old URL after restoration,
the verified current link, the actual file or text inspected, profile associations and the status of each expected album
association. Record access for the public or each intended group and any unrecovered content.

### 19. Record a supported relationship without inventing a parent

For two established PIDs and an inspected source stating their relationship, use an actually
offered Other Relationships control when appropriate. Inspect its directional role labels;
retain the exact stated relationship and citation in the reason, then check the saved
association. A generic “relative” label does not itself encode “brother.” Leave an unknown
intermediate parent or uncertain ancestral link unresolved rather than creating a fictional
parent to connect the profiles. The [Other Relationships example](https://familylocket.com/other-relationships-on-familysearch/)
motivates the task; confirm the controls actually offered before any authorized Tree change.

**Privacy gate:** <!-- privacy-gate: link, publish --> Saving a relationship or its supporting material sends the two identities, roles, facts, notes and sources to FamilySearch and the profiles’ audiences. Answer the privacy gate in `SKILL.md` before sharing anything that concerns living people.

For a documented household association, open **Details > Other Relationships > Add Other
Relationship** and choose **Household**. Compare the head and occupant roles with the record
and use **Switch** if the roles are reversed. According to a January 2024 transcript excerpt, the demonstration switched them when starting
from the occupant’s profile [S179† @2026-11-22]. Select a category that fits
the evidence. Keep an association that has no fitting type in the working packet [S180 @2026-11-22].

When a record names a grandchild, establish which person it identifies before making a Tree
link [S70 @2026-12-12]. If the grandparent–grandchild relationship is documented and the
intervening parent is unknown, choose **Other Relationships > Relative** [S355 @2026-12-12].
State the exact relationship and its citation in the reason, and leave the intervening parent
unresolved [S180 @2026-12-12].

For documented enslavement between two identified people, choose **Other Relationships >
Enslavement** [S356 @2026-12-12]. Check that the slaveholder and enslaved person are assigned to
their respective roles [S70 @2026-12-12]. Use **Switch** if the roles are reversed, then check
the saved association on both profiles [S180 @2026-12-12].

Open the saved link’s pencil editor to add its documented event, citation and any explanatory
note to the relationship itself. According to the January 2024 transcript excerpt, the demonstration uses those fields for a
household association [S179† @2026-11-22]. Enter the date and place justified by the record where the
event fields are offered. Give separate notes distinct titles. Use the website to attach the source and recheck the evidence on the link
[S180 @2026-11-22].

Inspect the saved relationship’s own change history in its editor to trace a disputed link.
According to the January 2024 transcript excerpt, the demonstration shows a relationship history and delete option [S179† @2026-11-22].
For an established erroneous or duplicate link, review its events, sources and notes before
using **Delete Relationship**. Record the reason and check both person pages after removal
[S180 @2026-11-22].

A parent–child link with no type set is reportedly treated as biological, but it is not a sourced
claim. Where records state adoption, step, foster or guardianship, keep each documented parent set:
add biological parents as a separate set rather than replacing adoptive ones. Set the type on each
parent's link separately, because mother and father can differ; the demonstrated edit was made from
the child's side. Give a start date only from its evidence, such as the marriage or the earliest
stating record. Mark inferred dates, cite the records in the reason and recheck both links. A census
'adopted' label does not prove legal adoption, and a census household does not show who raised a
child. Sources: [Q&A 2017](https://www.youtube.com/watch?v=9ZZpLzsGF5A),
[Q&A 2022](https://www.youtube.com/watch?v=K9iQ-kWP46c),
[relationships 2026](https://www.youtube.com/watch?v=PL3LBCW5D6c),
[relationships 2017](https://www.youtube.com/watch?v=TuEwBt1JCiw); confirm which types are
offered. The additional [relationships class video](https://www.youtube.com/watch?v=Y2S38-s3tSc)
was private when checked on 2026-10-22; its title and date were unavailable, and it does not
verify the parent-link types above [S47].

When people repeat in a pedigree or family display, compare PIDs before proposing a merge. A repeated
identical PID means an extra relationship or a loop, not a duplicate. First distinguish valid pedigree
collapse and documented multiple parent sets from erroneous links or unfinished merges, and repair only
an established error. Establish from records which parent–child or couple link is wrong. Walk back from the root person and break the first wrong link
nearest the present, with a reason naming the PIDs. Remove a wrong spouse from the side of the parent
who keeps the children. If a child and one parent repeat with the same PIDs but the other parent's PID
differs, an earlier merge may have been left unfinished, or the child may have a documented second
parent set: merge that parent only after confirming identity.
Recheck the pedigree afterwards. Sources: [Q&A #3](https://www.youtube.com/watch?v=hBeGiubTxWg),
[relationships](https://www.youtube.com/watch?v=TuEwBt1JCiw),
[editing](https://www.youtube.com/watch?v=iUYT0_CvbBU). Their controls date from 2017–2019, and the
2018 dialog removed both parents at once, so check what the current control removes. They do not
address loops created by merges.

## Find user-contributed Memories

For copies of family Bible registers, obituaries or other historical material shared by users, open
**Memories > Find > Search Text**. Use terms likely to appear in a title or description, such as a
deceased person’s surname or the documented name of a historic farm. For a photo, look for words
in its metadata. For a text story, try the title or a term in its first 250 characters. A word
visible only inside a photo or later in a story can escape Text search. Also open **Memories** on
the relevant deceased person’s Tree profile to check linked items [S143 @2026-11-21],
[S152 @2026-11-21].

When tracing an heirloom, look through **Memories** on the deceased owner’s profile for
contributed photographs of the object [S275 @2026-12-11], [S276 @2026-12-11],
[S272 @2026-12-11], [S277 @2026-12-11].

Before counting similar Memories images as separate evidence, check whether they are versions
of one photograph or different views of one headstone. Keep each Memory’s locator and count
the underlying photograph or the headstone’s inscription once [S275], [S276], [S278].

According to the episode excerpt, the presenter advises checking relatives’ profiles for authored
material about the research subject [S271† @2026-12-11]. When looking for letters that mention a
deceased subject, open **Memories** on deceased relatives’ profiles [S272 @2026-12-11] and read
descendant-written stories for embedded letter transcriptions. Cite the narrative when it is the
version you inspected.

To look for stories across an ancestral branch, open **Family Tree > Tree**, switch the pedigree
view to **Fan Chart**, and select **Stories** in **Settings** [S216 @2026-12-11]. According to
the webinar excerpt, the presenter uses the color legend to find profiles with attached stories
[S212† @2026-12-11]. Open a highlighted person’s page and read the stories under **Memories**
[S217 @2026-12-11].

For a Bible register, compare the template `+surname +bible` with the plain terms `surname bible`
in the user’s account before relying on the plus signs to require both words [S143].

Use **Search Topic Tags** for a category such as **Bible record** or **funeral program**. Check the
results before enabling **Search Only My Close Relatives**. If the aim is to search beyond the
user’s own Tree lines, keep that filter off. Record the search mode, terms, filter state and
Memory URL or linked PID for each lead [S143 @2026-11-21], [S152 @2026-11-21].

According to the episode excerpt, a photo in a Memories album can link to a person’s Family Tree
profile [S343† @2026-12-12]. Open the photo and select the linked name under **Tagged People** to
open the deceased person’s profile [S344 @2026-12-12]. If the user already has a connected Tree
profile, use **View Relationship** when offered and verify the displayed path [S120 @2026-12-12].
Treat the tag as an identification lead. Record anyone’s recognition of the person as their
attributed claim. Never use facial resemblance as identity evidence.

## Organize and write Memories

### Review a Memory batch and its audience

**Privacy gate:** <!-- privacy-gate: upload --> A batch upload sends the files, their embedded metadata, and the details you enter to FamilySearch. Clear the full selection before adding files, with permission for any living person shown or named. Before selecting or dropping any files, apply the [interview release rules](family-interviews-and-oral-tradition.md#get-consent-before-recording-and-authorization-before-sharing) to each interview in the prospective batch, even if its narrator is deceased. Verify that the narrator’s release covers the exact recording or excerpt, its deposit on FamilySearch and the intended audience, including the initial contributor-only upload. If the consent basis is unknown or the terms fail to cover that use or audience, keep the file local and exclude it from the prospective batch before selecting or dropping files. If the item contains, depicts or links to interview material, also verify before entering any title, description or place that the current interview release covers identifying the narrator through that exact wording for its audience, even if the narrator is deceased. Leave the wording out or keep the item pending if it does not.

Recheck the upload route after excluding or deferring any file. If only one file remains and the intended entry point is a person’s page, use the [single Memory upload checks](#17-reuse-one-documentary-source-across-the-people-it-names) for that exact file and person ID. Before selecting the file, clear the profile association and, when it contains interview material, verify the release for that exact association and audience. Hold selection if that permission is unresolved. After saving, verify the exact profile link in both directions before relying on the upload.

For a batch about different people, start from **Memories > Gallery > Add Memories > Upload**. For a batch about one identified deceased person, use **Memories > Add Memories > Upload** on that person’s page. Select or drop the approved files only. The website upload help describes both routes and says person tags are added separately when uploading multiple Memories. Check the linked profiles after saving. [S123 @2026-12-19]

Move through the batch one item at a time and review the title, description, place and date. Record the approved file, title and final audience for each item locally. The FamilySearch Center Connect notes describe changing items with the navigation arrows and filling date or place from file metadata. Check any imported value against what the file depicts. Keep any unapproved information out of the selected files, including embedded location fields. If you cannot correct an unsupported value in the form, keep the item pending until you have a cleared copy. The upload help does not describe a control for removing one file from a selected batch. Stop before finishing unless you can confirm the pending file is no longer selected. If you cannot exclude it, start a new selection with only cleared files. The notes describe autofill but leave open whether clearing an imported value persists after saving. Reopen each corrected Memory and verify its saved date and place before citing either field. [S123 @2026-12-19] [S364 @2026-12-19]

**Privacy gate:** <!-- privacy-gate: publish --> Batch visibility choices can expose the files and identifying details to anyone or to selected Family Groups. Clear each item for its own audience before saving visibility, including any living person shown or named in a Memory about someone deceased.

Choose **Private** with no Family Groups selected for every item before finishing the batch. Start with this contributor-only audience in either upload route, even when some or all items are approved for the same wider audience. If you cannot confirm that setting for every selected item, stop before completing the batch. Check visibility even when the profile is for someone deceased. A publicly viewable photograph can still show living people. [S123 @2026-12-19] [S186 @2026-12-19] [S190 @2026-12-19] [S366 @2026-12-19]

Immediately before finishing the upload, record the exact final selection for this attempt alongside the approved per-file details. Compare the chosen files with the original approved list minus only files explicitly deferred for this attempt. Record each explicit deferral locally. Keep the batch pending if the selected set is unverified or any file is unexpectedly missing, duplicated or extra. Use this verified final selection for the saved-item comparison. If a person-page upload has fallen to one file and its single-file association checks have not been completed, stop before committing it and complete the single Memory route before selecting again. Check for an existing saved item if the prior attempt may already have saved it.

In the authorized contributor’s Gallery, open each saved Memory and inspect **Information > Visibility**. Verify it is Private with no Family Groups selected. Record the observed saved visibility and each selected group you can establish. Mark only settings you cannot establish as unverified. If the audience is wider or unverified, use the [saved Memory restriction checks](#check-a-saved-memory-before-contacting-viewers) for that exact uploaded item. Preserve any confirmed wider setting and known groups from before correction. Record the correction separately as awaiting authorization, confirmed unsuccessful or unverified if its result cannot be read back. Keep the item pending until contributor-only access is verified. Record any new observation separately from the prior state. The contributor’s own Gallery view does not confirm any other viewer’s access. [S190 @2026-12-19] [S366 @2026-12-19]

While the items are contributor-only, use the [full content comparison](#check-a-saved-memory-before-contacting-viewers) on each exact saved Memory. Compare the complete file and each applicable saved title, description, date and place with the cleared file and details for that item, including any displayed copied or imported values. Record the verified Memory link beside its approved file locally. Keep any mismatched or unverified item contributor-only. If two versions cannot be distinguished, keep both contributor-only and defer sharing, viewer contact and tagging for them. If a content problem or incomplete content check is found after sharing, follow the [saved Memory checks and restriction gate](#check-a-saved-memory-before-contacting-viewers).

Match the complete final selection one-to-one with the exact saved Memory references after the content comparison. Include every selected approved file and every Memory saved by this attempt. Record missing files, duplicate saves and unexpected items separately from unverified matches. Keep the affected items contributor-only and the batch incomplete if the match is unresolved or the sets differ. If an affected saved item may already be shared, use the saved Memory restriction gate for that exact item. Check for an existing saved Memory before a separately approved retry of any missing file.

Leave items approved only for the contributor at that setting. For a verified item cleared to share, use the [local association check](#inspect-a-memory-before-widening-or-contacting-viewers) for the exact Memory and proposed audience while it is still contributor-only. Use the [saved visibility change and its privacy gate](#change-saved-memory-visibility) only after those contents and associations are confirmed and cleared. Apply that same workflow’s audience readback and correction steps to the exact saved item, including the contributor-only restriction for any unapproved saved group or for a broader or unverified saved audience after possible widening. Keep dependent actions pending until any outstanding removal is checked under the final saved settings, including the [same-account rechecks](#recheck-previously-exposed-accounts) after any wider or resumed Family Group sharing that follows unwanted access. [S190 @2026-12-19] [S366 @2026-12-19]

Before any batch viewer request, use the [local association check](#inspect-a-memory-before-widening-or-contacting-viewers) on the verified link for the exact saved item.

**Privacy gate:** <!-- privacy-gate: contact --> A viewer-check request can disclose the Memory URL and family associations to the recipient. Hold the link if the recipient’s reachable associations or identifying details cannot be established and cleared. Before contacting a viewer, answer the privacy gate in `SKILL.md` for the verified locator, file, title and reachable identifying details. Apply the [interview release check for this viewer and route](#clear-reachable-interviews-for-a-viewer-check) to each request. Obtain the user’s approval for that exact recipient, channel and message. Send only the approved locator and access question.

Reuse a grant or denial from the visibility-change workflow only if it meets the [current viewer check requirements](#use-a-current-viewer-access-result). If a check is still needed, contact a cleared viewer. For an item approved and saved as Public, ask a cleared non-contributor without Family Group access to open the exact item. For each approved group in the saved audience, ask a cleared non-contributor whose access can come only through that group to open it. Record each audience separately and mark access unverified when a cleared, independent viewer is unavailable. Use the [restricted removal workflow](#remove-an-unsafe-memory-association) if an unsafe association blocks verification. Additions or reattachments stay pending until the applicable access checks succeed and the tag or album change is separately cleared.

#### Rename a saved photo

Use this for a photo already saved in the Gallery. Finish or cancel any pending batch upload first.

**Privacy gate:** <!-- privacy-gate: publish --> Before entering the new title in FamilySearch Memories, obtain explicit authorization for the exact saved photo, its complete contents, the replacement title and the verified contributor-only audience. Clear every identifying detail in the title and item for that destination and audience, and obtain additional permission from each living person whose information would be disclosed. Keep the correction local if the item, audience or clearance is unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details. If the item contains, depicts or links to interview material, also verify before entering any title, description or place that the current interview release covers identifying the narrator through that exact wording for its audience, even if the narrator is deceased. Leave the wording out or keep the item pending if it does not. Before opening a route that displays the photo, apply the [interview reading check](#clear-reading-for-an-interview-check) and verify under the [saved Memory checks](#check-a-saved-memory-before-contacting-viewers) that FamilySearch may keep storing any interview text it shows. Keep the rename pending if either cannot be verified. If any removal of access is still unverified for this photo, even with no record of unwanted access, first run the [access checks for removed audiences](#verify-access-after-changing-visibility), and keep the rename pending until every required removal is verified. In each removed audience, require a current denial from every known former account that should stay excluded. One account per group is not enough. If the photo is attached to a story, or you cannot tell whether it is, also run the [check from each affected story](#verify-access-after-changing-visibility) before entering the identifying title. Cover every audience that should not see the photo, including one that never had access to it, and keep the rename pending until each has a current, verified denial. For a photo with a record of unwanted access, also run the [same-account rechecks](#recheck-previously-exposed-accounts) before entering the identifying title. Require a current denial from each verified account that should remain excluded, and keep the rename pending if any required denial cannot be verified.

If a saved photo displays only an uninformative filename as its title, verify the exact Memory, its complete contents and its verified contributor-only visibility with no Family Groups. Only the original contributor can edit the title. In **Memories > Gallery**, open the verified photo, choose **Edit** beside the title, enter the cleared descriptive title and select **Save Changes**. Reopen the same Memory and verify the saved title and contributor-only setting. [S379 @2026-12-22]

If the reopened Memory shows Public, any Family Group, a wider audience than approved or a visibility you cannot verify, pause further sharing, alert the user and follow the [authorization, restriction and readback steps](#check-a-saved-memory-before-contacting-viewers), even with no record of unwanted access. If the saved title differs from the cleared title, tell the user and keep the rename pending until a correction is cleared, authorized and verified.

Earlier denials predate the new title. After saving, repeat the separately cleared [access checks for removed audiences](#verify-access-after-changing-visibility) for every audience removed from this photo, even one that passed before. Check every known former account that should stay excluded, not only one per group. If the photo is attached to a story, also repeat the [check from each affected story](#verify-access-after-changing-visibility) for every audience that should not see the photo, including one that never had access to it. For a photo with a record of unwanted access, also repeat the [same-account rechecks](#recheck-previously-exposed-accounts). Record access as unverified and keep dependent sharing on hold if any required denial cannot be confirmed. If an excluded account can still open the photo, [act on the failed restriction](#act-on-a-failed-restriction).

#### Tag a person in a photo

**Privacy gate:** <!-- privacy-gate: link --> Entering or adjusting a person tag sends identifying text and a profile or photo association to FamilySearch. Clear the exact displayed name and profile association for that Memory’s viewers before entering the name or adjusting the tag. Add or adjust the tag only after the saved setting and applicable independent access checks confirm the approved audience. If the photo can be reached with an interview or story and its tag could identify the narrator, use the [interview release check for a proposed tag](#tag-a-person-in-a-story-or-audio-file) before entering a name, saving a name-only tag or attaching a profile. Clear the proposed identification for everyone who could reach it through the photo and its associated routes. Keep the tag or profile link pending if the narrator’s terms are unknown or do not cover that identification. Before attaching any profile to the photo, check whether that association could let viewers find an interview, including through the photo’s story or album. Verify that every reachable interview’s release covers the exact new association, route and audience, even if the linked profile belongs to someone else and the narrator remains anonymous. Keep the link pending if reach or release terms cannot be established or do not cover that use.

Before adding a tag or making a separate box adjustment, record the [complete saved tag baseline and approved change](#verify-a-saved-memory-tag).

In the website Memory Viewer, open the photo and select the area to tag. Select the verified person’s profile, resize the tag to fit and save with the green check mark. Immediately follow the [saved tag readback](#verify-a-saved-memory-tag) for its displayed name, profile and box. For a tag you created, use **Tagged People > gear > Move or Resize this Tag** to adjust the box, then save and repeat the readback. Check the intended person’s **Memories** tab for the same item. [S124 @2026-12-19] [S365 @2026-12-19] [S369 @2026-12-19]

#### Tag a person in a story or audio file

**Privacy gate:** <!-- privacy-gate: link --> Tagging a person in a story or audio file sends a name or profile association to FamilySearch and can expose it to Memory viewers. Answer the [privacy gate](../SKILL.md#privacy-gate) for the exact Memory, name, profile association and saved audience before entering the name or saving the tag or attachment. Confirm that the saved setting and applicable independent access checks match the approved audience. Clear the exact displayed wording of a name-only tag separately for the Memory’s audience. Before attaching a profile, also clear the profile association and the wording that could be displayed after attachment. Keep the link pending if you cannot clear that wording. For a proposed tag that could identify an interview narrator, apply the [interview release rules](family-interviews-and-oral-tradition.md#get-consent-before-recording-and-authorization-before-sharing), even if the narrator is deceased. Before entering any name or saving either tag or attachment, verify that the release covers identifying the narrator through the exact displayed name or profile association on this Memory for its audience. Keep both name-only tags and profile links pending if the narrator agreed only to anonymous use or the applicable terms are unknown or insufficient.

Before attaching any profile to a story or audio file, apply the [interview release rules](family-interviews-and-oral-tradition.md#get-consent-before-recording-and-authorization-before-sharing) to each interview the new association could make reachable. Include interviews reachable through a linked photo or shared album even when the item being tagged is not itself an interview. Verify that every applicable release covers that exact profile association, route and all viewers who could use it. Apply this check even when the profile is for someone other than the narrator and the narrator will remain anonymous. Leave the association pending if the reach or terms are unverified or the release does not cover that use.

Record the [complete saved tag baseline and approved change](#verify-a-saved-memory-tag) before each save. When attaching a profile after a name-only save, verify the prior save and use its complete verified tag set as the new baseline before attachment. For each applicable shared audience, use the [current viewer check and contact gate](#use-a-current-viewer-access-result) to establish independent access with the saved name-only tag in place before the second save. A result from before the name-only save leaves that scope unverified. Keep the profile link pending if the updated check cannot be cleared or completed.

In **Memories > Gallery**, use **Filter** to locate the exact story or audio file. Open it, choose **Tag People** and type the cleared name. If the verified profile is offered, select that profile and click **Tag Selected**, then immediately [verify the saved tag](#verify-a-saved-memory-tag). If the profile is missing from the suggestions and the name-only tag has been separately cleared, choose **Add New > Tag Selected**. Immediately verify the exact saved display wording before looking up or attaching a profile. Once that wording is verified and the attachment is separately cleared, open the saved name tag and choose **Attach to Tree** for that tag and select the intended profile by verified name or PID. Leave the link pending if you cannot establish the profile. After attachment, verify the displayed wording again, along with the saved profile link [S371 @2026-12-20].

Follow the [saved tag readback](#verify-a-saved-memory-tag) after each save, including a name-only save with the profile still pending.

#### Verify a saved Memory tag

Before each tag addition, attachment, adjustment, detachment or removal, record the complete current set of tags on the exact Memory in the authorized contributor’s view. Record each displayed name, exact linked profile or verified absence of a link, and box position when applicable. Record the one approved change and the complete expected set after it. Keep the tag change pending if the exact set or approved result cannot be established.

Immediately after each change, reopen the exact Memory and compare the complete saved tag set with the baseline and the approved change, even on an already shared Memory and when no further viewer contact is planned. Check for unexpected or missing tags or links and changes to other displayed names or boxes. A verified change to the intended tag leaves the complete set unverified until this comparison passes. If any change is outside approval or the complete set is unverified, record the mismatch or uncertainty, pause further tags and dependent sharing, and apply the applicable restriction or correction below.

Reopen the exact Memory in the authorized contributor’s view immediately after saving any tag and compare the displayed name with the exact wording cleared for its audience. Check a name-only tag before any profile lookup or attachment. FamilySearch says a living person’s name in an unattached tag is visible to anyone who can see the Memory [S186 @2026-12-20].

After attaching a profile, reopen the exact Memory again and compare the wording now displayed with the exact wording approved for the linked tag, including any change from the original name-only wording. When a profile link is expected on the saved tag, verify that it opens the intended profile and that the same Memory appears in that person’s **Memories** tab. For an expressly approved name-only tag with no intended profile, verify that it is unattached and record the name-only scope. If only the cleared name has been saved and a future attachment is planned, verify that the tag is unattached and record the planned link as pending. Verify the saved box when the tag has a position. Record the displayed wording, profile link, profile entry and placement as separate results, as applicable. Record a confirmed wrong profile, wrong tag position or the item on the wrong tagged profile as an observed mismatch. Preserve the exact Memory reference and any observed mismatch locally.

After a name-only save on a shared Memory, use the [current viewer check and contact gate](#use-a-current-viewer-access-result) for each affected audience, including when the name alone is the approved final tag. Use a separately cleared viewer and a current result from after that save. Verify the exact displayed wording and absence of a linked profile from the viewer’s account separately from whether the Memory opens. Keep identification and dependent sharing pending until each applicable result is verified. For unexpected exposure, use the [tag visibility correction](#contain-unexpected-tag-visibility).

After a profile attachment, use the [current viewer check and contact gate](#use-a-current-viewer-access-result) for a separately authorized independent result from each affected audience after that save. Use the exact Memory and verified viewer account. Apply the [linked Tree profile access check](#verify-viewer-access-to-the-linked-tree-profile) to each viewer for a living or possibly living person’s tag. Clear the entire potential reach, including any identifying wording or linked profile, before involving the viewer. Record whether the Memory opens, whether the tag’s wording is visible and whether the profile association is visible as separate results. Compare each result with the approved scope for that audience. Keep the identification and dependent sharing pending until each required result is current and verified. Apply the [unexpected tag visibility correction](#contain-unexpected-tag-visibility) if a viewer can see any unapproved name or link.

If you cannot verify a required part of the saved tag, record that part as unverified, separately from any observed mismatch. This includes an unreadable name, an uncertain saved profile link or profile entry, and any uncertainty about whether a box applies or where it is placed. Pause further sharing, viewer contact and attachment that depend on the result. For a shared Memory or one whose audience is unverified, alert the user immediately and use the [restriction gate and local readback](#check-a-saved-memory-before-contacting-viewers) to obtain authorization for the exact item’s contributor-only correction and verify both **Private** and no Family Groups on the reopened item. Keep a Memory already verified as contributor-only at that setting. Hold removal until the exact saved association and grounds for removal are verified and the removal is separately authorized.

If the saved wording is outside the approval, pause sharing and alert the user immediately, even with no profile link. Do the same for a confirmed unsafe profile or position mismatch. Follow the [restricted tag or profile removal](#remove-a-tag-or-profile-link) for the exact saved association. If the item is shared or contributor-only visibility is uncertain, obtain authorization to restrict it and confirm the saved restriction before removing the tag or profile link. When the displayed name itself is unsafe, obtain approval to remove that exact tag. Verify the removal in the reopened Memory. Keep additions and reattachments pending until the saved audience and applicable actual access checks confirm the approved scope and the corrected association is separately cleared.

If a saved profile or box placement is confirmed wrong, pause work that relies on the tag, even when the displayed name matches the approved wording and the mismatch exposes no uncleared information. Record the exact Memory and wrong association locally. For a safely correctable box, use the [photo tag gate and adjustment](#tag-a-person-in-a-photo). For a wrong link, use the [authorized tag or profile removal](#remove-a-tag-or-profile-link), then apply the appropriate tag gate before attaching the verified profile. Reopen the exact Memory after the authorized correction and confirm the wrong association is gone and the required name, profile link, profile entry and box match the corrected scope. Keep dependent work pending if authorization or any required readback is missing.

##### Verify viewer access to the linked Tree profile

For a tag linked to a living or possibly living person, verify each test account’s access to the exact Tree profile independently of its access to the Memory. Use existing evidence tied to that account and profile, or a separately cleared read-only profile check. When both profile access and profile denial can apply within the proposed Memory audience, use separately cleared viewers for both cases. Record whether each account can see the Tree profile, whether it can open the Memory and whether the name and profile link appear as separate results. Leave each untested case unverified. Keep an access check pending when the required account, route or potential disclosure cannot be cleared.

##### Contain unexpected tag visibility

If a viewer can see a name or profile link outside their approval, pause dependent sharing and alert the user. Apply this even when the viewer may open the Memory and the saved wording, profile and placement match approval. Record the exact verified account, Memory, route, time and information visible. Obtain separate authorization to restrict access or correct the exact saved association, and verify any authorized change in the contributor’s view. Use the [same-account withdrawn tag checks](#check-a-removed-tag-from-previously-exposed-accounts) under the final saved settings, even if the approved correction leaves the Memory accessible. Keep dependent sharing pending until the same verified account can no longer see the unapproved name or link.

#### Change saved Memory visibility

**Privacy gate:** <!-- privacy-gate: publish --> Changing a saved Memory’s audience can expose the file, the people shown or named, and its displayed associations to additional FamilySearch viewers. Keep the narrower setting if the proposed audience’s reachable contents or associations cannot be established and cleared. Before making a Memory Public or adding any Family Group, answer the privacy gate in `SKILL.md` for the exact item, full approved contents, reachable associations and proposed audience. Before making a Memory **Public** or adding any Family Group, apply the [interview release rules](family-interviews-and-oral-tradition.md#get-consent-before-recording-and-authorization-before-sharing) to each interview the full proposed audience could reach, even if the narrator is deceased. Include both interviews in the item itself and interviews newly reachable through a photo, profile, tag or album association, even if no link will be sent. Verify that each applicable narrator’s release covers the exact recording or excerpt on FamilySearch, the route and use, and the full proposed audience. If the terms are unknown, limited to a contributor-only deposit, or otherwise insufficient for the proposed audience, keep the current narrower setting and leave widening pending. Use the separate [restriction gate](#check-a-saved-memory-before-contacting-viewers) for an authorized narrowing.

Before any visibility or Family Group change, carry forward every verified account recorded for unwanted access to this exact Memory. Before restoring or widening access after a corrective reset, require the [same-account denials](#recheck-previously-exposed-accounts) under the verified contributor-only settings before widening. Plan a fresh recheck under the new saved settings for each account that remains excluded, even when the previous saved list had no groups to remove. A proposed change that would retain or restore access for one of those accounts requires the user’s separate, explicit approval for that exact account, proposed audience and its reachable information before widening. Carry forward each intended but unverified removal as well. If a new approval would retain an audience previously marked for removal, record the user’s explicit decision for that exact audience and the information it could reach. Confirm the full proposed scope and use the publish gate above.

Before changing any setting, record the exact Memory’s original saved visibility and complete previous Family Group selection locally, along with the exact approved visibility and Family Groups. Record what you can confirm and mark any setting or group list you cannot establish as unverified. Before saving, record each intended removal of Family Group access and any Public or overall access to be withdrawn for the exact Memory, with available prior access evidence. Keep unverified removals in that record through a failed save, contributor-only reset or later audience change. Note any step that could let new viewers in, even if another step removes access. Once a widening step is submitted, treat it as possibly applied even if the save confirmation is missing. Before widening, verify the complete saved Memory against the approved version and use the [local association check](#inspect-a-memory-before-widening-or-contacting-viewers) for the proposed audience. Confirm any required unsafe association removal first. Apply the privacy gate above before changing that audience. Use the pencil beside **Visibility** to change a saved Memory, then choose the cleared setting and confirm with **Continue**. For group sharing, set that item to **Private** and use **Choose Group** for the approved Family Groups. Check the selected groups before completing each item. Reopen the exact Memory in the authorized contributor’s view and compare its saved visibility and complete saved Family Group selection with the approved result. Flag each saved group outside the approved list and each missing approved group separately, along with any different visibility. The help does not specify where saved group names appear when reopened. [S190 @2026-12-19] [S366 @2026-12-19]

If any saved Family Group is outside the approved list, pause sharing and alert the user, even if the group count matches or an approved group is missing. Apply the same correction if any widening could have taken effect and the saved audience is otherwise broader than approved or cannot be verified. Use only the [restriction, prior-audience record and verification steps](#check-a-saved-memory-before-contacting-viewers). Obtain authorization to set the verified exact item to **Private** with no Family Groups, then reopen it and verify both settings locally. If this verified contributor-only setting matches the explicitly approved final audience, finish the local content and association checks, then continue directly to the [independent revocation checks](#verify-access-after-changing-visibility) for the recorded removed groups, any withdrawn Public access and overall access. Keep the corrected setting in place during those checks. Mark any revocation that cannot be cleared or established as unverified and hold dependent actions. If the correction cannot be verified or the contributor-only setting is temporary, keep the final audience and dependent actions pending. Keep a verified narrower setting in place. Consider a later widening only after fresh clearance and when the complete saved audience can be verified.

If readback confirms that only approved access is missing, use the [shared check for a verified narrower audience](#check-a-saved-memory-before-contacting-viewers). Keep the approved settings already saved while any addition is pending. If the submitted change could only narrow access, record an unreadable result as an unverified restriction. After a narrowing-only save, alert the user immediately if the saved audience is still broader than approved or if its scope cannot be verified and former viewers may still reach the item. Preserve the original audience and prior access evidence for the exact Memory. Follow the [separately authorized restriction and verification steps](#check-a-saved-memory-before-contacting-viewers) and carry forward every outstanding removal for the relevant independent checks. Keep sharing, viewer contact, tagging and attachment pending if the exact item, approved audience or required restriction is unverified, or the saved audience differs from the approved result.

##### Verify access after changing visibility

After any saved visibility or Family Group change, including a narrowing-only save or corrective reset, verify the saved scope and use the [same-account rechecks](#recheck-previously-exposed-accounts) for every verified account that previously had unwanted access and remains excluded. Require a denial under the latest saved scope from each of those accounts. Record those results separately from group and overall checks, even if a different viewer has already verified a group withdrawal. Keep actions that depend on the saved scope on hold until all required same-account checks succeed. Before requesting any visibility recheck, use the [local association check](#inspect-a-memory-before-widening-or-contacting-viewers) on the exact link you intend to send. After a tag or profile link removal with observed exposure, or a Detach that leaves a name and a previously checked account still excluded, also complete the [same-account withdrawn tag checks](#check-a-removed-tag-from-previously-exposed-accounts) under the final verified settings, even if an affected viewer can still open the Memory.

**Privacy gate:** <!-- privacy-gate: contact --> A request to recheck access can disclose the Memory URL and a viewer’s former or current Family Group association, and a failed restriction can expose the full Memory. Hold the link if the recipient’s reachable associations or identifying details cannot be established and cleared. For each request, answer the privacy gate in `SKILL.md` for the verified locator, full item and associated information that viewer could reach. Obtain the user’s approval for that exact recipient, channel and message. Before asking a viewer outside the intended audience to open the item, get explicit permission under the [shared privacy gate](../SKILL.md#privacy-gate) for that viewer to see everything they could reach for this check, including permission from each living person whose information they could see. If permission is missing, leave the restriction unverified for that viewer. Apply the [interview release check for each viewer and route](#clear-reachable-interviews-for-a-viewer-check) before contact, including when revocation is expected. Withhold the link and leave revocation unverified for that viewer if the check cannot be cleared. For an authorized check, send only the approved locator and access question.

Once the saved audience matches the approved change, compare the original and verified saved settings to identify retained and removed groups before choosing viewers. Include outstanding intended group, Public and overall removals from the local record even when a reset left no groups in the current comparison. Apply the relevant removal checks below to those audiences after verifying the final saved settings. Keep dependent sharing, tagging and attachment on hold while any required removal is unverified. Confirm access to the exact item from each approved audience’s side. Apply the [current viewer check requirements](#use-a-current-viewer-access-result) to any grant or denial you reuse. If the previous group list is incomplete or unverified, leave any overlap or revocation check that depends on it unverified and keep dependent sharing or attachment pending. Contact a viewer for a check only when you can establish that they meet its access conditions. After changing an item to Public, ask a cleared non-contributor outside all previously and currently selected Family Groups to open it. FamilySearch describes Public items as available to anyone [S366 @2026-12-19]. While the item is Public, record any group removal from the saved audience list when available and mark its effect on access as unverified. After changing a Public Memory to Private, with or without Family Groups, ask a cleared non-contributor outside every previously or currently selected Family Group to try the exact item. Use this check also for an outstanding removal of Public access after a reset. To confirm Public revocation, require prior independent evidence that the same verified account actually opened that exact Memory through the Public setting before the original removal attempt. Verify that the item was Public at that observation and that contributor access or a selected Family Group cannot explain it. If only the former Public setting is known or that account’s prior access through the Public route cannot be isolated, record only the current denial and leave Public revocation unverified. Record a failed restriction if that viewer can still open it and [act on the failure immediately](#act-on-a-failed-restriction). Record the restriction as unverified if the check is unavailable or inconclusive. In either case, keep any further sharing or attachment that depends on the restriction on hold.

For an item with restricted visibility, check each Family Group separately. For each newly added or retained Family Group, ask a cleared non-contributor whose access can come only through that group to check access. For each removed group, ask a cleared non-contributor from that group to check access only if they belong to no other Family Group selected before or after the change. For a still-excluded group carried through a reset, use the saved settings recorded before its original removal attempt and the final saved settings to apply the isolation check. Confirm that the same verified account actually opened the exact Memory through that group before the original removal attempt. Use prior access evidence that isolates that group from Public access and other routes. If prior access through that group is unverified, record only the current denial and leave that group’s revocation unverified. If the viewer can still open the Memory with no remaining authorized access, record the observed failure and [act on it immediately](#act-on-a-failed-restriction). Attribute the failure to a specific group only when its prior access and current result are both isolated. If only overlapping viewers are available, record any access observed and leave each affected group’s revocation unverified. Record each audience separately and mark any unavailable or inconclusive check unverified.

When a visibility or Family Group change alters what someone could reach through an associated album, repeat the [checks from affected Memories](#verify-album-access-from-affected-memories) and the [previously distributed URL checks](#verify-previously-distributed-album-links) after confirming the approved saved settings. Apply these separately authorized checks even if the album membership is unchanged and no new URL is being sent. Hold dependent sharing until each applicable route is verified and any unapproved access is resolved.

If an attached photo’s visibility or groups change who should be able to see it, identify each affected story. Repeat the [photo check from the story itself](#use-a-current-viewer-access-result) for each affected story audience that should no longer see that photo. Use separately cleared readers after the final saved settings, even if a check on the photo’s own page already returned a denial. Keep the restriction and dependent sharing unverified if a required story route cannot be checked safely.

After any visibility or Family Group change on a Memory with a profile-linked tag or a name-only tag, use the [current viewer check and contact gate](#use-a-current-viewer-access-result) to extend each newly admitted or retained audience’s separately authorized check after saving. Include each added or retained Family Group and each applicable Public audience. For a name-only tag, verify the exact displayed wording and absence of a linked profile from each separately cleared viewer’s account, including a name left by Detach. For a profile-linked tag of a living or possibly living person, apply the [linked Tree profile access check](#verify-viewer-access-to-the-linked-tree-profile) to each viewer. Record access to the exact Memory, visibility of the displayed name and visibility of the profile link separately for each viewer and route. Compare them with the approved results for that audience. Use the existing applicable route and group isolation checks. Keep the identification and dependent sharing pending until each required result is verified. Apply the [unexpected tag visibility correction](#contain-unexpected-tag-visibility) if the check shows an unapproved name or profile link.

For a Private Memory, run the overall restriction check only for an intended overall withdrawal, including one that remains unverified after a reset. Record its result separately from each removed group’s result. When a change grants access without withdrawing any access and the exact Memory has no outstanding revocations, record revocation as not applicable and verify the approved viewers’ access as above. If an overall withdrawal applies, use a cleared non-contributor whose verified account actually opened the exact Memory before the original removal attempt and has no remaining authorized access under the final saved settings. Reuse a denial only if it meets the [current viewer check requirements](#use-a-current-viewer-access-result). Otherwise, ask that viewer to try the exact item. Use a viewer who belonged to more than one removed group only for the overall restriction. Establish each group’s prior access and current result separately. If any checked former viewer with no remaining authorized access can still open the item, record the overall restriction as failed and [act on the failure immediately](#act-on-a-failed-restriction). Keep the effect of each overlapping group unverified when its access cannot be isolated. A denial applies only to the viewer checked. If no suitable viewer is available, any removed audience remains unverified or any required same-account result remains unresolved, mark the overall restriction unverified unless a failure was observed. Keep further sharing or attachment that depends on a failed or unverified restriction on hold.

##### Act on a failed restriction

If a cleared, independent former viewer with no remaining authorized access can still open the exact Memory, record the failure, alert the user immediately and pause further sharing, routine viewer requests, tagging and attachment. Take these steps even when the saved audience matches approval. Record each verified account that demonstrated unwanted access to the exact Memory, the time of its latest observed access and the saved scope at that observation. Retain the record through the correction and any later change that restores or widens access. For a Memory that is not already verified as contributor-only, follow only the [restriction gate and local readback](#check-a-saved-memory-before-contacting-viewers) for the exact item’s contributor-only correction. If the item was already verified contributor-only when access was observed, keep that setting and leave the exposure unresolved.

##### Recheck previously exposed accounts

For routine restriction and sharing rechecks, check each previously exposed account after the contributor-only correction is verified locally and the local content and association checks pass. Confirm each exact account’s denial under that saved scope before widening. Recheck each still-excluded account after any later visibility or Family Group change is saved and verified, including a change that only narrows access. A denial under contributor-only settings applies only to that saved scope. Keep the rechecks pending if you cannot verify the settings being tested. Use the [viewer isolation criteria](#verify-access-after-changing-visibility) and [local association check](#inspect-a-memory-before-widening-or-contacting-viewers) for the exact Memory and each affected account. Establish that each viewer will use the same verified account on the exact Memory. If the user separately and explicitly approved an affected account for access under the new scope, record that decision and use the applicable approved viewer check for that account after verifying the new saved settings.

For a denial check before Detach, use the exact unchanged Memory with the tag still attached. Verify the saved visibility and Family Groups required for removal, the exact locator and the same verified account that remains excluded. Inspect and separately clear for this account and this read-only check the full Memory and every file, association, name and other identifying detail the account could reach if it can still open the item, even if the association remains unsafe for ordinary sharing. Keep Detach pending if any part of that reach or clearance is unknown. A separately cleared check asks only whether the exact Memory opens and ends as soon as the answer is known. Routine contact and release remain on hold.

For a withdrawal required before Detach, apply the prior-access, same-account and viewer-isolation criteria in [the Public, removed-group and overall withdrawal checks](#verify-access-after-changing-visibility). Compare the original audience and the verified restricted audience, even when the restrictions are temporary. Use the read-only clearance above and the contact checkpoint below for this decision. An unknown prior audience, missing proof of prior access or an account whose access cannot be isolated leaves the applicable withdrawal unverified. Keep Detach pending when a required withdrawal remains unverified.

**Privacy gate:** <!-- privacy-gate: contact --> A same-account denial request can expose the Memory locator, full item and reachable associations to a previously exposed account or one whose access should now be withdrawn. Answer the privacy gate in `SKILL.md` before contacting any viewer. Obtain permission for the full Memory and everything that account could reach even for an expected denial, including permission from each living person whose information could be seen. Apply the [interview release check for this recording, viewer and use](#clear-reachable-interviews-for-a-viewer-check) before contacting the account, even for an expected denial. If release terms are uncertain or insufficient, withhold the link and leave this account’s revocation unverified. Obtain the user’s approval for that exact check, recipient, channel, locator and message. Hold the request if any of that scope is unclear or uncleared. Send only the approved locator and access question.

For each applicable withdrawal before Detach, request a denial check from a cleared former viewer who meets its criteria, unless an existing denial meets the [current viewer check requirements](#use-a-current-viewer-access-result) for that withdrawal. Use the unchanged Memory under the verified restricted settings with the tag still attached. A result can satisfy the separate check for that same account when it meets both sets of requirements. If a qualifying denial or its clearance is unavailable, keep Detach pending. If any excluded account opens the item, [act on the failed restriction](#act-on-a-failed-restriction) and keep Detach pending.

Before Detach, request a current denial from each verified former account that remains excluded, including accounts whose earlier access was authorized while the linked name was hidden. Obtain separate clearance for each check and use the exact unchanged Memory under the verified restricted settings with the tag still attached. Reuse a separately cleared denial only if it meets the current viewer check requirements and follows that account’s latest demonstrated access. A denial from a different viewer only establishes that viewer’s result. Keep Detach pending if any required account, clearance or denial is unverified. If any excluded account opens the item, [act on the failed restriction](#act-on-a-failed-restriction).

For other restriction and sharing rechecks, use the same contact checkpoint. Request a fresh denial check from each verified account that demonstrated unwanted access and remains excluded, unless a denial from that same account meets the [current viewer check requirements](#use-a-current-viewer-access-result). Require a denial under the verified current settings after that account’s latest demonstrated unwanted access to this Memory. Earlier denials leave the exposure unresolved even if the item is already contributor-only and the settings and memberships are unchanged. A result from a different member of the same Family Group leaves the exposed account’s access unverified. If a matching account or its denial cannot be verified, or clearance or saved readback is missing, keep its exposure unresolved and hold dependent sharing, tagging and attachment. If any excluded account still opens the item, [act on the failed restriction](#act-on-a-failed-restriction). End the correction attempt while exposure is unresolved and preserve each observed failure.

### Assemble a FamilySearch album

**Privacy gate:** <!-- privacy-gate: link --> An album name and its item associations can disclose living people’s identities and relationships to FamilySearch and people who can reach the album. Answer the privacy gate in `SKILL.md` before creating the album or adding items. For an addition, clear the exact album, each Memory and the identifying details and associations people could reach through the new membership, even without a new shared link.

For a person, branch or topic, create a named album under **Memories > Gallery > Albums > New Album** and click **Save** [S183 @2026-11-23], [S184 @2026-11-23].

Before adding anything, use authorized access to record the exact destination album and its complete saved membership by verified Memory references. Record the approved new Memories by exact reference. Use the local [saved Memory and association checks](#check-a-saved-memory-before-contacting-viewers) in the authorized contributor’s view to verify each item’s complete contents, saved details and audience. For another contributor’s photo, obtain the contributor’s separate confirmation under the gate below. Confirm what the album’s audience could reach through each new membership. Skip an approved item already in the album and leave the addition pending if you cannot establish the complete baseline, exact new items, reachable scope or approval.

**Privacy gate:** <!-- privacy-gate: contact --> An authorized contributor check can expose the exact Memory, its audience and family associations. Clear the exact contributor, confirmed photo locator, private channel, message and information it could reveal under the [privacy gate](../SKILL.md#privacy-gate) before asking. Keep the request local if its scope or permission is unresolved.

For a photo contributed by someone else, ask the verified contributor to inspect that exact saved photo in their contributor view only after clearance. Obtain the permitted evidence of its complete saved contents, details, visibility and any saved Family Groups. Record the contributor’s confirmation separately from the manager’s album membership and viewer checks. Limit the manager’s changes to the album membership. Keep the addition pending if required contributor evidence or a required correction is unavailable or unverified.

**Privacy gate:** <!-- privacy-gate: contact --> A pre-addition restriction request can disclose the original Memory and unexpected saved access. Before asking the contributor to correct the original’s visibility, separately clear the exact contributor, Memory locator, private channel, message and any information the request would reveal. Answer the [privacy gate](../SKILL.md#privacy-gate) for this follow-up and keep the request local if its scope or permission is unresolved.

When the original needs a visibility correction and the separate follow-up is cleared, ask the verified contributor to apply the separately authorized restriction under the [saved Memory restriction gate](#check-a-saved-memory-before-contacting-viewers). Obtain authorized evidence of the resulting saved audience before adding the item. Keep the addition pending if contact, correction or saved readback cannot be cleared and verified.

Before adding each Memory, establish its applicable actual access through the [current viewer check and contact gate](#use-a-current-viewer-access-result). Include each affected audience that could discover the destination album through the new Memory or a Memory already in that album. Verify and clear what the approved viewers could reach after the proposed addition on each affected route, including the album title, associated identifying details and other Memories. Keep the addition pending if a required current viewer result or the complete reachable scope and authorization is unverified. Check the saved album and its resulting access separately after the addition.

Before any **Add** or drop, apply the [interview release rules](family-interviews-and-oral-tradition.md#get-consent-before-recording-and-authorization-before-sharing) to each interview being added and any interview made discoverable by the new membership. Verify that each applicable release covers the exact recording or excerpt on FamilySearch, the proposed album association and use, and everyone who could reach it through the resulting album or Memory routes. This is required even if no link will be sent, a viewer result can be reused or the narrator is deceased. Keep the addition pending if the reach or any release terms are unknown or insufficient. Include the reach of previously distributed album URLs that may still work in the audience you clear before the change.

For any **Add** or drop, match every item about to be added to the Memories approved for that write by its verified reference. Establish that all and only those approved items are selected for the exact destination. A selection count, matching title or thumbnail alone leaves identity unverified. If you cannot confirm the exact selection or destination, keep the action pending. When the individual Memory page route is offered, you can obtain approval for that exact single-item addition and verify the item and destination before using it [S185].

In the Gallery, click **Select** and then each approved Memory’s check mark. Confirm the full selected set, choose **Actions > Add to Album** and select the intended album. When the exact selection and destination are verified, click **Add** for the verified Gallery selection [S185 @2026-11-23].

For a photo contributed by someone else, use its existing Memory page. In the **Information** panel, choose the folder icon, then **Add to Album**. Verify that the open Memory is the exact cleared item and that the selected album is the approved destination. Then click **Add** for the verified single Memory [S183 @2026-11-23], [S185 @2026-11-23], [S186 @2026-11-23].

For drag-and-drop from the Gallery, verify the full selected set and intended album before starting. Drag from one selected Memory onto the verified album and release when the album name changes color. If the selection or destination becomes uncertain, hold the drop [S185 @2026-12-19].

After either **Add** or a drop, reopen the exact album in the authorized view. Compare the complete saved membership by exact Memory reference with the baseline plus all and only the approved additions. If the approved additions were A and B but the newly saved entries are A and C, record B as missing and C as unexpected even though the count matches. Record any other mismatch separately from membership you cannot verify. Treat the saved count as a navigation clue [S185].

Hold further additions, routine viewer contact and sharing while the saved membership is unexpected or unverified. Alert the user to any confirmed unexpected addition. For a verified unsafe or unapproved association, use the [authorized album membership removal](#remove-a-memory-from-an-album-you-manage) for that exact album and Memory. Keep the existing contributor and album-manager permission limits. After any authorized correction, reopen the album and repeat the complete saved membership comparison before using it for an access check or release. Complete the applicable [former album viewer check](#verify-an-album-correction-from-a-formerly-exposed-account) before a dependent retry or release. Leave an unclear item, removal or exposure pending. If you have verified the entire saved album and the only remaining difference is a missing approved addition, keep routine viewer contact and ordinary sharing on hold. For that verified partial save, separately clear and complete the applicable [access checks from affected Memories](#verify-album-access-from-affected-memories) and [checks of previously distributed links](#verify-previously-distributed-album-links). Use current results for the actual saved membership, resolve any unapproved access and hold the retry if a required result remains unverified. Obtain approval for a separate attempt for the missing item, using the newly verified membership as the baseline. Do not retry an uncertain batch.

#### Verify album access from affected Memories

**Privacy gate:** <!-- privacy-gate: contact --> Checking the album through an affected Memory can disclose the item, album and reachable family associations. Before requesting a check, separately clear the exact Memory, route, verified viewer, private channel, message and everything reachable from that Memory. Apply the [interview release check for this viewer and route](#clear-reachable-interviews-for-a-viewer-check) under the [privacy gate](../SKILL.md#privacy-gate). Keep the request local if its scope or permission is unresolved.

Once the complete saved membership is verified, ask a separately cleared, independent Memory viewer to check the album from the exact affected Memory for each applicable audience route. Include both newly added Memories and retained Memories whose viewers could find a changed album or reach additional information through it. After restoration, include the restored Memory and each existing affected Memory whether or not a new addition was made. Record what each audience can discover and reach starting from each affected Memory separately from an album-link result. Hold sharing if any required route remains unverified. For unexpected access on this route, use the [album access correction](#correct-unexpected-album-access).

#### Verify previously distributed album links

After any verified saved membership change, including restoration or removal, or a change to an item’s visibility or associations that changes what is reachable, identify previously distributed album URLs that may still work and the affected audiences that could use them. Check each relevant earlier URL even when no new link is being sent or no previous exposure was observed. Use evidence from after the latest membership change and any later change to what is reachable. Verify each URL and route separately from opening the album through an affected Memory.

**Privacy gate:** <!-- privacy-gate: contact --> Checking a previously distributed album link may expose changed membership and family associations to the recipient. Clear the exact verified account, URL, private channel, message and everything reachable through the URL before requesting a check, even for an expected denial. Apply the [interview release check for this viewer and route](#clear-reachable-interviews-for-a-viewer-check). Withhold the request if its reach or permission cannot be cleared.

After clearance, ask the verified earlier recipient to check the previously distributed album URL. Record whether the account can open the album and exactly which Memories and identifying details it can reach. Hold dependent sharing if any applicable route, audience or result remains unverified. For unexpected access on this route, use the [album access correction](#correct-unexpected-album-access).

End an album audit after recording the results and addressing any unexpected access. Start outgoing-link preparation only for a separately requested delivery.

#### Prepare a requested album link delivery

Use this section only if the user separately requested ordinary delivery of the album link.

**Privacy gate:** <!-- privacy-gate: publish --> The album link can expose its title, photos and family associations involving living people to recipients and anyone they forward it to. Answer the privacy gate in `SKILL.md` for the sharing audience before sending the link.

Once the membership comparison succeeds and applicable former album viewer checks are current and verified, use the [local association check](#inspect-a-memory-before-widening-or-contacting-viewers) to confirm what each intended viewer could reach, including the album title, its complete reachable membership and associated identifying details. Clear the complete reachable album scope for that viewer before sending anything. Record what the account can open in the album separately from access to the individual Memory [S186 @2026-11-23]. After the local checks, open the album’s **Share** control [S187 @2026-11-23] and review the outgoing URL locally before any link test or ordinary delivery.

Compare the outgoing URL with the locator in any prior access result for that recipient. Reuse a result only when it is a current independent result for this exact outgoing URL, verified intended account and unchanged reachable scope. If there is no such result, withhold ordinary sharing and clear a new check. Confirm the local reach and consent for the exact URL, including the [interview release check for this viewer and route](#clear-reachable-interviews-for-a-viewer-check), and use the [current viewer check and contact gate](#use-a-current-viewer-access-result) for the outgoing URL and the intended viewer’s exact verified account.

**Privacy gate:** <!-- privacy-gate: contact --> Checking a new or changed outgoing album URL can disclose the album and every Memory or association reachable through it. Before sending a test request, clear the exact outgoing URL, verified intended account, private channel, message and everything reachable from that URL under the [privacy gate](../SKILL.md#privacy-gate). Keep the request local if its scope or permission is unresolved.

If no current independent result covers this exact URL and those checks pass, ask that exact verified account for a fresh read-only access check using the outgoing URL. Require a fresh independent result from that exact account. Before ordinary delivery, confirm that the intended recipient can open the exact outgoing URL, reach the intended album and see each Memory they are approved and expected to reach. Keep sharing on hold after a denial, incomplete access or an unverified result, or if any reachable information exceeds approval.

For unexpected access on the proposed delivery route, use the [album access correction](#correct-unexpected-album-access).

Before ordinary delivery, apply the [interview release rules](family-interviews-and-oral-tradition.md#get-consent-before-recording-and-authorization-before-sharing) to each interview reachable through the outgoing album link. Confirm that its current terms cover ordinary delivery over this exact route to the intended verified recipient or audience for the intended purpose. Check this even for an existing album with no additions, a deceased narrator, or the same URL and recipient used for a controlled access check. Withhold the link if the delivery terms are unknown or insufficient. For a separately requested delivery, send the verified album link for ordinary use once the release terms cover it, the required access checks pass and any unapproved access is resolved.

#### Correct unexpected album access

If any album link check shows unapproved access, or a Memory viewer reaches an unapproved association through the album, pause sharing and alert the user immediately. Record the verified account, exact URL and route, latest access time, saved settings and the unapproved information observed. Obtain authorization for the applicable restriction or [association correction](#remove-an-unsafe-memory-association) even when the saved membership matches approval.

**Privacy gate:** <!-- privacy-gate: contact --> A corrective request to a Memory contributor can disclose the affected item, access incident and family associations. Before asking for a restriction on another contributor’s original, clear the verified contributor, private channel, exact message, Memory locator and any incident information the request would reveal under the [privacy gate](../SKILL.md#privacy-gate). Keep the request local if its scope or permission is unresolved.

If a restriction on another contributor’s original is needed and the request is cleared, ask that verified contributor to handle the authorized restriction and confirm the saved result. Keep the exposure pending if the contributor or the saved restriction cannot be verified. For each applicable correction, after local readback, use the [former album viewer check](#verify-an-album-correction-from-a-formerly-exposed-account) to establish from the same authorized account and exact URL that the unapproved information is no longer reachable. Leave the exposure unresolved and dependent sharing pending until that check succeeds.

### Write a story with photos

**Privacy gate:** <!-- privacy-gate: upload, link, publish --> A story’s title, text and images can name or depict living people. They go to FamilySearch and can be visible to the selected audience. Answer the privacy gate in `SKILL.md` for the story, each photograph and the intended audience before entering text, adding images, or choosing the visibility and Family Groups. Include each exact photo and its saved or proposed details and any profile or album associations it could expose. For a new or recreated story containing interview text, apply the [interview release rules](family-interviews-and-oral-tradition.md#get-consent-before-recording-and-authorization-before-sharing) before entering any of that text, even if the narrator is deceased. Verify that the narrator’s release covers the exact excerpt or transcript and its initial deposit on FamilySearch with the approved contributor-only setting. Keep the text local and the story pending if that use is unknown or outside the release. If the item contains, depicts or links to interview material, also verify before entering any title, description or place that the current interview release covers identifying the narrator through that exact wording for its audience, even if the narrator is deceased. Leave the wording out or keep the item pending if it does not.

Before using **Add Image**, check how pairing each proposed photo with the story could identify an interview narrator. Include Gallery photos and check their captions, profile tags and other reachable associations together with the story excerpt for the intended audience. Apply the [interview release rules](family-interviews-and-oral-tradition.md#get-consent-before-recording-and-authorization-before-sharing), even if the narrator is deceased and the photo contains no interview text. If the combination can identify the narrator, verify that the release permits that identification for the intended audience and use. Leave the photo unattached if the permission or reachable information cannot be established.

Before selecting a story image that contains interview material, apply the [interview release rules](family-interviews-and-oral-tradition.md#get-consent-before-recording-and-authorization-before-sharing), even if the narrator is deceased and the story has no typed interview text. Verify that the current terms cover the exact excerpt or transcript visible in the image, its deposit on FamilySearch for a new file, and the exact story association and audience for a new or previously saved image. Include the contributor-only upload and the audience that could reach the image through the story. Keep the image local or leave it unattached if any applicable terms are unknown or insufficient.

**Privacy gate:** <!-- privacy-gate: publish --> Saving a new story photo can expose the file and its identifying details under that photo’s own visibility. Obtain approval to save each exact file with its own contributor-only setting before using direct addition. Hold the upload if you cannot establish that initial setting for each photo.

Use direct addition from files only when you can identify each exact cleared file in the form and verify that it offers separate visibility and Family Group settings for that photo before committing it. Set each new story photo to **Private** with no Family Groups selected before completing its upload or saving the story. The creation guide shows the story visibility step. The image guide describes visibility while adding images to an existing story, and the creation instructions leave separate photo controls unverified [S189 @2026-12-20] [S191 @2026-12-20].

If the form cannot confirm the exact file and its own initial scope, use the [Gallery upload and contributor-only readback](#review-a-memory-batch-and-its-audience) for that file first. Reopen the exact uploaded photo and verify its complete contents, saved details and contributor-only setting before adding it. For a photo already in the Gallery, use the [saved Memory checks](#check-a-saved-memory-before-contacting-viewers) on its own saved audience, full contents and identifying details against its separate approval before selecting it. Use the photo’s own Memory page and clearance for both routes. If identity, details or saved visibility cannot be confirmed, keep that photo pending.

Open **Memories > Gallery > Add Memories > Write a Story**. Use **Add Image** to attach up to
10 photos from the approved files or verified Gallery items after the checks above. Enter a title and use the separate story field to
record the documented people and places shown [S188 @2026-11-23], [S189 @2026-11-23].

After selecting **Next**, choose **Make Private** and select **Save Visibility**. Leave Family Groups unselected for the story. Choose **Done** only after you confirm the contributor-only initial setting for the story and for every new photo being uploaded [S189 @2026-12-20].

Reopen the saved story and confirm **Visibility** is **Private** with no Family Groups selected before considering wider access [S190 @2026-11-23]. Follow the [saved Memory checks and their privacy gates](#check-a-saved-memory-before-contacting-viewers) immediately after saving, even if the story will stay private. For each new photo, verify **Private** with no Family Groups on its reopened Memory page. Check each reused photo’s separately approved saved audience on its own page. Compare the saved identifying details of the story and each photo with their separate clearances. Complete the association check before widening any audience. Confirm who can read the story and record which photographs each approved audience can see as separate results. A private photo attached to a public story stays hidden from viewers without access to the photo [S191 @2026-11-23].

## Find and maintain Family Tree profiles

### Find a profile and check its evidence

If the direct-line profile leaves a gap, use **Search > Family Tree > Find by Name** for a deceased
collateral relative or a documented associate such as a witness, godparent, pallbearer or neighbor.
Enter the name and the documented place and approximate birth or death year. Use the returned
profiles to queue sources and connections to verify [S107 @2026-11-18], [S108 @2026-11-18].

According to the video excerpt, the presenter starts with a historical account’s likely residence
and approximate dates [S218† @2026-12-11]. When residence is the clue, open **More Options** in
**Find by Name** and add **Residence**. Search the person’s name with the place and date range in
the residence fields. Leave unknown birth and death details blank [S108 @2026-12-11],
[S147 @2026-12-11]. On the candidate’s details page, click the person ID and choose **Copy ID**
if a menu opens [S219 @2026-12-11]. Keep the PID in the working packet pending identification.

Use **Find by ID** when you already have the Family Tree person ID (PID), and save that PID and the
profile URL with your findings. A name search of the public Tree covers profiles listed as deceased.
Log a miss as no public profile found by that search. A living or confidential profile can be outside
that view [S107 @2026-11-18], [S108 @2026-11-18], [S126 @2026-11-18].

Open the full person page from the result. Inspect **Sources** for attachments, **Collaborate**
for notes and discussions, **Memories** for documents and photos, and **Details > Family Members**
for linked parents, siblings, spouses and children. Check those links and the attached records
before accepting the identity shown on the profile [S107 @2026-11-18], [S109 @2026-11-18].

Open the attached **Sources** entry and look for the document or a citation that locates it
[S206 @2026-12-11]. If the entry gives only a label such as “Personal Information,” keep the
associated fact unverified [S205 @2026-12-11].

Based on the available excerpt, if Family Tree displays a notice about missing source attachments, record what the notice refers to in your worklist. Check the contributor’s explanation for a citation you can follow, and keep the claim provisional until you inspect the evidence. This guidance is based on the available excerpt. [S377]

To audit a displayed death date, open the pencil beside **Death** in **Details** and inspect the
sources tagged to that event [S325 @2026-12-12], [S353 @2026-12-12]. Open the underlying
records and compare the person and death date with the profile. If the list is empty or a tag
leads to a different death, check the other attached sources. Keep the displayed date provisional
until the evidence supports it for that person [S352 @2026-12-12].

Open the deceased daughter’s profile from her documented parents. If it has few sources
and no recorded marriage, run a separate **Find by Name** search with her given name and
the suspected married surname [S350 @2026-12-12], [S108 @2026-12-12]. Open the **Sources**
of plausible matches and check the evidence for each candidate’s parents and spouse
[S342 @2026-12-12]. Keep the candidate PIDs separate while either link is unresolved.

If an attached school record names a parent or guardian, use that detail with the pupil’s
age and locality to test which candidate the record describes [S351]. Verify the spouse
with independent marriage evidence before carrying the school record into the married woman’s
timeline. In Elder’s case, the school records supported one woman’s childhood identity,
and a marriage notice named a different bride for the spouse shown on the profile [S350].

When a Family Tree profile joins a birth in one country to later events in another, open the
destination records under **Sources** [S342 @2026-12-12]. Check whether they link the person to the
claimed birthplace or otherwise connect the two sets of events. If the attachments support only
the later events, keep the move and the cross-place identification open [S341 @2026-12-12].

For a birth entered as “before” a specific day, check its attached sources for a christening
index dated that day. If the index has no image, take its parish and date to the original register
search in workflow 8 [S338]. If the register supplies only the christening date for that person,
use it as an upper bound and leave the exact birth date open [S340].

When a parentage claim appears as a custom fact, open its pencil icon in **Details > Other
Information** and read the reason and any tagged sources [S325 @2026-12-12], [S326 @2026-12-12].
According to the presenter’s advice in the supplied excerpt, look in the reason for book citations
and candidate PIDs [S324† @2026-12-12]. Use them to locate records that can test the claimed parentage.

When the current **Sources** tab lacks support for a proposed parent, open **Details > Latest
Changes > Show All** to inspect earlier source entries [S311 @2026-12-12]. According to the
presenter’s advice in the supplied excerpt, look for a removed source that could address the proposed
parentage [S324† @2026-12-12]. Record any title, citation or URL the change entry still shows, and
check the underlying record before making a profile change.

Before extending a branch through a couple or parent–child link, use its pencil icon in
**Details > Family Members** to inspect **Relationship Sources** [S298 @2026-12-12]. Check
**Brief Life History** and any research report in **Memories** for citations that support that
specific link [S299 @2026-12-12], [S296 @2026-12-12], [S297 @2026-12-12].
If the link remains unverified, record the two PIDs and the proposed relationship in the research
worklist and stop the extension there.

Read the contributor-written **Brief Life History** on **Details**. The **About** tab can display
an automatic summary drawn from the profile fields [S329 @2026-12-12]. According to the presenter’s
advice in the supplied excerpt, expand a collapsed account to check for book references
[S324† @2026-12-12]. Follow each lead to the cited passage before using it.

Open a **Possible Duplicate** suggestion under **Details > Research Help** as a lead to a second
profile [S261 @2026-12-12]. According to the presenter’s advice in the supplied
excerpt, inspect the suggested namesake’s attached records [S324† @2026-12-12]. Keep both PIDs in
the worklist when the records leave identity unresolved.

When the filtered 1900 U.S. census dataset leads to a Family Tree profile, compare its earliest
changes and attached sources to see whether the project created the profile from the census or
linked an existing profile [S281], [S261]. Count the census entry and any details copied from it
once. Before proposing an edit or merge, compare the census household with other records and
search the Tree for duplicate PIDs [S279], [S280], [S261].

When a deceased person’s profile shows a **Quality Score**, open **Research Help > Show Quality
Details** and expand the relevant category [S196 @2026-12-11], [S197 @2026-12-11]. Add specific
flags to the research worklist, such as a birth with no source tagged or a name that differs from
an attached source [S198 @2026-12-11]. Use the flags to choose which records to inspect even when
the overall score is high.

According to the podcast excerpt, the presenter suggests the mobile task list for record hints
[S320† @2026-12-12]. To open **Ancestors with Tasks** in the Family Tree app, tap **Tasks** at the
bottom on iOS, or open the top-left menu and choose **Ancestors with Tasks** on Android
[S321 @2026-12-12]. Add plausible hints to the worklist for verification. Continue collection
searches for relatives omitted from the list.

**Privacy gate:** <!-- privacy-gate: publish --> Following exposes the user's FamilySearch account to other followers who open the selected profile’s follower list [S111 @2026-11-18]. Answer the privacy gate in `SKILL.md` before subscribing.

Click **Follow** in the identified deceased person’s page banner when you need alerts about later
changes. Verify the profile on the **Following** list and review changes before updating the working
conclusion [S107 @2026-11-18], [S109 @2026-11-18], [S110 @2026-11-18].

### Search Computer-Generated Trees for record leads

When you know where a deceased ancestor lived, open the [Computer-Generated Trees submission
list](https://www.familysearch.org/en/search/cgt) in **Genealogies** and select a tree whose stated
area covers that residence [S358 @2026-12-12]. Search within that tree, open the candidate entry,
and follow its links to the historical documents [S359 @2026-12-12], [S357 @2026-12-12].

### Inspect historical descendant branches

In **Family Tree > Tree**, click the deceased ancestor’s name and choose **Tree** on the card
to center the pedigree on that ancestor. Select **Portrait** from the view menu and use the
branch arrows to expand the child lines downward [S239 @2026-12-11], [S240 @2026-12-11],
[S241 @2026-12-11]. Verify the displayed links against records before relying on the descent.

Click the two-person icon at the upper left of a **Portrait** tile to see the alternate spouses
or parents it lists. When it lists spouses, select each in turn and check the child branches under
that couple. The first displayed couple can leave another union’s children out of view
[S239 @2026-12-11], [S240 @2026-12-11], [S241 @2026-12-11].

### Add a documented person or extend a branch

**Privacy gate:** <!-- privacy-gate: upload, publish --> Creating people or linking branches sends identifying details and kinship to FamilySearch. Living people in the bridge require permission, and shared Tree profiles and links can be visible to other users. Answer the privacy gate in `SKILL.md` for the particular data, people and audience before saving.

Add a confirmed deceased person to the shared Tree only after searching for an existing profile.
From an established parent, child or spouse, use **Details > Family Members** and the applicable
**Add Child**, **Add Parent** or **Add Spouse** control. Compare the suggested profiles against the
records and select an established match. If the identity and relationship are supported and no match
remains, create the profile through that relationship [S107 @2026-11-18], [S112 @2026-11-18],
[S113 @2026-11-18], [S114 @2026-11-18].

Create an unconnected deceased profile through **Family Tree > Tree > Recents > Add Unconnected
Person** if no supported immediate relative has a profile. Review the duplicate search before
creating the entry. Save the new PID and evidence in the working packet so you can find the profile
again and revisit the unresolved connection [S107 @2026-11-18], [S115 @2026-11-18].

Connect the user’s branch in **Family Tree > Tree** only when the research requires it. Enter the
minimum approved living-person details in the user’s private tree until the line reaches a documented
deceased relative. Link to the corresponding shared profile when the records confirm it. Extend
other supported branches for additional relationship paths and leave an unresolved link open
[S107 @2026-11-18].

### Verify a shared spouse association through FamGEN

**Privacy gate:** <!-- privacy-gate: link --> Verify the official FamGEN app and FamilySearch consent, exact public deceased-only profile and response scopes, marriage assertion, both PIDs, reason and all exposed citations or family details. Exclude living-person information and obtain any required permission for separately identifying account data. Require the user’s explicit authorization for the exact shared-tree relationship and audience before any submission. Keep the link local if any condition is unresolved. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

FamGEN’s documentation describes linking people in FamilySearch. [S380 @2026-12-20]

When two approved public profiles of deceased spouses are independently identified and the underlying marriage is documented, reconcile both PIDs locally. Verify the app’s current authenticated controls and the exact access and write scopes before preparing the link. If either scope is unresolved, use the local worklist. Check the existing authorized relationship and both spouse PIDs before preparing a write. If the correct relationship already exists, record it and skip submission. After clearing the checkpoint and obtaining approval for the exact shared-tree edit, use the verified spouse-link operation with the two approved PIDs and evidence-based reason. Check the returned status and independently reopen the authorized shared-tree profile for the spouse PID. Verify that any existing children’s parent links remain correct within the approved access scope. On an error or unclear result, check the existing association before retrying. Leave the change pending if the saved link cannot be verified. [S380]

### Share living profiles with a family group

**Privacy gate:** <!-- privacy-gate: publish, contact --> Copying profiles exposes the approved living relatives’ details to FamilySearch and every member of the selected group [S117 @2026-11-18]. Invitations disclose the group link to their recipients. Answer the privacy gate in `SKILL.md` for the profile data, group membership and each invitation before sharing.

Create a **Family Group Tree** from **Family Groups > Create Group** and enable its tree option.
Copy only consented living profiles to that group. The group copies have different PIDs and do not
sync edits back to the private copies [S107 @2026-11-18],
[S116 @2026-11-18], [S117 @2026-11-18].

Invite only the approved relatives through a route already permitted under
[Living people](../SKILL.md#living-people). Confirm which group and tree the invitation opens and
record the group's approved membership before relying on that audience [S117 @2026-11-18].

### Ask about a contribution

Trace an unsupported historical assertion to the specific entry under **Sources**, **Collaborate**,
**Memories**, or **Details > Latest Changes > Show All**. Record the assertion and edit date as
provenance. Apply [Living people](../SKILL.md#living-people) to any contributor who may be living
and use only a contact route the user already has [S107 @2026-11-18], [S119 @2026-11-18].

**Privacy gate:** <!-- privacy-gate: contact --> A private first message discloses the sender’s identity and the question to the known contributor through FamilySearch Chat. Follow the consent, disclosure and logging rules under Living people. Keep other living people’s data out of the message and stage any DNA question before outreach.

Draft a private FamilySearch Chat message asking for the source behind that particular contribution
if the user already has that chat route. Send it only with the user's explicit authorization and
log the reply as an attributed lead [S107 @2026-11-18], [S118 @2026-11-18].

### Check a displayed relationship path

On the deceased person’s profile, use **View Relationship** if shown in the name banner. Record
**Relationship Unknown** as no path returned within the viewer’s scope. If the control is absent,
record that it was unavailable. For a displayed path, verify each parent–child link from records
before relying on it [S107 @2026-11-18], [S120 @2026-11-18], [S121 @2026-11-18].

**Privacy gate:** <!-- privacy-gate: publish --> Enabling relationship viewing exposes the user’s relationship path and common ancestors to participating FamilySearch users [S121 @2026-11-18]. Inspect the disclosures in the setting and answer the privacy gate in `SKILL.md` for any living person whose details become visible.

Enable **Relationship Viewing** in FamilySearch settings only when the user authorizes that audience.
For a contributor whose FamilySearch connection the user already has, open the displayed relationship
to inspect the path if both users opted in and the viewer returns one. Verify each link before using it
as evidence [S107 @2026-11-18], [S121 @2026-11-18], [S122 @2026-11-18].

If a suggestion in existing **Relatives at RootsTech** results changes or disappears, compare any
earlier path with the current Tree. Check the affected branch for a merge or a changed parent–child
link [S194 @2026-12-11], [S195 @2026-12-11]. Base any revised kinship conclusion on records for
the affected links.

### Read the Heritage country percentages

For a quick overview of places to investigate, sign in and open **Activities > Where Am I From?**
and select **Heritage** [S213 @2026-12-11], [S214 @2026-12-11]. Read the percentages as a breakdown
of recorded birth countries for the Family Tree ancestors included in the display [S215 @2026-12-11].
According to the webinar excerpt, the presenter cautions against interpreting the display as a DNA
ethnicity estimate [S212† @2026-12-11].

## Common working table

Use one row per query or inspected range. Preserve the distinction between a failed query, an
inaccessible record and an inspected negative result. Use the workflow's additional fields when
recording source attachments, image crosswalks or identity repairs.

| Date | Question | Surface | Locality/series | Catalog URL | Film/item | DGS | Query/filters | Image range inspected | Result/limitation | Next action |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| YYYY-MM-DD | Target event/person | Records, Full Text, Images, Catalog or Tree | Historical place and years | Exact link | Physical film and item | Digital group | Literal query and active filters | Exact range or none | Finding, access block or coverage limit | Browse, compare, obtain access or retry |

## Hand off interpretation

Use your project's research-documentation and source-citation workflows for the complete
plan/log/report loop and citation forms. For transcription uncertainties, read
`genealogy-research-recipes` → `ai-for-documentary-records.md`; for contested identity,
relationship or absence conclusions, read
`evidence-proof-judgment.md`. Carry the images, locators, inspected coverage and candidate comparison
packet into that handoff.

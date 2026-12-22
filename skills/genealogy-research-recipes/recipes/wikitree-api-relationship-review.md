---
id: "wikitree-api-relationship-review"
title: "Check the scope of a WikiTree API relationship result"
summary: "Audit WikiTree API ancestor pages and compare the reported links in a connection path within the approved access."
kind: "platform"
scope: {"platforms":["wikitree"],"tasks":["WikiTree API ancestor results","WikiTree API connection paths"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id":"WIKITREE-API-RELATIONSHIP-REVIEW-01","text":"Use only approved public profiles of people known to be deceased. Keep credentials and unrelated profile data local."}]
handoff: ["wikitree-dna-relationship-review"]
checked: "2026-12-20"
checked_basis: "Read 2026-12-20"
capabilities: {"browse":["WikiTree API documentation and authorised historical profile results"],"local_script":[],"extensions":[],"data_transfer":["third-party-tool"],"contact":[]}
router: {"section":"Genealogy websites and tree software","group":"WikiTree and Geni","order":541}
---

# Check the scope of a WikiTree API relationship result

Use this for a historical tree question based on a WikiTree API response. Check whether an ancestor request reached the relevant profiles or how a path links two approved endpoints. Use the [Relationship Finder workflow](wikitree-dna-relationship-review.md#check-the-competing-relationship-paths) to work in WikiTree’s website.

Use an application the researcher has authorised, with its own `appId` and the access mode cleared for the specific request and response. Keep the work to personal, non-commercial genealogy unless WikiTree has expressly authorised another use. The researcher works through one question at a time and stops on a service limit or access denial. When reviewing an authorized response already in hand, keep any data outside the approved historical scope local and apply the [Living people rule](../SKILL.md#living-people). [S1 @2026-12-20] [S2 @2026-12-20]

## Verify request and response scope

WikiTree distinguishes public access from the additional profile data available through an authenticated viewer’s Trusted List access. Its documentation also describes privacy-limited returns for private profiles [S1 @2026-12-20]. An ancestor page can return related profile IDs and fields [S3 @2026-12-20] [S4 @2026-12-20]. A connection path can include hidden intermediate profiles [S7 @2026-12-20].

Before submitting an ancestor page or connection path, establish what the application and any separate host, proxy or logging service could receive under the exact access mode and request settings. Cover the submitted data and every possible return, including related profile keys, fields, relationships and intermediate or related profiles that are living, private or of unknown status. Submit only when you can verify that the request and all possible returns contain profile information solely about approved public profiles of people known to be deceased. This limit includes related keys and incidental profiles. Verify the full response scope even when you use public starting profiles, a narrow field list or signed-out access. Keep the query local if any living, private or unknown-status profile could be disclosed, or if you cannot verify the response scope, recipients or permissions.

## Check the coverage of an ancestor request

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A getPeople request sends the approved starting profile IDs, relationship settings, field choices, page settings and app identifier to WikiTree. [S8 @2026-12-20] [S1 @2026-12-20] Verify what the application and every host can receive on the first ancestor request and on each later page under the [request and response scope checks](#verify-request-and-response-scope), including related profiles and keys. Clear the [privacy gate](../SKILL.md#privacy-gate) before each submission. Use only approved public profiles of people known to be deceased. Keep credentials and unrelated profile data local.

Have the researcher start a `getPeople` request with the cleared keys and `start=0`. For the first page or a saved response, record the exact settings or omissions for the ordered keys, `ancestors`, `descendants`, `nuclear`, `siblings`, `minGeneration`, `fields`, `bioFormat`, `limit` and any other filters. Record the authorised application and viewer or access mode. Keep the record local and ask only for the fields needed for the question. [S8 @2026-12-20]

In the local request settings, set `action=getPeople`. In `keys`, specify the WikiTree ID or numeric person `Id` for each approved public starting profile of a person known to be deceased. Separate multiple keys with commas. Keep these as local draft settings until the complete request and every possible return are cleared. [S10 @2026-12-21]

For a parent-link comparison, the getPeople documentation describes `Father` and `Mother` as numeric references. Locally plan `fields=Id,Name,Father,Mother` when those are the necessary fields. Verify the entire request and every possible return under the preceding scope checks before submission. In a cleared ancestor response, match each available parent reference to a returned profile’s numeric `Id`. If the referenced profile is absent from the pages you inspected, leave the link unresolved. [S10 @2026-12-21]

`start` and `limit` page related profiles requested through `nuclear`, `ancestors` or `descendants`. The starting profiles are outside that pagination. Record each offset and count successfully mapped starting keys separately from related-profile coverage. [S3 @2026-12-20]

In approved responses, compare the numeric profile keys in `people` with each row’s `Id` when present. Count repeated rows across pages or starting keys as one profile only when they share the same verified positive person ID. Leave missing, nonpositive or conflicting IDs unmerged. Retain every page offset, starting-key mapping and reported relationship. Check continuous coverage and consistency across calls separately from the profile count. [S4]

Before interpreting a miss, identify the target relationship and generation relative to each starting profile. Compare it with the effective request range, including the relevant expansion depth and any `minGeneration`. An ancestor-only request with `ancestors=2` covers at most parents and grandparents, so it leaves a great-grandparent unresolved. Record the branch as unresolved if its generation is outside the actual range or the range cannot be verified. [S8 @2026-12-20]

In the local `getPeople` draft, set `ancestors` to the required depth, up to 25 generations. A 26th-generation ancestor is outside a single request’s range from that starting profile even if every page was checked. `descendants` follows child lines, while `nuclear` includes parents, children, siblings and spouses. Both have a documented maximum of 10 generations. All three default to `0`. Check the selected expansion and depth before interpreting a missing relative. Keep the draft local unless every possible return on every page is confined to approved public profiles of people known to be deceased. [S10 @2026-12-21]

Before advancing `start`, inspect the top-level `status`, then check the mapping for every submitted key. The guide calls the per-key map `resultsByKey` in the table and `resultByKey` in its example. Match each submitted key against the map actually returned. Keep a request-wide error unresolved at the request level and a failed or missing mapping unresolved at the key level. Stop if the effect of a returned status on paging is unclear. [S4 @2026-12-20]

When an approved application identifies a further page to check, have the researcher request the next `getPeople` page only after confirming the previous request and access settings. Keep the ordered keys, all expansion settings, fields, filters and page limit fixed and advance only `start` [S3 @2026-12-20] [S8 @2026-12-20]. If any of those settings or the application or viewer scope changes, or the previous settings cannot be verified, leave the earlier coverage unresolved and start a new cleared check at `start=0`. WikiTree’s five-generation example shows other related profiles on a later page. Use an explicit small limit because the guide’s default-limit descriptions differ. Leave an apparent missing branch unresolved while the remaining page coverage is uncertain. [S3 @2026-12-20] [S5 @2026-12-20]

Check that the inspected pages cover a continuous range of related-profile positions from `start=0` through the end of the range needed for the question. Use the actual offset and coverage of each page. Count only the paginated relatives, leaving the starting profiles out of the page count. For example, with `limit=20`, saved pages at `start=0` and `start=40` leave the interval starting at `start=20` unchecked. Record any missing or unverifiable interval, including an unverified endpoint when all related profiles are needed, and leave the branch unresolved. [S3 @2026-12-20]

Record the retrieval time and exact request for each inspected page. The API guide describes offsets, without establishing a shared snapshot across calls [S3 @2026-12-20]. A relative can move into an earlier offset after a tree edit. Before treating combined pages as complete, verify that they describe the same ordered set of paginated relatives. If the set changes or its consistency cannot be established, leave coverage unresolved. A fresh cleared check may start at `start=0`; verify the consistency of those pages before concluding coverage.

## Read the reported links in a connection path

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A getConnections request sends the two approved endpoint IDs, path settings, field choices and app identifier to WikiTree. If you use `ignoreIds`, the request also sends those numeric user IDs [S9 @2026-12-20]. Verify what the application and every host can receive from the full connection path under the [request and response scope checks](#verify-request-and-response-scope), including intermediate profiles and relationship data. Clear the [privacy gate](../SKILL.md#privacy-gate) for the full request, including any ignored IDs, and possible returns before submitting. Use only approved public profiles of people known to be deceased.

If either endpoint’s permission is missing or unclear, leave the connection unresolved and keep the query local. WikiTree documents that it returns no path when the viewer lacks permission for either endpoint. Once both endpoints and the possible response are cleared under the gate, have the researcher request the full `getConnections` path. If no path is returned, record the result for this viewer and request and leave the relationship unresolved. [S6 @2026-12-20]

In the local `getConnections` draft, put the two approved endpoint IDs in one comma-separated `keys` value. Use two WikiTree IDs or two numeric user IDs. Leave `nopath` unset for the full path. Use `relation=0` or omit `relation` for the default shortest path, which can include spouses. Use `relation=1` to exclude spouse links or `relation=2` for the shortest path through a common ancestor. Keep the draft local unless both endpoint permissions and every possible returned profile, related key and incidental field are verified under the existing request and response scope checks. Every returned profile must be an approved public profile of a person known to be deceased. Record the selected mode and check the reported links in an approved response. If mode `2` returns no qualifying path, record the result for that request and viewer and leave shared ancestry unresolved. [S11 @2026-12-20]

For a new or authorized saved response, match the first and last entries in `path` to the first and second endpoint of the exact approved request, respectively. Use `Id` for a numeric user ID or `Name` for a WikiTree ID. If the identifier formats differ, use an already verified local mapping. If the request is missing, either endpoint cannot be verified, the order differs or any endpoint identifier conflicts, preserve the response, leave the connection unresolved and stop before reading any `pathType`. [S6 @2026-12-20] [S7 @2026-12-20] After both endpoints match, check the top-level `pathType` for mode `11`, which can fall back to mode `0`. [S11 @2026-12-20] Start with the first entry in `path`. For each later entry, read its own `pathType`, when shown, as its relationship to the immediately preceding entry. Leave an unlabeled link unresolved. If the returned path contains a negative ID for an intermediate profile, keep that position marked as hidden. Treat the sequence as a tree lead and verify each proposed link against sources available to the researcher. [S7 @2026-12-20]

After both endpoints match, use each approved visible entry’s `Name` as its WikiTree profile locator. In biographies already available to you, look for a citation that addresses each adjacent link. Check the cited record for both identities and the stated relationship. Keep negative-ID positions marked as hidden and leave a link’s citation check unresolved when you cannot inspect a relevant record. [S7]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify the exact lookup parameter and approved visible profile identifier, app identifier, requested `Bio` field, all request settings and viewer access. Clear all identifying data in the request and verify every possible response, including any redirect, the biography and any people or identifiers it could disclose. Check what WikiTree, the authorized application and each host, proxy or logging service could receive. Use only approved public profiles of people known to be deceased, regardless of living-person consent. Keep hidden or negative IDs, credentials and unrelated data local. Keep the draft local if any destination, access, possible return or permission cannot be verified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

If a biography is needed, set `fields=Bio` explicitly in the local `getProfile` draft. The default person-profile response omits the biography. After clearing the existing request and response scope checks, have the researcher submit the cleared `getProfile` request through the authorized application. [S12 @2026-12-21]

## Sources

[Source bibliography and credits](../sources/wikitree-api-relationship-review.md).

# Coverage roadmap

This list records record areas that the catalog does not cover yet, so that new recipes can be
chosen from a measured list rather than ad hoc. It came out of
[issue 101](https://github.com/Kinprove/genealogy-research-recipes/issues/101). Rows are in the
demand order proposed there. A row is a plan, not a promise of a release.

Each row names the one mistake a future recipe for that area must prevent. A recipe that ships for
the area should state that mistake as a guardrail.

## How the list was measured

Measured on 2026-11-08 against the 136 recipes on `main`. For each area, the recipe bodies were
searched for its record names and place names (for example "SS-5", "Numident", "SSDI", "Dawes",
"Guion Miller", "WO 363", "CWGC", "Loyalist", "Mennonite", "Huguenot", "orphan train", "Lithuania",
"Latvia", "Estonia"), and every hit was read. A keyword hit is not coverage: an area counts as
covered only where a recipe gives a search route for it.

## Gaps

| # | Area | What the catalog has now | Mistake a recipe must prevent |
| --- | --- | --- | --- |
| 2 | UK and Commonwealth First and Second World War service records | War-dead burials through CWGC in [burial evidence](../skills/genealogy-research-recipes/recipes/burial-evidence-packet.md); Canadian personnel files in [Canadian record routing](../skills/genealogy-research-recipes/recipes/canadian-provincial-record-routing.md); no route for British service files | Reading a missing or burnt First World War service file as proof that the man did not serve |
| 3 | Lithuanian records beyond the Jewish registers | Lithuanian Jewish records through Litvak SIG and JewishGen, including its translated-record coverage check, in [JewishGen search](../skills/genealogy-research-recipes/recipes/jewishgen-search-family-reconstruction.md); no route for other Lithuanian records | Searching by today's country instead of the period state and the family's confession, and reading one portal's miss as a lost record |
| 5 | Caribbean civil registration under British and Dutch rule | Cuba and Puerto Rico in [Hispanic Catholic registers](../skills/genealogy-research-recipes/recipes/hispanic-catholic-register-recovery.md); the 1813–1834 [British colonial slave registers](../skills/genealogy-research-recipes/recipes/british-colonial-slave-registers.md); an overseas civil-registration reference in [French departmental routing](../skills/genealogy-research-recipes/recipes/french-departmental-record-routing.md) | Routing an event by today's country instead of the authority that ruled the place on the event date |
| 6 | Ottoman records | No route for Ottoman lands | Inferring Sephardic origin from a surname or naming pattern alone |
| 7 | Huguenot records outside the covered Irish routes, and Mennonite records outside the Netherlands and Russia | Dutch Mennonite registers in [Dutch civil and church records](../skills/genealogy-research-recipes/recipes/dutch-civil-church-record-recovery.md); Mennonite colonies in Russia in [Russian Empire emigrant origins](../skills/genealogy-research-recipes/recipes/russian-empire-emigrant-origin-recovery.md). | Reading a parish-register miss as covering a separate church's own membership and baptism series |
| 8 | Occupational records outside the Soviet Union: railroad, guild and company personnel files | Soviet workplace personnel files in [Soviet personal files](../skills/genealogy-research-recipes/recipes/soviet-personal-file-recovery.md); apprenticeship records in [English records beyond the parish register](../skills/genealogy-research-recipes/recipes/english-nonregister-record-recovery.md); directory listings in [city directories](../skills/genealogy-research-recipes/recipes/city-directory-observation-workflow.md); no route for other personnel files | Calling a personnel file lost before finding the employer's successor or archive |

## Covered now

These areas were in issue 101's list and now have a search route in a recipe:

- Sephardic records in Amsterdam and Hamburg:
  [Amsterdam archival records](../skills/genealogy-research-recipes/recipes/amsterdam-archival-record-recovery.md) and
  [Hamburg Portuguese-Jewish minutes](../skills/genealogy-research-recipes/recipes/hamburg-portuguese-jewish-minutes-recovery.md).
- Italian civil and parish records, including Antenati:
  [Italian Stato civile and parish records](../skills/genealogy-research-recipes/recipes/italian-stato-civile-parish-record-recovery.md).
- Slovakia, Croatia and the rest of the pre-1920 Kingdom of Hungary:
  [historic Hungary routing](../skills/genealogy-research-recipes/recipes/historic-hungary-record-routing.md).
- Austria and the Czech lands:
  [Austrian confessional register routing](../skills/genealogy-research-recipes/recipes/austrian-confessional-register-routing.md).
- Australian and New Zealand births, marriages, deaths and arrivals:
  [Australia and New Zealand routing](../skills/genealogy-research-recipes/recipes/australia-nz-record-routing.md).
- Brazilian parish and civil registers:
  [Brazilian registers](../skills/genealogy-research-recipes/recipes/brazilian-parish-civil-registry-recovery.md).
- Loyalist claims and confiscated property:
  [U.S. military service routing](../skills/genealogy-research-recipes/recipes/us-military-service-type-record-routing.md), §5.
- Latter-day Saint membership records (Record of Members):
  [manuscript collection recovery](../skills/genealogy-research-recipes/recipes/manuscript-collection-recovery.md).
- Welsh nonconformist chapel registers:
  [English records beyond the parish register](../skills/genealogy-research-recipes/recipes/english-nonregister-record-recovery.md), §5 and §6.
- U.S. Native American rolls: Dawes, Guion Miller, Baker and agency census rolls:
  [U.S. tribal enrollment records](../skills/genealogy-research-recipes/recipes/us-tribal-enrollment-record-recovery.md).

- Orphan-train and child-placement records:
  [Child placement and orphan trains](../skills/genealogy-research-recipes/recipes/child-placement-and-orphan-train-records.md).

- A general recipe for arrivals in Canada:
  [Arrivals in Canada by sea or land](../skills/genealogy-research-recipes/recipes/canadian-arrival-record-routing.md).

- U.S. Social Security records: SS-5 applications, Numident, SSDI:
  [U.S. Social Security applications and Numident](../skills/genealogy-research-recipes/recipes/us-social-security-application-recovery.md).

- [Irish Huguenot registers for Dublin and Portarlington](../skills/genealogy-research-recipes/recipes/irish-huguenot-register-recovery.md), with separate congregation and publication routes.

- Latvian parish registers, revision lists, census sheets and Riga house books:
  [Trace a Latvian family through Raduraksti](../skills/genealogy-research-recipes/recipes/latvia-raduraksti-family-records.md).

## Updating this list

When a recipe for a row ships, move the row to "Covered now" in the same pull request and link the
recipe. When you find a new gap, add a row with what the catalog has now, measured as above, and the
one mistake its recipe must prevent.

---
id: "descendancy-gap-worklist"
title: "Build a ranked descendancy gap worklist"
summary: "Turn \"research the descendants\" into a ranked list of gaps tied to the records each lifespan crosses."
kind: "judgment"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "DESCENDANCY-GAP-WORKLIST-01", "text": "An empty field leaves the event unresolved in this tree. It does not mean the event never happened."}]
handoff: ["gedcom-research-export"]
checked: "2026-11-06"
checked_basis: "opened 2026-11-06"
capabilities: {"browse": ["Puzzilla", "FamilySearch", "Ancestry", "U.S. vital-record indexes"], "local_script": [], "extensions": [], "data_transfer": ["export", "link", "publish", "third-party-tool"], "contact": ["contact"]}
router: {"section": "Research method", "group": "Trees, relationships and research planning", "order": 130}
---

# Build a ranked descendancy gap worklist

Use this recipe when you are researching downward from an ancestor who is already verified, and you have a collaborative tree or descendancy view to work from. "Research the descendants" is too open to act on. Turn it into a ranked list of specific gaps. Tie each gap to the records the person's lifespan crosses, and sweep one generation at a time. An empty field leaves the event unresolved in this tree. It does not mean the event never happened. For the household-by-census grid, use [research documentation § Compare one family across named censuses](research-documentation.md). For finding a missing household, use [U.S. census practical workflows](us-census-practical-workflows.md). For identity and conflation rulings, use [evidence/proof judgment](evidence-proof-judgment.md).

## Contents

- Do not read a blank as a finding
- Flag the three gap patterns
- Rank by source count before working
- Tie each gap to the records its span crosses
- Sweep one generation at a time
- Close, open or correct each family

## Do not read a blank as a finding

Turn an empty spouse, death or children field into an open research question. An adult with no recorded marriage may have a spouse or children missing from this tree. Add the marriage or household search to the worklist [S1]. Describe a person as never married or childless only when a source supports it or the search satisfies the negative-evidence gate in the closing section. Cite the evidence for that conclusion.

Keep a recent branch open when it stops at the edge of a public tree. A tree can withhold living profiles from public view, as FamilySearch's public user trees do [S18 @2026-11-22] [S19 @2026-11-22]. Record where the visible line stops and use only the user's supplied materials for anyone who may be living, under the [Living people rule](../SKILL.md#living-people).

## Flag the three gap patterns

For a paper review, have the user print a descendant chart on their own printer and mark each gap beside the person or couple it belongs to [S17]. Turn each mark into a worklist row with a specific record target.

**Privacy gate:** <!-- privacy-gate: link --> Connecting the accounts gives Puzzilla access to the account holder's profile and the names, vital details and parent or child IDs that FamilySearch makes available for the chart [S41 @2026-12-11] [S42 @2026-12-11]. Check whose details the authorization covers, including anyone who may be living, and answer the [privacy gate](../SKILL.md#privacy-gate) before granting access.

If the chart needs a new connection, have the user connect FamilySearch to Puzzilla through the FamilySearch sign-in page after clearing the gate [S42 @2026-12-11]. Use the supplied tree materials if the gate is still open.

According to the Dzen author, the chart highlights are a starting point for research [S40† @2026-12-11]. Turn on **Targets** in the Puzzilla descendant chart to shortlist eligible deceased people with no recorded children [S41 @2026-12-11]. Read chart lines as parent–child links [S41 @2026-12-11]. Select **View In FamilyTree** [S42 @2026-12-11] and check **Details > Family Members > Spouses and Children** for existing links even if the chart shows no spouse [S43 @2026-12-11]. Add unresolved gaps to the worklist and continue the sweep through unmarked profiles.

If the dropdown in the WikiTree CC7 View already open within an approved public deceased-only scope for the branch offers **Missing Family**, select it only if the resulting view remains within that verified scope. For each visible gap on a deceased descendant's row, record the unresolved relationship and one specific record to check. Continue the sweep through unflagged profiles, or work from the local list if the option is unavailable. Use only materials the user supplied for anyone who may be living. [S81 @2026-12-21]

Go through the whole descendancy view and flag every person who fits one of these patterns [S1], [S2]:

1. **Birth but no death.** The person has a birth date but no death date or age at death. They might have died as an infant, or lived to old age and married more than once. A missing death date also leaves the marriage question open [S1], [S2].
2. **Adult with no spouse.** The person lived long enough to marry, but no spouse is recorded [S1].
3. **Couple with no children or too few.** The couple's lifespans allowed time for children, but none are recorded, or very few are. The presenter says that in the 1800s having children was much more common than having none, and that smaller families of one or two children become more plausible in the late 1800s and early 1900s [S1], [S2]. Apply this rule: if the couple's childbearing years fell in the 1800s, flag zero children and also flag one or two children. If they fell in the late 1800s or early 1900s, flag zero children and rank one or two children lower. These are the presenter's search flags, not a demographic norm or evidence that children must be missing. Check the couple's place, years and record coverage before ranking the gap; do not apply an unsourced regional fertility timetable. Check whether the line was compiled surname-only: someone took the direct ancestor in each generation and never added the other children, second wives or other relationships [S2]. A widow who was young enough to still have children at home may well have remarried, so put that on the list too [S2].

Names repeat often within one family, so keep same-named people apart while you flag [S1].

For each historical branch, compile the known children's birth, death and marriage evidence. Tally the known children and how many have a documented marriage [S33]. Add a death or burial search for each child missing from the marriage tally whose death and survival into adulthood are both unresolved [S34]. Keep the outcome open if the search is inconclusive. The child may have lived into adulthood without marrying, or a marriage may be missing from the records searched [S34, S35].

## Rank by source count before working

Check each flagged person's source count before you start research. Do the people with few or no sources first [S1], [S2]. FamilySearch Family Tree shows the number of attached sources on the person's page (Sources tab and Details page). The descendancy view shows icons for record hints, research suggestions and data problems, and a research suggestion can flag "no sources attached". It does not show the count itself, so open the person page to read it. Lower the rank of well-sourced people unless the gap itself is unsourced. The goal is to add what is missing, not to confirm work someone has already done [S2]. Use relatives who already have sources to decide where to search first [S1].

For each person on the list, record: person ID, gap type, source count, lifespan or birth-to-last-known span, the records that span crosses, and the first targets to check.

If tracing a historical collateral branch stalls after a documented move overseas, move a sibling branch with usable records up the worklist, following the search order reported in the Ancestry programme [S71†]. Keep the emigrant branch Open. Log the first unresolved relationship and the next record to check in the destination [S74]. Return to that branch before marking the sweep complete.

When a historical death notice gives a grandchild count, group the known grandchildren by their parents and match them against the heirs named in the probate file. Count each grandchild once. Check whom the notice counts and what role each person has in the probate record before comparing totals [S8, S25]. A probate list may name a surviving child while leaving that child's own children unnamed [S8, S24]. If the notice's total still exceeds the number accounted for, rank branches with incomplete child lists higher and search their birth, baptism or household records. Keep the discrepancy open until you can explain it [S24].

## Tie each gap to the records its span crosses

From each lifespan, list every census taken while the person was alive. Then mark each one as name-level, head-only, or largely lost. The name-level censuses that survive are the first targets [S1]. In the U.S., the censuses from 1790 to 1840 name only heads of household, so anyone else appears only as an unnamed tally in the household where they were counted [S4]. The 1890 population schedule was mostly destroyed after the January 1921 Commerce Department fire. Check the surviving fragments, but expect a gap between 1880 and 1900.

Build a census timeline from the person’s dates and jurisdiction:

- **U.S. lifespan, 1819–1893.** For 1820–1840, search the named head of household and test the other members’ age groups [S4]. By 1840 the person might themselves head a household. For 1850 and 1860, free population schedules name individuals, while slave schedules generally identify enslaved people only by characteristics such as age and sex [S12]. Include 1870 and 1880, and check whether an 1890 population fragment survives for the locality [S1, S12].
- **Birth in 1855.** After locating the family, list the census years the child could have lived through. Start in 1860 in the United States or 1861 in England and Wales [S1]. For each subsequent enumeration, check that the person was still alive and living there. In England and Wales, continue through 1921 if the dates fit. The 1931 returns were destroyed and there was no 1941 census [S5]. For someone alive on 29 September 1939, check the separate 1939 Register [S6].

When a birth or death falls in the census year, compare its full date with the reference date for the relevant schedule. For the 1921 census of England and Wales, use 19 June 1921 [S26]. For the regular 1931 Canadian schedules, use 1 June 1931 [S27]. The instructions for Form 1–N.W.T., which covered the Northwest Territories and other specified northern areas, including parts of Yukon, allowed enumeration between 1 October 1930 and 1 June 1931 [S28]. For those areas, check the form and compare the lifespan with the date of the visit if recorded. If the visit date is unavailable and the lifespan overlaps the permitted period, keep the search open. Keep the search open if the life event’s date is too imprecise to establish eligibility.

Work out the list from each person's own dates and jurisdiction. Do not reuse these lists as fixed defaults. The presenter calls people in this period comparatively accessible because these censuses exist, and treats that as a factor in choosing whom to research first [S1]. Rank them accordingly.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Identify the census provider and collection by name. Verify access and the exact return scope for the selected schedule and locality, including which index fields, images and household details can appear. Before submitting the query, clear the name, age range, census year, locality and every other identifying field sent to that provider. Also obtain any required permission from living people whose details would be disclosed. Keep the search local if the destination, return scope, access or permissions remain unverified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

For a GEDminer Census Toolbox suggestion already at hand, log the census year, name, age range and place shown. Check the person’s lifespan and documented location against the schedule’s reference date and jurisdiction. Verify which schedules or fragments survive for the locality and whom they name. Keep the gap open and log any unresolved eligibility or survival check. Use only materials the user supplied for anyone who may be living. After clearing the checkpoint, search the verified census collection for the deceased person on a name-level schedule or for a deceased person identified as the likely household head on a head-only schedule. Compare any unnamed tallies with the documented household. [S82]

If a cousin branch stalls and the child list comes from nineteenth-century census households, add the intervals between enumerations to the worklist. Search birth and baptism records by the parents' names, and check death and burial records for children who could have been born and died between counts [S13, S14]. For a possible U.S. death in the year before the 1850, 1860, 1870 or 1880 census, check that census's mortality schedule too [S15].

When a descendant's household appears in the 1950 U.S. census, take the recorded locality, names and relationships to the head from the schedule [S46]. Following Estes's advice, use the names and locality to set yearbook, city directory, obituary and will targets for deceased household members [S45]. Keep the residence dated to 1950 and update the targets as later records establish other places. For anyone who may be living, use only materials the user supplied under the [Living people rule](../SKILL.md#living-people).

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Entering a family's names, dates or places sends those identifying details about the couple or their children to each online index provider. Clear the [privacy gate](../SKILL.md#privacy-gate) before submitting those details. While the gate is open, use local copies or check collection descriptions for fields and coverage.

For British First or Second World War research, extend the service worklist to the siblings of grandparents and great-grandparents and to their descendants, according to the Ancestry presenter's advice [S65†]. Start from documented sibling links and follow each branch to deceased relatives whose ages and locations make wartime service plausible [S63]. Include women when considering Second World War service [S66]. Treat possible call-up as a lead and establish actual service from records. For anyone who may be living, use only materials the user supplied under the [Living people rule](../SKILL.md#living-people).

Choose the first record target by war and clue. For a captivity lead, add the International Committee of the Red Cross prisoner cards for the First World War [S67] or the WO 392 prisoner lists for the Second [S68]. For an air-service lead, use the RAF Museum's tracing guide for the relevant war [S69]. For a possible war death, add the Commonwealth War Graves Commission casualty database [S70]. Search the selected wartime indexes for deceased relatives after clearing the privacy gate above.

When a U.S. branch runs past the census and a couple's child list remains open, follow Your DNA Guide's suggestion to take the spouse's surname from the marriage index [S57, S59]. Use that surname to look for the parent in the state birth index if its entries include parents' names [S60]. Check the likely birth locality and years separately from the marriage coverage. Keep surname-only hits as candidates until other details connect the child to the couple. For anyone who may be living, use only materials the user supplied under the [Living people rule](../SKILL.md#living-people).

For a U.S. branch traced past the 1950 census, keep the branch open when a death index gives a deceased descendant's date and place of death. According to the Center for Jewish History librarian's advice [S53†], use both details to add obituaries, surviving funeral-home and cemetery records, and probate proceedings to the worklist [S54, S55]. Use the death date to set the probate search window and the decedent's documented residence to choose the first jurisdiction to check [S54, S56]. Review available records for named next of kin, survivors or heirs and log their stated relationships or roles as leads for the branch [S55, S56]. For anyone who may be living, use only materials the user supplied under the [Living people rule](../SKILL.md#living-people).

When a historical will names a half-sister as a beneficiary, record her name as written, including any married surname, and any spouse's name the will gives. Use those names to look for her marriage record, as the presenter reports doing [S78†] [S79] [S80]. Clear the privacy gate above before entering the couple's names in an online marriage index. For anyone who may be living, use only materials the user supplied under the [Living people rule](../SKILL.md#living-people). Leave the shared parent unidentified until records link both siblings to that parent [S79].

When a historical child list comes from family accounts, search the birth or baptism registers under both parents' names for every year of the couple's documented residence, including years the family account assigns to no child [S21, S22]. Use the parish or civil district for each residence and log gaps in register coverage [S23].

When a historical baptism entry gives the earliest documented birth in the family, label the child “earliest documented” and leave their birth order open until other evidence establishes it [S44, S39]. If the family moved, search for older siblings in the baptism and burial registers of its documented earlier residences [S39].

When a historical parish register gap leaves a child's birth undated, use a younger sibling's documented baptism as a provisional upper bound for the birth search if other evidence establishes their birth order [S38, S39]. Use the younger sibling's birth date if the entry gives it. Keep earlier years open and mark intervals for possible additional births on the worklist. Do not assign a birth year or add a child from spacing alone [S38, S39].

For a historical couple recorded in Finnish Lutheran parish books, compare the compiled tree's child list with the couple's household entries in successive communion books (*rippikirjat*) [S29, S30, S31]. Check the corresponding children's book (*lastenkirja*) if the parish kept one. Put children missing from the tree on the worklist and use birth or baptism entries to test their parentage [S32].

Censuses are not the only targets. Lineage-society applications can carry documented descendant lines. For example, Sons of the American Revolution membership applications require the applicant to prove direct descent from a Patriot [S3]. Use the documents an application cites as leads for each generation of the descendant line.

## Sweep one generation at a time

Do not follow whatever branch looks most interesting. Jumping around that way is how siblings get skipped, and the connection you needed may be in a skipped sibling's line [S3]. Instead:

- Within each family, go from the oldest child to the youngest. The presenter says most family software programs place the oldest child on the far left, so the sweep runs left to right [S3]. In a vertical list view such as FamilySearch's descendancy view, use birth order instead.
- Identify every child you can for that family, then move to the next family in the same generation [S3].
- Finish the whole generation before you go down to the next one. Record the order you used so a later session can pick up where you stopped [S3].
- Follow an older child across consecutive censuses. Match the other siblings, their ages and their parents before joining the two households [S3]. If the child has moved or the family composition differs, verify the relationship with a birth, marriage or other independent record.

**Choose the first branch to trace for DNA testing.** Rank the historical children's branches by how well the records support each child's link to the ancestor [S36]. When comparing census leads, give an entry in the ancestor's household more weight than a listing in a nearby household [S36]. If the schedule records who lived in a household without stating relationships, use other records to establish parentage [S37]. When links are comparably well supported, start with a later-born child's branch to look for more recent descendants [S36]. Keep the other branches on the worklist. For anyone who may be living, use only materials the user supplied, under the [Living people rule](../SKILL.md#living-people).

Before shortlisting DNA testers, return to the other branches and document as many lines from the ancestor's children as the records allow, as Paul Woodbury suggests [S47]. Use compiled family histories, obituaries and historical city directories as leads for deceased descendants [S47]. For anyone who may be living, use only materials the user supplied under the [Living people rule](../SKILL.md#living-people). Compare candidates across the documented branches by what their descent paths could help resolve [S47, S48].

When a DNA match is estimated to be a third cousin, keep other plausible relationships open [S16]. Test the third-cousin hypothesis by starting with the children of verified great-great-grandparents on plausible lines. At each generation, if the match's path is still missing, recheck every sibling's child list before moving down to the next generation [S13]. Compare details about anyone who may be living using only materials the user supplied, under the [Living people rule](../SKILL.md#living-people).

To test a fourth-cousin hypothesis, sweep the descendants of the tester's great-great-grandparents' documented siblings, according to Gil Bardige's advice [S61†] [S62] [S63]. For fourth cousin once removed, also sweep from the children of the tester's verified fourth-great-grandparents if the tester could be the one farther from the shared ancestor [S62].

Keep surnames introduced by marriage and documented spelling variants in each branch's worklist [S63] [S64]. Search for them locally in the DNA match names and trees the user supplied, including surnames absent from the tester's direct line [S63] [S64]. Check the descent path before assigning a surname hit to the branch [S63, S64].

For the 10 Million Names Patriots of Color study, start the sweep from the patriot's entry in the DAR Patriots of Color database [S9]. According to Lindsay Fulton's interview, the study worked down through all children and grandchildren and stopped at births after 1900 [S10†], [S11]. When following that workflow, include births through 1900 and mark later births as outside the sweep. Compare the resulting lines locally with a grandparent or earlier ancestor the user has already identified.

## Close, open or correct each family

In the final review of each cousin branch, check for omitted divorces and remarriages. For deceased people, check marriage records and use newspaper divorce notices as leads to court records [S13, S14]. Log the documented events and reconcile the child lists across the unions. Record the earlier and later surnames at each documented marriage-related name change and carry both into the branch's search targets [S13, S14]. For anyone who may be living, follow the [Living people rule](../SKILL.md#living-people) and work from materials the user supplied.

When a U.S. birth or marriage index is the latest evidence for a recent descendant, use only the user's supplied materials under the [Living people rule](../SKILL.md#living-people). If those materials include a state death index, use Your DNA Guide's suggestion to check for a matching entry [S57]. Treat a same-name hit as a lead and corroborate the death with evidence that identifies the descendant before changing the local status. If no entry matches or the identity is uncertain, keep treating the person as potentially living [S58].

To keep an older Ancestry tree current, use the approach reported by Diana Elder [S49†] [S50]. As you work each DNA match, recheck living status on the branch that match brings into review. Use only materials the user supplied for anyone who may be living, under the [Living people rule](../SKILL.md#living-people). Log documented deaths locally and keep the living designation when death remains unresolved.

**Privacy gate:** <!-- privacy-gate: publish --> Saving a deceased status sends the descendant's revised status to Ancestry. Depending on the tree's visibility and search settings, the change can expose existing details such as the descendant's name and birth information to tree viewers or searchers [S52 @2026-12-12]. Check the tree's audience and whether the disclosed details identify relatives who may be living. Answer the [privacy gate](../SKILL.md#privacy-gate) before saving. Keep the correction in the local sweep log while the gate is open.

After clearing the gate, select the documented descendant in the user's Ancestry tree. On the person's card, choose **More options → Quick edit**, change the living status to deceased and save [S51 @2026-12-12].

If the records leave a couple's child list incomplete, follow each spouse's historical sibling lines to see which branches might have inherited family papers. Check the materials the user already supplied for notes, Bible entries or photo captions that name children. Add each name as a lead to verify in the records [S18, S20]. For a parentage question, use the user's supplied materials to identify whether a newly documented child line offers a possible DNA comparison [S20]. Evaluate that comparison with [unknown-parentage analysis](unknown-parentage-wato.md).

**Privacy gate:** <!-- privacy-gate: contact --> Before contacting the relative, clear the gate for the family-history question and any identifying details sent to that relative. Limit the first message to the question about the deceased household and any necessary details about the recipient.

Ask the relative whether they hold notes, Bible entries or captioned photographs about the historical household [S18, S20]. Use a route permitted by the [Living people rule](../SKILL.md#living-people). Stage the message and log it using the consent and disclosure rules in [DNA match outreach staging](dna-match-outreach-staging.md).

Give every family in the sweep log one status:

- **Open:** gaps remain. Name the next records to check.
- **Closed:** a source states the absence, or the absence passes the negative-evidence gate in [evidence/proof judgment](evidence-proof-judgment.md): the records should have shown the event, record loss, coverage gaps and index errors are ruled out, and every search is logged with its date. State the reason and the source. A "never married/no children" tag then tells collaborators this absence was researched [S3]. A search that found nothing does not close the family by itself: keep it Open and log "searched X on date, no entry".
- **Corrected:** research may show that the people in a family are not actually related to each other, or that the family was made up. If so, stop going down. Go back up the line and correct it until you reach the right ancestors, then continue [S1]. Send merge and separation decisions to the human through [evidence/proof judgment](evidence-proof-judgment.md).

To test a possible early death for a historical sibling, check the age reported on the death certificate [S72]. Match the certificate to the sibling and compare the reported age with the birth evidence [S73]. If the evidence establishes death in early childhood, close that sibling's biological descendant branch, as reported in the Ancestry programme [S71†]. Log the age and its evidence, then continue with the other siblings. Keep the branch Open if the identity or age remains unresolved.

When a parent's will and census households identify just one child, test whether that child had children of their own, following the search reported by the presenter [S75†]. For a deceased adult child, compare their own census households, will or probate file, and relevant deeds for evidence of children [S76] [S77]. If the evidence falls short of the closing rule, record where you found no evidence of children and keep the branch Open [S77].

If the question is whether a childless subject has surviving relatives and the siblings' lines are documented as ended, restart the sweep at the subject's verified grandparents. Work down through the subject's aunts and uncles to the first cousins and their descendants. Use historical census records to trace the branches, with family trees as leads [S7], [S8]. For anyone who may be living, follow the [Living people rule](../SKILL.md#living-people) and work from family materials the user supplied.

**Privacy gate:** <!-- privacy-gate: export --> A GEDCOM export of the corrected tree can carry recent descendants who may still be living, so answer the privacy gate in `SKILL.md` before exporting it.

Return three things: the ranked worklist, the sweep log with each family's status, and a list of families flagged for correction. Leave out open-ended "research the descendants" suggestions. For exporting the corrected tree as GEDCOM, see [Export research findings to a GEDCOM file without changing what they prove](gedcom-research-export.md).

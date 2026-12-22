---
id: "myheritage-tree-event-and-place-audit"
title: "Audit a MyHeritage tree with consistency checks, timelines and maps"
summary: "Use MyHeritage profiles, consistency flags, timelines and PedigreeMap to turn date and location anomalies into an evidence worklist."
kind: "platform"
scope: {"platforms": ["MyHeritage"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "MYHERITAGE-TREE-EVENT-AND-PLACE-AUDIT-01", "text": "Treat a flag, plotted event or unusual age as a lead to inspect the underlying entry."}]
handoff: ["myheritage-country-coding-place-audit", "evidence-proof-judgment", "historical-place-name-resolution"]
checked: "2026-11-22"
checked_basis: "Checked 2026-11-22"
capabilities: {"browse": ["MyHeritage family site and documentation"], "local_script": [], "extensions": [], "data_transfer": ["publish"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "MyHeritage", "order": 500}
---

# Audit a MyHeritage tree with consistency checks, timelines and maps

## Contents

- Choose a tree and inspect its date flags
- Find missing events in the family calendar
- Turn the map into a place worklist
- Pick a view suited to the check
- Update individual events in Pedigree view

## Choose a tree and inspect its date flags

In Family Tree → Consistency Checker, choose the intended tree. Review flags for children born before a parent or long after a parent’s death, unusually young parents and large spouse age gaps. For a profile flagged at advanced age, verify the birth date and check for evidence of death before proposing a change to living status. Treat a flag, plotted event or unusual age as a lead to inspect the underlying entry. [S1 @2026-11-22], [S2 @2026-11-22]

Run the checker after a GEDCOM import or a batch of tree edits. If the tree already has a report, use **Recalculate**. Reopening the page can show the previous results. Recalculate again after correcting entries or changing check settings. [S2 @2026-12-11], [S10 @2026-12-11], [S12 @2026-12-11]

Review red **Errors** first. Orange **Warnings** flag unusual entries. Gray **Notices** flag possible problems with a lower likelihood of error. [S2 @2026-12-11], [S10 @2026-12-11]

For a single person, look for the consistency issue icon on their profile. In the report, select the information icon beside an unclear issue title. Hover over a portrait to read the name, relationship to you, and birth and death years from the tree. Check both portraits when a finding names two profiles. [S2 @2026-12-11], [S10 @2026-12-11]

For a same-first-name sibling notice, compare the two life histories before merging. Check whether both children were alive at the same time, whether one received the name after the other died, or whether the profiles record one child twice. For an unusually short interval between siblings’ recorded births, check both birth dates and the parent links. [S2 @2026-12-11], [S10 @2026-12-11], [S13 @2026-12-11]

Review the checker’s flags for facts dated outside the person’s lifespan. [S13 @2026-12-12] Before adding a proposed fact, compare the emigration date with the birth date and the dates of military service with the death date. Hold an event outside those bounds for review. [S31 @2026-12-12]

When a date flag could come from a calendar change or from records using different calendars, check which calendar and year-start convention each record used. Keep the dates as written. Once the conventions are established, convert the dates as needed to a common calendar in your local notes and compare them again before treating the flag as an error. [S24], [S25] For Old Style offsets and dual years, see [Follow record versions and test disputed dates](evidence-proof-judgment.md#follow-record-versions-and-test-disputed-dates).

When a photo is flagged as predating the tagged person’s birth, check the photo date, the basis for the tag and the profile’s birth date. Exclude facial resemblance from the evidence. Record any personal recognition as the recognizer’s attributed claim. [S10 @2026-12-11], [S11 @2026-12-11]

For a shortened birth year, establish the century before proposing the full year. For a surname warning, check the evidence for the maiden and married names before moving either one. [S10 @2026-12-11], [S11 @2026-12-11]

If the checker flags a place that resembles a date, compare the date and place fields with the record to see whether a date landed in the place field. When it flags variant place spellings, establish that the entries refer to the same locality before choosing a common display spelling. [S10 @2026-12-11], [S11 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: publish --> Saving a correction sends the profile subject’s revised details to MyHeritage for display on the family site. Apply the [privacy gate](../SKILL.md#privacy-gate) before saving data about anyone who may be living. Check who can see the edited profile under the current site settings. Before changing living status, check whether search settings would expose that person’s existing profile details to a wider audience. [S14 @2026-12-11]

Follow the checker’s underlined **Tip** link to reach the relevant field. If a child is shown as born before a parent, open both profiles from their linked names. The error could come from either date or both. After clearing the privacy gate, save only the changes supported by the evidence. [S2 @2026-12-11], [S10 @2026-12-11]

When death is documented and the privacy gate is clear, hover over the advanced-age finding and choose **Mark as deceased** if offered. After clearing the same gate for a verified name correction, use the offered quick fix to move a title from the given-name field into the prefix field or a suffix from the given-name or surname field into the suffix field. [S2 @2026-12-11], [S10 @2026-12-11]

To dismiss a verified exception, hover over the finding and click its **X** to omit it from later reports. To disable a check for the entire report, use the **X** on the category title row. Re-enable a disabled check in **Settings**. [S2 @2026-12-11], [S10 @2026-12-11], [S12 @2026-12-11]

Change the spouse age-gap threshold only if you intend to suppress findings below the new cutoff. For a **Died too old** warning, verify the recorded age at death before raising that check’s cutoff. Use **Apply** to save threshold changes. To reset the checks, use **Restore defaults** on each family site you want to reset. [S10 @2026-12-11], [S12 @2026-12-11]

Check access for the family site you’re auditing. If the checker displays a limited preview, treat a lone displayed issue as a sample. Even a clean, recalculated report can miss a relative placed in the wrong branch. Verify the relative’s identity and relationship independently. [S2 @2026-12-11], [S10 @2026-12-11], [S15 @2026-12-11]

Open Family Tree Timeline for the target profile and compare a parent’s age at each recorded birth against the family events shown. Use historical events as timeline context and trace a surprising date or a gap back to the supporting record. [S1 @2026-11-22], [S4 @2026-11-22]

On the desktop family site, choose **Family Tree → Timeline** and set the starting person in the name box at upper left. The view shows that person and their direct ancestors. Look for relatives outside that line in the tree. For a direct ancestor beyond the great-grandparents, change the upper-right generation selector from its default of four. It allows three to nine generations. [S7 @2026-12-11], [S8 @2026-12-11], [S9 @2026-12-11]

Compare the lifespan bars on the shared year axis to see who may have lived at the same time. A faded left end estimates an unknown birth date. A faded right end estimates an unknown death date. Verify the underlying dates when an overlap depends on an estimated endpoint. [S7 @2026-12-11], [S8 @2026-12-11], [S9 @2026-12-11]

Read the age beside a gravestone at a rounded right end as age at death and the age beside a person icon at a squared right end as current age. The number beside the arrow pointing from parent to child gives the parent’s age at that birth. Hover over that number for details. [S7 @2026-12-11], [S8 @2026-12-11]

Use the decade lines and hatched bands to place lifespans alongside selected historical periods. If the bands are hidden, check **Show historical periods** in the upper-right cogwheel settings. To read the recorded birth and death years inside the bars, enable **Show large bars with lifespans** there. [S7 @2026-12-11], [S8 @2026-12-11]

Hover over a red dot on a parent–child link to identify the dates or age that triggered the flag. Check the underlying records before proposing a correction. [S7 @2026-12-11], [S8 @2026-12-11]

When the evidence supports a change to a basic profile detail, hover over the person’s bar and choose **Edit profile** from the three-dot menu. Save only the verified correction. [S7 @2026-12-11], [S8 @2026-12-11]

## Find missing events in the family calendar

On the family site, hover over **Home** and open **Family events**. [S21 @2026-12-12] According to Daniella Levy’s calendar tutorial, the default view shows events for relatives within three steps of you [S19† @2026-12-12], [S20 @2026-12-12]. Choose **All events** in the close-family menu before searching for an event involving a more distant relative. [S20 @2026-12-12]

If the event is still missing, open **Site settings → Calendar** and check whether the import includes the event type and the person’s recorded status, such as living or deceased. Check the profile’s recorded events before logging a gap in the tree. [S20 @2026-12-12]

**Privacy gate:** <!-- privacy-gate: publish --> Expanding calendar imports can make affected relatives’ names and event dates visible on the MyHeritage family site. Check who can view the new entries or receive reminders about them and apply the [privacy gate](../SKILL.md#privacy-gate) before changing the import settings. [S20 @2026-12-12], [S22 @2026-12-12]

After clearing the privacy gate, make the intended import change, click **Save**, and search the calendar again. [S20 @2026-12-12]

## Turn the map into a place worklist

Open PedigreeMap from the Family Tree menu, using More if your account groups it there. Choose the tree, anchor person and proximity filter. Select a country or locality and open the events at that location to get the involved profiles. Use event and time filters before interpreting a cluster. [S1 @2026-11-22], [S3 @2026-11-22]

For a whole-tree audit, clear the person field after selecting the tree. For a person-specific audit, select the intended profile from the name suggestions, then choose that person alone or the relevant family group in the proximity menu. [S3 @2026-12-12], [S30 @2026-12-12]

Use the search box above the place list to find a locality in the tree. Use the up/down arrows to sort by name or remove the country and state grouping. [S3 @2026-12-12], [S30 @2026-12-12]

Read gray circles as country or state aggregates and orange circles as more specific locations. Select a locality in the group or on the map to inspect its references in the right-hand panel before assigning an event to a place. [S30 @2026-12-12], [S3 @2026-12-12]

From a listed person’s menu, choose the option to show all of their mapped references when you need to follow that person beyond the selected place. Use the photo icon on a photo reference to inspect the full-size image. [S3 @2026-12-12], [S30 @2026-12-12]

Use the funnel to select the relevant combination of **Births**, **Deaths**, **Photos** and **Other**. Narrow the scope further with the generations slider when the audit concerns a particular range of generations. [S3 @2026-12-12], [S30 @2026-12-12]

To find photos by recorded location, open the PedigreeMap funnel and leave only **Photos** selected. Select a locality or pin to list the photos mapped there. [S3 @2026-12-12] If an expected photo is absent, check whether it has a recorded place before drawing conclusions from the map. [S23 @2026-12-12]

Open **Heatmap** at the lower right and compare successive ranges on the year slider using the same reference types. Read the changing concentrations as patterns in the tree’s mapped references. Open the dated events behind a cluster before inferring a move. [S3 @2026-12-12], [S30 @2026-12-12]

If an expected location is absent, check the place field on the relevant event, fact or photo. Check the burial field separately from the death field when looking for a burial. If a record or match supplies the place, verify it was extracted into the event’s place field. Saving a record link alone can leave that field empty. [S30 @2026-12-12], [S23 @2026-12-12], [S32 @2026-12-12], [S33 @2026-12-12] For selective extraction, see [Review a MyHeritage profile Hint](myheritage-profile-hint-extraction.md#select-values-and-relationships-individually).

For a heritage trip, group nearby ancestral event places into possible stops. Compare their PedigreeMap pins with one another and with the user’s supplied starting town or region, according to Daniella Levy’s itinerary advice [S36† @2026-12-12], [S37 @2026-12-12]. Keep **Other** selected for relevant events beyond births and deaths. Read the place-list counts as numbers of tree references and use the events behind the pins to choose stops relevant to the trip. [S3 @2026-12-12]

Review available place warnings and trace each spelling, misplaced pin or ambiguous locality to its source. Open the [Country Coding audit](myheritage-country-coding-place-audit.md) for uncoded place names and misleading modern flags. [S1 @2026-11-22], [S3 @2026-11-22], [S4 @2026-11-22]

At the bottom of the left-hand place list, open **Not found on map** and select an entry to review its references. For an apparently misplaced pin, open it and inspect any offered location suggestion against the source. [S3 @2026-12-12], [S30 @2026-12-12]

Open the gray exclamation mark to see candidates for an ambiguous name. Open a red-dotted spelling prompt and select the underlined place name to see spelling suggestions. Use either kind of suggestion only after establishing the locality from the evidence. [S3 @2026-12-12], [S30 @2026-12-12]

When a historical place is hard to locate on the map, use its present-day country to check the pin. Keep the source wording and the jurisdiction at the event date in the research notes. [S30], [S34]

**Privacy gate:** <!-- privacy-gate: publish --> Saving a map or photo correction sends the revised event details or place text for each affected person to MyHeritage for display on the family site. Check who can see it and apply the [privacy gate](../SKILL.md#privacy-gate) before changing any entry about someone who may be living, including a place associated with people shown in a photo. [S3 @2026-12-12], [S22 @2026-12-12], [S35 @2026-12-12]

After clearing the privacy gate, use the calendar icon to correct a mapped event. Use the pencil beside the place reference after clearing the gate to correct its name, including in the results for an unmapped place. For a verified event place that has yet to be entered, see [Update individual events in Pedigree view](#update-individual-events-in-pedigree-view). [S3 @2026-12-12], [S30 @2026-12-12]

Apply the verified place suggestion for the intended entry after clearing the privacy gate. Choose the tree-wide change option only when the evidence identifies the same locality for every affected reference and the gate covers every affected person. [S3 @2026-12-12], [S30 @2026-12-12]

After clearing the privacy gate for a photo, open it from **Family Tree → My photos**, follow **Edit title, date, and place**, enter the verified photo location and click **Apply**. [S30 @2026-12-12], [S35 @2026-12-12]

On the desktop family site, open the ancestor’s profile and look for **Life journey** at the bottom of **Details**. If an expected place has no pin, check **Facts** for the event and its place, including whether you entered the place or saved it from a match. Keep the ancestor’s presence there unresolved until the underlying records support a conclusion. [S16 @2026-12-12], [S17 @2026-12-12], [S18 @2026-12-12]

## Pick a view suited to the check

Use List view to sort or narrow the set of profiles for review. Use Pedigree view to follow direct ancestors compactly, or Fan view to compare how far their branches extend and which generation has a gap. Verify the fields available for sorting and filtering in the account. [S4 @2026-11-22], [S5 @2026-11-22]

If a Family Infographic you already have omits an event, check the person’s **Facts**. MyHeritage describes the infographic timeline as a selection of milestones. If the fact is present, log the omission as a display difference. If it is missing from the profile too, check the underlying records before proposing an addition. [S38 @2026-12-20]

James Tanner describes a profile displayed without a parent–child connection in the March 2022 Family Tree Timeline [S6]. If you see a similar display, inspect the person’s recorded parents and children in the tree before flagging a missing or incorrect link.

## Update individual events in Pedigree view

**Privacy gate:** <!-- privacy-gate: publish --> Adding or editing a fact sends the profile subject’s event type, date, place and any entered details to MyHeritage for display on the family site. Check who can see the fact and apply the [privacy gate](../SKILL.md#privacy-gate) before entering data about anyone who may be living. [S22 @2026-12-12], [S26 @2026-12-12]

In **Pedigree view** on the desktop family site, select the person’s card and check **Facts** in the **Details Panel**. When the evidence supports an event missing from the list, clear the privacy gate and select **Add fact** at the top of **Facts**. Choose the fact type and click **OK** to open the entry window, then enter and save the supported details. [S26 @2026-12-12], [S27 @2026-12-12], [S29 @2026-12-12]

To correct an existing event, hover over its row in **Facts** and click that row’s pencil to open the edit window. After clearing the privacy gate, enter and save the verified correction there. [S26 @2026-12-12], [S28 @2026-12-12], [S29 @2026-12-12]

When the audit supports removing an entry, open the fact with its row’s pencil. Verify that you have the intended fact, then click the trash icon at the lower left of the edit window. [S26 @2026-12-12], [S29 @2026-12-12]

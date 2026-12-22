---
id: "german-church-register-date-reading"
title: "Read dates in German church registers"
summary: "Resolve dates written by feast or named Sunday and verify the calendar a parish register used."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "GERMAN-CHURCH-REGISTER-DATE-READING-01", "text": "Leave the calculated date open if the register’s year or calendar is uncertain."}]
handoff: ["german-register-image-recovery", "source-citation"]
checked: null
checked_basis: null
capabilities: {"browse": ["public source guides and historical records"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Western Europe", "group": "Germany", "order": 1301}
---

# Read dates in German church registers

Use this recipe when a German church register dates an entry by a feast or named Sunday, or when nearby entries suggest a calendar change. Leave the calculated date open if the register’s year or calendar is uncertain.

## Transcribe and resolve the date

Copy the full dating formula and its page or folio reference. Once you establish the year and the calendar used in the book, identify whether the reference is a fixed feast, movable feast or named Sunday. Verify its date and local observance in the register’s calendar, then read the direction in the formula. Count backward for vor and forward for nach. Leave the date open if the direction is uncertain. Record the calculated month and day in brackets beside the formula. The WGfF’s worked example gives *Donnerstag nach Trinitatis 1703* as *1703 [Juni 3]*. Preserve that printed reading separately. In the Gregorian calendar, Trinity Sunday was 3 June and the following Thursday was 7 June 1703. Record the discrepancy and check the actual register’s calendar. Leave the calculated date open if the register’s year or calendar is uncertain. [S1] [S4]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Ad fontes lookup receives the year and calendar-style choice. Before entering them, verify the destination and scope and clear those exact values under the [privacy gate](../SKILL.md#privacy-gate) if they convey identifying information. Keep the person's name, register reference and image local. If the user declines, skip the lookup and leave the date open unless a local table resolves it.

For an Easter-dependent Sunday, establish the Easter date observed locally in the register’s dating style. In Ad fontes’ *35 Osterkalender*, enter the civil year in *Jahr*, select *Alter Stil (julianisch)* or *Neuer Stil (gregorianisch)* to match the register, and choose *Kalender anzeigen*. Use the result only if its Easter date matches local observance. If the match cannot be confirmed, open the public *Ostertermine* table for the independently established Easter day and month. Check the named Sunday in the applicable table and record its label and date. Leave the conversion open if you cannot match the table or the label to the entry. [S2 @2026-12-20]

## Check the local calendar change

For a gap near the Bavarian calendar change, identify the parish’s historical jurisdiction and diocese. Wolf gives the Duchy of Bavaria a jump from 10 February Old Style to 21 February 1583 New Style. He gives Freising and Eichstätt a jump from 9 February Old Style to 20 February 1583 New Style. Grotefend gives different dates for the duchy. Read the volume’s headings and dated entries on both sides of the gap before assigning a sequence to the register. [S3]

For Ortenburg, start with Count Joachim’s order of 26 June 1584. Check its effective terms and look for a local record with an explicit style label or dated entries spanning the change. Leave the parish’s date sequence open until a contemporary record supports it. [S3]

## Sources

[Source bibliography and credits](../sources/german-church-register-date-reading.md).

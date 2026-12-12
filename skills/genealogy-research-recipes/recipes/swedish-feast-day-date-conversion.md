---
id: "swedish-feast-day-date-conversion"
title: "Convert feast-day dates in Swedish church registers"
summary: "Resolve a Swedish church register’s feast-day date by year and calendar, including Swedish Style and divergent Easter dates."
kind: "records"
scope: {"platforms": [], "tasks": ["Trinity Sunday offsets", "Swedish Style dates", "Michaelmas"]}
privacy: "none"
gates: []
guardrails: [{"id": "SWEDISH-FEAST-DAY-DATE-CONVERSION-01", "text": "Identify the calendar used in the register before converting the feast date."}]
handoff: ["scandinavian-parish-record-recovery"]
checked: null
checked_basis: null
capabilities: {"browse": ["historical calendars and liturgical tables"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Nordic countries", "group": "Denmark, Norway, Sweden and Iceland", "order": 1970}
---

# Convert feast-day dates in Swedish church registers

## Transcribe the feast and identify the civil year

Identify the calendar used in the register before converting the feast date. Copy the heading and use the register’s year headings and nearby dated entries to establish the civil year. Around Advent, check whether a heading starts a liturgical year. Identify whether the entry dates a birth, baptism or burial. Decide whether the date names a fixed feast, a movable feast or a weekday counted from another feast [S1].

## Choose the calendar for a Finnish parish

Use a Swedish feast-day table for a Finnish Lutheran parish while it was under Swedish rule [S8] [S9]. For a Lutheran register from the Grand Duchy after the 1809 separation, use a Finnish almanac for the entry’s year. Finland continued to reckon Easter astronomically after the separation and formally adopted Gregorian Easter reckoning in 1869. Count movable feasts from the Easter date observed in Finland [S9].

Check the parish’s denomination and jurisdiction at the date of the entry. For Old Finland (*Vanha Suomi*), check for Julian dating even in Lutheran records from the period of Russian rule before incorporation into the Grand Duchy in 1812 [S10] [S11]. For an Orthodox parish, check its feast calendar separately and verify whether the register uses Julian dates [S12].

## Check how Michaelmas was observed

Read Festo S. Michael as the feast of St Michael, or Michaelmas. Use 29 September where the year and register follow the old fixed observance. Swedish almanacs recorded the fixed feast through the eighteenth-century reform of 1772, when its observance moved to a Sunday. For a later entry or one written at the transition, consult the almanac for the relevant year and distinguish the fixed calendar label from the observance [S2] [S3].

## Use the offset within the actual Swedish Style interval

For an ordinary Swedish Style date between 1 March 1700 and 29 February 1712, the Swedish date label is one day ahead of Julian and ten days behind Gregorian. Use the actual month lengths when crossing a month boundary. Preserve 30 February 1712 as recorded. It corresponds to 29 February Julian and 11 March Gregorian. Sweden returned to the Julian calendar in March 1712. In Sweden’s 1753 Gregorian reform, 17 February was followed by 1 March [S4] [S5].

## Use Sweden’s observed Easter for movable feasts

For a movable feast, use the Easter date observed in Sweden in the relevant year. Keep the table’s Swedish and Gregorian dates separate. In 1705, 1709 and 1711, Easter was observed one week earlier than the usual Julian reckoning expressed in Swedish Style. Sweden retained a distinct Easter reckoning after adopting the Gregorian civil calendar in 1753. Check the observed Easter date for the relevant year rather than assuming ordinary Gregorian Easter [S4].

## Count from Trinity Sunday in the 1711 example

For the twentieth Sunday after Trinity in 1711, use Sweden’s observed Easter of 26 March Swedish Style. Count eight weeks to Trinity Sunday, 21 May, then twenty weeks to 8 October Swedish Style. The same day is 7 October Julian or 18 October Gregorian. Check the year and Sunday number against the entry before applying the example [S4] [S6] [S7].

## Preserve the recorded wording and calendar

Keep the verbatim feast heading, the resolved date in the register’s calendar and any converted date in separate notes or fields. Check what calendar your date field assumes. If it cannot represent Swedish Style, place the converted date in the supported field and retain the original date and style in the source note. Compare the event with the related [Scandinavian parish records](scandinavian-parish-record-recovery.md) [S7].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/swedish-feast-day-date-conversion.md).

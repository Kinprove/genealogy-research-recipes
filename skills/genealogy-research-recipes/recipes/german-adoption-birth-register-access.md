---
id: "german-adoption-birth-register-access"
title: "Choose the German birth record that can show origins after adoption"
summary: "Route a German adoptee to the certified birth-register printout or, after a confidential birth, to the separately held record of origins."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "GERMAN-ADOPTION-BIRTH-REGISTER-ACCESS-01", "text": "For origins after adoption, identify the requested document before interpreting missing parental names."}]
handoff: ["intercountry-adoption-record-discrepancies", "german-register-image-recovery"]
checked: null
checked_basis: null
capabilities: {"browse": ["Federal German legislation", "BAFzA public guidance"], "local_script": [], "extensions": [], "data_transfer": ["request"], "contact": []}
router: {"section": "Western Europe", "group": "Germany", "order": 1324}
---

# Choose the German birth record that can show origins after adoption

## Choose the document and check eligibility

For origins after adoption, identify the requested document before interpreting missing parental names. A
new *Geburtsurkunde* reflects legal parentage after adoption. For the earlier entry and later annotations,
identify the *beglaubigter Registerausdruck* from the Standesamt that registered the birth. Check the
restricted list in § 63(1) PStG, including self-access after the adoptee’s sixteenth birthday and the
separate representative route. [S1 @2026-12-11] [S2 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: request --> The adoptee’s identifying details and required proof, including any necessary adoption or authority documents, go to the registering Standesamt. Keep any unsent request local until the record-request gate is cleared.

After clearing the gate, request the certified birth-register printout. Compare the original entry and the
adoption annotation in the returned document. Preserve any historical address as recorded and keep the
search within the origins question.

## Interpret missing parental names

If a parent’s name is absent from the register printout, distinguish an unknown parent, a foundling entry
and a confidential birth. Check what the particular entry says and whether a later annotation supplies
information. For a confidential birth, § 21(2a) PStG leaves the parents’ identifying particulars out of the
birth entry. Use the separate record-of-origins route for that case. [S1] [S2]

## Route a confidential-birth origins request

For a birth recorded as confidential, identify the sealed *Herkunftsnachweis* held by the Bundesamt für
Familie und zivilgesellschaftliche Aufgaben (BAFzA). Under § 31 SchKG, the person born confidentially can
seek inspection or a copy from age 16. If BAFzA withholds access because of a statutory maternal objection,
check the family-court procedure in § 32 before treating the restriction as final. [S1 @2026-12-11]
[S3 @2026-12-11] [S4 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: request --> The confidentially born person’s identifying details and any required proof go to BAFzA. Clear the gate for this separate request before sending adoption or birth information.

After clearing the gate, ask BAFzA for access to the sealed origins record. Keep the outcome separate from
what was recorded by the Standesamt.

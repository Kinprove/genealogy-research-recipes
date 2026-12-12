---
id: "gov-church-and-parish-verification"
title: "Verify Saxon church and parish entries in GOV"
summary: "Resolve a Saxon place’s historical parish before choosing registers by checking GOV’s building, affiliation and source dates against church references."
kind: "platform"
scope: {"platforms": ["Geschichtliches Ortsverzeichnis (GOV)"], "tasks": ["Sächsisches Pfarrerbuch", "Kirchspiel and Kirchenkreis assignments"]}
privacy: "none"
gates: []
guardrails: [{"id": "GOV-CHURCH-AND-PARISH-VERIFICATION-01", "text": "A locality name alone establishes neither the church building’s location nor the parish’s district."}]
handoff: ["german-register-image-recovery", "historical-place-name-resolution"]
checked: "2026-12-12"
checked_basis: "Read 2026-12-12"
capabilities: {"browse": ["public gazetteers, church directories, maps and aerial imagery"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Western Europe", "group": "Germany", "order": 1339}
---

# Verify Saxon church and parish entries in GOV

Use this for an Evangelical Lutheran record search in Saxony when GOV gives a church or parish lead. Start with the locality, confession and event year. A locality name alone establishes neither the church building’s location nor the parish’s district.

## Follow the right relationship

According to the available excerpt of Jörg Schnadt’s CompGen account, check the building’s two relationships separately [S1† @2026-12-12]. Follow `steht in` from the church building to its physical settlement and `repräsentiert` from the parish church to its parish. Follow `gehört zu` from the settlement to the parish and from the parish to the higher church district. Keep the denomination and dates of the links with the object identifiers [S2 @2026-12-12], [S3 @2026-12-12].

According to the available excerpt of Schnadt’s account, compare maps and aerial imagery to locate a church building [S1† @2026-12-12]. If they identify the site, record its coordinates in the local audit. Put the point on the identified building. Use the parish and district entries for organizational relationships [S2 @2026-12-12], [S4 @2026-12-12].

## Compare the affiliation with a dated church reference

According to the available excerpt of Schnadt’s account, compare the locality, parish and church district with Reinhold Grünberg’s *Sächsisches Pfarrerbuch* [S1†]. Use part 1 for the parishes and part 2 for the pastors. The volumes cover 1539–1939 and were issued in 1939–1940 [S5]. Record the part and page and the date that the entry actually supports.

According to the available excerpt of Schnadt’s account, the comparison with Grünberg used a 1940 baseline [S1† @2026-12-12]. For a proposed merger or reorganization after that date, look for later dated church records or notices. Label the earlier reference as outside the period needed to verify the change. Leave any gap or open-ended GOV affiliation unresolved until a source supports it for the event year [S5 @2026-12-12], [S6 @2026-12-12].

According to the available excerpt of Schnadt’s account, compare source references and district assignments and flag possible duplicates [S1† @2026-12-12]. Keep both object identifiers until the same object type, confession, locality and dates establish that the entries describe one entity. A church building and a same-named parish have different roles. Mark any district link without a supporting source as unverified. Where the evidence conflicts, retain both affiliations with their citations and applicable dates in the local audit [S2 @2026-12-12], [S3 @2026-12-12].

Return the supported parish and event year for the register search, the GOV identifiers and the dated church reference. List unresolved districts, building locations and candidate duplicate entries in the audit.

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/gov-church-and-parish-verification.md).

---
id: "sao-paulo-immigration-and-foreigner-registration"
title: "Trace travel and foreigner registration through São Paulo records"
summary: "Trace São Paulo arrivals and residence using Santos passenger lists, Hospedaria registers, consular immigration cards, visa applications and foreigner registration files."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "SAO-PAULO-IMMIGRATION-AND-FOREIGNER-REGISTRATION-01", "text": "Identify the document type before treating a record as evidence of arrival or settlement."}]
handoff: ["brazilian-parish-civil-registry-recovery", "evidence-proof-judgment"]
checked: null
checked_basis: null
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "request"], "contact": []}
router: {"section": "Canada, Latin America, the Caribbean, Asia, Africa and Oceania", "group": "Latin America and the Caribbean", "order": 3490}
---

# Trace travel and foreigner registration through São Paulo records

Use this recipe when a traveller entered through Santos, registered in São Paulo or appears in a visa request. Identify the document type before treating a record as evidence of arrival or settlement.

## Recover the card and identify the journey

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A name and arrival query sends a traveller’s details to MyHeritage or FamilySearch. Apply the privacy gate in the skill before submitting information about anyone who may be living.

Search the São Paulo Immigration Cards collection by name and arrival clue. Use MyHeritage’s collection or FamilySearch collection 2140223, whose description identifies consular cards presented at Santos by both visitors and immigrants [S1 @2026-11-22] [S2 @2026-11-22]. Open the image and record the document type, issuance date, any separately recorded port and date of arrival, declared residence, birthplace, nationality and parents. Check the image for a passport photograph and retain its locator [S1 @2026-11-22] [S2 @2026-11-22].

Check whether the document records a completed arrival, temporary entry, transit or a declaration of intended residence. Keep permanent settlement open until another record places the traveler there later [S1] [S2].

## Follow visa applications across dates

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A repeat query sends the traveller’s name or identifiers to MyHeritage. Apply the privacy gate in the skill before sending information about anyone who may be living.

In MyHeritage’s worked example, the same collection links an immigration card to later special visa requests [S1]. For the person's own record, check for related document links. If absent, search again by the documented name and identifiers. Record dates, addresses and civil status as stated on each form. Record proposed destinations as intentions and use voyage evidence to establish whether travel occurred.

## Search Santos passenger lists and Hospedaria registers

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Museu da Imigração receives the ship name and any year-range or calendar-date filters entered in its passenger-list search. Apply the [privacy gate](../SKILL.md#privacy-gate) before submitting. Keep the traveller’s name local.

For a ship or voyage clue, search the Museu da Imigração’s *Listas de Bordo* by *Navio*, year range or calendar date. Browse the matching list for the traveller’s name [S10 @2026-12-19] [S12 @2026-12-19].

The museum’s collection description covers embarkations chiefly from European ports for Santos in 1888–1965 [S11 @2026-12-19]. Its research guide gives 1888–1973 for the digitized ship lists [S12 @2026-12-19]. Check coverage in the finding aid you use. Record the person’s listed embarkation and intended landing where stated. Enter a Santos landing when the list or a linked record documents that person disembarking there.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Arquivo Público do Estado de São Paulo receives the ship name and any year-range or calendar-date filters entered in its disembarkation-list search. Apply the [privacy gate](../SKILL.md#privacy-gate) before submitting. Keep the traveller’s name local.

For a Santos landing, use the São Paulo state archive’s *Listas de Desembarque do Porto de Santos*. The archive describes holdings from 1888 through 1978 [S13 @2026-12-19] and lists the digitized run as 1888–1973 [S15 @2026-12-19]. Search by ship and approximate arrival date. Read the passenger entry on the matching list [S14 @2026-12-19]. If the ship or date is missing, use the Hospedaria register for a voyage lead.

For admission to the Hospedaria, use the *Livros de Matrícula*. The state archive describes books for 1882–1973 and a name database through 1958, including earlier registers from the Bom Retiro lodging house [S13 @2026-12-19]. For a date beyond the name database, browse the entries in the applicable volume before recording a miss. Log the volume and the dates or pages inspected. If relevant entries are inaccessible, log them as unsearched and state why. The museum reports that some volumes were too deteriorated to scan [S16 @2026-12-19].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Museu da Imigração receives the traveller’s surname and any additional name or voyage filters used to find a lodging entry. Apply the [privacy gate](../SKILL.md#privacy-gate) before submitting information about anyone who may be living.

Search the Museu da Imigração’s *Registros de matrículas* by surname. Copy the book number and page from a hit and open the register image when available. Verify the age, nationality and kinship where shown. Record the date at its stated precision as admission to the Hospedaria [S16 @2026-12-19]. Use a passenger record to establish a separate Santos landing date.

## Read letters of call for family reunification

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Museu da Imigração receives names of the traveller or relatives entered as keywords and any place or period filters used to find the letter. Apply the [privacy gate](../SKILL.md#privacy-gate) before submitting information about anyone who may be living.

Search the Museu da Imigração’s *Cartas de Chamada* for a proposed move to join family. Under *Assunto*, try *União de família*, or use *Palavra-chave* and the period filters. Open the document from a matching entry when available [S17 @2026-12-19].

Keep a keyword, subject or title match as a lead unless the letter or its entry description explicitly states the declaration. Record a guarantee of aid and an intention to join family separately, and cite the source that states each one. The museum’s collection description explains what these letters were used for [S11]. Verify any aid actually given or reunion that took place with separate evidence for each event.

## Trace requests to reimburse passage expenses

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Museu da Imigração receives any applicant or traveller names and locality or date details entered to find a passage-expense request. Apply the [privacy gate](../SKILL.md#privacy-gate) before submitting information about anyone who may be living.

Search the Museu da Imigração’s *Requerimentos SACOP* for requests to recover passage expenses through arrival in Brazil. Try *Interessado* or *Palavra-chave* and inspect the matching request for the person, voyage and requested expenses [S18 @2026-12-19].

Distinguish a reimbursement request from a request for tickets in advance or a statement accounting for an advance [S11]. Record a reimbursement request under its stated date. Record approval from a linked decision and payment from a linked payment record.

## Find the registration number and federal dossier

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The São Paulo state archive receives the registration subject’s name and search filters, which can include parents’ names and the subject’s nationality. Apply the privacy gate in the skill before sending details of anyone who may be living.

**Privacy gate:** <!-- privacy-gate: request --> The Arquivo Nacional receives the subject’s name, parents’ names, city and any required RNE number. Apply the privacy gate in the skill, including the archive’s access rule, before sending information about anyone who may be living.

Use the police registration ficha as a lead to the separate federal dossier, as the community guide suggests [S5]. Keep the ficha distinct from the *carteira modelo 19*, the identity card introduced by the 1938 decree [S6].

Search the São Paulo state archive’s Delegacia de Estrangeiros index by name for registrations in the city of São Paulo in 1939–1984. Use parents’ names or nationality to narrow the results. Copy the registration number for the federal dossier and keep the separately labelled identity-card number distinct [S3 @2026-12-12] [S4 @2026-12-12] [S7 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> FamilySearch receives the registration subject’s name or record identifiers used to find the image. Apply the privacy gate in the skill before submitting information about anyone who may be living.

Check FamilySearch for the matching police registration ficha, which the state archive lists among its digitized records on the site [S8 @2026-12-12]. Use the issuing office and registration number to distinguish the police ficha from a consular card [S3 @2026-12-12].

From the police ficha, record the name, parents’ names, nationality, occupation and historical address where shown. Record any stated arrival date at the precision given and keep it separate from the registration date. Use a declared arrival date as a lead to the passenger record [S9].

For the Arquivo Nacional’s 1939–1987 prontuários, route by place of registration. The archive places Southern and Southeastern registrations in Rio de Janeiro and the other regions in Brasília. If requesting the federal file, provide the recorded full name, parentage and registration city, plus the RNE number for a registration in the city of São Paulo [S4 @2026-12-12].

## Handoffs

- [Brazilian parish and civil records for later residence](brazilian-parish-civil-registry-recovery.md)
- [Evidence and identity judgment](evidence-proof-judgment.md)

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/24c2364237fb46cc81dee9105050b75a67e1d25b/skills/genealogy-research-recipes/sources/sao-paulo-immigration-and-foreigner-registration.md).

---
id: "dna-match-outreach-staging"
title: "Stage and draft outreach to a DNA match or untested relative"
summary: "Stage and draft outreach to a DNA match, a match's account manager or an untested relative."
kind: "judgment"
scope: {"platforms": [], "tasks": []}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "DNA-MATCH-OUTREACH-STAGING-01", "text": "If consent is missing or unclear, stop at the contact plan and a draft for the tester to review. Do not choose recipients yourself."}, {"id": "OUT-01", "text": "The letter must not state the conclusion."}, {"id": "OUT-02", "text": "If consent is missing or unclear, stop at the contact plan and a draft for the tester to review."}]
handoff: []
checked: null
checked_basis: null
capabilities: {"browse": [], "local_script": [], "extensions": [], "data_transfer": ["export", "link", "publish", "third-party-tool", "upload"], "contact": ["contact"]}
router: {"section": "DNA", "group": "Ethnicity, admixture and match outreach", "order": 330}
---

# Stage and draft outreach to a DNA match or untested relative

Use this recipe before you draft or send any message to a DNA match, a match's account manager, or a relative you want to test. It covers four things: who is allowed to make contact, the order in which to approach relatives by closeness, what a first message must name, and how to log replies and silence.

It does not cover the following, which have their own recipes:

- Selecting and investigating matches on one site: [MyHeritage steps 2–7](myheritage-dna-match-investigation.md#2-build-a-shortlist-without-losing-matches-behind-an-old-filter) and the [23andMe match worksheet](23andme-match-research.md).
- The ethics of unknown-parentage cases: [unknown parentage / WATO](unknown-parentage-wato.md).
- Consent before an AI processes or names a match: [AI for DNA research](ai-for-dna-research.md).
- Whether a placement is proven: [evidence/proof judgment](evidence-proof-judgment.md).

## Contents

- Common assistant failures this recipe prevents
- 1\. Clear the consent gate first
- 2\. Stage the approach by relationship closeness
- 3\. Write a first message the recipient can check
- 4\. Inviting an untested relative to test
- 5\. Log every attempt; record silence as silence
- Output

## Common assistant failures this recipe prevents

- Drafting or sending contact on its own initiative, or for a helper, without the tester's consent.
- Writing a message to a possible parent or half-sibling that announces the relationship ("you are my father").
- Sending a vague invitation to "learn more about the family" that never names the kit, site, cM or segment.
- Treating the account holder as the tester.
- Treating no reply as a refusal.

## 1. Clear the consent gate first

- If the user is helping someone else (a client, relative or adoptee), do not draft a message for sending until the tester has explicitly agreed to all of the following, and record each answer:
  - who makes the first contact (the helper or the tester);
  - which matches the helper may contact;
  - what may be disclosed: the case question, the adoptee's or NPE status, names, birth details and tree links.
- Require a written informed-consent agreement. It must state that the helper does not discuss the case with others, and does not contact matches, without the tester's permission. The reason: that contact may be the only one the tester ever gets with that person [S1]. Treat a first message as final: you cannot revise it later.
- If consent is missing or unclear, stop at the contact plan and a draft for the tester to review. Do not choose recipients yourself.

## 2. Stage the approach by relationship closeness

**Privacy gate:** <!-- privacy-gate: contact --> Every message in this step goes to a living person and can disclose the tester's case. A first message to a possible birth parent can disclose the tester's birth year. Clear step 1 and answer the privacy gate in `SKILL.md` before sending. If a spouse passes on a message, clear what the tester shares with both the spouse and the eventual recipient. Clear the tester's branch question and sender details for the surname project administrator and any member who would receive the invitation. A relay request about a public mtDNA result can disclose the sender's identity, the maternal-line question and the member's result to the administrator and any tester or kit manager who receives the invitation through the cleared channel. A discussion about who to tell can disclose the tester's finding and a living person's unexpected parentage to other affected relatives. Clear each participant and what they would hear before that discussion. A message on a second testing site can disclose the sender's identity, the testers' match details and the branch question to that site and the selected recipient. A sponsored-test relay shares the sender's identity, target-line question and proposed test with the project administrator and the tester or kit manager who receives the invitation.

When an unexpected close match appears, record what the tester wants to learn and what they feel comfortable sharing in a first message. Have the tester consider how they would handle questions, a late reply or silence [S58]. Keep the draft unsent until the tester is ready to make contact [S58] [S59].

If the tester already knows that a possible half-sibling's parent has just died, pause the first message and let the tester decide when to revisit it [S153]. In the meantime, review available records about the deceased parent.

Before sharing an unexpected parentage finding more widely, ask the directly affected relatives who already know the finding whom they want to tell and when [S95] [S96]. According to the webinar excerpt, Cowan raised the possibility that telling one relative could reach someone an affected person planned to tell later [S93†]. Discuss that risk with the affected relatives and let them decide the order. Clear each recipient and what they may hear before any wider disclosure.

Rank every planned recipient by how close the relationship is and how sensitive the case is. Then apply these tiers:

- **Distant cousins (second cousin or further, where the match is not itself evidence of the parentage question).**
  - With the tester's permission, a helper may write in the helper's own name.
  - Ask for something factual and limited, such as sharing a locked or missing tree ("I'm helping someone; could you please share your tree with us?").
  - Source: Eberle's practice in client cases [S4].
- **Possible birth parent, half-sibling or another immediate relative implicated in the question.**
  - The tester sends the message, not the helper. The helper only supports, for example by drafting the message and keeping the log. [S4]
  - Use a contact route the tester already has, the testing site's messaging, or a relative who agrees to pass the message on. Do not search for the recipient's address, phone number, email or online accounts (Living people, in `SKILL.md`).
  - Use a fill-in template that sets out facts only:
    - the sender is an adoptee (or describe the situation);
    - the sender has DNA tested and has these matches;
    - the sender was born in this place in this year;
    - if known and permitted, the birth mother's name.
  - Then ask for help. The letter must not state the conclusion. Leave the recipient to work it out and decide whether and how to reply. [S4]
  - Eberle credits this kind of model letter to a template a genetic genealogist published in 2017, and points to The DNA Geek blog [S4]. Leah Larkin published the template as *Letter to a Birth Parent* in 2017 [S22]. Read the published template before using it. Do not reconstruct it from memory.
- **First cousins, aunts, uncles and anyone in between.** Put them in the sensitive tier unless the tester decides otherwise. A close relative's reply can itself reveal the parentage answer.
- **A close relative does not reply.** Stop sending follow-ups. With the tester's permission, use Jones's alternative [S3]. Write instead to a second cousin on the same line. Ask only for a place, date or family connection. Keep the close match's identity and the parentage question private.
- **A previously responsive match goes quiet.** A participant reported that a 570 cM match initially discussed the connection and then stopped replying. Record the last exchange and any contact preference. If the person asked for no further contact, stop there. If the tester chooses to write again, Bardige recommended the following approach [S8]. Wait at least a year, then send a new sensitive-tier message, not a reminder.

Contacting a more distant relative is still contact. It needs the same consent and disclosure limits as step 1.

For a gap in an ancestral branch, propose predicted second or third cousins first among distant matches with equally useful leads to that branch [S132]. Keep the predicted relationship provisional until the pedigrees support it [S133].

When a ThruLines shortlist has one match per child of a proposed ancestor, draw the focal tester's and the selected matches' descent paths in a local diagram. Check those branches for existing matches one generation closer to the focal tester than the matches you first selected [S154]. Verify the descent before adding a match to the contact plan. Follow step 3 for any request to share results.

In a cleared first message to a possible birth parent, limit the tester's birth date to the year if that provides enough context [S49]. If the recipient volunteers the month and day, record the date privately as an attributed lead and note what the message disclosed. Compare the date with birth or adoption records already in the case file and consider where else the recipient could have learned it. Keep the relationship tentative pending independent corroboration [S50].

If several relevant kits or linked trees list the same manager, confirm that they point to the same account. With the tester's clearance, send one branch-specific question to the recurring manager [S39]. Apply each kit's disclosure limits to the details you include.

If two cleared MyHeritage recipients in the same tier are equally useful, check for last-visit dates on their match-linked member profiles in the user's account [S34 @2026-11-21]. If both dates are visible, put the more recent first. Leave willingness to reply unknown.

For two equally useful, cleared AncestryDNA recipients in the same tier, check the last active dates on their Ancestry member profiles if those profiles are already available from the match [S97 @2026-12-11] [S98 @2026-12-11]. If both dates are visible, put the more recent first. Leave willingness to reply unknown and log message readership only if confirmed.

If an AncestryDNA match appears inactive there and another message is allowed under this tier, check the tester's existing **DNA Matches** on MyHeritage [S108 @2026-12-12]. Use family details already visible on both sites to flag a possible match [S107 @2026-12-12]. Confirm the tester's identity with the [cross-site identity check](ancestry-dna-match-investigation.md#8-match-the-person-across-sites-before-using-segments). If you confirm the match, clear MyHeritage and the intended recipient before sending there. Use only cleared details from the MyHeritage kit pair. Apply the same follow-up limits across both sites.

When two close matches point to the same paternal family, ask a relative you can already reach which brothers were in that family [S17]. Keep the question to family structure and use the replies to build a candidate list. Agreement on a surname does not identify the father.

If a match has died and other matches cannot answer the branch question, ask a surviving spouse you can already reach whether they remember anyone the match had reconnected with on that line [S31]. If the spouse already has a way to reach that person, ask whether the spouse would pass on a cleared message. Follow the Living people rule in `SKILL.md` and leave private contact lists and details out of the request.

If you belong to a Y-DNA surname project and need to reach a member, ask the project administrator through your existing project channel to relay an invitation [S67]. Let the member decide whether to reply. Keep members' private contact details and kit results out of the request [S68].

If a public FamilyTreeDNA Group Project result shows an mtDNA haplogroup relevant to the question, use an existing project contact route to ask the administrator to forward a private invitation to the tester or kit manager [S123]. Clear the message for the administrator and the intended recipient. Include only the cleared details needed to identify the public result and leave private contact details and unpublished kit results with the project [S68]. Let the tester or kit manager decide whether to reply.

A FamilyTreeDNA Group Project member with documented descent on the target line can supply a missing comparison regardless of whether they appear in the focal tester's match list [S150]. If the member still needs Big Y-700 or mtFull Sequence and the user has authorized funding, ask the project administrator through the existing project channel to relay a private offer to cover the needed test [S150]. Follow step 4 to check whether the kit needs an add-on or an upgrade [S76]. Leave private contact details and unpublished results with the project [S68].

## 3. Write a first message the recipient can check

**Privacy gate:** <!-- privacy-gate: contact, publish, link --> The message names kits, shared DNA and possibly a tree with living relatives in it; answer the privacy gate in `SKILL.md` before sending it or the tree link. An email subject may disclose the matching tester's kit name and testing company to the recipient or kit manager and anyone who can see their email previews. The email providers also handle the sender's address, the match contact's address and any DNA details in the message. The same gate covers historical record excerpts sent to the match that could identify living descendants. A cross-site message can take the tester's FamilyTreeDNA match details to MyHeritage and to the recipient shown there. A photo inquiry shares the sender's connection and the named ancestor with the match through the cleared channel. An offer of branch research can disclose the tested relative's kit label and the branch hypothesis to Ancestry and the match or kit manager. An ancestor-entry request shares the tester's line of inquiry with the match or kit manager through the cleared channel. Any resulting entry sends the match's lineage and ancestor details to FamilyTreeDNA. Leave that disclosure to the match after they check who can see the entry. An mtDNA pedigree question shares the sender's identity and the tester's maternal-line question with the match or kit manager and the cleared messaging service. A private reply can share the match's maternal pedigree with the sender through that service. A descent summary can disclose family relationships on both testers' lines to the match or kit manager through the messaging channel. A match-list lookup request shares the focal tester's kit label and branch question with the recipient through the cleared channel. Clear use of that label at the recipient's testing service and any private reply about whether the two testers match. A 23andMe message shares the sender's identity and any included kit or family details with 23andMe and the selected match. A MyHeritage message shares the sender's identity and any included kit details, relationship estimate and branch clue with MyHeritage and the selected match or kit manager. A Smart Match message shares the sender's identity and any included family details or branch question with MyHeritage and the selected tree manager. Clear the subject for anyone who may see it in a notification preview. A WikiTree DNA Ancestors link shares the tester's profile address with the match or kit manager and the messaging service. It can expose details about living relatives to the recipient. Clear the linked view as well as the message. Clear the match-visible sender address for the match or kit manager and both email providers before using it. A surname or maternal-line inquiry can share an ancestor's name or historical locality with the match or kit manager and the messaging service. Clear any tester haplogroup the message could reveal through an Ancient Connections detail. A first message can share the kit's test type, reported ancestral clues, a shared segment or a tester's haplogroup with the match or kit manager and the messaging service. A pedigree extract can also disclose living relatives' relationships to those recipients. Clear the fields and the extract before sending. A question about the branch connecting other matches can disclose the tester's birth-family research to the recipient and the messaging service. A private reply can disclose other testers' relationships to the sender through that service.

Address the message so that it works whether the recipient is the tester or someone managing the kit. Rossi manages several kits and warns against assuming that the reader is the matching tester, or that you are matching their own kit [S5]. Include:

1. Who you are, whose kit you are writing about (your own or one you manage), and what the research is for.
2. The exact kit pair: your managed kit's name, and their kit name or username.
3. The site where the two kits match. Testers may have uploaded to several sites [S5].
4. Shared cM and the longest segment, copied from that site's display for that pair [S5]. If a value is not displayed, leave it out. Never estimate it.
5. One hypothesis, if you have one, such as a surname or town you saw in their tree [S5]. Label it as a hypothesis and keep it to a single sentence.
6. A link to your online tree, if one exists. Do not write out the whole tree [S5].
7. One specific question.

In a FamilyTreeDNA first message, name the specific test whose Matches list shows the kit pair [S163 @2026-12-12] [S100 @2026-12-12]. If you write on someone else's behalf, use that tester's cleared name as it appears on the kit. Give the sender's name separately in the introduction.

After the tester saves an authorized WikiTree test entry with **Add Test**, check for the example message with their **DNA Ancestors** link [S139 @2026-12-12]. If it appears, copy it into the local draft and tailor it to the cleared match and the one branch question. Share the DNA Ancestors link only after checking that the recipient can open it with their existing access and that the visible details stay within the cleared disclosure [S140 @2026-12-12].

For a cleared email, put the match's name as displayed on the test and the testing company in the subject if both are cleared for that field [S82]. Use a neutral subject when either detail is outside the cleared disclosure.

Keep it short. The aim is that the recipient does not have to move from website to website to find the match, and has enough to form their own hypothesis [S5]. Some testers care only about ethnicity results and may have no genealogical information [S5], so make the question answerable without genealogical knowledge.

When you have a documented line from the match to a proposed shared ancestor, explain the match's line in family terms the recipient can recognize and keep the tester's line brief [S104] [S105]. Use only details cleared for that recipient. Use the same framing in a request to share results after the match replies.

If a cleared FamilyTreeDNA first message needs a pedigree and the recipient has no usable tree link, name the tester's earliest documented ancestor on the relevant line and give the known locality. Include a short redacted extract of that direct line in the message body [S163]. Omit other branches and living relatives' identifying details.

Check the match's linked tree for signs that someone other than the tester runs the kit, sometimes the family's genealogist [S9]. If so, write to that person. In the sensitive tier, the tester decides first whether that person may be contacted (step 1).

To message a MyHeritage match, use **Contact** on the match card [S25 @2026-12-12] or at the top of **Review DNA Match** [S26 @2026-12-12]. If you start from a weekly **DNA Matches** email, use the match's **Contact** button there [S126 @2026-12-12] [S26 @2026-12-12]. For a managed kit, you can contact the kit manager or, if the match has their own MyHeritage account, the match [S26 @2026-12-12]. Confirm the sending account and cleared recipient in the MyHeritage message composer before sending there [S127 @2026-12-12].

For a first message from a MyHeritage Smart Match™, use **Contact** on the match when the option is available and the tree manager is the cleared recipient [S142 @2026-12-12] [S143 @2026-12-12]. If you switch from desktop to the MyHeritage app, reopen the DNA Match or Smart Match™ conversation in **Inbox** and send any cleared reply in the existing thread [S141 @2026-12-12] [S142 @2026-12-12].

For a MyHeritage first message, use a short subject naming the ancestor or branch if cleared for that field [S127 @2026-12-12]. If MyHeritage displays a relationship range for the kit pair and that detail is cleared, give the range in the body as a site estimate [S127 @2026-12-12] [S128 @2026-12-12]. If an existing AutoClusters result groups the match with several testers whose branch you know, use that branch as the one hypothesis [S127 @2026-12-12] [S129 @2026-12-12]. Keep other cluster members' names and DNA details private. Ask one question about a missing fact on that line, such as the named ancestor's place of origin before emigrating [S127 @2026-12-12].

In the user's MyHeritage account, check the match card and, for a managed kit, the **Contact** menu for a bracketed transliteration of the cleared recipient's name. For a cleared tree manager, check the linked-tree manager's name on the card. If the selected person's given name is transliterated, use it in the greeting [S40 @2026-11-22]. Keep the exact kit labels in the kit pair.

MyHeritage lets a collaborator contact matches for a shared kit after accepting the invitation [S36 @2026-11-21]. If the collaborator is cleared to write under steps 1 and 2, have them select the shared kit in the DNA Matches kit selector and send the message in their own name [S35 @2026-11-21]. Confirm the kit and recipient in the collaborator's account before sending.

To message a cleared 23andMe match, open their entry in **DNA Relatives** and use the message option below the profile name if it appears [S113 @2026-12-12] [S120 @2026-12-12]. Confirm the sending profile and recipient in the tester's account. Reserve connection requests for a separately cleared comparison.

If **Email** is already visible on a FamilyTreeDNA **Match Profile Card** [S100 @2026-12-12], use the address the match provided only after clearing the recipient and email channel [S115 @2026-12-12]. For a managed kit, establish who receives the email before sending.

Genera’s **Busca Parentes** is optional and compares DNA segments among testers who opt in. Before checking an existing match in an authorized view, confirm with the tester that the feature is available for their kit and that they already participate. Leave the check pending if availability, participation or access is unclear. Apply steps 1 and 2 separately to any outreach. [S166 @2026-12-22]

**Privacy gate:** <!-- privacy-gate: contact --> Before sending, clear the sender and recipient email addresses, subject and every identifying detail in the body, including any kit labels, shared DNA values and family details, for the verified Genera match at that address and both email providers. Clear the subject for anyone who may see it in a notification preview. Apply the sender limits in step 2, require the tester’s written consent for the sender, recipient and disclosure under step 1, and separately obtain any required permission from living people whose identifying details would be shared. Require the user’s specific approval of the exact message before sending; a helper must not send a sensitive-tier first message. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

A Genera match may make a contact email available. Verify in the authorized view that the intended match supplied the exact address. Keep the draft local if the address, recipient, email channel or permissions are unclear. After completing steps 1 and 2, the approved sender may send the cleared message to the verified address only with the user’s specific approval of the exact message. [S167 @2026-12-22]

For a cleared Family Finder email, send from the address the recipient can see for the sending kit only if the sender controls that mailbox and the address is cleared for this message [S144 @2026-12-12] [S145 @2026-12-12]. If those conditions are unmet, use another cleared route. Give the cleared kit pair so the recipient can check the match.

If a cleared Family Finder match's tree is missing or gives no lead for a shared surname, use the surname to frame the first message's one question. If you have a candidate ancestor, give their cleared name, place and period and ask if the match recognizes that person [S151]. If the surname is all you have, ask which ancestor of theirs bore it [S151].

When you lack a specific ancestor to ask about and both FamilyTreeDNA profiles report the same ancestral place or surname, use one cleared overlap to ask which ancestor connects the match to that place or name [S163 @2026-12-12] [S100 @2026-12-12]. Treat the profile detail as self-reported and leave the shared ancestor unresolved.

If the branch question turns on a specific autosomal segment, mention that cleared segment from the two kits' Family Finder Chromosome Browser comparison [S163 @2026-12-12] [S164 @2026-12-12]. For a question about a direct paternal or maternal line, mention the relevant cleared Y-DNA or mtDNA haplogroup if it is already visible [S163 @2026-12-12] [S100 @2026-12-12]. Keep the source of any autosomal match open.

If a FamilyTreeDNA match already links to a MyHeritage tree, check the linked tree for a MyHeritage messaging option in the user's account [S37 @2026-11-21]. Treat a site-owner contact option as a route to the owner [S38 @2026-11-21]. Use MyHeritage messaging only if the recipient and channel are cleared. Otherwise use another cleared route if available. Name FamilyTreeDNA as the site where the kits match.

Do not make the one question a request for access to the recipient's test results. Ask for that only after they have replied. Legacy Tree lists results access among useful requests to a genetic cousin [S6]. This governs what a message asks; a site's own connection or sharing request, such as 23andMe's, follows that site's recipe.

Ask a question the recipient can answer from their records. Milgrom reports that questions to Iberian matches about Jewish lineage drew no replies. After she asked whether their family records reached the 1400s or 1500s, some matches could answer [S10]. Ask about a person, place or period without assigning an ancestry to the recipient. Milgrom sent short versions in English and Spanish; choose languages the recipient is likely to use [S10].

If the relevant **Earliest Known Ancestor** field is blank for a cleared FamilyTreeDNA match, use the first message's one question to ask whether they would add the earliest ancestor they have documented on that direct line [S101]. Compare any name, dates and place they report with records for that line. Keep the connection open until the pedigrees support it.

FamilyTreeDNA has separate direct paternal and direct maternal fields under **Earliest Known Ancestors** in **Account Settings → Genealogy** [S102 @2026-12-11]. Tell the recipient that FamilyTreeDNA may share the ancestor's name, dates and place with their other matches [S103 @2026-12-11].

When investigating an unknown direct maternal ancestor, check **Maternal Earliest Known Ancestor** and **Family Tree** availability for matches at genetic distance 0 in the authorized FamilyTreeDNA kit's **mtDNA Matches → Coding Region** detail view [S138 @2026-12-12].

Prioritize exact full-sequence matches with neither a reported maternal ancestor nor an accessible maternal pedigree for outreach about the missing line [S137]. Ask the cleared mtDNA match or kit manager to reply privately with the earliest ancestor they have documented on their direct maternal line [S137]. Make that the first message's one question.

When a cleared mtDNA match lists a man as their earliest maternal ancestor, ask the match or kit manager privately to recheck the direct maternal line [S146] [S147]. If their accessible tree shows a continuous line through mothers, name the earliest woman shown on that line and ask whether she is the earliest maternal ancestor they have documented [S146]. Use that as the one question and keep the proposed correction tentative until the line is supported.

If a cleared mtDNA match has no usable tree and you know a historical locality for the tester's direct maternal line, give that locality and ask whether the match's direct maternal line reaches the same place [S146]. Use that as the one question when it would narrow the search and step 2 still permits contact.

In that mtDNA message, mention one cleared historical detail from FamilyTreeDNA's mtDNA Discover **Ancient Connections** report if a relevant entry is available [S146 @2026-12-12] [S148 @2026-12-12]. Keep it separate from the evidence for the proposed family locality.

If an [AncestryDNA branch comparison](ancestry-dna-match-investigation.md#4-put-the-branch-code-first-make-the-dots-readable) leaves a small group of distant matches for the branch under study, use that group to propose recipients to the tester. Ask each cleared match one question about a specific ancestor or family link that could connect their branch to the others [S55]. Keep the other matches' names and DNA details private.

When a cleared tester descends from a candidate family in the target place and period and you have yet to establish a match, ask them to check their own DNA match list for the focal tester's cleared kit label and for surnames from the associated family lines, including known spelling variants [S106]. Make that the one question and leave the kit pair and shared DNA values out until observed. Ask for a private reply limited to which of those searches turned up a hit. Use surname hits to choose lines to check and leave the proposed connection open if the searches find none.

When a birth-family search narrows to a promising match and step 2 permits the question, ask whether the cleared match can describe the ancestral line that connects them to other matches on the branch [S162]. Ask for a branch or a deceased common ancestor and keep other testers' names, kit details and screenshots out of the exchange. Record the answer as the match's account and use it to test the pedigree.

In a first message offering research to an AncestryDNA match, name the tested relative whose kit matches if that detail is cleared and describe the branch suggested by shared matches as a hypothesis [S94]. Use the one question to ask whether the match wants the findings. According to the webinar excerpt, Cowan suggests leaving that choice to the recipient [S93†]. Keep sensitive findings out of the first message [S59]. Wait for an affirmative reply before clearing any further disclosure.

When all documented same-surname Y-STR matches descend through one branch, ask a cleared same-surname Y-STR match with no usable genealogy how far back he has traced his direct paternal line [S69]. Compare the reported father-to-son path with the documented branch. Keep a second branch tentative until records establish where the match's line fits [S69] [S70].

When searching for an unknown close relative without known relatives to help place matches, check whether the tester already matches someone and both of that person's parents. If so, ask the cleared match what they know about their ancestral origins on each side of the family [S54]. Keep the parents' match details private. Record the reply as an attributed lead for investigating possible endogamy and leave the relationship unresolved.

If the paper trail breaks at a migration or displacement, ask a match in a likely branch what their family kept from the missing place or period, such as letters, photographs, family Bible entries, military keepsakes or oral histories [S28] [S30]. If you have a regional cluster, use it to choose which branches to ask. Keep the gap open until you have evidence for the missing link.

When looking for a photograph of a named ancestor, check the relevant tested grandparent's match list if its use is authorized [S79]. If the same match shares substantially more cM with the grandparent than with the focal tester on the same reporting basis, keep the match on the shortlist even when the focal tester's shared cM is low [S78]. When the documented branch fits, ask the cleared match whether they have a photograph of the named ancestor. Keep the grandparent's DNA details private.

For the most sensitive tier, step 2 limits what you may say, and those limits override this list. Leave out any kit or cM detail that would itself tell the recipient how they are related to the tester.

For an unexpected close match, consult Right to Know's outreach advice and sample letters when drafting the first message [S121] [S122]. Use the examples to structure a brief introduction and one question. Apply step 2's disclosure limits to the draft and leave other matches' names and screenshots out of it.

If the tester already knows of a possible half-sibling, acknowledge that the recipient may know nothing about the tester and give a brief introduction before asking for help [S24]. Keep the suspected relationship out of the subject line and the message.

If records point to a possible connection through enslavement, offer the match the relevant historical records in place of the checklist question and say explicitly that you expect no reply or information in return [S15] [S16]. Leave ancestry estimates out of the outreach decision. Send cleared excerpts if the match accepts the offer.

Use the match's own terms for their identity when those details are relevant [S64] [S65]. Keep historical census labels within attributed quotations or record excerpts [S64]. When discussing enslavement, use *enslaver* and describe the ancestor as an *enslaved person* or *formerly enslaved*, according to the period the message discusses [S64] [S66].

### After a match replies

**Privacy gate:** <!-- privacy-gate: contact --> An introduction or question to a witness can disclose the tester's case and identifying details about living relatives to the match, kit manager, or anyone they involve. Questions about identity or terms for ancestors go privately to the match. A Y-DNA follow-up discloses the tester's branch question to the match and may invite the match to disclose their own test source and haplogroup to the sender. A surname inquiry can also prompt a reply about a relative's testing status. Answer the privacy gate in `SKILL.md` for each recipient and what that person will see. Asking about a spouse discloses the sender's paternal-line question to the match through the cleared channel and may elicit living relatives' relationship details in a private reply.

If the message needs wording for the match's identity or their ancestors and their preference is unclear, ask the match privately which terms they prefer and use their answer in later correspondence [S64] [S65].

Before proposing joint research, ask which branches the match wants to explore, such as a maternal or paternal line or a particular Black or white family branch [S64]. Use the answer to find a shared question or a narrower way to collaborate.

When indirect research leaves a family relationship unclear, ask the cleared match how they understand that particular relationship [S64]. Keep the question open and log the explanation as the match's account.

If a match reports a birth surname that is common in the community and also appears in the tester's tree, ask where that ancestor came from and who their parents were [S63]. Use the answers to test the possible connection in records.

Family Finder match lists omit Y-DNA haplogroups derived from third-party transfer files even when the tester can see an assignment in their own account [S72 @2026-12-11]. Eligible AncestryDNA and 23andMe files with usable Y markers can yield a broad assignment [S73 @2026-12-11].

If a cleared male Family Finder match could belong to the target surname line and has a blank Y-DNA haplogroup field, ask where he tested and whether he is willing to share any Y-DNA haplogroup he received [S71]. Compare any label with the target line using the [FamilyTreeDNA haplogroup comparison](ftdna-practical-dna-workflows.md#8-preserve-the-inputs-and-reference-in-a-two-label-comparison). If the labels are compatible and the paternal pedigree could fit, ask about his direct paternal line and whether he would take a dedicated Y-DNA test [S71]. Leave the candidate open if the label remains unknown.

When a Family Finder **Name** or **Ancestral Surname** search [S83 @2026-12-11] turns up a female match who carries or lists the target surname, keep her as a lead to a possible Y-DNA tester. Use the same approach when a female 23andMe DNA Relatives match lists the surname on her profile [S84 @2026-12-11]. For a match with a different surname who lists the target name, check any available tree to place it. Ask the cleared match whether a father, brother, uncle or cousin on that branch has taken a Y-DNA test or might consider one [S82 @2026-12-11]. Keep private contact details and individual kit results out of the inquiry. Verify the candidate's father-to-son path from the target ancestor before staging a test invitation.

If a Family Finder match says the target surname is their married name, ask the cleared match whether their spouse descends through the paternal line in question and might consider testing [S144]. Treat the surname as a lead. Leave contact details with the match and verify the spouse's father-to-son path from the target ancestor before staging a separate invitation.

**Privacy gate:** <!-- privacy-gate: contact --> A request for AncestryDNA access shares the focal tester's branch question with the match. An invitation can expose that match's results and living matches' identities and shared DNA to the invited account. Answer the privacy gate in `SKILL.md` before sending the request and again for the proposed access before accepting an invitation.

If an AncestryDNA match who has replied descends from an ancestor relevant to the question, ask whether they would share their existing results when you need their match list for the comparison. Explain which ancestral question the list would help answer [S87]. Ask for a narrower comparison if it will suffice.

Include Ancestry's [Sharing AncestryDNA Results](https://redir.ancestry.help/hc/en-us/articles/53954784141075-Sharing-AncestryDNA-Results) help page in the request [S88 @2026-12-11]. Ask for **Viewer** for read-only access. Explain that this role gives access to the full results, including the match list [S89 @2026-12-11]. Reserve **Collaborator** for work the tester has agreed requires edits [S88 @2026-12-11].

If a second-cousin match is on the line you need, ask whether the match would arrange an introduction, with the relative's agreement, to their parent or that parent's sibling on that line [S23]. If a kit manager knows the relevant branch, ask whether they can pass an invitation through a relative they already know [S27]. Reassess the disclosure tier for each new recipient.

If a match's parent may have known the tester's mother, ask whether that parent would be willing to describe what they remember and how they knew her [S29]. Use the recollection as an attributed lead when evaluating candidate relationships.

If a match can name a grandparent but cannot place a collateral branch, ask the match to put a narrow question to a willing parent who knows the family. Ask whether the grandparent had a sibling with the given name and where that sibling's children fit in the branch [S41]. Log who supplied the answer and include only cleared details about living people.

If a match is reluctant to ask their parent about an adoption and the parent's sibling already knows about it, ask whether that sibling would be willing to share what they remember [S42]. Keep the invitation within the disclosure cleared for that sibling.

When a birth-parent hypothesis turns on place and time, ask where the match's parent lived or served during the relevant period [S43] [S44]. Compare the reply with the dates and places already recorded for the tester's branch. If a relative may remember the tester's parent's partner, ask about the relevant year before bringing up a nickname the family recalls [S45]. Keep agreements and discrepancies as attributed leads for the record search.

If a distant match cannot identify the person but names an ancestral region, record the region as an attributed locality lead for that branch [S44]. Use the ancestral region to narrow the historical record search.

**Privacy gate:** <!-- privacy-gate: contact, publish --> A photo can show living people and would reach the match and the relative who sees it. A birth surname sent to the match may reveal a living person's name change or adoption. Answer the privacy gate in `SKILL.md` before either disclosure, including any onward sharing of the photo. A photo or story sent to prompt a recollection can also disclose living relatives' likenesses or family details to the match and the messaging service. Clear this sharing for those recipients too.

Ask the match whether an older relative who may have known the person would be willing to look at the photograph. After clearing the photo for both recipients, share it through the match and ask who the relative recognizes without suggesting an identity [S18] [S19]. Log any recognition as that relative's attributed claim. Never use facial resemblance as identity evidence.

Once the match is exchanging family history, share one cleared photo, story or anecdote about the ancestor or event under study and ask what the match remembers or was told [S163]. Record whether the answer comes from memory or from someone else’s telling. Record any recognition as the viewer's attributed claim. Exclude facial resemblance from identity evidence.

When following up on an unexpected match, share a birth surname of the tester's parent if the parent later used another surname and the disclosure is cleared. Ask whether the match recognizes the birth surname from their family's papers [S20]. Treat a mention as a lead to check before assigning a relationship.

## 4. Inviting an untested relative to test

- **Privacy gate:** <!-- privacy-gate: contact, publish --> The invitation, and any tree snapshot or family photos sent with it, reach a living person and may show other living relatives; answer the privacy gate in `SKILL.md` first.
- **Channel and identity.** Reach the relative through a route the tester already has, or through a relative who knows them and agrees to pass the message on. Do not search for their email address, phone number or social-media accounts. Write from an identity the recipient can look up and confirm is real; when the route is email or social media, the presenter prefers social media for that reason. Do not cold call or send unsolicited postal letters: strangers' contact raises scam worries, and the recipient has to trust that you are real before you can persuade them to test [S2].
- **Say what the test would resolve.** Name the specific question, such as which ancestor or which brick wall, and why the answer is good for the recipient. "If you can DNA test, we can learn so much more about the family" is the vague form the presenter criticises [S2].
- **Help them recognise the connection.** Offer a tree snapshot, or photos of relatives you share or of their own family. Second cousins of a grandparent may still know people you know. [S2] The presenter warns to be careful with attachments [S2]. Since the barrier at this point is scam suspicion, put the snapshot in the message body or send a tree link rather than an unsolicited file.
- **Privacy.** If asked, describe the privacy risks plainly. Do not sugarcoat them or lie [S2]. Do not assert any company's current privacy terms unless you have checked them.
- **Kits.** If the user is supplying kits, say up front that the recipient will not pay. The presenter treats a prepaid kit as removing a major barrier [S2].

**Privacy gate:** <!-- privacy-gate: contact --> The consent discussion shares the proposed uses of the relative's results with them. Their testing preferences and permissions go privately to the researcher through the cleared channel. Answer the privacy gate in `SKILL.md` before asking.

Before asking the relative to commit to testing, ask separately whether they want to receive their results, hear about unexpected findings, and manage their own kit [S124]. Record each answer. Agreement to take the test leaves these choices open.

Use the sample informed-consent questions reproduced by American Ancestors to prepare a form for this test [S125]. In the same conversation, walk through possible results with the relative and write down each use they authorize. Keep the signed form in the local case file [S124].

If the relative expressly declines after discussing the pros and cons of testing, log the decline locally and close the invitation. Leave any reopening to the relative. Record silence as a dated no-response entry under step 5. [S53]

**Privacy gate:** <!-- privacy-gate: contact --> An ancient-ancestry invitation shares the sender's identity and the tester's family question with the relative through the cleared channel. Answer the privacy gate in `SKILL.md` before sending.

If a hesitant relative is interested in ancient ancestry and open to discussing testing, lead the invitation with that interest [S109]. State the family question the proposed test could also help answer. Leave the choice to the relative.

For a relative curious about Neanderthal ancestry, consider 23andMe's **Neanderthal Ancestry** report [S110 @2026-12-12]. For a relative interested in the origins of a direct maternal or paternal line, consider FamilyTreeDNA's mtFull Sequence or Y-DNA tests for the corresponding haplogroup [S111 @2026-12-12]. Choose a test that can make the genealogical comparison you are proposing.

**Privacy gate:** <!-- privacy-gate: link, contact --> A Discover report link in an invitation can disclose the tested person's Y-DNA haplogroup to the invited relative through the messaging channel. The invitation also shares the sender's identity and the branch question. Answer the privacy gate in `SKILL.md` for the report and the message before sending.

When the tested person has cleared sharing their Y-DNA haplogroup with this relative, open the invitation with a public FamilyTreeDNA Discover report for that haplogroup [S90 @2026-12-11] [S92 @2026-12-11]. Use the **Share Page** link if the report offers it [S91 @2026-12-11]. Open the link signed out and check what the relative will see. Send the verified public report link privately through the cleared channel. Ask whether the relative would consider a Y-DNA test and say what their result could help answer. Leave kit identifiers, match details and screenshots from signed-in reports out of the invitation.

**Privacy gate:** <!-- privacy-gate: contact, publish --> A lineage test inquiry discloses the sender's identity, connection to the named ancestor, and any reply address to the living candidate through the cleared channel. On WikiTree, the service and the named profile manager receive the message. A tree link can disclose details about living relatives to the candidate. An mtDNA invitation shares the focal tester's maternal-line question with the autosomal match and can prompt a private reply about the match's mtDNA testing status. A referral request shares the sender's identity and paternal-line question with the other researcher through the cleared channel. A request to relay an autosomal test invitation shares the sender's identity and the focal tester's branch question with the match through the cleared channel and with any relative who receives the invitation. A Big Y-700 upgrade invitation can disclose the sender's identity, the focal tester's match details and the branch question to the match or kit manager and the messaging service. An invitation to upgrade an STR panel also shares the kits' current comparison level with those recipients. Answer the privacy gate in `SKILL.md` before sending. A Family Finder invitation to add or upgrade a Y-DNA test can share both testers' kit names and cleared descent details with the match or kit manager and the messaging service. An autosomal test invitation shares the sender's identity and the focal tester's branch question with the cousin and the messaging service. A private haplogroup request shares the focal tester's branch question with the relative. A reply can share the relative's Y-DNA or mtDNA label with the sender. Clear both disclosures for the messaging service. An offer to cover Family Finder shares the sender's identity and the autosomal comparison question with the relative and the messaging service. A sponsored lineage-test offer shares the sender's identity, branch question and proposed access with the relative and the messaging service. A maternal-line referral question shares the sender's identity and branch question with the cousin and the messaging service. The cousin's reply may identify living relatives to the sender through that service.

If the tester already has the lineage candidate's WikiTree profile as a contact route, check for the private-message envelope by the profile manager's name [S74 @2026-12-11] [S75 @2026-12-11]. Use the envelope to send the test invitation or ask which test the candidate took only if the listed manager is the cleared recipient. Keep the inquiry out of public comments.

Start with the oldest living generation on the branch under study. Invite cleared relatives from that generation to take an autosomal test. Include siblings of the relevant grandparent or parent when they belong to the generation you are recruiting [S60] [S61].

To recover more of a named ancestor's autosomal segments, invite additional cleared cousins with documented descent from that ancestor, including cousins whose only existing result is mtDNA [S146] [S149].

If targeted autosomal testing still yields few useful matches, ask a cleared match to relay a test invitation to an older relative or to relatives who represent different branches of the match's tree [S119]. Clear the invitation for each relative and have the match use a route they already have.

If the user can fund only some lineage tests, offer to cover a Y-DNA or mtDNA test for a cleared relative whose documented direct paternal or maternal line supplies a missing comparison [S71].

In a sponsored lineage-test offer, state whether the authorized funding covers the test, kit delivery and return postage [S159 @2026-12-12]. Explain that the FamilyTreeDNA kit goes in the relative's name [S161 @2026-12-12] and that they decide who may manage it or see their results [S159 @2026-12-12]. If you need access, name the specific result and who would see it. Ask for that permission separately after the relative agrees to test.

When arranging a sponsored FamilyTreeDNA lineage test, identify what an autosomal comparison would answer and check for a suitable existing result. If the comparison needs a new result and the user has authorized the cost, offer to cover Family Finder as a separate choice for the cleared relative [S155 @2026-12-12]. If you have authorized access to both sets of results, check whether a Y-DNA or mtDNA match also appears in the relative's Family Finder match list [S155 @2026-12-12] [S156 @2026-12-12].

When looking for an mtDNA tester among autosomal matches, check the maternal haplogroup on authorized 23andMe **DNA Relatives** profiles where it is already visible through ancestry settings or existing report sharing [S113 @2026-12-12]. In **Family Finder**, a displayed mtDNA haplogroup comes from separate mtDNA testing [S83 @2026-12-12].

Use a shared mtDNA haplogroup or root haplogroup to shortlist matches whose direct maternal lines could answer the question [S112]. The shared label can predate the pedigrees by thousands of years [S114]. Check what test produced the label. If the needed full-sequence result is missing, ask the cleared match whether they would take mtFull Sequence [S112].

For a cleared candidate with a documented direct maternal line, draft a short individual message naming the shared ancestor and the sender's connection to her. Ask whether the candidate has taken mtFull Sequence or another FamilyTreeDNA test [S74]. Explain what a full-sequence comparison could help both of you learn about the shared maternal line [S77]. If the user has authorized funding, offer to cover the test if needed and give a reply address the sender has cleared [S74].

When a cleared candidate's descent is still uncertain, name the proposed shared ancestor and give known birth and death dates to identify them. Explain what the comparison could help both of you learn and ask whether the candidate has already taken the relevant FamilyTreeDNA test [S82 @2026-12-11]. Describe the qualifying father-to-son path for Y-DNA or the path through mothers for mtDNA, which may end in a man or a woman [S85 @2026-12-11]. If funding is authorized, make the offer conditional on the required descent or wait until the path is documented [S82 @2026-12-11].

If a Relatives at RootsTech path from the target woman to a cousin runs through a man one or two generations before the cousin, use the displayed tree path as a lead [S160 @2026-12-12]. Identify the last woman before that man. Ask the cleared cousin whether any of her living children or later descendants through an unbroken maternal line might be willing to test [S159 @2026-12-12] [S147 @2026-12-12]. Leave private contact details with the cousin. Verify the candidate's maternal path before staging a separate invitation.

If a cleared relative with the documented descent path confirms they have already taken the relevant Y-DNA or mtDNA test, ask whether they would share just their haplogroup privately when the label is enough for the next comparison [S146]. Leave the choice to the relative.

If research on the proposed ancestor's sons turns up someone working on the same branches, ask the cleared researcher whether they know a relative on the direct paternal line who might be willing to take a Y-DNA test [S116]. Leave the candidate's contact details with the researcher. Verify the father-to-son path and clear any invitation separately.

When a proposed son's branch lacks a suitable Big Y result, check **Y-37** in the focal FamilyTreeDNA kit's Y-DNA matches even after that kit has been upgraded to Big Y-700 [S130 @2026-12-12] [S131 @2026-12-12]. Use the STR match as a lead and verify the candidate's father-to-son path to the proposed son [S130 @2026-12-12]. If the path is documented and the comparison still needs a Big Y-700 result from that match, ask the cleared match whether they would upgrade their existing kit to Big Y-700 [S130 @2026-12-12] [S76 @2026-12-12].

If you need to refine a Y-37 match and only one of the two FamilyTreeDNA kits has Y-111 results [S131 @2026-12-12], ask the cleared lower-panel match or kit manager whether the tester would consider an eligible Y-111 upgrade [S163 @2026-12-12] [S76 @2026-12-12]. Explain which paternal-line question the added STR comparison could help answer [S165 @2026-12-12]. Leave the number of matches after an upgrade open.

When the paternal comparison needs Big Y-700 and a cleared FamilyTreeDNA Y-STR match has an eligible kit [S76 @2026-12-12], name the STR marker level at which the two kits match [S131 @2026-12-12]. Explain which branch question the additional SNP results could help answer, and ask whether the match or kit manager would agree to the upgrade [S157 @2026-12-12] [S158 @2026-12-12]. State any authorized offer to cover the cost. Apply step 2 before considering a follow-up.

For a cleared Family Finder match with a documented path on the target paternal line, give the proposed connection in a few cleared lines and state the gap the Y-DNA comparison could address [S144 @2026-12-12]. Ask the match or kit manager whether the tester would take the specific Y-DNA test needed for the comparison. Have them check **Add-Ons & Upgrades** on their existing kit for a Y-DNA add-on if they have no dedicated Y-DNA test, or a supported upgrade if their earlier Y-DNA test lacks the required resolution [S76 @2026-12-12]. Say how much the user has authorized you to offer toward the test [S144 @2026-12-12].

If a tree link would show the proposed connection, send a cleared tree link the candidate can open with their current access [S82].

If the candidate already has a FamilyTreeDNA kit and still needs mtFull Sequence, have them check **Add-Ons & Upgrades** on their kit before proposing a new order. Earlier mtDNA tests may qualify for an upgrade, and a different test may allow an mtDNA add-on. FamilyTreeDNA may still need a fresh sample [S76 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: contact, third-party-tool --> The relative would give their chosen delivery address privately to the sponsor. For a new kit, checkout sends the approved recipient name, delivery address and required contact details to FamilyTreeDNA, and the payer's payment details go to the checkout provider. Clear each disclosure in `SKILL.md` before the request or the order.

Once the relative agrees to a sponsored test, ask for their explicit permission for the sponsor to order or upgrade and pay [S82 @2026-12-11]. If a new kit will ship to the relative, ask them privately which delivery address they want to use. For a new kit, enter the approved recipient name and address at FamilyTreeDNA checkout [S86 @2026-12-11]. Stop at the order summary, or before any payment details if the site asks for them first. Have the payer check the exact test or upgrade, the recipient and the total including delivery on the checkout site, enter their own payment details and place the order. Once the permissions are clear, suggest that they do this promptly [S82 @2026-12-11].

When testing a distant parentage hypothesis, start with documented descendants who are the fewest generations from each candidate parent, as Southard advises [S56]. For a direct autosomal comparison, invite cleared descendants to test with the company where the focal tester already has results if its tools fit the branch question [S56] [S57] [S60]. Use the same rule for other branch invitations.

**Privacy gate:** <!-- privacy-gate: upload --> Each tester's biological sample and kit identifier go to the chosen company and its lab. Check who can see or match each tester's results and clear the privacy gate in `SKILL.md` for both testers before either submits a sample.

Compare another company's tools and tester pool against the branch question before proposing a change. If it fits the question better, propose testing both the focal tester and the relative in that database [S60] [S62]. If both agree, have each tester submit their own sample after the privacy gate is cleared.

Address privacy in the initial invitation draft with a short, plain-language note [S32].

If the relative raises a specific privacy concern, address it factually in plain language in the private draft and leave the testing choice with them. For a question about sample storage, check the storage options and current terms for the proposed test. Describe only what you can verify. [S168] [S169]

Before a relative decides whether to take an autosomal DNA test, explain in the invitation draft that matching can uncover previously unknown children or unexpected biological parentage [S52] [S53]. According to the community tip, the warning should cover the person testing and other relatives, including siblings, aunts and uncles [S51†].

Offer a cheek-swab kit when the relative says providing a saliva sample is a barrier and the kit supports the comparison you need [S45 @2026-11-22]. MyHeritage's collection instructions specify a cheek swab [S46 @2026-11-22].

If the user already has MyHeritage **Cousin Finder** results, filter them to the target branch and open **View relationship** to inspect the suggested path [S48 @2026-11-22]. Verify that path against records and confirm the person's testing status before treating them as an untested candidate. If the tester clears the recipient, stage a test invitation through a cleared route [S47 @2026-11-22]. Check whether **Contact** is available in the user's account [S48 @2026-11-22].

For a line from France, recruit testers among descendants of emigrants, such as Québécois or Acadian families, and expect few testers living in France [S11]. French law permits genetic examination of a person for medical or scientific-research purposes and for anti-doping, not for genealogy, and fines a person who requests one outside the legal conditions €3,750 (articles in force when checked on 2026-11-12) [S12], [S13]. Some people in France test anyway: a French law firm cited an estimate of three million in July 2026 [S14]. Do not read a lack of France-resident matches as evidence against a French origin.

**Privacy gate:** <!-- privacy-gate: contact --> The follow-up can disclose the focal tester's branch question to the relative whose DNA results you want to use. A results walkthrough shares the relative's genetic findings and any family implications with the relative through the agreed channel. Answer the privacy gate in `SKILL.md` before asking for access or discussing results.

Once the relative agrees to test, ask separately whether they would be willing to share access to the results [S60]. Leave that decision with the relative.

When a sponsored lineage test is complete and the relative has chosen to receive the results, offer to explain the cleared findings privately and what they mean for the target line [S159].

**Privacy gate:** <!-- privacy-gate: contact, publish --> A group invitation reaches the tester. Joining or posting may disclose the tester's identity, an unknown-parentage search or information about living relatives to the service and group members. Answer the privacy gate in `SKILL.md` for those destinations before inviting the tester or posting.

If shared matches point to a common ancestral line and a private descendants' group already exists, offer the tester an invitation and let them decide whether to join [S21]. With permission for that audience, ask the group for family-branch information and for volunteers to test. Keep candidate parents' names and individual DNA results out of the group post.

**Privacy gate:** <!-- privacy-gate: publish --> A Y-DNA recruitment notice shares the sender's approved identity and reply route and the tester's study question with the society or message board and its readers. Answer the privacy gate in `SKILL.md` for that audience before publishing.

When a Y-DNA surname study needs a comparison from a particular ancestral locality, draft an opt-in recruitment notice for the relevant surname society or a genealogy message board that accepts such notices [S80] [S81]. Name the historical locality, surname and relevant variants. Invite direct paternal descendants wherever they live to reply privately through a cleared route. Publish the notice only with the tester's approval. Keep membership lists and individual kit results private.

## 5. Log every attempt; record silence as silence

For each message, log the date, recipient, kit, site, channel, sender (tester or helper), the disclosure tier used, and the reply status.

When recruiting for several Y-DNA or mtDNA comparisons, add the target ancestor, test type and exact message sent to each cousin to the local log [S155].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Incoming message alerts can send notice of a living DNA match's message and any sender name or text in the alert to the account holder's email provider or push notification service. Anyone with access to the inbox or device previews may see the alert. Answer the privacy gate in `SKILL.md` before enabling delivery.

Enable immediate alerts for incoming match messages when the testing account offers them and the delivery route clears the gate [S134]. Check the site's inbox directly when a cleared message alert is unavailable or the account offers only alerts about new matches.

On 23andMe, check **Settings** in the profile menu for email notifications about messages from other users [S135 @2026-12-12]. For the MyHeritage mobile app, check the device's app notification settings for Inbox alerts [S136 @2026-12-12].

When an email announces a MyHeritage reply, open the conversation in the MyHeritage **Inbox** and record the reply from that thread [S126 @2026-12-12] [S25 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Saving a RootsTech contact associates the living relative's FamilySearch profile with the user's account at FamilySearch. Answer the privacy gate in `SKILL.md` before saving.

For a relative you've already messaged through Relatives at RootsTech, use **+ Contact** on their card when the option is available and the gate clears [S117 @2026-12-12] [S118 @2026-12-12]. Treat the event list as temporary and look for the existing private thread in **FamilySearch Chat** after the event [S118 @2026-12-12]. Keep the send date and reply status in the local log.

When a match supplies ancestral surnames or places in a reply, record those leads beside the match's kit in the local case log, with the reply date and who supplied them. Recheck those leads when new evidence changes the branch you are investigating [S97].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Saving a note beside a match sends reply details linked to a living match to the testing service. The note can also reach people with access to the kit's notes. Identify the readers and answer the privacy gate in `SKILL.md` before saving.

AncestryDNA kit invitees with access to the match list can read match notes [S99 @2026-12-11]. On FamilyTreeDNA, Group Project Administrators with Limited or Advanced Access can read notes on the kit's Match Profile Cards [S100 @2026-12-11]. On either site, after clearing that audience, save the attributed surnames and places beside the match for the next review [S97 @2026-12-11]. Keep the details in the local log if the note's audience or permissions are unclear.

**Privacy gate:** <!-- privacy-gate: export, publish --> Screenshots of match entries and trees name living testers: keep them on the user's device and delete them with the case files, as the privacy gate's Retention item says. Screenshots of existing messages can show living correspondents' names and relatives' details. Keep them on the user's device under the same retention rule. Posting about the case online publishes it; answer the privacy gate in `SKILL.md` first.

Before the first message to any match, and before posting about the case online, save dated screenshots of the match entry (kit names, shared cM, longest segment) and of any tree linked to the match. Keep them with the log. Matches may later make their profiles private or remove their trees [S7].

When an unexpected close match appears, make that local capture before deciding whether to reach out. Include dated screenshots of any existing messages relevant to the discovery [S121].

Record a missing reply as **no response as of [date]**, never as “refused” or “declined”. Jones describes a parentage search that narrowed to six brothers. More than a year after contact, the family had not replied [S3]. Leave the reason for the silence and the identity of the father unresolved. A contact log establishes only what was sent, received or expressly declined.

After an unanswered family-history question, keep a 23andMe match on the branch research list if the DNA or family clues you already have still bear on the question [S152]. Leave the match's reason for testing unknown.

Log whether the message was seen only if you can confirm it. In a reported MyHeritage case, a close match saw the outreach well after it was sent and then replied [S33].

Record a reply such as "no, I don't recognise those names" as **does not recognise**, never as "no connection". Bardige notes that this is the usual answer to a list of surnames and towns. It means only that the names are not in the recipient's documented tree, so it does not count against the hypothesis [S8].

## Output

Return:

- the recorded consent terms;
- a contact plan: recipients ordered by tier, who sends each message, and what each may disclose;
- one draft per tier, filled only with values actually observed;
- the attempt log;
- any open consent or disclosure question for the tester to decide.

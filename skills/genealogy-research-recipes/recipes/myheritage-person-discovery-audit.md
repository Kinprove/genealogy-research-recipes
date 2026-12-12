---
id: "myheritage-person-discovery-audit"
title: "Audit a MyHeritage Person Discovery before importing a branch"
summary: "Review the Smart Match and full roster behind a MyHeritage Person Discovery before adding the entire branch or choosing individual profiles."
kind: "platform"
scope: {"platforms":["MyHeritage"],"tasks":["Instant Discoveries","branch imports","bulk profile addition"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id":"MYHERITAGE-PERSON-DISCOVERY-AUDIT-01","text":"Treat the roster as a single import decision."}]
handoff: ["myheritage-profile-hint-extraction","myheritage-photo-tag-review-and-retrieval"]
checked: "2026-12-11"
checked_basis: "Read 2026-12-11"
capabilities: {"browse":["public source guides and the relevant material"],"local_script":[],"extensions":[],"data_transfer":["link"],"contact":[]}
router: {"section": "Genealogy websites and tree software", "group": "MyHeritage", "order": 501}
---

# Audit a MyHeritage Person Discovery before importing a branch

Use this before applying a Person Discovery or when auditing a branch already imported into a MyHeritage tree. Treat the roster as a single import decision.

## Review the proposed branch

In **Discoveries → Instant Discoveries**, open **View Discovery** on the Person Discovery. Compare the matched profile with your evidence. After confirming the underlying match, inspect each proposed person, relationship to the match and photo in the roster. Compare those relationships with your evidence before accepting the branch [S2 @2026-12-11] [S3 @2026-12-11].

According to the Knowledge Base excerpt, use Smart Matches if you want to choose individual additions [S1† @2026-12-11]. Follow the individual Smart Matches and stage only the evidence-supported people in your local research notes for review [S2 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: link --> Imported profiles, relationships, facts and any photos become linked in the destination MyHeritage tree. Check who is described and who can see the links there before applying the import.

Apply the whole Person Discovery only after clearing the checkpoint and confirming that every addition belongs in the destination tree. The add button writes the entire displayed roster [S3 @2026-12-11].

## Audit imports and correct mistakes

Follow the generated citations back to the contributing tree. Attribute the imported facts, events and photos to that tree and verify each against its underlying evidence. When an import omits details about someone living, leave the contents of the matching tree open. The import filters out those details [S2 @2026-12-11].

Use the temporary **NEW** labels to find and review the imported profiles. Treat their follow-on Smart Matches and Record Matches as leads. To correct an unwanted Person Discovery, remove the confirmed imported profiles individually with approval for those deletions. The import has no batch undo [S2 @2026-12-11] [S4 @2026-12-11].

If more Discoveries are missing immediately after an import, allow for recalculation. The help page gives a range from a few seconds to 24 hours [S4 @2026-12-11].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/myheritage-person-discovery-audit.md).

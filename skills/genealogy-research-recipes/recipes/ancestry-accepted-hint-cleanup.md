---
id: "ancestry-accepted-hint-cleanup"
title: "Repair an incorrectly accepted Ancestry hint"
summary: "Audit the facts, source, images and hint status after accepting an Ancestry hint for the wrong person."
kind: "platform"
scope: {"platforms": ["Ancestry"], "tasks": ["wrong accepted hint", "separate gallery copy"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "ANCESTRY-ACCEPTED-HINT-CLEANUP-01", "text": "Changing hint status alone leaves the attached evidence to be reviewed separately."}]
handoff: ["ancestry-record-search-recovery", "source-citation"]
checked: "2026-12-09"
checked_basis: "Checked 2026-12-09"
capabilities: {"browse": ["public collections and documentation"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool", "link"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Ancestry", "order": 350}
---

# Repair an incorrectly accepted Ancestry hint

## Separate the wrong facts from the source

According to the community author, remove the incorrect facts introduced by the wrong record first, then remove the mistaken source [S1† @2026-12-09]. Check each fact for independent support and keep the supported facts. Ancestry documents fact removal and source removal as separate operations [S2 @2026-12-09]. Note which facts and attachments you intend to change before using either control. Reopen the profile afterward and compare it with that list.

## Check for a separate image attachment

According to the community author, the matching record image disappeared after the source was removed, while a separately saved profile picture could still remain [S1† @2026-12-09]. Check the person’s Gallery for a separate copy. Ancestry distinguishes unlinking an image from the person from deleting it from the tree [S3 @2026-12-09]. If another profile needs the image, unlink it only from this person.

## Recheck the hint disposition

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The hint decision sends the person-to-record association and the researcher’s choice to Ancestry. If it concerns anyone who may be living, clear the gate in the skill before submitting the decision.

According to the community author, reopen the Hints tab, expand **Accepted** and open the affected hint in a separate tab [S1† @2026-12-09]. According to the same account, No rejected the match and Maybe left it open [S1† @2026-12-09]. If these controls appear in the researcher’s account, submit the hint decision after clearing the checkpoint. Reopen the list and check where it filed the hint. Changing hint status alone leaves the attached evidence to be reviewed separately.

When a will hint appears on the profile of a child named in the document, open the record and identify the testator. If the hint would add the parent’s will as the child’s own event, keep the record locator and decline the hint on the child’s profile [S4 @2026-12-12]. Use **No** or **Ignore** after clearing the checkpoint above [S5 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: link --> Saving the will sends the testator’s profile selection, the record association and any selected facts to Ancestry. Clear the gate in the skill before selecting the profile or saving if the record or facts concern anyone who may be living.

Save the will to the testator’s profile even if that profile has no hint [S4 @2026-12-12] [S6 @2026-12-12]. On the record page, select the testator if listed. Otherwise, reopen the matching record from its collection. Use **Save → Save to someone in your tree**, choose the testator’s profile and verify the proposed facts before saving [S6 @2026-12-12].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/ancestry-accepted-hint-cleanup.md).

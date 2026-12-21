---
id: "familysearch-user-tree-research-staging"
title: "Stage a separate research tree in FamilySearch User Trees"
summary: "Create a scoped FamilySearch User Tree, review who can see living profiles, and test record hints before connecting duplicate or directory-derived profiles."
kind: "platform"
scope: {"platforms": ["FamilySearch"], "tasks": ["Controlled Edit Tree", "CET"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "FAMILYSEARCH-USER-TREE-RESEARCH-STAGING-01", "text": "Keep edits and identity findings scoped to the tree you inspected."}]
handoff: ["familysearch-practical-record-workflows", "gedcom-research-export", "one-place-household-reconstruction"]
checked: "2026-12-12"
checked_basis: "Read 2026-12-12"
capabilities: {"browse": ["FamilySearch User Trees and historical records"], "local_script": [], "extensions": [], "data_transfer": ["upload"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "FamilySearch", "order": 401}
---

# Stage a separate research tree in FamilySearch User Trees

## Start with a scoped working tree

Prepare a local GEDCOM for the research question. For an address-directory project, stage each unlinked directory entry as its own candidate with the directory year and locator. Keep the candidate links in the local draft until records support the relationship. [S1]

**Privacy gate:** <!-- privacy-gate: upload --> The GEDCOM sends profile identities, relationships, facts and any included notes or citations to FamilySearch, with visibility determined by tree settings and roles. Apply the [privacy gate](../SKILL.md#privacy-gate) before uploading any living person’s data.

Upload the scoped GEDCOM through the working User Tree option where offered. Confirm that the result is an editable User Tree. Inspect its visibility and approved editing roles before using it as a workspace. The earlier Pedigree Resource File upload created a static submission. An editable User Tree is separate from the shared Family Tree. [S1 @2026-12-12] [S2 @2026-12-12] [S3 @2026-12-12]

**Check for a prior static GEDCOM submission.** In the account that made the submission, look under **Uploaded to Genealogies** in **Manage Trees** if the section is available. The GEDCOM guide lists it as the section for earlier static uploads [S6 @2026-12-20]. A matching row establishes what the account lists. Check a retained GEDCOM copy for its contents. If the section or matching row is absent, record what the account showed and leave the submission’s status open.

## Check the starting person and viewer’s scope

Choose an already visible profile as the Starting Person if that person’s relationships should open by default. Record that profile’s ID and the tree’s identity together. [S1 @2026-12-12] [S3 @2026-12-12]

Check which tree and viewing role you have before interpreting an absent living profile. Living profiles are outside the public view. Owners, co-owners and invited editors can access its contents. A public view can omit a living profile that collaborators can see. [S1 @2026-12-12] [S2 @2026-12-12] [S4 @2026-12-12]

## Verify record hints inside the working tree

Open the historical record hints for the User Tree profile. Test each record’s identifiers against the directory entry or other starting evidence. Search the relevant records directly if no hint appears. If the same person might also be in the shared Family Tree, inspect that tree separately and record its profile ID independently. Keep edits and identity findings scoped to the tree you inspected. [S1 @2026-12-12] [S2 @2026-12-12] [S5 @2026-12-12]

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1032dead0161990dfe4d9f177f2296873efda44e/skills/genealogy-research-recipes/sources/familysearch-user-tree-research-staging.md).

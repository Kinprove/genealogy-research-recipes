---
id: "gramps-web-family-archive"
title: "Attach and label family archive material in Gramps Web"
summary: "Build linked people, events and media in Gramps Web, then attach image regions and control what the built-in blog reveals."
kind: "platform"
scope: {"platforms":["Gramps Web"],"tasks":["family archive photos","media references","home person","Gramps blog"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id":"GRAMPS-WEB-FAMILY-ARCHIVE-01","text":"Link a face only when the identification has separate evidence."}]
handoff: ["family-archives-material-storage","family-photograph-attribution-and-dating"]
checked: "2026-12-11"
checked_basis: "Read 2026-12-11"
capabilities: {"browse":["public source guides and the relevant material"],"local_script":[],"extensions":[],"data_transfer":["upload","link","publish"],"contact":[]}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 671}
---

# Attach and label family archive material in Gramps Web

Use this when cataloguing a family archive in Gramps Web. Keep original files and attribution evidence in the archive.

## Set up the tree objects and view

**Privacy gate:** <!-- privacy-gate: upload --> Family names, dates, places and relationships go to the selected Gramps Web instance and its permitted users. Clear the gate before writing family data to the server.

Enter authorized person and event data by creating the places first. When adding a person, supply the supported birth and death details and select the existing places. Check the linked Events entries after saving [S1 @2026-12-11] [S3 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: link --> Family relationships become linked between named profiles on the selected Gramps Web instance and visible under its permissions.

Connect the parent and child profiles with the **Add → Family** object or in the chart's edit mode. Confirm each person's role in the new family and connect the appropriate families across generations [S1 @2026-12-11] [S2 @2026-12-11] [S3 @2026-12-11].

Use the dashboard's **Set Home Person** control to select the existing profile to use as your tree's starting point. The community walkthrough calls this **Base Person** [S1 @2026-12-11] [S2 @2026-12-11].

## Attach a photo or an image region

**Privacy gate:** <!-- privacy-gate: upload --> The photo file and metadata, including everyone pictured, go to the Gramps Web server and are subject to its media visibility settings.

Upload the archive image as a standalone **Media Object** if you will reuse it. When attaching a new image from a person's gallery in edit mode, saving the upload also creates and links the media object. Reuse an existing media object when it already holds the original [S1 @2026-12-11] [S4 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: link --> The named profile and selected photo region become connected in the Gramps Web gallery under that instance's permissions. Apply the checkpoint before making the link or changing which photo appears on the profile.

Link a supported photo region from the media object's tagging view. Link a face only when the identification has separate evidence. Use the detected rectangle to locate the face. If it cuts off useful detail, draw a rectangle by hand. Select the existing person and check the gallery thumbnail [S1 @2026-12-11] [S5 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: link --> The photo chosen for the named person's profile will be displayed to viewers of that profile in Gramps Web.

Move the intended profile picture to the first position in the person's gallery. If using a group photo, inspect the chosen region at thumbnail size [S1 @2026-12-11] [S4 @2026-12-11] [S5 @2026-12-11].

## Control the blog audience

**Privacy gate:** <!-- privacy-gate: publish --> The story, names and attached family material will be visible in the selected Gramps Web blog to the permitted audience. Confirm who can see it before tagging or saving it as a blog post.

Publish an authorized family story by creating a blog post or by tagging its Source with `Blog` and attaching the story as a Note. Check the post's privacy setting and the visibility of attached media. Keep a source used only as evidence out of the blog by leaving the `Blog` tag off it [S1 @2026-12-11] [S6 @2026-12-11].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/gramps-web-family-archive.md).

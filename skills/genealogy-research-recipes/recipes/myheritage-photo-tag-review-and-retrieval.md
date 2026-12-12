---
id: "myheritage-photo-tag-review-and-retrieval"
title: "Retrieve and verify MyHeritage photo tags"
summary: "Find tagged MyHeritage photos, verify the identities and add supported tags by hand."
kind: "platform"
scope: {"platforms": ["MyHeritage"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "MYHERITAGE-PHOTO-TAG-REVIEW-AND-RETRIEVAL-01", "text": "A photo tag is an attribution to verify. Add supported tags by hand."}]
handoff: ["family-photograph-attribution-and-dating", "myheritage-profile-hint-extraction", "evidence-proof-judgment"]
checked: "2026-11-22"
checked_basis: "Checked 2026-11-22"
capabilities: {"browse": ["MyHeritage family site and documentation"], "local_script": [], "extensions": [], "data_transfer": ["upload", "third-party-tool", "link", "publish"], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "MyHeritage", "order": 480}
---

# Retrieve and verify MyHeritage photo tags

A photo tag is an attribution to verify. Add supported tags by hand. Use [photo attribution and dating](family-photograph-attribution-and-dating.md)
to check the caption, dates and source of the identification. Keep face-recognition suggestions out of the attribution and tagging workflow.

## Prepare an authorized photo batch

**Privacy gate:** <!-- privacy-gate: upload --> Authorized family photos of the people pictured go to the selected MyHeritage family site.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> When Photo Tagger is enabled, it automatically scans new uploads for face suggestions on MyHeritage [S3 @2026-11-24]. Confirm Photo Tagger is off for the destination before uploading.

On the website, open **My Privacy → Content** for the destination family site and verify that Photo Tagger is off [S16 @2026-12-12], [S18 @2026-12-12], [S12 @2026-12-12]. Only the site owner can change **My Privacy** settings [S17 @2026-12-12]. If the control is missing from a member or manager account, keep the batch local until the setting is verified.

Upload a reviewed photo batch only after clearing the upload gate and confirming Photo Tagger is off.
Keep the originals, captions and provenance in the local record.

If earlier Photo Tagger suggestions have disappeared, check the switch in the mobile app under **App Settings → Photos**. Withdrawing consent clears the pending suggestions. Keep Photo Tagger off and review existing tags by hand. [S1 @2026-12-11], [S12 @2026-12-11]

## Retrieve, verify and tag individual photos

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Opening an eligible undated image on its desktop Photo Page can trigger MyHeritage PhotoDater. PhotoDater is also available in the MyHeritage app. Confirm it is disabled or clear the gate for processing the pictured people’s photo on MyHeritage’s servers before opening any individual photo, including an untagged upload. [S7 @2026-12-11]

On mobile, open Photos on the person’s tree profile, or use Photos → People to choose the person. On the website use My Photos → People, select the intended tree, and open the person’s tagged photos. Hover over the displayed name to locate its frame on the image. Inspect the underlying photo before relying on the tag. [S1 @2026-12-11], [S2 @2026-12-11]

From the desktop tree, choose **View All** under **Photos & Videos** in the person’s side panel to open their photo list [S16 @2026-12-12], [S10 @2026-12-12].

To filter by tags on the website, switch to **List view** beside **Upload** and choose names in the **People** filter. By default, a photo can match any selected name. Turn on **Show photos of these people together** to require every selected tag. [S2 @2026-12-11], [S3 @2026-12-11], [S11 @2026-12-11]

On the open desktop Photo Page, use the three-dot menu beside a tagged name to find the person’s other tagged photos, profile page or position in the tree. If a tag is established to be wrong and you have permission to correct it, use that person’s menu to remove the tag and keep the photo. [S3 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: publish --> The photo’s title, date, place, keywords and notes can disclose information about the people pictured or named to MyHeritage and to viewers allowed by the destination site’s settings. Clear the gate before entering these details.

On the open desktop Photo Page, edit approved photo details in their own fields. Click the title to edit it and click outside it to save. Enter the supported date and place below the title and use **Details** for keywords and notes. If the page offers **Edit title, date, and place**, make those edits there and click **Apply**. [S3 @2026-12-11], [S8 @2026-12-11]

**Privacy gate:** <!-- privacy-gate: link --> A named tree profile and the selected photo become linked on the MyHeritage site. Check who can see that association and any resulting profile photo. Clear the gate before applying a tag.

Before tagging on the website, check whether the person has a profile photo. Tagging can create one for a person who has none. Include that use in the link gate before assigning the tag. [S10 @2026-12-11]

Apply a manual tag only to an independently supported identification. After clearing the PhotoDater gate above, open the individual photo from My Photos on desktop. On its Photo Page, choose **Tag person**, position the frame over the identified person, select the correct existing profile and choose **Done tagging** [S3 @2026-11-24], [S4 @2026-11-24]. If the correct profile is absent or the identification is uncertain, keep the proposed name in the local attribution record.

On the open desktop Photo Page for an already enhanced photo, hover over the detected face at the independently identified person’s position. After checking for a profile photo and clearing the link gate above, click **Add Name** when the control appears [S13 @2026-12-11], [S14 @2026-12-11]. Use the **Tag person** steps above if the shortcut is absent.

To tag a supported identification in the mobile app, clear the link and PhotoDater gates above. In **Photos**, open the individual photo and tap its tag icon. If the app shows **Who is this?** under the identified person, use its search box to select the correct existing profile and tap **Save** [S9 @2026-12-11]. If tagging mode lets you place a frame, tap the person’s position in the image, fit the frame and select the profile in the name field at the top. Tap the tag icon again to exit that mode [S3 @2026-12-11]. Use the photo’s own tag icon and leave Photo Tagger off.

## Review photos discovered in other trees

**Privacy gate:** <!-- privacy-gate: link --> The selected image and its connection to the pictured person’s profile become visible according to the destination MyHeritage tree’s controls.

Under Discoveries, open Instant Discoveries → Photo Discoveries and compare source and destination profiles. Review each suggested image and its provenance, then add only the authorized, supported selections after clearing the gate. [S5 @2026-11-22], [S6 @2026-11-22]

Before adding a cropped portrait from a Photo Discovery, choose **View original photo** to inspect the uncropped image and see who else is tagged [S6 @2026-12-12]. Treat those tags as attributions to verify. MyHeritage lists full-size viewing for PremiumPlus and Complete subscribers [S15 @2026-12-12]. If you can see only the thumbnail, leave the original and any additional tags unverified.

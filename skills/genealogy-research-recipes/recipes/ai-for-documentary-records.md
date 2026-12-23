---
id: "ai-for-documentary-records"
title: "Using AI reliably in documentary & records genealogy research"
summary: "Use AI safely on records: handwriting transcription and translation, OCR full-text search, AI-indexed records, record hints and photo restoration."
kind: "judgment"
scope: {"platforms": [], "tasks": ["any \"can AI/ChatGPT/Gemini transcribe or translate this handwriting\", \"full-text search for unindexed deeds/probate\", \"correct AI-indexed records\", \"evaluate an AI record hint\", \"colorize/restore an old photo\"."]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "AI-FOR-DOCUMENTARY-RECORDS-01", "text": "**Every AI output is a hypothesis to verify against the original record, never a fact to file.**"}]
handoff: ["research-documentation", "russian-household-list-transcription-audit"]
checked: "2026-11-02"
checked_basis: "opened 2026-11-02"
capabilities: {"browse": ["Open Archives record pages and linked archive scans", "Interactive archive scan viewers, including Russian archives", "Riksarkivet AI-transcribed archive list and image viewer", "Finnish Literature Society diary edition"], "local_script": ["generated plotting script"], "extensions": ["Claude in Chrome", "Old Handwriting AI"], "data_transfer": ["export", "publish", "third-party-tool", "link", "upload"], "contact": ["contact"]}
router: {"section": "Research method", "group": "AI and long projects", "order": 60}
---

# Recipe: Using AI reliably in documentary & records genealogy research

## Contents

- Goal
- The mental model (get this right or everything downstream breaks)
- Operating rules — the non-negotiables (apply these on every task)
- What to delegate freely (AI is genuinely good at these)
- What to never trust or delegate (verify, or don't)
- Prompt-craft that practitioners found works (the reusable core)
- Worked mini-examples (workflow logic, not clicks)
- Image restoration, colorization & generation — protecting evidentiary trust
- The pitfalls worth internalizing (the least-obvious, most-LLM-usable part)
- Verification & privacy discipline

## Goal

How an AI assistant (or a genealogist using one) applies AI to **documentary records** — handwritten, foreign-language, and unindexed sources — reliably: what to hand off freely, what to never trust, the prompt patterns that hold up, and why generated or "restored" images corrupt evidentiary trust.

## The mental model (get this right or everything downstream breaks)

AI is a **language-prediction system, not a reasoning authority** — it produces *plausible* text, not *verified* text, and it has no access to a record it hasn't been given or can't actually retrieve. **Every AI output is a hypothesis to verify against the original record, never a fact to file.** (Denyse Allen — the DNA sibling recipe rests on the same frame; stated once here.)

Two corollaries specific to records work:

- **Transcription and translation are separate tasks — verify each independently.** A transcription can be correct while its translation is wrong, and a tool that chains transcribe→translate→summarize carries one early misread into every downstream output. (James Tanner; Genealogy TV; Family Locket)
- **The better-looking tool is the more dangerous one.** LLM errors are subtle and contextually plausible — the kind you don't notice; dedicated HTR engines like Transkribus produce *visibly* wrong text you can catch (a practitioner heuristic, not a benchmark). You must know enough of the language, script, and domain to spot a plausible error at all. (Family Locket)

When a historical-looking image or text has no documented origin, trace the copy to a
photograph or source text before accepting it as original. Leave its origin unresolved
when all you have is the image’s appearance or the text’s style [S108], [S109].

## Operating rules — the non-negotiables (apply these on every task)

1. **Verify every AI output before it enters a tree or report — plausible ≠ correct.** Check record-derived claims (transcriptions, abstracts, extracted facts) against the original record; check contextual/research claims (legal terms, history, strategy, open-web finds) against an authoritative cited source. An AI suggestion is never itself evidence.
2. **A bare LLM is not a search engine.** With no verified browsing it fabricates both the record and its citation. Supply the record yourself, or use a dedicated full-text / AI-OCR finding aid for the *finding* phase.
3. **Open the IMAGE, never the index.** Indexed narratives re-use old index errors that were already corrected on the image elsewhere.
4. **Transcription and translation are separate, separately-verified steps** — never trust a chained transcribe→translate→summarize on one pass.
5. **Names, dates, numbers, and place/legal descriptions are the highest-error zone** — check those first and word-by-word.
6. **Start from a high-resolution image and pick the reasoning/"Thinking" model yourself.** Image quality gates everything (download high-res, not low-res screenshots; crop clippings tightly), and auto-routing may not select the reasoning model for a hard task. A high-resolution file does not guarantee a high-resolution model input; see the downscaling pitfall below. (Family Locket; James Tanner)
7. **A saved AI-index correction is a live shared edit** — it appears on the record right away and becomes searchable within minutes, and it persists even if you later abandon the record. Treat every Verify/correct click as a real edit. (Ada Luque Nelson)

## What to delegate freely (AI is genuinely good at these)

- **Handwriting transcription.** Compare draft readers on a short, image-verified sample in the target hand, language and period. Check names and numbers on the image. Family Locket compared Gemini-backed Goldie May, Kindex, Leo and MyHeritage Scribe on the same deed [B32]; that comparison does not predict their accuracy on another hand.
- **Translation.** Verify the transcription first. Translate a verified passage, retain the original beside it, and check legal and local terms in a period-appropriate reference. In a Norwegian farmbook, translating *bygsla* as “built” instead of “leased” changed the family’s land tenure [B40].
- **Explaining archaic, legal, and foreign terminology and context** — imparlance, covenant, replevin, dower rights; Norwegian farmbook abbreviations (*f.*=født/born, *d.*=død/died); Latin causes of death. Cross-check every legal term against a historical legal dictionary. (Family Locket; Kitty Cooper)
- **Structuring and abstracting records you SUPPLY** — deed abstracts (grantor/grantee/consideration/boundaries/chain of title), chronological court-order tables, research logs, timelines, sourced life-maps. AI organizes what you give it; it does not find new records. (Family Locket; Denyse Allen)
- **Full-text / AI-OCR finding aids over unindexed images** — **FamilySearch Full-Text Search** surfaces people buried inside its AI-transcribed image collections that traditional indexes omit. It covers a broad and growing set of collections (prominently U.S. Land & Probate, U.S. Plantation Records, and Mexico Notary, with more added over time) but NOT every FamilySearch image collection — consult the current Full-Text collection list / Browse All Collections for what is actually searchable by jurisdiction and record type. (James Tanner; Kathryn Grant)
- **Compare supplied records.** Ask for a table with a citation for each person, date, place and role. Use differences across successive pre-1850 census tally columns as leads to household changes [B22], [B23].
- **Privacy gate:** <!-- privacy-gate: third-party-tool --> Family photos given to an AI tool can show living or possibly living people; answer the privacy gate in `SKILL.md` before uploading them.
- **Photo / image ANALYSIS for context** — surfacing an overlooked person in shadow, dating a scene by a car model or a uniform — as *leads* to corroborate against period photos and newspapers, never as conclusions. (Family Locket; Genealogy TV)
- **Research planning.** Ask for candidate record groups, the question each might answer and a way to locate it. Check the suggested sources before recording any result [B21], [B23].
- **Voice-preserving editing and drafting** — proofread-with-original/revision/highlighted-changes; draft a family-history chronicle from supplied transcriptions — but Claude tends to over-rewrite when asked to change just one paragraph. (DNAeXplained; Genealogy TV)

For handwriting on a badly degraded record, include the time spent checking and correcting a
trial draft when deciding how to read the rest. Continue by hand if correcting the draft takes
longer than making a checked manual transcription [S217].

When trial drafts read the sample comparably well, favor an editor that keeps the image
visible beside the text while you make corrections [S295].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Saving a Kindex correction sends the changed wording, including any details of living or possibly living people, to Kindex. Check who can see the transcript in the archive and answer the privacy gate in `SKILL.md` before saving [S296 @2026-12-12].

For a machine draft in a Kindex archive you can edit, open the record’s side-by-side editor.
Compare the draft with the image and, after clearing the gate where required, correct the
misread words in the editor. Treat an **Instantly-Transcribed** record as a draft until that
image check is complete [S295 @2026-12-12], [S296 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Sending a trial scan or saving transcript corrections gives Leo the image or changed text, including any names or other details of living or possibly living people. Check the document’s audience and the provider’s terms for model training. Answer the privacy gate in `SKILL.md` before either step [S300 @2026-12-12].

For English secretary hand, include Leo in the trial. Clear the gate where required and
submit one representative scan to Leo for recognition with its handwriting model
[S295 @2026-12-12], [S297 @2026-12-12].

Open the image and its transcription in Leo’s **Split** layout. Compare them side by side
and correct verified misreadings in the transcription pane after clearing the editing gate
where required [S295 @2026-12-12], [S298 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Old Handwriting AI sends a snapshot of the selected webpage area to 360mind’s transcription service. The snapshot can include names, relationships or other details of living or possibly living people. Check the extension’s permissions and answer the privacy gate in `SKILL.md` before giving it access to the page [S299 @2026-12-12].

For handwriting displayed in Chrome, clear the gate where required and open the authorized
Old Handwriting AI extension’s side panel. Select the smallest area that keeps the line in
context and choose the matching language and period [S295 @2026-12-12], [S299 @2026-12-12].
Check the draft against the full line on the record image.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The archive tab can send the scan and any visible names, account details or other information about living or possibly living people to Anthropic via Claude in Chrome [S261 @2026-12-12]. Answer the privacy gate in `SKILL.md` before giving the extension access to a tab that may identify them.

For a Russian metrical book or revision list, clear the gate where required before giving
Claude Code access to the archive viewer through the connected Claude in Chrome extension
[S260 @2026-12-12]. On one known page, ask the assistant to locate a handwritten detail
absent from the catalogue. Check its answer on the rendered image. If the assistant
sees only the catalogue or a blank viewer, mark the scan unread and inspect it manually.

Keep the holding archive, fond, opis and delo with each draft from the viewer. Record the
leaf and the viewer’s scan number when available [S259], [S262]. Have the researcher reopen
that image and check each transcribed date against its line before accepting the draft.
Leave illegible text unresolved.

For an interactive archive viewer already open in an authorized Chrome session, clear the
extension gate above where required and give Cowork access to that viewer through Claude in
Chrome [S310 @2026-12-12], [S311 @2026-12-12]. Claude Code can use the same extension
[S260 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Cowork’s built-in browser can send the rendered archive page and any visible names, relationships or account details of living or possibly living people to Anthropic [S311 @2026-12-12], [S312 @2026-12-12]. Answer the privacy gate in `SKILL.md` before giving Cowork access to such a page.

If a plain page fetch leaves the scan blank and the archive can open without your existing
browser session, choose **Built-in browser** under Cowork’s **Preferred browser** setting in
Claude Desktop [S311 @2026-12-12]. Clear the gate where required, then open the archive in
Cowork’s built-in browser. Check that opening a viewer link and turning a page displays the
intended scans before assigning more pages [S310 @2026-12-12]. Inspect the scans manually if
the viewer still fails to render.

Use one abstract template for a series of checked deed transcripts. Keep the parties,
consideration, parcel and boundaries, title references, witnesses and recording details in
fixed fields. Preserve recorded spellings, measurements and the distinction between marks
and signatures [S243], [S244]. For each relevant statement, record the informant and whether
their knowledge was firsthand, secondhand or undetermined. Separately record whether the
statement answers the research question directly or indirectly. Verify those judgments
against the deed [S243], [S245].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The photograph and any follow-up names, family details, document excerpts or comparison photos go to OpenAI through ChatGPT. They may identify living or possibly living people shown or mentioned. Answer the privacy gate in `SKILL.md` before sending each set of material that may identify them.

**Privacy gate:** <!-- privacy-gate: export --> Preparing a ChatGPT photo attachment can write a delivery copy, autosave or recovery file containing identifying image data. Before opening the photo in the editor or creating the delivery copy, verify local processing and the actual local working, export and recovery destinations, including their sync and backup settings. Clear the output and each enabled write destination under the [privacy gate](../SKILL.md#privacy-gate). Keep the original unchanged and the export pending if these destinations cannot be verified or cleared.

Before the first ChatGPT attachment or any follow-up with a photo, apply the [fresh delivery file and photo delivery checks](family-photograph-attribution-and-dating.md#recover-the-camera-location-from-a-file). Follow that workflow’s local editing and save checks, and build the delivery copy from cleared pixels and approved metadata. After the last edit and save, independently decode the exact saved copy and inspect the full stored frame, including its edges and any color hidden by transparency. Confirm the file contains only the intended frame. Verify that every embedded preview or thumbnail is absent or contains only the cleared image. Inspect the saved file for identifying metadata such as location and person labels. Check the exact attachment filename as well. Use a neutral name if needed, and clear the final name with the full prompt and photo before choosing the mode when the upload sends or may send it. Keep the copy local if you cannot verify the saved pixels, previews, metadata or attachment name, or if any of them fall outside the approved inputs.

Before entering any first-pass or follow-up prompt or selecting an attachment in ChatGPT, apply the [public-post rule](#verification--privacy-discipline) in the required mode, including temporary chat. Check the exact prompt, each photo and filename, any verified observations and any retained context individually and in combination. Keep the inputs local if any part or their combination fails that rule.

For a first pass on a historical photograph, if the Historical Photo Analyzer link no longer opens, use a regular ChatGPT conversation only for inputs eligible for regular chat under the [consumer-chat rule](#verification--privacy-discipline) [S165 @2026-12-11]. For material based on a record about a living or possibly living person, keep the image and prompt local unless you can confirm a fresh temporary chat before supplying either, even after redaction or pseudonymization. Use a neutral filename for the first-pass photo and remove identifying person labels from the delivery copy, even when those details are cleared for later disclosure. Keep the original unchanged and keep proposed names and identifications for the follow-up. Apply the saved-file checks above to the exact first photo. Choose the mode from the cleared first-pass prompt and photo together, including any retained photo metadata and the exact filename that the upload sends or may send. Require a fresh temporary chat if either input or their combination identifies a living or possibly living person. Before entering text or attaching a file, confirm that the exact conversation is fresh and in the required mode, whether regular or temporary. Verify its isolation from earlier messages, saved memories and other uncleared context. Leave names and identifications from those sources out of the first pass. Clear the complete first-pass prompt and the exact verified photo together under the privacy gate. Keep both inputs local if conversation freshness, mode, isolation or clearance cannot be verified. After clearing both inputs and verifying the required conversation mode and isolation, attach the exact cleared copy with **+ → Add photos & files** where offered [S164 @2026-12-11]. Ask for visible clues in the clothing, props or setting before supplying names [S163 @2026-12-11].

For the follow-up, prepare the evidence and prompt locally. If the question needs images, apply the same saved-file checks to every proposed photo, including comparison photos, and set aside only the exact verified copies. For a text-only question, use only visual observations you checked against the original in the local draft. Keep the earlier chat’s transcript and unchecked AI suggestions local. In the local draft, include the sitter’s established name, relevant family history, record excerpts or comparison photos only as needed. Keep all proposed inputs local until the combined clearance and conversation checks below pass.

Before entering text or attaching a file, clear the complete prompt, each photo or verified observation and any earlier context still available in the conversation together under the same gate. For a record about a living or possibly living person, require a fresh temporary chat even after redaction or pseudonymization. Determine the required mode from the same combined inputs, including the exact attachment filename of each proposed photo the upload sends or may send. Use a fresh temporary chat if the prompt, any photo, verified observations or prior context identifies a living or possibly living person alone or in combination. Include the attachment filenames in that identification check. Confirm the required mode in the exact conversation and verify its isolation from uncleared context. Keep the follow-up local if you cannot verify the mode, isolation or clearance.

After those checks, if the question requires the photo and the exact cleared photo is not already verified in that conversation, check for **+ → Add photos & files** in the verified mode [S164 @2026-12-11]. Verify the exact cleared copy in the picker before selecting it. Keep the image-dependent follow-up local if the file or control cannot be verified. Once both are verified, select and attach only that copy, including when the photo must be supplied again in a fresh chat. Send only the exact cleared follow-up prompt, including the verified observations for a text-only question. In a fresh chat, include those observations anew in that cleared prompt.

Ask which new research leads the added context suggests [S163]. In the research log, tie each clue to a visible feature or to the material that supplied it. Check suggested dates, places and occasions against independent sources. Exclude facial resemblance from identity evidence. Record a person’s recognition only as their attributed claim.

For a Chicago studio stamp, transcribe the street name and number as printed and log any suggested later address as a separate lead. Chicago changed its numbering system in 1909, and street names also changed over time. Check both address forms in dated city directories and leave the link open unless the entries connect the street names and numbers. [S332]

Before starting Live on Android, open **New chat** and confirm an empty conversation. Google documents that **Live** can continue an existing text conversation and follows the account’s personalization permissions. Verify that past-chat memory and personal connected context are excluded for this conversation and when it switches to Live. Where offered in the fresh chat, turn **Personal Intelligence** off before starting Live. Keep Live off if you cannot verify a fresh conversation or exclude uncleared context. [S317 @2026-12-20] [S320 @2026-12-20] [S324 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Gemini Live sends speech and, when the camera is on, the camera view to Google. Use independently held material you have permission to show. Before starting Live or turning on the camera, check what the microphone could pick up and what the frame shows, including nearby voices and faces. Apply the [consumer-chat rule below](#verification--privacy-discipline) to the intended spoken prompt and camera view together before clearing them. Keep Live off if you would withhold any part from a public post or if the speech, view or surroundings could reveal living-person information. Keep Live off for any record about a living or possibly living person, even with redacted or pseudonymized inputs. Use the temporary text-chat path below only for otherwise permitted material. Review the account’s Gemini History and model-use settings and answer the [privacy gate](../SKILL.md#privacy-gate) for the actual inputs. If the surroundings or permissions cannot be controlled, leave Live off. [S273 @2026-12-20] [S317 @2026-12-20]

After clearing the Live gate, start the spoken Gemini Live session and turn on the camera only for the view you checked in the device’s camera preview. Before adding spoken details or changing the view, check whether the new material together with the conversation stays within the cleared scope. Stop sharing if the speech, view or surroundings exceed it. [S317 @2026-12-20]

Tap **End** to stop Gemini Live before returning to local work, including taking notes or opening photo settings. On Android, a Live conversation can continue in the background when its notifications are enabled. [S317 @2026-12-20]

After an iPhone or iPad photo review that passed all existing Live restrictions and the Live device, photo and audio checks, tap **End** and review the transcript. Check reported features on the original card and suggested dates against independent references. Return to the card for any clue missing from the transcript. Leave unsupported dates open. [S330 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: export --> Verify the exact Gemini Live transcript excerpt and its destination in the local research notes. Confirm that the clipboard and notes stay on the device outside sync and backup. Clear the complete excerpt, including all identifying data, and obtain permission from each living or possibly living person it could identify. Leave the excerpt in the transcript if the selection, destination, access or permissions cannot be verified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

If the relevant transcript text is present and selectable, copy only the cleared excerpt into the verified local research notes. [S330]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> An automatic photo backup can send the unredacted still to a cloud photo library before the Gemini check. Before taking a fallback still, check the camera’s actual save destination and whether any photo service backs up or syncs it. Confirm that the still will stay in an unsynced location on the user’s device before taking it. If you cannot confirm a local unsynced destination, read the text locally without taking a new photo. [S319 @2026-12-20]

If small print in an independently held document is unreadable in Live, keep the original. Once the capture destination is cleared, take a sharp still of the relevant text and enough surrounding context to read it.

Read the studio stamp on the original card. Mark an unreadable digit `[illegible]` in the transcript and retain the marker if Live suggests a number that the original still cannot confirm. [S331]

**Privacy gate:** <!-- privacy-gate: export --> An editor can save a delivery copy or recovery file to a location under backup or sync. Start with an independently held image you have permission to share. Before opening the still in the editor, verify that the intended editing operations process the original on the user’s device without sending it to a remote service. Before opening the still in the editor, confirm that both the actual export destination and any autosave or recovery destination are local and excluded from backup and sync. Verify that autosave is off if it has no local destination. If you cannot verify local processing and these destinations, read the text locally without opening it in that editor or creating a copy. [S319 @2026-12-20]

Before opening the still in the local editor or opening a saved copy for pixel or metadata checks, apply the [local image memory check](family-photograph-attribution-and-dating.md#bound-memory-before-local-image-processing) to that exact file. Keep the memory protection in place through processing and final-file readback. If you cannot establish the bound, leave the image check unresolved and keep any copy local.

For an edit that is non-destructive or cannot be verified, export a fresh, flattened single-image file containing only the cleared pixels to the verified folder. Strip GPS coordinates and other identifying metadata from a local delivery copy. Apply the [photo delivery checks](family-photograph-attribution-and-dating.md#recover-the-camera-location-from-a-file) to the exact attachment.

For a still with transparency, verify the stored color samples independently of alpha, including beneath fully and partly transparent pixels. If you cannot verify or clear those colors while preserving transparency, replace unapproved foreground detail with opaque cover pixels. Composite the cleared image onto an approved opaque background and export a fresh opaque still to the verified folder [S323].

After the last edit and save, independently decode the exact file you will attach. Inspect the full stored frame, including its edges and the color samples beneath any retained transparency. For an opaque export, verify that the saved file has no effective transparency, including palette transparency in PNG [S323]. Inspect any embedded preview, thumbnail or additional frame and verify the saved metadata. Keep the copy local if any saved pixels, required opacity, embedded image or metadata cannot be verified.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A still and the accompanying prompt go to Google when submitted in Gemini chat. Before attaching or sending either input, apply the [consumer-chat rule below](#verification--privacy-discipline) to the verified delivery copy and the complete prompt together. Include the exact filename when it is sent or may be sent with the attachment, using a neutral name if the original filename cannot be cleared. Check faces, names, addresses and combinations of dates, places, occupations and relationships that can identify someone even after names are removed. Keep both inputs local if you would withhold any part or their combination from a public post. For inputs that pass this check, answer the [privacy gate](../SKILL.md#privacy-gate) for both before attaching or sending either one. If either input cannot be cleared, check the text locally. [S273 @2026-12-20] [S318 @2026-12-20]

End Live if it is still active. Google documents that **End** can continue the same conversation in text mode. Use **New chat** or start a fresh **Temporary chat** on Android for the fallback. Confirm that the chosen conversation is fresh and contains no preceding Live transcript before supplying either input. Keep the prior conversation out of the fallback, including any details copied from it. [S317 @2026-12-20] [S320 @2026-12-20]

If the still or prompt is based on a record about a living or possibly living person, use a fresh **Temporary chat** even if both inputs have been redacted or pseudonymized. Use **Temporary chat** also if either input or their combination identifies a living or possibly living person, including through the exact filename that the upload sends or may send. Confirm the Temporary chat indicator in the exact conversation before entering the prompt or opening the attachment picker. Verify the fresh conversation and its isolation from prior Live content and uncleared personal context separately. Keep both inputs local if the required mode or isolation cannot be verified. [S320 @2026-12-20]

Use a fresh regular chat only when Temporary chat is not required for the inputs. Verify that the regular chat cannot use past-chat memory or personal connected context. Where offered, open **Tools** in that fresh chat and switch **Personal Intelligence** off before entering either input. If you cannot verify that isolation for the regular chat, use a fresh **Temporary chat** with its indicator confirmed, or keep both inputs local. [S320 @2026-12-20] [S324 @2026-12-20]

Clear both inputs and verify the fresh conversation and required chat mode before entering either input. Choose **Add files** → **Photos** only after confirming the required chat mode. Select only the exact final local copy you verified. If the picker cannot distinguish that copy or the Photos control is unavailable in the required mode, keep both inputs local. If either input changes, repeat the combined privacy, conversation and chat-mode checks before attaching or sending it. Send only the exact cleared prompt. Ask for the uncertain line and check the returned reading against the original. [S318 @2026-12-20] [S320 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Generating a gallery transcript gives Ancestry’s transcription service the document image and any names, relationships or other details of living or possibly living people in it. Check who can see the gallery item and its transcript, then answer the privacy gate in `SKILL.md` before starting recognition.

In the Ancestry app, open an existing document image in **Memories → Gallery**
[S258 @2026-12-12]. After clearing the gate where required, choose **Transcribe** if offered
or **Transcript** to reopen an existing result [S257 @2026-12-12]. According to the available
episode excerpt and Cooke’s written notes, the app transcribes supported handwritten and typed
documents [S255† @2026-12-12], [S256 @2026-12-12]. Use the transcript to find the passage and
check its wording on the image.

For a record image already on MyHeritage, run Scribe AI from the record page, or from the photo
in your gallery, with View insights instead of downloading and re-uploading the image
[S1 @2026-11-12], [S2 @2026-11-12]. The option appears on many record images, not all
[S2 @2026-11-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A document uploaded to Scribe AI gives
its contents, possibly including living people, to MyHeritage; answer the privacy gate in
`SKILL.md` first.

Upload a multi-page document as one PDF rather than as separate images: Scribe AI reads a PDF as
one unit, typically up to about 15 pages, with a 10 MB file limit [S1 @2026-11-12],
[S2 @2026-11-12].

Use an existing JPG or PNG scan for a single-page letter in Scribe AI [S1 @2026-12-12],
[S251 @2026-12-12].

For a local scan, clear the Scribe AI upload gate above, then open [Scribe
AI](https://www.myheritage.com/scribe-ai) and choose **Upload image** [S62 @2026-11-22],
[S63 @2026-11-22]. Expand the full transcription for the source-language reading and the
extracted-details section for names, dates and places [S61 @2026-11-22], [S62 @2026-11-22]. Set
the site language to the intended translation language before running the analysis. When the
report supplies a translation, compare it with the checked source-language reading
[S61 @2026-11-22], [S62 @2026-11-22].

If Scribe AI returns Russian for a tightly written or complex page, check the language on the
scan and in the full transcription. The site can also show a translation in the interface
language [S1 @2026-12-12]. If the transcription itself uses a different language from the
handwriting, set it aside and transcribe the passage by hand [S217 @2026-12-12].

Trace each fact from Scribe AI’s **Historical context** to the image or to an independently
verified source. In the provider’s death-record example, the tool added the subject’s father’s
occupation in the context section [S62]. Keep details found only in that section as research
leads until sourced.

For a gravestone report in Scribe AI, check **Inscription** against the photo and retain the
literal wording. Check **Translation** against that reading and use **Inscription highlights**
to locate names and dates [S62 @2026-11-23]. In **Iconography & symbolism**, check the full
photo for each suggested feature and record whether it is carved on the stone or on a separate
object beside it. Test proposed meanings against a period reference [S61 @2026-11-23],
[S62 @2026-11-23], [S89 @2026-11-23]. If the inscription gives no cemetery, log each
**Location context** candidate with the clue behind it [S61 @2026-11-23], [S62 @2026-11-23].
Use the verified name and dates to look for a matching cemetery register or plot entry. Leave
the location open until corroborated and cite the photo and burial record separately.

For a Hebrew gravestone, match the Scribe AI transcription and translation to the carved
lines [S251]. Check the date letters on the photograph before recording a translated death
date [S253]. Leave the date unresolved if the letters remain unclear, even when the translation
reads plausibly. In CompGen’s example, a reader reported that the output read the day letter
as yod (10) where the stone appeared to show bet (2) [S252], [S253].

To reopen a report for an image uploaded through Scribe AI on the web, go to **My Photos →
Scribe AI**, open the analyzed image and select its insights button [S62 @2026-11-22].

**Privacy gate:** <!-- privacy-gate: export --> Copying a Scribe AI transcription exports the names, relationships and other details of anyone mentioned, including living or possibly living people, from MyHeritage to a local editor. Answer the privacy gate in `SKILL.md` before copying.

Copy a working transcript into a local editor using the whole-transcription or section copy
control. Keep its image locator and mark any corrections after comparing it with the image
[S61 @2026-11-22], [S62 @2026-11-22].

In the MyHeritage app, open **Photos → Scribe AI** from the grid menu to choose an image. For
one already in the gallery, open it and use the three-dot menu’s Scribe AI option. Clear the
upload gate before submitting an image from the device. Scroll down and expand the relevant
sections. To recover a saved report, reopen the photo and look for **Scribe AI: View insights**
at the lower left of the photo view [S64 @2026-11-22].

**Privacy gate:** <!-- privacy-gate: link --> The Scribe AI report link can expose the analysis and details about anyone shown or named, including living or possibly living people, to the recipient and anyone with access to the link. Answer the privacy gate in `SKILL.md` before sending it.

When a reviewer needs the same Scribe AI analysis, check what the report link exposes. Use the
link control under the report and send the source locator with the link so the reviewer can
identify the record [S62 @2026-11-22].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Heredis Reading Assistant sends the document image and any names, relationships or other details of living or possibly living people in it to Heredis for remote processing [S121 @2026-12-11]. Answer the privacy gate in `SKILL.md` before submitting the image.

For a translation trial, choose one representative foreign-language page. The Heredis 2027
demo includes three credits [S119 @2026-12-11], [S121 @2026-12-11]. Check the balance before
analyzing and count one credit per page on each run, including reruns [S120 @2026-12-11],
[S121 @2026-12-11], [S122 @2026-12-11]. Heredis translates into the account language when
needed at no extra credit cost. Verify the translation against the checked transcription
[S122 @2026-12-11].

In Heredis 2027, open the record image from **Media Index** and select **Reading Assistant**.
Choose **Analyze**, sign in to Heredis Online if prompted, and choose the record type or
**Deciphering** if it is unlisted. Select **Analyze** again. Check the plain transcript and
the extracted names and dates against the scan [S120 @2026-12-11]. Test a tabular church
register on one page first. Check which entry and column supplied each extracted value
[S119 @2026-12-11].

In the Heredis Reading Assistant results, use the magnifying glass to match verified people
and places to existing entries in the local genealogy file [S119 @2026-12-11],
[S120 @2026-12-11]. If using **Create an event with persons**, review the summary and switch
off unverified person records. Check the proposed events and their sources before choosing
**Validate**. If an event lacks support, keep the checked transcript in the media note
[S120 @2026-12-11].

For Swedish court books (*domböcker*), use ArkivDigital’s **Machine-Transcribed Text**
(*Maskinell texttolkning*) to search the text of volumes listed as covered [S36 @2026-11-20],
[S37 @2026-11-20], [S38 @2026-11-20]. Filter by court, volume type and date. Start with one
Swedish search term per query because a multiword query requires the terms on the same image
[S38 @2026-11-20]. Open each hit and cite the court, volume and page or image. If the volume is
outside coverage or repeated queries miss, browse the volume by date.

When reviewing a surname search like the one reported by Kyläkoski
[S162† @2026-12-11], sort the matching volumes chronologically or alphabetically.
Open a result row and use the highlighted
search word on the page image and in the machine transcription to locate the passage
[S38 @2026-12-11].

Search the Finnish Literature Society’s [Eliel Aspelin-Haapkylä diary edition](https://editiot.finlit.fi/exist/apps/paivakirjat/esittely.html)
for historical names and words in his diaries [S307 @2026-12-12], [S308 @2026-12-12].
Use the search box in the top bar. Open the highlighted match to locate the passage, then
check the wording on the facsimile beside the transcript [S309 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The minute image and any names, statements or case details about living or possibly living people in it go to the Finnish National Archives’ demo hosted by Hugging Face [S271 @2026-12-12], [S272 @2026-12-12]. Answer the privacy gate in `SKILL.md` before submitting such an image.

For handwritten Finnish town court minutes, try the [Multicentury HTR Demo](https://huggingface.co/spaces/Kansallisarkisto/Multicentury-HTR-Demo) for a draft reading
[S272 @2026-12-12]. After clearing the gate where required, submit the minute image under
**Text Content** and select **Process Image** [S271 @2026-12-12]. Read the scan directly
if the demo is unavailable.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The selected court transcript and any names, statements or case details in it about living or possibly living people go to Google through Gemini [S273 @2026-12-12]. Answer the privacy gate in `SKILL.md` before sending that text.

After clearing the gate where required, send the relevant minute text to Gemini for an
English outline listing who participated and what each person said or did [S270]. Use the
outline to locate the passages. Check names, roles and statements on the scan before
deciding whether the minutes concern the same people as another proceeding.

Try Archion’s line overlay in the free Dippach demo. Open **Taufen 1815–1865**, select
**txt** in the viewer toolbar and click a handwritten line to see the machine reading
above it [S135 @2026-12-11], [S136 @2026-12-11]. Use the overlay to align words with
their position in the entry.

In Archion, use the locality search to find the book, then browse its pages for people and
places named in the entries. Read existing recognized text in the viewer’s overlay or sidebar.
The locality search finds books and does not search the words in their transcriptions
[S135 @2026-12-11], [S137 @2026-12-11], [S140 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> An Archion on-demand request sends the full register-page image and any names or relationships of living or possibly living people on it to Transkribus [S137 @2026-12-11], [S139 @2026-12-11]. The resulting transcript can remain visible to other Archion users [S135 @2026-12-11]. Check the result’s audience and answer the privacy gate in `SKILL.md` before submitting a page that may identify a living person.

With an active Archion pass, check the remaining on-demand allowance under **Mein Konto**.
Open the relevant page and select **txt**. If the viewer offers on-demand recognition, clear the
gate where required and submit that page for text recognition. An on-demand request uses one
recognition from the pass allowance [S135 @2026-12-11], [S137 @2026-12-11], [S138 @2026-12-11].
If the viewer says **Texterkennung steht an** or **Texterkennung bereits beauftragt**, the page
is already queued. Read the scan directly if you need the entry before processing completes
[S137 @2026-12-11].

Before relying on Archion recognition across a tabular register, audit the result on one
difficult spread. Match the father’s name and occupation, the birth date and the godparents
to their own cells on the scan. Use the line overlay to spot text carried over from a
neighboring column [S263 @2026-12-12], [S264 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: export --> An Archion download brings the page image and any accompanying text, including details of living or possibly living people in the register, from Archion onto the user’s device. Answer the privacy gate in `SKILL.md` before downloading and keep the files local.

When keeping an Archion transcription locally, pair it with the original page image and its
book and page locator. If the text controls offer a combined download, use it for the pair.
If only a text export is offered there, keep it with the viewer’s PDF of the matching image.
If there is no text export, keep your checked reading with the PDF. Frame the full entry
before downloading the PDF because it captures the visible image area
[S135 @2026-12-11], [S137 @2026-12-11].

For a Transkribus-sourced page in Open Archives, open the linked image under **Scan +
Transcription** when offered [S125 @2026-12-11], [S127 @2026-12-11]. If working from the
portal’s page API, follow `source_url` to the source page and use `thumb_url` only as a
preview [S126 @2026-12-11]. If the source page gives only text, use the archive, inventory
and page number to locate the scan. Keep the matching scan’s page address with the transcript
in local notes.

**Privacy gate:** <!-- privacy-gate: publish --> An Open Archives summary request gives the service’s Mistral AI model the selected transcript, including details of living or possibly living people [S292 @2026-12-12]. The resulting summary and its tagged names, places and dates can become public annotations [S293 @2026-12-12]. Answer the privacy gate in `SKILL.md` before requesting a summary that may identify them.

For hard-to-read historical Dutch, open the transcription page and look for an existing
summary [S294 @2026-12-12]. Choose the site language for a summary in modern Dutch, English,
French or German [S292 @2026-12-12], [S293 @2026-12-12]. If the account has Plus and there is
no summary in the chosen language, clear the gate where required and request a new summary
on the transcription page [S290 @2026-12-12], [S291 @2026-12-12].

Use the summary’s marked names, places and dates to find passages in the machine
transcription [S293 @2026-12-12]. Check each detail you intend to use against the scan. The
summary can carry forward a misreading or introduce an error of its own
[S290 @2026-12-12], [S292 @2026-12-12]. If you cannot open the scan, keep the detail as a lead.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A hosted assistant sends any names, dates and places in the prompt to its provider. Open Archives receives the search fields the connector submits [S233 @2026-12-12]. Answer the privacy gate in `SKILL.md` before submitting details that may identify anyone living or possibly living.

For a historical civil record, use an assistant already connected to the Open Archives MCP
server at `https://mcp.openarchieven.nl/` [S233 @2026-12-12]. Clear the gate where required,
then ask Open Archives for the event record and its link. Use a plain-language question about
the event, such as Hartenthaler’s suggested birth lookup [S232 @2026-12-12], [S233 @2026-12-12].
Open the returned record page and enlarge the scan there. If the record page has no scan,
follow **View on source website** to the holding archive [S234 @2026-12-12].

If the assistant exposes the Open Archives tool exchange, open the request and its matching
response [S232 @2026-12-12]. In the Claude Messages API, match `mcp_tool_use` to
`mcp_tool_result` by tool-use ID [S235 @2026-12-12]. Check the submitted search terms and
filters against the intended search. Match the answer’s record links to the returned hits
[S233 @2026-12-12]. Mark any archive or record-type detail supplied only by the assistant as
unverified [S236 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Running or previewing the Airtable deed agent sends the full deed text, including any identifying details of living or possibly living people, to Airtable and its AI provider. People with access to the summary field may see those details [S150 @2026-12-11], [S151 @2026-12-11]. Answer the privacy gate in `SKILL.md` before running the agent or its preview.

For a deed whose full checked text is already in its Airtable row, clear the gate where
required. In a separate long text field agent, use **Insert field** to reference the deed
text and ask for a draft summary [S150 @2026-12-11], [S175 @2026-12-11]. With **Run
automatically** off, select **Run agent** in the summary cell for that deed [S150 @2026-12-11].
Keep the full text and check any facts you use from the draft against the deed.

For a newspaper clipping already attached to its Airtable research-log entry, check that
the field agent reads the clipping’s attachment field. For a PNG, JPG or WebP clipping,
image analysis requires Airtable Labs enabled by an admin on a Business or Enterprise Scale
plan [S150 @2026-12-11]. Read the clipping by hand if image analysis is unavailable or the
clipping is only an image inside a PDF [S150 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Running the Airtable agent sends the clipping and any other referenced fields, which may contain names and details of living or possibly living people, to Airtable and its AI provider [S150 @2026-12-11], [S151 @2026-12-11]. Answer the privacy gate in `SKILL.md` before running it.

With editor access and the gate cleared where required, select **Run agent** in the
transcription cell for that clipping’s row [S149 @2026-12-11], [S150 @2026-12-11].
Check the plain-text draft against the clipping, especially where letters are blurred.

**Privacy gate:** <!-- privacy-gate: export --> Copying an Airtable transcription moves the notice text and any details of living or possibly living people it names from Airtable to a report on the user’s device. Answer the privacy gate in `SKILL.md` before copying.

Copy only the checked transcription into the local report after clearing the export gate
where required. Keep the clipping’s source citation with the text [S149].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Uploading or converting a clipping or PDF sends the file and any names, relationships or other details of living or possibly living people in it to Google. Check access to the source file, its folder and the resulting Doc. Answer the privacy gate in `SKILL.md` before uploading or converting a file that may identify them.

For a printed newspaper clipping or a scanned PDF, clear the gate where required, then
upload the file to Google Drive if needed [S179 @2026-12-11]. On a computer, right-click the
file in Drive and choose **Open with → Google Docs** [S178 @2026-12-11], [S180 @2026-12-11].
Use the Doc as editable working text and keep the original image or PDF. Read the original
page for line breaks, column order and table layout [S180 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify transfer rights for this copy, the exact Claude account and conversation receiving it through Anthropic, account data handling, who can access the inputs and output, and exactly what the service can return. Apply the consumer-chat rule where applicable. Clear the full image and filename, any prompt and any accessible conversation history or connected context together, including all identifying data anywhere in the clipping. Also obtain permission from each living or possibly living person the combined inputs could identify. Keep the clipping local if rights, destination, access, return scope or permissions cannot be verified. Apply the [consumer-chat rule](#verification--privacy-discipline) to the complete inputs and any accessible context before entry or attachment. Keep the work local if the combined material would be withheld from a public post. When that rule requires a fresh temporary chat, verify its exact mode, freshness and isolation before supplying any material. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

For a clipping you have permission to send to Claude, check the whole image, including neighboring items and captions. Attach only the cleared clipping to the verified Claude conversation. [S335]

If the converted Doc includes the clipping image, work in the editable text below it, as
shown in a clipping example from the available excerpt of Dyer’s demonstration [S177].

For a printed newspaper clipping that needs to stay on the device, use desktop Snagit to
capture the article. Open the capture in Snagit Editor and choose **Grab Text** from the
image’s context menu [S227 @2026-12-12]. Snagit runs this text recognition on the device
[S228 @2026-12-12].

Check words near folds or faded areas and restore the article’s line and paragraph breaks
from the page before using the text in the local research log. A clipping draft reported by
Dyer contained OCR errors and unwanted line breaks [S224†], [S225].

For Swedish witch-trial commissions, court books or police records, match the archive
reference to Riksarkivet’s **Översikt över publiceringar** on **AI i söktjänsten**
[S301 @2026-12-12], [S306 @2026-12-12]. Check the target volume for the **Text** panel in
the image viewer. A listed archive can still have untranscribed passages, pages or whole
volumes. Browse the original images for any gaps [S306 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A query sent through the connected assistant sends the names, places and other identifiers in the query to its provider and Riksarkivet. If the query identifies anyone living or possibly living, answer the privacy gate in `SKILL.md` first.

If the user already has the Riksarkivet beta connected, ask it to search the archive inventories
and available machine-transcribed documents, including some from the 1600s. Give a historical
surname, locality and record type. Narrow promising leads with a follow-up that names the court,
series or period. Open the linked original and confirm its archival reference and wording. Check
collection coverage and use the ordinary catalogue or browse the volumes when the assistant
finds nothing [S83 @2026-11-22], [S84 @2026-11-22].

**Privacy gate:** <!-- privacy-gate: publish --> A BillionGraves contribution sends images and names or other details of anyone shown or mentioned, including living relatives, to BillionGraves for use in its public database. Answer the privacy gate in `SKILL.md` before contributing.

For a BillionGraves contribution, use the desktop Dashboard’s upload section and select
the source type for a headstone photo, obituary, death certificate or funeral program.
Review Cemetery Intelligence’s extracted fields against the image [S36 @2026-11-20],
[S39 @2026-11-20]. For headstone photos taken in the app, check whether the account offers
automatic transcription. The app can release photos into the public transcription queue
even if you choose self-transcription [S40 @2026-11-20]. Use a local reader for material
you need to keep private.

**Privacy gate:** <!-- privacy-gate: publish --> Saving a gravestone correction sends the changed inscription fields to BillionGraves for display on its record. Those fields may name living or possibly living people, including relatives named on the stone. Answer the privacy gate in `SKILL.md` before saving a correction that may identify them.

For a machine-transcribed BillionGraves headstone, use the photograph to establish the
inscription [S193 @2026-12-11]. If a field needs correction, clear the gate where required,
sign in and open **Edit Record** on the individual’s record [S194 @2026-12-11]. In **Record
Info**, change only verified fields, choose **Save Changes**, then return to the record and
confirm the corrected value [S195 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: publish --> A depeve contribution sends the certificate image and any corrected names, dates or relationships to depeve for its shared register database [S133 @2026-12-11], [S134 @2026-12-11]. Document text fragments can go to Google Gemini for date parsing [S134 @2026-12-11]. If the image or correction could identify anyone living or possibly living, answer the privacy gate in `SKILL.md` before submitting it.

Before contributing a historical civil-registration certificate to depeve, check that the
applicable register period has elapsed for the most recent personal entry on the scan and
that you have permission to publish the image. Uploading grants depeve a license to store
and display the scan [S134 @2026-12-11]. Use a local reader for a certificate you need to
keep private.

Sign in to depeve and upload the eligible certificate scan for transcription after clearing
the gate where required [S133 @2026-12-11], [S134 @2026-12-11].

Check the draft transcription against the certificate image. Confirm that depeve has
activated the account [S134 @2026-12-12]. According to CompGen, only authorized users
can edit the transcription [S250† @2026-12-12]. Save a verified correction in depeve
only if the account can edit that transcription and after clearing the gate where required
[S133 @2026-12-12], [S134 @2026-12-12]. If editing access is unavailable, keep the
verified reading in local notes.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A page sent to the PERO OCR demonstration app can disclose living people’s details in the page image and transcription corrections to Brno University of Technology. Answer the privacy gate in `SKILL.md` first.

Try the PERO OCR demonstration app on a sample of historical Latin-script print. Its
documented handwriting scope is mainly Czech [S41 @2026-11-20], [S42 @2026-11-20]. For
Russian or Ukrainian Cyrillic handwriting, choose a reader with a model for the script and
check the sample’s letters and names against the scan before running more pages.

For 18th–20th-century Russian manuscripts, print or typescript, try the Apache-2.0 model
`achimrabus/crnn-ctc-russian` with Polyscriptor’s local PyTorch reader. PyLaia cannot load the
checkpoint [S96 @2026-12-06]. Give the reader an individual line crop. It converts the crop
to grayscale and scales it to 128 pixels high, preserving its proportions. For a full page,
use `batch_processing.py` with the `crnn-ctc` engine and the `kraken-blla` segmenter. The
default `hpp` segmenter can miss lines on complex layouts [S96 @2026-12-06].

Check pre-reform letters and word-final *ъ* against the scan. The model can render pre-reform
text in either pre-reform or modern spelling [S96]. Its reported 6.92% character error rate
describes its own validation set. Inspect overlapping lines, marginalia, stamps, tables and
abbreviated administrative wording closely [S96].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Submitting images to the hosted HTRflow demo gives Riksarkivet’s app on Hugging Face the scans and any names, relationships or other details of living or possibly living people in them [S304 @2026-12-12]. Check who can access the images and results and answer the privacy gate in `SKILL.md` before submitting such images.

For a Swedish manuscript trial, open Riksarkivet’s **HTRflow App** on Hugging Face
[S301 @2026-12-12], [S303 @2026-12-12]. Clear the gate where required, then upload up to
five images at a time under **Transcribe** [S304 @2026-12-12]. Choose the single-page or
spread pipeline for Swedish. Both use Swedish Lion Libre. The demo also offers separate
Norwegian, English and medieval pipelines [S305 @2026-12-12]. Select **Run HTR**
[S304 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Uploading scans sends the images and any names, relationships or other details of living or possibly living people in them to Transkribus. Check the source’s reuse terms before uploading. If the image may identify a living person, answer the privacy gate in `SKILL.md` first.

For a one-page handwriting trial in Transkribus [S156 @2026-12-11], clear the upload gate above
where required. On the web app’s Home page, choose the language under **Quick Text Recognition**
and submit one representative page image [S157 @2026-12-11], [S158 @2026-12-11].
The app saves the page in its **Quick Text Recognition** collection [S157 @2026-12-11].
Check the result against the image before running more pages. If the hand needs a specialist
model, select that model for the next trial [S158 @2026-12-11].

For a Swedish running text handwritten in the 17th, 18th or 19th century, select
**The Swedish Lion I** (Transkribus model ID 55158) for the one-page trial
[S301 @2026-12-12], [S302 @2026-12-12]. Choose **Open in Transkribus** from the model’s
catalogue entry [S302 @2026-12-12]. After clearing the Transkribus upload gate above where
required, submit one Swedish trial page.

For a letter in Hungarian handwriting from the late 19th or early 20th century, try
**Hungarian handwriting 19th–20th Century 2.0** (Transkribus model ID 347385)
[S287 @2026-12-12], [S289 @2026-12-12]. If you reached the older model’s saved example,
switch to the 2.0 catalogue page for the trial [S288 @2026-12-12], [S289 @2026-12-12].
Clear the Transkribus upload gate above where required, then submit one representative page
under **Try this model** [S289 @2026-12-12]. Check names and uncertain words against the
submitted image before translating the reading.

If a Transkribus draft of a metrical-register spread mixes neighboring cells, inspect its
table regions and correct baselines that cross cell borders [S265 @2026-12-12]. If the
whole-spread draft still mixes cells, test separate column crops with the same model
[S263 @2026-12-12]. After clearing the Transkribus upload gate above where required, submit
the column crops as separate image pages [S200 @2026-12-12]. Check both readings against the
original cells before choosing an input for the batch.

For a handwritten Yiddish document, clear the Transkribus upload gate above where required
and try one page with a Yiddish handwriting model that returns text in Hebrew characters,
such as **The Dybbuk for Yiddish Handwriting** [S191 @2026-12-11]. Check the result on the
image before translating it.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Pasting the Yiddish transcription sends its text, including any names or private details about living or possibly living people, to Google Translate. Answer the privacy gate in `SKILL.md` before pasting material that may identify them.

Following the suggestion from the available excerpt [S190 @2026-12-11], use the translation
for the gist. Clear the gate where required, then paste the checked Hebrew-character text
into Google Translate with **Yiddish** selected as the source language [S192 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: publish --> Posting a Yiddish document excerpt discloses the image and any details of living or possibly living people in it to the translation group and anyone else who can see its posts. Check the source’s sharing terms and answer the privacy gate in `SKILL.md` before posting an excerpt that may identify them.

For a passage that needs a more precise translation, clear the gate where required. Following
the suggestion from the available excerpt [S190], ask a Yiddish translation group to read the
handwriting. Post only the part of the image needed for that reading.

For a Transkribus batch that needs a specific model, clear the upload gate above where
required and gather the scans in a **Desk** collection [S169 @2026-12-11],
[S158 @2026-12-11]. In **Models**, filter public text recognition models by language, then
match the model descriptions to the script, period and handwritten or printed material
[S170 @2026-12-11]. In the collection, select the trial pages and use **Process with AI**
to choose that model and start recognition [S158 @2026-12-11]. Check the readings against
the images before running the model on the rest.

For a page with nested family groups, use a Transkribus Smart Extract model only if you
already have access to one trained to return those groups [S237 @2026-12-12],
[S238 @2026-12-12]. Clear the Transkribus upload gate above where required, then submit one
representative page. Check the extracted group boundaries and each person’s placement against
the wording and layout on the scan. If you lack a model trained for those groups, read them by
hand. Use any existing Atlas layout and person tags as cues for that reading [S238 @2026-12-12].

After clearing the Transkribus upload gate where required, upload the multipage probate or
pension PDF as one document. Transkribus imports each PDF page as a separate page image
[S215 @2026-12-11], [S200 @2026-12-11]. After a successful trial, select the remaining pages for
one recognition job and check the job’s status before searching its output [S201 @2026-12-11].
Keep the original file and its page locators.

Read the model’s listed Character Error Rate (CER) as its character-level error percentage
on its validation pages [S215 @2026-12-11], [S202 @2026-12-11]. Compare candidate models on the
same representative pages against a checked reference. Prefer the lower error rate on that
sample when it also reads the names, dates and other decisive fields correctly
[S203 @2026-12-11].

For faint or difficult lines, try the optional **Language Model** setting if the chosen
Transkribus model offers it [S215 @2026-12-11], [S201 @2026-12-11]. Compare the same lines with
the setting on and off. Keep the setting that reads the visible wording more faithfully and
leave words unresolved when the scan cannot distinguish the alternatives.

For a pension form with both printed headings and handwritten entries, test an available
Transkribus **Super Model** on one representative page. It can recognize both forms of text in
one pass [S215 @2026-12-11], [S204 @2026-12-11]. Check the printed labels and handwritten answers
against the scan before processing the full packet.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A Transkribus search sends the entered names, dates, places or other identifying terms about living or possibly living people to Transkribus. Answer the privacy gate in `SKILL.md` before submitting such a query.

Search the recognized probate or pension packet in Transkribus for the name, date, place or
phrase you need after clearing the search gate where required. **Fulltext Search** starts across
accessible collections. Filter results to the document title and collection, then open the
matching page and read the hit on its image [S215 @2026-12-11], [S206 @2026-12-11].

If an expected word may be misread, use a traditional recognition model and enable
**Smart Search** before launching recognition, if the account offers it. Smart Search
looks in saved alternatives as well as the displayed text. A manual edit saved as the
latest version removes those alternatives from search [S215 @2026-12-11], [S205 @2026-12-11].
Search for the expected word before saving manual edits, clearing the search gate where
required. Use the image to decide between the hit and the displayed reading.

For Russian transcription in Transkribus, locate **Russian generic handwritten and typed 1**
(model ID 148545) and select **Open in Transkribus** [S97 @2026-12-06]. Use it for Russian
manuscripts or typescripts from the 18th–20th centuries. The catalogue preview is labeled a
saved example, and the reported error rate comes from the model’s own validation set
[S97 @2026-12-06]. Clear the gate above before submitting a scan that might identify a living
person.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Saving Transkribus corrections or tags sends changed wording and tagged names, places or dates that may identify living or possibly living people to Transkribus. Collection members can view them in a shared collection [S155 @2026-12-11]. Check the collection’s audience and answer the privacy gate in `SKILL.md` before editing a page that may identify a living person.

For a page already in Transkribus, check the text regions and correct the machine reading
against the image after clearing the editing gate where required. Then highlight each personal
name, place and date as written and apply its textual tag in the editor
[S153 @2026-12-11], [S154 @2026-12-11]. Check both the tagged words and their categories
against the image before using the tags as an index.

After clearing the Transkribus editing gate where required, tag a literal abbreviation in
the editor and enter its verified expansion as an attribute. Use the tagging window’s
superscript style on the raised letters visible on the scan [S215 @2026-12-11],
[S154 @2026-12-11]. Keep the abbreviated form in the transcript.

### Translate a genealogy webpage

If the site has no English-language option, check whether you can select the words as
webpage text or whether they appear only in a browsable scan. Translating the surrounding
page leaves writing inside the scan unread. Transcribe that writing before translating it
[S218], [S220].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Chrome page translation sends webpage text to Google Translate, including any names or other details of living or possibly living people on the page [S220 @2026-12-12]. Answer the privacy gate in `SKILL.md` before translating a page that may identify them.

On desktop Chrome, clear the gate where required, then right-click the webpage and choose
**Translate to English** if English is the target shown. Otherwise use Chrome’s translation
controls to select English. Use the result for the gist of the page [S218 @2026-12-12],
[S219 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Pasting a webpage excerpt into DeepL sends the selected text and any names or other details of living or possibly living people in it to DeepL [S222 @2026-12-12]. Answer the privacy gate in `SKILL.md` before pasting an excerpt that may identify them.

For a selectable passage, use the free DeepL web translator only for text without personal
data [S222 @2026-12-12]. After clearing the gate where required, paste just the needed passage
into DeepL’s web text translator and select English [S218 @2026-12-12], [S221 @2026-12-12],
[S223 @2026-12-12]. Use the translation for the gist [S218 @2026-12-12].

## What to never trust or delegate (verify, or don't)

Each of these is a documented failure, not a hypothetical.

- **Record existence or retrieval by a bare LLM.** With no verified browsing it invents both the record and its citation — "AI assistants are not search engines," and they inconsistently open even a public link. Supply the record, then verify the output against it. (DNAeXplained)
- **Transcription and translation.** Verify names, dates, places, numbers and legal descriptions against the image, then check how each verified field was translated [B1], [S6].
- **Cultural, religious and naming interpretation.** Compare each relationship word with the document’s language and form, including the distinction between Spanish *madrina* (godmother) and *madre* (mother) [B6]. In a ketubah, a reported misreading dropped a name element and assigned the wrong father [B42]. Keep both scripts and ask a reader familiar with the document to check the relationship before entering it.
- **Period and foreign kin or status terms given their modern sense.** Write the literal term next to the gloss, and leave ambiguous readings open. Dutch *nicht*/*neef* can mean niece/nephew or cousin ([also](https://www.youtube.com/watch?v=b_JtDaDF6y4)). In a land-lottery draw, an 'orphan' may only have lost a father. In older English, 'Dutch' can mean German-speaking, and 'fl.' marks an active period, not a lifespan. Check an AI gloss against a dictionary from the record's own period. For Spanish, [Ryskamp](https://www.youtube.com/watch?v=_YP7JKXjthk) points to the RAE's historical-dictionary collection (NTLLE); other languages need their own period sources. None of these terms settles a relationship or origin by itself. ([GeneaVlogger](https://www.youtube.com/watch?v=R2fzEjKl2QI), [Thomsen](https://www.youtube.com/watch?v=C2_9AVcodcg), [Louden](https://www.youtube.com/watch?v=5_kZB9XyA8c), [Genealogy Gems](https://www.youtube.com/watch?v=Pbo5Gm5qSx8))
- **Status or trade words next to a name.** Look up the term in a regional glossary. In two reported church-book readings, *Insten* described a labourer on an estate and *Schmieds* identified the father as a smith; treating either as a personal name changed who appeared in the family [B78], [S34]. Enter the term as status or occupation and repeat the name search without it.
- **Parentage and chronology.** Trace each relationship to the wording of the record and compare the event dates. A hint reviewer reported that the assistant rejected a child born shortly after the father died, overlooking conception before death [B19]. Leave a proposed relationship open until evidence identifies the parents [B38].
- **Same-name disambiguation.** AI conflates two people sharing a name — you catch it via an impossible chronology, and professionals separate them by land boundaries, witnesses, and occupations. Anchoring the assistant to a person's unique ID reduces but does not eliminate this. (Legacy Tree; Genealogy Gems)
- **AI narrative that reads the INDEX, not the image.** Ancestry AI Stories draw on indexed fields and can re-use OLD index errors already corrected elsewhere, producing generic narrative (a Genealogy TV / FamilySearch critique of a fast-evolving generative feature). Open the underlying image. (Genealogy TV; FamilySearch)
- **A record HINT before its facts are verified against the actual record.** Confirm the suggested dates, places, and relationships match the record — and open the image, not the indexed summary — before attaching. Even "highly accurate" hints are "not perfect." (FamilySearch)
- **Extractions that change the record's event or date type.** Keep the type of event and date the entry actually records. A parish burial date is not a death date. 'Received into the congregation' may follow an earlier baptism somewhere else. A baptism 'of necessity' does not show that the child died. A delayed certificate's filing date is not the birth date. An annual report's title year may differ from the period it covers, and an 'on this date' newspaper item carries a later date. Keep qualifiers such as 'Mary late X' (an earlier surname). Search for the missing event record rather than inferring it. Motivated by [Tanner](https://www.youtube.com/watch?v=xOWgEolt7-g), [Brown](https://www.youtube.com/watch?v=_ij26t85WY8), [Ryskamp](https://www.youtube.com/watch?v=_YP7JKXjthk), [Lisson](https://www.youtube.com/watch?v=LHxFLXvGnx4), [Melick](https://www.youtube.com/watch?v=5dVcyQRtbTo) and [GeneaVlogger](https://www.youtube.com/watch?v=-CxvuPelZ4I). These are single examples, not rules for every register.
- **A rank's seniority date taken as the promotion date.** In compiled summaries of Russian imperial civil-service files, one promotion can carry two dates: the date of the promotion and a stated seniority (*старшинство*) date, which can be years earlier. Put each in its own field with the literal wording. Do not put the seniority date on a timeline as the event, and do not use it to place the person in a post at that time. Verify the dates in the service list if available. The cited Perm summaries give promotion and seniority separately but do not show the original lists or how seniority was calculated [B79].
- **Claims to have read a source.** Verify access and match any reported error or quotation to the original passage. One assistant supplied proofreading corrections for a page it had not retrieved [B43].
- **Colorized, restored, or generated images as evidence.** See the image section below — these are derived artifacts, not documentation. (James Tanner; Genealogy TV; Aimee Cross)
- **Citation style.** Gather the source fields and consult the cited style guide for details such as page abbreviations before applying the format [B31].
- **An AI summary or abstract that omits or mislabels fields.** A fluent platform summary of a deed or mortgage can name the parties but leave out their residences, the consideration, the land description and the witnesses. It also won't link other deeds on the same page or for the same parcel. Take those fields from the image or transcript yourself. A small consideration is only a lead toward kinship. Also, don't let an abstract call a list's dollar figures wealth or tax, or treat a signer's mark as proof of illiteracy, until the document explains them (for amounts, also check the governing statute). A reported list recorded jury mileage payments [B51]. Read the heading, statute and payment unit before interpreting a dollar figure; compare the other signatures and check whether the form provided only a space for a mark [S35].
- **Technical drawings requested as generated images.** "Generate an image" of a metes-and-bounds plat yields artistic pixels — accurate output needs a code path plus a human who understands deed mapping. (Family Locket)
- **Final evidentiary judgment / GPS compliance.** AI drafts proof arguments; humans rule — even FamilySearch's own stance is to leave conflicting-record judgments to people. (FamilySearch; Legacy Tree)

- For a U.S. naturalization record, record the exact document type as printed, including a declaration of intention, petition, certificate, oath or order. Record the date and court for that document, and distinguish a filing from any stated disposition or outcome. Check which requirements and exemptions applied. Filing a declaration became voluntary on December 24, 1952. If a declaration was required, look for earlier filings in other plausible courts as well as the court named on the record. If you find only a declaration, record the filing and leave citizenship unconfirmed. [S333]

For an AI deed abstract, check the deed’s wording for any land expressly excluded from the
conveyance. Give each exclusion a separate entry with its page locator and carry it into any
parcel match or plat based on the abstract [S241], [S242].

When a deed abstract assigns heirs to one of several family branches, match each proposed
parent–child link to the clause in the deed or will that supports it. In one reported case,
the chatbot attached two heirs to the wrong branch even with the will and deeds supplied [S243].

For an AI-drafted inquiry about a German personal papers collection (*Nachlass*), open the
intended archive’s own holdings overview and finding aid. Confirm the collection title and
call number (*Signatur*) together before retaining them in the draft [S239], [S240]. If the
reference comes from another archive’s site, leave it out of the draft until you verify the
holding institution [S239].

When a chatbot links to a church register inventory, check the parish, denomination and
years in the listed entries before relying on its coverage claim [S263 @2026-12-12]. For
Penza’s Alexander Lutheran Church, the archive’s holdings overview lists metrical books
for 1892–1920 in fond 182, so an AI answer citing that fond for an 1838 Lutheran register
still needs a source for that year [S267 @2026-12-12].

For a FamilySearch **Computer-Generated Trees** entry, trace each proposed relationship to
the historical records used to build the tree [S181 @2026-12-11], [S182 @2026-12-11],
[S183 @2026-12-11]. When a matching record hint points to a record the tree used, count that
record once. Leave the relationship open if the supporting records do not establish it.

Check parentage in a chatbot’s introductory summary against the marriage-license image,
even after verifying the transcript that follows. In an example reported by Dyer, the summary
added a mother absent from the transcript and the license [S224†], [S225]. Leave the parent
field blank if the image gives no such relationship.

When a chatbot agrees with your challenge to a record reading or an identity judgment, treat
its revised answer as provisional [S175], [S176]. Check the disputed reading or proposed link
against the original records before updating your research notes. Leave the point open if
the records do not settle it.

For an AI draft abstract of a tax list, match each proposed heading to the headings on the
original and check which column supplied each value. If the draft invents headings or entries,
rebuild the table from the list’s own headings and abstract the rows by hand [S148]. In one
reported tax-list attempt, Claude supplied headings and details absent from the source [S147].

When screening a batch of memorial-card scans for duplicates, use a local OCR tool such as
Tesseract to shortlist existing entries by the deceased’s given name, surname and both dates
[S209], [S210].
If the card itself has no birth date, shortlist by both names and the death date [S209].
If only the OCR missed a date, read it from the image before comparing. Set a scan aside as a
duplicate only after comparing the cards themselves. Keep a distinct card even if it names
the same person.

In a table extracted from memorial-card OCR, trace the place of death to the line on the
card. Correct the OCR text and the table if the image gives a different reading. In a
reported trial, a complete table carried forward the OCR’s misreading of the place of
death [S209].

When checking a deed transcription, inspect each signature area for a signer’s mark
taken for initials and for any omitted wording next to or below it. Record the mark
as a mark and retain the words as written [S212], [S213]. In one reported reading,
the model rendered strokes as a letter and omitted the nearby mark notation [S212].

In AdatbázisokOnline’s 1828 Hungarian conscription search, read **MI magabiztosság küszöb**
as a cutoff for machine name matches [S173 @2026-12-11]. Use the machine readings beside the
image to locate entries. Read each name you use from its handwritten row, even when the hit
clears a high cutoff [S172 @2026-12-11], [S174 @2026-12-11].

When a machine translation of a Latin quotation makes little sense, compare the wording with
the likely source passage in context. The quotation given in Kyläkoski’s example omits
*arbitrium* from Horace’s *Ars Poetica*, lines 71–72 [S129], [S130]. Keep the document’s
wording in the transcript, cite the parallel separately and leave the cause of the variation
open unless there is evidence for it.

When a short machine translation and a longer translation overlap, align the same clause
in both. Trace differences in names, parcels and amounts to the source-language text used
for each version, then check disputed words on the original image. Leave missing or
illegible wording unresolved. In the published Martaizé example, the longer English
translation lists a payer absent from both the shorter translation and a separately
published French excerpt [S131], [S132].

When a machine-translated French burial age disagrees with the transcription, read the
number words on the image before estimating a birth year. In one published example the
translation implied 90 while the transcribed *quatre vingt-six* and the archives’ reading
support an age of about 86 [S187], [S188], [S189]. Carry competing birth estimates only when
the source wording supports competing ages.

When reviewing an AI source analysis of a marriage record with a photocopy and a
clerk-certified typed transcript, mark where each part begins and check the classification
of each part [S196]. If the photocopy faithfully reproduces the original, treat it as
equivalent to that record [S197], [S198]. Classify the typed transcript as derivative even
when certified [S196], [S197].

In Georgia's 1827 land lottery, an entry for a man's "orphans" does not by itself show that he
had died. The act of 9 June 1825 let the wives and children of men absent from the state for
three years draw as though they were widows and orphans [S3], [S4], [S5]. Before searching for
the father's death or probate before 1827, check the act's categories and look for evidence
that he had left Georgia.

On a MyHeritage **Names & Stories** result from OldNews.com, use the AI-generated summary
and extracted fields to locate the article. Find the separate article-text snippet when
present, and check names and relationships on the full scanned page before citing the
article [S43 @2026-11-20], [S44 @2026-11-20], [S45 @2026-11-20].

Check the user’s account for MyHeritage Omni or OldNews Pro access to the full page on
OldNews.com [S46 @2026-11-20], [S47 @2026-11-20]. If access stops at the index, use the
newspaper title, issue date and place to find the page in another archive.

For an indexed newspaper date, read the notice and the issue date before filing it [S65]. If the
notice gives only a relative day such as “last Thursday,” record the wording and the issue date
and label any calendar day you calculate. Check whether the item was reprinted or carries its
own dateline before choosing the reference date. If the notice gives only an age, keep the age
and allow for whether the birthday had passed when estimating a birth year [S65], [S66].

When a Names & Stories result supplies full OCR, use it to find the rest of the passage around
the snippet. Treat both as machine text and transcribe wording from the scanned page
[S67 @2026-11-22], [S68 @2026-11-22], [S69 @2026-11-22]. On a MyHeritage **Marriages from
Newspapers** entry, use **View full newspaper page** to check the story in context and recover
details omitted from the extracted fields [S70 @2026-11-22].

When an OCR search misses, check whether the host carries the exact newspaper issue and repeat
the same name and place query on a second host. If the second search finds the item, use its
issue and page to check the first host’s copy. Log a search miss when the first host has the
page. In a reported comparison, one host retrieved an article that other hosts carrying the same
issue failed to return [S71]. Differences in machine text can affect retrieval [S72].

A Chronicling America **All of these words** hit can place a given name and surname anywhere on the same page. Locate both words on the scan and count the hit as a match only when the printed item uses both to name the same person. [S337 @2026-12-20]

For a MyHeritage **United States Consolidated Federal Censuses** hit, open **See variations from
sources** and follow the links to the individual census records. Check each household and the
identifying details on that year’s image before accepting the proposed link across years
[S73 @2026-11-22].

If a name is missing from MyHeritage’s initial 1950 census AI index, search the underlying
schedules by enumeration district. MyHeritage filtered suspect machine readings out of that
index [S74]. Use the address and enumeration district maps or descriptions to choose which
district images to inspect [S75].

**Privacy gate:** <!-- privacy-gate: publish --> A name suggestion sends the corrected name and its association with the newspaper item to MyHeritage and can make it searchable by other users. Answer the privacy gate in `SKILL.md` first if the suggestion identifies anyone living or possibly living.

For a misread name in a MyHeritage newspaper result, verify the name on the scanned page. If the
result offers a correction control, submit an alternative name only after clearing the gate
above. The original indexed name and the searchable member contribution can coexist. Cite the
issue and page for your reading [S65 @2026-11-22], [S85 @2026-11-22].

## Prompt-craft that practitioners found works (the reusable core)

1. **Feed a COMPLETE source folder, not isolated questions.** Hand over the whole transcribed folder and ask for working *artifacts* — research log, plan, timeline, corrected family group sheet, proof statements — not one-off Q&A. (Denyse Allen)
2. **Use a fixed instruction skeleton.** *Role / Goal / Text / Task / Format* for records tasks, or *Task + Context + Desired-output + Known-facts*. Specificity drives quality. (Family Locket; Genealogy TV)
3. **Seed known facts for calibration; read a target entry blind first.** Supplying the ancestor's known name, residence, and dates improves name recognition and lets you catch errors. **Start with a document whose facts you already know as a calibration baseline** — if the model misreads a record you *can* check, you know how much to distrust it on one you can't. (Genealogy TV; Family Locket) A target entry is different: an entry the user hopes is one particular person, as when they ask whether an ancestor appears on a page. There, naming the sought person may pull an ambiguous reading toward that name; the pitfalls below note that models substitute a familiar name seen earlier. Read a target entry in this order. First, read it in a new conversation that has not seen the sought names, relationships or dates. Second, for each uncertain field, record the best reading, the alternative readings and the reason, such as a letter shape or a damaged stroke. Only then compare the sought person with every alternative, searching each name form as its own lane as in [corpus-seeded-name-search.md](corpus-seeded-name-search.md). Label any name-seeded pass "assisted" in the research log, including one the user asks for. It is never the only reading behind a match, and an assisted reading that agrees with the blind one is not proof: both are readings of one image. (The target-entry order is Kinprove synthesis.)
4. **Give explicit transcription instructions.** "Identify this as a [deed/newspaper], transcribe exactly, preserve line breaks and original spelling, do NOT hallucinate, flag uncertain words." For a hard word, a letter-by-letter reading can show which letters are in doubt, but a same-chat "ignore your previous attempt" re-ask is not a check: settle the word against the image. (Genealogy Gems; Denyse Allen; Family Locket)
5. **The uncertain-name worksheet trick.** Ask the model to leave blank spaces sized for uncertain names, turning the transcription into a printable correction worksheet — names are the worst-predicted tokens because they're least inferable from surrounding text. (Genealogy Gems)
6. **Work in sections.** Process a long probate packet page by page, preserving page identifiers. Once each reading is checked, query the dated extracts across the packet and follow the citations back to the relevant page [B15].
7. **Prefer the developer / grounded surface.** Gemini in **Google AI Studio** transcribes better than the Gemini chat app, whose hidden system prompts inject interfering formatting (watch: AI Studio may default to Nano Banana, an *image* model — switch to a text/reasoning Gemini). Use **NotebookLM** to constrain answers to supplied documents, and prefer source-grounded/web-research modes over ungrounded custom GPTs. (Family Locket; James Tanner)
8. **Instruct it to STOP rather than invent.** Tell the model to say it doesn't know instead of filling gaps, and define domain rules explicitly *before* asking it to apply them. (James Tanner)
9. **Demand a source, citation, and page number for every claim** — plus "what's missing?" and "argue both sides." When summarizing a long report, require page numbers so the evidence stays relocatable. (James Tanner; The Diehl on Genealogy)
10. **For technical output, request CODE or a diagram, not an image.** "Write and run a Python plotting script" for a plat — and explicitly pick the Thinking/reasoning model, because auto-mode picks the fast one. (Family Locket)
11. **Save reusable "skills" / templates the AI checks against each run.** A script, abstract, or citation template keeps repeated prompts from drifting, since the model re-assembles each response from scratch. (Denyse Allen; Genealogy TV)
12. **Use strict, command-style language and skip politeness** — the AI has no emotions, and imperative phrasing keeps you aware it's a tool. (James Tanner)
13. **Privacy gate:** <!-- privacy-gate: export --> A GEDCOM index or obituary extraction can name living relatives; answer the privacy gate in `SKILL.md` before exporting it to a spreadsheet. **Verify large batches in Excel.** Export a big structured extraction (a GEDCOM index, obituary fields) to a spreadsheet and check row counts and filters, because LLMs silently drop or invent data in the *middle* of a large input rather than raising a capacity error. (Genealogy TV — Little & Thompson)
14. **Run two strong models and diff to find the uncertain tokens.** Transcribe or translate the same record with two different models; the diff points straight at the uncertain tokens. It is neither verification nor corroboration: settle each disputed token against the image, and do not feed both models one draft. (Kitty Cooper)

The available excerpt of a 2025 genealogy presentation described using Perplexity Spaces with selected files or websites. When reviewing an answer already in hand from that workflow, compare its citations with the intended source list. Flag sources outside that list and verify the details you use in the original files or sites. The source description is based on the available excerpt. [S342]

When comparing burial-register drafts, judge each disputed field against the entry image and its heading. Leave fields blank where the register gives no value. If the register repeats the burial with different details, retain both checked readings with their page and entry locators and leave the conflict visible. [S336]

When summarizing a supplied county-history page from its checked transcription, put verbatim
extracts in brackets and keep paraphrases outside them. Match each bracketed passage word for
word to the page image before quoting it in the local research log [S152].

For a genealogical translation, start from the checked source-language transcript. Give a
literal translation first. Preserve names, dates and stated relationships, and carry unreadable
gaps into the corresponding places in the translation. If the reader needs smoother prose,
give it separately and keep the gaps visible in both versions [B43].

For a supplied image of a historical record about deceased people, give four separate outputs.
Describe visible features, then produce either a verbatim transcript or an abstract as requested.
Identify which details bear on the research question and put possible interpretations in the
last output. Keep interpretations out of the description and reading [S118].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Sending a probate PDF to an external AI reader discloses names, relationships and estate details about anyone mentioned, including living or possibly living people, to the tool provider. Answer the privacy gate in `SKILL.md` before attaching it.

For a supplied probate PDF, ask for an alphabetical table of names, exact relationship wording
and page locators. Check each stated relationship to the deceased on its cited page [S52].
Record estate roles in a separate column and leave an unstated relationship blank, even if the
person receives a bequest [S53].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Pasting obituary text sends names, relationships and other details of living or possibly living people in the notice to OpenAI. Answer the privacy gate in `SKILL.md` before pasting text that identifies them.

Prepare a checked transcription of the obituary. Clear the gate where required, then paste
the checked obituary text into ChatGPT. Ask for one row per explicitly stated pair, including
relationships between people other than the deceased. Use four columns named **Person 1**,
**Person 2**, **Relationship** and **Quote**. Check each quote against the transcription and
keep the row only when those words state the relationship for that pair [S128].

For an unfamiliar implement in an obituary, clear the obituary gate above where required.
Give ChatGPT only the term as printed and the checked words describing the implement’s
construction and use. Include any dimensions, materials or working parts the notice gives.
Ask what the term refers to and how the stated construction and use support that reading
[S171]. Keep the explanation provisional until a period technical source supports it.

**Prepare the scan before transcription.** If scanning from the original, align the page and
start at 300 pixels per inch. Scan at higher resolution if the writing is small or faint
[S29], [S30]. Work on a copy. Rotate a postcard into reading orientation and crop to the
message [S29]. For a complex multi-column page, make one reading crop per column where the
columns can be read separately [S29]. Keep the full page for checking headings and entries
that span columns.

Before OCR, trace the article from its headline on the full newspaper page and check the automatic crop against the printed boundaries. Follow continuations across columns or pages. Make separate crops for disconnected parts, keep them in reading order and flag any continuation you cannot inspect. The 2023 American Stories release left separate article boxes unjoined. [S334]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The passage, any sample and the prompt’s notes go to the selected AI transcription provider. They may disclose names, relationships or other details of living or possibly living people. Answer the privacy gate in `SKILL.md` before sending them.

For a will attestation that still needs a reading after the blind pass, clear the gate where
required. Give the chatbot the names and roles already verified on the page, marking which
name is the testator and which names are witnesses. Ask it to transcribe the remaining clauses
[B43]. Label the result as an assisted reading and verify it against the manuscript.

For a mixed-language page, clear the gate where required, then send the passage and any needed
sample to the transcription tool. In the prompt, name both languages, such as German and Latin,
and point out layout clues you can see, such as underlined surnames [S217]. Keep the language
changes and underlining in the transcript. On a blind reading, keep expected names out of the
prompt and sample.

Read each date on the image, including any date the draft marked `[illegible]`. In a parole
document reported by Dyer, the draft misread one date and marked another legible date as
unreadable [S224†], [S225].

To revise a checked draft, clear the transcription gate above where required. Give the chatbot
each corrected reading with its location on the page, as in the prompt
reported by Dyer [S224†], [S225]. Put a proposed reading of an unclear signature in square brackets
with a question mark, such as `[name?]` [S226]. Compare the revised draft with the previous
version and check each changed line on the image.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify reuse rights for the PDF, the exact ChatGPT account and conversation receiving it through OpenAI, the required mode, who can access the inputs and output, and exactly what can be returned. Apply the consumer-chat rule and confirm a fresh temporary chat where required. Clear the full PDF, including every page image and any metadata, the exact filename, the prompt and any context available to the conversation, including all identifying data. Also obtain permission from each living or possibly living person the inputs could identify. Keep the work local if image access, rights, destination, mode, context, return scope or permissions cannot be verified. Apply the [consumer-chat rule](#verification--privacy-discipline) to the complete inputs and any accessible context before entry or attachment. Keep the work local if the combined material would be withheld from a public post. When that rule requires a fresh temporary chat, verify its exact mode, freshness and isolation before supplying any material. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

**Privacy gate:** <!-- privacy-gate: third-party-tool, upload --> Before sending a correction, verify the exact ChatGPT conversation receiving it through OpenAI, the required mode, access and exact return scope. Apply the consumer-chat rule to the entire correction, page and line locators, any source material supplied again and all context the conversation can use. Clear all identifying data in those combined inputs and obtain permission from each living or possibly living person they could identify. Keep the correction local if the destination, context, access, return scope or required permissions cannot be verified. Apply the [consumer-chat rule](#verification--privacy-discipline) to the complete inputs and any accessible context before entry or attachment. Keep the work local if the combined material would be withheld from a public post. When that rule requires a fresh temporary chat, verify its exact mode, freshness and isolation before supplying any material. Verify the exact transcription draft and necessary source pages in that verified conversation. If either is absent, clear the precise copy and filename and any text or attachment needed to supply it, together with the correction. Keep the revision local if the required material or conversation cannot be verified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

For a scanned PDF, verify that the exact ChatGPT account and mode can read the relevant page images. If you cannot confirm image access, read the scan directly. Submit the cleared PDF and page-specific transcription prompt to ChatGPT. Check the draft on the source image and note corrections by page and line. If you revise the draft with ChatGPT, verify that the exact cleared draft and source pages are present in the cleared conversation. If absent, including in a required fresh chat, after clearing the combined inputs, supply only the verified and cleared draft and source pages. Keep the correction local if the material or attachment control cannot be verified. Once the draft and pages are present, send the cleared page-and-line correction to ChatGPT and check the revised wording on the image. The source description is based on the available excerpt. [S341]

For a chatbot’s census extraction, locate the person’s or household’s row on the original
page and follow it across to the exact column heading for each value [S52], [S54]. If the page
lacks headings, find them on another page of the same schedule before assigning fields [S55].
Record the row and column for each correction.

Settle differences between a model’s transcription and your own using the image. In Family Locket’s comparison, the typed reference had regularised a spelling that the model preserved [S6 @2026-11-12]. When preparing a reference transcript, turn off automatic spelling corrections and retain the original spelling [S7 @2026-11-12].

For a hard hand, compare each line of the HTR draft with its linked line on the image [S8 @2026-11-12]. If a chatbot edits the draft, diff both texts and verify every change on the image, including changes that make an unfamiliar reading look more plausible [S9 @2026-11-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Sending a pension page and its machine transcription gives the chatbot provider the scan and text, including any names, relationships or other details of living or possibly living people. Answer the privacy gate in `SKILL.md` before sending either to the chatbot.

If the chatbot struggles with a pension form that mixes typing and handwriting, first check
the line breaks in the Transkribus draft against the page. After clearing the gate where
required, give the chatbot the form image and the line-aligned draft together [S196]. Check
changed readings on the image and label the result as a draft-assisted reading.

Before requesting a long verbatim transcription, check the selected tool's per-response
output limit if it publishes one. A document can fit in the input and still require several
replies [S98], [S99]. Mark a reply that hits the output limit or cuts off mid-sentence as
incomplete. Verify its last complete line on the image and resume from the next line, naming
the page and line range.

If a long Claude chat is nearing the usage limit, start a fresh conversation for the next
independent document. Long chats can consume more of the allowance, and a fresh chat still
draws on the same usage allowance [S98 @2026-12-11], [S100 @2026-12-11].

When several supplied accounts describe one event, ask for a separate disagreement table
alongside the timeline. Put the competing statements and their source locators side by side,
one row per disputed detail. Carry unresolved disagreements through to the narrative [S110].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Sending deed transcripts gives the chatbot provider the names, residences, relationships and property details they contain about living or possibly living people. The same provider receives any bequests, names and relationships of living or possibly living people in a will transcript. Answer the privacy gate in `SKILL.md` before sending such text.

For deed kinship hypotheses, give the chatbot checked transcripts after clearing the gate
where required. Keep same-named parties separate by deed, retain references to earlier deeds
and preserve distinct townlands. Ask for possible relationships and the deed wording behind
each [S211]. Check those clauses and the referenced deeds before linking any parties.

As each deed adds an heir, give the chatbot the checked will transcript and relevant deed
transcripts after clearing the gate where required. Ask how that heir fits the proposed
relationships. If the heir’s place is unclear, test for an intervening generation in the
records before revising the tree [S243].

After clearing the will-transcript gate above where required, give the chatbot the complete
checked will transcript. According to the available talk excerpt, Little suggests working
line by line [S281†], [S282]. Ask for a table with the beneficiary, stated relationship
to the testator, bequest and exact sentence supporting the row. Leave unstated relationships
blank. Match each sentence to the will and check that it supports the whole row. Read through
the will for bequests the table omitted [S286].

According to the available talk excerpt, Little suggests including the time spent checking the
supporting sentences when comparing the will workflow with hand extraction [S281†], [S286].

**Privacy gate:** <!-- privacy-gate: export --> Copying the will table moves names, relationships, bequests and quoted wording about living or possibly living people from the chatbot to a CSV on the user’s device. Answer the privacy gate in `SKILL.md` before copying and keep the file local.

After clearing the export gate where required, copy the verified will table into a local CSV
for spreadsheet review, according to Little’s suggestion in the available talk excerpt [S281†].

If reviewing the local CSV in desktop Excel, use **Data → From Text/CSV** and check the
preview for changed spellings, values or wording before loading the table [S283 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Diary scans and record-specific instructions can disclose names, relationships and private details about living or possibly living people to Google through Gemini Notebook. Answer the privacy gate in `SKILL.md` before adding the material.

Add the diary scans as sources in Gemini Notebook on the web [S115 @2026-12-11]. In the
**Chat** panel, open **Configure Chat**, choose **Custom**, and save instructions for a literal
transcription [S113 @2026-12-11], [S114 @2026-12-11]. Require page labels, original line breaks
and explicit marks for uncertain readings. Check the first response against its page image
before using the setting for more pages.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Word Mobile dictation sends the reader’s voice and any names or private details spoken from the diary about living or possibly living people to Microsoft [S146 @2026-12-11]. Answer the privacy gate in `SKILL.md` before dictating. Include the document’s storage and audience in the check if the draft syncs.

For a diary you can read by eye, dictate the diary into Word Mobile after clearing the gate
where required. Tap Word’s dictation microphone and read the entries aloud
[S144 @2026-12-11], [S146 @2026-12-11]. Keep the diary’s headings and breaks in the draft
[S145 @2026-12-11]. Check spellings and punctuation against the diary before quoting the text.

### Compare supplied records in Gemini Notebook

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Pasting record texts or sending record-specific questions in Gemini Notebook gives Google the submitted names, relationships, enrollment identifiers and other details of living or possibly living people [S278 @2026-12-12]. Answer the privacy gate in `SKILL.md` before sending either.

To query several supplied records together, clear the gate where required, then paste each
record’s text as its own titled source in one notebook on the Gemini Notebook website
(formerly NotebookLM) [S115 @2026-12-12], [S277 @2026-12-12]. Keep the original locator with
each text and label copied census summaries so they remain distinguishable from transcriptions
[S276 @2026-12-12].

For a Dawes card and a proof of heirship already in the notebook, clear the gate where
required and ask for the enrollment number from each document, with a citation to each
passage [S114 @2026-12-12], [S276 @2026-12-12]. If the numbers differ, check each typed
number against its own image before recording a conflict between the documents.

For a supplied oil and gas lease notice, use its **Source Guide** summary to locate the
proposed lease term, per-acre bonus, hearing date and bid arrangements [S115 @2026-12-12],
[S276 @2026-12-12]. After clearing the gate where required, select only that notice in the
source panel and ask for the people and relationships it explicitly names [S114 @2026-12-12],
[S276 @2026-12-12]. Verify each detail in the clipping and record the terms as proposed.

Audit a notebook’s ancestry answer in both directions. Check each proposed parent–child link
against the wording of its cited record. Then compare a list of the relationships you verified
in the supplied records with the answer and mark every supported link it omitted. Reasking about
one branch leaves coverage of the others open [S276].

### Prepare a source-based Video Overview

**Privacy gate:** <!-- privacy-gate: export --> Saving the steering prompt can expose names and relationships through backup or sync. Before entering a draft in an editor, verify that it processes the text on the user’s device and that any autosave stays on that device, outside backup and sync. Before saving a copy, verify the actual destination has those same properties and answer the [privacy gate](../SKILL.md#privacy-gate) for the exact finished prompt and destination. Use a verified local draft method and skip saving if the destination cannot be verified.

Adapt the published template locally for the intended source material. Ask the video to draw only on the selected genealogical records, timelines and notes. Ask for events in supported date order, with a separate illustrated scene for each documented turning point. Give clothing, buildings and technology their stated period and place and ask for one visual style across the scenes. Leave uncertain event order and missing historical details open. [S322 @2026-12-20]

Save a local copy of the final prompt before generating only when that local destination is verified. [S322]

Keep a source list for the specific video run beside the prompt in the verified local destination. Give each input version a full citation or other documentation, with a page or item locator where available. Check the saved list against the sources actually selected for that run. [S327]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Generating a Video Overview sends the selected source material and your steering prompt to Google. Check the planned sources, any notes or prior context that Studio can use, and the complete final prompt for restrictions and for living or possibly living people. Answer the [privacy gate](../SKILL.md#privacy-gate) for the combined inputs before changing the source selection, entering the prompt or choosing Generate. If the notebook, source set, available context or prompt changes, repeat the check before entering changed material or submitting. Keep the work local if the intended inputs cannot be cleared. [S321 @2026-12-20]

Open **Studio > Video Overview** in an authorized notebook after clearing the gate, using the customization control to inspect the setup before starting any generation [S321 @2026-12-20]. Google’s Android guide documents a source selector under the pencil beside **Video Overviews** [S325 @2026-12-20]. Where your exact Studio setup offers a per-item source list, use it to select only the cleared sources and verify the actual list for this generation. Base that check on the Video Overview setup itself. Treat Chat selections and source names in the prompt as planning aids.

If the **Video Overview** tile shows a pencil, select it to open customization. [S328 @2026-12-21]

Choose **Short** where offered for a summary of the key points in about 60 seconds. Choose **Cinematic** only if the format is offered, you are at least 18 and English narration suits the video. Use **Visual Style** only if you are at least 18 and the chosen format offers the control. Skip it for Cinematic and Short. [S321 @2026-12-21]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Adding source copies to a separate Gemini Notebook sends their titles and contents to Google through the destination notebook. Clear the exact copies, titles, destination notebook and audience under the [privacy gate](../SKILL.md#privacy-gate) as a separate transfer before supplying any new material. Keep the material local if that intake cannot be cleared. [S326 @2026-12-20]

Check the reuse terms or permission for each document and image before adding it to Gemini Notebook, including material you may leave unselected for the video. Keep each item local while permission to upload it is unresolved. [S329]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify reuse permission, the exact Gemini Notebook and who can access its sources. Before entering either input, clear the exact text and title, including all identifying data, for submission to Google in that notebook. Also obtain permission from each living or possibly living person the inputs could identify. Keep the text and title local if the destination, access, what the notebook will expose or any required permission cannot be verified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

If you use edited instructions as a source, add the cleared edited instructions to Gemini Notebook as a pasted-text source with the cleared title. Include the item when checking the effective source set for the video; the separate steering prompt remains part of Studio customization. [S329 @2026-12-21]

If the source list cannot be verified in the current notebook, use a dedicated authorized notebook. Google describes individual notebooks as independent and Studio outputs as based on their sources [S326 @2026-12-20]. If intake is needed, add only the exact cleared source copies and titles to the dedicated notebook after clearing the separate intake gate. Verify that its full source list matches the cleared set before opening the Video Overview setup there.

Google’s source guidance says source updates or deletions do not change existing Studio outputs. If the video must reflect a correction or deletion, verify the exact corrected or reduced source set and prepare fresh generation under the combined-input clearance in this procedure. [S329 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before entering the topic, verify the exact Gemini Notebook and its Studio audience, the effective source set, any notes or prior context the run can use and what the run returns. Clear the complete steering prompt and all identifying data in those combined inputs for Google in that notebook. Also obtain permission from each living or possibly living person the inputs could identify. Keep the prompt local if the destination, return scope, access, isolation or permissions cannot be verified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

If the verified Video Overview customization offers **Steering prompt**, use that field for the exact cleared genealogy topic. Confirm the full source and context scope and check the displayed prompt before generation. [S321 @2026-12-21]

Use the direct Studio flow and verify the effective source set and any notes, prior context or handoff that Studio can use for this generation. Keep the work local if the source set or its isolation from uncleared context cannot be verified. Once that scope is verified, enter the exact cleared prompt. Compare the effective inputs with the cleared version and choose **Generate** only after confirming the match. For producer-note review, follow the optional procedure below before generating. For direct generation, use **Generate now** where Studio distinguishes immediate and scheduled generation. [S321 @2026-12-20]

If you want to review producer notes and have edit access, enable **Review producer notes** in the verified Video Overview customization before any generation. Google documents **Generate later** as bypassing producer-note review. [S321 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before generating, verify the exact Gemini Notebook, your edit access, the audience and what Studio returns when producer-note review is enabled. Clear the selected source titles and contents, the complete steering prompt and any notes or prior context Studio can use, including all identifying data, for submission to Google in that notebook. Also obtain permission from each living or possibly living person the combined inputs could identify. Keep the work local if the destination, effective inputs, return scope, access or permissions cannot be verified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

For this producer-note route, choose **Generate now** to create the producer notes. [S321 @2026-12-20]

When the producer notes are ready in Studio, select **Review**. Draft all feedback together locally and check that it is complete. [S321 @2026-12-20]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Before entering feedback and again before proceeding, verify the exact Gemini Notebook, the producer notes under review, the effective inputs and who can access the rendered video. Clear the complete feedback and all identifying data in it and in the combined sources, prompt and notes for submission to Google in that notebook. Also obtain permission from each living or possibly living person the combined material could identify. Keep the feedback local if the destination, effective inputs, return scope, access or permissions cannot be verified. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Enter all cleared feedback together and select **Proceed** to render the video after confirming that the combined inputs and feedback are still cleared. **Proceed** closes review of that set of producer notes. [S321 @2026-12-20]

After generation, check the narration and sequence against the records and label generated scenes as illustrations.

Watch the rendered copy and check that each modified or generated image has a visible, readable label describing how it was produced. Label a realistic AI depiction of a named person as an AI-generated illustration and identify any alteration to a historical photograph on that image. [S254]

### Check a chronological tax-list table

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Attaching the tax-list CSV sends taxpayer names, assessments, entry locators and any details of living or possibly living people named in it to Anthropic through Claude. Answer the privacy gate in `SKILL.md` before attaching the file.

After clearing the gate where required, attach the checked tax-list CSV to Claude
[S269 @2026-12-12].

Ask for a table in year order with the CSV’s columns and one row per input row. Compare the
years and row counts per year with the CSV before using the table. In Elder’s example, the first
table stopped before the last year in the CSV [S268]. Request omitted years or rows in separate
parts and reconcile the joined table against the CSV. Treat a missing output year as an output
gap until you have checked the input.

For a report covering several taxpayer candidates, ask for dated bullets in order for each
candidate from the same cleared data. Check each bullet against its tax row. Use the complete
table from the local CSV in the report appendix so readers can trace the summaries [S268].

### Extract people and events from a biography

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Pasting biography text sends the draft or checked excerpt and any names, relationships or other details of living or possibly living people to OpenAI through ChatGPT [S315 @2026-12-12]. Answer the privacy gate in `SKILL.md` before pasting either version.

For a typewritten biography, start with the OCR draft of one photographed page, such as an
existing Transkribus draft [S313]. After clearing the gate where required, paste the sample’s
OCR text into ChatGPT and ask for a separate reading copy. Rejoin words split solely by a
line wrap and preserve intentional hyphens and the author’s spelling [S313], [S314]. Check
each change on the page image and correct only errors in the OCR. Keep the literal
transcription and its page locator.

After clearing the gate where required, paste the checked biography excerpt into ChatGPT
and ask for a table of everyone mentioned, with their stated details, dates and events
[S313], [S316]. For a first-person account, include a **Relationship to narrator** column.
Read the narrator’s own kinship terms from their point of view and leave unstated
relationships blank [S316].
Check each row against the passage it came from.

Record the pages actually checked beside the extracted table. Limit any statement that a
person or event is unmentioned to the checked pages [S313].

### Gate a bulk handwritten-register run

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Register images can name living or possibly living people; answer the privacy gate in `SKILL.md` before sending any control image, crop or batch to an external AI reader. Include any accompanying OCR text in the gate because it can disclose names and relationships to the reader’s provider.

The following setup comes from a practitioner's report of blind Claude/GPT transcription
over approximately 3,000 frames of 19th–20th-century registers, with 1,500-pixel scans and
letters about 8 pixels high. These are reported observations, not an independently inspected
benchmark; the underlying images, prompts and logs were not inspected here [S15].

1. **Gate each new model, prompt or setting on a small blind control set.** Choose entries
   whose decisive fields the researcher has verified on the image; withhold those expected
   readings from the reader. The name-seeded prompt in item 3 above is an assisted reading,
   not this blind test. Settle disagreements on the image and keep unresolved control readings open.
   A reader that completed its log and rechecked its output still substituted given names and a parent’s religious status in a reported trial [S15].

2. **Test image scale on the blind control.** Compare native strips, enlarged strips and word crops with line context. Score the same decisive fields and record the cost of each setting. Five entries with one run per setting did not establish a best scale [S15]. Retain the crop locators; enlargement adds no source detail.

3. **Test script tips on the same control.** Compare the reading with and without examples of letter shapes, keeping expected answers hidden. An occupation and a place name remained wrong under every tested setting in the reported comparison [S15]. Verify each conclusion-bearing field on the image.

4. **Measure reader workload.** Test short, fresh batches on the intended material. Count image views, calls and tokens per frame, including fixed instructions and accumulated context. The report proposes five frames per reader as a starting point to test [S15].

5. **Check the reader’s configuration and image access.** Inventory the tools, connectors, skills and fixed prompt the reader actually loads. Retain necessary image access and privacy and permission rules. A tested configuration removed the image tool, and the readers correctly refused to transcribe [S15]. Check access on a control frame. Keep answers out of the blind prompt; test separately whether prior context changes the reading.

6. **Join batches and audit coverage.** Allow a neighbouring image to complete a split or misbound entry. Preserve source frame IDs and first and last entry numbers. Compare every frame on disk with the extraction and explain each gap. One reported draft skipped 140 frames, including frames with entries [S15]. Check reading accuracy separately and keep expected answers out of blind batches.

7. **Use the index to find the page.** Two hits for a wife’s family came from the same patronymic misread twice [S15]. Re-read every hit on its image before connecting the families.

To set the register batch size, clear the gate above where required and start with one
checked page. According to Little’s advice in the available talk excerpt [S281†], try two,
four and then eight pages only while the smaller run passes. Keep the model and prompt fixed
and clear the gate for added pages where required. Check the decisive fields and page coverage
at each size. When omissions or misreadings appear, return to the last passing size and test
it again [S284].

For an unindexed Kurrent parish book, start with the pages around the estimated event
date. Clear the register-image gate above where required and ask for a page-by-page JSON
transcription listing every entry, name and stated role. Withhold the target surname and
finish the transcription before searching it locally. Verify each candidate on the page
image [S263].

For a Russian metrical page with several entries, make one crop per birth, marriage or death
entry and retain the headings and any continuation for reference. On the blind control, compare
structured extraction from each crop alone with extraction from the crop plus its specialized
OCR text. Request one row per person with the name as written, role and image locator. Verify
each row on the scan and label the OCR-assisted output as a reading of that same image [S123].

When Yandex Archive offers machine text for a pre-reform Russian metrical image
[S266 @2026-12-12], choose a control entry you have already checked on the scan. Clear the
register-image gate above where required and ask a general-purpose model to read the same scan
without the archive text. If the archive text reads the decisive fields more faithfully, use
it for the first pass on similar pages [S263 @2026-12-12]. Check gaps and suspect readings on
the image. Send only the unresolved regions to the external reader after clearing the gate
where required.

With a local recognizer that accepts text blocks, test a whole passage against isolated lines
when Russian handwriting has raised letters or words split across lines. Keep the raised letters
and the adjacent lines in the passage crop. Score both readings against the scan before choosing
the input for the batch [S123], [S124].

For a batch of clear census pages, try low thinking on the blind control first,
according to Tanner’s transcription advice [S104† @2026-12-11]. Clear the gate above before sending
census page images to Google. In the Gemini Interactions API, set
`generation_config.thinking_level` to `low` for a supported Gemini 3 text model
[S105 @2026-12-11]. If the control misreads decisive fields, test a higher setting before
running the batch.

**Triage a long series with local HTR.** When the scans have no searchable text, use the
blind control above to check whether a local handwriting reader retrieves known entries.
Keep the recognized text tied to its source page. Search for several independently known
terms likely to occur in the same entry, such as a child’s given name, a parent’s name and the
residence. Use supported spellings and try each term separately. Start with pages matching
more of the distinct terms and keep pages that match only one for follow-up. Terms can match
different entries on a page, so read the complete entry on the image. Record the model version,
layout settings, queries, matching rules and which pages produced text or failed. Log screening separately
from image review. A zero-hit screen leaves the images to be checked before ruling out a
record. Word-spotting evaluations measure missed and false matches separately [S60].

When a handwritten metrical run is too long to translate in full, use the local screening
pass to extract given names and any recorded ages with their page and entry locators [S280].
Prioritize pages with plausible matches for human translation, according to the suggestion
in the available transcript excerpt [S279†]. Keep unmatched pages open for review.

**Privacy gate:** <!-- privacy-gate: contact --> A private translation request gives the chosen translator the sender’s identity and the selected register-page image, including names, ages or relationships of any living or possibly living people it shows. Answer the privacy gate in `SKILL.md` before sending it.

With the user’s authorization and after clearing the gate where required, send only the
shortlisted page to a translator familiar with the handwriting. Ask for a reading and
translation from the original scan [S29].

For resource estimates, compare the same frames with the same model, brief, crop scale and number of readers. Measure input tokens including cache reads, uncached input, output, image views, elapsed time and coverage. Include interrupted batches separately. The practitioner’s follow-up compared different frames and changed prompt, batch size and launch method together [S16]. Use its figures to design a local comparison; assess accuracy on a blind control and calculate billed cost from the applicable rates.

### Generate candidates for an uncertain German word

Retain the partial literal reading and visible beginning/ending letters. Compare candidates
at the estimated letter length and one letter shorter/longer, checking each against the image
and document context. For a possible place name, narrow historical-gazetteer candidates by
the independently supported region. Preserve unresolved letters and historical spellings;
modern spellcheck approval, popularity or familiarity does not verify a reading.
[CompGen's German-handwriting worksheet](https://www.compgen.de/2023/04/fuenf-fantastische-technik-tricks-zur-entschluesselung-der-deutschen-handschrift/)
supports this optional sequence, not automatic replacement or current wildcard/menu syntax.

For an uncertain name, place or relationship parse, compare several available complete entries
in the same clerk's hand. Note repeated formula words and their field roles; keep a change of
hand in a separate comparison block. Preserve alternative readings rather than replacing all
similar tokens. The [locality-reading discussion](https://forum.j-roots.info/viewtopic.php?f=4&t=1272)
motivates this contextual check without verifying its proposed place or subject-status readings.

For a doubtful letter in a name, find the same writer's clear forms of that letter on the same page and compare them before accepting or correcting an index reading. If the image is poor, look for an independent scan of the same page on another provider's site and compare the readings, recording which image each came from. Another copy may be clearer, but not always. When asking a helper, supply the whole page or a link to it ([Sorensen](https://www.youtube.com/watch?v=xvqeNOE_dp8)); the same likely applies to a model. The reading stays an interpretation. Motivated by the [maiden-name example](https://www.youtube.com/watch?v=9Vq4-eIqsg0), the [enumerator comparison](https://www.youtube.com/watch?v=EEhzZ94K0ms) and the [ScotlandsPeople census case](https://www.youtube.com/watch?v=bxUHrllbZI4). These are single cases and do not establish whether the copies come from different filmings or scans.

When an older hand uses a long first *s* in *ss*, compare it with the same writer’s clear *ss*. Test both the double-*s* name and a variant indexed with *p* or *f* if the forms resemble those letters [S10], [S11].

To audit a whole transcription of a Russian confession list or revision tale against its images, use the [household-list transcription audit](russian-household-list-transcription-audit.md).

Before guessing, look for other renderings and reading keys:

- the same person's name elsewhere in the probate or court file
- the same family's other entries (a sibling's baptism may give the place in a clearer, later spelling)
- a published transcription of a will or deed of the same type, place and period, as a key to its formulaic wording
- a legible related notice (e.g. the spouse's death notice) for a blurry obituary

Record which document supplied each reading. Keep keys in a separate comparison block, transcribe each entry as written, and label key-assisted readings. A clerk's copy may carry its own error, and a key pulls you toward the words you expect. Boilerplate never supplies the target's names, amounts or boundaries. Agreement is support, not proof. ([Tanner probate](https://www.youtube.com/watch?v=FA2iXKr09Lo), [Brady](https://www.youtube.com/watch?v=OU2cYqgN-lw), [Tanner town records](https://www.youtube.com/watch?v=bhpOk-A5CeA), [Obee](https://www.youtube.com/watch?v=D-eqV-ZS5UY))

### Check candidate words in Spanish

For a doubtful Spanish word, keep the letters you can read and use that partial reading to
generate alternatives. Compare each candidate with the visible letters and use a dictionary such
as the RAE’s to check whether the meaning fits the passage and period [S76], [S77].

Check an apparently ordinary surname against every visible letter: in a reported Spanish-record
reading, the model rendered *Portier* as *Cortés* [S76].

### Check historical Finnish against parallel Swedish

When a modern gloss fails for a nineteenth-century Finnish word, search *Den Lilla Swenska och
Finska Tolken* (Project Gutenberg eBook 63472) for the period spelling and read across to the
paired Swedish entry [S93], [S95]. For a phrase, compare the whole exchange in the bilingual
dialogues [S94], [S95]. Test the suggested sense against the record sentence, retain the Finnish
as written, and cite the glossary section or dialogue used.

### Assemble a whole-letter reading copy

After checking each page against its image, assemble a separate transcript in source-page
order. Retain page labels/links and unresolved or missing-page markers, together with the
images and native page transcripts. Label the combined reading copy as a derivative of those
pages. The [four-page letter example](https://whoareyoumadeof.com/blog/ancestry-ai-image-transcript-feature-how-to-use/)
motivates this portable output; its historical interface and accuracy claims are not required.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify reuse rights for the entire letter, the exact AI provider and receiving account or conversation, access to the inputs and output, and exactly what can be returned. Clear the whole letter and filename, tentative sample, full question and any available history or connected context together, including all identifying data. Apply the consumer-chat rule where applicable. Also obtain permission from each living or possibly living person the inputs could identify. Keep the material local if unread portions prevent clearance or if rights, destination, access, return scope or permissions cannot be verified. Apply the [consumer-chat rule](#verification--privacy-discipline) to the complete inputs and any accessible context before entry or attachment. Keep the work local if the combined material would be withheld from a public post. When that rule requires a fresh temporary chat, verify its exact mode, freshness and isolation before supplying any material. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Read the handwritten letter yourself first and mark the passages that still need work. If a more legible passage would help with an assisted reading, label your sample reading tentative. Send the cleared letter and tentative sample to the verified AI reader with a question limited to the hard passages. Keep this assisted reading separate from the blind reading and check suggestions against the scan. The source description is based on the available excerpt. [S338] [S339]

If only part of the AI draft holds up against the handwriting, use the words you can confirm and clues elsewhere in the letter to write a separate, provisional gist. Keep unresolved wording marked in the transcript. The source description is based on the available excerpt. [S338]

The same applies to register entries. Do not hand the model only the indexed page. Also open and supply the following page, because an entry can run across pages, with the parents' names on the continuation. Supply the facing page too: consent for under-age parties may name their parents outside the printed form. Record a page locator for each part. The [marriage-register example](https://www.youtube.com/watch?v=gsbQIuilOYk) motivates this step. Layouts vary by county and register, and its images are not in the transcript.

### Build a pension timeline from checked page text

For a pension file with checked transcriptions, make a searchable local reading copy. Label
each image with its file part, page number and document description and put the checked
transcription directly below it. Search the text for names, dates and places, then read the
matching image without losing the page locator [S196].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Sending the text-only pension copy gives the chatbot provider the transcribed names, dates, places and other details, including any about living or possibly living people. Answer the privacy gate in `SKILL.md` before sending that copy.

For timeline extraction, make a text-only copy of the checked transcriptions and retain the
page labels. Clear the gate where required and give the chatbot that copy. Ask for events in
chronological order with any stated dates and places and the source page for each event.
Check each proposed event against the image paired with that page’s text [S196].

If the draft summary of a widow’s pension application supplies an unsupported date, ask
the chatbot to redo the summary using only dates stated in the application it already has
[S199]. Leave events undated where the application gives no date. Match each revised date
to its event on the cited image before adding it to the timeline.

### Drafting a narrative from verified records

Keep documented fact, tradition, AI-supplied context and conjecture visibly separate:

- First, have the model outline only from the supplied files, with the instruction 'add nothing else'.
- Then ask separately for period context. Mark every AI insertion (for example with an asterisk) and treat it as unverified until it is checked against a cited period source.
- Don't supply dialogue, thoughts, feelings or physical details that no source records; quote the source instead.
- Render a recounted statement as reported speech, not a quotation, and leave unidentified people unnamed.
- Separate a habitual family custom from one documented for that year, and name who told an undocumented story.
- Label theory ('it is believed', 'I envision') in the text or a footnote. If the story needs invention, call it fiction.

Markers only separate the layers; they verify nothing. ([Sorensen](https://www.youtube.com/watch?v=CoxXz-C754c), [theory labelling](https://www.youtube.com/watch?v=YsWgVd8-mUs), [Allen's outline prompts](https://www.youtube.com/watch?v=M3nAWOP9v8Y), [holiday scene](https://www.youtube.com/watch?v=1qeAV90uQNY), [reported speech](https://www.youtube.com/watch?v=TlZ88OEjHqY); these sources do not show how to weigh a family story as evidence.)

When drafting from accounts that connect a person to an event, cite the source for that
connection and name any gap about what the person did. Write the gap in terms of the records
actually supplied. Keep a membership list, a report of attendance and an account of a
specific act distinct [S110].

When a finding relies on an AI-assisted transcription or summary, cite the record and its
image locator, then name the tool and what it did in the same footnote [S275]. In the
search-result excerpt of her report-writing post, Elder describes that practice [S274†].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Running the census drafting agent sends the People and citation fields, including any identifying details of living or possibly living people, to Airtable and its AI provider. People with access to the output field may see those details [S150 @2026-12-11], [S151 @2026-12-11]. Answer the privacy gate in `SKILL.md` before running the agent or its preview.

For a verified 1850 census row in Airtable, use **Insert field** in a long text field
agent to reference the row’s People and source citation fields [S150 @2026-12-11].
Ask for one paragraph naming the census, stating that the person in the People field
was listed, and using the stored citation as a footnote [S160 @2026-12-11], [S161 @2026-12-11].
After clearing the gate where required, run the agent on that row. Check the statement
against the census image and match the footnote to the stored citation.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> AI Biographer can send the subject’s and named relatives’ biographical details, including details of living or possibly living people, to OpenAI through MyHeritage. MyHeritage saves the result as a family-site media item visible to site members [S90 @2026-11-23], [S91 @2026-11-23]. Answer the privacy gate in `SKILL.md` before generating the biography.

In MyHeritage AI Biographer, choose **Standard** to draft from the tree profile alone. Use
**Enhanced** to look for leads from matching historical records, other family trees and web
material [S89 @2026-11-23], [S90 @2026-11-23]. Follow the biography’s source links, check the
original records for each claim and keep unsourced additions out of the verified narrative
[S92 @2026-11-23].

### Read Latin register entries by their formula

Extract Latin entries by their grammar and layout, not by guesswork:

- *uxor/uxoris* after a mother's name means 'wife (of)', not a surname. Leave a missing maternal surname blank rather than filling it from a godparent's surname.
- Record each name's literal form and a nominative working form, keeping grammatical case and gender distinct: Petri/Petrus differ only in case ending, but a case ending can also mark gender, so Cornelium and Cornelia are not interchangeable. i/j and u/v vary by priest.
- Take a child's sex from the case and gender endings or from the marked *puer*/*puella* column, not from the given name or the index.
- Where a run gives the month and year only once (later entries may say just *eodem die*), read back to that entry and record the date as inherited, or mark it unresolved.
- Preserve *infans* literally until its local meaning is established; it need not mean a baby. Record *vidua* with a named husband as reported widowhood, not as independent proof of his death date.

These are reading aids from [Hutchison](https://www.youtube.com/watch?v=Prg_XRQSdp0), [Stoddard](https://www.youtube.com/watch?v=fCLOCtag5kA) and [Starkey](https://www.youtube.com/watch?v=GCFTz_67DkY). Normalized forms are not proof of identity, and *uxor* is not proof that the husband was still living.

## Worked mini-examples (workflow logic, not clicks)

**Privacy gate:** <!-- privacy-gate: publish --> A correction saved in the correct-and-verify loop
below, or in the whole-page census fix after it, is a live shared edit that other users can find by
search. Before saving a correction that names or links someone who may be living, whether in the
user's family or, on a whole-page fix, in another household on the page, answer the privacy gate in
`SKILL.md`. Under the gate's Data item, say when a marginal note records an acknowledged father or
another parentage fact. Until each such person has given permission, keep the proposed correction in
the user's local notes instead of saving it. A correction that concerns only people known to be dead
can be saved as before.

- **Full-Text Search for ENSLAVED ancestors.** Search slaveholders, plantation names, overseers, and distinctive property — probate/estate files, bills of sale, and deeds of gift (within FamilySearch's U.S. Plantation and Land & Probate collections) name enslaved people by name, age, value, and family ties that traditional indexes omit. Search spelling and HTR variants (and wildcards) — an AI-misread or misspelled name won't exact-match — and re-run every week or two as processing continues. (James Tanner)
- **Unindexed deeds and probate.** Search for a distinctive item of property such as a piano named in a will, a rare surname with a locality, or two parties together. Try exact phrases and spelling variants. Open each resulting record to see how the people or property are connected [B5].
- **Court orders.** Search the county’s order books for parties on both sides. One image group can contain multiple related entries [B35]. Save each image and its reference, check its transcript against the page and enter the dates, parties and action in a chronological table. Test any proposed reconstruction against the orders and verify legal terms in a period legal dictionary [B36].
- **Correct-and-verify loop for AI-INDEXED Latin American records.** In FamilySearch's review tool, inspect EVERY name and event — don't just click Verify; include marginal notes (they record marriages and acknowledged fathers); correct godparents and witnesses (likely relatives) but skip nonessential priests and notaries; fix a gender label where "parent/godparent" signals a non-standardized value (re-click → father/godfather); leave multi-image, unknown-primary, or too-complex records unresolved rather than guessing — and remember a saved change is a live shared edit (on the record right away, searchable within minutes). (Ada Luque Nelson)
- **Recurring AI-indexing error patterns.** In AI-indexed Iberian records, check the image for these errors:
  - Spanish *M* (mujer, female) indexed as male
  - given name and surname run together in one field
  - the church entered as the birthplace
  - a note that exists only in the margin indexed as its own record
  - a 'tail' record with an unknown principal, created when an entry continues onto the next page (a duplicate, not a separate event)

  A reported 1950 census index copied the first household’s surname onto later households on the page [B53]. Before inferring remarriage or another person, compare each household’s image and index. Where editing is allowed, correct the whole page.
- **German death registers.** Transcribe each labelled column separately, including occupation, religion, residence, cause of death, burial, age and officiant. Pair each translated heading with its cell’s German transcription and English translation in the reading table [B41]. Check regional month forms such as *Jänner* and Latin medical terms against the image and a suitable reference before interpreting them [B41].
- **Foreign-language HTR discipline.** Do a rough MANUAL read and extract the facts FIRST → prompt with language + period + known names + features → transcribe 1–2 paragraphs at a time → review image and transcription side-by-side word-by-word — because you can't verify a language you don't read at all. (Family Locket)
- **Evaluating a record HINT before attaching.** FamilySearch's AI Research Assistant proposes up to ~5 parent/spouse/child home-page hints (logical dedup filters run before AI filters). Open the ACTUAL record — not the indexed summary — confirm the suggested facts match, and check chronology (parent ages, birth timing); check the possible conception window if a birth follows the father’s death [B19]. Well-sourced names get better hints. (FamilySearch; Genealogy Gems)
- **Deed plat from a metes-and-bounds description.** Do NOT say "generate an image" — ask the Thinking model to write and run a Python script that converts bearings/distances to coordinates and plots the polygon and compare its bearings, distances and closure with an independently plotted baseline [B28]. Learn deed mapping yourself so you can tell an accurate plat from a hallucinated one. (Family Locket)
- **Surname variants.** Group documented spellings by record, date, language and locality. Turn recurring changes, such as final vowels or K/C, into search variants. Keep the original spelling beside its citation and test whether the records describe the same person [B25].
- **Conflicting death dates.** Compare the proposed death with later census, land, probate and tax entries in one timeline. For each apparent later appearance, check whether it refers to the same person, an estate or a namesake [B23].

When several court orders share a supplied image, identify the target order by its opening and
closing lines. Ask for the text of that order with its line breaks. Check both boundaries on the
image before adding the transcript to the log [B35].

In a chronological court-order table, keep one row per order and give its outcome a column
of its own. Record the disposition given in that entry and leave the field open if the order
gives none [B35].

After a will-book collection search misses, use the volume’s own index to find a page locator
and open that page [S111], [S112]. One researcher reported finding a readable but faint will
this way after a collection-limited FamilySearch Full-Text Search missed it [S111].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Verify reuse rights for the scan, the exact transcription provider and receiving account or session, who can access the inputs and output, and exactly what the service can return. Apply the consumer-chat rule where applicable. Clear the full page image, filename, exact transcription prompt and any existing history or other context the reader can use, including all identifying data. Also obtain permission from each living or possibly living person those inputs could identify. Read the page locally if rights, destination, access, return scope or permissions cannot be verified. Apply the [consumer-chat rule](#verification--privacy-discipline) to the complete inputs and any accessible context before entry or attachment. Keep the work local if the combined material would be withheld from a public post. When that rule requires a fresh temporary chat, verify its exact mode, freshness and isolation before supplying any material. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

Try transcribing the faint page directly. If you use an external reader, submit only the cleared will-book page for a draft transcription. Check the faint passages on the scan and mark any remaining unread words. [S111]

If a FamilySearch Full-Text Search reading shows a vertical bar or an apparent break in the
text, check whether it lines up with a printed margin before using it to split the entry. In one
reported transcription, a ruled margin appeared as a vertical bar [S78].

In a death register, read a marginal correction as its own statement. Record its date, issuing
authority and the wording it corrects. Check whether the original words are physically struck
out: in one published Scribe AI example, the output marked intact register text as crossed out
[S61]. Keep a cause of death open when the correction gives only the circumstances of discovery.
Use the named authority and correction date to look for a court or police file that could
establish the cause [S61].

For a compound occupation on a German gravestone, inspect any dash in the inscription and test
whether the second word supplies the ending of the first. Search the expanded occupations
separately. In a reported case the tool retained the church-painting description and missed the
history-painting component (*Historienmaler*), an occupation supported independently by a period
artist catalogue [S61], [S87].

When using a translated wanted notice to distinguish people, audit each identifying adjective in
two passes. Compare the color and nationality readings with the printed letters, then compare
their translations with the verified words. In one reported notice the color was misread, and
the translation rendered the transcribed *Svensk* as *suomalainen* [S88].

## Image restoration, colorization & generation — protecting evidentiary trust

Treat any AI-altered image as a **derived, non-documentary** artifact and keep it out of the evidence chain:

- **NEVER use an AI-restored, upscaled, or generated face for identification or facial comparison** — generative "restoration"/upscaling can silently alter facial features and change who the person appears to be; a generated "ancestor photo" is fiction, not a likeness. (James Tanner; Genealogy TV; Aimee Cross)
- **Keep the untouched original** as the record of authority; never overwrite it. (James Tanner)
- **Label every modification in human-readable text** and **cite each edit in a layered citation** — visible provenance metadata and "Generated by AI" tags are removable, and no universal tamper-proof standard is settled yet. (Emerging ones — Google's invisible SynthID watermark on Gemini/Nano Banana images, and C2PA content credentials — are being adopted but are not yet universal, so re-check before relying on any of them.) (James Tanner; DNAeXplained)
- **Convert a reconstruction to a pencil drawing or painting** to signal it is interpretive, not photographic. (Denyse Allen; Genealogy TV)
- Keep generated, enhanced and colourised images separate from the original. Colourisation invents an original colour, removing a background can erase a building or an album mount used for dating, and generative restoration can change a face or add anachronisms. Date or identify the photograph from the original and label the derivative when showing it [B2], [B12].

- Compare the first restored copy with the untouched scan, including areas that appear unchanged. Mark details that fill gaps in the scan as generated or of unknown origin. Use the unedited scan for any detail that bears on dating or identification. The source description is based on the available excerpt. [S340]

When planning a repair, mark text or features obliterated on the source scan as unreadable
there, according to Tanner’s suggested repair instructions [S116†]. Keep the gap in the
evidence notes even if the restored copy supplies a plausible replacement [S117].

Base the repair plan on visible pixels. If an eye, mouth or historical text is completely obliterated, mark the area **Unrecoverable Loss**. If a display copy needs a fill and the user specifically approves that edit, use a neutral tonal fill and retain the loss in the evidence notes. The source description is based on the available excerpt. [S340]

Before accepting another enhancement pass on a display copy, compare it with the previous edit
and the unedited scan at the same scale. Stop if apparent age or hair changes, or if a hat brim
or eyeglass rim loses its outline. In the 2020 Remini account, repeated passes painted hair over
headwear, and enhancement sometimes merged the outlines of eyes and glasses [S141].

When comparing authorized Gemini display copies made from the same scan with a short request and detailed instructions, inspect the same areas against the untouched scan. Record the exact versions, available prior context and follow-up repairs. Leave the effect of prompt length unresolved when earlier context or later edits could explain a difference. The source description is based on the available excerpt. [S340]

**Privacy gate:** <!-- privacy-gate: third-party-tool, upload --> Verify reuse rights for the scan and display copy, the exact Gemini account and conversation receiving the prompt through Google, who can access the material, and exactly what Gemini can return. Apply the consumer-chat rule where applicable. Clear the complete follow-up prompt, original scan, prior restoration, conversation history and any other context or files available to the run, including all identifying data. Also obtain permission from each living or possibly living person the combined material could identify. Keep the repair local if rights, destination, access, context, return scope or permissions cannot be verified. Apply the [consumer-chat rule](#verification--privacy-discipline) to the complete inputs and any accessible context before entry or attachment. Keep the work local if the combined material would be withheld from a public post. When that rule requires a fresh temporary chat, verify its exact mode, freshness and isolation before supplying any material. Verify the actual cleared display copy and its filename. Run the [delivery-file checks](family-photograph-attribution-and-dating.md#read-gps-metadata-from-the-file-or-archive-member) on that exact saved file, including its metadata, embedded previews and stored pixels, and keep the repair local if any of them cannot be verified. Also verify the attachment control and the exact conversation before selecting or attaching that copy. Keep the repair local if the image cannot be supplied in the verified conversation. Apply the [privacy gate](../SKILL.md#privacy-gate) before sending the exact approved details.

If a scratch remains on an authorized display copy, after separately clearing the complete follow-up and required fresh conversation, verify that exact display copy is present in the cleared conversation. If it is absent, including in a required fresh chat, verify the attachment control, select and attach only the verified cleared display copy that passed the file checks above. Keep the repair local if the copy or control cannot be verified. Once the copy is present, send Gemini a cleared follow-up locating the scratch relative to the subject. In one reported example, the scratch was beneath the baby’s left foot. Compare the revised area and the details around it with the untouched scan. The source description is based on the available excerpt. [S340]

For an AI composite made from several views of a place, match the position and shape of each
feature you intend to describe to the unedited photographs. Leave the layout unresolved where
the source angles do not show how features connect [S254]. In one reported composite, a path
with turns became concentric rings even though the input included several views [B43].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A group-photo crop sent to Remini gives the service the image of anyone still visible, including living or possibly living people. Answer the privacy gate in `SKILL.md` before submitting it.

If Remini skips or distorts one face in a group-photo display copy, crop that sitter from the
unedited scan with neighboring sitters outside the crop. Record where the crop sits in the
full image. Clear the gate where required, then submit only that crop to Remini for enhancement
[S141 @2026-12-11], [S143 @2026-12-11]. Label the result as an enhanced crop.

Inspect the unedited scan along both sides of a wide crack before recording which buttons,
jewelry or clothing patterns are visible. If a detail disappears only in the repaired copy, keep
the observation from the scan. The published repair examples describe clothing details being
erased along with damage [S117], [S141].

For a family-history scrapbook, work from copies of photos and documents [S56], [S57].
Skip AI enhancements that add, erase or replace details before placing the copies on the page [S56].

Before treating an image taken from MyHeritage as the original photograph, look at its
corners; MyHeritage's help places its marks at the bottom left [S12 @2026-11-12],
[S13 @2026-11-12]. In Reimagine, a palette marks a colorized or color-restored photo, a magic wand an
enhanced one, a moving ball an animation and a bandage a repair, and the original is kept
separately [S12 @2026-11-12]. MyHeritage calls an animation a technological simulation, not
authentic [S13 @2026-11-12], [S14 @2026-11-12]. A marked image is a derived artifact; ask for
the original. A cropped or re-saved copy can lose the marks, so their absence does not show
that an image is unaltered.

Read a wand and palette together at the lower left of a displayed MyHeritage photo as signs
that it was both enhanced and colorized [S166 @2026-12-11], [S81 @2026-12-11]. In web **My
Photos**, a colorization symbol at the lower right of a black-and-white thumbnail indicates
that a colorized version is available [S166 @2026-12-11], [S81 @2026-12-11]. Distinguish the
thumbnail indicator from a mark on the edited image itself.

On an enhanced photo’s web page in **My Photos**, switch to the **before** view to inspect
the intact original. The enhanced view uses the same title, date, place and people tags, so
use the view control to establish which image you are reading [S166 @2026-12-11],
[S81 @2026-12-11].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Enhancing an existing gallery photo gives MyHeritage’s Photo Enhancer the image of everyone shown, including living or possibly living people. Answer the privacy gate in `SKILL.md` before processing it.

For a display copy of a photo already in web **My Photos**, clear the gate where required
and use **Enhance** on its existing photo page to avoid a duplicate upload. Use the slider
to compare the result with the original [S166 @2026-12-11], [S81 @2026-12-11].

To inspect changes to a sitter in an already enhanced group photo, select their detected
face in the strip below the web image [S166 @2026-12-11], [S81 @2026-12-11]. In
the MyHeritage app, tap a detected face to compare that region before and after processing
[S166 @2026-12-11], [S167 @2026-12-11]. Use the zoom to spot changes made by the tool. Keep
facial resemblance out of identity evidence.

**Privacy gate:** <!-- privacy-gate: export --> Saving a MyHeritage photo moves the selected original, enhancement or comparison, including the images of any living or possibly living people shown, from MyHeritage to the user’s device. Saving a colorized or color-restored copy also moves the image of everyone shown to that device. Answer the privacy gate in `SKILL.md` before saving and keep the files local.

To save a local copy from an enhanced MyHeritage photo, clear the export gate where
required. On the web photo page, use the download control at the upper left
[S166 @2026-12-11], [S81 @2026-12-11]. On mobile, open the photo’s more-options
menu and choose **Save to library** [S166 @2026-12-11], [S167 @2026-12-11],
[S168 @2026-12-11]. Choose the original for the source file. Choose the enhanced version
or the before-and-after comparison for display and label it as edited [S166 @2026-12-11],
[S81 @2026-12-11], [S167 @2026-12-11], [S168 @2026-12-11].

To save a local copy from an In Color photo, clear the export gate where required. On the web
photo page, use **Download** and choose the original for the source file. When the menu
offers a side-by-side comparison, choose it to document the edit and label both views
[S80 @2026-12-12], [S246 @2026-12-12], [S247 @2026-12-12]. In the MyHeritage app, use the
photo’s more-options menu and **Save to library**. For a color restoration, choose the
original, restored view or comparison there [S80 @2026-12-12], [S168 @2026-12-12].

In the MyHeritage app, use the more-options menu to remove just the enhancement if the
original is to be kept. Deleting the original also removes its enhancement
[S166 @2026-12-11], [S167 @2026-12-11]. If the user plans to remove the original from
MyHeritage, use the export step above to preserve the original and any enhancement the user
wants to retain before deletion.

For a suspected MyHeritage LiveMemory™ clip, look for the **AI** watermark at the lower right
and the MyHeritage logo at the lower left. Record an identified clip as an AI reenactment
[S107 @2026-12-11]. Use the original still to establish what was pictured. LiveMemory can
invent gestures, interactions and parts of the scene outside the original frame
[S106 @2026-12-11].

For a supplied MyHeritage Tribute Reel, match each segment you use to its original still.
Record the pose and details visible in the still and exclude the generated motion from
evidence. The reel combines AI-animated stills in an order set by its maker [S185 @2026-12-11],
[S186 @2026-12-11]. Use dated photographs or records to establish the order of events.

On a historical-looking portrait that may have come from Gemini, inspect the lower-right
corner for the visible Gemini watermark [S101 @2026-12-11], [S102 @2026-12-11]. Record a
matching mark as a clue to AI processing and trace the image’s provenance. Gemini Apps can
produce images without the visible mark [S103 @2026-12-11]. Leave the origin open if all you
have is an unmarked copy of unknown provenance.

In a Reimagine album, look for the edit icons on the thumbnails while choosing photos to
inspect. Open the separately stored original before using a marked photo as a source
[S12 @2026-11-21], [S58 @2026-11-21].

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Color restoration sends the scan and any details of living or possibly living people pictured in it to MyHeritage for processing. The same gate covers colorizing a photo with Reimagine’s color wheel and restoring color to an existing MyHeritage gallery photo on web or mobile. Answer the privacy gate in `SKILL.md` first.

For a faded scan originally taken in color, use MyHeritage **Color Restoration**. Reserve
colorization for black-and-white originals. Label the result as color-restored and retain
the unedited scan for evidence [S48 @2026-11-20], [S49 @2026-11-20].

**Privacy gate:** <!-- privacy-gate: upload --> Uploading a scan to In Color sends the image of everyone shown, including living or possibly living people, from the user’s device to MyHeritage for storage and processing. Answer the privacy gate in `SKILL.md` before uploading.

For a local faded color scan, confirm the original is in color and clear the upload gate
where required. Use **Upload photo** at [MyHeritage In Color](https://www.myheritage.com/incolor)
[S80 @2026-12-12], [S248 @2026-12-12]. The service uses its own classification of the scan to
choose the processing. Check which edit it applied before labelling the copy
[S80 @2026-12-12], [S49 @2026-12-12].

Check the original before using the color wheel in Reimagine. The same control colorizes
a black-and-white original and restores a faded color original. If the original colors are
intact, the result can look unchanged. Compare both versions before labeling the result
[S12 @2026-11-21], [S58 @2026-11-21].

In MyHeritage’s web **My Photos** gallery, open a faded scan originally taken in color and
select **Restore colors** on the color wheel [S80 @2026-11-22]. Use the before-and-after slider
on a restored or enhanced photo to locate details that changed, then read those details on the
unedited scan [S79 @2026-11-22], [S80 @2026-11-22], [S81 @2026-11-22].

In the MyHeritage app’s **Photos** gallery, clear the color restoration gate where required.
Open the faded color original and tap the color wheel to restore its colors
[S80 @2026-12-12], [S248 @2026-12-12].

If a restored copy is missing from the MyHeritage web album, open the original’s **My Photos**
entry to see its attached restoration [S80 @2026-12-12], [S49 @2026-12-12]. A restored copy can
lack a palette mark. Verify the version using the original view [S80 @2026-12-12],
[S248 @2026-12-12].

On an In Color result, use the slider or the top-right version controls to switch back to the
unedited view. Check each apparent detail there, whether the image was colorized or
color-restored [S80 @2026-12-12], [S246 @2026-12-12], [S247 @2026-12-12].

In the MyHeritage viewer, trace names, dates and people tags on a colorized copy to the
original upload’s metadata [S246 @2026-12-12]. Count the metadata once when evaluating a
caption or attribution.

When removing an In Color edit in MyHeritage, choose the colorized or color-restored version
in the delete options. Deleting the original also removes its attached edit. Use the export
step above first for any version the user wants to keep locally [S80 @2026-12-12],
[S246 @2026-12-12], [S247 @2026-12-12], [S249 @2026-12-12].

If a previous colorization of an originally color scan hides **Restore colors** in web
**My Photos**, remove only the colorized version. Choose the enhanced colorized version
if it was also enhanced. Reopen the original after the page reloads and select
**Restore colors** after clearing the color restoration gate where required
[S80 @2026-12-12], [S248 @2026-12-12].

Check each building and its position in the unedited scan before mapping a scene: in one
reported Gemini colorization, a recognizable barracks remained while the surrounding streetscape
changed [S82].

When blue appears only in a colorized copy, keep it out of the evidence for an outdoor setting.
Look on the unedited scan for the horizon or an opening onto the sky. A 2020 colorization
account describes sky-blue patches appearing indoors [S141], [S142].

When the web restoration settings offer more than one model, open the cogwheel on the processed
photo, choose a model and select **Preview**. Press and hold the photo to compare the preview
with the previous edit. Save or cancel after comparing, and use the unedited scan for a
comparison with the source [S80 @2026-11-22], [S86 @2026-11-22].

**Privacy gate:** <!-- privacy-gate: publish --> Sharing from Reimagine sends the selected photo or comparison, with details of anyone shown, including living or possibly living people, to the chosen service and audience. Answer the privacy gate in `SKILL.md` before sharing.

From the single-photo view in Reimagine, tap the share icon at the top. Choose the original
when sending the source photo. Choose the before-and-after comparison to show the edit and
label which version was AI-processed [S58 @2026-11-21], [S59 @2026-11-21].

In a military portrait, inspect the collar for numbers or insignia. Use an existing
enhanced copy to locate the detail, check the reading on the original, and compare it with
period uniform references. Use the candidate unit to guide a search of service records
[S50], [S51]. Leave digits that appear only in the enhancement unresolved. Exclude facial
resemblance from the identity evidence and record a person’s recognition only as their
attributed claim.

For a possible award or collar mark in a colorized portrait, use the outline, mounting and
position visible on the unedited scan to choose period references. Leave the identification
open if it hinges on an assigned ribbon or collar color [S142]. In a 2020 colorization account,
a Soviet award ribbon was rendered in the wrong colors and a child’s dress acquired red
collar patches that resembled military insignia [S141].

## The pitfalls worth internalizing (the least-obvious, most-LLM-usable part)

For Russian Orthodox metrical books, use the [Reading the page checklist](russian-orthodox-metrical-book-recovery.md#reading-the-page) alongside these checks.

- **Chained tools propagate a single misread** — transcribe→translate→summarize means one bad transcription poisons every downstream output. (Family Locket)
- **Names, dates, and numbers are the high-error zone** — models transcribe narrative well but substitute a familiar name seen earlier; "November"→"December," "township 18"→"182." Domain knowledge (a plat can't be township 182) is what exposes them. (Genealogy Gems; James Tanner)
- **Scribal conventions can create false names.** Clerks broke words at the end of a line with no hyphen and not at a syllable break, so 'Chris' at a line end and 'tian' on the next line can be one name. In the cited Spanish examples, abbreviation marks support candidate expansions ('Franco' with an overline as Francisco, superscript 'Ant' and 'M' as Antonio and María); verify an expansion against the writer's usage or a period reading key. Before recording an odd fragment or surname as a new variant, test whether it joins the next line and whether each piece makes sense alone. Check the image for overlines and superscripts. Keep the line breaks and the abbreviated form, and add the joined reading or expansion as a note. Sometimes the pieces really are two words, and the sources give no fixed rule or complete list. ([Brady](https://www.youtube.com/watch?v=OU2cYqgN-lw), [Italian records](https://www.youtube.com/watch?v=UC1J5HuNYns), [Badal](https://www.youtube.com/watch?v=eb6YqIJ3aK4))
- **Machine translation can translate surnames away.** A surname built from an ordinary word, as many German names meaning mountain or house are, may come out as that noun, and the person seems to vanish from the translation. Before translating, note where each name sits in the original. Afterwards, check those positions and keep the original-language form in any extraction. The [listener-email advice](https://www.youtube.com/watch?v=Ofj5cluPmEQ) gives no worked example and says nothing about how specific tools behave.
- **Old spelling can break machine translation.** If older texts in a language translate into garbage while modern texts translate well, suspect a spelling reform before trusting the output. Convert the text to modern spelling with a documented old-to-new correspondence table, such as one in a period encyclopedia's article on the language. Then translate, keeping the original beside the converted text. Check each substitution. A Latvian forum contributor identified a table in the language article of a 1932 Brockhaus, but did not reproduce it [B80].
- **Some AI summary/narrative features read the INDEX, not the image** — they draw on indexed fields and silently re-use OLD index errors already corrected on the image elsewhere. Always open the image. (Genealogy TV; FamilySearch)
- **Military service and chronology.** Check the unit and dates in service and pension records. One generated Civil War regiment was fictitious, while the documented service belonged to the man’s brother [B42]. Check relatives with similar names before assigning the event.
- **It can't infer beyond supplied evidence and will REVERSE relationships to force a story** — and it can't independently locate a missing record. (Family Locket)
- **Context fatigue degrades long chats and documents** — quality drops and it drops or invents content past the window. Split into fresh chats and reload the current state. (DNAeXplained; Genealogy TV)
- **Names already known to the assistant.** Verify every extracted person and role on the page where the name appears. An estate-file reading reportedly listed a later daughter-in-law as a child and misnamed the widow [B58]. Memory contamination was the author’s hypothesis. Keep previously known names out of a blind reading and measure its results independently.
- **Full-text search is NOT exhaustive** — not every image is indexed or read correctly, and an HTR misread means a misspelled name won't exact-match. Search variants and wildcards, check it alongside internal indexes AND manual page browsing, and re-run every week or two as collections are processed. (Family Locket; James Tanner)
- **Image quality gates everything** — download high-quality images (not low-res screenshots), crop newspaper clippings tightly to stop line-detection chaos, and expect blurry originals to be unreadable. (Family Locket; James Tanner)
- **The model may see a smaller image than the file.** The vendor API (by default) or the agent tool in front of it may downscale an image above a size limit before the model sees it, so the file's byte size or pixel dimensions do not show what the model actually received ([Claude vision docs](https://platform.claude.com/docs/en/build-with-claude/vision), [computer-use screenshot sizing](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool), checked 2026-11-02). Record the source's pixel size, what the tool reports showing, and that the effective model input may be unknown; if it is unknown, say so beside the reading. When letters or digits are small, crop the region from the original and read the crop. Keep the crop's binding (source file or ID plus pixel coordinates) and its line context, and check the reading against the full line; the vendor's guidance also warns against cropping away key context just to enlarge text. A reading that changes after re-cropping in a new chat does not show that the crop caused the change. Enlargement adds no detail, and generatively "enhanced" strokes are never evidence of the original. Limits differ by model and change, so do not hard-code pixel thresholds; cite the vendor page with its check date.
- **Formatting can carry meaning the model drops** — some models can't reliably read COLORED text and only sometimes recognize BOLD, and they handle tables and multi-column layouts inconsistently — exactly the shape of ledgers, registers, and census forms. (DNAeXplained; Family Locket)
- **Correct layout before recognizing text on complex pages.** Where the HTR tool supports separate layout recognition, inspect detected text regions and baselines against the image and correct layout errors before running text recognition on tables or multiple columns. [Family Locket's Transkribus tutorial](https://familylocket.com/transkribus-revolutionizing-handwritten-text-analysis-with-ai/) describes this sequence. Then check the recognized text against the image; a corrected layout does not itself verify the transcription.
- **Marks and placement.** Distinguish a dividing line from a cancellation and inspect underlining against the image [B65]. Preserve the layout of side notes and grouped names. For faint traces in a blank field, compare slant and letter direction with the reverse side if available; keep possible show-through unresolved until checked [B66].
- **Bracketed text with a 'do not read' note is a cancellation.** Official registers did not allow erasures. So in Russian-Empire metrical books a clerk put a miswritten letter, word or phrase in brackets and added a note such as *окаймленное не читать* ('the enclosed is not to be read'). Don't transcribe the enclosed text as a second name, a patronymic or an ending. Keep it as a cancelled reading, together with the note. Several participants in the [bracketed-correction discussion](https://forum.j-roots.info/viewtopic.php?f=4&t=4667) call this routine, but what the clerk first meant to write stays a guess.
- **A bilingual entry has two texts, and an overwrite can hide a third.** In a Russian-Empire rabbinate register, transcribe the Hebrew-script half separately from the Russian half. Record each parent's Hebrew name and patronymic beside the Russian form (for example, a Hebrew 'son of …' beside the Russian patronymic form), then compare the two halves. Where a name was written over earlier text, record both the visible reading and the one underneath, and label which is which. A forum reader reported that a Hebrew patronymic agreed with the underlying Russian reading rather than the overwrite [B81]. The image was unavailable. Preserve the disagreement and verify both texts before using either for identity.
- **Identify the document and its form before assigning fields.** Before transcribing or searching, note the language(s), script(s) (printed Fraktur and handwritten Kurrent can share a page), content type and author. A film of the right year may hold burials rather than baptisms, which would explain a 'missing' child. Don't infer confession from language: Latin does not prove Catholic, nor the reverse. Register headings vary by year and printed form. Scandinavian headings are long instructions (does the place column want village, farm, parish or street?), so match a heading translation to the register's year and form, and read it in full rather than reducing it to one word. ([Minert](https://www.youtube.com/watch?v=cc8_6tNN8C4), [Tanner](https://www.youtube.com/watch?v=1CzAygZqg2Q); their example slides and heading tables are not in the transcripts.)
- **Check a browser assistant’s search coverage.** Compare the places, relatives and spellings it actually searched with your research question, including a spouse’s other documented residence. Record outstanding searches before treating the result as complete [B30].
- **Auto-routing may not pick the reasoning model** — select the reasoning/Thinking model yourself for hard tasks. (Family Locket)
- **Open-web tools can't see gated genealogy sites** — Perplexity and AI web search work from the open web and can't reach sign-in-gated accounts; AI also reinforces misinformation posted repeatedly online. (Aimee Cross; DNAeXplained)
- **A block or a blank results page is not an absence.** A block, a timeout, a CAPTCHA, a WAF or geo-block, or a certificate error from a foreign IP is an access limitation, not evidence that the archive or record is closed or absent. A fetched results page that shows only column headers, an empty `{}` or a blank panel may be an unloaded result list, a login wall or a block. Log either case as an interrupted search in the [research log](research-documentation.md), have the user check the loaded rows and the result counter in their own browser, and never record NIL from it. Never bypass an access control: no VPN or proxy, no override of a certificate warning, no CAPTCHA solving by the agent; hand the step to the user's browser. Do not mass-download collections of unclear legal status, and use scans of unclear provenance, such as public cloud folders, only as leads.
- **Ancestry vs FamilySearch full-text is not the same capability** — FamilySearch's Full-Text Search does broad AI handwriting transcription across a growing set of image collections (land, probate, and more); Ancestry's Search Full Text leans more on OCR plus existing indexes, with AI handwriting recognition applied to selected pre-processed collections (e.g. the 1950 U.S. and 1931 Canada censuses) rather than across the board. For its 1921 England & Wales census, Ancestry licensed Findmypast's transcription rather than producing its own. Ancestry's separate image-HTR "Transcribe" beta (World Explorer / World Deluxe tiers; English, Spanish, French, Italian, German and more) still needs manual checking. Check whether the output is a transcription or a translation before using it [B16]. (Genealogy TV; Ancestry; Library and Archives Canada, 1931 census release; WDYTYA, 1921 census on Ancestry)
- **Saving an AI-index correction is a live shared edit** — visible on the record right away, searchable within minutes, and it persists even if you later abandon the record; and don't waste time on highlighting fixes (they don't train the model and can trigger tool errors). (Ada Luque Nelson)

For a disputed handwritten letter, collect several securely read examples from the same hand, including initial, medial and final positions and joined forms. Do not require one invariant shape: a scholarly analysis of the Vindolanda hand documents positional and joining variation in that script. Use the comparison as a reading test on the target page, without transferring its ancient letter shapes to a different language or period [S17](https://genealogytipoftheday.com/index.php/2024/10/15/inconsistent-writing/), [S18](https://genealogytipoftheday.com/index.php/2024/06/12/changing-up-the-handwriting/), [S19](https://romaninscriptionsofbritain.org/tabvindol/vol-I/introduction/ch4-d).

When auditing block OCR, map the returned passages back to the scan in reading order. Check
for whole skipped paragraphs or table sections even when the transcript reads smoothly.
Recover an omitted block from the image or mark its location as unread [S123].

On a faint scan, check between matched words on the image for low-contrast writing the AI
draft skipped [S217]. Transcribe any visible letters and mark any remaining gap as unread.

For a fluent OCR hit in a formulaic metrical entry, locate the exact line on the scan and
check for visible lettering. In a Yandex training experiment, the recognizer read a place
phrase from an ornamental pattern [S184]. Discard the hit if its region contains only a
pattern or scan noise.

When parsing OCR of printed serial entries, check a period at a proposed field boundary
against the scan. The published casualty-list workflow describes printed commas read as
periods [S159]. Use the field wording and the layout of neighboring entries to check the split.
Leave the boundary unresolved if these checks cannot settle it.

On an early printed form, inspect apparent lowercase *f*s in the draft for long *s* (ſ).
Compare the crossbar with a clear *f* in the same type [S231]. From the available excerpt,
Elder’s draft of a guardian bond read the form’s long *s* as *f* [S229], [S230]. Correct only
the verified instances in the draft and preserve genuine *f*s.

Keep *late* with its subject and the rest of the clause. A reader of a Pennsylvania deed interpreted it as a former surname; treating it as evidence of a death would have changed the relationship [S20], [S21]. Compare the writer’s other entries and record uncertainty if the wording permits more than one reading.

Preserve an unfamiliar status label in the transcript before interpreting it. "Grass widow" has senses that include a separated or divorced woman and a woman whose husband is temporarily away; the phrase alone cannot establish death, divorce or the reason for absence. Check usage in the document's own time and place, then seek the records needed to test the particular interpretation [S22](https://genealogytipoftheday.com/index.php/2025/08/31/varying-terminology/), [S23](https://www.dictionary.com/browse/grass-widow).

Do not let AI fill a sex field from a familiar-looking given name. Names can be shared across sexes and their usage changes. Preserve the record's actual wording or leave the field unknown; compare its stated relationships and other identifiers before connecting the person to a tree. A name-based guess is not a transcription of a recorded sex [S24](https://genealogytipoftheday.com/index.php/2023/01/14/are-you-certain-of-the-gender-2/), [S25](https://blog.myheritage.com/2026/01/unisex-names-are-they-actually-common/).

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Training a Transkribus model can send document images and transcriptions containing living or possibly living people's information to that service; answer the privacy gate in `SKILL.md` before supplying training material. When a public model performs poorly on a recurring hand, consider a custom text-recognition model using accurately corrected image/transcription pairs. Keep independent pages outside training to test the resulting readings against their images. Transkribus guidance checked 2026-11-16 distinguishes training, validation and test data and says that correcting text in the editor alone does not improve the model: a new training job is needed. Do not promise a clean transcript from training or assume an automatic test function is available [S26](https://www.pricegen.com/artificial-intelligence-and-the-future-of-family-history/), [S27](https://help.transkribus.org/training-text-recognition-models), [S28](https://help.transkribus.org/managing-datasets).

For a first Transkribus text model, budget roughly 5,000–15,000 accurately transcribed
words. Treat 25–75 pages as a rough equivalent and include representative examples of
each hand and script the model must read. Budget more pages if needed to represent
the different hands [S215], [S207].

To prepare Ground Truth from a machine draft, clear the training gate where required.
Run a suitable existing model on the training pages, then correct each draft against
its image before saving it as **Ground Truth** [S215 @2026-12-11], [S207 @2026-12-11].
Use a Super Model for the draft if suitable. Choose a compatible PyLaia model if
starting the training from a base model [S204 @2026-12-11], [S216 @2026-12-11].

If a trained model reads poorly, inspect the training pages for misplaced or missing
baselines and inconsistent transcriptions [S215], [S214]. Clear the training gate
where required before editing the training set or supplying new material. Fix the
baseline and transcription errors, then add checked examples of the hands or layouts
that still fail. Compare the old and retrained models on the same held-out pages [S208].

## Verification & privacy discipline

- **AI-generated transcriptions and abstractions are derivative artifacts, not independent evidence.** Verify record-derived claims against the original record, and contextual/research claims (terms, history, strategy) against an authoritative cited source, before either is used. AI is *safer* for analyzing, correlating, and summarizing records you already trust than for the initial finding phase; hallucination ranges from full fabrication to a subtle misunderstanding of intent. Use AI to think faster, never to decide. (Aimee Cross; Legacy Tree)
- **Several readings of one image are one documentary chain.** Readings by people, models or OCR do not corroborate each other. Repeating the request until the model agrees with itself verifies nothing. When a confident reading's structure (rows, columns, numbers) disagrees with the image, the reading fails however confident it is; recheck which image was actually opened. A matching file hash confirms the file, not the reading or the viewing channel. For a second reader or model, record whether it saw the earlier transcription, the expected names or neighbouring pages: a hint-aware re-read is not blind. Keep the superseded reading, the correction and its basis, and leave a disputed spot open.
- **Log which AI tools and conversations you used** — cite the AI step the way you cite any research step. (Family Locket)
- **Check where a correction actually landed.** When correcting a transcription or structured extraction that passes between tools, record where the correction was saved and which version downstream work uses. Reopen the downstream copy or export to verify that it carries the correction. Do not assume that editing one derivative updates the upstream transcript or trains its recognizer. The [DES/Transkribus handoff example](https://www.youtube.com/watch?v=6IwX6kZbx4Q) motivates this check; current synchronization behavior is not asserted. (CompGen; verification steps are Kinprove synthesis)
- **Privacy gate:** <!-- privacy-gate: third-party-tool --> Pasting living people's records into an AI chatbot sends their data to a third party; answer the privacy gate in `SKILL.md` first. **Apply the "water-cooler rule" before pasting living people's records into a consumer chatbot** — don't enter anything you wouldn't post publicly, because these tools may train on your uploads. Replacing names with **Person A / Person B** is *pseudonymization, not anonymization* — dates, places, relationships, and occupations can still re-identify someone, so also strip or generalize those indirect identifiers and treat the result as still potentially personal data; never upload private living-person data that fails the water-cooler rule. Use temporary chats, and keep a separate curated cloud account for connected folders. (This is the records-privacy caveat; the DNA recipe carries the separate de-identify/consent discipline for re-identifiable genetic data.) (Genealogy TV — Little & Thompson)

According to the available talk excerpt, Little suggests using an on-device model for private
records that must stay on the user’s device [S281†]. Before using the records, disable
connected tools and try the same task offline on a synthetic sample. Check where the
application saves prompts, files and results. Keep the actual run offline and store the
results in a local, unsynced folder. Complete any step that needs a remote service by hand
[S285].

**Privacy gate:** <!-- privacy-gate: export --> Saving a court research conversation brings prompts and responses from the AI service to the user’s device. They can contain names, statements or case details about living or possibly living people. Answer the privacy gate in `SKILL.md` before copying such material and keep it local.

For AI-assisted court research, record the tool, task and date in the methodology notes.
After clearing the gate where required, save the relevant conversation excerpt with the
local research files and record its filename in the notes [B35].

### Ask for a German-record reading review

**Privacy gate:** <!-- privacy-gate: publish --> The record image or link and draft readings may disclose information about living or possibly living people to FamilySearch Community and public readers. Answer the privacy gate in `SKILL.md` before posting.

For a German record, use FamilySearch Community's public **Germany Research** group and
start the discussion title with “Translation Request” [S31 @2026-11-18].

Check the source site's image-sharing terms first [S33]. Post the source image with the
chatbot's transcription and translation, mark both as drafts, and ask the volunteer to
check the readings against the image [S29]. Give the record's year and locality. Include the
full page if permitted so the volunteer can compare the handwriting. If you post a crop,
include a link the volunteer can open to the full page [S32]. If the terms bar reposting the
image, use a permitted, accessible link. Keep the request local if neither route is available.

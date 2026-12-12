---
id: "borland-genetics-ancestor-reconstruction"
title: "Reconstruct a deceased ancestor’s autosomal kit in Borland Genetics"
summary: "Build and validate a reconstructed autosomal kit from a tested parent, their children and mapped segments assigned to the deceased ancestor’s two parental sides."
kind: "platform"
scope: {"platforms": ["Borland Genetics", "DNA Painter"], "tasks": ["Missing Parent Tool", "Phase Map Locker", "Humpty Dumpty Mono to Stereo"]}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "BORLAND-GENETICS-ANCESTOR-RECONSTRUCTION-01", "text": "Keep inferred alleles and directly tested calls distinguishable throughout."}]
handoff: ["ai-for-dna-research", "xdna-phasing-judgment"]
checked: "2026-12-12"
checked_basis: "Read 2026-12-12"
capabilities: {"browse": ["public platform documentation"], "local_script": [], "extensions": [], "data_transfer": ["upload", "export", "link"], "contact": []}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 291}
---

# Reconstruct a deceased ancestor’s autosomal kit in Borland Genetics

Use this when a deceased target has tested children and the other parent of those children has a test. Keep inferred alleles and directly tested calls distinguishable throughout. Apply the [DNA consent and redaction rules](ai-for-dna-research.md#verification--privacy-discipline) before handling a contributor's data.

## Phase each child against their tested parent

Keep the original test kits and all derived kits separate. In this workflow a stereo call carries both autosomal copies at a position. A phased mono call carries one copy. Label the original test as measured and each reconstructed kit as inferred, even if it uses the same file format. Record the test and array version for each contributor. For a planned set of tests, Tolman suggests using the same array across contributors. Check the actual version because tests from one provider can use different arrays [S1].

**Privacy gate:** <!-- privacy-gate: upload --> Raw autosomal files of the participating children and their tested parent go to Borland Genetics. Clear the gate in the skill for those people and that destination before any upload.

Upload the consented input kits to Borland Genetics if they are absent from the account. Check the donor-profile audience before submitting them and keep living contributor data and intermediate profiles private [S2 @2026-12-12] [S3 @2026-12-12].

Run Missing Parent separately for each participating child against that child's tested other parent. Label each partial mono reconstruction with the contributing child and the target. Leave positions unresolved where the input calls cannot distinguish the inherited copy [S1 @2026-12-12] [S5 @2026-12-12].

## Assign the mono segments to the target’s parents

**Privacy gate:** <!-- privacy-gate: export --> Each participating child's DNA Painter map CSV can expose match identifiers, segment intervals and inferred ancestry. The exported file goes to the user's own device.

Export the existing chromosome map for each contributing child as a CSV. Retain the intervals assigned to each of the target ancestor's parents and use the minimum fields needed for reconstruction [S1 @2026-12-12] [S4 @2026-12-12].

**Privacy gate:** <!-- privacy-gate: upload --> The selected segment intervals, side assignments and any included contributor or match identifiers in the CSV go to Borland Genetics. Clear the gate before transferring the file.

**Privacy gate:** <!-- privacy-gate: link --> The link associates that child's segment assignments with their corresponding derived mono kit in the Borland Genetics account. Clear the gate for that association and audience.

Upload each cleared phase-map CSV to the Phase Map Locker. Link the phase map to the corresponding child's derived mono kit and check the child identifier before using it. In Extract Segments, run one pass for the target's paternal intervals and a separate pass for the maternal intervals. Keep unassigned intervals out of both passes [S1 @2026-12-12].

## Merge one side at a time

Use Humpty Dumpty Mono to Mono on extracts assigned to the same parent of the target. Once each side has its own combined mono kit, perform Mono to Stereo on those two kits. Check the input roles before merging in the user's account [S1 @2026-12-12] [S5 @2026-12-12].

For a gap on one side, check whether all participating children inherited the other copy there. If an already cleared test from another child covers the gap, check what that child inherited. Where a child supplies the only copy of a segment on one side, check whether their array actually tested the intended positions [S1].

## Audit the result

Trace each stereo no-call to both mono inputs. If either copy is unresolved, retain the no-call. Compare array versions even when several contributors tested with the same company [S1].

For the no-call calculation, use a defined array position list. Tolman used the array version shared by most contributors in his example [S1 @2026-12-12]. Use DNA Kit Studio's local Windows RAW Analyzer to inspect the reconstructed file. Compare the called positions with the full position list for the selected version. Report the resulting no-call rate separately from the share of the autosomal map covered by phased intervals [S6 @2026-12-12].

Return the input roles and array versions, separate paternal and maternal output labels, and the positions or intervals still unresolved. Keep inferred data labelled as reconstructed in any subsequent comparison.

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/borland-genetics-ancestor-reconstruction.md).

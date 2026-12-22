---
id: "living-dna-match-investigation"
title: "Investigate a Living DNA match"
summary: "Use Living DNA shared matches and autosomal segment tables to investigate a match, and stage any outreach through the privacy gate."
kind: "platform"
scope: {"platforms": ["Living DNA"], "tasks": ["Shared Matches, Shared DNA, chromosome browser and match profiles"]}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "LIVING-DNA-MATCH-INVESTIGATION-01", "text": "Keep the parental side unresolved when the only evidence is a missing shared-match row."}]
handoff: ["dna-comparison-controls", "dna-match-outreach-staging", "dnapainter-practical-dna-workflows"]
checked: "2026-12-11"
checked_basis: "Read 2026-12-11"
capabilities: {"browse": ["Living DNA"], "local_script": [], "extensions": [], "data_transfer": [], "contact": ["contact"]}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 298}
---

# Investigate a Living DNA match

Keep the parental side unresolved when the only evidence is a missing shared-match row.

## Prepare for Family Matching

Within the authorized account and test only, check the Family Matching settings and public profile fields. Living DNA’s policy lists the tester’s name or alias, country of residence, ethnicity breakdown when available, shared DNA segments and information marked public as fields matches can see. Before opting in or changing visibility, clear all identifying and genetic data involved in matching and disclosure to those matches. Require the tester’s explicit permission for that use and each other living person’s permission for any of their data that would be disclosed. Keep the work local if visibility or permission remains unclear. Refer the decision to participate to the tester; leave settings unchanged until the tester authorizes that exact disclosure. [S5 @2026-12-20]

If you are evaluating a Family Finder transfer, locate the original autosomal Build 37 export and verify that it is unmodified. Keep the file local while Living DNA’s acceptance of that specific export remains unconfirmed. [S6 @2026-12-21]

## Start with a known relative

Open Ancestry → Family Matching and select View Profile beside a known relative. Open Shared Matches and look for people whose ancestry you have already established. Read the displayed cM values for the candidates you compare. Use those values to rank them when row order gives no reliable indication of closeness [S1 @2026-12-11], [S2 @2026-12-11].

Check that the tester’s known parent appears as the expected match before using their shared-match list. Use a missing row and the match’s cM as clues for comparing hypotheses. Keep a proposed paternal assignment provisional even when the reported total is large. Compare the underlying segments and documented relatives, and check the nonspecific regions the browser flags [S1], [S3], [S4].

## Inspect matching segments

In the match profile, open Shared DNA and switch to Table View to inspect the segments shared with that match across autosomes 1–22. Keep the table tied to the two testers, and record any segment-length filter used for the inspection [S1 @2026-12-11], [S2 @2026-12-11], [S3 @2026-12-11], [S4 @2026-12-11].

## Stage a message to the match

**Privacy gate:** <!-- privacy-gate: contact --> A message through Living DNA exposes the tester’s match connection and genealogy question to that DNA match through Living DNA. Apply the privacy gate and outreach staging before sending.

Use Living DNA’s in-site messaging only after [DNA match outreach staging](dna-match-outreach-staging.md). Ask what ancestral branch the match is researching and whether there is a tree they choose to share. Use any reply as a lead to evidence for a common line [S1 @2026-12-11], [S2 @2026-12-11].

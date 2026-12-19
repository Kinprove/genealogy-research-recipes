---
id: "geneanet-lifespan-and-living-status-audit"
title: "Audit lifespan dates and living status in a Geneanet tree"
summary: "Use Geneanet’s two longevity lists to find date and living-status anomalies and test each profile against its underlying evidence."
kind: "platform"
scope: {"platforms": ["Geneanet"], "tasks": ["Statistiques généalogiques", "Données de l’arbre"]}
privacy: "none"
gates: []
guardrails: [{"id": "GENEANET-LIFESPAN-AND-LIVING-STATUS-AUDIT-01", "text": "Treat both lists as worklists for checking the tree."}]
handoff: ["evidence-proof-judgment", "source-citation"]
checked: "2026-12-12"
checked_basis: "Read 2026-12-12"
capabilities: {"browse": ["Geneanet’s tree statistics documentation and public historical sources"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Genealogy websites and tree software", "group": "Other websites and tree software", "order": 667}
---

# Audit lifespan dates and living status in a Geneanet tree

Use this when a Geneanet tree contains unexpectedly long lifespans or old profiles that may still be marked living. Treat both lists as worklists for checking the tree.

## Open the two worklists

From the tree title, open **Menu → Données de l’arbre → Statistiques généalogiques**. Choose **Les 100 ayant vécu le plus longtemps** to review extreme recorded lifespans. Compare both endpoint dates to their cited events and check that the dates refer to the same person [S1 @2026-12-12] [S2 @2026-12-12].

Use **Les 100 les plus âgés peut-être encore vivants** to find unusually old profiles flagged as possibly living. For each profile, inspect the material already available for a death date, an incomplete year or a conflated identity. Keep unresolved living status private. Record any supported correction and its source in the private worklist [S1 @2026-12-12] [S2 @2026-12-12]. The audit ends there and changes nothing in the tree.

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/3b220ba237d3ddb1de6990d752cf6a8f39dbd8e8/skills/genealogy-research-recipes/sources/geneanet-lifespan-and-living-status-audit.md).

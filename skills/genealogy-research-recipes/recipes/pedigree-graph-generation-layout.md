---
id: "pedigree-graph-generation-layout"
title: "Lay out a pedigree graph from parent–child links"
summary: "Build a pedigree graph from parent–child pairs, audit conflicting generation ranks and reduce line crossings without changing the links."
kind: "judgment"
scope: {"platforms":[],"tasks":["pedigree diagram generation ranks","parent–child edge list","pedigree graph crossings"]}
privacy: "none"
gates: []
guardrails: [{"id":"PEDIGREE-GRAPH-GENERATION-LAYOUT-01","text":"Keep each documented parent–child link when revising the layout."}]
handoff: ["genealogical-numbering-systems","evidence-proof-judgment"]
checked: null
checked_basis: null
capabilities: {"browse":[],"local_script":[],"extensions":[],"data_transfer":[],"contact":[]}
router: {"section": "Research method", "group": "Trees, relationships and research planning", "order": 152}
---

# Lay out a pedigree graph from parent–child links

Use this for a local pedigree diagram built from genealogical links, especially when people without recorded children or people who appear on multiple paths land in the wrong row. Keep each documented parent–child link when revising the layout.

## Rank by links

Keep a table with one ordered parent–child pair per row. Use distinct person IDs and append newly supported links to the table. Derive displayed relatives from the links and keep the relationship evidence with the table [S1] [S2].

Choose a starting rank in each connected group. Follow the links in both directions, giving parents a rank one higher and children a rank one lower. Check every later visit to a person against that person’s first assigned rank. Because ranks come from the links, a person with no recorded children can still belong in the same row as a sibling who is a parent. Check half-sibling branches through the shared parent [S1].

Equal one-row steps work only when all paths agree. If documented paths reach the same ancestor at different depths, keep both paths and choose a display that labels repeated appearances with the same person ID or uses directed lines with unequal steps. Investigate a directed parent-to-child cycle as a data error. Count a repeated ancestor once when reporting distinct people [S1] [S2] [S3].

## Reduce crossings within a layout

Compare drawings by counting crossings across the graph and, where every link joins adjacent rows, between each pair of rows. Try the author’s surname ordering within a row as a starting layout, then move nodes within their rows and count again. Keep the arrangement that improves legibility without moving people to a different generation [S1] [S2].

For two parents in one row each joined by a straight segment to all three children in the next row, expect three crossings even after reordering. Each pair of children contributes one crossing. To change that result, change the drawing convention, for instance by joining the children to a shared parental connector [S1] [S2].

## Sources

[Source bibliography and credits](https://github.com/Kinprove/genealogy-research-recipes/blob/1d6b4d52fb9cbb05b188db46eef813aa82c1b80e/skills/genealogy-research-recipes/sources/pedigree-graph-generation-layout.md).

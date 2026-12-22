## Sources

- **S1:** WikiTree API documentation, [Getting Started, Authentication and Application ID](https://github.com/wikitree/wikitree-api/blob/main/README.md#authentication). Read 2026-12-20. The README distinguishes public access from membership in an authorised viewer’s Trusted List and explains why an application should supply its own appId. The API overview also describes privacy-limited returns for requests that cannot access a private profile in full.

- **S2:** WikiTree, [Terms of Service](https://www.wikitree.com/about/terms.html). Read 2026-12-20. Sections 2–3 cover access, account use, personal non-commercial use and limits on automated copying.

- **S3:** WikiTree API documentation, [getPeople — start & limit](https://github.com/wikitree/wikitree-api/blob/main/getPeople.md#start--limit). Read 2026-12-20. The parameters and keys sections identify the submitted starting profiles, expansion settings and fields. The paging paragraphs apply start and limit to related profiles and exclude the starting set. The parameters table and paging explanation give different default limits.

- **S4:** WikiTree API documentation, [getPeople — Results](https://github.com/wikitree/wikitree-api/blob/main/getPeople.md#results). Read 2026-12-20. The table distinguishes whole-request status and per-key mappings. The first example spells the per-key field differently and shows successful mappings. Retrieved 2026-12-21 UTC. Public source text

- **S5:** WikiTree API documentation, [getPeople — Examples](https://github.com/wikitree/wikitree-api/blob/main/getPeople.md#examples). Read 2026-12-20. The last, abbreviated five-generation example holds the starting key and depth fixed and shows different visible rows across two offsets.

- **S6:** WikiTree API documentation, [getConnections — keys](https://github.com/wikitree/wikitree-api/blob/main/getConnections.md#keys). Read 2026-12-20. The keys section describes the two endpoints and the absence of a path if either is outside the viewer’s permission. The parameters table describes appId and nopath.

- **S7:** WikiTree API documentation, [getConnections — path](https://github.com/wikitree/wikitree-api/blob/main/getConnections.md#path). Read 2026-12-20. The path fields distinguish numeric user Id and WikiTree Name. The first example shows that the path begins and ends with the two submitted endpoints in request order. The path fields also describe entry-level relationship labels and hidden intermediate profiles. Retrieved 2026-12-21 UTC. Public source text

- **S8:** WikiTree API documentation, [getPeople — Parameters](https://github.com/wikitree/wikitree-api/blob/main/getPeople.md#parameters). Parameters read 2026-12-20. The table lists the starting keys, fields, biography format, relatives and generation settings, and paging controls. The API overview separately documents the application identifier.

- **S9:** WikiTree API documentation, [getConnections — Parameters](https://github.com/wikitree/wikitree-api/blob/main/getConnections.md#parameters). Parameters read 2026-12-20. The table documents endpoint keys, appId, fields, relation, ignoreIds and nopath. The ignoreIds subsection specifies numeric User IDs.

- **S10:** [WikiTree API getPeople documentation](https://github.com/wikitree/wikitree-api/blob/main/getPeople.md). Retrieved 2026-12-21 UTC. Public getPeople documentation rechecked 2026-12-21; keys, fields, numeric Father and Mother references. No request with profile data was submitted. Retrieved 2026-12-21 UTC. Public source text

- **S11:** [github.com — getConnections](https://github.com/wikitree/wikitree-api/blob/main/getConnections.md). Retrieved 2026-12-20 UTC. Parameters table, keys row; keys subsection; first request under Examples Retrieved 2026-12-20 UTC. Parameters → relation, introduction and rows 0–1; Examples → first response, pathType entries for spouse Retrieved 2026-12-20 UTC. Parameters → relation, row 2

- **S12:** [github.com — getProfile](https://github.com/wikitree/wikitree-api/blob/main/getProfile.md). Retrieved 2026-12-21 UTC. Public source text

## Credits

- WikiTree (S1–S9) — API documentation and terms paraphrased with source attribution. Reuse licence not verified (adapted)
- WikiTree API getPeople documentation (S10) — Source material paraphrased with attribution (adapted)
- github.com — getConnections (S11) — Source material paraphrased with attribution (adapted)
- github.com — getProfile (S12) — Source material paraphrased with attribution (adapted)

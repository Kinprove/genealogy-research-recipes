# Genealogy Research Recipes

![Genealogy Research Recipes v4, with a dotted family tree and a DNA double helix for its trunk](assets/banner.png)

This add-on gives Claude, Codex and other AI assistants step-by-step guides for tracing
your family history. You can also read the guides yourself.

[Install](#install) · [Try a question](#try-a-question) · [Browse recipes](#recipes) · [Privacy](#privacy)

Ask in your own words. You don’t need to know which guide to use.

> My great-grandmother appears under her married name in the 1910 US census.
> How could I find her birth surname?

**A possible answer.** Start with her marriage record and the birth records of her children. Compare names,
dates and places to make sure you have the right family. If she was married before,
the surname on her marriage record could be a previous husband’s.
[Read the guide to finding a birth surname](skills/genealogy-research-recipes/recipes/maiden-name-recovery.md).

You don’t need a Kinprove account or API key. Your assistant and some record sites may
require their own accounts or subscriptions. [How licensing works](#license)

## Install

<!-- platform:claude:start -->

### Claude.ai and the Claude desktop app

**Customize → Plugins → Add → Add marketplace**, enter
`Kinprove/genealogy-research-recipes`, then add `genealogy-research-recipes`. Update with
**Check for updates** on the `kinprove` marketplace, or turn on **Sync automatically**.

### Claude Code

```text
/plugin marketplace add Kinprove/genealogy-research-recipes
/plugin install genealogy-research-recipes@kinprove
```

<details>
<summary>Updates and setup details</summary>

Update with `claude plugin update genealogy-research-recipes@kinprove`, or turn on
**Enable auto-update** for the `kinprove` marketplace under `/plugin` → **Marketplaces**.

To stay on one release, add the marketplace at that release's tag from
[Releases](https://github.com/Kinprove/genealogy-research-recipes/releases), for example
`/plugin marketplace add Kinprove/genealogy-research-recipes#vX.Y.Z`, then install the plugin
as above. To change an existing marketplace, first remove it with
`claude plugin marketplace remove kinprove`. This also uninstalls the plugin.

This repository is its own `kinprove` marketplace
([`.claude-plugin/marketplace.json`](https://github.com/Kinprove/genealogy-research-recipes/blob/main/.claude-plugin/marketplace.json)),
not an entry in an Anthropic-curated directory.

</details>
<!-- platform:claude:end -->

<!-- platform:codex:start -->

### Codex

```sh
codex plugin marketplace add Kinprove/genealogy-research-recipes
codex plugin add genealogy-research-recipes@kinprove
```

<details>
<summary>Updates and setup details</summary>

Update with `codex plugin marketplace upgrade kinprove`, then run the `codex plugin add` command
again.

</details>
<!-- platform:codex:end -->

<!-- platform:hermes:start -->

### Hermes Agent

```sh
hermes plugins install genealogy-research-recipes --no-enable
hermes plugins enable genealogy-research-recipes
```

<details>
<summary>Updates and setup details</summary>

Load it with `skill_view(name="genealogy-research-recipes:genealogy-research-recipes")`. A recipe
loads with the extra argument `file_path="recipes/<name>.md"`. Update with
`hermes plugins update genealogy-research-recipes`.

The [Hermes plugin catalog](https://hermes-agent.nousresearch.com/docs/plugins) pins a reviewed
commit, so it can lag behind the latest release. For the latest `main`, install from the Git
repository instead.

```sh
hermes plugins install Kinprove/genealogy-research-recipes --no-enable
hermes plugins enable genealogy-research-recipes
```

To stay on one release, add `--ref` with the full 40-character SHA of that release's commit from
[Releases](https://github.com/Kinprove/genealogy-research-recipes/releases).

```sh
hermes plugins install Kinprove/genealogy-research-recipes --ref <full-commit-sha> --no-enable
```

Updates skip a pinned copy. To move it, run the same command with `--force` and another SHA.
Remove the plugin with `hermes plugins remove genealogy-research-recipes`.

</details>
<!-- platform:hermes:end -->

<!-- platform:openclaw:start -->

### OpenClaw

```sh
openclaw plugins install git:github.com/Kinprove/genealogy-research-recipes
```

Restart the Gateway after installing.

<details>
<summary>Updates and setup details</summary>

Update with
`openclaw plugins update genealogy-research-recipes`. Published releases are also on
[ClawHub](https://clawhub.ai) as `clawhub:@kinprove/genealogy-research-recipes`. ClawHub
publication is separate from the GitHub install. Check the publisher, version and source commit on
ClawHub before installing from it.

</details>
<!-- platform:openclaw:end -->

<!-- platform:skills-cli:start -->

### Other agents

The [Skills CLI](https://skills.sh) installs the skill into
Cursor, GitHub Copilot, Gemini CLI, OpenCode and many other agents. It needs Node.js 22.20 or
later.

```sh
npx skills add Kinprove/genealogy-research-recipes
```

<details>
<summary>Updates and setup details</summary>

It asks which agents to install into, and whether to install for the current project or for all
your projects (`-g`). Before it installs, it shows the security assessments listed on the skill's
[skills.sh page](https://skills.sh/kinprove/genealogy-research-recipes/genealogy-research-recipes)
and asks you to confirm. Update with `npx skills update genealogy-research-recipes`. For a project
install, run it in that project's folder.

</details>
<!-- platform:skills-cli:end -->

## Try a question

After installation, open a new chat. Use the census question above or copy one of these.
You can start with invented names and leave out details about living people.

> A DNA match shares 212 cM with me. What relationships should I consider?

Expect several possibilities and a way to narrow them down. A shared DNA total alone
cannot give you exact odds. [Read the DNA guide](skills/genealogy-research-recipes/recipes/ai-for-dna-research.md).

> I found a marriage in a Polish index. How can I check the original entry?

Look for steps to get from the index to the original register. The assistant may ask
which parish and year to check. [Read the Polish records guide](skills/genealogy-research-recipes/recipes/polish-index-original-record-recovery.md).

If the answer seems generic, check that the assistant can open the guides.

> Please use the genealogy-research-recipes skill for my question.
> Which recipe did you open, and what should I check first?

## Privacy

Your assistant receives what you put in the chat. The add-on itself collects, stores
and sends nothing. It registers no tools or hooks. Your assistant can use its own web
tools to search for names, places or dates on a record site.

Before sharing DNA data, sending documents or contacting someone, check whose
information would leave, what would be sent, where it would go and who can authorize it.
[Check the permissions for each recipe](#recipe-permissions) · [Kinprove privacy policy](https://kinprove.io/privacy)

## Recipes

Recipes are grouped by research method, DNA, genealogy website, region and record type. For a
place that changed hands, such as one in Central or Eastern Europe or in Finland under Swedish
rule, look under both its present-day country and the state that held it at the time. Each recipe's sources are in [`sources/`](skills/genealogy-research-recipes/sources/).

<!-- recipe-list:start -->
- **[Research method](#research-method)** [Evidence and proof](#evidence-and-proof) (10) · [AI and long projects](#ai-and-long-projects) (4) · [Search coverage and name searches](#search-coverage-and-name-searches) (6) · [Trees, relationships and research planning](#trees-relationships-and-research-planning) (7)
- **[DNA](#dna)** [DNA reasoning](#dna-reasoning) (10) · [DNA testing sites and tools](#dna-testing-sites-and-tools) (20) · [Ethnicity, admixture and match outreach](#ethnicity-admixture-and-match-outreach) (4)
- **[Genealogy websites and tree software](#genealogy-websites-and-tree-software)** [Ancestry](#ancestry) (8) · [FamilySearch](#familysearch) (6) · [MyHeritage](#myheritage) (14) · [WikiTree and Geni](#wikitree-and-geni) (17) · [Other websites and tree software](#other-websites-and-tree-software) (37)
- **[Central and Eastern Europe](#central-and-eastern-europe)** [Central and Eastern Europe by period state](#central-and-eastern-europe-by-period-state) (4) · [Habsburg lands and successor states](#habsburg-lands-and-successor-states) (13) · [Poland](#poland) (19) · [Czech lands](#czech-lands) (10) · [Romania](#romania) (6) · [Estonia and Latvia](#estonia-and-latvia) (7) · [Muscovy, Russian Empire and Soviet Union](#muscovy-russian-empire-and-soviet-union) (53) · [Ukraine](#ukraine) (9) · [Jewish records](#jewish-records) (22)
- **[Western Europe](#western-europe)** [Germany](#germany) (66) · [France, Belgium, the Netherlands and Switzerland](#france-belgium-the-netherlands-and-switzerland) (39) · [Italy](#italy) (14) · [Spain, Portugal and Andorra](#spain-portugal-and-andorra) (13)
- **[Britain and Ireland](#britain-and-ireland)** [England, Wales and the Channel Islands](#england-wales-and-the-channel-islands) (26) · [Scotland](#scotland) (8) · [Ireland](#ireland) (26) · [Shared British and Irish records](#shared-british-and-irish-records) (17)
- **[Nordic countries](#nordic-countries)** [Denmark, Norway, Sweden and Iceland](#denmark-norway-sweden-and-iceland) (39) · [Finland: archives, parishes and population](#finland-archives-parishes-and-population) (23) · [Finland: courts, prisons, honours and observances](#finland-courts-prisons-honours-and-observances) (14) · [Finland: farms, property and trades](#finland-farms-property-and-trades) (14) · [Finland: newspapers, letters and folklore](#finland-newspapers-letters-and-folklore) (15)
- **[United States](#united-states)** [People, vital and church records](#people-vital-and-church-records) (61) · [Colonial and Revolutionary era](#colonial-and-revolutionary-era) (48) · [Military and maritime service](#military-and-maritime-service) (26) · [Land, courts, law and government](#land-courts-law-and-government) (30)
- **[Canada, Latin America, the Caribbean, Asia, Africa and Oceania](#canada-latin-america-the-caribbean-asia-africa-and-oceania)** [Canada](#canada) (26) · [Latin America and the Caribbean](#latin-america-and-the-caribbean) (9) · [Australia and New Zealand](#australia-and-new-zealand) (11) · [Asia, Africa and the Pacific Islands](#asia-africa-and-the-pacific-islands) (18)
- **[Records by type](#records-by-type)** [Church records and civil registers](#church-records-and-civil-registers) (11) · [Deaths, burials and memorials](#deaths-burials-and-memorials) (9) · [Land, tax, probate and directories](#land-tax-probate-and-directories) (7) · [Adoption, illegitimacy and institutions](#adoption-illegitimacy-and-institutions) (4) · [Newspapers](#newspapers) (6) · [Books, periodicals and manuscripts](#books-periodicals-and-manuscripts) (6) · [Places and maps](#places-and-maps) (8) · [Ships and the sea](#ships-and-the-sea) (4) · [Slavery and the slave trade](#slavery-and-the-slave-trade) (5) · [Wars, persecution and displacement](#wars-persecution-and-displacement) (5) · [Clubs, lodges and sport](#clubs-lodges-and-sport) (5) · [Family papers, photographs, oral history and heraldry](#family-papers-photographs-oral-history-and-heraldry) (14)

### Research method

#### Evidence and proof

- [Correlating evidence & proving identity — the judgment AI gets wrong](skills/genealogy-research-recipes/recipes/evidence-proof-judgment.md)
- [Auditing a genealogy research package against professional standards](skills/genealogy-research-recipes/recipes/genealogy-standards-audit.md)
- [Research log and report](skills/genealogy-research-recipes/recipes/research-documentation.md)
- [Source citation record](skills/genealogy-research-recipes/recipes/source-citation.md)
- [Interpret signatures and marks in historical records](skills/genealogy-research-recipes/recipes/historical-signature-evidence.md)
- [Identify and interpret LGBTQ family-history evidence](skills/genealogy-research-recipes/recipes/lgbtq-historical-family-evidence.md)
- [Audit identities using the FAN principle](skills/genealogy-research-recipes/recipes/fan-club-record-audit.md)
- [Find local genealogy files with Everything](skills/genealogy-research-recipes/recipes/everything-local-genealogy-file-recovery.md)
- [Using eye-color observations in genealogy](skills/genealogy-research-recipes/recipes/eye-color-genealogical-evidence.md)
- [Interpret kinship terms before extending a pedigree](skills/genealogy-research-recipes/recipes/kinship-terms-and-pedigree-claims.md)

#### AI and long projects

- [Running a long genealogy project with an AI agent](skills/genealogy-research-recipes/recipes/agent-research-project.md)
- [Using AI reliably in documentary & records genealogy research](skills/genealogy-research-recipes/recipes/ai-for-documentary-records.md)
- [Turn OCR of printed historical lists into checked entries](skills/genealogy-research-recipes/recipes/printed-register-ocr-structuring.md)
- [Audit an ancestor’s associates in Gemini Notebook](skills/genealogy-research-recipes/recipes/notebooklm-fan-club-source-audit.md)

#### Search coverage and name searches

- [Verifying archival images, case boundaries and search coverage](skills/genealogy-research-recipes/recipes/archival-image-coverage-verification.md)
- [Corpus-seeded name searches across scripts and OCR](skills/genealogy-research-recipes/recipes/corpus-seeded-name-search.md)
- [Ask for a local repository's uncatalogued holdings before reporting a negative](skills/genealogy-research-recipes/recipes/local-repository-uncatalogued-holdings.md)
- [Recover a woman's maiden name behind her married name](skills/genealogy-research-recipes/recipes/maiden-name-recovery.md)
- [Rank localities to search from dated surname-distribution sources](skills/genealogy-research-recipes/recipes/surname-distribution-locality-leads.md)
- [Check historical given-name counts and rankings](skills/genealogy-research-recipes/recipes/historical-given-name-statistics.md)

#### Trees, relationships and research planning

- [Classify cousin relationships along every documented pedigree path](skills/genealogy-research-recipes/recipes/cousin-relationship-paths.md)
- [Build a ranked descendancy gap worklist](skills/genealogy-research-recipes/recipes/descendancy-gap-worklist.md)
- [Export research findings to a GEDCOM file without changing what they prove](skills/genealogy-research-recipes/recipes/gedcom-research-export.md)
- [Decode Ahnentafel, Henry, Register and NGSQ numbers in charts and compiled genealogies](skills/genealogy-research-recipes/recipes/genealogical-numbering-systems.md)
- [Screen a pedigree for an ICAPGen Four Generation Project](skills/genealogy-research-recipes/recipes/icapgen-four-generation-project-screening.md)
- [Lay out a pedigree graph from parent–child links](skills/genealogy-research-recipes/recipes/pedigree-graph-generation-layout.md)
- [Scope a BCG Kinship-Determination Project](skills/genealogy-research-recipes/recipes/bcg-kinship-determination-project-scope.md)

### DNA

#### DNA reasoning

- [Work an unknown-parentage case with DNA matches and WATO](skills/genealogy-research-recipes/recipes/unknown-parentage-wato.md)
- [Using AI reliably in DNA genealogy research](skills/genealogy-research-recipes/recipes/ai-for-dna-research.md)
- [Interpreting Y-DNA and mtDNA — what a haplogroup or STR/sequence match can (and can't) establish](skills/genealogy-research-recipes/recipes/ydna-mtdna-interpretation.md)
- [X-DNA and Visual/Parental Phasing — where confident-sounding analysis silently goes wrong](skills/genealogy-research-recipes/recipes/xdna-phasing-judgment.md)
- [DNA comparison controls across services](skills/genealogy-research-recipes/recipes/dna-comparison-controls.md)
- [Interpret a genetic pedigree reconstructed from ancient burials](skills/genealogy-research-recipes/recipes/ancient-burial-kinship-evidence.md)
- [Choose autosomal kits and anchor matches for a brick-wall ancestor](skills/genealogy-research-recipes/recipes/autosomal-brick-wall-kit-selection.md)
- [Test surname leads against DNA match clusters](skills/genealogy-research-recipes/recipes/dna-cluster-surname-candidate-testing.md)
- [Evaluate DNA evidence from a historical lock of hair](skills/genealogy-research-recipes/recipes/historical-hair-specimen-attribution.md)
- [Validate a Ped-sim autosomal sharing simulation](skills/genealogy-research-recipes/recipes/ped-sim-autosomal-sharing-validation.md)

#### DNA testing sites and tools

- [Working with 23andMe DNA: matches, matrices, segments, and preservation](skills/genealogy-research-recipes/recipes/23andme-match-research.md)
- [AncestryDNA: eight practical ways to investigate matches](skills/genealogy-research-recipes/recipes/ancestry-dna-match-investigation.md)
- [Maintaining FamilyTreeDNA exports and tree links](skills/genealogy-research-recipes/recipes/ftdna-practical-dna-workflows.md)
- [Working reproducibly with GEDmatch](skills/genealogy-research-recipes/recipes/gedmatch-practical-dna-workflows.md)
- [MyHeritage DNA match investigation playbook](skills/genealogy-research-recipes/recipes/myheritage-dna-match-investigation.md)
- [Practical DNA Painter maps, matrices and tree worklists](skills/genealogy-research-recipes/recipes/dnapainter-practical-dna-workflows.md)
- [Identify the processing and file type of a MyHeritage DNA result](skills/genealogy-research-recipes/recipes/myheritage-kit-processing-and-downloads.md)
- [Test a complex pedigree in BanyanDNA](skills/genealogy-research-recipes/recipes/banyandna-complex-pedigree-analysis.md)
- [WikiTree: Link DNA Tests to the Correct Tester and External Kit](skills/genealogy-research-recipes/recipes/wikitree-dna-tester-links.md)
- [Reconstruct a deceased ancestor’s autosomal kit in Borland Genetics](skills/genealogy-research-recipes/recipes/borland-genetics-ancestor-reconstruction.md)
- [Gather and preserve DNA matches in DNAGedcom Client](skills/genealogy-research-recipes/recipes/dnagedcom-local-gather-workflow.md)
- [Prepare and return an unused FamilyTreeDNA collection kit](skills/genealogy-research-recipes/recipes/ftdna-collection-kit-return.md)
- [Test a Genetic Affairs AutoKinship tree in AutoLineage](skills/genealogy-research-recipes/recipes/genetic-affairs-autokinship-and-autolineage.md)
- [Read a Genetic Affairs AutoTree report for shared-ancestor leads](skills/genealogy-research-recipes/recipes/genetic-affairs-autotree-report-reading.md)
- [Compare DNA shared-match networks in Gephi Desktop](skills/genealogy-research-recipes/recipes/gephi-dna-shared-match-graphs.md)
- [Assess a shared parent’s side with the HAPI-DNA relative detector](skills/genealogy-research-recipes/recipes/hapi-dna-parent-side-detection.md)
- [Investigate a Living DNA match](skills/genealogy-research-recipes/recipes/living-dna-match-investigation.md)
- [Recreate a legacy kit and compare Y-STR results in mitoYDNA](skills/genealogy-research-recipes/recipes/mitoydna-legacy-kit-comparison.md)
- [Estimate close kinship locally from human VCF genotypes](skills/genealogy-research-recipes/recipes/vcf-king-close-kinship.md)
- [Review a DNA connection and relationship status on WikiTree](skills/genealogy-research-recipes/recipes/wikitree-dna-relationship-review.md)

#### Ethnicity, admixture and match outreach

- [Interpret an ancestry-composition (ethnicity) estimate](skills/genealogy-research-recipes/recipes/interpreting-ancestry-composition-estimates.md)
- [Record the run scope before reading a G25, calculator or qpAdm admixture result](skills/genealogy-research-recipes/recipes/admixture-model-run-scope.md)
- [Save, date and compare successive ethnicity-estimate versions](skills/genealogy-research-recipes/recipes/ethnicity-estimate-version-comparison.md)
- [Stage and draft outreach to a DNA match or untested relative](skills/genealogy-research-recipes/recipes/dna-match-outreach-staging.md)

### Genealogy websites and tree software

#### Ancestry

- [Ancestry record-search recovery](skills/genealogy-research-recipes/recipes/ancestry-record-search-recovery.md)
- [Repair an incorrectly accepted Ancestry hint](skills/genealogy-research-recipes/recipes/ancestry-accepted-hint-cleanup.md)
- [Build and verify an Ancestry Pro Tools tree worklist](skills/genealogy-research-recipes/recipes/ancestry-pro-tools-tree-worklists.md)
- [Organize existing media in Ancestry Gallery albums](skills/genealogy-research-recipes/recipes/ancestry-gallery-albums.md)
- [Add an authorized audio recording to an Ancestry profile in a browser](skills/genealogy-research-recipes/recipes/ancestry-browser-audio-upload.md)
- [Find the right people and relationships in an Ancestry tree](skills/genealogy-research-recipes/recipes/ancestry-tree-navigation-and-scope.md)
- [Reconcile duplicate profiles in an Ancestry tree](skills/genealogy-research-recipes/recipes/ancestry-duplicate-profile-reconciliation.md)
- [Recover Ancestry tree invitations and audit invited access](skills/genealogy-research-recipes/recipes/ancestry-tree-invitation-and-access-audit.md)

#### FamilySearch

- [FamilySearch record recovery and Tree maintenance](skills/genealogy-research-recipes/recipes/familysearch-practical-record-workflows.md)
- [Find the right locality and record guide in the FamilySearch Research Wiki](skills/genealogy-research-recipes/recipes/familysearch-research-wiki-locality-routing.md)
- [Recover a RootsTech session or its handout](skills/genealogy-research-recipes/recipes/rootstech-on-demand-session-recovery.md)
- [Stage a separate research tree in FamilySearch User Trees](skills/genealogy-research-recipes/recipes/familysearch-user-tree-research-staging.md)
- [Interpret a match or an empty list in Relatives at RootsTech](skills/genealogy-research-recipes/recipes/relatives-at-rootstech-match-scope.md)
- [Remove a RootsFinder or American AncesTREES archive copy from FamilySearch Genealogies](skills/genealogy-research-recipes/recipes/familysearch-genealogies-archive-removal.md)

#### MyHeritage

- [Recovering historical records with MyHeritage](skills/genealogy-research-recipes/recipes/myheritage-historical-record-search.md)
- [Audit a MyHeritage AI Biography through its contributing sources](skills/genealogy-research-recipes/recipes/myheritage-ai-biography-source-audit.md)
- [Audit a MyHeritage tree with Country Coding](skills/genealogy-research-recipes/recipes/myheritage-country-coding-place-audit.md)
- [Audit MyHeritage Cousin Finder relationships against both trees](skills/genealogy-research-recipes/recipes/myheritage-cousin-finder-audit.md)
- [Turn MyHeritage Family Statistics charts into tree audit worklists](skills/genealogy-research-recipes/recipes/myheritage-family-statistics-worklists.md)
- [Review a MyHeritage GAIA investigation and its evidence](skills/genealogy-research-recipes/recipes/myheritage-gaia-research-review.md)
- [Manage biological, adoptive and foster parents in MyHeritage](skills/genealogy-research-recipes/recipes/myheritage-online-parent-relationships.md)
- [Retrieve and verify MyHeritage photo tags](skills/genealogy-research-recipes/recipes/myheritage-photo-tag-review-and-retrieval.md)
- [Review a MyHeritage profile Hint before copying facts or relatives](skills/genealogy-research-recipes/recipes/myheritage-profile-hint-extraction.md)
- [Audit a MyHeritage tree with consistency checks, timelines and maps](skills/genealogy-research-recipes/recipes/myheritage-tree-event-and-place-audit.md)
- [Audit a MyHeritage Person Discovery before importing a branch](skills/genealogy-research-recipes/recipes/myheritage-person-discovery-audit.md)
- [Associate a MyHeritage site member with a tree profile](skills/genealogy-research-recipes/recipes/myheritage-site-member-profile-association.md)
- [Find MyHeritage relatives and photos hidden by tree views](skills/genealogy-research-recipes/recipes/myheritage-tree-view-scope.md)
- [Find and read a research guide in the MyHeritage Wiki](skills/genealogy-research-recipes/recipes/myheritage-wiki-research-guide-routing.md)

#### WikiTree and Geni

- [Practical Geni research workflows](skills/genealogy-research-recipes/recipes/geni-practical-research-workflows.md)
- [Reconcile a WikiTree cemetery category with Find a Grave](skills/genealogy-research-recipes/recipes/wikitree-cemetery-category-audit.md)
- [Check and add links from Wikidata and FamilySearch to WikiTree](skills/genealogy-research-recipes/recipes/wikitree-cross-site-identifier-links.md)
- [Audit WikiTree profile evidence with the browser extension](skills/genealogy-research-recipes/recipes/wikitree-extension-profile-evidence-audit.md)
- [Check the scope of a WikiTree API relationship result](skills/genealogy-research-recipes/recipes/wikitree-api-relationship-review.md)
- [Find records and check citations with WikiTree Sourcer](skills/genealogy-research-recipes/recipes/wikitree-sourcer-record-and-reference-search.md)
- [Triage WikiTree pedigree sources in the Fan Chart](skills/genealogy-research-recipes/recipes/wikitree-fan-chart-sourcing-audit.md)
- [Find research leads in a WikiTree One Name Study](skills/genealogy-research-recipes/recipes/wikitree-one-name-study-worklists.md)
- [Build and audit a WikiTree+ profile search](skills/genealogy-research-recipes/recipes/wikitree-plus-profile-search.md)
- [Audit when a WikiTree profile gained a claim or citation](skills/genealogy-research-recipes/recipes/wikitree-profile-revision-audit.md)
- [Locate a register entry with WikiTree Record Annotator](skills/genealogy-research-recipes/recipes/wikitree-record-annotation-audit.md)
- [Audit WikiTree profile suggestions as a worklist](skills/genealogy-research-recipes/recipes/wikitree-suggestions-profile-audit.md)
- [Interpret privacy and editing access on a WikiTree Living Notable profile](skills/genealogy-research-recipes/recipes/wikitree-living-notables-profile-access.md)
- [Turn WikiTree CC7 gaps into a parentage worklist](skills/genealogy-research-recipes/recipes/wikitree-cc7-missing-links-worklist.md)
- [Review possible duplicate profiles on WikiTree](skills/genealogy-research-recipes/recipes/wikitree-duplicate-profile-review.md)
- [Repair a WikiTree 1776 Sticker](skills/genealogy-research-recipes/recipes/wikitree-1776-sticker-repair.md)
- [Audit WikiTree profiles using Christmas Tree flags](skills/genealogy-research-recipes/recipes/wikitree-christmas-tree-profile-audit.md)

#### Other websites and tree software

- [Correct a Find a Grave memorial or request its management](skills/genealogy-research-recipes/recipes/find-a-grave-memorial-corrections.md)
- [Family Tree Maker: Ancestry Sync, FamilySearch Branches, Places, Web Search, Undo and Guest Sharing](skills/genealogy-research-recipes/recipes/ftm-research-workflows.md)
- [Trace a Mennonite genealogy entry in GRanDMA](skills/genealogy-research-recipes/recipes/grandma-mennonite-profile-recovery.md)
- [RootsMagic: Reconcile a Local Tree with Ancestry and FamilySearch](skills/genealogy-research-recipes/recipes/rootsmagic-tree-reconciliation-workflow.md)
- [Recover genealogy source files in Zotero](skills/genealogy-research-recipes/recipes/zotero-genealogy-source-file-recovery.md)
- [Audit census gaps with GEDminer](skills/genealogy-research-recipes/recipes/gedminer-census-gap-audit.md)
- [Compare historical person searches across portals with FamGEN](skills/genealogy-research-recipes/recipes/famgen-cross-portal-person-search.md)
- [Audit dated places and family links with Goldie May’s Subway Map](skills/genealogy-research-recipes/recipes/goldie-may-subway-map-audit.md)
- [Search HeritageQuest Online by collection](skills/genealogy-research-recipes/recipes/heritagequest-online-collection-search.md)
- [Check hint coverage in RootsFinder and American AncesTREES](skills/genealogy-research-recipes/recipes/rootsfinder-ancestrees-hint-coverage.md)
- [Recover genealogy pages with the Wayback Machine](skills/genealogy-research-recipes/recipes/wayback-genealogy-site-recovery.md)
- [Recover a genealogy resource behind a broken RootsWeb link](skills/genealogy-research-recipes/recipes/rootsweb-broken-link-recovery.md)
- [Save a selected family branch from Древо Жизни](skills/genealogy-research-recipes/recipes/agelong-tree-filtered-branch-save.md)
- [Find collections and partner access at American Ancestors](skills/genealogy-research-recipes/recipes/americanancestors-collection-routing.md)
- [Choose an ArkivDigital search and recover the underlying volume](skills/genealogy-research-recipes/recipes/arkivdigital-archive-and-index-search.md)
- [Audit a missing GEDCOM event in Behold Place Details](skills/genealogy-research-recipes/recipes/behold-place-details-event-audit.md)
- [Search CompGen Genealogienetz across historical record projects](skills/genealogy-research-recipes/recipes/compgen-genealogienetz-source-search.md)
- [Trace a historical building through Domus and its linked sources](skills/genealogy-research-recipes/recipes/domus-house-history-recovery.md)
- [Read a deceased relative’s Facebook timeline and memorial tributes](skills/genealogy-research-recipes/recipes/facebook-memorial-profile-evidence.md)
- [Trace a historical settlement in Familio Places](skills/genealogy-research-recipes/recipes/familio-locality-research.md)
- [Use Familio’s Great Patriotic War participant map](skills/genealogy-research-recipes/recipes/familio-wartime-participant-map.md)
- [Find record links and research guidance in The Family History Guide](skills/genealogy-research-recipes/recipes/family-history-guide-resource-routing.md)
- [Find and verify a Findmypast member-tree lead](skills/genealogy-research-recipes/recipes/findmypast-member-tree-search.md)
- [Find U.S. Catholic baptisms on Findmypast](skills/genealogy-research-recipes/recipes/findmypast-us-catholic-baptism-search.md)
- [Trace a GEDBAS entry back to its GenOnline tree](skills/genealogy-research-recipes/recipes/gedbas-genonline-source-recovery.md)
- [Build and save Geneanet ancestry and descendancy tables](skills/genealogy-research-recipes/recipes/geneanet-ancestry-and-descendancy-charts.md)
- [Search Geneanet by commune, radius or department](skills/genealogy-research-recipes/recipes/geneanet-geographic-search.md)
- [Interpret a historical occupation in Geneanet](skills/genealogy-research-recipes/recipes/geneanet-historical-occupation-research.md)
- [Audit lifespan dates and living status in a Geneanet tree](skills/genealogy-research-recipes/recipes/geneanet-lifespan-and-living-status-audit.md)
- [Check Geneanet tree visibility after an owner’s death](skills/genealogy-research-recipes/recipes/geneanet-posthumous-tree-visibility.md)
- [Audit missing ancestor events in Geneanet’s Suivi de recherches](skills/genealogy-research-recipes/recipes/geneanet-research-follow-up.md)
- [Triage online and repository research suggestions from GenSmarts](skills/genealogy-research-recipes/recipes/gensmarts-research-suggestion-triage.md)
- [Attach and label family archive material in Gramps Web](skills/genealogy-research-recipes/recipes/gramps-web-family-archive.md)
- [Trace a historical profile and relationship lead in Human Lineage](skills/genealogy-research-recipes/recipes/human-lineage-profile-and-relationship-search.md)
- [Trace a historical biographical lead beyond a notable-people map](skills/genealogy-research-recipes/recipes/notable-people-map-and-dataset-lookup.md)
- [Audit migration and place leads in TreeAlive](skills/genealogy-research-recipes/recipes/treealive-migration-and-place-audit.md)
- [Tag a research group in webtrees](skills/genealogy-research-recipes/recipes/webtrees-shared-note-tagging.md)

### Central and Eastern Europe

#### Central and Eastern Europe by period state

- [Route a Galician or Bukovinian record by date, confession and custodian](skills/genealogy-research-recipes/recipes/galicia-bukovina-habsburg-record-routing.md)
- [Route a Bessarabian or Moldovan record by date, district and bank of the Dniester](skills/genealogy-research-recipes/recipes/bessarabia-moldova-record-routing.md)
- [Route a record from historic Hungary by county, successor state and record type](skills/genealogy-research-recipes/recipes/historic-hungary-record-routing.md)
- [Route an Austrian or Czech-lands vital event to the confessional register that recorded it](skills/genealogy-research-recipes/recipes/austrian-confessional-register-routing.md)

#### Habsburg lands and successor states

- [Trace a person in the Salzburg emigration of 1731–1732](skills/genealogy-research-recipes/recipes/salzburg-emigration-record-recovery.md)
- [Find an Austro-Hungarian soldier in the First World War wounded lists](skills/genealogy-research-recipes/recipes/austro-hungarian-wounded-list-recovery.md)
- [Find a Galician family or estate paper in the dispersed Czołowski collection](skills/genealogy-research-recipes/recipes/czolowski-manuscript-collection-recovery.md)
- [Trace a Galician civil official through Vienna personnel records](skills/genealogy-research-recipes/recipes/galician-civil-official-personnel-recovery.md)
- [Find a house or holding in the permanent Galician cadastre](skills/genealogy-research-recipes/recipes/galician-permanent-cadastre-parcel-recovery.md)
- [Build a Hungarian citizenship transmission chronology](skills/genealogy-research-recipes/recipes/hungarian-citizenship-transmission-evidence.md)
- [Trace a Lemko family through parish administration and postwar resettlement](skills/genealogy-research-recipes/recipes/lemko-parish-and-resettlement-record-recovery.md)
- [Trace a Luxembourg-area settler to the Banat or Batschka](skills/genealogy-research-recipes/recipes/luxembourg-banat-settler-records.md)
- [Recover a Silesian holding in the Karolinian Cadastre](skills/genealogy-research-recipes/recipes/silesian-karolinian-cadastre-recovery.md)
- [Follow Slovenian Genealogical Index clues to parish registers](skills/genealogy-research-recipes/recipes/slovenian-genealogical-index-recovery.md)
- [Trace a Tyrolean noble family through pedigrees and armorials](skills/genealogy-research-recipes/recipes/tyrolean-noble-pedigree-and-armorial-recovery.md)
- [Find Vorarlberg family leads in IGAL collections and journals](skills/genealogy-research-recipes/recipes/vorarlberg-igal-record-routing.md)
- [Route a Salzburg family search to the right archive series](skills/genealogy-research-recipes/recipes/salzburg-historical-archive-routing.md)

#### Poland

- [Route a Polish birth, marriage or death to the right register](skills/genealogy-research-recipes/recipes/polish-parish-and-civil-register-routing.md)
- [Recover a Polish original from an index or archival description](skills/genealogy-research-recipes/recipes/polish-index-original-record-recovery.md)
- [Trace Białystok households through the 1831 cholera committee papers](skills/genealogy-research-recipes/recipes/bialystok-cholera-committee-record-recovery.md)
- [Use the Cmolas estate inventory to test family links](skills/genealogy-research-recipes/recipes/cmolas-estate-inventory-recovery.md)
- [Recover Polish district-commission questionnaires on Nazi occupation crimes](skills/genealogy-research-recipes/recipes/polish-district-commission-questionnaires.md)
- [Trace Polish Second World War service under British command](skills/genealogy-research-recipes/recipes/polish-second-world-war-service-transition.md)
- [Trace food parcel recipients in the JDC Warsaw Office records](skills/genealogy-research-recipes/recipes/warsaw-jdc-relief-records.md)
- [Recover peasant land and settlement files for Radom Governorate](skills/genealogy-research-recipes/recipes/radom-peasant-land-record-recovery.md)
- [Trace a household in the 1910 Białystok railway police lists](skills/genealogy-research-recipes/recipes/bialystok-1910-railway-police-households.md)
- [Find a person in interwar Brześć provincial police reports](skills/genealogy-research-recipes/recipes/brzesc-interwar-police-report-recovery.md)
- [Follow a Klepacze household through the land-consolidation files](skills/genealogy-research-recipes/recipes/klepacze-land-consolidation-records.md)
- [Trace a Kraków house through renumberings and mortgage books](skills/genealogy-research-recipes/recipes/krakow-house-number-and-mortgage-recovery.md)
- [Trace an Ochotnica holding through charters, tax rolls and estate surveys](skills/genealogy-research-recipes/recipes/ochotnica-settlement-and-holding-record-recovery.md)
- [Recover a family or holding from the Ołpiny village court papers](skills/genealogy-research-recipes/recipes/olpiny-village-court-record-recovery.md)
- [Build a Polish citizenship confirmation chronology](skills/genealogy-research-recipes/recipes/polish-citizenship-transmission-evidence.md)
- [Build a Polish-origin evidence packet for repatriation](skills/genealogy-research-recipes/recipes/polish-repatriation-origin-document-chain.md)
- [Trace Polish Second World War military service by formation and command](skills/genealogy-research-recipes/recipes/polish-wwii-army-ussr-record-recovery.md)
- [Reconstruct a Wieliczka family across the 1788 parish census and registers](skills/genealogy-research-recipes/recipes/wieliczka-census-family-reconstruction.md)
- [Trace German colonist households on the Zamoyski estates](skills/genealogy-research-recipes/recipes/zamoyski-estate-german-colonist-records.md)

#### Czech lands

- [Recover a Czech holding’s corvée obligation](skills/genealogy-research-recipes/recipes/czech-estate-corvee-record-recovery.md)
- [Find and read historical Czech census schedules](skills/genealogy-research-recipes/recipes/czech-historical-census-recovery.md)
- [Trace a historical Czech criminal case through newspapers](skills/genealogy-research-recipes/recipes/czech-newspaper-criminal-case-recovery.md)
- [Read a Czech parish death or burial narrative](skills/genealogy-research-recipes/recipes/czech-parish-death-entry-reading.md)
- [Trace a South Bohemian family across farm-name changes](skills/genealogy-research-recipes/recipes/south-bohemian-farm-name-recovery.md)
- [Read a Czech parish birth and baptism entry](skills/genealogy-research-recipes/recipes/czech-parish-baptism-entry-reading.md)
- [Trace a byname across Bohemian and Moravian parish records](skills/genealogy-research-recipes/recipes/czech-parish-byname-recovery.md)
- [Recover a Czech Protestant family from funeral notices](skills/genealogy-research-recipes/recipes/czech-protestant-funeral-notices.md)
- [Trace a Moravian holding in land surveys and rectification files](skills/genealogy-research-recipes/recipes/moravian-land-survey-holding-recovery.md)
- [Prague police residence registers](skills/genealogy-research-recipes/recipes/prague-police-residence-registers.md)

#### Romania

- [Find Romanian historical civil registers by locality and year](skills/genealogy-research-recipes/recipes/romanian-eanr-civil-register-recovery.md)
- [Find the civil register for a historical Ilfov locality](skills/genealogy-research-recipes/recipes/ilfov-civil-register-recovery.md)
- [Find Mehedinți civil registers by locality, event and year](skills/genealogy-research-recipes/recipes/mehedinti-civil-register-recovery.md)
- [Read the 1824–1825 Moldavian foreign-protection register](skills/genealogy-research-recipes/recipes/moldavian-foreign-protection-register.md)
- [Find Romanian Chamber of Labour personnel files](skills/genealogy-research-recipes/recipes/romanian-chamber-of-labour-personnel-files.md)
- [Find a household in Romania’s 1930, 1941 or 1948 census](skills/genealogy-research-recipes/recipes/romanian-historical-census-household-recovery.md)

#### Estonia and Latvia

- [Distinguish Estonian farm bynames from inherited family names](skills/genealogy-research-recipes/recipes/estonian-byname-and-surname-recovery.md)
- [Trace an Estonian household across surname assignment](skills/genealogy-research-recipes/recipes/estonian-surname-and-household-recovery.md)
- [Trace Riga’s Swedish–Finnish parish at St James’s](skills/genealogy-research-recipes/recipes/riga-swedish-finnish-parish-recovery.md)
- [Trace an Estonian manor, parcel or farm through land records](skills/genealogy-research-recipes/recipes/estonian-manor-land-and-farm-records.md)
- [Find Estonian households in municipal and civil-status records](skills/genealogy-research-recipes/recipes/estonian-municipal-and-civil-status-records.md)
- [Recover and compare issues of the Revalische Post-Zeitung](skills/genealogy-research-recipes/recipes/reval-post-zeitung-issue-recovery.md)
- [Trace a Latvian family through Raduraksti](skills/genealogy-research-recipes/recipes/latvia-raduraksti-family-records.md)

#### Muscovy, Russian Empire and Soviet Union

- [Recover a Russian Orthodox metrical-book entry through the period parish, the consistory copy and its margin notes](skills/genealogy-research-recipes/recipes/russian-orthodox-metrical-book-recovery.md)
- [Trace a Black Sea Cossack household from Kuban to its place of origin](skills/genealogy-research-recipes/recipes/black-sea-cossack-kuban-household-recovery.md)
- [Recover a Russian-Empire Jewish metrical entry through the registering rabbinate and its substitutes](skills/genealogy-research-recipes/recipes/russian-empire-jewish-metrical-book-recovery.md)
- [Trace a Chechen or Ingush family through the 1944 deportation and special settlement](skills/genealogy-research-recipes/recipes/chechen-ingush-1944-deportation-records.md)
- [Recover a historical address or telephone directory for Eastern Europe](skills/genealogy-research-recipes/recipes/eastern-european-historical-directory-recovery.md)
- [Push a Ural or Siberian peasant line before 1719 through Muscovite census, fiscal and fugitive-inquiry books](skills/genealogy-research-recipes/recipes/muscovite-census-settler-origin-recovery.md)
- [Recover Old Believer and Edinoverie families from raskol series in consistory, revision, district and police fonds](skills/genealogy-research-recipes/recipes/old-believer-sectarian-record-recovery.md)
- [Rebuild a Russian Orthodox cleric's career and household from directories, eparchial gazettes and clergy registers](skills/genealogy-research-recipes/recipes/orthodox-clergy-record-recovery.md)
- [Recovering a Russian Empire emigrant's origin locality](skills/genealogy-research-recipes/recipes/russian-empire-emigrant-origin-recovery.md)
- [Read a Russian-Empire estate label as a dated registration status and choose the series by date](skills/genealogy-research-recipes/recipes/russian-estate-registration-status.md)
- [Audit a transcription of a Russian confession list or revision list against the images](skills/genealogy-research-recipes/recipes/russian-household-list-transcription-audit.md)
- [Recover a pre-1917 Russian official's service list through the employing institution's fond](skills/genealogy-research-recipes/recipes/russian-imperial-service-record-recovery.md)
- [Recover separate military and Soviet-repression record episodes](skills/genealogy-research-recipes/recipes/russian-military-repression-record-episodes.md)
- [Read Russian Orthodox confession lists household by household across years](skills/genealogy-research-recipes/recipes/russian-orthodox-confession-list-reading.md)
- [Chain a Russian-Empire revision-list household across copies, sections and revisions (Urals evidence)](skills/genealogy-research-recipes/recipes/russian-revision-list-household-chaining.md)
- [Reconstitute a Russian village's families when a generation's records are missing](skills/genealogy-research-recipes/recipes/russian-village-family-reconstitution.md)
- [Find household-level series in volost, village-society and town-administration fonds](skills/genealogy-research-recipes/recipes/russian-volost-town-administration-records.md)
- [Recover a pupil or student through school, district, copy and later-file layers](skills/genealogy-research-recipes/recipes/school-university-record-recovery.md)
- [Recover Soviet personal files when ZAGS or metrical records are lost](skills/genealogy-research-recipes/recipes/soviet-personal-file-recovery.md)
- [Use the Altai archive’s paid digital reading room](skills/genealogy-research-recipes/recipes/altai-archive-digital-reading-room.md)
- [Trace a Russian locality in Bookplaces and Tenishev’s surveys](skills/genealogy-research-recipes/recipes/bookplaces-russian-locality-context.md)
- [Recover and read an imperial Siberian exile list](skills/genealogy-research-recipes/recipes/imperial-siberian-exile-list-recovery.md)
- [Recover a village’s trades from the 1907 Kostroma settlement list](skills/genealogy-research-recipes/recipes/kostroma-settlement-trades.md)
- [Recover a civilian Defence of Leningrad medal record](skills/genealogy-research-recipes/recipes/leningrad-defence-medal-record-recovery.md)
- [Trace a wartime Leningrad resident and evacuation](skills/genealogy-research-recipes/recipes/leningrad-siege-residence-and-evacuation.md)
- [Find a Moscow Central State Archive file through the electronic reading room](skills/genealogy-research-recipes/recipes/moscow-central-state-archive-reading-room.md)
- [Recover and identify a subject in Moscow Okhrana surveillance diaries](skills/genealogy-research-recipes/recipes/moscow-okhrana-surveillance-diary-recovery.md)
- [Find Nizhny Novgorod archive files by historical settlement](skills/genealogy-research-recipes/recipes/nizhny-novgorod-archive-inventory-search.md)
- [Trace a Nizhny Novgorod rural trade or seasonal work lead](skills/genealogy-research-recipes/recipes/nizhny-novgorod-rural-trades-and-seasonal-work.md)
- [Trace a person in a 1927 Novgorod GPU operational report](skills/genealogy-research-recipes/recipes/novgorod-gpu-operational-report-recovery.md)
- [Recover an RSFSR return questionnaire for a First World War prisoner](skills/genealogy-research-recipes/recipes/rsfsr-prisoner-return-questionnaire-recovery.md)
- [Trace a Russian diaspora obituary from the Russian State Library index](skills/genealogy-research-recipes/recipes/russian-diaspora-obituary-index.md)
- [Search Russian Empire First World War refugee lists](skills/genealogy-research-recipes/recipes/russian-empire-first-world-war-refugee-lists.md)
- [Read a Russian Empire passport and recover its supporting papers](skills/genealogy-research-recipes/recipes/russian-empire-passport-and-exit-records.md)
- [Recover a Russian Empire subjecthood petition and its outcome](skills/genealogy-research-recipes/recipes/russian-empire-subjecthood-petitions.md)
- [Recover a historical Russian newspaper issue across holdings](skills/genealogy-research-recipes/recipes/russian-historical-newspaper-issue-recovery.md)
- [Recover a Russian Imperial Army enlisted soldier’s intake and service records](skills/genealogy-research-recipes/recipes/russian-imperial-enlisted-service-record-recovery.md)
- [Trace land possession in a pre-reform Russian uezd court file](skills/genealogy-research-recipes/recipes/russian-imperial-uezd-court-land-files.md)
- [Choose and interpret a Russian ZAGS death certificate or extract](skills/genealogy-research-recipes/recipes/russian-zags-death-record-recovery.md)
- [Distinguish a restored Russian ZAGS birth entry from a repeat certificate](skills/genealogy-research-recipes/recipes/russian-zags-restored-birth-records.md)
- [Trace a Russo-Japanese War participant in Russian records](skills/genealogy-research-recipes/recipes/russo-japanese-war-participant-record-recovery.md)
- [Consult a file at the Ryazan State Archive after an online miss](skills/genealogy-research-recipes/recipes/ryazan-state-archive-reading-room.md)
- [Recover and read a 1926 Soviet population census return](skills/genealogy-research-recipes/recipes/soviet-1926-population-census-recovery.md)
- [Read family and locality leads in the Soviet Bezbozhnik magazine](skills/genealogy-research-recipes/recipes/soviet-bezbozhnik-press-evidence.md)
- [Trace a Soviet civilian deported for forced labor during World War II](skills/genealogy-research-recipes/recipes/soviet-civilian-forced-labor-record-recovery.md)
- [Read Soviet housing allocation, tenancy and privatization records](skills/genealogy-research-recipes/recipes/soviet-housing-allocation-evidence.md)
- [Read Soviet wartime military family allowance and survivor pension papers](skills/genealogy-research-recipes/recipes/soviet-wartime-military-family-benefits.md)
- [Trace a Soviet wartime mobilization deferment](skills/genealogy-research-recipes/recipes/soviet-wartime-mobilization-deferment-records.md)
- [Read Cossack household lists for the Sunzha Line](skills/genealogy-research-recipes/recipes/sunzha-cossack-household-list-recovery.md)
- [Recover a Tula militia recruit in the rolls for the War of 1812](skills/genealogy-research-recipes/recipes/tula-1812-militia-roll-recovery.md)
- [Trace a Tula diocesan marriage petition to the ruling and wedding](skills/genealogy-research-recipes/recipes/tula-diocesan-marriage-permission-recovery.md)
- [Trace early Tula households in printed scribal and census books](skills/genealogy-research-recipes/recipes/tula-scribal-and-census-book-recovery.md)
- [Find Moscow Governorate parish and revision files through Maximova’s district guides](skills/genealogy-research-recipes/recipes/zvenigorod-podolsk-archival-guide-recovery.md)

#### Ukraine

- [Recovering and identifying Ukrainian archival guides in ELIB](skills/genealogy-research-recipes/recipes/elib-ukrainian-archive-reference-books.md)
- [Finding Jewish genealogical lists behind archival catalogue titles](skills/genealogy-research-recipes/recipes/jewish-archival-list-triage.md)
- [Trace a Nizhyn Greek family through the Greek Magistrate records](skills/genealogy-research-recipes/recipes/nizhyn-greek-magistrate-records.md)
- [Trace a North Azov Greek household through Holodomor testimony and records](skills/genealogy-research-recipes/recipes/north-azov-holodomor-household-evidence.md)
- [Recover an early Chernihiv-area civil divorce entry](skills/genealogy-research-recipes/recipes/chernihiv-early-civil-divorce-registers.md)
- [Trace a Chernihiv Orthodox divorce through the consistory](skills/genealogy-research-recipes/recipes/chernihiv-orthodox-consistory-divorce.md)
- [Find early newspapers published in the lands of present-day Ukraine](skills/genealogy-research-recipes/recipes/early-ukrainian-newspaper-title-discovery.md)
- [Trace Nizhyn Greek families and institutions in historical travel accounts](skills/genealogy-research-recipes/recipes/nizhyn-greek-community-travel-accounts.md)
- [Find the surviving Ukrainian metrical book and its available images](skills/genealogy-research-recipes/recipes/ukrainian-metrical-book-portal-routing.md)

#### Jewish records

- [Name mismatch in a Russian-Empire Jewish family — which branch, and what DNA can still say](skills/genealogy-research-recipes/recipes/russian-empire-jewish-identity-attribution.md)
- [Jewish genealogy: conditional naming, town and DNA clues](skills/genealogy-research-recipes/recipes/jewish-genealogy-conditional-hypotheses.md)
- [JewishGen searches that recover families missed by a name-and-town query](skills/genealogy-research-recipes/recipes/jewishgen-search-family-reconstruction.md)
- [Ashkenazi given-name variants from Beider's indexes](skills/genealogy-research-recipes/recipes/beider-given-name-variants.md)
- [Recovering HebrewBooks search misses](skills/genealogy-research-recipes/recipes/hebrewbooks-search-recovery.md)
- [Follow a Holocaust-era index hit to its register or list](skills/genealogy-research-recipes/recipes/holocaust-register-and-survivor-list-recovery.md)
- [Find and interpret a town’s Yizkor book](skills/genealogy-research-recipes/recipes/town-yizkor-book-recovery.md)
- [Interpret a Holocaust name record through its underlying source](skills/genealogy-research-recipes/recipes/holocaust-testimony-source-interpretation.md)
- [Search and read an entry in the Israel immigration lists (1919–1974)](skills/genealogy-research-recipes/recipes/israel-immigration-list-research.md)
- [Recover Lithuanian-Jewish household and residence register evidence](skills/genealogy-research-recipes/recipes/lithuanian-jewish-household-registers.md)
- [Search rabbinic and Hasidic literature for a person or a lineage](skills/genealogy-research-recipes/recipes/rabbinic-literature-person-search.md)
- [Recover a Vienna Jewish emigration questionnaire and its household](skills/genealogy-research-recipes/recipes/vienna-jewish-emigration-questionnaires.md)
- [Trace Sephardic families in ancien régime southwest France](skills/genealogy-research-recipes/recipes/ancien-regime-french-sephardic-records.md)
- [Trace a Jewish refugee through the British detention camps in Cyprus](skills/genealogy-research-recipes/recipes/cyprus-detention-record-recovery.md)
- [Trace Jewish surname adoption in German lands and neighboring jurisdictions](skills/genealogy-research-recipes/recipes/german-jewish-surname-adoption-records.md)
- [Build an Aliyah ancestry document chain from former Soviet records](skills/genealogy-research-recipes/recipes/israel-aliyah-soviet-document-chain.md)
- [Trace a Jewish family in postwar displaced persons camp records](skills/genealogy-research-recipes/recipes/jewish-displaced-persons-camp-record-recovery.md)
- [Find and interpret records of Jewish hometown societies](skills/genealogy-research-recipes/recipes/jewish-landsmanshaft-record-recovery.md)
- [Read a Jewish wimpel for a birth and trace the binder’s provenance](skills/genealogy-research-recipes/recipes/jewish-wimpel-inscription-and-provenance.md)
- [Link Obergrombach Jewish burial society accounts to graves and households](skills/genealogy-research-recipes/recipes/obergrombach-jewish-burial-society-records.md)
- [Recover death dates from synagogue yahrzeit plaques](skills/genealogy-research-recipes/recipes/synagogue-yahrzeit-plaque-evidence.md)
- [Recover a Westphalia-Lippe Jewish or dissenter civil register entry](skills/genealogy-research-recipes/recipes/westphalia-lippe-jewish-dissenter-registers.md)

### Western Europe

#### Germany

- [Recover a German register entry through its locality, record offices and register version](skills/genealogy-research-recipes/recipes/german-register-image-recovery.md)
- [Recover a Baden-Württemberg denazification file](skills/genealogy-research-recipes/recipes/baden-wuerttemberg-denazification-file-recovery.md)
- [Recover a German compensation file from a Lastenausgleich or Wiedergutmachung index hit](skills/genealogy-research-recipes/recipes/german-compensation-file-recovery.md)
- [Trace a German emigrant's home town through emigration files, indexes and the parish register](skills/genealogy-research-recipes/recipes/german-emigrant-origin-sources.md)
- [Trace a journey from a Prussian artisan’s travel papers](skills/genealogy-research-recipes/recipes/prussian-artisan-travel-permit-reading.md)
- [Recover German local census lists and residential-registration entries](skills/genealogy-research-recipes/recipes/german-local-census-registration-recovery.md)
- [Route a German soldier to the military series that survive for his period, army and rank](skills/genealogy-research-recipes/recipes/german-military-record-period-routing.md)
- [Read German official-gazette personnel, expulsion and expatriation notices as dated administrative notices](skills/genealogy-research-recipes/recipes/german-official-gazette-notice-search.md)
- [Find and read a Nazi-era ancestry proof as a certified copy of register entries](skills/genealogy-research-recipes/recipes/nazi-era-ancestry-proof-records.md)
- [Read dates in German church registers](skills/genealogy-research-recipes/recipes/german-church-register-date-reading.md)
- [Find German Noble Families in the Gotha Handbooks](skills/genealogy-research-recipes/recipes/german-nobility-handbook-recovery.md)
- [Recover a historical German newspaper issue](skills/genealogy-research-recipes/recipes/german-historical-newspaper-portal-recovery.md)
- [Recover Portuguese-Jewish records along the Elbe](skills/genealogy-research-recipes/recipes/elbe-portuguese-jewish-register-recovery.md)
- [Find and read a German Lutheran confirmation register](skills/genealogy-research-recipes/recipes/german-lutheran-confirmation-register-recovery.md)
- [Find a resolution in Hamburg’s Portuguese-Jewish congregation minutes](skills/genealogy-research-recipes/recipes/hamburg-portuguese-jewish-minutes-recovery.md)
- [Test a reading of an old German handwritten word](skills/genealogy-research-recipes/recipes/old-german-handwriting-comparison.md)
- [Recover a Berleburg marriage contract from the Wittgenstein registers](skills/genealogy-research-recipes/recipes/berleburg-marriage-contract-recovery.md)
- [Find family documents in the Berlin 1945 collection](skills/genealogy-research-recipes/recipes/berlin-postwar-family-document-recovery.md)
- [Recover mining personnel cards in the Bochum Mining Archive](skills/genealogy-research-recipes/recipes/bochum-mining-workforce-record-recovery.md)
- [Recover a postwar emigrant’s Bremen card and check the departure](skills/genealogy-research-recipes/recipes/bremen-postwar-emigrant-card-recovery.md)
- [Recover a will in Bremen’s testament books](skills/genealogy-research-recipes/recipes/bremen-testament-book-recovery.md)
- [Recover a historical Cologne civil death certificate](skills/genealogy-research-recipes/recipes/cologne-civil-death-record-recovery.md)
- [Trace an old Cologne church or address across Altes Köln and Kölner Bürger](skills/genealogy-research-recipes/recipes/cologne-historical-church-and-street-recovery.md)
- [Recover Darmstadt council minutes and municipal files in Arcinsys](skills/genealogy-research-recipes/recipes/darmstadt-municipal-record-recovery.md)
- [Search depeve person mentions and review proposed identities](skills/genealogy-research-recipes/recipes/depeve-person-search-and-identity-review.md)
- [Trace a Dortmund property through the Urkataster and its maps](skills/genealogy-research-recipes/recipes/dortmund-urkataster-parcel-recovery.md)
- [Trace a historical beekeeping lead in East Prussian dues records](skills/genealogy-research-recipes/recipes/east-prussian-beekeeping-dues.md)
- [Trace an early Elberfeld family through cards and property transfers](skills/genealogy-research-recipes/recipes/elberfeld-family-cards-and-property-transfers.md)
- [Find French-period records for Mörsch, Roxheim and Studernheim](skills/genealogy-research-recipes/recipes/frankenthal-french-period-record-recovery.md)
- [Choose the German birth record that can show origins after adoption](skills/genealogy-research-recipes/recipes/german-adoption-birth-register-access.md)
- [Recover a historical notice in the Allgemeiner Polizei-Anzeiger](skills/genealogy-research-recipes/recipes/german-allgemeiner-polizei-anzeiger-recovery.md)
- [Build the evidence for German citizenship restitution](skills/genealogy-research-recipes/recipes/german-citizenship-restitution-evidence.md)
- [Trace a German company or association in the Registerportal](skills/genealogy-research-recipes/recipes/german-commercial-and-association-registers.md)
- [Trace an Imperial German millionaire from Martin’s yearbooks to the mapped address](skills/genealogy-research-recipes/recipes/german-empire-millionaire-yearbook-recovery.md)
- [Read German regional farm and retirement designations](skills/genealogy-research-recipes/recipes/german-farm-status-designations.md)
- [Trace Nazi persecution through Munich and Saarland memorial records](skills/genealogy-research-recipes/recipes/german-local-persecution-memorials.md)
- [Identify a Nazi forced-labour site from a wartime place clue](skills/genealogy-research-recipes/recipes/german-nazi-forced-labour-site-recovery.md)
- [Audit a German Ortsfamilienbuch before relying on a missing event](skills/genealogy-research-recipes/recipes/german-ortsfamilienbuch-coverage-audit.md)
- [Trace families separated by the Second World War in German tracing records](skills/genealogy-research-recipes/recipes/german-postwar-family-tracing-records.md)
- [Find a German marriage in published Trauregister volumes](skills/genealogy-research-recipes/recipes/german-printed-marriage-register-indexes.md)
- [Recover a German Reich consular registration or passport entry](skills/genealogy-research-recipes/recipes/german-reich-consular-register-recovery.md)
- [Trace a German teacher through historical school calendars](skills/genealogy-research-recipes/recipes/german-teacher-calendar-recovery.md)
- [Read German World War death notifications in family papers](skills/genealogy-research-recipes/recipes/german-world-war-family-death-notifications.md)
- [Trace a historical person or place through GND authority records](skills/genealogy-research-recipes/recipes/gnd-person-place-authority-research.md)
- [Verify Saxon church and parish entries in GOV](skills/genealogy-research-recipes/recipes/gov-church-and-parish-verification.md)
- [Recover loan and guardianship evidence in Griesbach Schuldbriefe](skills/genealogy-research-recipes/recipes/griesbach-schuldbrief-recovery.md)
- [Recover a historical Hamm charter or protection record](skills/genealogy-research-recipes/recipes/hamm-charter-and-protection-record-recovery.md)
- [Recover a detention entry in Herford’s Kerkerbücher](skills/genealogy-research-recipes/recipes/herford-kerkerbuecher-recovery.md)
- [Trace a holding in the Karow Hausbuch near Genthin](skills/genealogy-research-recipes/recipes/karow-manorial-land-register-recovery.md)
- [Recover a Krupp employee’s personnel card](skills/genealogy-research-recipes/recipes/krupp-workforce-card-recovery.md)
- [Retrieve a digitized or reading-room file at Landesarchiv NRW](skills/genealogy-research-recipes/recipes/landesarchiv-nrw-digitized-and-reading-room-access.md)
- [Recover a Leipzig church entry or testament through the two card indexes](skills/genealogy-research-recipes/recipes/leipzig-family-and-testament-card-recovery.md)
- [Recover Mainz birth and apprenticeship letters](skills/genealogy-research-recipes/recipes/mainz-birth-and-apprenticeship-letters.md)
- [Read imposed Israel and Sara names in German civil registers](skills/genealogy-research-recipes/recipes/nazi-era-imposed-given-name-annotations.md)
- [Recover a North Rhine-Westphalia denazification file](skills/genealogy-research-recipes/recipes/north-rhine-westphalia-denazification-file-recovery.md)
- [Recover a biographical lead in the Oberdeutsche Personendatenbank](skills/genealogy-research-recipes/recipes/oberdeutsche-personendatenbank-recovery.md)
- [Find Paderborn municipal and school records in the digital reading room](skills/genealogy-research-recipes/recipes/paderborn-digital-reading-room.md)
- [Trace a pilgrim in the Passau diocese's miracle books](skills/genealogy-research-recipes/recipes/passau-pilgrimage-miracle-book-recovery.md)
- [Read an early Prussian civil register act](skills/genealogy-research-recipes/recipes/prussian-civil-act-reading.md)
- [Find a Prussian family dossier in the Heroldsamt records](skills/genealogy-research-recipes/recipes/prussian-heroldsamt-family-file-recovery.md)
- [Recover Reichsbahn career notices for workers in the former German eastern territories](skills/genealogy-research-recipes/recipes/reichsbahn-personnel-notice-recovery.md)
- [Find Nazi-era forced sterilization files in Rhineland-Palatinate](skills/genealogy-research-recipes/recipes/rhineland-palatinate-forced-sterilization-files.md)
- [Trace a Saarland miner through mine, personnel and accident records](skills/genealogy-research-recipes/recipes/saarland-mining-archive-recovery.md)
- [Find a wartime death or disappearance in Unna’s memorial books](skills/genealogy-research-recipes/recipes/unna-second-world-war-memorial-books.md)
- [Find a Wesel citizen, pupil or church account in the city’s source editions](skills/genealogy-research-recipes/recipes/wesel-citizenship-school-and-church-accounts.md)
- [Find Württemberg church administration and parish council records](skills/genealogy-research-recipes/recipes/wuerttemberg-church-administration-records.md)

#### France, Belgium, the Netherlands and Switzerland

- [Route French records by département, creator, series and access rule](skills/genealogy-research-recipes/recipes/french-departmental-record-routing.md)
- [Recover and read an Amsterdam City Archives register entry](skills/genealogy-research-recipes/recipes/amsterdam-archival-record-recovery.md)
- [Recover a historical newspaper notice in Delpher](skills/genealogy-research-recipes/recipes/delpher-dutch-newspaper-search.md)
- [Recover Dutch civil acts and the church register kept before civil registration](skills/genealogy-research-recipes/recipes/dutch-civil-church-record-recovery.md)
- [Find and verify a French historical record in Filae](skills/genealogy-research-recipes/recipes/filae-historical-record-search.md)
- [Extract French and Belgian civil acts field by field](skills/genealogy-research-recipes/recipes/french-belgian-civil-act-extraction.md)
- [Trace a French sailor through maritime registers and crew rolls](skills/genealogy-research-recipes/recipes/french-maritime-registration-and-crew.md)
- [Find a French service member's hospital record before 1914](skills/genealogy-research-recipes/recipes/france-pre-1914-military-hospital-records.md)
- [Find early press and Yiddish literary accounts of the Dreyfus Affair](skills/genealogy-research-recipes/recipes/dreyfus-affair-press-and-literary-accounts.md)
- [Follow a French succession or absence table to its declaration](skills/genealogy-research-recipes/recipes/french-succession-and-absence-tables.md)
- [Find a French civil-register lead through GénéaBank](skills/genealogy-research-recipes/recipes/geneabank-french-association-transcription-search.md)
- [Trace a Swiss family through its place of origin](skills/genealogy-research-recipes/recipes/swiss-place-of-origin-record-recovery.md)
- [Trace a Vaud foundling from baptism to a naming decision](skills/genealogy-research-recipes/recipes/vaud-foundling-baptism-and-naming-records.md)
- [Recover Amsterdam notarial deeds for a Sephardic family](skills/genealogy-research-recipes/recipes/amsterdam-sephardic-notarial-deed-recovery.md)
- [Find a person in Bern’s records of the 1653 Peasant Revolt](skills/genealogy-research-recipes/recipes/bern-1653-peasant-revolt-records.md)
- [Recover a Bordeaux-area foreign resident’s declaration](skills/genealogy-research-recipes/recipes/bordeaux-foreign-resident-register-recovery.md)
- [Identify a bearer of the Caraman-Chimay title in Belgian records](skills/genealogy-research-recipes/recipes/caraman-chimay-title-identification.md)
- [Find Dutch archival pages through machine transcriptions](skills/genealogy-research-recipes/recipes/dutch-archival-transcription-recovery.md)
- [Recover a Dutch wartime collaboration investigation from the CABR](skills/genealogy-research-recipes/recipes/dutch-cabr-case-file-recovery.md)
- [Trace seasonal work from German lands to the Netherlands](skills/genealogy-research-recipes/recipes/dutch-german-seasonal-migration.md)
- [Recover a German civil act in the Dutch Red Cross collection](skills/genealogy-research-recipes/recipes/dutch-red-cross-german-civil-record-recovery.md)
- [Obtain and interpret an applicant’s Dutch relinquishment or adoption file](skills/genealogy-research-recipes/recipes/dutch-relinquishment-and-adoption-file-access.md)
- [Trace the wartime resale of a confiscated Jewish property in the Netherlands](skills/genealogy-research-recipes/recipes/dutch-wartime-property-sale-recovery.md)
- [Distinguish ambiguous e and s in early modern French records](skills/genealogy-research-recipes/recipes/early-modern-french-letterforms.md)
- [Recover an East Belgian Second World War death from the Verviers dossiers](skills/genealogy-research-recipes/recipes/east-belgian-wartime-death-dossiers.md)
- [Choose a Finistère genealogy database and recover the underlying record](skills/genealogy-research-recipes/recipes/finistere-genealogy-centre-record-routing.md)
- [Find a soldier in French royal and Napoleonic troop registers](skills/genealogy-research-recipes/recipes/french-ancien-regime-napoleonic-troop-registers.md)
- [Trace a French warship and its naval personnel in SHD records](skills/genealogy-research-recipes/recipes/french-navy-operations-and-personnel.md)
- [Recover a personal notice from the French Bulletin des lois or Journal officiel](skills/genealogy-research-recipes/recipes/french-official-gazette-notice-recovery.md)
- [Read tenant and heir evidence in a French seigneurial rent declaration](skills/genealogy-research-recipes/recipes/french-seigneurial-rent-and-tenant-evidence.md)
- [Recover a Fribourg notarial act in Bibliotheca Otolandana BO1](skills/genealogy-research-recipes/recipes/fribourg-otolandana-notarial-act-recovery.md)
- [Recover a Légion d’honneur dossier through Geneanet](skills/genealogy-research-recipes/recipes/geneanet-legion-d-honneur-dossier-recovery.md)
- [Recover a historical act from Leuven’s aldermen’s registers](skills/genealogy-research-recipes/recipes/leuven-aldermens-register-recovery.md)
- [Trace a Limburg household or parcel in AEZEL](skills/genealogy-research-recipes/recipes/limburg-aezel-record-recovery.md)
- [Recover a historical notarial act in the Lorraine–Saar borderland](skills/genealogy-research-recipes/recipes/lorraine-saar-notarial-act-recovery.md)
- [Find a historical Namur newspaper item through Wallonia’s archives](skills/genealogy-research-recipes/recipes/namur-historical-newspaper-search.md)
- [Recover an Old West India Company concession or commission](skills/genealogy-research-recipes/recipes/old-west-india-company-concession-recovery.md)
- [Trace a Sedan Reformed family through registers and migration records](skills/genealogy-research-recipes/recipes/sedan-reformed-register-and-migration-recovery.md)
- [Find a subscriber in historical Swiss telephone directories](skills/genealogy-research-recipes/recipes/swiss-historical-telephone-directory-recovery.md)

#### Italy

- [Recover an Italian ancestor in the Stato civile, parish books and conscription lists](skills/genealogy-research-recipes/recipes/italian-stato-civile-parish-record-recovery.md)
- [Recover an Italian emigrant proxy-marriage file across parish, comune and consulate](skills/genealogy-research-recipes/recipes/italian-emigrant-proxy-marriage-recovery.md)
- [Trace a Florence foundling from the admission register to a recognition token](skills/genealogy-research-recipes/recipes/italian-foundling-intake-record-recovery.md)
- [Trace a historical Italian property through the cadastre and notarial acts](skills/genealogy-research-recipes/recipes/italian-historical-cadastre-recovery.md)
- [Recover an Italian military internee’s captivity and death records](skills/genealogy-research-recipes/recipes/italian-military-internee-record-recovery.md)
- [Trace Italian Second World War captivity across prisoner records](skills/genealogy-research-recipes/recipes/italian-second-world-war-captivity-records.md)
- [Trace an Italian family firm through Chamber of Commerce records](skills/genealogy-research-recipes/recipes/italian-chamber-of-commerce-business-records.md)
- [Identify an Italian military tag and follow it to the service register](skills/genealogy-research-recipes/recipes/italian-military-identification-tag-recovery.md)
- [Recover an Italian household in nominative census sheets](skills/genealogy-research-recipes/recipes/italian-nominative-census-household-recovery.md)
- [Recover an Italian royal marriage dispensation under the 1865 code](skills/genealogy-research-recipes/recipes/italian-royal-marriage-dispensation-recovery.md)
- [Read widow status in an Italian war-pension claim](skills/genealogy-research-recipes/recipes/italian-war-pension-widow-status.md)
- [Find Vatican Library holdings and verify folio access](skills/genealogy-research-recipes/recipes/digi-vatlib-holdings-and-image-recovery.md)
- [Recover a Florentine household from the Catasto](skills/genealogy-research-recipes/recipes/florentine-catasto-household-recovery.md)
- [Read households in Italian parish stati delle anime](skills/genealogy-research-recipes/recipes/italian-status-animarum-household-reading.md)

#### Spain, Portugal and Andorra

- [Route a Spanish or Andorran record to the archive that holds it on the event date](skills/genealogy-research-recipes/recipes/spanish-civil-parish-record-routing.md)
- [Recover a Mérida–Badajoz cleric’s ordination files](skills/genealogy-research-recipes/recipes/merida-badajoz-clergy-ordination-records.md)
- [Identify the right Mérida-Badajoz ecclesiastical fonds](skills/genealogy-research-recipes/recipes/merida-badajoz-ecclesiastical-fonds.md)
- [Reconstruct a household from Mérida-Badajoz parish lists](skills/genealogy-research-recipes/recipes/merida-badajoz-parish-household-lists.md)
- [Find a pastoral visitation and parish return in Mérida-Badajoz](skills/genealogy-research-recipes/recipes/merida-badajoz-pastoral-visitation-records.md)
- [Recover family files in the Order of Alcántara fonds at Mérida-Badajoz](skills/genealogy-research-recipes/recipes/order-of-alcantara-file-recovery.md)
- [Recover a Portuguese ancestor in the parish and civil registers of mainland Portugal, the Azores and Madeira](skills/genealogy-research-recipes/recipes/portuguese-parish-civil-register-recovery.md)
- [Read variant name forms and abbreviations in historical Spanish records](skills/genealogy-research-recipes/recipes/historical-spanish-name-and-word-forms.md)
- [Trace an Iberian converso lead in Inquisition records](skills/genealogy-research-recipes/recipes/iberian-converso-inquisition-research.md)
- [Trace staged Portuguese emigration to Brazil](skills/genealogy-research-recipes/recipes/portuguese-emigration-to-brazil-record-chain.md)
- [Build a Portuguese nationality document chain through a grandparent](skills/genealogy-research-recipes/recipes/portuguese-grandparent-nationality-document-chain.md)
- [Trace Portuguese military enrollment and service records](skills/genealogy-research-recipes/recipes/portuguese-military-enrollment-record-recovery.md)
- [Read surnames in historical Spanish records](skills/genealogy-research-recipes/recipes/spanish-surname-evidence.md)

### Britain and Ireland

#### England, Wales and the Channel Islands

- [Read England and Wales GRO and FreeBMD index entries as registration observations](skills/genealogy-research-recipes/recipes/england-wales-gro-index-recovery.md)
- [Read England and Wales censuses and the 1939 Register under each year's own rules](skills/genealogy-research-recipes/recipes/uk-census-and-1939-register-interpretation.md)
- [Read a Domesday holding and test a claim of service at Hastings](skills/genealogy-research-recipes/recipes/domesday-landholder-and-hastings-claims.md)
- [Recover a County Durham Home Guard enrolment record](skills/genealogy-research-recipes/recipes/durham-home-guard-record-recovery.md)
- [Recover an England or Wales divorce petition and decree](skills/genealogy-research-recipes/recipes/england-wales-historical-divorce-recovery.md)
- [Reconstruct an English Chancery suit from its separate series](skills/genealogy-research-recipes/recipes/english-chancery-equity-suit-recovery.md)
- [Recover English records beyond the parish register](skills/genealogy-research-recipes/recipes/english-nonregister-record-recovery.md)
- [Recover a Jersey household from German Occupation registration cards](skills/genealogy-research-recipes/recipes/jersey-occupation-registration-card-recovery.md)
- [Trace addresses in historical electoral registers](skills/genealogy-research-recipes/recipes/england-wales-historical-electoral-register-recovery.md)
- [Trace English copyhold and leasehold records](skills/genealogy-research-recipes/recipes/english-copyhold-and-leasehold-recovery.md)
- [Recover tithe maps and apportionments in England and Wales](skills/genealogy-research-recipes/recipes/england-wales-tithe-apportionment-recovery.md)
- [Identify a Guernsey newspaper issue from a Priaulx Library extract](skills/genealogy-research-recipes/recipes/guernsey-priaulx-newspaper-issue-recovery.md)
- [Trace London apothecaries and pharmacists](skills/genealogy-research-recipes/recipes/london-apothecary-and-pharmacy-records.md)
- [Recover London fire insurance policies](skills/genealogy-research-recipes/recipes/london-fire-insurance-policy-recovery.md)
- [Trace hospital and settlement records in London Lives](skills/genealogy-research-recipes/recipes/london-lives-hospital-and-settlement-records.md)
- [Recover Worcestershire Quarter Sessions orders and papers](skills/genealogy-research-recipes/recipes/worcestershire-quarter-sessions-order-book-recovery.md)
- [Read London Blitz bomb-census locations](skills/genealogy-research-recipes/recipes/london-blitz-bomb-census-map.md)
- [Trace a St Bartholomew’s Hospital benefactor from the Great Hall boards](skills/genealogy-research-recipes/recipes/barts-hospital-benefactor-inscriptions.md)
- [Distinguish early modern English letters and abbreviations](skills/genealogy-research-recipes/recipes/early-modern-english-letterforms.md)
- [Recover a published judgment in Find Case Law](skills/genealogy-research-recipes/recipes/england-wales-find-case-law-judgments.md)
- [Read criminal capacity in a historical English case involving a child](skills/genealogy-research-recipes/recipes/english-common-law-child-criminal-capacity.md)
- [Recover an English conveyance made by lease and release](skills/genealogy-research-recipes/recipes/english-lease-and-release-deed-recovery.md)
- [Read an English manorial court roll for tenancy, succession and local proceedings](skills/genealogy-research-recipes/recipes/english-manorial-court-roll-reading.md)
- [Trace a Guernsey household through Occupation and evacuation records](skills/genealogy-research-recipes/recipes/guernsey-occupation-and-evacuee-records.md)
- [Recover heir and estate evidence from English inquisitions post mortem](skills/genealogy-research-recipes/recipes/english-inquisitions-post-mortem-heir-recovery.md)
- [Interpret Welsh patronymics and fixed-surname transitions](skills/genealogy-research-recipes/recipes/welsh-patronymic-and-fixed-surname-transition.md)

#### Scotland

- [Recover a Scottish birth, marriage or death across parish and statutory registers](skills/genealogy-research-recipes/recipes/scottish-parish-statutory-record-recovery.md)
- [Trace a Church of Scotland minister in the Fasti](skills/genealogy-research-recipes/recipes/church-of-scotland-fasti-minister-recovery.md)
- [Trace a historical participant in Scottish golf or curling](skills/genealogy-research-recipes/recipes/scottish-golf-and-curling-participant-recovery.md)
- [Find and read Scottish High Court precognitions and trial papers](skills/genealogy-research-recipes/recipes/scottish-high-court-precognitions-trial-papers.md)
- [Trace a Scottish Highland tenant through estate records](skills/genealogy-research-recipes/recipes/scottish-highland-tenant-and-emigration-records.md)
- [Recover a Scottish railway worker’s employment record](skills/genealogy-research-recipes/recipes/scottish-railway-employment-record-recovery.md)
- [Trace a voyage in the Highland and Island Emigration Society records](skills/genealogy-research-recipes/recipes/highland-and-island-emigration-society-records.md)
- [Trace a Scottish emigrant to a home parish](skills/genealogy-research-recipes/recipes/scottish-emigrant-home-parish.md)

#### Ireland

- [Recover an Irish civil-registration certificate and its jurisdiction chain](skills/genealogy-research-recipes/recipes/irish-civil-registration-jurisdiction-recovery.md)
- [Recover an Irish Catholic parish entry at the NLI](skills/genealogy-research-recipes/recipes/irish-catholic-parish-image-recovery.md)
- [Search, retrieve and read the Irish 1901, 1911 and 1926 census returns](skills/genealogy-research-recipes/recipes/irish-1901-1911-census-returns.md)
- [Resolve an Irish emigrant's origin locality from a place statement](skills/genealogy-research-recipes/recipes/irish-emigrant-origin-locality.md)
- [Find an Irish household in Famine relief and workhouse records](skills/genealogy-research-recipes/recipes/irish-famine-relief-record-recovery.md)
- [Read Irish valuation, tithe and estate-rental lists as dated occupancy series](skills/genealogy-research-recipes/recipes/irish-land-valuation-occupancy-series.md)
- [Find a household locality in Irish Petty Sessions and dog licence registers](skills/genealogy-research-recipes/recipes/irish-petty-sessions-and-dog-licences.md)
- [Recover an Irish will, grant or deed after the 1922 losses](skills/genealogy-research-recipes/recipes/irish-probate-and-deed-recovery.md)
- [Trace a household in Ireland’s 1766 religious census](skills/genealogy-research-recipes/recipes/irish-1766-religious-census-recovery.md)
- [Research Irish military service at the Military Archives](skills/genealogy-research-recipes/recipes/irish-military-archives-service-evidence.md)
- [Recover an Irish Huguenot church register](skills/genealogy-research-recipes/recipes/irish-huguenot-register-recovery.md)
- [Find Dublin local authority records and local studies material](skills/genealogy-research-recipes/recipes/irish-local-authority-and-library-records.md)
- [Find Royal Irish Constabulary service records](skills/genealogy-research-recipes/recipes/royal-irish-constabulary-family-record-recovery.md)
- [Trace Ireland’s Chief Secretary’s Office Registered Papers](skills/genealogy-research-recipes/recipes/irish-chief-secretary-registered-papers.md)
- [Find a family or locality in the Irish Schools’ Folklore Collection](skills/genealogy-research-recipes/recipes/irish-schools-folklore-informant-recovery.md)
- [Trace a family across Irish and English surname forms](skills/genealogy-research-recipes/recipes/irish-surname-rendering-recovery.md)
- [Find and interpret an Ulster freeholder or poll-book entry](skills/genealogy-research-recipes/recipes/ulster-freeholder-poll-records.md)
- [Trace an Irish Coastguard career through station records](skills/genealogy-research-recipes/recipes/irish-coastguard-service-record-recovery.md)
- [Build an Irish Foreign Birth Registration document chain](skills/genealogy-research-recipes/recipes/irish-foreign-birth-registration-document-chain.md)
- [Trace an early Ulster holding from plantation grant to tenant evidence](skills/genealogy-research-recipes/recipes/ulster-plantation-holdings-and-tenants.md)
- [Find a soldier in the 1922 Irish Army Census and trace a barracks handover](skills/genealogy-research-recipes/recipes/irish-army-census-and-barracks-handover.md)
- [Prepare an Irish Defence Forces personnel file request](skills/genealogy-research-recipes/recipes/irish-defence-forces-personnel-file-recovery.md)
- [Find Irish revolutionary pension and medal files](skills/genealogy-research-recipes/recipes/irish-revolutionary-pension-and-medal-file-recovery.md)
- [Find Limerick records in the archives and library](skills/genealogy-research-recipes/recipes/limerick-local-authority-and-library-records.md)
- [Trace a casualty or survivor of the RMS Leinster](skills/genealogy-research-recipes/recipes/rms-leinster-casualty-and-survivor-recovery.md)
- [Find early Ulster settlers in the c. 1630 muster roll](skills/genealogy-research-recipes/recipes/ulster-muster-roll-c1630.md)

#### Shared British and Irish records

- [Find a family in Anglo-Scottish Border records](skills/genealogy-research-recipes/recipes/anglo-scottish-border-record-recovery.md)
- [Recover a British Army service record from the First World War](skills/genealogy-research-recipes/recipes/british-army-first-world-war-service-records.md)
- [Trace a British Army casualty through successive World War II lists](skills/genealogy-research-recipes/recipes/british-army-wwii-casualty-lists.md)
- [Trace a British merchant seafarer through crew agreements](skills/genealogy-research-recipes/recipes/british-merchant-crew-agreement-recovery.md)
- [Trace British RAF service through Air Force Lists and personnel records](skills/genealogy-research-recipes/recipes/british-raf-air-force-list-recovery.md)
- [Reconstruct a transported convict as a chain of record episodes](skills/genealogy-research-recipes/recipes/convict-transportation-record-chain.md)
- [Read and reconcile pounds, shillings and pence in British records](skills/genealogy-research-recipes/recipes/predecimal-british-record-amounts.md)
- [Trace a ship journey through British and Irish passenger lists](skills/genealogy-research-recipes/recipes/uk-ireland-passenger-list-recovery.md)
- [Trace a British Army officer through dated Army Lists](skills/genealogy-research-recipes/recipes/british-army-list-officer-recovery.md)
- [Reconstruct a British Army soldier’s Second World War service](skills/genealogy-research-recipes/recipes/british-army-wwii-service-reconstruction.md)
- [Research a family lead in a British unclaimed estate notice](skills/genealogy-research-recipes/recipes/british-unclaimed-estate-notice-research.md)
- [Trace a Royal Navy rating from service entries to ship logs](skills/genealogy-research-recipes/recipes/royal-navy-rating-service-and-ship-logs.md)
- [Recover and read a Second World War liberated prisoner questionnaire](skills/genealogy-research-recipes/recipes/wwii-liberated-prisoner-questionnaire-recovery.md)
- [Trace a British Post Office employee from appointment index to minute](skills/genealogy-research-recipes/recipes/british-post-office-appointment-recovery.md)
- [Find a First World War entry in the British Jewry Book of Honour](skills/genealogy-research-recipes/recipes/british-jewry-book-of-honour-recovery.md)
- [Follow a British wartime casualty identification lead](skills/genealogy-research-recipes/recipes/british-wartime-casualty-identification.md)
- [Read the British and Irish Returns of Owners of Land](skills/genealogy-research-recipes/recipes/british-and-irish-return-of-owners-of-land.md)

### Nordic countries

#### Denmark, Norway, Sweden and Iceland

- [Reconstruct a Swedish household through parish examination and moving registers](skills/genealogy-research-recipes/recipes/scandinavian-parish-record-recovery.md)
- [Recover a Scandinavian emigrant's home-parish entries under patronymic, farm and soldier names](skills/genealogy-research-recipes/recipes/scandinavian-patronymic-farm-name-record-recovery.md)
- [Find and compare Danish census households](skills/genealogy-research-recipes/recipes/danish-census-household-recovery.md)
- [Reconstruct a Danish household from church books and probate](skills/genealogy-research-recipes/recipes/danish-church-book-probate-recovery.md)
- [Trace a case through the Viborg Landsting judgment books](skills/genealogy-research-recipes/recipes/danish-viborg-landsting-record-recovery.md)
- [Recover historical Danish lower-court entries](skills/genealogy-research-recipes/recipes/danish-court-book-recovery.md)
- [Trace clergy service through the Ribe parish reports](skills/genealogy-research-recipes/recipes/danish-lutheran-clergy-office-recovery.md)
- [Find payments in Danish fief and county accounts](skills/genealogy-research-recipes/recipes/danish-fief-accounts-and-court-fines.md)
- [Recover Danish freehold title from a Crown district file](skills/genealogy-research-recipes/recipes/danish-crown-title-document-recovery.md)
- [Trace a Norwegian refugee through wartime Sweden](skills/genealogy-research-recipes/recipes/norwegian-refugees-in-wartime-sweden.md)
- [Recover an early Posttidningar issue across copies](skills/genealogy-research-recipes/recipes/posttidningar-issue-recovery.md)
- [Recover a merchant captain's voyage in the Sound Toll Registers](skills/genealogy-research-recipes/recipes/sound-toll-captain-voyage-recovery.md)
- [Link a historical Stockholm household to its lot and title records](skills/genealogy-research-recipes/recipes/stockholm-historical-property-ownership.md)
- [Recover historical Stockholm apartment plans and identify the unit](skills/genealogy-research-recipes/recipes/swedish-apartment-plans-and-unit-identifiers.md)
- [Search Stockholm’s machine-read historical manuscripts](skills/genealogy-research-recipes/recipes/stockholm-transkribus-historical-record-search.md)
- [Convert feast-day dates in Swedish church registers](skills/genealogy-research-recipes/recipes/swedish-feast-day-date-conversion.md)
- [Recover a Swedish high-court case from a notice or diary](skills/genealogy-research-recipes/recipes/swedish-high-court-case-recovery.md)
- [Trace a Swedish property's title through the court books](skills/genealogy-research-recipes/recipes/swedish-land-title-record-recovery.md)
- [Route a Swedish soldier, sailor, officer or conscript to the military series that survive for his type and period](skills/genealogy-research-recipes/recipes/swedish-military-record-routing.md)
- [Trace a Swedish noble pedigree to its source records](skills/genealogy-research-recipes/recipes/swedish-noble-pedigree-record-recovery.md)
- [Identify the protection recorded for a Swedish building](skills/genealogy-research-recipes/recipes/swedish-building-protection-records.md)
- [Find Swedish house plans in loan, assessment and fire insurance files](skills/genealogy-research-recipes/recipes/swedish-house-loan-insurance-and-valuation-records.md)
- [Trace a Swedish-realm pulpit notice from order to parish](skills/genealogy-research-recipes/recipes/swedish-realm-pulpit-notice-recovery.md)
- [Test an eighteenth-century crossing of the Åland Sea](skills/genealogy-research-recipes/recipes/aland-sea-post-route-evidence.md)
- [Find Baltic Sea passengers and passports in Över Östersjön](skills/genealogy-research-recipes/recipes/baltic-passenger-and-passport-recovery.md)
- [Trace Sámi people in early modern central Swedish records](skills/genealogy-research-recipes/recipes/central-sweden-sami-record-recovery.md)
- [Trace a Danish soldier wounded, captured or killed in the 1864 war](skills/genealogy-research-recipes/recipes/danish-1864-casualty-and-captivity-records.md)
- [Recover a historical Danish building case through the municipal archive](skills/genealogy-research-recipes/recipes/danish-building-case-file-recovery.md)
- [Convert feast-day dates in Danish and Norwegian church books](skills/genealogy-research-recipes/recipes/danish-norwegian-feast-day-date-conversion.md)
- [Recover a Greenland church-register entry](skills/genealogy-research-recipes/recipes/greenland-church-register-recovery.md)
- [Trace Norwegian citizenship after foreign naturalization](skills/genealogy-research-recipes/recipes/norwegian-citizenship-loss-after-naturalization.md)
- [Trace a Stockholm merchant through trade and estate records](skills/genealogy-research-recipes/recipes/stockholm-merchant-and-estate-record-recovery.md)
- [Identify a manor or owner in Svenska herrgårdar](skills/genealogy-research-recipes/recipes/svenska-herrgardar-estate-and-owner-search.md)
- [Read a Sveriges dödbok result by edition and source](skills/genealogy-research-recipes/recipes/sveriges-dodbok-death-index-recovery.md)
- [Trace a historical Swedish cousin-marriage dispensation](skills/genealogy-research-recipes/recipes/swedish-cousin-marriage-dispensation.md)
- [Test a Swedish clerical-family claim in a printed funeral sermon](skills/genealogy-research-recipes/recipes/swedish-funeral-print-clergy-family-recovery.md)
- [Recover a historical Swedish domestic passport](skills/genealogy-research-recipes/recipes/swedish-historical-domestic-passport-recovery.md)
- [Interpret weights and measures under the Swedish ordinance of 1739](skills/genealogy-research-recipes/recipes/swedish-realm-1739-weights-and-measures.md)
- [Interpret a modern Swedish surname change in family records](skills/genealogy-research-recipes/recipes/swedish-surname-change-evidence.md)

#### Finland: archives, parishes and population

- [Find Finnish archival material in Astia by creator and record type](skills/genealogy-research-recipes/recipes/finland-astia-creator-and-material-search.md)
- [Recover a Finnish archival unit in Astia](skills/genealogy-research-recipes/recipes/finnish-astia-archival-unit-recovery.md)
- [Recover a Finnish archival image through Astia and Digihakemisto](skills/genealogy-research-recipes/recipes/finnish-astia-archival-image-recovery.md)
- [Trace a household in Finland's historical city censuses](skills/genealogy-research-recipes/recipes/finnish-city-census-household-recovery.md)
- [Trace Finnish refugees in Sweden during the Great Northern War](skills/genealogy-research-recipes/recipes/finnish-great-northern-war-refugee-recovery.md)
- [Recover Finnish henkikirja entries from provincial accounts](skills/genealogy-research-recipes/recipes/finnish-henkikirja-record-recovery.md)
- [Find Finnish building histories and ethnographic manuscripts in Yksa](skills/genealogy-research-recipes/recipes/finnish-heritage-agency-archive-recovery.md)
- [Find a historical Finnish travel or sea passport](skills/genealogy-research-recipes/recipes/finnish-historical-passport-recovery.md)
- [Find Finnish historical parish population tables](skills/genealogy-research-recipes/recipes/finnish-historical-population-table-recovery.md)
- [Reconstruct residence across Finnish parish and municipal records](skills/genealogy-research-recipes/recipes/finnish-parish-residence-and-moves.md)
- [Trace a royal or imperial marriage permission in Finland](skills/genealogy-research-recipes/recipes/finnish-royal-marriage-permission-recovery.md)
- [Trace a Finnish merchant sailor through sailors’ house records](skills/genealogy-research-recipes/recipes/finnish-sailors-house-record-recovery.md)
- [Interpret historical Helsinki population counts and yearbooks](skills/genealogy-research-recipes/recipes/helsinki-historical-population-counts.md)
- [Trace a historical Helsinki household across parish, tax and address records](skills/genealogy-research-recipes/recipes/helsinki-household-record-recovery.md)
- [Resolve unfamiliar words in historical Finnish sources](skills/genealogy-research-recipes/recipes/historical-finnish-vocabulary-lookup.md)
- [Recover ceded Finnish parish records through Katiha](skills/genealogy-research-recipes/recipes/katiha-ceded-parish-record-recovery.md)
- [Trace a Finn in Russia or the Soviet Union through Kohtalona Neuvostoliitto](skills/genealogy-research-recipes/recipes/kohtalona-neuvostoliitto-record-recovery.md)
- [Follow Turku’s Dahlström cards to municipal records](skills/genealogy-research-recipes/recipes/turku-dahlstrom-card-index-recovery.md)
- [Interpret a Finnish public notice about declaring someone dead](skills/genealogy-research-recipes/recipes/finnish-death-declaration-notice-recovery.md)
- [Recover a Finnish Diet of the Estates proceeding](skills/genealogy-research-recipes/recipes/finnish-diet-of-estates-record-recovery.md)
- [Recover a Finnish Heritage Agency object’s find catalogue](skills/genealogy-research-recipes/recipes/finnish-museum-find-catalogue-recovery.md)
- [Trace a Swedish-era Finnish parish clergy appointment](skills/genealogy-research-recipes/recipes/finnish-parish-clergy-appointment-recovery.md)
- [Recover a historical Helsinki bicycle registration](skills/genealogy-research-recipes/recipes/helsinki-bicycle-register-recovery.md)

#### Finland: courts, prisons, honours and observances

- [Recover historical Finnish court entries](skills/genealogy-research-recipes/recipes/finnish-court-book-recovery.md)
- [Test what a Finnish commemorative plaque identifies](skills/genealogy-research-recipes/recipes/finnish-commemorative-plaque-evidence.md)
- [Trace a Finnish published notice to a court-of-appeal case](skills/genealogy-research-recipes/recipes/finnish-court-of-appeal-notice-recovery.md)
- [Trace a Finnish prisoner through Crown prison returns](skills/genealogy-research-recipes/recipes/finnish-crown-prison-record-recovery.md)
- [Trace Finnish debt imprisonment and bankruptcy](skills/genealogy-research-recipes/recipes/finnish-debt-imprisonment-records.md)
- [Trace a historical Finnish parish observance to its diocesan order](skills/genealogy-research-recipes/recipes/finnish-diocesan-circulars-and-observances.md)
- [Trace an imperial award in Finland from the notice to the decision file](skills/genealogy-research-recipes/recipes/finnish-imperial-award-records.md)
- [Identify an imperial observance in nineteenth-century Finland](skills/genealogy-research-recipes/recipes/finnish-imperial-observance-records.md)
- [Identify a Finnish imperial observance in diocesan and local records](skills/genealogy-research-recipes/recipes/finnish-imperial-observance-recovery.md)
- [Trace a Finnish parish observance from circular to local report](skills/genealogy-research-recipes/recipes/finnish-parish-circular-and-observance-recovery.md)
- [Trace custody through historical Finnish prison records](skills/genealogy-research-recipes/recipes/finnish-prison-custody-records.md)
- [Trace a missing person through Finnish provincial notices](skills/genealogy-research-recipes/recipes/finnish-provincial-notice-recovery.md)
- [Recover a Helsinki municipal decision or court proceeding](skills/genealogy-research-recipes/recipes/helsinki-magistrate-and-court-record-recovery.md)
- [Recover Turku divorce and remarriage records](skills/genealogy-research-recipes/recipes/turku-divorce-and-remarriage-records.md)

#### Finland: farms, property and trades

- [Trace a Finnish Crown farm’s conversion to hereditary ownership](skills/genealogy-research-recipes/recipes/finnish-crown-farm-purchase-recovery.md)
- [Find a business or practitioner in historical Finnish factory and craft listings](skills/genealogy-research-recipes/recipes/finnish-factory-and-craft-listings.md)
- [Recover Finnish farm subdivision minutes under the parent holding](skills/genealogy-research-recipes/recipes/finnish-farm-subdivision-record-recovery.md)
- [Reconstruct a historical Finnish farm’s tenure and transfers](skills/genealogy-research-recipes/recipes/finnish-farm-tenure-records.md)
- [Recover Finnish fire-insurance papers by property and policy number](skills/genealogy-research-recipes/recipes/finnish-fire-insurance-record-recovery.md)
- [Verify Finnish estate ownership behind Europeana Heraldica entries](skills/genealogy-research-recipes/recipes/finnish-heraldica-estate-ownership.md)
- [Reconstruct a historical Helsinki property and its occupants](skills/genealogy-research-recipes/recipes/helsinki-property-record-recovery.md)
- [Find Finnish Economic Society award applications and supporting papers](skills/genealogy-research-recipes/recipes/finnish-economic-society-award-records.md)
- [Trace Finnish book ownership through Henrik](skills/genealogy-research-recipes/recipes/finnish-henrik-book-ownership-recovery.md)
- [Convert amounts in Finnish historical records to a comparable period currency](skills/genealogy-research-recipes/recipes/finnish-historical-currency-conversion.md)
- [Recover Finnish luxury-tax entries from provincial accounts](skills/genealogy-research-recipes/recipes/finnish-provincial-luxury-tax-records.md)
- [Trace a Finnish State Railways worker through appointment notices and staff records](skills/genealogy-research-recipes/recipes/finnish-railway-appointment-recovery.md)
- [Find and read nineteenth-century Helsinki state income-tax assessments](skills/genealogy-research-recipes/recipes/helsinki-state-income-tax-records.md)
- [Recover a historical building drawing for a Turku plot](skills/genealogy-research-recipes/recipes/turku-building-drawing-recovery.md)

#### Finland: newspapers, letters and folklore

- [Find historical Finnish newspaper coverage across languages and issue gaps](skills/genealogy-research-recipes/recipes/finnish-historical-newspaper-issue-recovery.md)
- [Recover Finnish folk-poetry informants and transmission notes](skills/genealogy-research-recipes/recipes/finnish-folk-poetry-informant-recovery.md)
- [Attribute a historical Finnish newspaper byline](skills/genealogy-research-recipes/recipes/finnish-newspaper-byline-attribution.md)
- [Trace a Finnish newspaper correspondent across signatures](skills/genealogy-research-recipes/recipes/finnish-newspaper-correspondent-recovery.md)
- [Recover related issues and editions of a historical Finnish newspaper item](skills/genealogy-research-recipes/recipes/finnish-newspaper-reprints-and-serials.md)
- [Reconstruct Finnish historical newspaper serials and reprints](skills/genealogy-research-recipes/recipes/finnish-newspaper-serial-recovery.md)
- [Recover a dated version of a Finnish online news article](skills/genealogy-research-recipes/recipes/finnish-online-news-version-recovery.md)
- [Identify a pseudonymous writer in Finnish historical periodicals](skills/genealogy-research-recipes/recipes/finnish-pseudonymous-author-recovery.md)
- [Recover Finnish newspaper local letters in Translocalis](skills/genealogy-research-recipes/recipes/finnish-translocalis-local-letter-recovery.md)
- [Recover Finnish views from the Swedish illustrated press](skills/genealogy-research-recipes/recipes/swedish-illustrated-press-finland-views.md)
- [Find Finnish newspaper letters by signature, author and place](skills/genealogy-research-recipes/recipes/translocalis-newspaper-letter-recovery.md)
- [Find manuscript and newspaper fragments reused in Finnish bindings](skills/genealogy-research-recipes/recipes/finnish-binding-fragment-recovery.md)
- [Trace a Finnish place through the Atlas of Finnish Literature](skills/genealogy-research-recipes/recipes/finnish-literature-atlas-place-search.md)
- [Recover family and local events in Pehr Kalm’s Turku weather diary](skills/genealogy-research-recipes/recipes/pehr-kalm-turku-weather-diary-recovery.md)
- [Trace a news reference in a Swedish-era diary](skills/genealogy-research-recipes/recipes/swedish-era-diary-news-recovery.md)

### United States

#### People, vital and church records

- [Practical U.S. census workflows](skills/genealogy-research-recipes/recipes/us-census-practical-workflows.md)
- [Build a U.S. vital-registration coverage register before calling a birth or death record missing](skills/genealogy-research-recipes/recipes/us-vital-registration-coverage.md)
- [Recover U.S. immigration and naturalization records](skills/genealogy-research-recipes/recipes/usa-immigration-search-recovery.md)
- [Interpret historical U.S. voter-register coverage](skills/genealogy-research-recipes/recipes/american-voter-register-eligibility.md)
- [Read Treaty of New Echota signers and Cherokee protest records](skills/genealogy-research-recipes/recipes/cherokee-new-echota-signature-and-protest-records.md)
- [Find civilians at Fort Monroe and Old Point Comfort](skills/genealogy-research-recipes/recipes/fort-monroe-civilian-record-recovery.md)
- [Trace a Dakota household through post-1862 confinement and removal records](skills/genealogy-research-recipes/recipes/dakota-war-removal-and-confinement-records.md)
- [Trace a family through the 1926 Great Miami Hurricane](skills/genealogy-research-recipes/recipes/great-miami-hurricane-family-records.md)
- [Find an immigrant's hometown in U.S. congregation records](skills/genealogy-research-recipes/recipes/immigrant-congregation-origin-records.md)
- [Trace a Malaga Island household through relief and eviction records](skills/genealogy-research-recipes/recipes/malaga-island-household-and-eviction-records.md)
- [Search candidate jurisdictions for a missing marriage](skills/genealogy-research-recipes/recipes/missing-marriage-jurisdiction-search.md)
- [Recover a New Hampshire vital event across state, town and church records](skills/genealogy-research-recipes/recipes/new-hampshire-vital-record-access-and-substitutes.md)
- [Follow a New Jersey marriage index entry to the underlying record](skills/genealogy-research-recipes/recipes/new-jersey-marriage-index-recovery.md)
- [Read New York City Clerk marriage packets and historical vital certificates](skills/genealogy-research-recipes/recipes/new-york-city-vital-certificate-extraction.md)
- [Read a Pennsylvania German birth and baptism certificate](skills/genealogy-research-recipes/recipes/pennsylvania-german-fraktur-baptism-certificates.md)
- [Recover Pennsylvania marriage licenses, returns and state copies](skills/genealogy-research-recipes/recipes/pennsylvania-marriage-licenses-and-returns.md)
- [Find the custodian of a U.S. church record before calling it missing](skills/genealogy-research-recipes/recipes/us-church-record-custody.md)
- [Trace a U.S. line-of-duty death from first-responder memorials](skills/genealogy-research-recipes/recipes/us-first-responder-memorial-records.md)
- [Trace an African American ancestor across the 1870 boundary](skills/genealogy-research-recipes/recipes/us-freedpeople-record-recovery.md)
- [Recover and interpret a historical U.S. passport application](skills/genealogy-research-recipes/recipes/us-historical-passport-application-recovery.md)
- [Find and interpret obituaries in U.S. newspapers](skills/genealogy-research-recipes/recipes/us-obituary-search-and-interpretation.md)
- [Find local history at Wayne County Public Library in Ohio](skills/genealogy-research-recipes/recipes/wayne-county-ohio-library-record-routing.md)
- [Check HeritageQuest Online access through a Texas library](skills/genealogy-research-recipes/recipes/heritagequest-online-texshare-access.md)
- [Recover and read a New York almshouse admission](skills/genealogy-research-recipes/recipes/new-york-almshouse-admission-recovery.md)
- [Trace enslaved people and families from Mount Vernon](skills/genealogy-research-recipes/recipes/mount-vernon-enslaved-household-reconstruction.md)
- [Evaluate Cherokee clan and kinship claims](skills/genealogy-research-recipes/recipes/cherokee-clan-claim-interpretation.md)
- [Use the Texas marriage index and choose a verification or license](skills/genealogy-research-recipes/recipes/texas-state-marriage-index-and-verification.md)
- [Trace Arnold’s Rhode Island vital entries to town records](skills/genealogy-research-recipes/recipes/rhode-island-vital-record-recovery.md)
- [Read the dates in an Ohio county marriage entry](skills/genealogy-research-recipes/recipes/ohio-county-marriage-entry-reading.md)
- [Find Pennsylvania bituminous coal mine records](skills/genealogy-research-recipes/recipes/pennsylvania-bituminous-coal-mine-records.md)
- [Recover a U.S. Social Security application for a birthplace or parent clue](skills/genealogy-research-recipes/recipes/us-social-security-application-recovery.md)
- [Find Industrial Removal Office town surveys](skills/genealogy-research-recipes/recipes/industrial-removal-office-record-recovery.md)
- [Ford’s Theatre Cast and Crew on April 14, 1865](skills/genealogy-research-recipes/recipes/fords-theatre-cast-and-crew-recovery.md)
- [Trace Lumbee historical names and recognition records](skills/genealogy-research-recipes/recipes/lumbee-historical-name-and-recognition-records.md)
- [Find U.S. consular death reports](skills/genealogy-research-recipes/recipes/us-consular-death-report-recovery.md)
- [Recover early New Paltz Reformed Church register entries](skills/genealogy-research-recipes/recipes/new-paltz-reformed-church-register-recovery.md)
- [Recover a person's connection to a U.S. civil aviation accident](skills/genealogy-research-recipes/recipes/us-civil-aviation-accident-person-recovery.md)
- [Identify the historical classification of a U.S. death-certificate code](skills/genealogy-research-recipes/recipes/historical-us-death-certificate-codes.md)
- [Locate and read Latter-day Saint genealogical survey returns](skills/genealogy-research-recipes/recipes/latter-day-saint-genealogical-survey-returns.md)
- [Trace a Nauvoo proxy baptism through compilation and register](skills/genealogy-research-recipes/recipes/nauvoo-proxy-baptism-records.md)
- [Find a claimed Native American ancestor on the right tribal roll, and read what the roll proves](skills/genealogy-research-recipes/recipes/us-tribal-enrollment-record-recovery.md)
- [Find onsite genealogy material at Allen County Public Library](skills/genealogy-research-recipes/recipes/allen-county-genealogy-center-onsite-access.md)
- [Recover an Arizona Pioneers’ Home resident ledger entry](skills/genealogy-research-recipes/recipes/arizona-pioneers-home-resident-records.md)
- [Trace a Cherokee family through emigration and Old Settler records](skills/genealogy-research-recipes/recipes/cherokee-emigration-and-old-settler-records.md)
- [Find the right Connecticut vital-event index and record](skills/genealogy-research-recipes/recipes/connecticut-genealogy-index-recovery.md)
- [Identify the Book of Covenants in an early Latter-day Saint account](skills/genealogy-research-recipes/recipes/early-latter-day-saint-book-of-covenants.md)
- [Recover events in early Latter-day Saint membership records](skills/genealogy-research-recipes/recipes/early-latter-day-saint-membership-recovery.md)
- [Choose an archive search or a vital-record copy in Georgia](skills/genealogy-research-recipes/recipes/georgia-vital-record-access-and-copies.md)
- [Recover a marriage recorded in Indian Territory before Oklahoma statehood](skills/genealogy-research-recipes/recipes/indian-territory-marriage-record-recovery.md)
- [Route a closed Indiana adoption record search](skills/genealogy-research-recipes/recipes/indiana-adoption-record-recovery.md)
- [Trace a Latter-day Saint pioneer’s sea voyage and overland company](skills/genealogy-research-recipes/recipes/latter-day-saint-pioneer-journey-recovery.md)
- [Route a Louisiana adoptee to the sealed original birth certificate](skills/genealogy-research-recipes/recipes/louisiana-adoptee-original-birth-certificate.md)
- [Recover a North Carolina marriage bond and check for the ceremony](skills/genealogy-research-recipes/recipes/north-carolina-marriage-bond-recovery.md)
- [Recover Orleans Parish justice-of-the-peace marriage papers](skills/genealogy-research-recipes/recipes/orleans-parish-marriage-bond-recovery.md)
- [Read Pennsylvania factory inspection reports for an ancestor’s workplace](skills/genealogy-research-recipes/recipes/pennsylvania-factory-inspection-report-recovery.md)
- [Recover synagogue and rabbinic records in the American South](skills/genealogy-research-recipes/recipes/southern-us-jewish-congregation-record-recovery.md)
- [Compare a Texas county marriage license, return and book entry](skills/genealogy-research-recipes/recipes/texas-county-marriage-licenses-and-returns.md)
- [Recover a historical business or travel stop in the Green Book](skills/genealogy-research-recipes/recipes/us-green-book-travel-guide-recovery.md)
- [Distinguish Galveston Plan arrivals from Jewish immigrant resettlement](skills/genealogy-research-recipes/recipes/us-jewish-immigrant-arrival-and-resettlement.md)
- [Reconstruct employment from U.S. Social Security earnings records](skills/genealogy-research-recipes/recipes/us-social-security-earnings-recovery.md)
- [Recover a western U.S. marriage through the Western States Marriage Index](skills/genealogy-research-recipes/recipes/western-states-marriage-index-recovery.md)

#### Colonial and Revolutionary era

- [Test an Ark or Dove passenger claim in early Maryland records](skills/genealogy-research-recipes/recipes/ark-and-dove-passenger-reconstruction.md)
- [Verify a claim of Boston Tea Party participation](skills/genealogy-research-recipes/recipes/boston-tea-party-participant-evidence.md)
- [Trace a Highland emigrant to the colonial Cape Fear](skills/genealogy-research-recipes/recipes/cape-fear-highland-emigrant-records.md)
- [Recover a colonial New England funeral from accounts and objects](skills/genealogy-research-recipes/recipes/colonial-new-england-funeral-evidence.md)
- [Recover a Palatine arrival in colonial South Carolina](skills/genealogy-research-recipes/recipes/colonial-south-carolina-palatine-arrivals.md)
- [Trace a colonial tavern keeper to licenses and rates](skills/genealogy-research-recipes/recipes/colonial-tavern-license-recovery.md)
- [Trace a colonial Virginia patent or Northern Neck grant](skills/genealogy-research-recipes/recipes/colonial-virginia-patent-and-northern-neck-recovery.md)
- [Interpret and correct a DAR Ancestor Database record](skills/genealogy-research-recipes/recipes/dar-ancestor-record-interpretation-and-correction.md)
- [Trace descent from a Declaration of Independence signer](skills/genealogy-research-recipes/recipes/declaration-signer-descendant-records.md)
- [Recover Lord Dunmore’s War payroll and public service claims](skills/genealogy-research-recipes/recipes/dunmores-war-payroll-and-claims.md)
- [Trace an early Germantown household through land and signed records](skills/genealogy-research-recipes/recipes/early-germantown-record-recovery.md)
- [Read early New England town books across parent towns and decode Torrey entries](skills/genealogy-research-recipes/recipes/early-new-england-town-records.md)
- [Trace a serviceman to a company in King Philip’s War](skills/genealogy-research-recipes/recipes/king-philips-war-company-service-recovery.md)
- [Recover Maryland Revolutionary War service, oaths and public claims](skills/genealogy-research-recipes/recipes/maryland-revolutionary-war-record-recovery.md)
- [Reconstruct a Massachusetts witchcraft case from its records](skills/genealogy-research-recipes/recipes/massachusetts-witchcraft-trial-evidence.md)
- [Trace a colonial Connecticut witchcraft case through court and town records](skills/genealogy-research-recipes/recipes/connecticut-colonial-witchcraft-case.md)
- [Route an early New England pedigree to Mayflower Families or Great Migration sketches](skills/genealogy-research-recipes/recipes/mayflower-and-great-migration-genealogies.md)
- [Trace a Mecklenburg Declaration signer claim to its source](skills/genealogy-research-recipes/recipes/mecklenburg-declaration-source-recovery.md)
- [Test a Roanoke colonist lead against the 1587 roster and John White’s return](skills/genealogy-research-recipes/recipes/roanoke-1587-colonist-evidence.md)
- [Reconstruct early Virginia households from the 1624–1625 muster](skills/genealogy-research-recipes/recipes/virginia-1624-1625-muster-household-reconstruction.md)
- [Trace a Virginia ordinary’s operator and site](skills/genealogy-research-recipes/recipes/virginia-ordinary-license-and-site-recovery.md)
- [Trace Virginia landholders in parish processioning records](skills/genealogy-research-recipes/recipes/virginia-parish-processioning-records.md)
- [Recover a Revolutionary Virginia public service claim across all its series](skills/genealogy-research-recipes/recipes/virginia-revolutionary-public-service-claims.md)
- [Trace Black Revolutionary War service across Patriot and British records](skills/genealogy-research-recipes/recipes/black-revolutionary-war-service-evidence.md)
- [Recover New Netherland Settler Records](skills/genealogy-research-recipes/recipes/new-netherland-settler-record-recovery.md)
- [New Jersey Revolutionary War Service Cards and Slips](skills/genealogy-research-recipes/recipes/new-jersey-revolutionary-service-card-recovery.md)
- [Christmas Observance in Colonial New England](skills/genealogy-research-recipes/recipes/colonial-new-england-christmas-observance-evidence.md)
- [Trace household losses and captivity in the 1704 Deerfield raid](skills/genealogy-research-recipes/recipes/deerfield-1704-household-loss-and-captivity.md)
- [Trace Philadelphia redemptioners and indentured servants](skills/genealogy-research-recipes/recipes/philadelphia-redemptioner-and-indenture-records.md)
- [Trace Delaware settlers in Upland Court and the Delaware Papers](skills/genealogy-research-recipes/recipes/upland-court-delaware-settler-records.md)
- [Recover colonial North Carolina land-grant and headright evidence](skills/genealogy-research-recipes/recipes/colonial-north-carolina-land-grant-recovery.md)
- [Check Huguenot Society of South Carolina lineage criteria](skills/genealogy-research-recipes/recipes/south-carolina-huguenot-lineage-eligibility.md)
- [Trace a Wyoming Valley settler or claimant through the Susquehanna Company](skills/genealogy-research-recipes/recipes/wyoming-valley-susquehanna-company-claims.md)
- [Test ancestor service for the Colonial Dames of America or the Society of the Cincinnati](skills/genealogy-research-recipes/recipes/colonial-and-revolutionary-lineage-service-eligibility.md)
- [Trace a colonial Maryland manor lease through rent rolls and surveys](skills/genealogy-research-recipes/recipes/colonial-maryland-manor-lease-recovery.md)
- [Recover a colonial Monocacy settler in the 1733 and 1734 lists](skills/genealogy-research-recipes/recipes/colonial-monocacy-tax-list-recovery.md)
- [Use Stoever’s baptism and marriage register in the colonial Shenandoah Valley](skills/genealogy-research-recipes/recipes/colonial-shenandoah-stoever-register-recovery.md)
- [Verify an ancestor’s part in the Kings Mountain expedition](skills/genealogy-research-recipes/recipes/kings-mountain-expedition-participation.md)
- [Trace a Manakin Town Huguenot household in refugee and baptism records](skills/genealogy-research-recipes/recipes/manakin-town-huguenot-record-recovery.md)
- [Recover a New Plymouth Colony court order](skills/genealogy-research-recipes/recipes/new-plymouth-colony-court-orders.md)
- [Reconstruct a New Sweden household from the 1693 census](skills/genealogy-research-recipes/recipes/new-sweden-1693-census-households.md)
- [Find a person in the published Pennsylvania Archives](skills/genealogy-research-recipes/recipes/published-pennsylvania-archives-recovery.md)
- [Recover early Stafford County, Virginia, records after a courthouse loss](skills/genealogy-research-recipes/recipes/stafford-county-early-record-recovery.md)
- [Recover State of Franklin and early east Tennessee records](skills/genealogy-research-recipes/recipes/state-of-franklin-record-recovery.md)
- [Identify a figure in a John Trumbull Revolutionary War painting](skills/genealogy-research-recipes/recipes/trumbull-history-painting-figure-evidence.md)
- [Recover Continental Congress records for a named delegate](skills/genealogy-research-recipes/recipes/us-continental-congress-delegate-records.md)
- [Recover and read a Virginia event in the Douglas Register](skills/genealogy-research-recipes/recipes/virginia-douglas-register-recovery.md)
- [Test a passenger claim in Penn’s Colony and the Welcome compilations](skills/genealogy-research-recipes/recipes/penns-colony-welcome-passenger-claims.md)

#### Military and maritime service

- [Route pre-1900 U.S. military service by service type before searching or ruling it out](skills/genealogy-research-recipes/recipes/us-military-service-type-record-routing.md)
- [Recover and inventory a U.S. military pension file](skills/genealogy-research-recipes/recipes/us-military-pension-file-recovery.md)
- [Find a Civil War patient in the published Medical and Surgical History](skills/genealogy-research-recipes/recipes/civil-war-published-medical-case-recovery.md)
- [Recover Confederate hospital records behind a Civil War service entry](skills/genealogy-research-recipes/recipes/confederate-hospital-record-recovery.md)
- [Recover U.S. service records for the Mexican border and Punitive Expedition](skills/genealogy-research-recipes/recipes/mexican-border-and-punitive-expedition-records.md)
- [Trace a Union Civil War soldier through medical records](skills/genealogy-research-recipes/recipes/union-civil-war-medical-record-recovery.md)
- [Rebuild a 20th-century U.S. Army or Air Force service record after file loss or restriction](skills/genealogy-research-recipes/recipes/us-20th-century-military-service-reconstruction.md)
- [Recover a U.S. Army Civil War court-martial case file](skills/genealogy-research-recipes/recipes/us-army-civil-war-court-martial-files.md)
- [Trace a civilian or soldier in U.S. Army quartermaster records](skills/genealogy-research-recipes/recipes/us-army-quartermaster-record-recovery.md)
- [Trace a Civil War prisoner through capture, custody and release](skills/genealogy-research-recipes/recipes/us-civil-war-prisoner-record-recovery.md)
- [Read Civil War registration, service cards and unit events as separate episodes](skills/genealogy-research-recipes/recipes/us-civil-war-service-record-episodes.md)
- [Find historical U.S. Navy treatment in ship, station and hospital records](skills/genealogy-research-recipes/recipes/us-historical-navy-medical-record-recovery.md)
- [Trace a U.S. Marine through muster rolls and First World War unit records](skills/genealogy-research-recipes/recipes/us-marine-corps-muster-and-wwi-unit-records.md)
- [Trace a U.S. merchant seaman through protection papers and voyage records](skills/genealogy-research-recipes/recipes/us-merchant-seamen-record-recovery.md)
- [Recover the application behind a U.S. military grave marker](skills/genealogy-research-recipes/recipes/us-military-headstone-application-recovery.md)
- [Trace a U.S. military payment through Treasury accounting records](skills/genealogy-research-recipes/recipes/us-treasury-accounting-military-claims.md)
- [Decode a World War I VA Master Index card and trace its benefit files](skills/genealogy-research-recipes/recipes/us-wwi-va-master-index-benefits.md)
- [Trace a War of 1812 American prisoner through British custody](skills/genealogy-research-recipes/recipes/war-of-1812-american-prisoner-recovery.md)
- [Trace a U.S. Navy sailor’s assignment and death in World War I](skills/genealogy-research-recipes/recipes/world-war-one-us-navy-record-recovery.md)
- [Verify U.S. Navy participation in a World War II battle](skills/genealogy-research-recipes/recipes/world-war-two-us-navy-battle-records.md)
- [Read early Texas Ranger company service by episode](skills/genealogy-research-recipes/recipes/texas-ranger-company-service-episodes.md)
- [Trace a Korean War missing-person case to its accounting status](skills/genealogy-research-recipes/recipes/us-korean-war-missing-personnel-recovery.md)
- [Use a War Babe request to test a U.S. serviceman parentage lead](skills/genealogy-research-recipes/recipes/us-war-babes-military-record-request.md)
- [Find U.S. Office of Strategic Services personnel files](skills/genealogy-research-recipes/recipes/us-oss-personnel-file-recovery.md)
- [Read a U.S. World War II draft registration card](skills/genealogy-research-recipes/recipes/us-world-war-ii-draft-card-reading.md)
- [U.S. World War II Missing Personnel Records](skills/genealogy-research-recipes/recipes/us-world-war-ii-missing-personnel-recovery.md)

#### Land, courts, law and government

- [Inventory a U.S. county's records through the state archives' county guide](skills/genealogy-research-recipes/recipes/state-archives-county-records-guides.md)
- [Route a U.S. National Archives finding aid to the records it describes](skills/genealogy-research-recipes/recipes/us-national-archives-finding-aids-and-microfilm.md)
- [Trace Japanese American wartime incarceration and related internment records](skills/genealogy-research-recipes/recipes/japanese-american-wartime-incarceration-record-recovery.md)
- [Recover a U.S. court case file from its pointer records](skills/genealogy-research-recipes/recipes/court-case-file-recovery.md)
- [Identify the issuer of a colonial or state military bounty grant](skills/genealogy-research-recipes/recipes/colonial-and-state-military-bounty-land.md)
- [Trace a U.S. arrest or imprisonment to its trying court, prison and clemency records, with England/Wales and Swedish routes](skills/genealogy-research-recipes/recipes/criminal-court-prison-record-recovery.md)
- [Recover Florida Spanish land grant claim evidence](skills/genealogy-research-recipes/recipes/florida-spanish-land-grant-claims.md)
- [Read Georgia and Texas original land grants: lottery draws, headright classes and the land office file](skills/genealogy-research-recipes/recipes/georgia-texas-state-land-grant-recovery.md)
- [Route a record across the Mexican Cession and Gadsden boundaries](skills/genealogy-research-recipes/recipes/mexican-cession-jurisdiction-routing.md)
- [Recover and read a Southern Claims Commission case file](skills/genealogy-research-recipes/recipes/southern-claims-commission-case-files.md)
- [Recover a state legislative private act and its petition](skills/genealogy-research-recipes/recipes/state-legislative-private-act-petitions.md)
- [Trace a U.S. federal civilian employee from a register to a personnel file](skills/genealogy-research-recipes/recipes/us-federal-civilian-personnel-record-recovery.md)
- [Recover a U.S. federal court case file](skills/genealogy-research-recipes/recipes/us-federal-court-case-file-recovery.md)
- [Recover a U.S. federal land-entry case file behind (or without) a GLO patent](skills/genealogy-research-recipes/recipes/us-federal-land-entry-file-recovery.md)
- [Find and interpret a U.S. guardianship record](skills/genealogy-research-recipes/recipes/us-guardianship-records.md)
- [Read U.S. records under the law and legal language of their own place and date](skills/genealogy-research-recipes/recipes/us-period-law-record-reading.md)
- [Trace a U.S. mail contractor to a historical route](skills/genealogy-research-recipes/recipes/us-postal-mail-contract-recovery.md)
- [Trace a U.S. postmaster appointment and post office location](skills/genealogy-research-recipes/recipes/us-postmaster-appointments-and-office-sites.md)
- [Recover a U.S. invention patent or published application](skills/genealogy-research-recipes/recipes/us-invention-patent-recovery.md)
- [Trace a family in the 1918 Cloquet and Moose Lake fire](skills/genealogy-research-recipes/recipes/minnesota-1918-fire-record-recovery.md)
- [Trace county record series through WPA inventories](skills/genealogy-research-recipes/recipes/wpa-county-records-inventories.md)
- [Trace a California Gold Rush resident through mining and county records](skills/genealogy-research-recipes/recipes/california-gold-rush-record-recovery.md)
- [Recover early Cass County records under Bartow County](skills/genealogy-research-recipes/recipes/cass-bartow-county-record-recovery.md)
- [Trace a Choctaw or Chickasaw allotment or town-lot conveyance](skills/genealogy-research-recipes/recipes/choctaw-chickasaw-allotment-and-townsite-records.md)
- [Trace a South Carolina state grant from its warrant and plat](skills/genealogy-research-recipes/recipes/south-carolina-state-grant-plat-recovery.md)
- [Find a Civil War presidential pardon application or amnesty oath](skills/genealogy-research-recipes/recipes/us-civil-war-presidential-amnesty-record-recovery.md)
- [Recover historical U.S. weather observations for a family event](skills/genealogy-research-recipes/recipes/us-historical-weather-record-recovery.md)
- [Recover a Midwestern canal worker, land claim or travel segment](skills/genealogy-research-recipes/recipes/us-midwestern-canal-record-recovery.md)
- [Recover a passenger or worker in New York Erie Canal records](skills/genealogy-research-recipes/recipes/us-new-york-erie-canal-record-recovery.md)
- [Recover and read a 1918 Minnesota alien registration](skills/genealogy-research-recipes/recipes/minnesota-1918-alien-registration.md)

### Canada, Latin America, the Caribbean, Asia, Africa and Oceania

#### Canada

- [Route a Canadian vital, estate, military or Indigenous-series record to its province, custodian and access category](skills/genealogy-research-recipes/recipes/canadian-provincial-record-routing.md)
- [Recover Canadian fur-trade records](skills/genealogy-research-recipes/recipes/canadian-fur-trade-record-recovery.md)
- [Trace an Acadian family across the Expulsion](skills/genealogy-research-recipes/recipes/acadian-records-across-the-expulsion.md)
- [Trace a Revolutionary War Loyalist across jurisdictions](skills/genealogy-research-recipes/recipes/american-revolutionary-loyalist-record-recovery.md)
- [Route an arrival in Canada by date and direction](skills/genealogy-research-recipes/recipes/canadian-arrival-record-routing.md)
- [Recover historical Canadian naturalization records](skills/genealogy-research-recipes/recipes/canadian-historical-naturalization-records.md)
- [Interpret a historical Canadian census entry as a de jure listing](skills/genealogy-research-recipes/recipes/canadian-census-interpretation.md)
- [Find a household in Canadian federal voters lists](skills/genealogy-research-recipes/recipes/canadian-federal-voters-list-recovery.md)
- [Find a cross-border enlistment in the Canadian Great War Project](skills/genealogy-research-recipes/recipes/canadian-great-war-project-cross-border-enlistment.md)
- [Recover a Canadian Second World War casualty’s service file](skills/genealogy-research-recipes/recipes/canadian-second-world-war-casualty-recovery.md)
- [Find a Canadian War of 1812 militia muster or pay entry](skills/genealogy-research-recipes/recipes/canadian-war-of-1812-militia-roll-recovery.md)
- [Recover French-Canadian ancestors from combined registers, post and Montréal entries and notarial acts](skills/genealogy-research-recipes/recipes/french-canadian-register-recovery.md)
- [Trace a participant in the 1745 or 1758 siege of Louisbourg](skills/genealogy-research-recipes/recipes/louisbourg-expedition-participant-recovery.md)
- [Trace Peter Robinson settlers from embarkation to land records](skills/genealogy-research-recipes/recipes/peter-robinson-settlement-voyage-records.md)
- [Trace a Saskatchewan homestead from file to patent and title](skills/genealogy-research-recipes/recipes/saskatchewan-homestead-file-recovery.md)
- [Recover family and property evidence from the Halifax Explosion](skills/genealogy-research-recipes/recipes/halifax-explosion-family-record-recovery.md)
- [Find Canadian United Church and predecessor congregation records](skills/genealogy-research-recipes/recipes/united-church-canada-congregation-records.md)
- [Trace a household in the November 1708 census of Acadia](skills/genealogy-research-recipes/recipes/acadia-1708-indigenous-and-french-census.md)
- [Test household and oath claims in the 1696 Beaubassin raid](skills/genealogy-research-recipes/recipes/beaubassin-1696-raid-record-recovery.md)
- [Trace a British child evacuated to wartime Canada](skills/genealogy-research-recipes/recipes/british-child-evacuees-wartime-canada.md)
- [Trace a Carignan–Salières military arrival in Québec or Acadia](skills/genealogy-research-recipes/recipes/carignan-salieres-military-arrival-recovery.md)
- [Read building descriptions and excavation evidence for Acadian Port Royal](skills/genealogy-research-recipes/recipes/port-royal-acadian-house-evidence.md)
- [Check who can request a Québec adoption history](skills/genealogy-research-recipes/recipes/quebec-adoption-history-access.md)
- [Read Benjamin Drew’s Chatham account for freedom-seeker research](skills/genealogy-research-recipes/recipes/chatham-freedom-seeker-narrative-recovery.md)
- [Recover a Canadian postmaster’s appointment and test years of service](skills/genealogy-research-recipes/recipes/canadian-post-office-appointment-recovery.md)
- [Recover a Lunenburg church entry across St. John’s Anglican and Zion Lutheran registers](skills/genealogy-research-recipes/recipes/lunenburg-anglican-lutheran-register-recovery.md)

#### Latin America and the Caribbean

- [Recover a Brazilian ancestor in parish books, registry-office records and their substitutes](skills/genealogy-research-recipes/recipes/brazilian-parish-civil-registry-recovery.md)
- [Recover a Buenos Aires passenger arrival](skills/genealogy-research-recipes/recipes/buenos-aires-passenger-arrival-recovery.md)
- [Find historical Haitian civil records and Saint-Domingue property claims](skills/genealogy-research-recipes/recipes/haitian-historical-record-recovery.md)
- [Recover Jamaican civil, Anglican and Dissenter records](skills/genealogy-research-recipes/recipes/jamaican-parish-civil-record-recovery.md)
- [Trace travel and foreigner registration through São Paulo records](skills/genealogy-research-recipes/recipes/sao-paulo-immigration-and-foreigner-registration.md)
- [Trace a nineteenth-century Bolivian community in land and population records](skills/genealogy-research-recipes/recipes/bolivian-republican-land-and-population-records.md)
- [Trace an enslaved or freed person in imperial Brazil](skills/genealogy-research-recipes/recipes/brazilian-enslavement-and-manumission-records.md)
- [Trace a Danube Swabian family to Entre Rios in Paraná](skills/genealogy-research-recipes/recipes/entre-rios-danube-swabian-resettlement.md)
- [Recover and interpret a Rio de Janeiro consular immigration card](skills/genealogy-research-recipes/recipes/rio-de-janeiro-consular-immigration-card-recovery.md)

#### Australia and New Zealand

- [Route an Australian or New Zealand record to the holder and window of its date](skills/genealogy-research-recipes/recipes/australia-nz-record-routing.md)
- [Trace Australian First World War service from embarkation](skills/genealogy-research-recipes/recipes/australian-first-world-war-embarkation-recovery.md)
- [Trace an Australian GLAM Name Index hit to its source](skills/genealogy-research-recipes/recipes/australian-glam-name-index.md)
- [Recover an Australian Second World War internment file](skills/genealogy-research-recipes/recipes/australian-wartime-internment-record-recovery.md)
- [Trace a Queensland publican through victuallers' licences](skills/genealogy-research-recipes/recipes/queensland-victuallers-licence-recovery.md)
- [Trace the records of a British child migrant sent to Australia](skills/genealogy-research-recipes/recipes/british-child-migrant-records-in-australia.md)
- [Find an exhibitor or judge in a Sydney Royal Easter Show catalogue](skills/genealogy-research-recipes/recipes/australian-royal-show-catalogue-recovery.md)
- [Reconcile the two compiled copies of the 1828 New South Wales census](skills/genealogy-research-recipes/recipes/new-south-wales-1828-census-copy-recovery.md)
- [Trace an Australian First World War enlistment application](skills/genealogy-research-recipes/recipes/australian-first-world-war-enlistment-application-recovery.md)
- [Trace an Australian variety performer through stage billings](skills/genealogy-research-recipes/recipes/australian-variety-performer-recovery.md)
- [Trace a New Zealand Crown grant from a Gazette notice](skills/genealogy-research-recipes/recipes/new-zealand-crown-grant-recovery.md)

#### Asia, Africa and the Pacific Islands

- [Trace a British India marriage from a notice to a return](skills/genealogy-research-recipes/recipes/british-india-marriage-notice-and-return-recovery.md)
- [Recover a Chinese emigrant's lineage from character-written names, village and jiapu](skills/genealogy-research-recipes/recipes/chinese-lineage-jiapu-records.md)
- [Trace an Indian household across the Great Famine of 1876–1878](skills/genealogy-research-recipes/recipes/india-great-famine-household-record-recovery.md)
- [Recover the kanji name and honseki before requesting a Japanese koseki](skills/genealogy-research-recipes/recipes/japanese-koseki-honseki-recovery.md)
- [Find a Korean jokbo and verify the family links it records](skills/genealogy-research-recipes/recipes/korean-jokbo-clan-and-descent-evidence.md)
- [Trace a Philippine family across the 1849 surname decree](skills/genealogy-research-recipes/recipes/philippine-surnames-and-registers.md)
- [Trace a Samoan family through matai titles, villages and gafa](skills/genealogy-research-recipes/recipes/samoan-matai-and-gafa-research.md)
- [Recover a South African death notice inside an estate file](skills/genealogy-research-recipes/recipes/south-african-death-notices-and-estate-files.md)
- [Find and read a Vietnamese family genealogy by lineage branch](skills/genealogy-research-recipes/recipes/vietnamese-gia-pha-recovery.md)
- [Recover historical Moroccan Jewish family records](skills/genealogy-research-recipes/recipes/moroccan-jewish-record-recovery.md)
- [Recover a Turkish civil lineage statement in e-Devlet](skills/genealogy-research-recipes/recipes/turkish-edevlet-lineage-recovery.md)
- [Trace a Cape 1820 settler through party records](skills/genealogy-research-recipes/recipes/cape-1820-settler-party-recovery.md)
- [Verify Cape Compiled Pedigrees](skills/genealogy-research-recipes/recipes/cape-compiled-pedigree-verification.md)
- [Find and Read Indian Community Registers](skills/genealogy-research-recipes/recipes/indian-community-register-recovery.md)
- [Find Japanese Diaspora Newspapers and Community Records](skills/genealogy-research-recipes/recipes/japanese-diaspora-newspaper-and-community-records.md)
- [Read Malay patronymics and Chinese Malaysian name order](skills/genealogy-research-recipes/recipes/malaysian-name-and-title-reading.md)
- [Trace Japanese-era household name changes in Taiwan](skills/genealogy-research-recipes/recipes/taiwan-colonial-name-change-recovery.md)
- [Recover a South African baptism through eGGSA](skills/genealogy-research-recipes/recipes/eggsa-baptism-register-recovery.md)

### Records by type

#### Church records and civil registers

- [Recover a Catholic sacramental entry through parish, diocesan and successor holdings](skills/genealogy-research-recipes/recipes/catholic-parish-diocesan-record-recovery.md)
- [Follow Catholic baptism–marriage cross-notations between parishes](skills/genealogy-research-recipes/recipes/catholic-sacramental-cross-notations.md)
- [Trace a Catholic vocation through diocesan and religious-order records](skills/genealogy-research-recipes/recipes/catholic-vocation-and-clergy-records.md)
- [Recover a Mexican or Hispanic Catholic ancestor across parish and civil registers](skills/genealogy-research-recipes/recipes/hispanic-catholic-register-recovery.md)
- [Recover a Quaker ancestor from monthly-meeting minutes and removal certificates](skills/genealogy-research-recipes/recipes/quaker-meeting-record-recovery.md)
- [Read Spanish-language civil acts and find their supporting files](skills/genealogy-research-recipes/recipes/spanish-language-civil-act-reading.md)
- [Recover a birth, marriage or death from Lakonia village church books](skills/genealogy-research-recipes/recipes/lakonia-village-church-book-recovery.md)
- [Recover a historical Latter-day Saint patriarchal blessing](skills/genealogy-research-recipes/recipes/latter-day-saint-patriarchal-blessing-recovery.md)
- [Trace Amish settlements and church districts](skills/genealogy-research-recipes/recipes/amish-settlement-and-district-records.md)
- [Find a dated entry in the Latter-day Saint Journal History](skills/genealogy-research-recipes/recipes/latter-day-saint-journal-history-recovery.md)
- [Trace a historical Latter-day Saint missionary’s service](skills/genealogy-research-recipes/recipes/latter-day-saint-missionary-service-recovery.md)

#### Deaths, burials and memorials

- [Build a burial evidence packet from cemetery records](skills/genealogy-research-recipes/recipes/burial-evidence-packet.md)
- [Survey a cemetery and produce a relocatable transcription](skills/genealogy-research-recipes/recipes/cemetery-survey-and-transcription.md)
- [Find coroner and medical examiner records behind a death entry](skills/genealogy-research-recipes/recipes/coroner-death-investigation-record-recovery.md)
- [Read a memorial card or coffin plate kept by the family](skills/genealogy-research-recipes/recipes/memorial-card-and-coffin-plate-evidence.md)
- [Use historical gravestone symbols as research clues](skills/genealogy-research-recipes/recipes/cemetery-monument-symbol-evidence.md)
- [Recover a Vienna death inspection record](skills/genealogy-research-recipes/recipes/vienna-death-inspection-record-recovery.md)
- [Trace church memorials and their dedications](skills/genealogy-research-recipes/recipes/church-memorial-dedication-recovery.md)
- [Interpret a funeral guest register](skills/genealogy-research-recipes/recipes/funeral-guest-register-evidence.md)
- [Read Hebrew Gravestone Inscriptions](skills/genealogy-research-recipes/recipes/hebrew-gravestone-inscription-reading.md)

#### Land, tax, probate and directories

- [Build a checked city-directory observation series](skills/genealogy-research-recipes/recipes/city-directory-observation-workflow.md)
- [Read deed content as dated relationship, probate, migration and parcel hypotheses](skills/genealogy-research-recipes/recipes/deed-content-relationship-clues.md)
- [Recover land instruments through indexes, book series and entry files](skills/genealogy-research-recipes/recipes/land-index-book-series-recovery.md)
- [Recover a livestock mark or brand registration](skills/genealogy-research-recipes/recipes/marks-and-brands-record-recovery.md)
- [Inventory the documents of a probate case](skills/genealogy-research-recipes/recipes/probate-case-document-inventory.md)
- [Read tax rolls as a liability-bounded annual series](skills/genealogy-research-recipes/recipes/tax-roll-observation-workflow.md)
- [Find a historical motor vehicle owner in Austrian and German registers](skills/genealogy-research-recipes/recipes/historical-motor-vehicle-register-recovery.md)

#### Adoption, illegitimacy and institutions

- [Trace a child through institutional care and placement](skills/genealogy-research-recipes/recipes/child-placement-and-orphan-train-records.md)
- [Recover records of a birth outside marriage](skills/genealogy-research-recipes/recipes/illegitimacy-record-recovery.md)
- [Recover an asylum or state-hospital patient through custodians, courts and newspapers](skills/genealogy-research-recipes/recipes/institutional-patient-record-recovery.md)
- [Reconcile names, dates and consent in intercountry adoption records](skills/genealogy-research-recipes/recipes/intercountry-adoption-record-discrepancies.md)

#### Newspapers

- [Find a digitized newspaper by title, place and issue date](skills/genealogy-research-recipes/recipes/newspaper-finder-title-coverage.md)
- [Search historical newspapers with Elephind](skills/genealogy-research-recipes/recipes/elephind-historical-newspaper-search.md)
- [Search historical newspaper sections for family evidence](skills/genealogy-research-recipes/recipes/historical-newspaper-section-search.md)
- [Newspapers.com: Recover Notices That Name Searches Miss](skills/genealogy-research-recipes/recipes/newspapers-com-search-recovery.md)
- [Recover a historical newspaper issue in zeit.punktNRW](skills/genealogy-research-recipes/recipes/zeitpunkt-nrw-newspaper-search-recovery.md)
- [Correct a misread name in Trove newspaper text](skills/genealogy-research-recipes/recipes/trove-historical-newspaper-text-correction.md)

#### Books, periodicals and manuscripts

- [Recover manuscript and archival collections that may mention an ancestor](skills/genealogy-research-recipes/recipes/manuscript-collection-recovery.md)
- [Search a genealogical periodical index and retrieve the article](skills/genealogy-research-recipes/recipes/periodical-index-search-retrieval.md)
- [Find a published local history, compiled genealogy or family book across catalogues and full text](skills/genealogy-research-recipes/recipes/published-book-catalogue-and-full-text-discovery.md)
- [Find a historical foreign official gazette issue in the Law Library of Congress](skills/genealogy-research-recipes/recipes/foreign-official-gazette-issue-recovery.md)
- [Test whether a published diary comes from a manuscript](skills/genealogy-research-recipes/recipes/published-diary-authenticity.md)
- [Recover leads from a Guild one-name study](skills/genealogy-research-recipes/recipes/guild-one-name-study-recovery.md)

#### Places and maps

- [Resolve a historical place name to dated, same-named candidates](skills/genealogy-research-recipes/recipes/historical-place-name-resolution.md)
- [Recover and read historical maps as dated, copy-specific evidence](skills/genealogy-research-recipes/recipes/historical-map-record-recovery.md)
- [Place and date a building in a historical streetscape photograph](skills/genealogy-research-recipes/recipes/historical-streetscape-photo-identification.md)
- [Reconstruct households in a one-place study](skills/genealogy-research-recipes/recipes/one-place-household-reconstruction.md)
- [Read an 1899 German postal locality in the Austrian directory](skills/genealogy-research-recipes/recipes/austro-german-historical-postal-directory.md)
- [Map historical places and addresses in QGIS](skills/genealogy-research-recipes/recipes/genealogical-map-layering-in-qgis.md)
- [Reconstruct a vanished or relocated family house](skills/genealogy-research-recipes/recipes/vanished-and-relocated-house-reconstruction.md)
- [Map genealogy events in Google My Maps](skills/genealogy-research-recipes/recipes/google-my-maps-genealogy-events.md)

#### Ships and the sea

- [Trace a sailor or vessel in piracy and prize records](skills/genealogy-research-recipes/recipes/piracy-and-privateering-records.md)
- [Verify Titanic boarding and body recovery](skills/genealogy-research-recipes/recipes/titanic-boarding-and-body-recovery.md)
- [Find a Dutch East India Company worker in the ship pay books](skills/genealogy-research-recipes/recipes/dutch-voc-personnel-and-pay-books.md)
- [Find Emigrants in Ships’ Surgeons’ Journals](skills/genealogy-research-recipes/recipes/emigrant-surgeon-journal-recovery.md)

#### Slavery and the slave trade

- [Trace an enslaved ancestor through the British colonial slave registers and compensation records](skills/genealogy-research-recipes/recipes/british-colonial-slave-registers.md)
- [Make privately held records of enslaved people discoverable](skills/genealogy-research-recipes/recipes/enslavement-record-disclosure.md)
- [Trace implementation records of the 1926 Slavery Convention](skills/genealogy-research-recipes/recipes/slavery-convention-territorial-record-recovery.md)
- [Trace a person or forced movement in SlaveVoyages](skills/genealogy-research-recipes/recipes/slavevoyages-person-and-voyage-linkage.md)
- [Trace Underground Railroad Routes and Participants](skills/genealogy-research-recipes/recipes/underground-railroad-route-and-participant-recovery.md)

#### Wars, persecution and displacement

- [Trace a prisoner’s confiscated personal effects through the Arolsen Archives](skills/genealogy-research-recipes/recipes/arolsen-confiscated-effects-recovery.md)
- [Read First World War casualty locations in A Street Near You](skills/genealogy-research-recipes/recipes/first-world-war-a-street-near-you.md)
- [Trace a wartime civilian inquiry in the Vatican Information Office records](skills/genealogy-research-recipes/recipes/vatican-wartime-civilian-inquiries.md)
- [Recover and read an early modern European witchcraft proceeding](skills/genealogy-research-recipes/recipes/european-witchcraft-trial-record-recovery.md)
- [Trace a victim in the Nazi-era biomedical research database](skills/genealogy-research-recipes/recipes/nazi-biomedical-victim-record-recovery.md)

#### Clubs, lodges and sport

- [Trace historical Freemasonry membership to the lodge](skills/genealogy-research-recipes/recipes/masonic-lodge-membership-recovery.md)
- [Find a historical Olympic participant or trial entrant](skills/genealogy-research-recipes/recipes/olympic-participation-records.md)
- [Find labor union records by local and repository](skills/genealogy-research-recipes/recipes/labor-union-archive-recovery.md)
- [Identify a family baseball card issue and trace its ownership](skills/genealogy-research-recipes/recipes/baseball-card-issue-and-ownership.md)
- [Recover historical Odd Fellows lodge membership](skills/genealogy-research-recipes/recipes/odd-fellows-lodge-membership-recovery.md)

#### Family papers, photographs, oral history and heraldry

- [Take in, capture and hand over an inherited family collection](skills/genealogy-research-recipes/recipes/family-collection-intake-and-capture.md)
- [Store family papers, books, photographs and textiles by material](skills/genealogy-research-recipes/recipes/family-archives-material-storage.md)
- [Record a family interview or inherited account with its speaker, prompter and chain](skills/genealogy-research-recipes/recipes/family-interviews-and-oral-tradition.md)
- [Separate writing, mailing and event dates in family papers and Bible registers](skills/genealogy-research-recipes/recipes/family-papers-and-bible-register-dating.md)
- [Attribute and date an inherited family photograph from captions, provenance and imprints](skills/genealogy-research-recipes/recipes/family-photograph-attribution-and-dating.md)
- [Identify the recorded bearer of a coat of arms](skills/genealogy-research-recipes/recipes/heraldic-arms-bearer-attribution.md)
- [Trace a coat of arms to its bearer before testing descent](skills/genealogy-research-recipes/recipes/heraldic-arms-bearer-recovery.md)
- [Organize historical photo scans by date evidence in Mylio Photos](skills/genealogy-research-recipes/recipes/mylio-historical-photo-date-and-worklist.md)
- [Search repository photograph collections by place and subject](skills/genealogy-research-recipes/recipes/repository-photograph-collection-search.md)
- [Audit historical photo metadata when changing desktop photo managers](skills/genealogy-research-recipes/recipes/historical-photo-xmp-portability.md)
- [Compare local Photoshop repairs with the source photograph](skills/genealogy-research-recipes/recipes/historical-photo-photoshop-repair-check.md)
- [Identify a historical postcard and trace its use](skills/genealogy-research-recipes/recipes/historical-postcard-issue-and-copy.md)
- [Interpret family Valentines and letters](skills/genealogy-research-recipes/recipes/historical-valentine-evidence.md)
- [Read a heraldic blazon](skills/genealogy-research-recipes/recipes/heraldic-blazon-reading.md)

<!-- recipe-list:end -->

## Recipe permissions

<details>
<summary>Recipe capabilities and privacy gates</summary>

<!-- recipe-capabilities:start -->
These are described actions, not permissions or tools that the plugin runs. An empty cell means
no declared action of that kind. The privacy gate also applies to unlisted outbound steps.

| Recipe | Browse | Local script | Extensions | Data transfer | Contact | Privacy gate |
| --- | --- | --- | --- | --- | --- | --- |
| [23andme-match-research](skills/genealogy-research-recipes/recipes/23andme-match-research.md) | 23andme, dna-painter | — | Genea browser extension (optional) | export, link, publish, third-party-tool, upload | contact | required |
| [acadia-1708-indigenous-and-french-census](skills/genealogy-research-recipes/recipes/acadia-1708-indigenous-and-french-census.md) | public source guides and the relevant material | — | — | — | — | — |
| [acadian-records-across-the-expulsion](skills/genealogy-research-recipes/recipes/acadian-records-across-the-expulsion.md) | record catalogues and original images | — | — | — | — | — |
| [admixture-model-run-scope](skills/genealogy-research-recipes/recipes/admixture-model-run-scope.md) | — | — | — | third-party-tool | — | required |
| [agelong-tree-filtered-branch-save](skills/genealogy-research-recipes/recipes/agelong-tree-filtered-branch-save.md) | Древо Жизни 6 desktop program documentation | — | — | export | — | required |
| [agent-research-project](skills/genealogy-research-recipes/recipes/agent-research-project.md) | — | — | — | export, link, publish, third-party-tool, upload | — | required |
| [ai-for-dna-research](skills/genealogy-research-recipes/recipes/ai-for-dna-research.md) | — | — | — | export, third-party-tool | contact | required |
| [ai-for-documentary-records](skills/genealogy-research-recipes/recipes/ai-for-documentary-records.md) | Open Archives record pages and linked archive scans, Interactive archive scan viewers, including Russian archives, Riksarkivet AI-transcribed archive list and image viewer, Finnish Literature Society diary edition | generated plotting script | Claude in Chrome, Old Handwriting AI | export, publish, third-party-tool, link, upload | contact | required |
| [aland-sea-post-route-evidence](skills/genealogy-research-recipes/recipes/aland-sea-post-route-evidence.md) | historical route guides and service histories | — | — | — | — | — |
| [allen-county-genealogy-center-onsite-access](skills/genealogy-research-recipes/recipes/allen-county-genealogy-center-onsite-access.md) | Genealogy Center map, Family Resources, microtext catalogue and library database directory | — | — | third-party-tool | — | required |
| [altai-archive-digital-reading-room](skills/genealogy-research-recipes/recipes/altai-archive-digital-reading-room.md) | Archives of Altai Krai fonds catalogue and account | — | — | third-party-tool | — | required |
| [american-revolutionary-loyalist-record-recovery](skills/genealogy-research-recipes/recipes/american-revolutionary-loyalist-record-recovery.md) | record catalogues and documentation | — | — | — | — | — |
| [american-voter-register-eligibility](skills/genealogy-research-recipes/recipes/american-voter-register-eligibility.md) | record catalogues and original images | — | — | — | — | — |
| [americanancestors-collection-routing](skills/genealogy-research-recipes/recipes/americanancestors-collection-routing.md) | American Ancestors | — | — | third-party-tool | — | required |
| [amish-settlement-and-district-records](skills/genealogy-research-recipes/recipes/amish-settlement-and-district-records.md) | published settlement tables and title-level holdings | — | — | — | — | — |
| [amsterdam-archival-record-recovery](skills/genealogy-research-recipes/recipes/amsterdam-archival-record-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [amsterdam-sephardic-notarial-deed-recovery](skills/genealogy-research-recipes/recipes/amsterdam-sephardic-notarial-deed-recovery.md) | Amsterdam notarial catalogues and original deeds | — | — | third-party-tool | — | required |
| [ancestry-accepted-hint-cleanup](skills/genealogy-research-recipes/recipes/ancestry-accepted-hint-cleanup.md) | public collections and documentation | — | — | third-party-tool, link | — | required |
| [ancestry-browser-audio-upload](skills/genealogy-research-recipes/recipes/ancestry-browser-audio-upload.md) | authorized Ancestry tree, profile Gallery and privacy settings | — | — | upload, publish, third-party-tool | contact | required |
| [ancestry-dna-match-investigation](skills/genealogy-research-recipes/recipes/ancestry-dna-match-investigation.md) | ancestrydna, gedmatch | — | browser extension view comparison (optional) | link, publish, third-party-tool, upload | contact | required |
| [ancestry-duplicate-profile-reconciliation](skills/genealogy-research-recipes/recipes/ancestry-duplicate-profile-reconciliation.md) | Ancestry help and the authorized tree | — | — | link | — | required |
| [ancestry-gallery-albums](skills/genealogy-research-recipes/recipes/ancestry-gallery-albums.md) | authorized tree Gallery, profile Gallery and albums | — | — | link, publish | — | required |
| [ancestry-pro-tools-tree-worklists](skills/genealogy-research-recipes/recipes/ancestry-pro-tools-tree-worklists.md) | public catalogues, documentation and historical records, the authorized private Network and linked tree | — | — | export, link, publish, third-party-tool | contact | required |
| [ancestry-record-search-recovery](skills/genealogy-research-recipes/recipes/ancestry-record-search-recovery.md) | ancestry, volksbund, Pennsylvania State Archives, Landesarchiv Berlin, Szukaj w Archiwach, Fold3, Forces War Records, Charleston County Public Library, Digital Library of Georgia | — | — | publish, request, third-party-tool, link, export | — | required |
| [ancestry-tree-invitation-and-access-audit](skills/genealogy-research-recipes/recipes/ancestry-tree-invitation-and-access-audit.md) | authorized tree settings and invitations | — | — | publish, export | contact | required |
| [ancestry-tree-navigation-and-scope](skills/genealogy-research-recipes/recipes/ancestry-tree-navigation-and-scope.md) | public collections and documentation | — | — | — | — | — |
| [ancien-regime-french-sephardic-records](skills/genealogy-research-recipes/recipes/ancien-regime-french-sephardic-records.md) | public finding aids and source documents | — | — | — | — | — |
| [ancient-burial-kinship-evidence](skills/genealogy-research-recipes/recipes/ancient-burial-kinship-evidence.md) | record catalogues and original images | — | — | — | — | — |
| [anglo-scottish-border-record-recovery](skills/genealogy-research-recipes/recipes/anglo-scottish-border-record-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [archival-image-coverage-verification](skills/genealogy-research-recipes/recipes/archival-image-coverage-verification.md) | — | — | — | request | contact | required |
| [arizona-pioneers-home-resident-records](skills/genealogy-research-recipes/recipes/arizona-pioneers-home-resident-records.md) | historical resident ledger and index | — | — | third-party-tool | — | required |
| [ark-and-dove-passenger-reconstruction](skills/genealogy-research-recipes/recipes/ark-and-dove-passenger-reconstruction.md) | public catalogues, documentation and historical records | — | — | — | — | — |
| [arkivdigital-archive-and-index-search](skills/genealogy-research-recipes/recipes/arkivdigital-archive-and-index-search.md) | public platform documentation, historical map, aerial-photo series and proof images, printed-volume pages, population-index entries and underlying record images, court-book images | — | — | third-party-tool, request | — | required |
| [arolsen-confiscated-effects-recovery](skills/genealogy-research-recipes/recipes/arolsen-confiscated-effects-recovery.md) | public finding aids and record catalogues | — | — | third-party-tool | contact | required |
| [australia-nz-record-routing](skills/genealogy-research-recipes/recipes/australia-nz-record-routing.md) | record catalogues and original images, MyHeritage Australian vital and passenger indexes, NAA RecordSearch and research guides | — | — | third-party-tool, request | — | required |
| [australian-first-world-war-embarkation-recovery](skills/genealogy-research-recipes/recipes/australian-first-world-war-embarkation-recovery.md) | record catalogues and documentation | — | — | third-party-tool | — | required |
| [australian-first-world-war-enlistment-application-recovery](skills/genealogy-research-recipes/recipes/australian-first-world-war-enlistment-application-recovery.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [australian-glam-name-index](skills/genealogy-research-recipes/recipes/australian-glam-name-index.md) | public finding aids and historical records | — | — | — | — | — |
| [australian-royal-show-catalogue-recovery](skills/genealogy-research-recipes/recipes/australian-royal-show-catalogue-recovery.md) | public show catalogue descriptions and historical catalogues | — | — | — | — | — |
| [australian-variety-performer-recovery](skills/genealogy-research-recipes/recipes/australian-variety-performer-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [australian-wartime-internment-record-recovery](skills/genealogy-research-recipes/recipes/australian-wartime-internment-record-recovery.md) | record catalogues and documentation | — | — | request | — | required |
| [austrian-confessional-register-routing](skills/genealogy-research-recipes/recipes/austrian-confessional-register-routing.md) | record catalogues and original images, GenTeam register indexes, MyHeritage Opava and Vienna indexes, historical parish maps | — | — | request, third-party-tool | — | required |
| [austro-german-historical-postal-directory](skills/genealogy-research-recipes/recipes/austro-german-historical-postal-directory.md) | public finding aids and source documents | — | — | — | — | — |
| [austro-hungarian-wounded-list-recovery](skills/genealogy-research-recipes/recipes/austro-hungarian-wounded-list-recovery.md) | public finding aids and historical records | — | — | publish | — | required |
| [autosomal-brick-wall-kit-selection](skills/genealogy-research-recipes/recipes/autosomal-brick-wall-kit-selection.md) | already authorized autosomal results and match lists | — | — | — | — | — |
| [baden-wuerttemberg-denazification-file-recovery](skills/genealogy-research-recipes/recipes/baden-wuerttemberg-denazification-file-recovery.md) | public finding aids, catalogues and historical record images | — | — | third-party-tool | — | required |
| [baltic-passenger-and-passport-recovery](skills/genealogy-research-recipes/recipes/baltic-passenger-and-passport-recovery.md) | G-gruppen’s Baltic traveller database and Riksarkivet finding aids | — | — | — | — | — |
| [banyandna-complex-pedigree-analysis](skills/genealogy-research-recipes/recipes/banyandna-complex-pedigree-analysis.md) | record catalogues and documentation | — | — | third-party-tool, upload | — | required |
| [barts-hospital-benefactor-inscriptions](skills/genealogy-research-recipes/recipes/barts-hospital-benefactor-inscriptions.md) | Barts Health Archives finding aids and Barts North Wing visitor information | — | — | — | — | — |
| [baseball-card-issue-and-ownership](skills/genealogy-research-recipes/recipes/baseball-card-issue-and-ownership.md) | historical finding aids and records | — | — | — | — | — |
| [bcg-kinship-determination-project-scope](skills/genealogy-research-recipes/recipes/bcg-kinship-determination-project-scope.md) | public source guides and historical records | — | — | — | — | — |
| [beaubassin-1696-raid-record-recovery](skills/genealogy-research-recipes/recipes/beaubassin-1696-raid-record-recovery.md) | printed editions of Church and Villebon and Acadian census records | — | — | — | — | — |
| [behold-place-details-event-audit](skills/genealogy-research-recipes/recipes/behold-place-details-event-audit.md) | public documentation, catalogues and historical sources | — | — | — | — | — |
| [beider-given-name-variants](skills/genealogy-research-recipes/recipes/beider-given-name-variants.md) | — | scripts/lookup_beider_name.py | — | — | — | — |
| [berleburg-marriage-contract-recovery](skills/genealogy-research-recipes/recipes/berleburg-marriage-contract-recovery.md) | Landesarchiv NRW finding aids and contract images | — | — | — | — | — |
| [berlin-postwar-family-document-recovery](skills/genealogy-research-recipes/recipes/berlin-postwar-family-document-recovery.md) | public catalogues and documentation | — | — | upload, publish | — | required |
| [bern-1653-peasant-revolt-records](skills/genealogy-research-recipes/recipes/bern-1653-peasant-revolt-records.md) | Bern revolt records and cantonal finding aids | — | — | — | — | — |
| [bessarabia-moldova-record-routing](skills/genealogy-research-recipes/recipes/bessarabia-moldova-record-routing.md) | record catalogues and original images | — | — | request | — | required |
| [bialystok-1910-railway-police-households](skills/genealogy-research-recipes/recipes/bialystok-1910-railway-police-households.md) | historical police lists and archival finding aids | — | — | — | — | — |
| [bialystok-cholera-committee-record-recovery](skills/genealogy-research-recipes/recipes/bialystok-cholera-committee-record-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [black-revolutionary-war-service-evidence](skills/genealogy-research-recipes/recipes/black-revolutionary-war-service-evidence.md) | record catalogues and original documents | — | — | — | — | — |
| [black-sea-cossack-kuban-household-recovery](skills/genealogy-research-recipes/recipes/black-sea-cossack-kuban-household-recovery.md) | Historical archive catalogues and record images by locality and file reference | — | — | — | — | — |
| [bochum-mining-workforce-record-recovery](skills/genealogy-research-recipes/recipes/bochum-mining-workforce-record-recovery.md) | Bochum Mining Archive collection descriptions and project guidance | — | — | request | — | required |
| [bolivian-republican-land-and-population-records](skills/genealogy-research-recipes/recipes/bolivian-republican-land-and-population-records.md) | public documentation, catalogues and historical sources | — | — | — | — | — |
| [bookplaces-russian-locality-context](skills/genealogy-research-recipes/recipes/bookplaces-russian-locality-context.md) | Bookplaces public place search and historical book catalogues | — | — | — | — | — |
| [bordeaux-foreign-resident-register-recovery](skills/genealogy-research-recipes/recipes/bordeaux-foreign-resident-register-recovery.md) | Geneanet collection catalogue and historical residence register images | — | — | third-party-tool | — | required |
| [borland-genetics-ancestor-reconstruction](skills/genealogy-research-recipes/recipes/borland-genetics-ancestor-reconstruction.md) | public platform documentation | — | — | upload, export, link | — | required |
| [boston-tea-party-participant-evidence](skills/genealogy-research-recipes/recipes/boston-tea-party-participant-evidence.md) | record catalogues and original images | — | — | — | — | — |
| [brazilian-enslavement-and-manumission-records](skills/genealogy-research-recipes/recipes/brazilian-enslavement-and-manumission-records.md) | public finding aids and historical records | — | — | — | — | — |
| [brazilian-parish-civil-registry-recovery](skills/genealogy-research-recipes/recipes/brazilian-parish-civil-registry-recovery.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [bremen-postwar-emigrant-card-recovery](skills/genealogy-research-recipes/recipes/bremen-postwar-emigrant-card-recovery.md) | historical emigrant card finding aids and transport records | — | — | third-party-tool | — | required |
| [bremen-testament-book-recovery](skills/genealogy-research-recipes/recipes/bremen-testament-book-recovery.md) | public catalogues and documentation | — | — | third-party-tool, export | — | required |
| [british-and-irish-return-of-owners-of-land](skills/genealogy-research-recipes/recipes/british-and-irish-return-of-owners-of-land.md) | public source guides and historical records | — | — | — | — | — |
| [british-army-first-world-war-service-records](skills/genealogy-research-recipes/recipes/british-army-first-world-war-service-records.md) | record catalogues and original images | — | — | third-party-tool | — | required |
| [british-army-list-officer-recovery](skills/genealogy-research-recipes/recipes/british-army-list-officer-recovery.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [british-army-wwii-casualty-lists](skills/genealogy-research-recipes/recipes/british-army-wwii-casualty-lists.md) | War Office casualty-list guides and images | — | — | third-party-tool | — | required |
| [british-army-wwii-service-reconstruction](skills/genealogy-research-recipes/recipes/british-army-wwii-service-reconstruction.md) | The National Archives Discovery, digitized service and medal records, War Office unit diaries | — | — | request, third-party-tool | — | required |
| [british-child-evacuees-wartime-canada](skills/genealogy-research-recipes/recipes/british-child-evacuees-wartime-canada.md) | wartime passenger lists, archival case files and historical newspapers | — | — | — | — | — |
| [british-child-migrant-records-in-australia](skills/genealogy-research-recipes/recipes/british-child-migrant-records-in-australia.md) | public source guides and the relevant material | — | — | — | contact | required |
| [british-colonial-slave-registers](skills/genealogy-research-recipes/recipes/british-colonial-slave-registers.md) | record catalogues and original images | — | — | — | — | — |
| [british-india-marriage-notice-and-return-recovery](skills/genealogy-research-recipes/recipes/british-india-marriage-notice-and-return-recovery.md) | public finding aids and historical records | — | — | — | — | — |
| [british-jewry-book-of-honour-recovery](skills/genealogy-research-recipes/recipes/british-jewry-book-of-honour-recovery.md) | record catalogues and original documents | — | — | third-party-tool | — | required |
| [british-merchant-crew-agreement-recovery](skills/genealogy-research-recipes/recipes/british-merchant-crew-agreement-recovery.md) | public finding aids, catalogues and historical record images | — | — | — | — | — |
| [british-post-office-appointment-recovery](skills/genealogy-research-recipes/recipes/british-post-office-appointment-recovery.md) | archival catalogues and historical appointment indexes and minutes | — | — | — | — | — |
| [british-raf-air-force-list-recovery](skills/genealogy-research-recipes/recipes/british-raf-air-force-list-recovery.md) | source guides, catalogues and the relevant record or session | — | — | — | — | — |
| [british-unclaimed-estate-notice-research](skills/genealogy-research-recipes/recipes/british-unclaimed-estate-notice-research.md) | public source guides and the relevant material | — | — | — | — | — |
| [british-wartime-casualty-identification](skills/genealogy-research-recipes/recipes/british-wartime-casualty-identification.md) | public source guides and historical records | — | — | — | contact | required |
| [brzesc-interwar-police-report-recovery](skills/genealogy-research-recipes/recipes/brzesc-interwar-police-report-recovery.md) | Archiwum Akt Nowych and Szukaj w Archiwach | — | — | — | — | — |
| [buenos-aires-passenger-arrival-recovery](skills/genealogy-research-recipes/recipes/buenos-aires-passenger-arrival-recovery.md) | record catalogues and documentation | — | — | request | — | required |
| [burial-evidence-packet](skills/genealogy-research-recipes/recipes/burial-evidence-packet.md) | record catalogues and original images | — | — | export, link, publish, request, third-party-tool, upload | contact | required |
| [california-gold-rush-record-recovery](skills/genealogy-research-recipes/recipes/california-gold-rush-record-recovery.md) | public finding aids and historical records | — | — | third-party-tool | — | required |
| [canadian-arrival-record-routing](skills/genealogy-research-recipes/recipes/canadian-arrival-record-routing.md) | record catalogues and original images | — | — | third-party-tool, request | — | required |
| [canadian-census-interpretation](skills/genealogy-research-recipes/recipes/canadian-census-interpretation.md) | record catalogues and original images | — | — | third-party-tool | — | required |
| [canadian-federal-voters-list-recovery](skills/genealogy-research-recipes/recipes/canadian-federal-voters-list-recovery.md) | Library and Archives Canada finding aids, historical voters lists, Ancestry's Canadian federal voters lists, Héritage's general-election microfilm | — | — | third-party-tool, request | — | required |
| [canadian-fur-trade-record-recovery](skills/genealogy-research-recipes/recipes/canadian-fur-trade-record-recovery.md) | archival guides, finding aids and historical record images | — | — | — | — | — |
| [canadian-great-war-project-cross-border-enlistment](skills/genealogy-research-recipes/recipes/canadian-great-war-project-cross-border-enlistment.md) | source guides, catalogues and the relevant record or session | — | — | third-party-tool | — | required |
| [canadian-historical-naturalization-records](skills/genealogy-research-recipes/recipes/canadian-historical-naturalization-records.md) | record catalogues and original images | — | — | third-party-tool, request | — | required |
| [canadian-post-office-appointment-recovery](skills/genealogy-research-recipes/recipes/canadian-post-office-appointment-recovery.md) | Library and Archives Canada postal record guides and transcriptions, historical gazetteers and postal guides, Héritage microfilm | — | — | third-party-tool, request | — | required |
| [canadian-provincial-record-routing](skills/genealogy-research-recipes/recipes/canadian-provincial-record-routing.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [canadian-second-world-war-casualty-recovery](skills/genealogy-research-recipes/recipes/canadian-second-world-war-casualty-recovery.md) | memorial pages, casualty profiles and service-file images | — | — | third-party-tool, export | — | required |
| [canadian-war-of-1812-militia-roll-recovery](skills/genealogy-research-recipes/recipes/canadian-war-of-1812-militia-roll-recovery.md) | published guides and historic records | — | — | — | — | — |
| [cape-1820-settler-party-recovery](skills/genealogy-research-recipes/recipes/cape-1820-settler-party-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [cape-compiled-pedigree-verification](skills/genealogy-research-recipes/recipes/cape-compiled-pedigree-verification.md) | public source guides and historical records | — | — | — | — | — |
| [cape-fear-highland-emigrant-records](skills/genealogy-research-recipes/recipes/cape-fear-highland-emigrant-records.md) | public finding aids and historical records | — | — | — | — | — |
| [caraman-chimay-title-identification](skills/genealogy-research-recipes/recipes/caraman-chimay-title-identification.md) | Belgian State Archives inventory and historical records | — | — | — | — | — |
| [carignan-salieres-military-arrival-recovery](skills/genealogy-research-recipes/recipes/carignan-salieres-military-arrival-recovery.md) | Library and Archives Canada finding aids, La Rochelle admiralty transcripts, Acadian colonial records | — | — | — | — | — |
| [cass-bartow-county-record-recovery](skills/genealogy-research-recipes/recipes/cass-bartow-county-record-recovery.md) | Georgia legislative documents, county finding aids and historical record catalogues | — | — | — | — | — |
| [catholic-parish-diocesan-record-recovery](skills/genealogy-research-recipes/recipes/catholic-parish-diocesan-record-recovery.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [catholic-sacramental-cross-notations](skills/genealogy-research-recipes/recipes/catholic-sacramental-cross-notations.md) | record catalogues and original images | — | — | request | — | required |
| [catholic-vocation-and-clergy-records](skills/genealogy-research-recipes/recipes/catholic-vocation-and-clergy-records.md) | record catalogues and original images | — | — | — | — | — |
| [cemetery-monument-symbol-evidence](skills/genealogy-research-recipes/recipes/cemetery-monument-symbol-evidence.md) | record catalogues and original images | — | — | — | — | — |
| [cemetery-survey-and-transcription](skills/genealogy-research-recipes/recipes/cemetery-survey-and-transcription.md) | record catalogues and original images | — | — | publish, upload, third-party-tool | contact | required |
| [central-sweden-sami-record-recovery](skills/genealogy-research-recipes/recipes/central-sweden-sami-record-recovery.md) | public finding aids and historical records | — | — | — | — | — |
| [chatham-freedom-seeker-narrative-recovery](skills/genealogy-research-recipes/recipes/chatham-freedom-seeker-narrative-recovery.md) | historical books and record catalogues | — | — | — | — | — |
| [chechen-ingush-1944-deportation-records](skills/genealogy-research-recipes/recipes/chechen-ingush-1944-deportation-records.md) | record catalogues and original images | — | — | request | — | required |
| [chernihiv-early-civil-divorce-registers](skills/genealogy-research-recipes/recipes/chernihiv-early-civil-divorce-registers.md) | Chernihiv regional archive finding aids and historical civil registers | — | — | — | — | — |
| [chernihiv-orthodox-consistory-divorce](skills/genealogy-research-recipes/recipes/chernihiv-orthodox-consistory-divorce.md) | Chernihiv historical consistory inventories, divorce records and metrical books | — | — | — | — | — |
| [cherokee-clan-claim-interpretation](skills/genealogy-research-recipes/recipes/cherokee-clan-claim-interpretation.md) | public source guides and historical records | — | — | — | — | — |
| [cherokee-emigration-and-old-settler-records](skills/genealogy-research-recipes/recipes/cherokee-emigration-and-old-settler-records.md) | emigration rolls, journal catalogue and historical residence records | — | — | — | — | — |
| [cherokee-new-echota-signature-and-protest-records](skills/genealogy-research-recipes/recipes/cherokee-new-echota-signature-and-protest-records.md) | public finding aids and historical records | — | — | — | — | — |
| [child-placement-and-orphan-train-records](skills/genealogy-research-recipes/recipes/child-placement-and-orphan-train-records.md) | record catalogues and original images | — | — | request, third-party-tool | contact | required |
| [chinese-lineage-jiapu-records](skills/genealogy-research-recipes/recipes/chinese-lineage-jiapu-records.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [choctaw-chickasaw-allotment-and-townsite-records](skills/genealogy-research-recipes/recipes/choctaw-chickasaw-allotment-and-townsite-records.md) | historical statutes, plats, patents and county deed books | — | — | — | — | — |
| [church-memorial-dedication-recovery](skills/genealogy-research-recipes/recipes/church-memorial-dedication-recovery.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [church-of-scotland-fasti-minister-recovery](skills/genealogy-research-recipes/recipes/church-of-scotland-fasti-minister-recovery.md) | public finding aids and historical records | — | — | — | — | — |
| [city-directory-observation-workflow](skills/genealogy-research-recipes/recipes/city-directory-observation-workflow.md) | record catalogues and original images | — | — | third-party-tool, request | contact | required |
| [civil-war-published-medical-case-recovery](skills/genealogy-research-recipes/recipes/civil-war-published-medical-case-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [cmolas-estate-inventory-recovery](skills/genealogy-research-recipes/recipes/cmolas-estate-inventory-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [cologne-civil-death-record-recovery](skills/genealogy-research-recipes/recipes/cologne-civil-death-record-recovery.md) | public documentation and historical records | — | — | — | — | — |
| [cologne-historical-church-and-street-recovery](skills/genealogy-research-recipes/recipes/cologne-historical-church-and-street-recovery.md) | public catalogues, guides and historical records | — | — | — | — | — |
| [colonial-and-revolutionary-lineage-service-eligibility](skills/genealogy-research-recipes/recipes/colonial-and-revolutionary-lineage-service-eligibility.md) | public documentation, catalogues and historical sources | — | — | — | — | — |
| [colonial-and-state-military-bounty-land](skills/genealogy-research-recipes/recipes/colonial-and-state-military-bounty-land.md) | record catalogues and original images | — | — | — | — | — |
| [colonial-maryland-manor-lease-recovery](skills/genealogy-research-recipes/recipes/colonial-maryland-manor-lease-recovery.md) | Maryland land-record indexes and historical lease documents | — | — | — | — | — |
| [colonial-monocacy-tax-list-recovery](skills/genealogy-research-recipes/recipes/colonial-monocacy-tax-list-recovery.md) | digitized Maryland finding aids and colonial court records | — | — | — | — | — |
| [colonial-new-england-christmas-observance-evidence](skills/genealogy-research-recipes/recipes/colonial-new-england-christmas-observance-evidence.md) | public source guides and historical records | — | — | — | — | — |
| [colonial-new-england-funeral-evidence](skills/genealogy-research-recipes/recipes/colonial-new-england-funeral-evidence.md) | record catalogues and original images | — | — | — | — | — |
| [colonial-north-carolina-land-grant-recovery](skills/genealogy-research-recipes/recipes/colonial-north-carolina-land-grant-recovery.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [colonial-shenandoah-stoever-register-recovery](skills/genealogy-research-recipes/recipes/colonial-shenandoah-stoever-register-recovery.md) | public catalogues, reference works and historical records | — | — | — | — | — |
| [colonial-south-carolina-palatine-arrivals](skills/genealogy-research-recipes/recipes/colonial-south-carolina-palatine-arrivals.md) | colonial Council journals, historical newspapers and finding aids | — | — | — | — | — |
| [colonial-tavern-license-recovery](skills/genealogy-research-recipes/recipes/colonial-tavern-license-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [colonial-virginia-patent-and-northern-neck-recovery](skills/genealogy-research-recipes/recipes/colonial-virginia-patent-and-northern-neck-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [compgen-genealogienetz-source-search](skills/genealogy-research-recipes/recipes/compgen-genealogienetz-source-search.md) | CompGen project and search documentation | — | — | third-party-tool | — | required |
| [confederate-hospital-record-recovery](skills/genealogy-research-recipes/recipes/confederate-hospital-record-recovery.md) | public catalogues, documentation and historical records | — | — | — | — | — |
| [connecticut-colonial-witchcraft-case](skills/genealogy-research-recipes/recipes/connecticut-colonial-witchcraft-case.md) | archival finding aids, transcriptions and images | — | — | — | — | — |
| [connecticut-genealogy-index-recovery](skills/genealogy-research-recipes/recipes/connecticut-genealogy-index-recovery.md) | Connecticut Genealogy Index and Connecticut State Library vital-record guides, MyHeritage Connecticut marriage collection description | — | — | request, third-party-tool | — | required |
| [convict-transportation-record-chain](skills/genealogy-research-recipes/recipes/convict-transportation-record-chain.md) | record catalogues and original images | — | — | — | — | — |
| [coroner-death-investigation-record-recovery](skills/genealogy-research-recipes/recipes/coroner-death-investigation-record-recovery.md) | record catalogues and original images | — | — | request | — | required |
| [corpus-seeded-name-search](skills/genealogy-research-recipes/recipes/corpus-seeded-name-search.md) | public library catalogues, Behind the Name surname index | — | — | third-party-tool | — | required |
| [court-case-file-recovery](skills/genealogy-research-recipes/recipes/court-case-file-recovery.md) | record catalogues and original images, state judiciary court charts | — | — | request, third-party-tool | — | required |
| [cousin-relationship-paths](skills/genealogy-research-recipes/recipes/cousin-relationship-paths.md) | public catalogues, documentation and historical records | — | — | export, third-party-tool, link | — | required |
| [criminal-court-prison-record-recovery](skills/genealogy-research-recipes/recipes/criminal-court-prison-record-recovery.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [cyprus-detention-record-recovery](skills/genealogy-research-recipes/recipes/cyprus-detention-record-recovery.md) | public catalogues, guides and historical records | — | — | third-party-tool | — | required |
| [czech-estate-corvee-record-recovery](skills/genealogy-research-recipes/recipes/czech-estate-corvee-record-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [czech-historical-census-recovery](skills/genealogy-research-recipes/recipes/czech-historical-census-recovery.md) | record catalogues and original images | — | — | request | — | required |
| [czech-newspaper-criminal-case-recovery](skills/genealogy-research-recipes/recipes/czech-newspaper-criminal-case-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [czech-parish-baptism-entry-reading](skills/genealogy-research-recipes/recipes/czech-parish-baptism-entry-reading.md) | historical parish registers and editions | — | — | — | — | — |
| [czech-parish-byname-recovery](skills/genealogy-research-recipes/recipes/czech-parish-byname-recovery.md) | historical parish registers and editions | — | — | — | — | — |
| [czech-parish-death-entry-reading](skills/genealogy-research-recipes/recipes/czech-parish-death-entry-reading.md) | record catalogues and original images | — | — | — | — | — |
| [czech-protestant-funeral-notices](skills/genealogy-research-recipes/recipes/czech-protestant-funeral-notices.md) | public finding aids and source documents | — | — | — | — | — |
| [czolowski-manuscript-collection-recovery](skills/genealogy-research-recipes/recipes/czolowski-manuscript-collection-recovery.md) | public catalogues, guides and historical records | — | — | — | — | — |
| [dakota-war-removal-and-confinement-records](skills/genealogy-research-recipes/recipes/dakota-war-removal-and-confinement-records.md) | public finding aids and historical records | — | — | — | — | — |
| [danish-1864-casualty-and-captivity-records](skills/genealogy-research-recipes/recipes/danish-1864-casualty-and-captivity-records.md) | historical military catalogues and registers | — | — | third-party-tool | — | required |
| [danish-building-case-file-recovery](skills/genealogy-research-recipes/recipes/danish-building-case-file-recovery.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [danish-census-household-recovery](skills/genealogy-research-recipes/recipes/danish-census-household-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [danish-church-book-probate-recovery](skills/genealogy-research-recipes/recipes/danish-church-book-probate-recovery.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [danish-court-book-recovery](skills/genealogy-research-recipes/recipes/danish-court-book-recovery.md) | public court-book catalogues, images and historical jurisdiction maps | — | — | third-party-tool | — | required |
| [danish-crown-title-document-recovery](skills/genealogy-research-recipes/recipes/danish-crown-title-document-recovery.md) | public archive inventories and historical title extracts | — | — | — | — | — |
| [danish-fief-accounts-and-court-fines](skills/genealogy-research-recipes/recipes/danish-fief-accounts-and-court-fines.md) | public archival inventories and historical account entries | — | — | — | — | — |
| [danish-lutheran-clergy-office-recovery](skills/genealogy-research-recipes/recipes/danish-lutheran-clergy-office-recovery.md) | public archival inventories and historical parish reports | — | — | — | — | — |
| [danish-norwegian-feast-day-date-conversion](skills/genealogy-research-recipes/recipes/danish-norwegian-feast-day-date-conversion.md) | archival calendar guides and country-specific church calendars, published historical record editions and pre-1814 Danish parish registers | — | — | — | — | — |
| [danish-viborg-landsting-record-recovery](skills/genealogy-research-recipes/recipes/danish-viborg-landsting-record-recovery.md) | public archival finding aids and historical court books | — | — | — | — | — |
| [dar-ancestor-record-interpretation-and-correction](skills/genealogy-research-recipes/recipes/dar-ancestor-record-interpretation-and-correction.md) | DAR Genealogical Research System Ancestor records, DAR Genealogical Research System Descendants index, DAR Genealogical Research System Member records, DAR Library Catalog, FamilySearch Revolutionary War rolls | — | — | upload, request | contact | required |
| [darmstadt-municipal-record-recovery](skills/genealogy-research-recipes/recipes/darmstadt-municipal-record-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [declaration-signer-descendant-records](skills/genealogy-research-recipes/recipes/declaration-signer-descendant-records.md) | public historical catalogues and original images, Findmypast collection search and images | — | — | third-party-tool | — | required |
| [deed-content-relationship-clues](skills/genealogy-research-recipes/recipes/deed-content-relationship-clues.md) | record catalogues and original images | — | — | — | — | — |
| [deerfield-1704-household-loss-and-captivity](skills/genealogy-research-recipes/recipes/deerfield-1704-household-loss-and-captivity.md) | public source guides and historical records | — | — | — | — | — |
| [delpher-dutch-newspaper-search](skills/genealogy-research-recipes/recipes/delpher-dutch-newspaper-search.md) | public collections and documentation | — | — | — | — | — |
| [depeve-person-search-and-identity-review](skills/genealogy-research-recipes/recipes/depeve-person-search-and-identity-review.md) | depeve search and historical register images | — | — | third-party-tool | — | required |
| [descendancy-gap-worklist](skills/genealogy-research-recipes/recipes/descendancy-gap-worklist.md) | Puzzilla, FamilySearch, Ancestry, U.S. vital-record indexes | — | — | export, link, publish, third-party-tool | contact | required |
| [digi-vatlib-holdings-and-image-recovery](skills/genealogy-research-recipes/recipes/digi-vatlib-holdings-and-image-recovery.md) | public source guides and historical records | — | — | third-party-tool, link, request | — | required |
| [dna-cluster-surname-candidate-testing](skills/genealogy-research-recipes/recipes/dna-cluster-surname-candidate-testing.md) | — | — | — | — | — | — |
| [dna-comparison-controls](skills/genealogy-research-recipes/recipes/dna-comparison-controls.md) | — | — | — | export, third-party-tool, upload | — | required |
| [dna-match-outreach-staging](skills/genealogy-research-recipes/recipes/dna-match-outreach-staging.md) | — | — | — | export, link, publish, third-party-tool, upload | contact | required |
| [dnagedcom-local-gather-workflow](skills/genealogy-research-recipes/recipes/dnagedcom-local-gather-workflow.md) | DNAGedcom documentation and provider availability | — | — | third-party-tool | — | required |
| [dnapainter-practical-dna-workflows](skills/genealogy-research-recipes/recipes/dnapainter-practical-dna-workflows.md) | dna-painter | — | — | export, link, publish, third-party-tool, upload | — | required |
| [domesday-landholder-and-hastings-claims](skills/genealogy-research-recipes/recipes/domesday-landholder-and-hastings-claims.md) | record catalogues and original images | — | — | — | — | — |
| [domus-house-history-recovery](skills/genealogy-research-recipes/recipes/domus-house-history-recovery.md) | public building map, gazetteer and cadastral maps | — | — | — | — | — |
| [dortmund-urkataster-parcel-recovery](skills/genealogy-research-recipes/recipes/dortmund-urkataster-parcel-recovery.md) | Dortmund historical cadastral maps, source lists and finding aids | — | — | — | — | — |
| [dreyfus-affair-press-and-literary-accounts](skills/genealogy-research-recipes/recipes/dreyfus-affair-press-and-literary-accounts.md) | historical finding aids, newspapers and literary texts | — | — | third-party-tool | — | required |
| [dunmores-war-payroll-and-claims](skills/genealogy-research-recipes/recipes/dunmores-war-payroll-and-claims.md) | record catalogues and original images | — | — | — | — | — |
| [durham-home-guard-record-recovery](skills/genealogy-research-recipes/recipes/durham-home-guard-record-recovery.md) | record catalogues and original images | — | — | third-party-tool | — | required |
| [dutch-archival-transcription-recovery](skills/genealogy-research-recipes/recipes/dutch-archival-transcription-recovery.md) | public finding aids and historical records | — | — | — | — | — |
| [dutch-cabr-case-file-recovery](skills/genealogy-research-recipes/recipes/dutch-cabr-case-file-recovery.md) | Oorlog voor de Rechter name index and onsite full text, Nationaal Archief CABR finding aids | — | — | third-party-tool, request | — | required |
| [dutch-civil-church-record-recovery](skills/genealogy-research-recipes/recipes/dutch-civil-church-record-recovery.md) | record catalogues and original images | — | — | third-party-tool | — | required |
| [dutch-german-seasonal-migration](skills/genealogy-research-recipes/recipes/dutch-german-seasonal-migration.md) | record finding aids and transcriptions | — | — | — | — | — |
| [dutch-red-cross-german-civil-record-recovery](skills/genealogy-research-recipes/recipes/dutch-red-cross-german-civil-record-recovery.md) | public catalogues, reference works and historical records | — | — | request | — | required |
| [dutch-relinquishment-and-adoption-file-access](skills/genealogy-research-recipes/recipes/dutch-relinquishment-and-adoption-file-access.md) | public source guides and historical records | — | — | request | — | required |
| [dutch-voc-personnel-and-pay-books](skills/genealogy-research-recipes/recipes/dutch-voc-personnel-and-pay-books.md) | Nationaal Archief and Open Archives | — | — | third-party-tool | — | required |
| [dutch-wartime-property-sale-recovery](skills/genealogy-research-recipes/recipes/dutch-wartime-property-sale-recovery.md) | public finding aids and historical records | — | — | — | — | — |
| [early-germantown-record-recovery](skills/genealogy-research-recipes/recipes/early-germantown-record-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [early-latter-day-saint-book-of-covenants](skills/genealogy-research-recipes/recipes/early-latter-day-saint-book-of-covenants.md) | digitized Kirtland minutes and early editions | — | — | — | — | — |
| [early-latter-day-saint-membership-recovery](skills/genealogy-research-recipes/recipes/early-latter-day-saint-membership-recovery.md) | historical church membership compilations and editorial biographies | — | — | third-party-tool | — | required |
| [early-modern-english-letterforms](skills/genealogy-research-recipes/recipes/early-modern-english-letterforms.md) | images of historical manuscripts and print, period palaeography aids | — | — | — | — | — |
| [early-modern-french-letterforms](skills/genealogy-research-recipes/recipes/early-modern-french-letterforms.md) | manuscript images and paleography guides | — | — | — | — | — |
| [early-new-england-town-records](skills/genealogy-research-recipes/recipes/early-new-england-town-records.md) | record catalogues and original images | — | — | — | — | — |
| [early-ukrainian-newspaper-title-discovery](skills/genealogy-research-recipes/recipes/early-ukrainian-newspaper-title-discovery.md) | public historical and government sources | — | — | — | — | — |
| [east-belgian-wartime-death-dossiers](skills/genealogy-research-recipes/recipes/east-belgian-wartime-death-dossiers.md) | Belgian State Archives inventories and historical death records | — | — | request | — | required |
| [east-prussian-beekeeping-dues](skills/genealogy-research-recipes/recipes/east-prussian-beekeeping-dues.md) | public source guides and the relevant material | — | — | — | — | — |
| [eastern-european-historical-directory-recovery](skills/genealogy-research-recipes/recipes/eastern-european-historical-directory-recovery.md) | public finding aids, catalogues and historical record images | — | — | — | — | — |
| [eggsa-baptism-register-recovery](skills/genealogy-research-recipes/recipes/eggsa-baptism-register-recovery.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [elbe-portuguese-jewish-register-recovery](skills/genealogy-research-recipes/recipes/elbe-portuguese-jewish-register-recovery.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [elberfeld-family-cards-and-property-transfers](skills/genealogy-research-recipes/recipes/elberfeld-family-cards-and-property-transfers.md) | historical family cards and court-register images | — | — | — | — | — |
| [elephind-historical-newspaper-search](skills/genealogy-research-recipes/recipes/elephind-historical-newspaper-search.md) | catalogues and historical records | — | — | — | — | — |
| [elib-ukrainian-archive-reference-books](skills/genealogy-research-recipes/recipes/elib-ukrainian-archive-reference-books.md) | elib.nlu.org.ua | — | — | — | — | — |
| [emigrant-surgeon-journal-recovery](skills/genealogy-research-recipes/recipes/emigrant-surgeon-journal-recovery.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [england-wales-find-case-law-judgments](skills/genealogy-research-recipes/recipes/england-wales-find-case-law-judgments.md) | public source guides and the relevant material | — | — | — | — | — |
| [england-wales-gro-index-recovery](skills/genealogy-research-recipes/recipes/england-wales-gro-index-recovery.md) | record catalogues and original images | — | — | request, third-party-tool, link | — | required |
| [england-wales-historical-divorce-recovery](skills/genealogy-research-recipes/recipes/england-wales-historical-divorce-recovery.md) | historical divorce indexes and digitized case papers | — | — | third-party-tool | — | required |
| [england-wales-historical-electoral-register-recovery](skills/genealogy-research-recipes/recipes/england-wales-historical-electoral-register-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [england-wales-tithe-apportionment-recovery](skills/genealogy-research-recipes/recipes/england-wales-tithe-apportionment-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [english-chancery-equity-suit-recovery](skills/genealogy-research-recipes/recipes/english-chancery-equity-suit-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [english-common-law-child-criminal-capacity](skills/genealogy-research-recipes/recipes/english-common-law-child-criminal-capacity.md) | public source guides and historical records | — | — | — | — | — |
| [english-copyhold-and-leasehold-recovery](skills/genealogy-research-recipes/recipes/english-copyhold-and-leasehold-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [english-inquisitions-post-mortem-heir-recovery](skills/genealogy-research-recipes/recipes/english-inquisitions-post-mortem-heir-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [english-lease-and-release-deed-recovery](skills/genealogy-research-recipes/recipes/english-lease-and-release-deed-recovery.md) | University of Nottingham deed guide and English archival finding aids | — | — | — | — | — |
| [english-manorial-court-roll-reading](skills/genealogy-research-recipes/recipes/english-manorial-court-roll-reading.md) | public catalogues, guides and historical records | — | — | — | — | — |
| [english-nonregister-record-recovery](skills/genealogy-research-recipes/recipes/english-nonregister-record-recovery.md) | record catalogues and original images | — | — | third-party-tool | — | required |
| [enslavement-record-disclosure](skills/genealogy-research-recipes/recipes/enslavement-record-disclosure.md) | public catalogues, documentation and historical records | — | — | publish, upload, link | contact | required |
| [entre-rios-danube-swabian-resettlement](skills/genealogy-research-recipes/recipes/entre-rios-danube-swabian-resettlement.md) | Swiss Federal Archives, Swiss Social Archives and Arquivo Público do Estado de São Paulo | — | — | — | — | — |
| [estonian-byname-and-surname-recovery](skills/genealogy-research-recipes/recipes/estonian-byname-and-surname-recovery.md) | public catalogues, reference works and historical records | — | — | — | — | — |
| [estonian-manor-land-and-farm-records](skills/genealogy-research-recipes/recipes/estonian-manor-land-and-farm-records.md) | historical estate directories, land record catalogues and agricultural census images | — | — | — | — | — |
| [estonian-municipal-and-civil-status-records](skills/genealogy-research-recipes/recipes/estonian-municipal-and-civil-status-records.md) | Estonian archives catalogues, historical public records and finding aids | — | — | third-party-tool | — | required |
| [estonian-surname-and-household-recovery](skills/genealogy-research-recipes/recipes/estonian-surname-and-household-recovery.md) | Rahvusarhiiv VAU, AIS, Saaga and Onomastika, historical registers and tax lists, FamilySearch historical collections | — | — | request | — | required |
| [ethnicity-estimate-version-comparison](skills/genealogy-research-recipes/recipes/ethnicity-estimate-version-comparison.md) | — | — | — | export | — | required |
| [european-witchcraft-trial-record-recovery](skills/genealogy-research-recipes/recipes/european-witchcraft-trial-record-recovery.md) | court finding aids and historical court publications | — | — | — | — | — |
| [everything-local-genealogy-file-recovery](skills/genealogy-research-recipes/recipes/everything-local-genealogy-file-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [evidence-proof-judgment](skills/genealogy-research-recipes/recipes/evidence-proof-judgment.md) | — | — | — | request | — | required |
| [eye-color-genealogical-evidence](skills/genealogy-research-recipes/recipes/eye-color-genealogical-evidence.md) | public source guides and historical records | — | — | — | — | — |
| [facebook-memorial-profile-evidence](skills/genealogy-research-recipes/recipes/facebook-memorial-profile-evidence.md) | public documentation, catalogues and historical sources | — | — | — | — | — |
| [famgen-cross-portal-person-search](skills/genealogy-research-recipes/recipes/famgen-cross-portal-person-search.md) | historical finding aids and records | — | — | third-party-tool | — | required |
| [familio-locality-research](skills/genealogy-research-recipes/recipes/familio-locality-research.md) | familio, historical maps | — | — | link, publish | — | required |
| [familio-wartime-participant-map](skills/genealogy-research-recipes/recipes/familio-wartime-participant-map.md) | Familio participant map and help | — | — | publish, link | — | required |
| [family-archives-material-storage](skills/genealogy-research-recipes/recipes/family-archives-material-storage.md) | public catalogues, documentation and historical records | — | — | — | contact | required |
| [family-collection-intake-and-capture](skills/genealogy-research-recipes/recipes/family-collection-intake-and-capture.md) | record catalogues and original images | — | — | publish, upload, link, export, third-party-tool | contact | required |
| [family-history-guide-resource-routing](skills/genealogy-research-recipes/recipes/family-history-guide-resource-routing.md) | The Family History Guide | — | — | — | — | — |
| [family-interviews-and-oral-tradition](skills/genealogy-research-recipes/recipes/family-interviews-and-oral-tradition.md) | record catalogues and original images | — | — | export, link, publish, request, third-party-tool, upload | contact | required |
| [family-papers-and-bible-register-dating](skills/genealogy-research-recipes/recipes/family-papers-and-bible-register-dating.md) | record catalogues and original images | — | — | third-party-tool | contact | required |
| [family-photograph-attribution-and-dating](skills/genealogy-research-recipes/recipes/family-photograph-attribution-and-dating.md) | record catalogues and original images | inspect local image metadata, embedded previews and ZIP members, build and verify outgoing photo archives locally, check and render local camera-location maps | — | export, link, publish, third-party-tool | contact | required |
| [familysearch-genealogies-archive-removal](skills/genealogy-research-recipes/recipes/familysearch-genealogies-archive-removal.md) | public source guides and historical records | — | — | request, third-party-tool | — | required |
| [familysearch-practical-record-workflows](skills/genealogy-research-recipes/recipes/familysearch-practical-record-workflows.md) | familysearch | — | goldie-may | export, link, publish, third-party-tool, upload | contact | required |
| [familysearch-research-wiki-locality-routing](skills/genealogy-research-recipes/recipes/familysearch-research-wiki-locality-routing.md) | source guides, catalogues and the relevant record or session | — | — | — | — | — |
| [familysearch-user-tree-research-staging](skills/genealogy-research-recipes/recipes/familysearch-user-tree-research-staging.md) | FamilySearch User Trees and historical records | — | — | upload | — | required |
| [fan-club-record-audit](skills/genealogy-research-recipes/recipes/fan-club-record-audit.md) | public source guides and historical records | — | — | — | — | — |
| [filae-historical-record-search](skills/genealogy-research-recipes/recipes/filae-historical-record-search.md) | Filae search forms, source descriptions and historical images | — | — | third-party-tool | — | required |
| [find-a-grave-memorial-corrections](skills/genealogy-research-recipes/recipes/find-a-grave-memorial-corrections.md) | public catalogues, documentation and historical records | — | — | publish, request, link, upload | contact | required |
| [findmypast-member-tree-search](skills/genealogy-research-recipes/recipes/findmypast-member-tree-search.md) | Findmypast Tree Search and public help | — | — | third-party-tool | contact | required |
| [findmypast-us-catholic-baptism-search](skills/genealogy-research-recipes/recipes/findmypast-us-catholic-baptism-search.md) | Findmypast Catholic Heritage Archive and participating diocesan archives | — | — | third-party-tool | — | required |
| [finistere-genealogy-centre-record-routing](skills/genealogy-research-recipes/recipes/finistere-genealogy-centre-record-routing.md) | Centre Généalogique du Finistère, Archives départementales du Finistère | — | — | third-party-tool | — | required |
| [finland-astia-creator-and-material-search](skills/genealogy-research-recipes/recipes/finland-astia-creator-and-material-search.md) | public catalogues and historical record images | — | — | — | — | — |
| [finnish-astia-archival-image-recovery](skills/genealogy-research-recipes/recipes/finnish-astia-archival-image-recovery.md) | record catalogues and original images | — | — | third-party-tool | contact | required |
| [finnish-astia-archival-unit-recovery](skills/genealogy-research-recipes/recipes/finnish-astia-archival-unit-recovery.md) | Astia and Arkistojen Portti catalogues, public archival images | — | — | request | contact | required |
| [finnish-binding-fragment-recovery](skills/genealogy-research-recipes/recipes/finnish-binding-fragment-recovery.md) | historical book and fragment catalogues, images and published facsimiles | — | — | — | — | — |
| [finnish-city-census-household-recovery](skills/genealogy-research-recipes/recipes/finnish-city-census-household-recovery.md) | record catalogues and original images | — | — | request | — | required |
| [finnish-commemorative-plaque-evidence](skills/genealogy-research-recipes/recipes/finnish-commemorative-plaque-evidence.md) | public catalogues, reference works and historical records | — | — | — | — | — |
| [finnish-court-book-recovery](skills/genealogy-research-recipes/recipes/finnish-court-book-recovery.md) | catalogues and public historical records | — | — | export | — | required |
| [finnish-court-of-appeal-notice-recovery](skills/genealogy-research-recipes/recipes/finnish-court-of-appeal-notice-recovery.md) | historical newspaper notices, Finnish courtroom archives, historical poll-tax registers | — | — | — | — | — |
| [finnish-crown-farm-purchase-recovery](skills/genealogy-research-recipes/recipes/finnish-crown-farm-purchase-recovery.md) | public catalogues, reference works and historical records | — | — | request | — | required |
| [finnish-crown-prison-record-recovery](skills/genealogy-research-recipes/recipes/finnish-crown-prison-record-recovery.md) | public catalogues and historical records | — | — | — | — | — |
| [finnish-death-declaration-notice-recovery](skills/genealogy-research-recipes/recipes/finnish-death-declaration-notice-recovery.md) | public historical and government sources | — | — | — | — | — |
| [finnish-debt-imprisonment-records](skills/genealogy-research-recipes/recipes/finnish-debt-imprisonment-records.md) | public historical catalogues and original images | — | — | — | — | — |
| [finnish-diet-of-estates-record-recovery](skills/genealogy-research-recipes/recipes/finnish-diet-of-estates-record-recovery.md) | Parliament of Finland digitized volumes and indexes | — | — | — | — | — |
| [finnish-diocesan-circulars-and-observances](skills/genealogy-research-recipes/recipes/finnish-diocesan-circulars-and-observances.md) | catalogues and public historical records | — | — | — | — | — |
| [finnish-economic-society-award-records](skills/genealogy-research-recipes/recipes/finnish-economic-society-award-records.md) | Åbo Akademi’s Finnish Economic Society finding aids and digitized award papers | — | — | — | — | — |
| [finnish-factory-and-craft-listings](skills/genealogy-research-recipes/recipes/finnish-factory-and-craft-listings.md) | catalogues and public historical records | — | — | — | — | — |
| [finnish-farm-subdivision-record-recovery](skills/genealogy-research-recipes/recipes/finnish-farm-subdivision-record-recovery.md) | Finnish parish images and historical survey records | — | — | — | — | — |
| [finnish-farm-tenure-records](skills/genealogy-research-recipes/recipes/finnish-farm-tenure-records.md) | catalogues and public historical records | — | — | — | — | — |
| [finnish-fire-insurance-record-recovery](skills/genealogy-research-recipes/recipes/finnish-fire-insurance-record-recovery.md) | public archival finding aids, historical newspapers, policies, plans and payout reports | — | — | — | — | — |
| [finnish-folk-poetry-informant-recovery](skills/genealogy-research-recipes/recipes/finnish-folk-poetry-informant-recovery.md) | historical Finnish folk-poetry database and collector publications | — | — | — | — | — |
| [finnish-great-northern-war-refugee-recovery](skills/genealogy-research-recipes/recipes/finnish-great-northern-war-refugee-recovery.md) | public catalogues and historical records | — | — | third-party-tool | — | required |
| [finnish-henkikirja-record-recovery](skills/genealogy-research-recipes/recipes/finnish-henkikirja-record-recovery.md) | Finnish National Archives catalogues and historical register images, historical probate inventories, historical passport and naturalization records, MyHeritage’s 1920 Finnish population tax index | — | — | publish, third-party-tool | — | required |
| [finnish-henrik-book-ownership-recovery](skills/genealogy-research-recipes/recipes/finnish-henrik-book-ownership-recovery.md) | Finnish historical book ownership entries and source documents | — | — | third-party-tool | — | required |
| [finnish-heraldica-estate-ownership](skills/genealogy-research-recipes/recipes/finnish-heraldica-estate-ownership.md) | Europeana Heraldica and historical land and tax records | — | — | — | — | — |
| [finnish-heritage-agency-archive-recovery](skills/genealogy-research-recipes/recipes/finnish-heritage-agency-archive-recovery.md) | Finnish Heritage Agency archive hierarchy and public item descriptions | — | — | — | — | — |
| [finnish-historical-currency-conversion](skills/genealogy-research-recipes/recipes/finnish-historical-currency-conversion.md) | historical exchange-rate documentation and period records | — | — | — | — | — |
| [finnish-historical-newspaper-issue-recovery](skills/genealogy-research-recipes/recipes/finnish-historical-newspaper-issue-recovery.md) | public catalogues, reference works and historical records | — | — | third-party-tool | — | required |
| [finnish-historical-passport-recovery](skills/genealogy-research-recipes/recipes/finnish-historical-passport-recovery.md) | public catalogues, reference works and historical records | — | — | — | — | — |
| [finnish-historical-population-table-recovery](skills/genealogy-research-recipes/recipes/finnish-historical-population-table-recovery.md) | Statistics Finland historical statistical publications and guides, historical Finnish periodicals and bibliographies | — | — | — | — | — |
| [finnish-imperial-award-records](skills/genealogy-research-recipes/recipes/finnish-imperial-award-records.md) | historical record catalogues and images | — | — | third-party-tool | — | required |
| [finnish-imperial-observance-records](skills/genealogy-research-recipes/recipes/finnish-imperial-observance-records.md) | historical record catalogues and images | — | — | — | — | — |
| [finnish-imperial-observance-recovery](skills/genealogy-research-recipes/recipes/finnish-imperial-observance-recovery.md) | public catalogues and historical records | — | — | — | — | — |
| [finnish-literature-atlas-place-search](skills/genealogy-research-recipes/recipes/finnish-literature-atlas-place-search.md) | Suomalaisen kirjallisuuden atlas | — | — | — | — | — |
| [finnish-museum-find-catalogue-recovery](skills/genealogy-research-recipes/recipes/finnish-museum-find-catalogue-recovery.md) | public Finnish Heritage Agency object catalogues and accession lists | — | — | — | — | — |
| [finnish-newspaper-byline-attribution](skills/genealogy-research-recipes/recipes/finnish-newspaper-byline-attribution.md) | record catalogues and documentation | — | — | third-party-tool | — | required |
| [finnish-newspaper-correspondent-recovery](skills/genealogy-research-recipes/recipes/finnish-newspaper-correspondent-recovery.md) | historical record catalogues and original images | — | — | third-party-tool | — | required |
| [finnish-newspaper-reprints-and-serials](skills/genealogy-research-recipes/recipes/finnish-newspaper-reprints-and-serials.md) | public historical records and finding aids | — | — | third-party-tool | — | required |
| [finnish-newspaper-serial-recovery](skills/genealogy-research-recipes/recipes/finnish-newspaper-serial-recovery.md) | record catalogues and original images | — | — | third-party-tool | — | required |
| [finnish-online-news-version-recovery](skills/genealogy-research-recipes/recipes/finnish-online-news-version-recovery.md) | record catalogues and original images | — | — | publish, third-party-tool | — | required |
| [finnish-parish-circular-and-observance-recovery](skills/genealogy-research-recipes/recipes/finnish-parish-circular-and-observance-recovery.md) | catalogues and historical newspapers, printed and archival circulars | — | — | — | — | — |
| [finnish-parish-clergy-appointment-recovery](skills/genealogy-research-recipes/recipes/finnish-parish-clergy-appointment-recovery.md) | newspaper issues and cathedral chapter finding aids | — | — | — | — | — |
| [finnish-parish-residence-and-moves](skills/genealogy-research-recipes/recipes/finnish-parish-residence-and-moves.md) | record catalogues and original images | — | — | third-party-tool | — | required |
| [finnish-prison-custody-records](skills/genealogy-research-recipes/recipes/finnish-prison-custody-records.md) | catalogues and public historical records | — | — | — | — | — |
| [finnish-provincial-luxury-tax-records](skills/genealogy-research-recipes/recipes/finnish-provincial-luxury-tax-records.md) | historical provincial account catalogues and images | — | — | — | — | — |
| [finnish-provincial-notice-recovery](skills/genealogy-research-recipes/recipes/finnish-provincial-notice-recovery.md) | public catalogues and historical records | — | — | request | — | required |
| [finnish-pseudonymous-author-recovery](skills/genealogy-research-recipes/recipes/finnish-pseudonymous-author-recovery.md) | historical record catalogues and images | — | — | third-party-tool | — | required |
| [finnish-railway-appointment-recovery](skills/genealogy-research-recipes/recipes/finnish-railway-appointment-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [finnish-royal-marriage-permission-recovery](skills/genealogy-research-recipes/recipes/finnish-royal-marriage-permission-recovery.md) | catalogues and historical records | — | — | — | — | — |
| [finnish-sailors-house-record-recovery](skills/genealogy-research-recipes/recipes/finnish-sailors-house-record-recovery.md) | public catalogues and historical records | — | — | — | — | — |
| [finnish-translocalis-local-letter-recovery](skills/genealogy-research-recipes/recipes/finnish-translocalis-local-letter-recovery.md) | Digi clippings, article directory and historical newspaper issues, published pseudonym indexes | — | — | — | — | — |
| [first-world-war-a-street-near-you](skills/genealogy-research-recipes/recipes/first-world-war-a-street-near-you.md) | public finding aids and historical records | — | — | — | — | — |
| [florentine-catasto-household-recovery](skills/genealogy-research-recipes/recipes/florentine-catasto-household-recovery.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [florida-spanish-land-grant-claims](skills/genealogy-research-recipes/recipes/florida-spanish-land-grant-claims.md) | public catalogues and historical record images | — | — | — | — | — |
| [fords-theatre-cast-and-crew-recovery](skills/genealogy-research-recipes/recipes/fords-theatre-cast-and-crew-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [foreign-official-gazette-issue-recovery](skills/genealogy-research-recipes/recipes/foreign-official-gazette-issue-recovery.md) | Law Library of Congress Foreign Legal Gazettes Guide and catalogue | — | — | — | — | — |
| [fort-monroe-civilian-record-recovery](skills/genealogy-research-recipes/recipes/fort-monroe-civilian-record-recovery.md) | historical directories, newspapers, census schedules and maps | — | — | — | — | — |
| [france-pre-1914-military-hospital-records](skills/genealogy-research-recipes/recipes/france-pre-1914-military-hospital-records.md) | historical hospital and military archive finding aids | — | — | — | — | — |
| [frankenthal-french-period-record-recovery](skills/genealogy-research-recipes/recipes/frankenthal-french-period-record-recovery.md) | municipal archival finding aids | — | — | — | — | — |
| [french-ancien-regime-napoleonic-troop-registers](skills/genealogy-research-recipes/recipes/french-ancien-regime-napoleonic-troop-registers.md) | Mémoire des hommes and Service historique de la Défense finding aids, Geneawiki | — | — | — | — | — |
| [french-belgian-civil-act-extraction](skills/genealogy-research-recipes/recipes/french-belgian-civil-act-extraction.md) | record catalogues and original images | — | — | third-party-tool | — | required |
| [french-canadian-register-recovery](skills/genealogy-research-recipes/recipes/french-canadian-register-recovery.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [french-departmental-record-routing](skills/genealogy-research-recipes/recipes/french-departmental-record-routing.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [french-maritime-registration-and-crew](skills/genealogy-research-recipes/recipes/french-maritime-registration-and-crew.md) | record catalogues and original images | — | — | — | — | — |
| [french-navy-operations-and-personnel](skills/genealogy-research-recipes/recipes/french-navy-operations-and-personnel.md) | record catalogues and original images | — | — | — | — | — |
| [french-official-gazette-notice-recovery](skills/genealogy-research-recipes/recipes/french-official-gazette-notice-recovery.md) | public catalogues, guides and historical records | — | — | third-party-tool | — | required |
| [french-seigneurial-rent-and-tenant-evidence](skills/genealogy-research-recipes/recipes/french-seigneurial-rent-and-tenant-evidence.md) | public source guides and the relevant material | — | — | — | — | — |
| [french-succession-and-absence-tables](skills/genealogy-research-recipes/recipes/french-succession-and-absence-tables.md) | record catalogues and original images | — | — | — | — | — |
| [fribourg-otolandana-notarial-act-recovery](skills/genealogy-research-recipes/recipes/fribourg-otolandana-notarial-act-recovery.md) | public catalogues, guides and historical records | — | — | — | — | — |
| [ftdna-collection-kit-return](skills/genealogy-research-recipes/recipes/ftdna-collection-kit-return.md) | public finding aids and source documents | — | — | request | contact | required |
| [ftdna-practical-dna-workflows](skills/genealogy-research-recipes/recipes/ftdna-practical-dna-workflows.md) | familytreedna, myheritage, wikitree, ancestry | — | — | export, link, publish, upload, third-party-tool | contact | required |
| [ftm-research-workflows](skills/genealogy-research-recipes/recipes/ftm-research-workflows.md) | familytreemaker, ancestry, familysearch | — | — | link, publish, upload | contact | required |
| [funeral-guest-register-evidence](skills/genealogy-research-recipes/recipes/funeral-guest-register-evidence.md) | public source guides and historical records | — | — | — | — | — |
| [galicia-bukovina-habsburg-record-routing](skills/genealogy-research-recipes/recipes/galicia-bukovina-habsburg-record-routing.md) | record catalogues and original images | — | — | request | contact | required |
| [galician-civil-official-personnel-recovery](skills/genealogy-research-recipes/recipes/galician-civil-official-personnel-recovery.md) | public catalogues, guides and historical records | — | — | — | — | — |
| [galician-permanent-cadastre-parcel-recovery](skills/genealogy-research-recipes/recipes/galician-permanent-cadastre-parcel-recovery.md) | public catalogues, guides and historical records | — | — | — | — | — |
| [gedbas-genonline-source-recovery](skills/genealogy-research-recipes/recipes/gedbas-genonline-source-recovery.md) | GEDBAS and public webtrees pages | — | — | third-party-tool | — | required |
| [gedcom-research-export](skills/genealogy-research-recipes/recipes/gedcom-research-export.md) | Familio profile verification, Familio GEDCOM help and locality directory, WikiTree profile comparison | — | — | export, upload, link, third-party-tool, publish, request | contact | required |
| [gedmatch-practical-dna-workflows](skills/genealogy-research-recipes/recipes/gedmatch-practical-dna-workflows.md) | gedmatch | — | — | export, link, third-party-tool, upload | contact | required |
| [gedminer-census-gap-audit](skills/genealogy-research-recipes/recipes/gedminer-census-gap-audit.md) | public source guides and historical records | — | — | third-party-tool, export | — | required |
| [geneabank-french-association-transcription-search](skills/genealogy-research-recipes/recipes/geneabank-french-association-transcription-search.md) | association directories, transcription inventories and historical registers | — | — | third-party-tool, request | — | required |
| [genealogical-map-layering-in-qgis](skills/genealogy-research-recipes/recipes/genealogical-map-layering-in-qgis.md) | public finding aids and historical records | — | — | export | — | required |
| [genealogical-numbering-systems](skills/genealogy-research-recipes/recipes/genealogical-numbering-systems.md) | — | — | — | — | — | — |
| [genealogy-standards-audit](skills/genealogy-research-recipes/recipes/genealogy-standards-audit.md) | — | — | — | — | — | — |
| [geneanet-ancestry-and-descendancy-charts](skills/genealogy-research-recipes/recipes/geneanet-ancestry-and-descendancy-charts.md) | Geneanet chart documentation | — | — | export | — | required |
| [geneanet-geographic-search](skills/genealogy-research-recipes/recipes/geneanet-geographic-search.md) | Geneanet search and help | — | — | third-party-tool | — | required |
| [geneanet-historical-occupation-research](skills/genealogy-research-recipes/recipes/geneanet-historical-occupation-research.md) | Geneanet occupation glossary, search and help | — | — | third-party-tool | — | required |
| [geneanet-legion-d-honneur-dossier-recovery](skills/genealogy-research-recipes/recipes/geneanet-legion-d-honneur-dossier-recovery.md) | public platform documentation | — | — | third-party-tool | — | required |
| [geneanet-lifespan-and-living-status-audit](skills/genealogy-research-recipes/recipes/geneanet-lifespan-and-living-status-audit.md) | Geneanet’s tree statistics documentation and public historical sources | — | — | — | — | — |
| [geneanet-posthumous-tree-visibility](skills/genealogy-research-recipes/recipes/geneanet-posthumous-tree-visibility.md) | Geneanet Help and public tree notices | — | — | third-party-tool | — | required |
| [geneanet-research-follow-up](skills/genealogy-research-recipes/recipes/geneanet-research-follow-up.md) | geneanet | — | — | publish | — | required |
| [genetic-affairs-autokinship-and-autolineage](skills/genealogy-research-recipes/recipes/genetic-affairs-autokinship-and-autolineage.md) | Genetic Affairs documentation | — | — | third-party-tool, export, link | — | required |
| [genetic-affairs-autotree-report-reading](skills/genealogy-research-recipes/recipes/genetic-affairs-autotree-report-reading.md) | Genetic Affairs AutoTree documentation | — | — | third-party-tool | — | required |
| [geni-practical-research-workflows](skills/genealogy-research-recipes/recipes/geni-practical-research-workflows.md) | geni | — | — | export, publish, third-party-tool, upload | contact | required |
| [gensmarts-research-suggestion-triage](skills/genealogy-research-recipes/recipes/gensmarts-research-suggestion-triage.md) | public documentation, catalogues and historical sources | — | — | export, third-party-tool | — | required |
| [georgia-texas-state-land-grant-recovery](skills/genealogy-research-recipes/recipes/georgia-texas-state-land-grant-recovery.md) | state archive and land office pages, databases and file images, publisher’s county map catalogue | — | — | — | — | — |
| [georgia-vital-record-access-and-copies](skills/genealogy-research-recipes/recipes/georgia-vital-record-access-and-copies.md) | Georgia Archives and Georgia vital-record statutes and rules, MyHeritage, FamilySearch | — | — | request, third-party-tool | — | required |
| [gephi-dna-shared-match-graphs](skills/genealogy-research-recipes/recipes/gephi-dna-shared-match-graphs.md) | Gephi Desktop documentation | — | — | third-party-tool | — | required |
| [german-adoption-birth-register-access](skills/genealogy-research-recipes/recipes/german-adoption-birth-register-access.md) | Federal German legislation, BAFzA public guidance | — | — | request | — | required |
| [german-allgemeiner-polizei-anzeiger-recovery](skills/genealogy-research-recipes/recipes/german-allgemeiner-polizei-anzeiger-recovery.md) | historical police notices and their finding aids | — | — | third-party-tool | — | required |
| [german-church-register-date-reading](skills/genealogy-research-recipes/recipes/german-church-register-date-reading.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [german-citizenship-restitution-evidence](skills/genealogy-research-recipes/recipes/german-citizenship-restitution-evidence.md) | public finding aids and source documents | — | — | — | — | — |
| [german-commercial-and-association-registers](skills/genealogy-research-recipes/recipes/german-commercial-and-association-registers.md) | German register guidance and public historical register extracts | — | — | third-party-tool | — | required |
| [german-compensation-file-recovery](skills/genealogy-research-recipes/recipes/german-compensation-file-recovery.md) | record catalogues and original images | — | — | request, third-party-tool | contact | required |
| [german-emigrant-origin-sources](skills/genealogy-research-recipes/recipes/german-emigrant-origin-sources.md) | record catalogues and original images | — | — | third-party-tool | contact | required |
| [german-empire-millionaire-yearbook-recovery](skills/genealogy-research-recipes/recipes/german-empire-millionaire-yearbook-recovery.md) | Rudolf Martin yearbook catalogues and Stadt – Raum – Geschichte research maps | — | — | — | — | — |
| [german-farm-status-designations](skills/genealogy-research-recipes/recipes/german-farm-status-designations.md) | historical legal dictionaries and regional references for farm status | — | — | — | — | — |
| [german-historical-newspaper-portal-recovery](skills/genealogy-research-recipes/recipes/german-historical-newspaper-portal-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [german-jewish-surname-adoption-records](skills/genealogy-research-recipes/recipes/german-jewish-surname-adoption-records.md) | JewishGen, archive guides and historical name registers | — | — | third-party-tool | — | required |
| [german-local-census-registration-recovery](skills/genealogy-research-recipes/recipes/german-local-census-registration-recovery.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [german-local-persecution-memorials](skills/genealogy-research-recipes/recipes/german-local-persecution-memorials.md) | record catalogues and original images | — | — | — | — | — |
| [german-lutheran-confirmation-register-recovery](skills/genealogy-research-recipes/recipes/german-lutheran-confirmation-register-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [german-military-record-period-routing](skills/genealogy-research-recipes/recipes/german-military-record-period-routing.md) | record catalogues and original images | filter the downloaded CompGen casualty-list data | — | request, third-party-tool | — | required |
| [german-nazi-forced-labour-site-recovery](skills/genealogy-research-recipes/recipes/german-nazi-forced-labour-site-recovery.md) | forced-labour site maps and public archival finding aids | — | — | — | — | — |
| [german-nobility-handbook-recovery](skills/genealogy-research-recipes/recipes/german-nobility-handbook-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [german-official-gazette-notice-search](skills/genealogy-research-recipes/recipes/german-official-gazette-notice-search.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [german-ortsfamilienbuch-coverage-audit](skills/genealogy-research-recipes/recipes/german-ortsfamilienbuch-coverage-audit.md) | public catalogues, guides and historical records | — | — | request | contact | required |
| [german-postwar-family-tracing-records](skills/genealogy-research-recipes/recipes/german-postwar-family-tracing-records.md) | DRK tracing collection descriptions, Bundesarchiv finding aids and access instructions, historical newspaper finding aids | — | — | request | — | required |
| [german-printed-marriage-register-indexes](skills/genealogy-research-recipes/recipes/german-printed-marriage-register-indexes.md) | DoGaJA Generalregister, German bibliographic catalogues | — | — | — | — | — |
| [german-register-image-recovery](skills/genealogy-research-recipes/recipes/german-register-image-recovery.md) | record catalogues and original images | — | — | request, third-party-tool, export | contact | required |
| [german-reich-consular-register-recovery](skills/genealogy-research-recipes/recipes/german-reich-consular-register-recovery.md) | Politisches Archiv des Auswärtigen Amts, invenio | — | — | — | contact | required |
| [german-teacher-calendar-recovery](skills/genealogy-research-recipes/recipes/german-teacher-calendar-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [german-world-war-family-death-notifications](skills/genealogy-research-recipes/recipes/german-world-war-family-death-notifications.md) | public historical and government sources | — | — | — | — | — |
| [gnd-person-place-authority-research](skills/genealogy-research-recipes/recipes/gnd-person-place-authority-research.md) | public catalogues, guides and historical records | — | — | — | — | — |
| [goldie-may-subway-map-audit](skills/genealogy-research-recipes/recipes/goldie-may-subway-map-audit.md) | public source guides and historical records | — | Goldie May browser extension | third-party-tool, publish | — | required |
| [google-my-maps-genealogy-events](skills/genealogy-research-recipes/recipes/google-my-maps-genealogy-events.md) | public source guides and historical records | — | — | publish, upload, link | — | required |
| [gov-church-and-parish-verification](skills/genealogy-research-recipes/recipes/gov-church-and-parish-verification.md) | public gazetteers, church directories, maps and aerial imagery | — | — | — | — | — |
| [gramps-web-family-archive](skills/genealogy-research-recipes/recipes/gramps-web-family-archive.md) | public source guides and the relevant material | — | — | upload, link, publish | — | required |
| [grandma-mennonite-profile-recovery](skills/genealogy-research-recipes/recipes/grandma-mennonite-profile-recovery.md) | public documentation and historical records | — | — | third-party-tool | — | required |
| [great-miami-hurricane-family-records](skills/genealogy-research-recipes/recipes/great-miami-hurricane-family-records.md) | record catalogues and original images | — | — | — | — | — |
| [greenland-church-register-recovery](skills/genealogy-research-recipes/recipes/greenland-church-register-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [griesbach-schuldbrief-recovery](skills/genealogy-research-recipes/recipes/griesbach-schuldbrief-recovery.md) | Griesbach court books, regests and finding aids | — | — | — | — | — |
| [guernsey-occupation-and-evacuee-records](skills/genealogy-research-recipes/recipes/guernsey-occupation-and-evacuee-records.md) | public source guides and the relevant material | — | — | third-party-tool | — | required |
| [guernsey-priaulx-newspaper-issue-recovery](skills/genealogy-research-recipes/recipes/guernsey-priaulx-newspaper-issue-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [guild-one-name-study-recovery](skills/genealogy-research-recipes/recipes/guild-one-name-study-recovery.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [haitian-historical-record-recovery](skills/genealogy-research-recipes/recipes/haitian-historical-record-recovery.md) | record catalogues and original images | — | — | third-party-tool | — | required |
| [halifax-explosion-family-record-recovery](skills/genealogy-research-recipes/recipes/halifax-explosion-family-record-recovery.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [hamburg-portuguese-jewish-minutes-recovery](skills/genealogy-research-recipes/recipes/hamburg-portuguese-jewish-minutes-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [hamm-charter-and-protection-record-recovery](skills/genealogy-research-recipes/recipes/hamm-charter-and-protection-record-recovery.md) | HammWiki and public historical archive catalogues | — | — | — | — | — |
| [hapi-dna-parent-side-detection](skills/genealogy-research-recipes/recipes/hapi-dna-parent-side-detection.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [hebrew-gravestone-inscription-reading](skills/genealogy-research-recipes/recipes/hebrew-gravestone-inscription-reading.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [hebrewbooks-search-recovery](skills/genealogy-research-recipes/recipes/hebrewbooks-search-recovery.md) | hebrewbooks | curl for a public page PDF | — | — | — | — |
| [helsinki-bicycle-register-recovery](skills/genealogy-research-recipes/recipes/helsinki-bicycle-register-recovery.md) | National Archives of Finland finding aids and Helsinki statistical yearbooks | — | — | — | — | — |
| [helsinki-historical-population-counts](skills/genealogy-research-recipes/recipes/helsinki-historical-population-counts.md) | historical city yearbooks, census reports and statistical metadata | — | — | — | — | — |
| [helsinki-household-record-recovery](skills/genealogy-research-recipes/recipes/helsinki-household-record-recovery.md) | historical parish volumes, tax rolls, property records, newspapers and archive guides | — | — | — | — | — |
| [helsinki-magistrate-and-court-record-recovery](skills/genealogy-research-recipes/recipes/helsinki-magistrate-and-court-record-recovery.md) | Helsinki City Archives finding aids, digitized minutes and historical newspapers | — | — | — | — | — |
| [helsinki-property-record-recovery](skills/genealogy-research-recipes/recipes/helsinki-property-record-recovery.md) | historical property cards, municipal records, newspaper issues and photographs | — | — | — | — | — |
| [helsinki-state-income-tax-records](skills/genealogy-research-recipes/recipes/helsinki-state-income-tax-records.md) | historical Finnish tax publications and archival finding aids | — | — | — | — | — |
| [heraldic-arms-bearer-attribution](skills/genealogy-research-recipes/recipes/heraldic-arms-bearer-attribution.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [heraldic-arms-bearer-recovery](skills/genealogy-research-recipes/recipes/heraldic-arms-bearer-recovery.md) | public catalogues, reference works and historical records | — | — | — | — | — |
| [heraldic-blazon-reading](skills/genealogy-research-recipes/recipes/heraldic-blazon-reading.md) | public source guides and historical records | — | — | — | — | — |
| [herford-kerkerbuecher-recovery](skills/genealogy-research-recipes/recipes/herford-kerkerbuecher-recovery.md) | public catalogues, guides and historical records | — | — | — | — | — |
| [heritagequest-online-collection-search](skills/genealogy-research-recipes/recipes/heritagequest-online-collection-search.md) | public source guides and historical records | — | — | third-party-tool | contact | required |
| [heritagequest-online-texshare-access](skills/genealogy-research-recipes/recipes/heritagequest-online-texshare-access.md) | public source guides and historical records | — | — | — | — | — |
| [highland-and-island-emigration-society-records](skills/genealogy-research-recipes/recipes/highland-and-island-emigration-society-records.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [hispanic-catholic-register-recovery](skills/genealogy-research-recipes/recipes/hispanic-catholic-register-recovery.md) | record catalogues and original images | — | — | third-party-tool, request | — | required |
| [historic-hungary-record-routing](skills/genealogy-research-recipes/recipes/historic-hungary-record-routing.md) | record catalogues and original images | — | — | third-party-tool | — | required |
| [historical-finnish-vocabulary-lookup](skills/genealogy-research-recipes/recipes/historical-finnish-vocabulary-lookup.md) | public catalogues, documentation and historical records | — | — | — | — | — |
| [historical-given-name-statistics](skills/genealogy-research-recipes/recipes/historical-given-name-statistics.md) | public official statistics and published name tables | — | — | — | — | — |
| [historical-hair-specimen-attribution](skills/genealogy-research-recipes/recipes/historical-hair-specimen-attribution.md) | public catalogues and documentation | — | — | — | — | — |
| [historical-map-record-recovery](skills/genealogy-research-recipes/recipes/historical-map-record-recovery.md) | record catalogues and original images | — | — | third-party-tool, export, request | contact | required |
| [historical-motor-vehicle-register-recovery](skills/genealogy-research-recipes/recipes/historical-motor-vehicle-register-recovery.md) | public source guides and the relevant material | — | — | — | — | — |
| [historical-newspaper-section-search](skills/genealogy-research-recipes/recipes/historical-newspaper-section-search.md) | public catalogues, documentation and historical records | — | — | — | — | — |
| [historical-photo-photoshop-repair-check](skills/genealogy-research-recipes/recipes/historical-photo-photoshop-repair-check.md) | Adobe Photoshop Help | — | — | — | — | — |
| [historical-photo-xmp-portability](skills/genealogy-research-recipes/recipes/historical-photo-xmp-portability.md) | public documentation, catalogues and historical sources | — | — | — | — | — |
| [historical-place-name-resolution](skills/genealogy-research-recipes/recipes/historical-place-name-resolution.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [historical-postcard-issue-and-copy](skills/genealogy-research-recipes/recipes/historical-postcard-issue-and-copy.md) | public source guides and historical records | — | — | third-party-tool | contact | required |
| [historical-signature-evidence](skills/genealogy-research-recipes/recipes/historical-signature-evidence.md) | public finding aids and source documents | — | — | — | — | — |
| [historical-spanish-name-and-word-forms](skills/genealogy-research-recipes/recipes/historical-spanish-name-and-word-forms.md) | historical Spanish manuscript images and transcription guides | — | — | — | — | — |
| [historical-streetscape-photo-identification](skills/genealogy-research-recipes/recipes/historical-streetscape-photo-identification.md) | public historical records and finding aids, public gazetteers and elevation data | geodesic calculations, terrain profiles and viewshed maps | — | third-party-tool, publish | contact | required |
| [historical-us-death-certificate-codes](skills/genealogy-research-recipes/recipes/historical-us-death-certificate-codes.md) | public source guides and historical records | — | — | — | — | — |
| [historical-valentine-evidence](skills/genealogy-research-recipes/recipes/historical-valentine-evidence.md) | public source guides and historical records | — | — | — | — | — |
| [holocaust-register-and-survivor-list-recovery](skills/genealogy-research-recipes/recipes/holocaust-register-and-survivor-list-recovery.md) | record catalogues and original images | — | — | third-party-tool, request | contact | required |
| [holocaust-testimony-source-interpretation](skills/genealogy-research-recipes/recipes/holocaust-testimony-source-interpretation.md) | record catalogues and original images | — | — | request, third-party-tool, publish | contact | required |
| [human-lineage-profile-and-relationship-search](skills/genealogy-research-recipes/recipes/human-lineage-profile-and-relationship-search.md) | public platform documentation | — | — | third-party-tool | — | required |
| [hungarian-citizenship-transmission-evidence](skills/genealogy-research-recipes/recipes/hungarian-citizenship-transmission-evidence.md) | public finding aids and source documents | — | — | — | — | — |
| [iberian-converso-inquisition-research](skills/genealogy-research-recipes/recipes/iberian-converso-inquisition-research.md) | historical parish registers and Inquisition finding aids, published Inquisition records | — | — | — | — | — |
| [icapgen-four-generation-project-screening](skills/genealogy-research-recipes/recipes/icapgen-four-generation-project-screening.md) | public finding aids and historical records | — | — | third-party-tool | — | required |
| [ilfov-civil-register-recovery](skills/genealogy-research-recipes/recipes/ilfov-civil-register-recovery.md) | public catalogues, documentation and historical records | — | — | — | — | — |
| [illegitimacy-record-recovery](skills/genealogy-research-recipes/recipes/illegitimacy-record-recovery.md) | record catalogues and original images | — | — | request | contact | required |
| [immigrant-congregation-origin-records](skills/genealogy-research-recipes/recipes/immigrant-congregation-origin-records.md) | record catalogues and original images | — | — | request | — | required |
| [imperial-siberian-exile-list-recovery](skills/genealogy-research-recipes/recipes/imperial-siberian-exile-list-recovery.md) | imperial exile inventories and historical administrative records | — | — | — | — | — |
| [india-great-famine-household-record-recovery](skills/genealogy-research-recipes/recipes/india-great-famine-household-record-recovery.md) | source guides, catalogues and the relevant record or session | — | — | — | — | — |
| [indian-community-register-recovery](skills/genealogy-research-recipes/recipes/indian-community-register-recovery.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [indian-territory-marriage-record-recovery](skills/genealogy-research-recipes/recipes/indian-territory-marriage-record-recovery.md) | Oklahoma Historical Society territorial marriage guides and historical register images | — | — | — | — | — |
| [indiana-adoption-record-recovery](skills/genealogy-research-recipes/recipes/indiana-adoption-record-recovery.md) | record catalogues and original images | — | — | request | — | required |
| [industrial-removal-office-record-recovery](skills/genealogy-research-recipes/recipes/industrial-removal-office-record-recovery.md) | public source guides and historical records, Ancestry Industrial Removal Office records (account) | — | — | — | — | — |
| [institutional-patient-record-recovery](skills/genealogy-research-recipes/recipes/institutional-patient-record-recovery.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [intercountry-adoption-record-discrepancies](skills/genealogy-research-recipes/recipes/intercountry-adoption-record-discrepancies.md) | source guides, catalogues and the relevant record or session | — | — | request, upload | contact | required |
| [interpreting-ancestry-composition-estimates](skills/genealogy-research-recipes/recipes/interpreting-ancestry-composition-estimates.md) | ethnicity-estimate help pages and published method papers, the tester's own estimate and match list | — | — | upload, third-party-tool | contact | required |
| [irish-1766-religious-census-recovery](skills/genealogy-research-recipes/recipes/irish-1766-religious-census-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [irish-1901-1911-census-returns](skills/genealogy-research-recipes/recipes/irish-1901-1911-census-returns.md) | record catalogues and original images | — | — | third-party-tool | — | required |
| [irish-army-census-and-barracks-handover](skills/genealogy-research-recipes/recipes/irish-army-census-and-barracks-handover.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [irish-catholic-parish-image-recovery](skills/genealogy-research-recipes/recipes/irish-catholic-parish-image-recovery.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [irish-chief-secretary-registered-papers](skills/genealogy-research-recipes/recipes/irish-chief-secretary-registered-papers.md) | Irish National Archives collection descriptions and finding aids | — | — | third-party-tool, request | — | required |
| [irish-civil-registration-jurisdiction-recovery](skills/genealogy-research-recipes/recipes/irish-civil-registration-jurisdiction-recovery.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [irish-coastguard-service-record-recovery](skills/genealogy-research-recipes/recipes/irish-coastguard-service-record-recovery.md) | historical station registers and maps | — | — | third-party-tool | — | required |
| [irish-defence-forces-personnel-file-recovery](skills/genealogy-research-recipes/recipes/irish-defence-forces-personnel-file-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [irish-emigrant-origin-locality](skills/genealogy-research-recipes/recipes/irish-emigrant-origin-locality.md) | record catalogues and original images | — | — | third-party-tool | contact | required |
| [irish-famine-relief-record-recovery](skills/genealogy-research-recipes/recipes/irish-famine-relief-record-recovery.md) | historical record catalogues and images | — | — | — | — | — |
| [irish-foreign-birth-registration-document-chain](skills/genealogy-research-recipes/recipes/irish-foreign-birth-registration-document-chain.md) | Irish government eligibility guidance and Foreign Birth Registration checklists | — | — | request, third-party-tool | contact | required |
| [irish-huguenot-register-recovery](skills/genealogy-research-recipes/recipes/irish-huguenot-register-recovery.md) | published register catalogues, archive finding aids and digitized editions | — | — | — | — | — |
| [irish-land-valuation-occupancy-series](skills/genealogy-research-recipes/recipes/irish-land-valuation-occupancy-series.md) | record catalogues and original images | — | — | — | — | — |
| [irish-local-authority-and-library-records](skills/genealogy-research-recipes/recipes/irish-local-authority-and-library-records.md) | local authority archival descriptions, library catalogues and historical editions | — | — | third-party-tool | contact | required |
| [irish-military-archives-service-evidence](skills/genealogy-research-recipes/recipes/irish-military-archives-service-evidence.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [irish-petty-sessions-and-dog-licences](skills/genealogy-research-recipes/recipes/irish-petty-sessions-and-dog-licences.md) | historical record catalogues and images | — | — | — | — | — |
| [irish-probate-and-deed-recovery](skills/genealogy-research-recipes/recipes/irish-probate-and-deed-recovery.md) | record catalogues and original images | — | — | third-party-tool | — | required |
| [irish-revolutionary-pension-and-medal-file-recovery](skills/genealogy-research-recipes/recipes/irish-revolutionary-pension-and-medal-file-recovery.md) | public source guides and historical records | — | — | third-party-tool, request | — | required |
| [irish-schools-folklore-informant-recovery](skills/genealogy-research-recipes/recipes/irish-schools-folklore-informant-recovery.md) | public finding aids, catalogues and historical record images | — | — | third-party-tool | — | required |
| [irish-surname-rendering-recovery](skills/genealogy-research-recipes/recipes/irish-surname-rendering-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [israel-aliyah-soviet-document-chain](skills/genealogy-research-recipes/recipes/israel-aliyah-soviet-document-chain.md) | public Nativ and consular document checklists | — | — | — | — | — |
| [israel-immigration-list-research](skills/genealogy-research-recipes/recipes/israel-immigration-list-research.md) | MyHeritage collection search and list scans, IGRA database descriptions and The National Archives catalogue | — | — | — | — | required |
| [italian-chamber-of-commerce-business-records](skills/genealogy-research-recipes/recipes/italian-chamber-of-commerce-business-records.md) | historical Chamber of Commerce inventories and records | — | — | — | — | — |
| [italian-emigrant-proxy-marriage-recovery](skills/genealogy-research-recipes/recipes/italian-emigrant-proxy-marriage-recovery.md) | historical record catalogues and images | — | — | — | — | — |
| [italian-foundling-intake-record-recovery](skills/genealogy-research-recipes/recipes/italian-foundling-intake-record-recovery.md) | public finding aids and historical records | — | — | — | — | — |
| [italian-historical-cadastre-recovery](skills/genealogy-research-recipes/recipes/italian-historical-cadastre-recovery.md) | historical record catalogues and images | — | — | — | — | — |
| [italian-military-identification-tag-recovery](skills/genealogy-research-recipes/recipes/italian-military-identification-tag-recovery.md) | Museum object records and historical military finding aids and registers | — | — | — | — | — |
| [italian-military-internee-record-recovery](skills/genealogy-research-recipes/recipes/italian-military-internee-record-recovery.md) | historical record catalogues and images | — | — | request | — | required |
| [italian-nominative-census-household-recovery](skills/genealogy-research-recipes/recipes/italian-nominative-census-household-recovery.md) | census chronology and municipal archival inventories | — | — | request | — | required |
| [italian-royal-marriage-dispensation-recovery](skills/genealogy-research-recipes/recipes/italian-royal-marriage-dispensation-recovery.md) | historical marriage acts, attachments and finding aids | — | — | — | — | — |
| [italian-second-world-war-captivity-records](skills/genealogy-research-recipes/recipes/italian-second-world-war-captivity-records.md) | record catalogues and original images | — | — | third-party-tool, request | — | required |
| [italian-stato-civile-parish-record-recovery](skills/genealogy-research-recipes/recipes/italian-stato-civile-parish-record-recovery.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [italian-status-animarum-household-reading](skills/genealogy-research-recipes/recipes/italian-status-animarum-household-reading.md) | public source guides and historical records | — | — | — | — | — |
| [italian-war-pension-widow-status](skills/genealogy-research-recipes/recipes/italian-war-pension-widow-status.md) | Italian historical legislation and civil registers | — | — | — | — | — |
| [jamaican-parish-civil-record-recovery](skills/genealogy-research-recipes/recipes/jamaican-parish-civil-record-recovery.md) | record catalogues and original images | — | — | request | — | required |
| [japanese-american-wartime-incarceration-record-recovery](skills/genealogy-research-recipes/recipes/japanese-american-wartime-incarceration-record-recovery.md) | public source guides and historical records | — | — | third-party-tool, request | contact | required |
| [japanese-diaspora-newspaper-and-community-records](skills/genealogy-research-recipes/recipes/japanese-diaspora-newspaper-and-community-records.md) | public source guides and historical records | — | — | — | contact | required |
| [japanese-koseki-honseki-recovery](skills/genealogy-research-recipes/recipes/japanese-koseki-honseki-recovery.md) | record catalogues and original images | — | — | request | — | required |
| [jersey-occupation-registration-card-recovery](skills/genealogy-research-recipes/recipes/jersey-occupation-registration-card-recovery.md) | source guides, catalogues and the relevant record or session | — | — | third-party-tool | — | required |
| [jewish-archival-list-triage](skills/genealogy-research-recipes/recipes/jewish-archival-list-triage.md) | record catalogues and original images | — | — | — | — | — |
| [jewish-displaced-persons-camp-record-recovery](skills/genealogy-research-recipes/recipes/jewish-displaced-persons-camp-record-recovery.md) | Arolsen postwar cards, Yad Vashem record groups, YIVO and JDC finding aids | — | — | third-party-tool, request | — | required |
| [jewish-genealogy-conditional-hypotheses](skills/genealogy-research-recipes/recipes/jewish-genealogy-conditional-hypotheses.md) | jewishgen | — | — | — | — | — |
| [jewish-landsmanshaft-record-recovery](skills/genealogy-research-recipes/recipes/jewish-landsmanshaft-record-recovery.md) | historical society catalogues and records | — | — | — | contact | required |
| [jewish-wimpel-inscription-and-provenance](skills/genealogy-research-recipes/recipes/jewish-wimpel-inscription-and-provenance.md) | museum object catalogues and collection guides | — | — | third-party-tool, request | contact | required |
| [jewishgen-search-family-reconstruction](skills/genealogy-research-recipes/recipes/jewishgen-search-family-reconstruction.md) | jewishgen, myheritage, jri-poland | — | — | publish, third-party-tool | contact | required |
| [karow-manorial-land-register-recovery](skills/genealogy-research-recipes/recipes/karow-manorial-land-register-recovery.md) | public catalogues, guides and historical records | — | — | — | — | — |
| [katiha-ceded-parish-record-recovery](skills/genealogy-research-recipes/recipes/katiha-ceded-parish-record-recovery.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [king-philips-war-company-service-recovery](skills/genealogy-research-recipes/recipes/king-philips-war-company-service-recovery.md) | public finding aids, catalogues and historical record images | — | — | — | — | — |
| [kings-mountain-expedition-participation](skills/genealogy-research-recipes/recipes/kings-mountain-expedition-participation.md) | Revolutionary service records, Draper Manuscripts and National Park Service source guides | — | — | — | — | — |
| [kinship-terms-and-pedigree-claims](skills/genealogy-research-recipes/recipes/kinship-terms-and-pedigree-claims.md) | public source guides and historical records | — | — | — | — | — |
| [klepacze-land-consolidation-records](skills/genealogy-research-recipes/recipes/klepacze-land-consolidation-records.md) | public catalogues and documentation | — | — | — | — | — |
| [kohtalona-neuvostoliitto-record-recovery](skills/genealogy-research-recipes/recipes/kohtalona-neuvostoliitto-record-recovery.md) | Kohtalona Neuvostoliitto | — | — | — | — | — |
| [korean-jokbo-clan-and-descent-evidence](skills/genealogy-research-recipes/recipes/korean-jokbo-clan-and-descent-evidence.md) | historical finding aids and records | — | — | — | — | — |
| [kostroma-settlement-trades](skills/genealogy-research-recipes/recipes/kostroma-settlement-trades.md) | public source guides and the relevant material | — | — | — | — | — |
| [krakow-house-number-and-mortgage-recovery](skills/genealogy-research-recipes/recipes/krakow-house-number-and-mortgage-recovery.md) | public catalogues, guides and historical records | — | — | request | — | required |
| [krupp-workforce-card-recovery](skills/genealogy-research-recipes/recipes/krupp-workforce-card-recovery.md) | CompGen DES Krupp search, Historisches Archiv Krupp holdings | — | — | third-party-tool, request | — | required |
| [labor-union-archive-recovery](skills/genealogy-research-recipes/recipes/labor-union-archive-recovery.md) | public labor archives directories and repository finding aids | — | — | — | — | — |
| [lakonia-village-church-book-recovery](skills/genealogy-research-recipes/recipes/lakonia-village-church-book-recovery.md) | public documentation, catalogues and historical sources | — | — | third-party-tool | — | required |
| [land-index-book-series-recovery](skills/genealogy-research-recipes/recipes/land-index-book-series-recovery.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [landesarchiv-nrw-digitized-and-reading-room-access](skills/genealogy-research-recipes/recipes/landesarchiv-nrw-digitized-and-reading-room-access.md) | Archive in NRW and DFG-Viewer | — | — | export, third-party-tool, request | — | required |
| [latter-day-saint-genealogical-survey-returns](skills/genealogy-research-recipes/recipes/latter-day-saint-genealogical-survey-returns.md) | public source guides and historical records | — | — | — | — | — |
| [latter-day-saint-journal-history-recovery](skills/genealogy-research-recipes/recipes/latter-day-saint-journal-history-recovery.md) | public source guides and historical records | — | — | request | — | required |
| [latter-day-saint-missionary-service-recovery](skills/genealogy-research-recipes/recipes/latter-day-saint-missionary-service-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [latter-day-saint-patriarchal-blessing-recovery](skills/genealogy-research-recipes/recipes/latter-day-saint-patriarchal-blessing-recovery.md) | public finding aids and source documents | — | — | request | — | required |
| [latter-day-saint-pioneer-journey-recovery](skills/genealogy-research-recipes/recipes/latter-day-saint-pioneer-journey-recovery.md) | historical voyage and company records | — | — | third-party-tool, link | — | required |
| [latvia-raduraksti-family-records](skills/genealogy-research-recipes/recipes/latvia-raduraksti-family-records.md) | Raduraksti catalogues and historical images, Latvian archive and civil-registry guidance | — | — | third-party-tool, request | — | required |
| [leipzig-family-and-testament-card-recovery](skills/genealogy-research-recipes/recipes/leipzig-family-and-testament-card-recovery.md) | public catalogues, guides and historical records | — | — | — | — | — |
| [lemko-parish-and-resettlement-record-recovery](skills/genealogy-research-recipes/recipes/lemko-parish-and-resettlement-record-recovery.md) | public catalogues, guides and historical records | — | — | — | — | — |
| [leningrad-defence-medal-record-recovery](skills/genealogy-research-recipes/recipes/leningrad-defence-medal-record-recovery.md) | Archives of St Petersburg medal database and digitized award papers | — | — | third-party-tool | — | required |
| [leningrad-siege-residence-and-evacuation](skills/genealogy-research-recipes/recipes/leningrad-siege-residence-and-evacuation.md) | Book of Memory and Archives of St Petersburg evacuation holdings | — | — | third-party-tool | — | required |
| [leuven-aldermens-register-recovery](skills/genealogy-research-recipes/recipes/leuven-aldermens-register-recovery.md) | Itinera Nova and Leuven City Archives | — | — | third-party-tool | — | required |
| [lgbtq-historical-family-evidence](skills/genealogy-research-recipes/recipes/lgbtq-historical-family-evidence.md) | historical LGBTQ records, local collection guides and memorial indexes | — | — | third-party-tool, publish | contact | required |
| [limburg-aezel-record-recovery](skills/genealogy-research-recipes/recipes/limburg-aezel-record-recovery.md) | AEZEL and RegioArchief Sittard-Geleen | — | — | third-party-tool | — | required |
| [limerick-local-authority-and-library-records](skills/genealogy-research-recipes/recipes/limerick-local-authority-and-library-records.md) | public source guides and historical records | — | — | third-party-tool, request | contact | required |
| [lithuanian-jewish-household-registers](skills/genealogy-research-recipes/recipes/lithuanian-jewish-household-registers.md) | public catalogues, documentation and historical records | — | — | third-party-tool | — | required |
| [living-dna-match-investigation](skills/genealogy-research-recipes/recipes/living-dna-match-investigation.md) | Living DNA | — | — | — | contact | required |
| [local-repository-uncatalogued-holdings](skills/genealogy-research-recipes/recipes/local-repository-uncatalogued-holdings.md) | record catalogues and original images | — | — | third-party-tool | contact | required |
| [london-apothecary-and-pharmacy-records](skills/genealogy-research-recipes/recipes/london-apothecary-and-pharmacy-records.md) | public source guides and historical records | — | — | — | — | — |
| [london-blitz-bomb-census-map](skills/genealogy-research-recipes/recipes/london-blitz-bomb-census-map.md) | public finding aids and historical records | — | — | — | — | — |
| [london-fire-insurance-policy-recovery](skills/genealogy-research-recipes/recipes/london-fire-insurance-policy-recovery.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [london-lives-hospital-and-settlement-records](skills/genealogy-research-recipes/recipes/london-lives-hospital-and-settlement-records.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [lorraine-saar-notarial-act-recovery](skills/genealogy-research-recipes/recipes/lorraine-saar-notarial-act-recovery.md) | notarial finding aids, published abstracts and minutes | — | — | — | — | — |
| [louisbourg-expedition-participant-recovery](skills/genealogy-research-recipes/recipes/louisbourg-expedition-participant-recovery.md) | public source guides and historical records | — | — | third-party-tool | contact | required |
| [louisiana-adoptee-original-birth-certificate](skills/genealogy-research-recipes/recipes/louisiana-adoptee-original-birth-certificate.md) | Louisiana Legislature | — | — | request | — | required |
| [lumbee-historical-name-and-recognition-records](skills/genealogy-research-recipes/recipes/lumbee-historical-name-and-recognition-records.md) | public source guides and historical records | — | — | — | — | — |
| [lunenburg-anglican-lutheran-register-recovery](skills/genealogy-research-recipes/recipes/lunenburg-anglican-lutheran-register-recovery.md) | church-register catalogues, finding aids and register images | — | — | — | — | — |
| [luxembourg-banat-settler-records](skills/genealogy-research-recipes/recipes/luxembourg-banat-settler-records.md) | public finding aids and source documents | — | — | — | — | — |
| [maiden-name-recovery](skills/genealogy-research-recipes/recipes/maiden-name-recovery.md) | civil-registration indexes, locality guides, historical divorce files, census images, newspapers, probate and land records, Social Security indexes, First Families rosters, historical military pension files, parish and burial registers, published local and family histories | — | — | request, third-party-tool | — | required |
| [mainz-birth-and-apprenticeship-letters](skills/genealogy-research-recipes/recipes/mainz-birth-and-apprenticeship-letters.md) | Stadtarchiv Mainz and published document editions | — | — | — | — | — |
| [malaga-island-household-and-eviction-records](skills/genealogy-research-recipes/recipes/malaga-island-household-and-eviction-records.md) | public finding aids and historical records | — | — | — | — | — |
| [malaysian-name-and-title-reading](skills/genealogy-research-recipes/recipes/malaysian-name-and-title-reading.md) | public source guides and historical records | — | — | — | — | — |
| [manakin-town-huguenot-record-recovery](skills/genealogy-research-recipes/recipes/manakin-town-huguenot-record-recovery.md) | the Manakin Town document collection and published register | — | — | — | — | — |
| [manuscript-collection-recovery](skills/genealogy-research-recipes/recipes/manuscript-collection-recovery.md) | record catalogues and original images, public auction catalogues and company histories | — | — | request, third-party-tool | contact | required |
| [marks-and-brands-record-recovery](skills/genealogy-research-recipes/recipes/marks-and-brands-record-recovery.md) | record catalogues and original images | — | — | third-party-tool, export | contact | required |
| [maryland-revolutionary-war-record-recovery](skills/genealogy-research-recipes/recipes/maryland-revolutionary-war-record-recovery.md) | public catalogues and historical records | — | — | — | — | — |
| [masonic-lodge-membership-recovery](skills/genealogy-research-recipes/recipes/masonic-lodge-membership-recovery.md) | public Masonic finding aids and historical records | — | — | — | contact | required |
| [massachusetts-witchcraft-trial-evidence](skills/genealogy-research-recipes/recipes/massachusetts-witchcraft-trial-evidence.md) | record catalogues and original images | — | — | — | — | — |
| [mayflower-and-great-migration-genealogies](skills/genealogy-research-recipes/recipes/mayflower-and-great-migration-genealogies.md) | public catalogues, documentation and historical records | — | — | third-party-tool, request | — | required |
| [mecklenburg-declaration-source-recovery](skills/genealogy-research-recipes/recipes/mecklenburg-declaration-source-recovery.md) | public catalogues and historical records | — | — | — | — | — |
| [mehedinti-civil-register-recovery](skills/genealogy-research-recipes/recipes/mehedinti-civil-register-recovery.md) | public catalogues and historical records | — | — | — | — | — |
| [memorial-card-and-coffin-plate-evidence](skills/genealogy-research-recipes/recipes/memorial-card-and-coffin-plate-evidence.md) | record catalogues and original images | — | — | third-party-tool | contact | required |
| [merida-badajoz-clergy-ordination-records](skills/genealogy-research-recipes/recipes/merida-badajoz-clergy-ordination-records.md) | record catalogues and original images | — | — | — | — | — |
| [merida-badajoz-ecclesiastical-fonds](skills/genealogy-research-recipes/recipes/merida-badajoz-ecclesiastical-fonds.md) | public catalogues and historical records | — | — | — | — | — |
| [merida-badajoz-parish-household-lists](skills/genealogy-research-recipes/recipes/merida-badajoz-parish-household-lists.md) | record catalogues and original images | — | — | request | — | required |
| [merida-badajoz-pastoral-visitation-records](skills/genealogy-research-recipes/recipes/merida-badajoz-pastoral-visitation-records.md) | record catalogues and original images | — | — | — | — | — |
| [mexican-border-and-punitive-expedition-records](skills/genealogy-research-recipes/recipes/mexican-border-and-punitive-expedition-records.md) | public catalogues and historical records | — | — | — | — | — |
| [mexican-cession-jurisdiction-routing](skills/genealogy-research-recipes/recipes/mexican-cession-jurisdiction-routing.md) | public catalogues and historical records | — | — | — | — | — |
| [minnesota-1918-alien-registration](skills/genealogy-research-recipes/recipes/minnesota-1918-alien-registration.md) | public name index, archival finding aids and historical records | — | — | third-party-tool, request | — | required |
| [minnesota-1918-fire-record-recovery](skills/genealogy-research-recipes/recipes/minnesota-1918-fire-record-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [missing-marriage-jurisdiction-search](skills/genealogy-research-recipes/recipes/missing-marriage-jurisdiction-search.md) | record catalogues and original images | — | — | request, third-party-tool | contact | required |
| [mitoydna-legacy-kit-comparison](skills/genealogy-research-recipes/recipes/mitoydna-legacy-kit-comparison.md) | mitoYDNA documentation and authorized kit comparison | — | — | link, third-party-tool, upload | — | required |
| [moldavian-foreign-protection-register](skills/genealogy-research-recipes/recipes/moldavian-foreign-protection-register.md) | public catalogues and historical records | — | — | — | contact | required |
| [moravian-land-survey-holding-recovery](skills/genealogy-research-recipes/recipes/moravian-land-survey-holding-recovery.md) | public Moravian land-survey finding aids and editions | — | — | — | — | — |
| [moroccan-jewish-record-recovery](skills/genealogy-research-recipes/recipes/moroccan-jewish-record-recovery.md) | historical community records, cemetery collections and archival finding aids | — | — | — | — | — |
| [moscow-central-state-archive-reading-room](skills/genealogy-research-recipes/recipes/moscow-central-state-archive-reading-room.md) | Moscow Central State Archive catalogue and electronic reading room | — | — | third-party-tool, request | — | required |
| [moscow-okhrana-surveillance-diary-recovery](skills/genealogy-research-recipes/recipes/moscow-okhrana-surveillance-diary-recovery.md) | public catalogues, reference works and historical records | — | — | — | — | — |
| [mount-vernon-enslaved-household-reconstruction](skills/genealogy-research-recipes/recipes/mount-vernon-enslaved-household-reconstruction.md) | public source guides and historical records | — | — | — | — | — |
| [muscovite-census-settler-origin-recovery](skills/genealogy-research-recipes/recipes/muscovite-census-settler-origin-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [myheritage-ai-biography-source-audit](skills/genealogy-research-recipes/recipes/myheritage-ai-biography-source-audit.md) | MyHeritage family site and documentation | — | — | third-party-tool, upload, export | — | required |
| [myheritage-country-coding-place-audit](skills/genealogy-research-recipes/recipes/myheritage-country-coding-place-audit.md) | record catalogues and original images | — | — | upload, export | — | required |
| [myheritage-cousin-finder-audit](skills/genealogy-research-recipes/recipes/myheritage-cousin-finder-audit.md) | MyHeritage family site and documentation | — | — | link, upload, export | contact | required |
| [myheritage-dna-match-investigation](skills/genealogy-research-recipes/recipes/myheritage-dna-match-investigation.md) | myheritage, FamilyTreeDNA Discover, FamilyTreeDNA Chromosome Browser, dna-painter | — | — | export, link, publish, third-party-tool, upload | contact | required |
| [myheritage-family-statistics-worklists](skills/genealogy-research-recipes/recipes/myheritage-family-statistics-worklists.md) | MyHeritage family site and documentation | — | — | — | — | — |
| [myheritage-gaia-research-review](skills/genealogy-research-recipes/recipes/myheritage-gaia-research-review.md) | MyHeritage GAIA | — | — | publish, third-party-tool | — | required |
| [myheritage-historical-record-search](skills/genealogy-research-recipes/recipes/myheritage-historical-record-search.md) | myheritage | — | — | third-party-tool, export, link, publish | — | required |
| [myheritage-kit-processing-and-downloads](skills/genealogy-research-recipes/recipes/myheritage-kit-processing-and-downloads.md) | public catalogues, documentation and historical records | Samtools | — | export, link, request, upload | — | required |
| [myheritage-online-parent-relationships](skills/genealogy-research-recipes/recipes/myheritage-online-parent-relationships.md) | MyHeritage | — | — | publish, link | — | required |
| [myheritage-person-discovery-audit](skills/genealogy-research-recipes/recipes/myheritage-person-discovery-audit.md) | public source guides and the relevant material | — | — | link | — | required |
| [myheritage-photo-tag-review-and-retrieval](skills/genealogy-research-recipes/recipes/myheritage-photo-tag-review-and-retrieval.md) | MyHeritage family site and documentation | — | — | upload, third-party-tool, link, publish | — | required |
| [myheritage-profile-hint-extraction](skills/genealogy-research-recipes/recipes/myheritage-profile-hint-extraction.md) | public catalogues, documentation and historical records | — | — | link, publish | contact | required |
| [myheritage-site-member-profile-association](skills/genealogy-research-recipes/recipes/myheritage-site-member-profile-association.md) | MyHeritage family site | — | — | link | — | required |
| [myheritage-tree-event-and-place-audit](skills/genealogy-research-recipes/recipes/myheritage-tree-event-and-place-audit.md) | MyHeritage family site and documentation | — | — | publish | — | required |
| [myheritage-tree-view-scope](skills/genealogy-research-recipes/recipes/myheritage-tree-view-scope.md) | MyHeritage | — | — | export | — | required |
| [myheritage-wiki-research-guide-routing](skills/genealogy-research-recipes/recipes/myheritage-wiki-research-guide-routing.md) | MyHeritage Wiki | — | — | — | — | — |
| [mylio-historical-photo-date-and-worklist](skills/genealogy-research-recipes/recipes/mylio-historical-photo-date-and-worklist.md) | source guides, catalogues and the relevant record or session | — | — | — | — | — |
| [namur-historical-newspaper-search](skills/genealogy-research-recipes/recipes/namur-historical-newspaper-search.md) | public catalogues, guides and historical records | — | — | — | — | — |
| [nauvoo-proxy-baptism-records](skills/genealogy-research-recipes/recipes/nauvoo-proxy-baptism-records.md) | public source guides and historical records | — | — | — | — | — |
| [nazi-biomedical-victim-record-recovery](skills/genealogy-research-recipes/recipes/nazi-biomedical-victim-record-recovery.md) | Leopoldina historical database and institution map | — | — | third-party-tool, request | — | required |
| [nazi-era-ancestry-proof-records](skills/genealogy-research-recipes/recipes/nazi-era-ancestry-proof-records.md) | record catalogues and original images | — | — | request | — | required |
| [nazi-era-imposed-given-name-annotations](skills/genealogy-research-recipes/recipes/nazi-era-imposed-given-name-annotations.md) | historical legislation and civil-register copies | — | — | request | — | required |
| [new-hampshire-vital-record-access-and-substitutes](skills/genealogy-research-recipes/recipes/new-hampshire-vital-record-access-and-substitutes.md) | record catalogues and original images | — | — | — | — | — |
| [new-jersey-marriage-index-recovery](skills/genealogy-research-recipes/recipes/new-jersey-marriage-index-recovery.md) | public finding aids and record catalogues | — | — | third-party-tool, request | — | required |
| [new-jersey-revolutionary-service-card-recovery](skills/genealogy-research-recipes/recipes/new-jersey-revolutionary-service-card-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [new-netherland-settler-record-recovery](skills/genealogy-research-recipes/recipes/new-netherland-settler-record-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [new-paltz-reformed-church-register-recovery](skills/genealogy-research-recipes/recipes/new-paltz-reformed-church-register-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [new-plymouth-colony-court-orders](skills/genealogy-research-recipes/recipes/new-plymouth-colony-court-orders.md) | public documentation, catalogues and historical sources | — | — | — | — | — |
| [new-south-wales-1828-census-copy-recovery](skills/genealogy-research-recipes/recipes/new-south-wales-1828-census-copy-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [new-sweden-1693-census-households](skills/genealogy-research-recipes/recipes/new-sweden-1693-census-households.md) | record finding aids and transcriptions | — | — | — | — | — |
| [new-york-almshouse-admission-recovery](skills/genealogy-research-recipes/recipes/new-york-almshouse-admission-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [new-york-city-vital-certificate-extraction](skills/genealogy-research-recipes/recipes/new-york-city-vital-certificate-extraction.md) | public catalogues, documentation and historical records | — | — | third-party-tool, request | — | required |
| [new-zealand-crown-grant-recovery](skills/genealogy-research-recipes/recipes/new-zealand-crown-grant-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [newspaper-finder-title-coverage](skills/genealogy-research-recipes/recipes/newspaper-finder-title-coverage.md) | record catalogues and original images | — | — | third-party-tool | contact | required |
| [newspapers-com-search-recovery](skills/genealogy-research-recipes/recipes/newspapers-com-search-recovery.md) | newspapers.com | — | — | third-party-tool | — | required |
| [nizhny-novgorod-archive-inventory-search](skills/genealogy-research-recipes/recipes/nizhny-novgorod-archive-inventory-search.md) | public project search and archive inventory descriptions | — | — | — | — | — |
| [nizhny-novgorod-rural-trades-and-seasonal-work](skills/genealogy-research-recipes/recipes/nizhny-novgorod-rural-trades-and-seasonal-work.md) | historical trade publications and locality catalogues | — | — | — | — | — |
| [nizhyn-greek-community-travel-accounts](skills/genealogy-research-recipes/recipes/nizhyn-greek-community-travel-accounts.md) | historical travel accounts and editions, Greek brotherhood records | — | — | — | — | — |
| [nizhyn-greek-magistrate-records](skills/genealogy-research-recipes/recipes/nizhyn-greek-magistrate-records.md) | record catalogues and original images | — | — | — | — | — |
| [north-azov-holodomor-household-evidence](skills/genealogy-research-recipes/recipes/north-azov-holodomor-household-evidence.md) | public historical records and finding aids | — | — | — | — | — |
| [north-carolina-marriage-bond-recovery](skills/genealogy-research-recipes/recipes/north-carolina-marriage-bond-recovery.md) | North Carolina Digital Collections, Ancestry, FamilySearch, Orange County Indexed | — | — | — | — | — |
| [north-rhine-westphalia-denazification-file-recovery](skills/genealogy-research-recipes/recipes/north-rhine-westphalia-denazification-file-recovery.md) | public catalogues, guides and historical records | — | — | third-party-tool, request | — | required |
| [norwegian-citizenship-loss-after-naturalization](skills/genealogy-research-recipes/recipes/norwegian-citizenship-loss-after-naturalization.md) | public finding aids and historical records | — | — | — | — | — |
| [norwegian-refugees-in-wartime-sweden](skills/genealogy-research-recipes/recipes/norwegian-refugees-in-wartime-sweden.md) | public catalogues and historical records | — | — | third-party-tool | — | required |
| [notable-people-map-and-dataset-lookup](skills/genealogy-research-recipes/recipes/notable-people-map-and-dataset-lookup.md) | public notable-person maps and published dataset documentation | — | — | — | — | — |
| [notebooklm-fan-club-source-audit](skills/genealogy-research-recipes/recipes/notebooklm-fan-club-source-audit.md) | public source guides and historical records | — | — | upload, export, third-party-tool | — | required |
| [novgorod-gpu-operational-report-recovery](skills/genealogy-research-recipes/recipes/novgorod-gpu-operational-report-recovery.md) | Novgorod regional archive finding aids and historical report images | — | — | — | — | — |
| [oberdeutsche-personendatenbank-recovery](skills/genealogy-research-recipes/recipes/oberdeutsche-personendatenbank-recovery.md) | public catalogues, reference works and historical records | — | — | — | — | — |
| [obergrombach-jewish-burial-society-records](skills/genealogy-research-recipes/recipes/obergrombach-jewish-burial-society-records.md) | burial society finding aids and cemetery documentation | — | — | — | — | — |
| [ochotnica-settlement-and-holding-record-recovery](skills/genealogy-research-recipes/recipes/ochotnica-settlement-and-holding-record-recovery.md) | public catalogues, guides and historical records | — | — | — | — | — |
| [odd-fellows-lodge-membership-recovery](skills/genealogy-research-recipes/recipes/odd-fellows-lodge-membership-recovery.md) | public source guides and historical records | — | — | — | contact | required |
| [ohio-county-marriage-entry-reading](skills/genealogy-research-recipes/recipes/ohio-county-marriage-entry-reading.md) | public source guides and historical records | — | — | — | — | — |
| [old-believer-sectarian-record-recovery](skills/genealogy-research-recipes/recipes/old-believer-sectarian-record-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [old-german-handwriting-comparison](skills/genealogy-research-recipes/recipes/old-german-handwriting-comparison.md) | public catalogues, documentation and historical records | — | — | third-party-tool, publish | contact | required |
| [old-west-india-company-concession-recovery](skills/genealogy-research-recipes/recipes/old-west-india-company-concession-recovery.md) | public catalogues and documentation | — | — | — | — | — |
| [olpiny-village-court-record-recovery](skills/genealogy-research-recipes/recipes/olpiny-village-court-record-recovery.md) | public catalogues, guides and historical records | — | — | — | — | — |
| [olympic-participation-records](skills/genealogy-research-recipes/recipes/olympic-participation-records.md) | public catalogues, documentation and historical records | — | — | — | contact | required |
| [one-place-household-reconstruction](skills/genealogy-research-recipes/recipes/one-place-household-reconstruction.md) | public documentation and historical records | — | — | — | contact | required |
| [order-of-alcantara-file-recovery](skills/genealogy-research-recipes/recipes/order-of-alcantara-file-recovery.md) | public finding aids and record catalogues | — | — | — | — | — |
| [orleans-parish-marriage-bond-recovery](skills/genealogy-research-recipes/recipes/orleans-parish-marriage-bond-recovery.md) | historical marriage finding aids and register images | — | — | — | — | — |
| [orthodox-clergy-record-recovery](skills/genealogy-research-recipes/recipes/orthodox-clergy-record-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [paderborn-digital-reading-room](skills/genealogy-research-recipes/recipes/paderborn-digital-reading-room.md) | public archive catalogues and historical images | — | — | — | — | — |
| [passau-pilgrimage-miracle-book-recovery](skills/genealogy-research-recipes/recipes/passau-pilgrimage-miracle-book-recovery.md) | Matricula Online and historical catalogues | — | — | — | — | — |
| [ped-sim-autosomal-sharing-validation](skills/genealogy-research-recipes/recipes/ped-sim-autosomal-sharing-validation.md) | Ped-sim documentation and research papers | run Ped-sim with synthetic pedigrees and compare autosomal sharing distributions | — | — | — | — |
| [pedigree-graph-generation-layout](skills/genealogy-research-recipes/recipes/pedigree-graph-generation-layout.md) | — | — | — | — | — | — |
| [pehr-kalm-turku-weather-diary-recovery](skills/genealogy-research-recipes/recipes/pehr-kalm-turku-weather-diary-recovery.md) | edition catalogues, article and manuscript finding aids | — | — | — | — | — |
| [penns-colony-welcome-passenger-claims](skills/genealogy-research-recipes/recipes/penns-colony-welcome-passenger-claims.md) | record catalogues and original documents | — | — | — | — | — |
| [pennsylvania-bituminous-coal-mine-records](skills/genealogy-research-recipes/recipes/pennsylvania-bituminous-coal-mine-records.md) | public source guides and historical records | — | — | — | — | — |
| [pennsylvania-factory-inspection-report-recovery](skills/genealogy-research-recipes/recipes/pennsylvania-factory-inspection-report-recovery.md) | Pennsylvania Factory Inspector reports and historical statutes | — | — | — | — | — |
| [pennsylvania-german-fraktur-baptism-certificates](skills/genealogy-research-recipes/recipes/pennsylvania-german-fraktur-baptism-certificates.md) | record catalogues and original images | — | — | — | contact | required |
| [pennsylvania-marriage-licenses-and-returns](skills/genealogy-research-recipes/recipes/pennsylvania-marriage-licenses-and-returns.md) | public catalogues, documentation and historical records | — | — | third-party-tool | — | required |
| [periodical-index-search-retrieval](skills/genealogy-research-recipes/recipes/periodical-index-search-retrieval.md) | record catalogues and original images | — | — | third-party-tool | contact | required |
| [peter-robinson-settlement-voyage-records](skills/genealogy-research-recipes/recipes/peter-robinson-settlement-voyage-records.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [philadelphia-redemptioner-and-indenture-records](skills/genealogy-research-recipes/recipes/philadelphia-redemptioner-and-indenture-records.md) | public source guides and historical records | — | — | — | — | — |
| [philippine-surnames-and-registers](skills/genealogy-research-recipes/recipes/philippine-surnames-and-registers.md) | public catalogues, documentation and historical records | — | — | — | contact | required |
| [piracy-and-privateering-records](skills/genealogy-research-recipes/recipes/piracy-and-privateering-records.md) | record catalogues and original images | — | — | — | — | — |
| [polish-citizenship-transmission-evidence](skills/genealogy-research-recipes/recipes/polish-citizenship-transmission-evidence.md) | public finding aids and source documents | — | — | — | — | — |
| [polish-district-commission-questionnaires](skills/genealogy-research-recipes/recipes/polish-district-commission-questionnaires.md) | public archival descriptions by historical locality and record creator | — | — | — | — | — |
| [polish-index-original-record-recovery](skills/genealogy-research-recipes/recipes/polish-index-original-record-recovery.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [polish-parish-and-civil-register-routing](skills/genealogy-research-recipes/recipes/polish-parish-and-civil-register-routing.md) | record catalogues and original images | — | — | request | — | required |
| [polish-repatriation-origin-document-chain](skills/genealogy-research-recipes/recipes/polish-repatriation-origin-document-chain.md) | public source guides and the relevant material | — | — | — | — | — |
| [polish-second-world-war-service-transition](skills/genealogy-research-recipes/recipes/polish-second-world-war-service-transition.md) | public source guides and historical records | — | — | request | — | required |
| [polish-wwii-army-ussr-record-recovery](skills/genealogy-research-recipes/recipes/polish-wwii-army-ussr-record-recovery.md) | historical Polish military catalogues and collection guides | — | — | request | — | required |
| [port-royal-acadian-house-evidence](skills/genealogy-research-recipes/recipes/port-royal-acadian-house-evidence.md) | period building descriptions and archaeological reports | — | — | — | — | — |
| [portuguese-emigration-to-brazil-record-chain](skills/genealogy-research-recipes/recipes/portuguese-emigration-to-brazil-record-chain.md) | public documentation, catalogues and historical sources | — | — | third-party-tool | — | required |
| [portuguese-grandparent-nationality-document-chain](skills/genealogy-research-recipes/recipes/portuguese-grandparent-nationality-document-chain.md) | public documentation, catalogues and historical sources | — | — | request | — | required |
| [portuguese-military-enrollment-record-recovery](skills/genealogy-research-recipes/recipes/portuguese-military-enrollment-record-recovery.md) | public documentation, catalogues and historical sources | — | — | — | — | — |
| [portuguese-parish-civil-register-recovery](skills/genealogy-research-recipes/recipes/portuguese-parish-civil-register-recovery.md) | record catalogues and original images, MyHeritage district indexes | — | — | request, third-party-tool | — | required |
| [posttidningar-issue-recovery](skills/genealogy-research-recipes/recipes/posttidningar-issue-recovery.md) | historical record catalogues and original images | — | — | — | contact | required |
| [prague-police-residence-registers](skills/genealogy-research-recipes/recipes/prague-police-residence-registers.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [predecimal-british-record-amounts](skills/genealogy-research-recipes/recipes/predecimal-british-record-amounts.md) | public finding aids, catalogues and historical record images, MeasuringWorth UK calculator | — | — | third-party-tool | — | required |
| [printed-register-ocr-structuring](skills/genealogy-research-recipes/recipes/printed-register-ocr-structuring.md) | historical list images and sample implementation | local OCR field extraction and validation | — | — | — | — |
| [probate-case-document-inventory](skills/genealogy-research-recipes/recipes/probate-case-document-inventory.md) | record catalogues and original images | — | — | third-party-tool, request | contact | required |
| [prussian-artisan-travel-permit-reading](skills/genealogy-research-recipes/recipes/prussian-artisan-travel-permit-reading.md) | historical finding aids and records | — | — | — | — | — |
| [prussian-civil-act-reading](skills/genealogy-research-recipes/recipes/prussian-civil-act-reading.md) | public catalogues and documentation | — | — | — | — | — |
| [prussian-heroldsamt-family-file-recovery](skills/genealogy-research-recipes/recipes/prussian-heroldsamt-family-file-recovery.md) | Geheimes Staatsarchiv Preußischer Kulturbesitz | — | — | — | — | — |
| [published-book-catalogue-and-full-text-discovery](skills/genealogy-research-recipes/recipes/published-book-catalogue-and-full-text-discovery.md) | record catalogues and original images | — | — | link, request, third-party-tool | contact | required |
| [published-diary-authenticity](skills/genealogy-research-recipes/recipes/published-diary-authenticity.md) | exact editions, manuscript catalogues, literary bibliographies and reviews | — | — | — | — | — |
| [published-pennsylvania-archives-recovery](skills/genealogy-research-recipes/recipes/published-pennsylvania-archives-recovery.md) | public archival guides and historical source editions | — | — | — | — | — |
| [quaker-meeting-record-recovery](skills/genealogy-research-recipes/recipes/quaker-meeting-record-recovery.md) | record catalogues and original images | — | — | third-party-tool | — | required |
| [quebec-adoption-history-access](skills/genealogy-research-recipes/recipes/quebec-adoption-history-access.md) | Québec statutes and application guidance | — | — | request | — | required |
| [queensland-victuallers-licence-recovery](skills/genealogy-research-recipes/recipes/queensland-victuallers-licence-recovery.md) | historical gazettes, newspaper issues and archive catalogues | — | — | — | — | — |
| [rabbinic-literature-person-search](skills/genealogy-research-recipes/recipes/rabbinic-literature-person-search.md) | record catalogues and original images | — | — | — | — | — |
| [radom-peasant-land-record-recovery](skills/genealogy-research-recipes/recipes/radom-peasant-land-record-recovery.md) | historical archival catalogues and document images | — | — | — | — | — |
| [reichsbahn-personnel-notice-recovery](skills/genealogy-research-recipes/recipes/reichsbahn-personnel-notice-recovery.md) | VFFOW public railway finding aids and Reichsbahn gazettes | — | — | third-party-tool | — | required |
| [relatives-at-rootstech-match-scope](skills/genealogy-research-recipes/recipes/relatives-at-rootstech-match-scope.md) | public documentation, catalogues and historical sources | — | — | publish | contact | required |
| [repository-photograph-collection-search](skills/genealogy-research-recipes/recipes/repository-photograph-collection-search.md) | record catalogues and original images | — | — | publish, third-party-tool, request, upload | contact | required |
| [research-documentation](skills/genealogy-research-recipes/recipes/research-documentation.md) | FamilySearch Catalog, Ancestry Card Catalog, Fold3, FamilySearch Family Tree, Ancestry trees | — | Goldie May, Writage (optional), Google Keep Chrome Extension (optional), OneNote Web Clipper (optional), OneTab (optional) | publish, third-party-tool, link, upload, export, request | contact | required |
| [reval-post-zeitung-issue-recovery](skills/genealogy-research-recipes/recipes/reval-post-zeitung-issue-recovery.md) | public finding aids and historical records | — | — | — | — | — |
| [rhineland-palatinate-forced-sterilization-files](skills/genealogy-research-recipes/recipes/rhineland-palatinate-forced-sterilization-files.md) | health-office fond inventories and archival access guidance | — | — | request, publish | — | required |
| [rhode-island-vital-record-recovery](skills/genealogy-research-recipes/recipes/rhode-island-vital-record-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [riga-swedish-finnish-parish-recovery](skills/genealogy-research-recipes/recipes/riga-swedish-finnish-parish-recovery.md) | catalogues and historical records | — | — | — | — | — |
| [rio-de-janeiro-consular-immigration-card-recovery](skills/genealogy-research-recipes/recipes/rio-de-janeiro-consular-immigration-card-recovery.md) | public documentation, catalogues and historical sources | — | — | third-party-tool | — | required |
| [rms-leinster-casualty-and-survivor-recovery](skills/genealogy-research-recipes/recipes/rms-leinster-casualty-and-survivor-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [roanoke-1587-colonist-evidence](skills/genealogy-research-recipes/recipes/roanoke-1587-colonist-evidence.md) | public finding aids and historical records | — | — | — | — | — |
| [romanian-chamber-of-labour-personnel-files](skills/genealogy-research-recipes/recipes/romanian-chamber-of-labour-personnel-files.md) | catalogues and historical records | — | — | request | — | required |
| [romanian-eanr-civil-register-recovery](skills/genealogy-research-recipes/recipes/romanian-eanr-civil-register-recovery.md) | record catalogues and original images | — | — | third-party-tool | — | required |
| [romanian-historical-census-household-recovery](skills/genealogy-research-recipes/recipes/romanian-historical-census-household-recovery.md) | catalogues and historical records | — | — | request | — | required |
| [rootsfinder-ancestrees-hint-coverage](skills/genealogy-research-recipes/recipes/rootsfinder-ancestrees-hint-coverage.md) | public source guides and historical records | — | — | upload, third-party-tool, request, link, publish | — | required |
| [rootsmagic-tree-reconciliation-workflow](skills/genealogy-research-recipes/recipes/rootsmagic-tree-reconciliation-workflow.md) | rootsmagic, ancestry, familysearch | — | — | export, link, upload | — | required |
| [rootstech-on-demand-session-recovery](skills/genealogy-research-recipes/recipes/rootstech-on-demand-session-recovery.md) | source guides, catalogues and the relevant record or session | — | — | — | contact | required |
| [rootsweb-broken-link-recovery](skills/genealogy-research-recipes/recipes/rootsweb-broken-link-recovery.md) | source guides, catalogues and the relevant record or session | — | — | third-party-tool | — | required |
| [royal-irish-constabulary-family-record-recovery](skills/genealogy-research-recipes/recipes/royal-irish-constabulary-family-record-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [royal-navy-rating-service-and-ship-logs](skills/genealogy-research-recipes/recipes/royal-navy-rating-service-and-ship-logs.md) | Royal Navy ratings’ registers and ships’ logs, First World War Lives at Sea | — | — | third-party-tool | — | required |
| [rsfsr-prisoner-return-questionnaire-recovery](skills/genealogy-research-recipes/recipes/rsfsr-prisoner-return-questionnaire-recovery.md) | archival guides and historical prisoner records | — | — | — | — | — |
| [russian-diaspora-obituary-index](skills/genealogy-research-recipes/recipes/russian-diaspora-obituary-index.md) | Russian State Library obituary index and historical publications | — | — | third-party-tool | — | required |
| [russian-empire-emigrant-origin-recovery](skills/genealogy-research-recipes/recipes/russian-empire-emigrant-origin-recovery.md) | record catalogues and original images | — | — | publish, request, third-party-tool | — | required |
| [russian-empire-first-world-war-refugee-lists](skills/genealogy-research-recipes/recipes/russian-empire-first-world-war-refugee-lists.md) | public catalogues, guides and historical records | — | — | — | — | — |
| [russian-empire-jewish-identity-attribution](skills/genealogy-research-recipes/recipes/russian-empire-jewish-identity-attribution.md) | record catalogues and original images | — | — | — | contact | required |
| [russian-empire-jewish-metrical-book-recovery](skills/genealogy-research-recipes/recipes/russian-empire-jewish-metrical-book-recovery.md) | record catalogues and original images | — | — | request | — | required |
| [russian-empire-passport-and-exit-records](skills/genealogy-research-recipes/recipes/russian-empire-passport-and-exit-records.md) | historical statutes and public archival finding aids | — | — | — | — | — |
| [russian-empire-subjecthood-petitions](skills/genealogy-research-recipes/recipes/russian-empire-subjecthood-petitions.md) | Russian archival catalogues and historical document editions | — | — | — | — | — |
| [russian-estate-registration-status](skills/genealogy-research-recipes/recipes/russian-estate-registration-status.md) | record catalogues and original images | — | — | — | — | — |
| [russian-historical-newspaper-issue-recovery](skills/genealogy-research-recipes/recipes/russian-historical-newspaper-issue-recovery.md) | public catalogues, reference works and historical records | — | — | third-party-tool | — | required |
| [russian-household-list-transcription-audit](skills/genealogy-research-recipes/recipes/russian-household-list-transcription-audit.md) | record catalogues and original images | — | — | publish | — | required |
| [russian-imperial-enlisted-service-record-recovery](skills/genealogy-research-recipes/recipes/russian-imperial-enlisted-service-record-recovery.md) | Russian military personnel and district archival inventories | — | — | — | — | — |
| [russian-imperial-service-record-recovery](skills/genealogy-research-recipes/recipes/russian-imperial-service-record-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [russian-imperial-uezd-court-land-files](skills/genealogy-research-recipes/recipes/russian-imperial-uezd-court-land-files.md) | regional archival finding aids, historical court records and boundary plans | — | — | — | — | — |
| [russian-military-repression-record-episodes](skills/genealogy-research-recipes/recipes/russian-military-repression-record-episodes.md) | record catalogues and original images | — | — | request, third-party-tool, export | contact | required |
| [russian-orthodox-confession-list-reading](skills/genealogy-research-recipes/recipes/russian-orthodox-confession-list-reading.md) | record catalogues and original images | — | — | — | — | — |
| [russian-orthodox-metrical-book-recovery](skills/genealogy-research-recipes/recipes/russian-orthodox-metrical-book-recovery.md) | record catalogues and original images | — | — | request, third-party-tool | contact | required |
| [russian-revision-list-household-chaining](skills/genealogy-research-recipes/recipes/russian-revision-list-household-chaining.md) | record catalogues and original images | — | — | request | — | required |
| [russian-village-family-reconstitution](skills/genealogy-research-recipes/recipes/russian-village-family-reconstitution.md) | record catalogues and original images, online record databases | SQL queries over documented father–son links | — | request, third-party-tool | contact | required |
| [russian-volost-town-administration-records](skills/genealogy-research-recipes/recipes/russian-volost-town-administration-records.md) | record catalogues and original images | — | — | — | — | — |
| [russian-zags-death-record-recovery](skills/genealogy-research-recipes/recipes/russian-zags-death-record-recovery.md) | Russian civil-registration statutes and form instructions | — | — | request | — | required |
| [russian-zags-restored-birth-records](skills/genealogy-research-recipes/recipes/russian-zags-restored-birth-records.md) | public finding aids and source documents | — | — | — | — | — |
| [russo-japanese-war-participant-record-recovery](skills/genealogy-research-recipes/recipes/russo-japanese-war-participant-record-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [ryazan-state-archive-reading-room](skills/genealogy-research-recipes/recipes/ryazan-state-archive-reading-room.md) | public catalogues, guides and historical records | — | — | request | — | required |
| [saarland-mining-archive-recovery](skills/genealogy-research-recipes/recipes/saarland-mining-archive-recovery.md) | Saarländisches Landesarchiv finding aids and Archivportal-D | — | — | — | — | — |
| [salzburg-emigration-record-recovery](skills/genealogy-research-recipes/recipes/salzburg-emigration-record-recovery.md) | historical finding aids and records | — | — | — | — | — |
| [salzburg-historical-archive-routing](skills/genealogy-research-recipes/recipes/salzburg-historical-archive-routing.md) | public archive descriptions and historical newspaper catalogues | — | — | request | — | required |
| [samoan-matai-and-gafa-research](skills/genealogy-research-recipes/recipes/samoan-matai-and-gafa-research.md) | public catalogues, documentation and historical records | — | — | — | contact | required |
| [sao-paulo-immigration-and-foreigner-registration](skills/genealogy-research-recipes/recipes/sao-paulo-immigration-and-foreigner-registration.md) | record catalogues and original images | — | — | third-party-tool, request | — | required |
| [saskatchewan-homestead-file-recovery](skills/genealogy-research-recipes/recipes/saskatchewan-homestead-file-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [scandinavian-parish-record-recovery](skills/genealogy-research-recipes/recipes/scandinavian-parish-record-recovery.md) | record catalogues and original images, Riksarkivet Swedish death and burial index, MyHeritage Swedish household and vital-record indexes, ArkivDigital Swedish household and vital-record indexes, FamilySearch Swedish household and Stockholm church-record indexes, Umeå University Familia parish extracts, Stockholm City Archives church-book indexes, Google search of Stockholm church-book index PDFs | — | — | third-party-tool | — | required |
| [scandinavian-patronymic-farm-name-record-recovery](skills/genealogy-research-recipes/recipes/scandinavian-patronymic-farm-name-record-recovery.md) | record catalogues and original images | — | — | third-party-tool | — | required |
| [school-university-record-recovery](skills/genealogy-research-recipes/recipes/school-university-record-recovery.md) | record catalogues and original images | — | — | third-party-tool, request | — | required |
| [scottish-emigrant-home-parish](skills/genealogy-research-recipes/recipes/scottish-emigrant-home-parish.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [scottish-golf-and-curling-participant-recovery](skills/genealogy-research-recipes/recipes/scottish-golf-and-curling-participant-recovery.md) | public finding aids, catalogues and historical record images | — | — | — | — | — |
| [scottish-high-court-precognitions-trial-papers](skills/genealogy-research-recipes/recipes/scottish-high-court-precognitions-trial-papers.md) | Scottish Indexes and NRS catalogue searches, MyHeritage High Court index search | — | — | request, third-party-tool | — | required |
| [scottish-highland-tenant-and-emigration-records](skills/genealogy-research-recipes/recipes/scottish-highland-tenant-and-emigration-records.md) | public estate catalogues, guide publications and rental or lease images | — | — | third-party-tool | — | required |
| [scottish-parish-statutory-record-recovery](skills/genealogy-research-recipes/recipes/scottish-parish-statutory-record-recovery.md) | record catalogues and original images | — | — | request | — | required |
| [scottish-railway-employment-record-recovery](skills/genealogy-research-recipes/recipes/scottish-railway-employment-record-recovery.md) | catalogues and historical records | — | — | request | — | required |
| [sedan-reformed-register-and-migration-recovery](skills/genealogy-research-recipes/recipes/sedan-reformed-register-and-migration-recovery.md) | public catalogues, guides and historical records | — | — | — | — | — |
| [silesian-karolinian-cadastre-recovery](skills/genealogy-research-recipes/recipes/silesian-karolinian-cadastre-recovery.md) | public finding aids and historical records | — | — | — | — | — |
| [slavery-convention-territorial-record-recovery](skills/genealogy-research-recipes/recipes/slavery-convention-territorial-record-recovery.md) | source guides, catalogues and the relevant record or session | — | — | — | — | — |
| [slavevoyages-person-and-voyage-linkage](skills/genealogy-research-recipes/recipes/slavevoyages-person-and-voyage-linkage.md) | source guides, catalogues and the relevant record or session | — | — | — | — | — |
| [slovenian-genealogical-index-recovery](skills/genealogy-research-recipes/recipes/slovenian-genealogical-index-recovery.md) | record catalogues and original images | — | — | third-party-tool | — | required |
| [sound-toll-captain-voyage-recovery](skills/genealogy-research-recipes/recipes/sound-toll-captain-voyage-recovery.md) | historical record catalogues and original images | — | — | third-party-tool | — | required |
| [source-citation](skills/genealogy-research-recipes/recipes/source-citation.md) | MyHeritage family site, Ancestry census record pages, FamilySearch Family Tree, library catalogues, Cite-Builder, RecordSeek, Ancestry member trees | — | Online Repository Assistant (ORA), Zotero Connector, RecordSeek | link, publish, upload, third-party-tool | — | required |
| [south-african-death-notices-and-estate-files](skills/genealogy-research-recipes/recipes/south-african-death-notices-and-estate-files.md) | public catalogues and historical record images | — | — | — | — | — |
| [south-bohemian-farm-name-recovery](skills/genealogy-research-recipes/recipes/south-bohemian-farm-name-recovery.md) | public catalogues and historical record images | — | — | — | — | — |
| [south-carolina-huguenot-lineage-eligibility](skills/genealogy-research-recipes/recipes/south-carolina-huguenot-lineage-eligibility.md) | public source guides and historical records | — | — | third-party-tool | contact | required |
| [south-carolina-state-grant-plat-recovery](skills/genealogy-research-recipes/recipes/south-carolina-state-grant-plat-recovery.md) | South Carolina Archives finding aids and nineteenth-century plat images | — | — | — | — | — |
| [southern-claims-commission-case-files](skills/genealogy-research-recipes/recipes/southern-claims-commission-case-files.md) | public catalogues, documentation and historical records | — | — | third-party-tool | — | required |
| [southern-us-jewish-congregation-record-recovery](skills/genealogy-research-recipes/recipes/southern-us-jewish-congregation-record-recovery.md) | synagogue finding aids, rabbinic collections and historical Jewish newspapers | — | — | — | — | — |
| [soviet-1926-population-census-recovery](skills/genealogy-research-recipes/recipes/soviet-1926-population-census-recovery.md) | archival inventories and census returns | — | — | request | — | required |
| [soviet-bezbozhnik-press-evidence](skills/genealogy-research-recipes/recipes/soviet-bezbozhnik-press-evidence.md) | historical periodical catalogues and issues | — | — | — | — | — |
| [soviet-civilian-forced-labor-record-recovery](skills/genealogy-research-recipes/recipes/soviet-civilian-forced-labor-record-recovery.md) | wartime lists and archival descriptions by historical place | — | — | request | — | required |
| [soviet-housing-allocation-evidence](skills/genealogy-research-recipes/recipes/soviet-housing-allocation-evidence.md) | historical housing legislation and public historical finding aids | — | — | — | — | — |
| [soviet-personal-file-recovery](skills/genealogy-research-recipes/recipes/soviet-personal-file-recovery.md) | record catalogues and original images | — | — | request | — | required |
| [soviet-wartime-military-family-benefits](skills/genealogy-research-recipes/recipes/soviet-wartime-military-family-benefits.md) | historical statutes and archival finding aids for family benefit papers | — | — | — | — | — |
| [soviet-wartime-mobilization-deferment-records](skills/genealogy-research-recipes/recipes/soviet-wartime-mobilization-deferment-records.md) | wartime decrees and employer or commissariat finding aids | — | — | — | — | — |
| [spanish-civil-parish-record-routing](skills/genealogy-research-recipes/recipes/spanish-civil-parish-record-routing.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [spanish-language-civil-act-reading](skills/genealogy-research-recipes/recipes/spanish-language-civil-act-reading.md) | record catalogues and original images | — | — | request | — | required |
| [spanish-surname-evidence](skills/genealogy-research-recipes/recipes/spanish-surname-evidence.md) | historical registers, legal texts and public catalogues | — | — | — | — | — |
| [stafford-county-early-record-recovery](skills/genealogy-research-recipes/recipes/stafford-county-early-record-recovery.md) | public documentation, catalogues and historical sources | — | — | — | — | — |
| [state-archives-county-records-guides](skills/genealogy-research-recipes/recipes/state-archives-county-records-guides.md) | state archives county guides, catalogues and finding aids, FamilySearch catalogue, digitized county record books, historical society holdings lists | — | — | — | — | — |
| [state-legislative-private-act-petitions](skills/genealogy-research-recipes/recipes/state-legislative-private-act-petitions.md) | record catalogues and original images | — | — | request | — | required |
| [state-of-franklin-record-recovery](skills/genealogy-research-recipes/recipes/state-of-franklin-record-recovery.md) | public documentation and historical records | — | — | — | — | — |
| [stockholm-historical-property-ownership](skills/genealogy-research-recipes/recipes/stockholm-historical-property-ownership.md) | public catalogues and historical record images | — | — | — | — | — |
| [stockholm-merchant-and-estate-record-recovery](skills/genealogy-research-recipes/recipes/stockholm-merchant-and-estate-record-recovery.md) | historical Stockholm catalogues, indexes and records | — | — | — | — | — |
| [stockholm-transkribus-historical-record-search](skills/genealogy-research-recipes/recipes/stockholm-transkribus-historical-record-search.md) | catalogues and historical records | — | — | — | — | — |
| [sunzha-cossack-household-list-recovery](skills/genealogy-research-recipes/recipes/sunzha-cossack-household-list-recovery.md) | historical archive catalogues and household lists | — | — | — | — | — |
| [surname-distribution-locality-leads](skills/genealogy-research-recipes/recipes/surname-distribution-locality-leads.md) | record catalogues and original images | — | — | third-party-tool | — | required |
| [svenska-herrgardar-estate-and-owner-search](skills/genealogy-research-recipes/recipes/svenska-herrgardar-estate-and-owner-search.md) | Svenska herrgårdar and historical property references | — | — | third-party-tool | — | required |
| [sveriges-dodbok-death-index-recovery](skills/genealogy-research-recipes/recipes/sveriges-dodbok-death-index-recovery.md) | Swedish historical death index and its edition documentation | — | — | third-party-tool | — | required |
| [swedish-apartment-plans-and-unit-identifiers](skills/genealogy-research-recipes/recipes/swedish-apartment-plans-and-unit-identifiers.md) | public historical building catalogues and plans | — | — | — | — | — |
| [swedish-building-protection-records](skills/genealogy-research-recipes/recipes/swedish-building-protection-records.md) | historical finding aids and records | — | — | — | — | — |
| [swedish-cousin-marriage-dispensation](skills/genealogy-research-recipes/recipes/swedish-cousin-marriage-dispensation.md) | historical Swedish law, royal marriage applications and parish marriage registers | — | — | — | — | — |
| [swedish-era-diary-news-recovery](skills/genealogy-research-recipes/recipes/swedish-era-diary-news-recovery.md) | public source guides and the relevant material | — | — | — | — | — |
| [swedish-feast-day-date-conversion](skills/genealogy-research-recipes/recipes/swedish-feast-day-date-conversion.md) | historical calendars and liturgical tables | — | — | — | — | — |
| [swedish-funeral-print-clergy-family-recovery](skills/genealogy-research-recipes/recipes/swedish-funeral-print-clergy-family-recovery.md) | historical funeral print catalogues and diocesan finding aids | — | — | — | — | — |
| [swedish-high-court-case-recovery](skills/genealogy-research-recipes/recipes/swedish-high-court-case-recovery.md) | historical record catalogues and original images | — | — | — | — | — |
| [swedish-historical-domestic-passport-recovery](skills/genealogy-research-recipes/recipes/swedish-historical-domestic-passport-recovery.md) | public catalogues, reference works and historical records | — | — | — | — | — |
| [swedish-house-loan-insurance-and-valuation-records](skills/genealogy-research-recipes/recipes/swedish-house-loan-insurance-and-valuation-records.md) | historical finding aids and records | — | — | third-party-tool | contact | required |
| [swedish-illustrated-press-finland-views](skills/genealogy-research-recipes/recipes/swedish-illustrated-press-finland-views.md) | public catalogues, documentation and historical records | — | — | — | — | — |
| [swedish-land-title-record-recovery](skills/genealogy-research-recipes/recipes/swedish-land-title-record-recovery.md) | historical record catalogues and original images, Lantmäteriet's Min karta, Lantmäteriet's Historiska kartor, Regionarkivet's Ritningsregistret | — | — | third-party-tool, request | — | required |
| [swedish-military-record-routing](skills/genealogy-research-recipes/recipes/swedish-military-record-routing.md) | record catalogues and original images | — | — | — | — | — |
| [swedish-noble-pedigree-record-recovery](skills/genealogy-research-recipes/recipes/swedish-noble-pedigree-record-recovery.md) | historical record catalogues and original images | — | — | third-party-tool | — | required |
| [swedish-realm-1739-weights-and-measures](skills/genealogy-research-recipes/recipes/swedish-realm-1739-weights-and-measures.md) | record finding aids and transcriptions | — | — | — | — | — |
| [swedish-realm-pulpit-notice-recovery](skills/genealogy-research-recipes/recipes/swedish-realm-pulpit-notice-recovery.md) | historical record catalogues and original images | — | — | — | — | — |
| [swedish-surname-change-evidence](skills/genealogy-research-recipes/recipes/swedish-surname-change-evidence.md) | public finding aids and historical records | — | — | — | — | — |
| [swiss-historical-telephone-directory-recovery](skills/genealogy-research-recipes/recipes/swiss-historical-telephone-directory-recovery.md) | historic.localsearch and the PTT Archive | — | — | third-party-tool | — | required |
| [swiss-place-of-origin-record-recovery](skills/genealogy-research-recipes/recipes/swiss-place-of-origin-record-recovery.md) | source guides, catalogues and the relevant record or session | — | — | — | — | — |
| [synagogue-yahrzeit-plaque-evidence](skills/genealogy-research-recipes/recipes/synagogue-yahrzeit-plaque-evidence.md) | record catalogues and original images | — | — | publish | — | required |
| [taiwan-colonial-name-change-recovery](skills/genealogy-research-recipes/recipes/taiwan-colonial-name-change-recovery.md) | public source guides and historical records | — | — | request | — | required |
| [tax-roll-observation-workflow](skills/genealogy-research-recipes/recipes/tax-roll-observation-workflow.md) | record catalogues and original images | — | — | third-party-tool | contact | required |
| [texas-county-marriage-licenses-and-returns](skills/genealogy-research-recipes/recipes/texas-county-marriage-licenses-and-returns.md) | county marriage inventories and record images | — | — | request, third-party-tool | — | required |
| [texas-ranger-company-service-episodes](skills/genealogy-research-recipes/recipes/texas-ranger-company-service-episodes.md) | archival muster rolls, company diaries, county histories and newspapers | — | — | — | — | — |
| [texas-state-marriage-index-and-verification](skills/genealogy-research-recipes/recipes/texas-state-marriage-index-and-verification.md) | public source guides and historical records | — | — | request | — | required |
| [titanic-boarding-and-body-recovery](skills/genealogy-research-recipes/recipes/titanic-boarding-and-body-recovery.md) | public collections and documentation | — | — | — | — | — |
| [town-yizkor-book-recovery](skills/genealogy-research-recipes/recipes/town-yizkor-book-recovery.md) | historical book catalogues, indexes, translations and digitized volumes | — | — | third-party-tool, export | — | required |
| [translocalis-newspaper-letter-recovery](skills/genealogy-research-recipes/recipes/translocalis-newspaper-letter-recovery.md) | record catalogues and original images | — | — | third-party-tool, export | — | required |
| [treealive-migration-and-place-audit](skills/genealogy-research-recipes/recipes/treealive-migration-and-place-audit.md) | TreeAlive documentation and public interface | — | — | third-party-tool, link | — | required |
| [trove-historical-newspaper-text-correction](skills/genealogy-research-recipes/recipes/trove-historical-newspaper-text-correction.md) | Trove newspaper articles and page images | — | — | publish | — | required |
| [trumbull-history-painting-figure-evidence](skills/genealogy-research-recipes/recipes/trumbull-history-painting-figure-evidence.md) | museum object records and numbered figure keys | — | — | — | — | — |
| [tula-1812-militia-roll-recovery](skills/genealogy-research-recipes/recipes/tula-1812-militia-roll-recovery.md) | public documentation and historical records | — | — | — | — | — |
| [tula-diocesan-marriage-permission-recovery](skills/genealogy-research-recipes/recipes/tula-diocesan-marriage-permission-recovery.md) | Tula consistory inventories and historical parish registers | — | — | — | — | — |
| [tula-scribal-and-census-book-recovery](skills/genealogy-research-recipes/recipes/tula-scribal-and-census-book-recovery.md) | printed primary-source editions and manuscript finding aids | — | — | — | — | — |
| [turkish-edevlet-lineage-recovery](skills/genealogy-research-recipes/recipes/turkish-edevlet-lineage-recovery.md) | public catalogues, reference works and historical records | — | — | request, third-party-tool | — | required |
| [turku-building-drawing-recovery](skills/genealogy-research-recipes/recipes/turku-building-drawing-recovery.md) | public historical and government sources | — | — | — | — | — |
| [turku-dahlstrom-card-index-recovery](skills/genealogy-research-recipes/recipes/turku-dahlstrom-card-index-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [turku-divorce-and-remarriage-records](skills/genealogy-research-recipes/recipes/turku-divorce-and-remarriage-records.md) | public historical catalogues and original images | — | — | — | — | — |
| [tyrolean-noble-pedigree-and-armorial-recovery](skills/genealogy-research-recipes/recipes/tyrolean-noble-pedigree-and-armorial-recovery.md) | Tyrolean pedigree scans, armorial catalogues and historical registers | — | — | — | — | — |
| [uk-census-and-1939-register-interpretation](skills/genealogy-research-recipes/recipes/uk-census-and-1939-register-interpretation.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [uk-ireland-passenger-list-recovery](skills/genealogy-research-recipes/recipes/uk-ireland-passenger-list-recovery.md) | record catalogues and original images | — | — | third-party-tool | — | required |
| [ukrainian-metrical-book-portal-routing](skills/genealogy-research-recipes/recipes/ukrainian-metrical-book-portal-routing.md) | Ukrainian regional archive finding aids, public historical register portals | — | — | — | — | — |
| [ulster-freeholder-poll-records](skills/genealogy-research-recipes/recipes/ulster-freeholder-poll-records.md) | public catalogues and historical records | — | — | — | — | — |
| [ulster-muster-roll-c1630](skills/genealogy-research-recipes/recipes/ulster-muster-roll-c1630.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [ulster-plantation-holdings-and-tenants](skills/genealogy-research-recipes/recipes/ulster-plantation-holdings-and-tenants.md) | plantation documents, circa 1659 returns and estate inventories | — | — | — | — | — |
| [underground-railroad-route-and-participant-recovery](skills/genealogy-research-recipes/recipes/underground-railroad-route-and-participant-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [union-civil-war-medical-record-recovery](skills/genealogy-research-recipes/recipes/union-civil-war-medical-record-recovery.md) | public catalogues and historical records | — | — | request | — | required |
| [united-church-canada-congregation-records](skills/genealogy-research-recipes/recipes/united-church-canada-congregation-records.md) | published guides and historic records | — | — | — | — | — |
| [unknown-parentage-wato](skills/genealogy-research-recipes/recipes/unknown-parentage-wato.md) | — | — | — | export, link, publish, request, third-party-tool, upload | contact | required |
| [unna-second-world-war-memorial-books](skills/genealogy-research-recipes/recipes/unna-second-world-war-memorial-books.md) | CompGen DigiBib memorial volume and historical civil registration catalogues | — | — | — | — | — |
| [upland-court-delaware-settler-records](skills/genealogy-research-recipes/recipes/upland-court-delaware-settler-records.md) | public source guides and historical records | — | — | — | — | — |
| [us-20th-century-military-service-reconstruction](skills/genealogy-research-recipes/recipes/us-20th-century-military-service-reconstruction.md) | record catalogues and original images | — | — | request, third-party-tool, link | contact | required |
| [us-army-civil-war-court-martial-files](skills/genealogy-research-recipes/recipes/us-army-civil-war-court-martial-files.md) | public catalogues, documentation and historical records | — | — | — | — | — |
| [us-army-quartermaster-record-recovery](skills/genealogy-research-recipes/recipes/us-army-quartermaster-record-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [us-census-practical-workflows](skills/genealogy-research-recipes/recipes/us-census-practical-workflows.md) | record catalogues and original images | — | — | export, publish, third-party-tool, request | — | required |
| [us-church-record-custody](skills/genealogy-research-recipes/recipes/us-church-record-custody.md) | record catalogues and original images | — | — | request | contact | required |
| [us-civil-aviation-accident-person-recovery](skills/genealogy-research-recipes/recipes/us-civil-aviation-accident-person-recovery.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [us-civil-war-presidential-amnesty-record-recovery](skills/genealogy-research-recipes/recipes/us-civil-war-presidential-amnesty-record-recovery.md) | federal archival guides and historical pardon indexes | — | — | — | — | — |
| [us-civil-war-prisoner-record-recovery](skills/genealogy-research-recipes/recipes/us-civil-war-prisoner-record-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [us-civil-war-service-record-episodes](skills/genealogy-research-recipes/recipes/us-civil-war-service-record-episodes.md) | record catalogues and original images | — | — | third-party-tool | — | required |
| [us-consular-death-report-recovery](skills/genealogy-research-recipes/recipes/us-consular-death-report-recovery.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [us-continental-congress-delegate-records](skills/genealogy-research-recipes/recipes/us-continental-congress-delegate-records.md) | public catalogues, guides and historical records | — | — | — | — | — |
| [us-federal-civilian-personnel-record-recovery](skills/genealogy-research-recipes/recipes/us-federal-civilian-personnel-record-recovery.md) | record catalogues and original images | — | — | third-party-tool, request | — | required |
| [us-federal-court-case-file-recovery](skills/genealogy-research-recipes/recipes/us-federal-court-case-file-recovery.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [us-federal-land-entry-file-recovery](skills/genealogy-research-recipes/recipes/us-federal-land-entry-file-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [us-first-responder-memorial-records](skills/genealogy-research-recipes/recipes/us-first-responder-memorial-records.md) | Officer Down Memorial Page, National Fallen Firefighters Foundation, National Law Enforcement Officers Memorial | — | — | — | — | — |
| [us-freedpeople-record-recovery](skills/genealogy-research-recipes/recipes/us-freedpeople-record-recovery.md) | record catalogues and original images, public WikiTree categories and profiles, FamilySearch Family Tree profiles | — | — | third-party-tool | — | required |
| [us-green-book-travel-guide-recovery](skills/genealogy-research-recipes/recipes/us-green-book-travel-guide-recovery.md) | public catalogues, reference works and historical records | — | — | — | — | — |
| [us-guardianship-records](skills/genealogy-research-recipes/recipes/us-guardianship-records.md) | court record catalogues and original images | — | — | — | — | — |
| [us-historical-navy-medical-record-recovery](skills/genealogy-research-recipes/recipes/us-historical-navy-medical-record-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [us-historical-passport-application-recovery](skills/genealogy-research-recipes/recipes/us-historical-passport-application-recovery.md) | source guides, catalogues and the relevant record or session | — | — | — | — | — |
| [us-historical-weather-record-recovery](skills/genealogy-research-recipes/recipes/us-historical-weather-record-recovery.md) | public station data, historical weather and archival finding aids | — | — | — | — | — |
| [us-invention-patent-recovery](skills/genealogy-research-recipes/recipes/us-invention-patent-recovery.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [us-jewish-immigrant-arrival-and-resettlement](skills/genealogy-research-recipes/recipes/us-jewish-immigrant-arrival-and-resettlement.md) | Jewish immigration aid finding aids and historical correspondence | — | — | — | — | — |
| [us-korean-war-missing-personnel-recovery](skills/genealogy-research-recipes/recipes/us-korean-war-missing-personnel-recovery.md) | public DPAA case profiles, family guidance and memorial records | — | — | export | contact | required |
| [us-marine-corps-muster-and-wwi-unit-records](skills/genealogy-research-recipes/recipes/us-marine-corps-muster-and-wwi-unit-records.md) | source guides, catalogues and the relevant record or session | — | — | — | — | — |
| [us-merchant-seamen-record-recovery](skills/genealogy-research-recipes/recipes/us-merchant-seamen-record-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [us-midwestern-canal-record-recovery](skills/genealogy-research-recipes/recipes/us-midwestern-canal-record-recovery.md) | public catalogues, reference works and historical records | — | — | — | — | — |
| [us-military-headstone-application-recovery](skills/genealogy-research-recipes/recipes/us-military-headstone-application-recovery.md) | record catalogues and original images | — | — | — | — | — |
| [us-military-pension-file-recovery](skills/genealogy-research-recipes/recipes/us-military-pension-file-recovery.md) | record catalogues and original images | — | — | request | — | required |
| [us-military-service-type-record-routing](skills/genealogy-research-recipes/recipes/us-military-service-type-record-routing.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [us-national-archives-finding-aids-and-microfilm](skills/genealogy-research-recipes/recipes/us-national-archives-finding-aids-and-microfilm.md) | source guides, catalogues and the relevant record or session | — | — | third-party-tool, request | contact | required |
| [us-new-york-erie-canal-record-recovery](skills/genealogy-research-recipes/recipes/us-new-york-erie-canal-record-recovery.md) | public catalogues, guides and historical records | — | — | — | — | — |
| [us-obituary-search-and-interpretation](skills/genealogy-research-recipes/recipes/us-obituary-search-and-interpretation.md) | newspaper archives, obituary indexes and original page images, funeral-home and public memorial pages | — | — | third-party-tool | contact | required |
| [us-oss-personnel-file-recovery](skills/genealogy-research-recipes/recipes/us-oss-personnel-file-recovery.md) | public source guides and historical records | — | — | third-party-tool, request | — | required |
| [us-period-law-record-reading](skills/genealogy-research-recipes/recipes/us-period-law-record-reading.md) | record catalogues and original images, published court opinions | — | — | — | — | — |
| [us-postal-mail-contract-recovery](skills/genealogy-research-recipes/recipes/us-postal-mail-contract-recovery.md) | public catalogues and historical records | — | — | — | — | — |
| [us-postmaster-appointments-and-office-sites](skills/genealogy-research-recipes/recipes/us-postmaster-appointments-and-office-sites.md) | source guides, catalogues and the relevant record or session | — | — | — | — | — |
| [us-social-security-application-recovery](skills/genealogy-research-recipes/recipes/us-social-security-application-recovery.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [us-social-security-earnings-recovery](skills/genealogy-research-recipes/recipes/us-social-security-earnings-recovery.md) | public catalogues, guides and historical records | — | — | request | — | required |
| [us-treasury-accounting-military-claims](skills/genealogy-research-recipes/recipes/us-treasury-accounting-military-claims.md) | source guides, catalogues and the relevant record or session | — | — | — | — | — |
| [us-tribal-enrollment-record-recovery](skills/genealogy-research-recipes/recipes/us-tribal-enrollment-record-recovery.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [us-vital-registration-coverage](skills/genealogy-research-recipes/recipes/us-vital-registration-coverage.md) | record catalogues and original images | — | — | request, third-party-tool | contact | required |
| [us-war-babes-military-record-request](skills/genealogy-research-recipes/recipes/us-war-babes-military-record-request.md) | public catalogues, guides and historical records | — | — | request | — | required |
| [us-world-war-ii-draft-card-reading](skills/genealogy-research-recipes/recipes/us-world-war-ii-draft-card-reading.md) | public source guides and historical records | — | — | request | — | required |
| [us-world-war-ii-missing-personnel-recovery](skills/genealogy-research-recipes/recipes/us-world-war-ii-missing-personnel-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [us-wwi-va-master-index-benefits](skills/genealogy-research-recipes/recipes/us-wwi-va-master-index-benefits.md) | FamilySearch collection descriptions and card images, National Archives finding aids and disposition schedules, historical statutes | — | — | third-party-tool, request | — | required |
| [usa-immigration-search-recovery](skills/genealogy-research-recipes/recipes/usa-immigration-search-recovery.md) | record catalogues and original images | — | — | request, third-party-tool | — | required |
| [vanished-and-relocated-house-reconstruction](skills/genealogy-research-recipes/recipes/vanished-and-relocated-house-reconstruction.md) | record finding aids and transcriptions | — | — | — | — | — |
| [vatican-wartime-civilian-inquiries](skills/genealogy-research-recipes/recipes/vatican-wartime-civilian-inquiries.md) | public catalogues and historical record images | — | — | — | — | — |
| [vaud-foundling-baptism-and-naming-records](skills/genealogy-research-recipes/recipes/vaud-foundling-baptism-and-naming-records.md) | source guides, catalogues and the relevant record or session | — | — | — | — | — |
| [vcf-king-close-kinship](skills/genealogy-research-recipes/recipes/vcf-king-close-kinship.md) | public software documentation | bcftools, PLINK 1.9, KING | — | — | — | — |
| [vienna-death-inspection-record-recovery](skills/genealogy-research-recipes/recipes/vienna-death-inspection-record-recovery.md) | Familia Austria, Wiener Archivinformationssystem, FamilySearch | — | — | request | — | required |
| [vienna-jewish-emigration-questionnaires](skills/genealogy-research-recipes/recipes/vienna-jewish-emigration-questionnaires.md) | public catalogues and historical records | — | — | third-party-tool | — | required |
| [vietnamese-gia-pha-recovery](skills/genealogy-research-recipes/recipes/vietnamese-gia-pha-recovery.md) | public catalogues and historical records | — | — | — | contact | required |
| [virginia-1624-1625-muster-household-reconstruction](skills/genealogy-research-recipes/recipes/virginia-1624-1625-muster-household-reconstruction.md) | public finding aids and historical records | — | — | — | — | — |
| [virginia-douglas-register-recovery](skills/genealogy-research-recipes/recipes/virginia-douglas-register-recovery.md) | genealogy catalogues and historical register editions | — | — | third-party-tool | — | required |
| [virginia-ordinary-license-and-site-recovery](skills/genealogy-research-recipes/recipes/virginia-ordinary-license-and-site-recovery.md) | public catalogues and historical records | — | — | — | — | — |
| [virginia-parish-processioning-records](skills/genealogy-research-recipes/recipes/virginia-parish-processioning-records.md) | historical finding aids and records | — | — | — | — | — |
| [virginia-revolutionary-public-service-claims](skills/genealogy-research-recipes/recipes/virginia-revolutionary-public-service-claims.md) | record catalogues and original images | — | — | — | contact | required |
| [vorarlberg-igal-record-routing](skills/genealogy-research-recipes/recipes/vorarlberg-igal-record-routing.md) | IGAL documentation and journals, Matricula | — | — | third-party-tool | — | required |
| [war-of-1812-american-prisoner-recovery](skills/genealogy-research-recipes/recipes/war-of-1812-american-prisoner-recovery.md) | public catalogues and historical records | — | — | — | — | — |
| [warsaw-jdc-relief-records](skills/genealogy-research-recipes/recipes/warsaw-jdc-relief-records.md) | public source guides and historical records | — | — | — | — | — |
| [wayback-genealogy-site-recovery](skills/genealogy-research-recipes/recipes/wayback-genealogy-site-recovery.md) | public source guides and historical records | — | Wayback Machine browser extension | third-party-tool, publish, link | — | required |
| [wayne-county-ohio-library-record-routing](skills/genealogy-research-recipes/recipes/wayne-county-ohio-library-record-routing.md) | library database listings, newspaper title and issue listings, and digital collection catalogues | — | — | third-party-tool | — | required |
| [webtrees-shared-note-tagging](skills/genealogy-research-recipes/recipes/webtrees-shared-note-tagging.md) | webtrees | — | — | publish | — | required |
| [welsh-patronymic-and-fixed-surname-transition](skills/genealogy-research-recipes/recipes/welsh-patronymic-and-fixed-surname-transition.md) | public source guides and historical records | — | — | — | — | — |
| [wesel-citizenship-school-and-church-accounts](skills/genealogy-research-recipes/recipes/wesel-citizenship-school-and-church-accounts.md) | Wesel publication lists and archival finding aids | — | — | — | contact | required |
| [western-states-marriage-index-recovery](skills/genealogy-research-recipes/recipes/western-states-marriage-index-recovery.md) | BYU–Idaho and FamilySearch marriage index and collection guides | — | — | third-party-tool | — | required |
| [westphalia-lippe-jewish-dissenter-registers](skills/genealogy-research-recipes/recipes/westphalia-lippe-jewish-dissenter-registers.md) | JuWeL search and North Rhine-Westphalia archive guides | — | — | third-party-tool | — | required |
| [wieliczka-census-family-reconstruction](skills/genealogy-research-recipes/recipes/wieliczka-census-family-reconstruction.md) | public catalogues, guides and historical records | — | — | — | — | — |
| [wikitree-1776-sticker-repair](skills/genealogy-research-recipes/recipes/wikitree-1776-sticker-repair.md) | public source guides and historical records | — | — | — | — | — |
| [wikitree-api-relationship-review](skills/genealogy-research-recipes/recipes/wikitree-api-relationship-review.md) | WikiTree API documentation and authorised historical profile results | — | — | third-party-tool | — | required |
| [wikitree-cc7-missing-links-worklist](skills/genealogy-research-recipes/recipes/wikitree-cc7-missing-links-worklist.md) | public source guides and historical records | — | — | third-party-tool | — | required |
| [wikitree-cemetery-category-audit](skills/genealogy-research-recipes/recipes/wikitree-cemetery-category-audit.md) | cemetery reports, categories and burial evidence | — | — | — | — | — |
| [wikitree-christmas-tree-profile-audit](skills/genealogy-research-recipes/recipes/wikitree-christmas-tree-profile-audit.md) | public source guides and historical records | — | WikiTree Browser Extension | third-party-tool | — | required |
| [wikitree-cross-site-identifier-links](skills/genealogy-research-recipes/recipes/wikitree-cross-site-identifier-links.md) | public profile endpoints, identifier catalogue and platform help | — | — | link | — | required |
| [wikitree-dna-relationship-review](skills/genealogy-research-recipes/recipes/wikitree-dna-relationship-review.md) | WikiTree DNA views and Relationship Finder | — | — | third-party-tool | — | required |
| [wikitree-dna-tester-links](skills/genealogy-research-recipes/recipes/wikitree-dna-tester-links.md) | wikitree, familytreedna, gedmatch, mitoydna, authorized autosomal match lists | — | — | link, third-party-tool | — | required |
| [wikitree-duplicate-profile-review](skills/genealogy-research-recipes/recipes/wikitree-duplicate-profile-review.md) | public source guides and historical records | — | — | third-party-tool, link | contact | required |
| [wikitree-extension-profile-evidence-audit](skills/genealogy-research-recipes/recipes/wikitree-extension-profile-evidence-audit.md) | historical WikiTree profiles and their sources | — | WikiTree Browser Extension | third-party-tool, publish | — | required |
| [wikitree-fan-chart-sourcing-audit](skills/genealogy-research-recipes/recipes/wikitree-fan-chart-sourcing-audit.md) | published guides and historic records | — | — | third-party-tool | — | required |
| [wikitree-living-notables-profile-access](skills/genealogy-research-recipes/recipes/wikitree-living-notables-profile-access.md) | existing WikiTree profiles and public help | — | — | — | contact | required |
| [wikitree-one-name-study-worklists](skills/genealogy-research-recipes/recipes/wikitree-one-name-study-worklists.md) | WikiTree | — | — | — | — | — |
| [wikitree-plus-profile-search](skills/genealogy-research-recipes/recipes/wikitree-plus-profile-search.md) | WikiTree, WikiTree+ | — | — | third-party-tool, publish, request | — | required |
| [wikitree-profile-revision-audit](skills/genealogy-research-recipes/recipes/wikitree-profile-revision-audit.md) | public WikiTree profile history | — | — | — | — | — |
| [wikitree-record-annotation-audit](skills/genealogy-research-recipes/recipes/wikitree-record-annotation-audit.md) | historical register images and WikiTree profiles | — | WikiTree Record Annotator | third-party-tool | — | required |
| [wikitree-sourcer-record-and-reference-search](skills/genealogy-research-recipes/recipes/wikitree-sourcer-record-and-reference-search.md) | authorized historical profiles and record pages | — | WikiTree Sourcer | third-party-tool | — | required |
| [wikitree-suggestions-profile-audit](skills/genealogy-research-recipes/recipes/wikitree-suggestions-profile-audit.md) | public suggestions reports, public historical profiles and original records | — | — | publish | — | required |
| [worcestershire-quarter-sessions-order-book-recovery](skills/genealogy-research-recipes/recipes/worcestershire-quarter-sessions-order-book-recovery.md) | public source guides and historical records | — | — | — | — | — |
| [world-war-one-us-navy-record-recovery](skills/genealogy-research-recipes/recipes/world-war-one-us-navy-record-recovery.md) | public catalogues and historical records | — | — | — | — | — |
| [world-war-two-us-navy-battle-records](skills/genealogy-research-recipes/recipes/world-war-two-us-navy-battle-records.md) | public catalogues, documentation and historical records | — | — | third-party-tool, request | — | required |
| [wpa-county-records-inventories](skills/genealogy-research-recipes/recipes/wpa-county-records-inventories.md) | historical inventories and bibliographic catalogs, county and state archives series descriptions | — | — | — | contact | required |
| [wuerttemberg-church-administration-records](skills/genealogy-research-recipes/recipes/wuerttemberg-church-administration-records.md) | public church archive finding aids and historical scans | — | — | — | — | — |
| [wwii-liberated-prisoner-questionnaire-recovery](skills/genealogy-research-recipes/recipes/wwii-liberated-prisoner-questionnaire-recovery.md) | Ancestry’s liberation-questionnaire collection, War Office WO 344 finding aids and form images | — | — | third-party-tool | — | required |
| [wyoming-valley-susquehanna-company-claims](skills/genealogy-research-recipes/recipes/wyoming-valley-susquehanna-company-claims.md) | source guides, catalogues and the relevant record or session | — | — | — | — | — |
| [xdna-phasing-judgment](skills/genealogy-research-recipes/recipes/xdna-phasing-judgment.md) | — | — | — | third-party-tool | contact | required |
| [ydna-mtdna-interpretation](skills/genealogy-research-recipes/recipes/ydna-mtdna-interpretation.md) | — | — | — | third-party-tool, upload | contact | required |
| [zamoyski-estate-german-colonist-records](skills/genealogy-research-recipes/recipes/zamoyski-estate-german-colonist-records.md) | public catalogues, guides and historical records | — | — | — | — | — |
| [zeitpunkt-nrw-newspaper-search-recovery](skills/genealogy-research-recipes/recipes/zeitpunkt-nrw-newspaper-search-recovery.md) | historical newspapers and title inventories | — | — | third-party-tool | — | required |
| [zotero-genealogy-source-file-recovery](skills/genealogy-research-recipes/recipes/zotero-genealogy-source-file-recovery.md) | public source guides and historical records | — | Zotero Connector | upload, request, third-party-tool, export | — | required |
| [zvenigorod-podolsk-archival-guide-recovery](skills/genealogy-research-recipes/recipes/zvenigorod-podolsk-archival-guide-recovery.md) | public catalogues, reference works and historical records | — | — | — | — | — |
<!-- recipe-capabilities:end -->

</details>

## About the guides

Each guide lists sources. The [provenance report](https://github.com/Kinprove/genealogy-research-recipes/blob/main/PROVENANCE.md)
shows which sources have been reviewed and which are still pending.

This [Agent Skill](https://code.claude.com/docs/en/skills) includes an optional offline
name lookup script in some packages. Git installations also include development files
such as tests, evaluations and CI tooling. They sit outside the skill folder, so the Skills
CLI and skill hubs copy only the skill itself. The plugin never runs them. The ClawHub
package and release distributions leave them out.

The skill states its release date. When an installed copy is more than a week old, the agent
mentions once per conversation that a newer version may exist and how to update.

In a project that has its own skills or tool guides, an agent can answer a genealogy question
without loading this skill. To have it load the skill first, add a line such as this to the
project's own instructions, for example `CLAUDE.md` or `AGENTS.md`:

```text
For any genealogy research question, load the genealogy-research-recipes skill first, before a project tool guide, and load it again after the conversation has been summarized.
```

## Evaluation

CI checks every change offline: each recipe is reachable from the skill, every link resolves,
and the safeguards that the test cases rely on still appear in the recipes. A second suite gives
an agent synthetic research questions and checks that it opens the right recipes and follows
their safeguards. It runs on demand, not for every release; CI installs the plugin in OpenClaw,
registers it in Hermes when the Hermes integration changes and for each release, only validates
the Claude and ClawHub packages, and does not run Codex. Commands, rules and recorded results: [docs/evaluation.md](https://github.com/Kinprove/genealogy-research-recipes/blob/main/docs/evaluation.md).

## Kinprove MCP (optional)

With a Kinprove account, connect `https://api.kinprove.io/mcp/v1` to let your assistant read,
change or delete project data within the access you grant. Your AI provider receives the data
your assistant retrieves, as described in
[section 16 of Kinprove’s privacy policy](https://kinprove.io/privacy).

## Who publishes this

Kinprove Ltd, registered in Ireland under company number 826270, publishes these recipes and runs
[kinprove.io](https://kinprove.io). Its registered office is in the
[Kinprove privacy policy](https://kinprove.io/privacy). Contact: <hola@kinprove.io>.

## Contributing and reporting problems

For corrections and installation failures, use the [issue templates](https://github.com/Kinprove/genealogy-research-recipes/issues/new/choose).
Report security or privacy problems privately as described in [SECURITY.md](https://github.com/Kinprove/genealogy-research-recipes/blob/main/SECURITY.md).
Local checks and contribution guidance are in [CONTRIBUTING.md](https://github.com/Kinprove/genealogy-research-recipes/blob/main/CONTRIBUTING.md).

## License

[FSL-1.1-MIT](LICENSE), © 2026 Kinprove. Each version becomes MIT two years after its release; the
dates are in the [release history](skills/genealogy-research-recipes/CHANGELOG.md). Third-party
material quoted or adapted in the recipes, and the Beider name data, are not licensed by Kinprove:
see [NOTICE](https://github.com/Kinprove/genealogy-research-recipes/blob/main/NOTICE).

How Kinprove reads the licence (the [LICENSE](LICENSE) text governs). Allowed:

- distributing the unmodified package, with LICENSE and NOTICE, through plugin marketplaces and
  catalogs;
- running the recipes in an AI assistant, or offering them as an installable plugin in one,
  including on paid plans;
- personal, educational and research use;
- professional genealogists using the recipes in their research for clients.

A commercial genealogy or DNA product or service that builds the recipes into what it offers its
own customers, for example its own research assistant, needs a licence from Kinprove until that
version becomes MIT. Licence requests, questions, and rights holders' requests to rewrite or remove
a passage: <hola@kinprove.io>.

Release and publishing notes, including the locked `ci-tools` install:
[MAINTAINERS.md](https://github.com/Kinprove/genealogy-research-recipes/blob/main/MAINTAINERS.md).

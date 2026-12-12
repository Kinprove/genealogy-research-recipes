# Maintainer notes

## Source and claim provenance

The [provenance report](PROVENANCE.md) lists reviewed current-state claims and
remaining migration debt. The [migration decision](docs/provenance-ledger.md)
explains the evidence boundary and deferred private-export integration.

Each recipe's ledger is `provenance/<recipe-id>.yml` at the repository root,
outside the skill folder, so it neither ships with the skill nor reaches the
assistant. The `sources/<recipe-id>.md` sidecar holds only the prose bibliography
and Credits. It records evidence, not its own edit history: no heading that dates
when sources were added and no note such as "the recipe text was not changed".
That history belongs in the pull request. In the ledger, `schema: 1`, `sources:`
and `claims:` are literal lines; each list item is one JSON object. Duplicate keys
and IDs are errors. Keep source URLs byte-exact: case, query order, escaping and fragments matter. Existing IDs
stay stable, including gaps; numbered bibliographies use `N1`, unlabelled bullets
`B1`, and separately retained additions `H3-addition-1` in their ledgers.

To review a source, set `review` to `reviewed`, classify `kind` and `access`, and
record the actual retrieval date and an exact, dated `basis` from the bibliography.
Do not equate publication or archive-capture dates with retrieval. `unknown`
means no reviewed access record; preserve unknown rights as null. Separate bundled
URLs into distinct bibliography entries before giving them an access status.
`entry_sha256` binds the full parsed entry, including its limitations; use the
`source_entries()` and `digest()` functions in `scripts/provenance.py` after an
intentional edit. Updating a digest is not a source recheck.

To review a claim, retain its ID, set `review` to `reviewed`, classify its `kind`
and `stated_as`, and record a unique, exact paragraph `anchor` and its source IDs.
The paragraph's markers must match those IDs. `--write` generates each source's
reverse `claims` list in claim order; `--check` rejects drift. A non-read source requires an `observation`,
a dagger on its marker and visible attributed/limited-access wording. Partial
reads require a visible qualification. A factual claim cannot use a pending
source. Checks validate the representation; review must still establish that
the cited source supports each statement in the paragraph.

Only prose citations, dates and qualifications count. The pinned `markdown-it`
and `parse5` parsers extract rendered prose; code, comments, HTML attributes and
Markdown link destinations/titles (including reference definitions) cannot supply
evidence. Visible link labels remain available. Every supporting source needs
at least one nonempty citation context. Raw anchors and hashes remain exact;
sentence checks use offsets within the parsed prose, not within the raw anchor.

For `platform-ui`, `fee`, `portal-availability` and `custody`, record `checked`
and a separate `[S1 @YYYY-MM-DD]` marker for each supporting source. Every dated
marker in the paragraph must show the `checked` date, including a source's
repeated markers. A claim without a `checked` date carries no dated marker.
Fees and portal availability expire after 90 days; platform UI and custody after 180.
History, methods and examples have no automatic expiry. These claim dates do
not replace the catalog header's independently enforced platform check. From 30
days before a claim expires, `provenance.py --check` prints one warning that
lists every such claim; in CI it appears as a warning annotation on the run.

New or changed factual/cited paragraphs need ledger entries. The detector catches
domains, currency, selected current-state phrases and custodian names; it cannot
discover every factual assertion. New source entries must also be reviewed.
The fixed `tests/provenance_legacy.json` fingerprints only the initial pending
records. Do not add exceptions or reset it to make an edit pass. Regeneration
prunes resolved exceptions but cannot enroll new ones. CI also compares the
inventory with the base commit (`--legacy-base`) and fails when a change adds a
key or alters a fingerprint, so a hand edit cannot enroll one either:

```sh
npm ci --prefix tests/markdown-links --ignore-scripts
python3 scripts/provenance.py --write
python3 scripts/provenance.py --check --legacy-base "$(git merge-base origin/main HEAD)"
python3 -B -m unittest discover -s tests -p 'test_provenance.py'
```

`--import-legacy` is a one-time migration command and refuses an existing
inventory or ledger. Normal write/check commands validate the entire candidate
before changing files. No command fetches URLs, changes statuses, advances dates
or enrolls new exceptions. #95 closed on the structural scope recorded in the
migration decision's closeout: a legacy record is reviewed when an edit changes
it, not in a bulk pass.

## Recipe headers and generated routing

Every file in `skills/genealogy-research-recipes/recipes/`, including the citation
and research-log references, starts with a YAML 1.2 header. Each line is a key
and a JSON-encoded value: quote strings and use JSON arrays/objects. This YAML
subset is deliberately strict so every supported host can validate it with
Python's standard library. Multiline YAML, implicit dates and duplicate keys
are rejected. The schema is enforced by
[`scripts/recipe_catalog.py`](scripts/recipe_catalog.py).

| Field | Contract |
| --- | --- |
| `id`, `title`, `summary` | Filename stem, exact first heading without the `Recipe:` prefix, and routing summary. The summary is the recipe's entry in its topic file under `references/`, one sentence of at most 30 words that says what question it answers and where it applies, with no workflow count, version list or date. |
| `kind` | `judgment`, `platform` (procedures for named tools/sites), or `records` (record types and custody). |
| `scope` | `platforms` and `tasks` string lists. `tasks` are routing phrases that the summary does not already contain; the agent sees them in the header when it opens the recipe. `tasks` may be empty. |
| `privacy` | `none`, `living-person`, `genetic-self`, or `genetic-third-party`. This describes the gated data, not permission. |
| `gates` | `privacy-transfer` for any extension, data-transfer or contact action; otherwise empty. |
| `guardrails` | Nonempty list of `{id, text}` objects; IDs are globally unique. Each `text` is an exact excerpt of the recipe body (whitespace runs count as one space). The first rule is the recipe's core guardrail. |
| `handoff` | Recipe IDs to consult next; all must exist. Local recipe links and code filenames are also checked. |
| `checked`, `checked_basis` | ISO date and an exact dated excerpt from the source sidecar, or both `null` when no dated check is recorded. |
| `capabilities` | String lists for `browse`, `local_script`, `extensions`, `data_transfer`, and `contact`. Described actions, not automatically executed tools. |
| `router` | `section` (a linked topic in `SKILL.md`, a `###` heading in the README list), topic `group` (a `##` heading in the topic file, a `####` heading in the README list), and globally unique integer `order`. In order, each section and each group forms one unbroken run, so each gets one heading. See the placement rules below. |

Use `text` for guardrails because existing rules include both prohibitions and
positive obligations; a `never` key would invert a rule such as “preserve the
original locator.” Because a guardrail quotes the body, the catalog check fails
when an edit removes or rewords the quoted passage; update the header excerpt in
the same change.
The generator removes the second hand-maintained routing copy; it does not
replace review of the recipe's claims.

Place each recipe with the first rule that fits:

1. A DNA recipe goes under DNA, including a recipe for one DNA site or tool.
2. A recipe for one country or region goes under that country or region. Records
   that span two parts of one region go to that region's shared group, such as
   Shared British and Irish records. Jewish records keep one group in Central and
   Eastern Europe, because they cross borders there; a Jewish recipe for one
   jurisdiction's record series stays with that jurisdiction.
3. A recipe for one genealogy platform or tree program (Ancestry, FamilySearch,
   MyHeritage, WikiTree, Geni, Find a Grave and similar) goes under that platform.
   Newspaper archives and other specialist databases go with their record type
   under rule 4.
4. Everything else goes under Research method or Records by type, including
   newspapers, libraries, maps and recipes that cross regions with no shared group.

Inside the United States, a recipe goes under Colonial and Revolutionary era when
the events it researches happened in that period, even if later records prove
them; otherwise it goes under its record type.

Copy an existing section and group name exactly: a new name adds a new heading to
both lists. Inside a group, the recipes a reader should open first come first and
the others follow by id. Orders step by 10, so a new recipe can take a free number
at its place.

`checked` is a dated source check, not a claim that every procedure was tested
in a live account. The migration conservatively uses the oldest explicit check
found in each source sidecar. Publication dates and archive-capture dates do
not count as checks. Source limitations, including summary-only and historical
checks, still apply. Platform checks expire after **90 days**, against the UTC
date, and fail CI; recheck the relevant documentation and update its evidence
before updating the header. Do not roll dates forward merely to pass the check.
From 30 days before the first expiry, `recipe_catalog.py --check` prints one
warning that lists every platform recipe due; in CI it appears as a warning
annotation on the run.

Keep material source limitations beside the affected claim in the recipe as well
as in its source sidecar. Distinguish a search-result extract, an unread page, a
publisher's description and a source actually read. If another inspected source
supports the claim, cite that support explicitly. Review this at claim level:
keywords such as `403` or `search-result` can describe an earlier failed fetch
followed by a successful reading, and do not by themselves make a claim unverified.

A recipe tells the assistant what to do, check or record. A single reported case,
such as a presenter's own family item, one researcher's find or one forum account,
enters a recipe only for what it changes there. Keep its lesson, not its story:

- State the rule, the alternatives it names and the citation. Add one clause only
  when the case supplies an action or an alternative that the rule lacks.
- Do not rest a positive, numeric or frequency claim on one unverified case. Cite
  a source that supports it, or leave it out.
- Keep values the assistant uses and a dated report of undocumented platform
  behaviour paired with a check of the user's own account.
- Keep a counterexample that shows a tempting inference failing, as one sentence
  with its citation. In a pilot, removing one such sentence led a model into the
  trap it warns about ([report](reports/issue-389-single-case-pilot.md)).
- Leave motivating links and who said what to the source sidecar.

The reviewed `tests/privacy_gate_inventory.json` remains independent. Its
actions must be declared in the header (`contact` for contact steps,
`data_transfer` for the other checkpoint kinds). A new outbound step needs its
checkpoint and inventory entry as well as its capability declaration. The
privacy gate applies even to an action absent from this inventory or header.

After editing headers, regenerate and validate:

```sh
python3 scripts/recipe_catalog.py --write
python3 scripts/recipe_catalog.py --check
python3 -B -m unittest discover -s tests -p 'test_*.py'
```

The generator owns the marked regions of `SKILL.md` and `README.md` and all Markdown
under `skills/genealogy-research-recipes/references/`. Edit shared instructions outside
the markers directly. Each recipe has one row in the topic for its header. The path in
that row starts at the skill folder. Keep filenames stable in `TOPICS` when labels
change. Use `SEE_ALSO` for a likely alternate starting group. The generator links
it to the target’s main group. Review and remove obsolete topic files explicitly.
Check the entry text and topic sizes after generation. The Hermes integration exercises
the actual inline result as well as native discovery. Tests reject
a dangling recipe, duplicate rule ID, missing privacy declaration, expired platform
check or generated-output drift.

The Markdown CI job also checks relative links in every tracked Markdown file,
including heading fragments, images and reference links. Run it locally with:

```sh
npm ci --prefix tests/markdown-links --ignore-scripts
npm test --prefix tests/markdown-links
```

The check resolves paths offline and uses `github-slugger` for heading IDs,
including Unicode and duplicate headings. Code examples and front matter are
excluded. Non-Markdown resources are checked for existence; their format-specific
fragments (such as PDF page numbers) are left alone. The dependencies and lockfile
live in the private `tests/markdown-links` package; installed plugins and the
release version script do not need them.

For a **new** recipe, prepare its reviewed body and a complete header object
as JSON, plus its source sidecar and any privacy-inventory entries, then use:

```sh
python3 scripts/recipe_catalog.py --export-body /path/to/reviewed-body.md --metadata /path/to/header.json
```

This export emits the header and regenerates the generated regions after validating
the candidate with the entire catalog. It refuses to overwrite a public recipe.
An upstream draft exporter may produce the body first; pass that body through
this step before committing it here. Existing public recipes are edited in
place, preserving their headers and public corrections.

Use relative Markdown links for bundled files in recipes and `SKILL.md`. A
GitHub blob URL selects a separate copy and needs network access; the offline
regression suite rejects these self-repository URLs regardless of their ref.

## Locked maintainer and CI tools

Use Node 24.16 or newer (Node 24 or 26) and install the tools from the repository
root:

```sh
npm ci --prefix ci-tools --ignore-scripts
```

`ci-tools/package-lock.json` locks OpenClaw, Claude Code, markdownlint-cli2 and
ClawHub, including their transitive dependencies. Keep lifecycle scripts disabled.
The CI plugin checks, Markdown lint and ClawHub validation work without them;
optional native features of OpenClaw are outside these checks. Claude Code ships
`cli-wrapper.cjs` specifically for installs with scripts disabled: it launches
the locked platform binary directly, without the postinstall copy needed by
`.bin/claude`:

```sh
node ci-tools/node_modules/@anthropic-ai/claude-code/cli-wrapper.cjs plugin validate . --strict
ci-tools/node_modules/.bin/markdownlint-cli2 "**/*.md"
```

ClawHub validation selects the installed OpenClaw SDK explicitly; its default
would resolve the latest release. The OpenClaw runtime check installs the packed
plugin artifact so development tools are not copied into its temporary profile.

When changing a tool version, update `ci-tools/package.json`, regenerate the lock
with `npm install --prefix ci-tools --package-lock-only --ignore-scripts`, then
repeat the clean install and runtime checks. Commit both files. These tools are
development dependencies and are excluded from the published plugin artifact.

## Publishing to ClawHub

Publish future releases with the **Publish to ClawHub** workflow,
`.github/workflows/clawhub-publish.yml`. It uses GitHub OIDC trusted publishing,
with no stored ClawHub token. Publishing remains an explicit maintainer action;
creating a tag or GitHub release does not upload a package.

Trusted publishing authenticates the publishing workflow. It does not currently
give this package registry-verified artifact provenance: ClawHub's
[`buildVerification` implementation](https://github.com/openclaw/clawhub/blob/ef45a686eab29dfdb0f8655069f180200c729ff8/convex/lib/packageRegistry.ts#L518-L546)
sets `hasProvenance: false` for source-linked packages. Keep
[#230](https://github.com/Kinprove/genealogy-research-recipes/issues/230) open for
that separate gap; a green publish job is not proof that ClawHub verified the
artifact against the declared source.

### One-time trusted-publisher setup

After the workflow merges, use the locked CLI from the repository root and a
ClawHub account with management access to the existing `kinprove` package:

```sh
ci-tools/node_modules/.bin/clawhub package trusted-publisher set @kinprove/genealogy-research-recipes --repository Kinprove/genealogy-research-recipes --workflow-filename clawhub-publish.yml --json
ci-tools/node_modules/.bin/clawhub package trusted-publisher get @kinprove/genealogy-research-recipes --json
```

Verify the repository and workflow filename exactly. No GitHub environment is
configured: release-tag checks are guards within this workflow. Anyone able to
change and dispatch the workflow can change those guards.

### Preview and publish a release

Use a reviewed `vX.Y.Z` tag containing this workflow, synchronized host versions,
and a published GitHub release for that tag. Existing tags from before the
workflow merged cannot run it. Dispatch **at the tag**, so GitHub's OIDC identity,
the checked-out commit and the declared source commit agree. Dispatches from
`main` fail. Replace `vX.Y.Z` below with the intended release tag:

```sh
gh workflow run clawhub-publish.yml --repo Kinprove/genealogy-research-recipes --ref vX.Y.Z -f dry_run=true
```

Check the workflow run's validation and preview, including the exact version and
commit. A successful preview performs no upload. For a separately authorized live
release, dispatch the same tag explicitly with:

```sh
gh workflow run clawhub-publish.yml --repo Kinprove/genealogy-research-recipes --ref vX.Y.Z -f dry_run=false
```

The workflow uses the tag's locked tools with lifecycle scripts disabled, validates
the native package, verifies preview metadata, and publishes with explicit
`--family code-plugin`. Keep that family override: this repository also has Claude
manifests. The live publish names no `--owner`: ClawHub takes the owner from the
trusted-publisher configuration and rejects a trusted publish that overrides it
("Trusted publishes must not override the package owner"). Both publish commands
declare the full tag ref, `refs/tags/vX.Y.Z`: ClawHub rejects a trusted publish whose
source ref differs from the ref in the GitHub OIDC token ("Trusted publish source ref
must match the authorized source ref") and records that full ref as the source tag.
It waits for definitive publication, then inspects the
exact public version and checks package, owner, version, repository, tag and
commit. The job summary reports the registry's actual `hasProvenance` value
separately. Do not announce availability based only on submission or preview.

If ClawHub reports that the trusted publish authorization was already minted,
the workflow polls the public registry within the same 20-minute wait window.
It confirms the release only when the package, source and GitHub Actions run
all match. The workflow submits the upload once.

If the live job fails or its publication wait times out, retain the attempt ID
from the run's log and inspect the exact public version before retrying. The
publish step logs any JSON response on exit, including after a verification
failure, while preserving its original exit status:

```sh
ci-tools/node_modules/.bin/clawhub package inspect @kinprove/genealogy-research-recipes --version X.Y.Z --json
```

The upload may already exist. If the version is not public yet, resolve the
pending attempt with ClawHub before publishing again; absence from public
inspection does not prove upload failure. Do not blindly rerun that version.
Do not publish to npm merely because the package uses an npm-style scoped name.

### Rollback and exceptional manual publication

To disable future OIDC token minting, a package manager can remove the binding:

```sh
ci-tools/node_modules/.bin/clawhub package trusted-publisher delete @kinprove/genealogy-research-recipes --json
```

An exceptional manual publication needs separate authorization, a clean reviewed
release checkout, the same locked validation and explicit family/owner flags, and
secure user authentication. While the trusted-publisher binding exists,
`ci-tools/node_modules/.bin/clawhub package publish` also requires
`--manual-override-reason` on the live command. Verify definitive publication and
exact public source metadata before announcing it.

## Reproducible installs and audits

To make a direct Hermes repository install reproducible, add
`--ref <full-commit-sha>` to the install command. Public catalog inclusion does not
mean a package is maintained by the host or has received a full security audit.

The native adapters expose bundled instructions, not automatic access to your
DNA accounts or records. They do not make service calls, install an MCP server,
store credentials, send telemetry, or start background jobs. Individual recipes
can describe optional services and commands; executing those still requires the
host's appropriate tools, permissions and any service-specific credentials.

## Release distributions

`main` is the only hand-edited source. The `dist/claude-directory` and
`dist/hermes-catalog` branches are generated; never edit them by hand. Configure branch
protection so only the release distribution workflow can write to `dist/*`.

After publishing a GitHub release, `.github/workflows/dist.yml` builds all three targets
from the release tag's commit. Each changed branch tree gets one commit whose parent is
the previous distribution head; the first build creates a root commit. Identical trees
are skipped, a release older than the source of the current distribution head is
skipped for the branches (its ZIP is still uploaded), the release must already be
published, and pushes never force-update history. The workflow also attaches
`genealogy-research-recipes-<version>.zip` to the release for OpenAI. To retry, or to
rebuild the same release after changing the build rules, run the workflow manually with
the existing release tag as its `tag` input.

To inspect a release locally, use empty output directories:

```sh
python3 scripts/build_dist.py --target claude-directory --source <release-sha> --out dist/claude-directory
python3 scripts/build_dist.py --target hermes-catalog --source <release-sha> --out dist/hermes-catalog
python3 scripts/build_dist.py --target openai-plugin --source <release-sha> --out dist/openai-plugin
python3 scripts/build_dist.py --check-claude dist/claude-directory
python3 scripts/build_dist.py --check-links dist/claude-directory
python3 scripts/build_dist.py --check-links dist/hermes-catalog
python3 scripts/build_dist.py --check-links dist/openai-plugin/*.zip
```

The builder reads only `git archive <sha>`, ignoring working-tree changes and untracked
files. It fails on missing allowlisted inputs. Claude's tree omits scripts and the
`sources/` sidecars, renames each `NOTICE` to `NOTICE.md`, and points every link and path
mention of `sources/` at the same files on GitHub, pinned to the release SHA. Claude's
directory validation timed out on the full 9.4 MB tree and passed at 6.5 MB in
November 2026. The repository build rejects a Claude tree over 15 MiB. Larger
trees still need to be measured in the portal. Record each new measurement in
this paragraph. Hermes and OpenAI retain the offline
Beider helper; the OpenAI ZIP has sorted entries, fixed timestamps and fixed permissions.
The Hermes catalog page renders the Hermes tree's `README.md`, so that copy keeps only the
Hermes install steps. Each platform's install steps in `README.md` sit between
`<!-- platform:<name>:start -->` and `<!-- platform:<name>:end -->`; the build drops the
other platforms' blocks and refuses broken markers or a missing Hermes block. A README
with no markers, from a release made before them, is copied unchanged.
The checks validate Claude's file policy and relative Markdown destinations inside each
built tree (or ZIP); the repository's Markdown suite separately checks heading anchors.

After a release, update the Hermes catalog pin to the full `dist/hermes-catalog` commit,
with the release version. Disclose that it is a generated branch built by the public
workflow from the named source release SHA. Upload the release ZIP to OpenAI manually;
attaching it to GitHub does not publish a directory listing. Anthropic's directory
submission must track `dist/claude-directory`; switching that submission and configuring
branch protection are separate owner actions.

## Running the tests

Run both unit-test suites (the repository's `tests/` and the skill's own `tests/`) with:

```sh
python3 tests/run_all.py
```

It exits non-zero when a test fails or a suite collects no tests. The npm package test
skips when `npm` is not installed, except in CI.

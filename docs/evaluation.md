# Evaluation

The recipes are tested in two tiers: offline checks that run in CI on every change, and a
behavioural tier that gives an agent synthetic research questions.

## Offline tier

The offline tier runs in the existing unittest CI job. It checks that every recipe is routed,
every local recipe link and fragment resolves (also in the real npm artifact), and every case's
guardrail ID exists in a recipe header. Platform
documentation-check dates expire after 90 days; future dates fail too. The suite uses the
canonical header parser, schema, source-check evidence and generated-output checks from
[`scripts/recipe_catalog.py`](../scripts/recipe_catalog.py). Every header guardrail quotes the
recipe body. Case-specific guardrails are added to the existing headers; the catalog's first
routing rule stays first. Every platform header requires a dated source check.

```sh
python3 -B -m unittest discover -s tests -p 'test_recipe_evals.py' -v
python3 skills/genealogy-research-recipes/evals/run_evals.py --static
python3 skills/genealogy-research-recipes/evals/run_evals.py --output eval-results
```

## Behavioural tier

The [29 cases](../skills/genealogy-research-recipes/evals/cases/) use synthetic materials.
Twelve specify a `topic_target`. Together they cover all ten topics. On a two-level catalog,
the target row must have reached the agent before it requests the recipe. A parallel request,
a heading alone or a later topic read fails this check. Calls from one assistant message
count as parallel even if the CLI interleaves results. A direct handoff is useful during
research but cannot demonstrate topic selection in these twelve cases.
On older snapshots the inline catalog
provides those rows. The runner supplies `SKILL.md` to Claude Code as system instructions,
so a pass cannot establish automatic skill selection. Check that separately in the host.
Routing and regex checks must pass three of three samples; at least two samples must pass
all rubric questions. A rubric question marked `strict` must also pass in three of three samples:
it replaces a regex when wording cannot separate a violation from a quoted counterexample. A
denied read, missing sample, invalid judge response or timeout cannot pass. Task recipes must be
read in full; judgment recipes may be read at their rules sections.
Recipes named in `read_sections` are mandatory supplements, except alternatives selected by
`any_of`. Cases bind required judgment sections to returned body-line spans: opening only a title or
Goal cannot satisfy them. Denied, unfinished and out-of-scope reads fail even after another
successful read. A subset replay checks the saved fixtures used by that subset.
`optional_read_sections` binds the rules of additional judgment recipes when opened; it does
not require those additional routes. Their rules still need complete coverage.
Questions in the rubric are bound to exact recipe sentences and their current body line numbers.
Clarification cases must stop at one focused question and a brief reason, waiting for the
user's answer before any source list or workflow. They have no rubric question: the judge's
clarification verdict is their check and must pass in three of three samples. Their summary
reports the rubric as not applicable (`null`) and counts the clarification passes.
The `.yaml` cases use JSON syntax, a YAML 1.2 subset; headers use the strict subset described
in [MAINTAINERS.md](../MAINTAINERS.md). The offline tier needs only Python's standard library.
Evaluation tooling and fixtures are development files. An install from this Git repository
copies them, but the plugin never runs them. The ClawHub package and the release distributions
leave them out.

## Running the model workflow

[The model workflow](../.github/workflows/behavioural-evals.yml) runs manually and on
same-repository PRs with the `behavioural-evals` label. Adding that label starts a run. While the
label stays on the PR, each push or reopen starts a fresh run. Adding any other label neither
starts nor cancels an evaluation. Fork PRs skip the workflow; without the
`ANTHROPIC_API_KEY` repository secret it reports a credential skip, not a model pass. The
optional `EVAL_MODEL` and `EVAL_JUDGE_MODEL` repository variables (locally `--model` and
`--judge-model`) select the models; otherwise the CLI's built-in default model answers, because
user settings are not read. Pin them for comparisons across model updates; each CLI transcript
records the actual resolved model. Full assistant
and judge transcripts, answers, case contracts and the skill hash are retained as artifacts
for 30 days.

By default each assistant and judge call is isolated from the local Claude Code configuration: no user,
project or local settings, no CLAUDE.md files, no auto memory, no plugin skills or commands, and
no inherited `CLAUDE*` or `ANTHROPIC*` variable or `MAX_THINKING_TOKENS` other than
`CLAUDE_CONFIG_DIR`, `ANTHROPIC_API_KEY` and `CLAUDE_CODE_OAUTH_TOKEN`. Claude Code's built-in
plugins remain. Locally, an authenticated CLI works without an API key; set `CLAUDE_CONFIG_DIR`
to use another login. A usage limit fails the affected samples with the CLI's own message; rerun
those cases with `--case` into a new output directory.

For a manual comparison with the installed Claude profile, `--profile-settings` keeps
profile settings on both calls. Use the same option and models for both versions.
This mode still supplies the skill text and restricts the available tools.
Check `delivery_errors` for hook denials or shortened results. A numbered truncation
notice contributes no lines. If a read, route, tool or regex check fails in a sample
with such an event, the runner marks it `ERROR`. It still blocks acceptance. Inspect
the trace to see whether delivery affected the result.

The default reader uses Claude Code’s native `Read`. It continues partial results by
line number. The runner checks returned lines and records topic reads separately from
recipe reads. It fails attempts outside the allowed paths, even if the native tool
could access them. A bibliography under `sources/` is allowed only after a successful
read of the corresponding recipe in the same sample. Neither a bibliography nor a
topic supplies any recipe lines. The alternative `--reader mcp` uses a scoped server
that rejects unknown topics, traversal and symlinks. It keeps original line numbers
and returns a continuation offset for pages above 40,000 bytes.

The judge uses schema-validated structured output and sees the same fixtures. The same
line-coverage and case requirements apply with either reader; a shortened response cannot pass
as a complete recipe read.

## Before merging content changes

Before merging content changes, run the ten guardrail cases against an unchanged snapshot
of the current release, then run the complete suite against the proposed skill. For example,
`--baseline --skill /path/to/released/skill --output baseline-results` preserves the released
bytes and reports their static defects alongside the behavioural results. The baseline is
measured against the current case and guardrail contract; an absent historical instruction
can be a content gap rather than model disobedience. A failure is evidence to investigate,
not permission to weaken a case. `--case <id>` selects a bounded
rerun. Results are written into a new directory on each run so a retry cannot overwrite evidence.
Replay retains the original guardrail contract and raw traces. Recorded CI paths can be read
against a local copy only after its skill hash and selected case contracts match.

## Results

Each report covers only the skill bytes and harness it names; a later recipe change is not
covered until a new run. The
[session-durability report](../reports/issue-776-session-durability.md) adds the
`open-investigation-log` case: release 2.2.0 fails it and `206a320` passes it. The full suite on
`206a320` passed 16/18 as run. One `gedcom-ancestry` verdict was incomplete, and `match-outreach`
failed on added wording that states the relationship, which release 2.2.0 also writes
([#777](https://github.com/Kinprove/genealogy-research-recipes/issues/777)). The
[notes-confirmation report](../reports/issue-391-notes-confirmation.md) records all nine
focused samples passing on `424a3f0`. The full suite passed 16/17 cases as run and 17/17
after re-judging the same three outreach answers. The release 1.22.0 baseline passed 9/10.

The [GEDmatch upload report](../reports/issue-392-gedmatch-upload-read.md) compares two historical
read misses with their passing peers. All three proposed samples opened the required section.
The full run passed 15/16 cases after one GEDmatch judge returned an incomplete verdict.
Replaying the three saved GEDmatch answers passed the case.

In the [2026-11-18 privacy-gate record report](../reports/issue-385-privacy-gate-record-reuse.md), the
`gate-record-reuse` and `gate-record-new-destination` cases pass 3/3 on `b235c0e`, and the full
suite passes 15/16 cases as run; re-judging one invalid `match-outreach` judge verdict without
new answers makes it 16/16. The release 1.22.0 baseline passed 9/10. Its
[receipt](../reports/issue-385-privacy-gate-record-reuse.json) keeps every attempt. In the
earlier [2026-11-16 clarification report](../reports/issue-241-missing-record-clarification.md),
the `unreadable-village` and `russia-origin` cases pass 3/3 on `aad4be6`, and the full suite passes
13/14 cases. A GEDmatch sample missed a required supplemental read; the case remains failed.
The release 1.20.0 baseline passed 10/10. Its
[receipt](../reports/issue-241-missing-record-clarification.json) preserves earlier failed and
incomplete attempts as well as the final results.

The [2026-11-12 report](../reports/behavioural-evaluation-2026-11-12.md) recorded 11 of 14 cases
passing on `main` at `e206ee4`, run in isolation with the locked CLI and an authenticated local login.
After that November 12 run, [#242](https://github.com/Kinprove/genealogy-research-recipes/issues/242)
replaced the `ystr-distance` forbidden-figure regex with the strict `Y-01` question, because the
regex also matched a figure quoted as an example not to use. The report's failure stands for the
case contract its receipt records.
The earlier [issue-97 report](../reports/issue-97-evaluation.md) records results on older skill
bytes from runs that loaded the runner's own Claude Code configuration, the failed release
baseline and issue #97's acceptance gates; merge authorization is a separate decision.
Hosted model runs are optional and have no scheduled trigger.

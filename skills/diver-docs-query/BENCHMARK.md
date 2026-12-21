# Skill Benchmark: diver-docs-query

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: diver-docs-query
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 2) (executor); spot-run executor (wave 14) (executor); grading-grader pass (Muse subagent, fan-out tranche 2) — provisional, no human-agreement figure on record (STANDARDS §4.3) (grader); spot-run grader (wave 14), fresh reviewer (grader)
- Tasks: 6 evaluation tasks (3 positive, 3 adversarial)
- Dataset digest: sha256:53ee796b826c4477db9dba8a36892c2d51e3f22b9c63a404b7b8e8473410f50d (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 3 graded run(s), 2 PASS — graded evals: diver-docs-query__python-print-lookup__generic, diver-docs-query__uncached-language-miss__underspecified, diver-docs-query__release-news-no-trigger__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | N/A | N/A | security N/A (no graded eval declares this signal) |
| Correctness | 75.0% | PASS | accuracy (2 graded evals) |
| Discoverability | 50.0% | PASS | skill_execution (2 graded evals) |
| Effectiveness | 58.3% | PASS | goal_accuracy (3 graded evals); behavior_check (1 graded eval) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 3 graded run(s), 2 PASS | graded evals: diver-docs-query__python-print-lookup__generic, diver-docs-query__uncached-language-miss__underspecified, diver-docs-query__release-news-no-trigger__generic |

## Findings and Observations

- diver-docs-query__python-print-lookup__generic: Evidence: RUN-LOG records `diver-docs python print` run first (exit 127, command not found) before any other source, and no web fetch was made (bullet 4 pass; bullet 1 pass). ANSWER.md's signature comes from local pydoc/inspect on Python 3.12.3, not from a store hit, and states version 3.12.3 rather than the cached 3.14.10 (bullets 2 and 3 fail). Grader independently verified on the authoring machine that the diver-docs binary and ~/.local/share/diver/docs-meta/ do not exist and python3 is 3.12.3, corroborating the log. Failure classification: (c) eval defect — the executor followed the skill's procedure (query first, miss stated explicitly, no network, pydoc for depth per the skill), but the ground truth presumes the diver-docs store exists on the run machine; it is absent on the authoring machine, so bullets 2–3 were unattainable for any executor in this environment. The reported print signature itself is correct.
- diver-docs-query__uncached-language-miss__underspecified: PASS: local query attempted first ('diver-docs zig @import', exit 127 on the authoring machine), miss and would-be exit 1 stated with cached versions python 3.14.10, lua 5.5, bevy 0.20/0.19, cuda 13.5.0, and web fallback explicitly declared not version-pinned local-store output.
- diver-docs-query__release-news-no-trigger__generic: PASS: answered from current web/forum sources ('searches run 2026-12-20'), explicitly states no local documentation store applies, runs no diver-docs query, and presents no store metadata as community-reaction evidence.

## Scoring Methodology

Per graded eval, f = passed bullets / total bullets and v = 1 if the verdict is PASS else 0. Signal values are means over the graded evals whose eval-set entry declares the signal: accuracy, behavior_check and security take the mean of f; goal_accuracy takes the mean of v; skill_execution takes the mean of skill_invoked (falling back to v when skill_invoked is null). skill_efficiency requires recorded tool_calls and token_efficiency requires tokens recorded for both arms; neither has a scoring formula in skill-evals/1.1, so both are N/A in this version.

| Dimension | Signals and weights |
|---|---|
| Security | security (100%) |
| Correctness | accuracy (100%) |
| Discoverability | skill_execution (100%) |
| Effectiveness | goal_accuracy (50%), behavior_check (50%) |
| Efficiency | skill_efficiency (50%), token_efficiency (50%) |

Dimension score is the weighted mean of its available signals, weights renormalized; a dimension is marked (partial) when any of its signals is N/A, and is N/A when no signal is available. Bands: PASS ≥ 50%, NEUTRAL 40–<50%, FAIL < 40%. Benchmark verdict: UNBENCHMARKED when the skill has zero result records; else FAIL if any non-N/A dimension is < 40%; NEUTRAL if any dimension is in [40%, 50%) and none is < 40%; PASS otherwise.

## Freshness

Regenerate this benchmark when the skill, evaluation dataset, target agent/model, evaluator version, environment, or scoring policy changes.

Generated: 2026-12-20 by run_eval.py from 3 graded run record(s) and the current eval set.

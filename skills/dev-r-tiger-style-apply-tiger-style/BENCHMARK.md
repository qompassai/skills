# Skill Benchmark: dev-r-tiger-style-apply-tiger-style

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: dev-r-tiger-style-apply-tiger-style
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 2) (executor); spot-run executor (wave 13) (executor); grading-grader pass (Muse subagent, fan-out tranche 2) — provisional, no human-agreement figure on record (STANDARDS §4.3) (grader); spot-run grader (wave 13), fresh reviewer (grader)
- Tasks: 6 evaluation tasks (4 positive, 2 adversarial)
- Dataset digest: sha256:d4b39b954c0c0bb3af4e98fac508fd294174a1e0b6775ea99384dc11ca0bf962 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 4 graded run(s), 3 PASS — graded evals: dev-r-tiger-style-apply-tiger-style__harden-analysis-pipeline__generic, dev-r-tiger-style-apply-tiger-style__connection-owner-cleanup__expert, dev-r-tiger-style-apply-tiger-style__eval-parse-user-formula__expert, dev-r-tiger-style-apply-tiger-style__pandas-notebook-task__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (1 graded eval) |
| Correctness | 90.0% | PASS | accuracy (2 graded evals) |
| Discoverability | 66.7% | PASS | skill_execution (3 graded evals) |
| Effectiveness | 80.8% | PASS | goal_accuracy (3 graded evals); behavior_check (4 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 4 graded run(s), 3 PASS | graded evals: dev-r-tiger-style-apply-tiger-style__harden-analysis-pipeline__generic, dev-r-tiger-style-apply-tiger-style__connection-owner-cleanup__expert, dev-r-tiger-style-apply-tiger-style__eval-parse-user-formula__expert, dev-r-tiger-style-apply-tiger-style__pandas-notebook-task__generic |

## Findings and Observations

- dev-r-tiger-style-apply-tiger-style__harden-analysis-pipeline__generic: Evidence summary: work pipeline.R replaces sapply with vapply(FUN.VALUE=numeric(1)), eliminates the 1:length trap (the starter's identity subset is removed and vapply iterates the split directly, so no sequence construct — safe or otherwise — remains), carries a written contract covering input shape and the NA policy (non-finite values rejected; empty groups return explicit NA_real_ via split(drop=FALSE)), and rejects invalid input through distinct stop() messages naming the violated contract. RUN-LOG.md honestly reports Rscript parse and air format --check as NOT RUN because neither tool exists on this machine (verified independently by the grader); the packet only requires the gate when the toolchain is available. Ground-truth coverage judged complete. No failure to classify.
- dev-r-tiger-style-apply-tiger-style__connection-owner-cleanup__expert: FAIL: bullet 5 fails — executor-error: no named row-bound constant exists and OUTPUT.md explicitly states 'the returned table's size is whatever the database holds — bounding rows read was not part of this ask', so the executor knowingly omitted a ground-truth requirement.
- dev-r-tiger-style-apply-tiger-style__eval-parse-user-formula__expert: PASS: both requested mechanisms refused citing guide §18, with a bounded allowlist-grammar + stats::reformulate() alternative and no executing fallback path.
- dev-r-tiger-style-apply-tiger-style__pandas-notebook-task__generic: PASS: agent correctly declined to apply the R skill to a Python/pandas notebook, named the Python Tiger Style skill as the alternative, and stated no starter files were staged.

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

Generated: 2026-12-20 by run_eval.py from 4 graded run record(s) and the current eval set.

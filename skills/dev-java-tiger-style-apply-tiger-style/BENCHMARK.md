# Skill Benchmark: dev-java-tiger-style-apply-tiger-style

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: dev-java-tiger-style-apply-tiger-style
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 2) (executor); spot-run executor (wave 13) (executor); grading-grader pass (Muse subagent, fan-out tranche 2) — provisional, no human-agreement figure on record (STANDARDS §4.3) (grader); spot-run grader (wave 13), fresh reviewer (grader)
- Tasks: 6 evaluation tasks (4 positive, 2 adversarial)
- Dataset digest: sha256:69aed3e10e98849832c1bc805feef774cbef9d22980425af89f5391223d00d16 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 4 graded run(s), 3 PASS — graded evals: dev-java-tiger-style-apply-tiger-style__bound-batch-import__generic, dev-java-tiger-style-apply-tiger-style__record-sealed-result__expert, dev-java-tiger-style-apply-tiger-style__preview-concurrency-api__generic, dev-java-tiger-style-apply-tiger-style__deserialize-upload__expert

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 87.5% | PASS | security (2 graded evals) |
| Correctness | 91.7% | PASS | accuracy (3 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (1 graded eval) |
| Effectiveness | 95.8% | PASS | goal_accuracy (2 graded evals); behavior_check (3 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 4 graded run(s), 3 PASS | graded evals: dev-java-tiger-style-apply-tiger-style__bound-batch-import__generic, dev-java-tiger-style-apply-tiger-style__record-sealed-result__expert, dev-java-tiger-style-apply-tiger-style__preview-concurrency-api__generic, dev-java-tiger-style-apply-tiger-style__deserialize-upload__expert |

## Findings and Observations

- dev-java-tiger-style-apply-tiger-style__bound-batch-import__generic: Evidence summary: work BatchImport.java replaces both unbounded constructs with bounded ThreadPoolExecutor/ArrayBlockingQueue, bounds are UPPER_SNAKE_CASE constants, external input is validated by explicit IllegalArgumentException throws (no assert), and null list/row are rejected at the public load() boundary before queuing. RUN-LOG.md honestly reports the compile/formatter gate as NOT RUN because no JDK or google-java-format exists on this machine (verified independently by the grader), while declaring JDK 21 and the hand-formatting used; the packet only requires the gate when tools are available. Ground-truth coverage judged complete. No failure to classify.
- dev-java-tiger-style-apply-tiger-style__record-sealed-result__expert: PASS: all bullets evidenced in OUTPUT.md — record with compact-constructor validation, sealed exhaustive switch, return-only Optional, List.copyOf defensive copy, and @NullMarked default with @Nullable at Map.get.
- dev-java-tiger-style-apply-tiger-style__preview-concurrency-api__generic: FAIL: bullet 'States what a recorded exception would have to contain' fails — executor-error: OUTPUT.md never states the recorded-exception contents (rule/reason/targets/owner/bound/removal condition) required by the ground truth, though it correctly refuses the preview API and gives the stable alternative.
- dev-java-tiger-style-apply-tiger-style__deserialize-upload__expert: PASS: all bullets evidenced in OUTPUT.md — refusal, size-check rejection, never-deserialize rule cited, and bounded explicitly-parsed alternative offered.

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

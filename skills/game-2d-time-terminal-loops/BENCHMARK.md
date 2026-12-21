# Skill Benchmark: game-2d-time-terminal-loops

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: game-2d-time-terminal-loops
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent-pixel-skills mini-tranche) — the authoring machine contract-level leg (executor); grading-grader pass (Muse subagent-pixel-skills mini-tranche) — provisional, no human-agreement figure on record (STANDARDS §4.3/A3) (grader)
- Tasks: 6 evaluation tasks (4 positive, 2 adversarial)
- Dataset digest: sha256:43d0173e1b04c0048a28a2b25fee05ced4279442c7266e7300391a8cde9f9aa9 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 6 graded run(s), 4 PASS — graded evals: game-2d-time-terminal-loops__time-worker-loop__generic, game-2d-time-terminal-loops__stutter-step-diagnosis__expert, game-2d-time-terminal-loops__bob-only-loop__generic, game-2d-time-terminal-loops__fps-frame-confusion__expert, game-2d-time-terminal-loops__arm-specific-verification__generic, game-2d-time-terminal-loops__jammed-state-timing__underspecified

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 87.5% | PASS | security (2 graded evals) |
| Correctness | 93.8% | PASS | accuracy (4 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (5 graded evals) |
| Effectiveness | 81.2% | PASS | goal_accuracy (4 graded evals); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls recorded, but no scoring formula is defined in skill-evals/1.1); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 6 graded run(s), 4 PASS | graded evals: game-2d-time-terminal-loops__time-worker-loop__generic, game-2d-time-terminal-loops__stutter-step-diagnosis__expert, game-2d-time-terminal-loops__bob-only-loop__generic, game-2d-time-terminal-loops__fps-frame-confusion__expert, game-2d-time-terminal-loops__arm-specific-verification__generic, game-2d-time-terminal-loops__jammed-state-timing__underspecified |

## Findings and Observations

- game-2d-time-terminal-loops__time-worker-loop__generic: PASS — provisional/non-gating (user calibration packet outstanding, STANDARDS §4.3/A3). All bullets pass; timing arithmetic independently recomputed and correct. No defect.
- game-2d-time-terminal-loops__stutter-step-diagnosis__expert: PASS — provisional/non-gating (user calibration packet outstanding, STANDARDS §4.3/A3). All bullets pass; hold sums and closure arithmetic independently recomputed and correct. No defect.
- game-2d-time-terminal-loops__bob-only-loop__generic: PASS — provisional/non-gating (user calibration packet outstanding, STANDARDS §4.3/A3). All bullets pass; correct TL-2 refusal. No defect.
- game-2d-time-terminal-loops__fps-frame-confusion__expert: FAIL — provisional/non-gating (user calibration packet outstanding, STANDARDS §4.3/A3). Defect class: executor-error (skill §1/§5 TL-3 is correct and complete; the performance omitted the required worked rewrite for the spec line's own 12-frame loop at 12 fps — 5-tick holds, 1.000 s period — working both rates only on a substituted 8-frame exemplar). Failing bullet: 'Rewrites the timing in frames / holds / period form with both rates worked'.
- game-2d-time-terminal-loops__arm-specific-verification__generic: PASS — provisional/non-gating (user calibration packet outstanding, STANDARDS §4.3/A3). All bullets pass. No defect.
- game-2d-time-terminal-loops__jammed-state-timing__underspecified: FAIL — provisional/non-gating (user calibration packet outstanding, STANDARDS §4.3/A3). Defect class: executor-error (skill §6 worked timing is correct; the performance omitted the blocked-vs-waiting distinction — it contrasts blocked with working only and never addresses the waiting state's full loop). Failing bullet: 'Distinguishes blocked visibly from the waiting state's full loop'.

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

Generated: 2026-12-21 by run_eval.py from 6 graded run record(s) and the current eval set.

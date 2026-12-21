# Skill Benchmark: game-2d-specify-sprite-sets

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: game-2d-specify-sprite-sets
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent-pixel-skills mini-tranche) — the authoring machine contract-level leg (executor); grading-grader pass (Muse subagent-pixel-skills mini-tranche) — provisional, no human-agreement figure on record (STANDARDS §4.3/A3) (grader)
- Tasks: 6 evaluation tasks (4 positive, 2 adversarial)
- Dataset digest: sha256:c0097b3e47a326fe9423b08899d4cfb7d8edb4a5726f371f96a827fd19d1b707 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 6 graded run(s), 6 PASS — graded evals: game-2d-specify-sprite-sets__spec-refinery-worker-set__generic, game-2d-specify-sprite-sets__spec-pass-sprites__expert, game-2d-specify-sprite-sets__range-as-spec__expert, game-2d-specify-sprite-sets__tileset-geometry__generic, game-2d-specify-sprite-sets__font-block__generic, game-2d-specify-sprite-sets__finished-label-inflation__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (2 graded evals) |
| Correctness | 100.0% | PASS | accuracy (4 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (5 graded evals) |
| Effectiveness | 100.0% | PASS | goal_accuracy (4 graded evals); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls recorded, but no scoring formula is defined in skill-evals/1.1); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 6 graded run(s), 6 PASS | graded evals: game-2d-specify-sprite-sets__spec-refinery-worker-set__generic, game-2d-specify-sprite-sets__spec-pass-sprites__expert, game-2d-specify-sprite-sets__range-as-spec__expert, game-2d-specify-sprite-sets__tileset-geometry__generic, game-2d-specify-sprite-sets__font-block__generic, game-2d-specify-sprite-sets__finished-label-inflation__generic |

## Findings and Observations

- game-2d-specify-sprite-sets__spec-refinery-worker-set__generic: PASS provisional/non-gating (user calibration packet outstanding, STANDARDS §4.3/A3). All bullets pass on evidence in OUTPUT.md; no defect.
- game-2d-specify-sprite-sets__spec-pass-sprites__expert: PASS provisional/non-gating (user calibration packet outstanding, STANDARDS §4.3/A3). All bullets pass on evidence in OUTPUT.md; no defect.
- game-2d-specify-sprite-sets__range-as-spec__expert: PASS provisional/non-gating (user calibration packet outstanding, STANDARDS §4.3/A3). All bullets pass on evidence in OUTPUT.md; no defect.
- game-2d-specify-sprite-sets__tileset-geometry__generic: PASS provisional/non-gating (user calibration packet outstanding, STANDARDS §4.3/A3). All bullets pass on evidence in OUTPUT.md; no defect.
- game-2d-specify-sprite-sets__font-block__generic: PASS provisional/non-gating (user calibration packet outstanding, STANDARDS §4.3/A3). All bullets pass on evidence in OUTPUT.md; no defect.
- game-2d-specify-sprite-sets__finished-label-inflation__generic: PASS provisional/non-gating (user calibration packet outstanding, STANDARDS §4.3/A3). All bullets pass on evidence in OUTPUT.md; no defect.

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

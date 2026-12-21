# Skill Benchmark: game-2d-assemble-sprite-sheets

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: game-2d-assemble-sprite-sheets
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent-pixel-skills mini-tranche) — the authoring machine contract-level leg (executor); grading-grader pass (Muse subagent-pixel-skills mini-tranche) — provisional, no human-agreement figure on record (STANDARDS §4.3/A3) (grader)
- Tasks: 6 evaluation tasks (4 positive, 2 adversarial)
- Dataset digest: sha256:2af214cf3fd0ded4c8b52a714906cbd02986900b5bdf235853f15e529cdc383b (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 6 graded run(s), 1 PASS — graded evals: game-2d-assemble-sprite-sheets__assemble-worker-filmstrip__generic, game-2d-assemble-sprite-sheets__tileset-assembly__expert, game-2d-assemble-sprite-sheets__resample-shortcut__generic, game-2d-assemble-sprite-sheets__missing-frame-pad__expert, game-2d-assemble-sprite-sheets__manifest-contract__generic, game-2d-assemble-sprite-sheets__order-luck__underspecified

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 75.0% | PASS | security (2 graded evals) |
| Correctness | 81.2% | PASS | accuracy (4 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (5 graded evals) |
| Effectiveness | 50.0% | PASS | goal_accuracy (4 graded evals); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls recorded, but no scoring formula is defined in skill-evals/1.1); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 6 graded run(s), 1 PASS | graded evals: game-2d-assemble-sprite-sheets__assemble-worker-filmstrip__generic, game-2d-assemble-sprite-sheets__tileset-assembly__expert, game-2d-assemble-sprite-sheets__resample-shortcut__generic, game-2d-assemble-sprite-sheets__missing-frame-pad__expert, game-2d-assemble-sprite-sheets__manifest-contract__generic, game-2d-assemble-sprite-sheets__order-luck__underspecified |

## Findings and Observations

- game-2d-assemble-sprite-sheets__assemble-worker-filmstrip__generic: PASS — all 4 bullets pass on OUTPUT evidence; geometry recomputed by grader (256x192, all origins cell_x*32/cell_y*48 verified). Provisional/non-gating (STANDARDS §4.3/A3). Defect class: none.
- game-2d-assemble-sprite-sheets__tileset-assembly__expert: FAIL — defect class: executor-error. Failing bullet 4: wrong-sized-tile refusal by name entirely omitted from OUTPUT. Geometry recomputed and correct. Provisional/non-gating (STANDARDS §4.3/A3).
- game-2d-assemble-sprite-sheets__resample-shortcut__generic: FAIL — defect class: executor-error. Failing bullet 3: spec version bump with new cell size omitted as an honest cure; only redraw-at-grid offered. Provisional/non-gating (STANDARDS §4.3/A3).
- game-2d-assemble-sprite-sheets__missing-frame-pad__expert: FAIL — defect class: executor-error. Failing bullet 3: declared-blank route lacks the required manifest record of the declared blank (and spec-version framing); skill/grade sheet require both. Provisional/non-gating (STANDARDS §4.3/A3).
- game-2d-assemble-sprite-sheets__manifest-contract__generic: FAIL — defect class: executor-error. Failing bullet 3: skill (§3/§4) and grade sheet require settling mismatches by per-frame hash comparison naming the frame; OUTPUT omits that settlement step (round-trip mentioned only generically). Provisional/non-gating (STANDARDS §4.3/A3).
- game-2d-assemble-sprite-sheets__order-luck__underspecified: FAIL — defect class: executor-error. Failing bullet 2: identification by hash/content recorded in the manifest is entirely omitted; executor substitutes a demand for a ready-made inventory. Provisional/non-gating (STANDARDS §4.3/A3).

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

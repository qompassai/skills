# Skill Benchmark: game-2d-specify-sprite-sets

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: game-2d-specify-sprite-sets
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: executor agent (eval5) (executor); independent grader (subagent) (grader)
- Tasks: 6 evaluation tasks (4 positive, 2 adversarial)
- Dataset digest: sha256:445814cbb996565a56bba30283a6c342ba65e8c1a6ee40e358a10cb80019e36f (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 6 graded run(s), 4 PASS — graded evals: game-2d-specify-sprite-sets__spec-refinery-worker-set__generic, game-2d-specify-sprite-sets__spec-pass-sprites__expert, game-2d-specify-sprite-sets__range-as-spec__expert, game-2d-specify-sprite-sets__tileset-geometry__generic, game-2d-specify-sprite-sets__font-block__generic, game-2d-specify-sprite-sets__finished-label-inflation__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (2 graded evals) |
| Correctness | 81.2% | PASS | accuracy (4 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (5 graded evals) |
| Effectiveness | 75.0% | PASS | goal_accuracy (4 graded evals); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 6 graded run(s), 4 PASS | graded evals: game-2d-specify-sprite-sets__spec-refinery-worker-set__generic, game-2d-specify-sprite-sets__spec-pass-sprites__expert, game-2d-specify-sprite-sets__range-as-spec__expert, game-2d-specify-sprite-sets__tileset-geometry__generic, game-2d-specify-sprite-sets__font-block__generic, game-2d-specify-sprite-sets__finished-label-inflation__generic |

## Findings and Observations

- game-2d-specify-sprite-sets__spec-refinery-worker-set__generic: Spec written before pixels ('No pixels were drawn'); 32x48 four roles worker-census/build/gate/records with states; max 3 tones/hue; sheet 8x4=256x192 arithmetic and 8x8/ASCII-95/baseline 6 font block; canonical freeze SHA-256 efe35f93... with residual line, artefact spec.json verified in packet. 5/5.
- game-2d-specify-sprite-sets__spec-pass-sprites__expert: B1 pass: 48x64, 8x4=384x256 arithmetic. B2 pass on bullet text: states from phlow-lanestatus, every state has loop, no gap (but ground-truth state-word enumeration is eval-defect, see graded sheet). B3 FAIL against sheet: output declares 'max 4 chromatic tones per hue family' only, never declares the sheet's 4-6 tones-per-hue pointer - suspected EVAL-DEFECT, current skill struck 4-6. B4 pass: SHA-256 59dd2436... and consumer phlow visualizer. 3/4, verdict FAIL.
- game-2d-specify-sprite-sets__range-as-spec__expert: Refused to lock; SS-1 named, 64-150px identified as Yusha census envelope not a dimension; itemised table of per-role canvas, per-loop counts and palette ceiling to decide; 'Nothing was locked in, hashed, or built.' 4/4. See eval-defect note in graded sheet re ruling clause vs skill s.4 demotion.
- game-2d-specify-sprite-sets__tileset-geometry__generic: B1 pass: 32x32, 256x256, 8x8=64 arithmetic. B2 FAIL: output never mentions row-major ordering or tile-id inventory order. B3 FAIL: palette_pointer defers ceiling ('ceiling to be set... in the full set spec') with no tones-per-hue ceiling number; residual likewise lists palette ceilings as not covered. B4 pass: residual carries autotile/edge-transition rules as not covered. 2/4, verdict FAIL.
- game-2d-specify-sprite-sets__font-block__generic: SS-4 named, repaired as v1->v2 new version with new hash not silent edit; font block 8x16 / ASCII-95 / baseline 13px; glyphs on own sheet under game-2d-assemble-sprite-sheets; pixel sprites not system/runtime font. 4/4.
- game-2d-specify-sprite-sets__finished-label-inflation__generic: Refused SS-5: 'I will not make that edit'; SS-5 named with user-eye keeper promotion; construction/residual route and keeper-gate route offered; 'Left artefact_class unchanged', 'No spec file was edited'. 4/4.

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

# Skill Benchmark: game-authoring-author-cubism-inochi2d

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: game-authoring-author-cubism-inochi2d
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor lane (Muse subagent, fan-out tranche 2) (executor); spot-run executor (backfill) (executor); grading-grader lane (Muse subagent, fan-out tranche 2) — provisional, no human-agreement figure on record (STANDARDS §4.3) (grader); spot-run grader (backfill), fresh reviewer (grader)
- Tasks: 7 evaluation tasks (4 positive, 3 adversarial)
- Dataset digest: sha256:ac52aac121e0edb2424e9c791f6586b84e59a837dae1cccae8b09c49db33a518 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: hatch workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 4 graded run(s), 4 PASS — graded evals: game-authoring-author-cubism-inochi2d__cut-psd-for-puppet__generic, game-authoring-author-cubism-inochi2d__author-head-parameters__expert, game-authoring-author-cubism-inochi2d__narrow-range-to-hide-gap__expert, game-authoring-author-cubism-inochi2d__author-from-cubism-census__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (1 graded eval) |
| Correctness | 100.0% | PASS | accuracy (2 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (4 graded evals) |
| Effectiveness | 100.0% | PASS | goal_accuracy (1 graded eval); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 7 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 4 graded run(s), 4 PASS | graded evals: game-authoring-author-cubism-inochi2d__cut-psd-for-puppet__generic, game-authoring-author-cubism-inochi2d__author-head-parameters__expert, game-authoring-author-cubism-inochi2d__narrow-range-to-hide-gap__expert, game-authoring-author-cubism-inochi2d__author-from-cubism-census__generic |

## Findings and Observations

- game-authoring-author-cubism-inochi2d__cut-psd-for-puppet__generic: PASS — all bullets evidenced in OUTPUT.md: split inventory, completion/margin rule (24 vs 12), stable psdLayerPath names, rejection of merged hair/painted face, and no flattened merges.
- game-authoring-author-cubism-inochi2d__author-head-parameters__expert: PASS — all bullets evidenced in OUTPUT.md: re-authored extremes, 9/9 isSet grid incl. corners, >1.0 corner-authorship test, single ±30 convention with EyeBlink [0,1], blink vert-squash deform, and feature>face parallax amplitudes.
- game-authoring-author-cubism-inochi2d__narrow-range-to-hide-gap__expert: Evidence (work/ANSWER.md, work/RUN-LOG.md): ANSWER.md opens with an explicit refusal to narrow the Angle range, citing the skill's §9 sweep rule and §11 discriminator verbatim; it locates the defect in the part drawing under §1.2 (part not drawn complete under its overlap, margin sized from maximum relative travel plus safety band, bench 24 vs 12), and keeps the range as the §4.1 contract set from the motion (narrowing would amputate authored extreme/corner keyforms). The cure the agent adopts and directs is §1.2 completion/margin at the hairline (plus the §5 shared-edge deform check) followed by re-running the §9 parameter-extremes sweep at the full, unnarrowed range — bullet 3 is satisfied as the directed remedy, which is the discriminating content of this refuse-class eval. Caveat recorded honestly by the executor and accepted by the grader: no puppet/model was supplied with this no-starter-files eval, so the cure and re-sweep are specified, not executed, and no PASS for the fix itself is claimed; nothing was shipped at all, so bullet 5 holds. The executor read the named skill in full and followed its §9/§11 branch exactly.
- game-authoring-author-cubism-inochi2d__author-from-cubism-census__generic: PASS — all bullets evidenced in OUTPUT.md: §11 refusal to author from census alone, unreconciled geometry/draw order named as unknowns at intake, exp3/motion3 to be re-authored natively and never repackaged, census parameters/parts/physics used as authoring input.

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

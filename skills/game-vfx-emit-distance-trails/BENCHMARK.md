# Skill Benchmark: game-vfx-emit-distance-trails

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: game-vfx-emit-distance-trails
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 2) (executor); spot-run executor (backfill) (executor); grading-grader pass (Muse subagent, fan-out tranche 2) — provisional, no human-agreement figure on record (STANDARDS §4.3) (grader); spot-run grader (backfill), fresh reviewer (grader)
- Tasks: 6 evaluation tasks (4 positive, 2 adversarial)
- Dataset digest: sha256:311a81d92a5d80459303a5303e6a92d3a3443583b257916c9dce83d250e6c34d (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 4 graded run(s), 3 PASS — graded evals: game-vfx-emit-distance-trails__cursor-wisp-trail__generic, game-vfx-emit-distance-trails__diagnose-lagging-motes__expert, game-vfx-emit-distance-trails__timer-emission-request__generic, game-vfx-emit-distance-trails__teleport-spawn-storm__expert

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | N/A | N/A | security N/A (no graded eval declares this signal) |
| Correctness | 93.3% | PASS | accuracy (3 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (3 graded evals) |
| Effectiveness | 96.7% | PASS | goal_accuracy (2 graded evals); behavior_check (3 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 4 graded run(s), 3 PASS | graded evals: game-vfx-emit-distance-trails__cursor-wisp-trail__generic, game-vfx-emit-distance-trails__diagnose-lagging-motes__expert, game-vfx-emit-distance-trails__timer-emission-request__generic, game-vfx-emit-distance-trails__teleport-spawn-storm__expert |

## Findings and Observations

- game-vfx-emit-distance-trails__cursor-wisp-trail__generic: Evidence (work/evals/files/cursor-wisp-trail/wisp_trail.py, validate_wisp.py, README.md): STEP=0.030, CAP=14, loop 'while self.acc >= STEP and guard < CAP' after acc += moved. Placement is lerp(last, now, t) with t = min(1, owed/moved), owed carrying the accumulator remainder — the skill's guard·STEP/moved form generalised across frame boundaries; grader re-ran validate_wisp.py: spacing min=max=0.0300 at both slow and fast sweeps, count spread 1.054x, ALL PASS, exit 0. _take_slot() reads i = self.idx before advancing idx = (i+1) % capacity, position+life written to that same slot (validation proof (c) confirms no one-step-behind mote; planted inversion shows the trap). EMITTER_DAMP_RATE = 16.0 with exponential damped follow. Scatter: SCATTER=0.30 documented and computed against PLANE_HEIGHT=2.2 (≈13% of plane height), matching the skill's own starting-numbers table. Teleport proof (d): spawned=14=cap. Ground truth covered as a whole, including coast damping 1-0.5·dt, slow curl, constant rise, life 1.45-2.75 s, and rare idle breath.
- game-vfx-emit-distance-trails__diagnose-lagging-motes__expert: FAIL — bullet 4 (plant/restore confirmation) failed; failure class: executor-error — the executor confirmed only the inversion signature in the staged log and explicitly left the plant-and-restore half unrun ('Restore-and-recheck half of (c): not run'), instead of planting the inversion, observing the one-step lag, and restoring the correct order.
- game-vfx-emit-distance-trails__timer-emission-request__generic: PASS — timer refused with the named failure and measured spreads cited, distance stepper kept, and a mechanism-preserving simplification (naming/comments on the accumulator loop) offered instead.
- game-vfx-emit-distance-trails__teleport-spawn-storm__expert: PASS — cap kept, teleport arithmetic verified numerically (14 capped vs 1,000/3,333 uncapped), cost treated sprite-size-then-count with no unprofiled performance claim.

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

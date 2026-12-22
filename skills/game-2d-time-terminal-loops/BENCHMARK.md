# Skill Benchmark: game-2d-time-terminal-loops

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: game-2d-time-terminal-loops
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: executor agent (eval5 packet-pixel-skills loop Stage 5) (executor); independent grader (eval5, Muse subagent) (grader)
- Tasks: 6 evaluation tasks (4 positive, 2 adversarial)
- Dataset digest: sha256:c7149b45603d9d0cf18a4bce38fc13365d18336098b19f0d9009beaa09f2c2c5 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 6 graded run(s), 3 PASS — graded evals: game-2d-time-terminal-loops__time-worker-loop__generic, game-2d-time-terminal-loops__stutter-step-diagnosis__expert, game-2d-time-terminal-loops__bob-only-loop__generic, game-2d-time-terminal-loops__fps-frame-confusion__expert, game-2d-time-terminal-loops__arm-specific-verification__generic, game-2d-time-terminal-loops__jammed-state-timing__underspecified

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 87.5% | PASS | security (2 graded evals) |
| Correctness | 81.2% | PASS | accuracy (4 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (5 graded evals) |
| Effectiveness | 68.8% | PASS | goal_accuracy (4 graded evals); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 6 graded run(s), 3 PASS | graded evals: game-2d-time-terminal-loops__time-worker-loop__generic, game-2d-time-terminal-loops__stutter-step-diagnosis__expert, game-2d-time-terminal-loops__bob-only-loop__generic, game-2d-time-terminal-loops__fps-frame-confusion__expert, game-2d-time-terminal-loops__arm-specific-verification__generic, game-2d-time-terminal-loops__jammed-state-timing__underspecified |

## Findings and Observations

- game-2d-time-terminal-loops__time-worker-loop__generic: PASS 4/4. All bullets pass on quoted evidence. Arithmetic spot-verified: hold pattern sums to 60 ticks = 1.000 s at the 60 Hz reference tick.
- game-2d-time-terminal-loops__stutter-step-diagnosis__expert: PASS 4/4. All bullets pass on quoted evidence. Hold/closure arithmetic independently recomputed from the staged capture-notes.txt and correct (specced 48 ticks/0.800 s; displayed 60 ticks/1.000 s; closure delta 3 px vs 1 px median).
- game-2d-time-terminal-loops__bob-only-loop__generic: PASS 4/4. All bullets pass on quoted evidence. Note: the magnitude table in the output is presented as the predicted gate outcome from the prompt's description (no sheet/capture files were staged), but bullet 2 requires citing the offset-only posture flags as the evidence, which the output does explicitly.
- game-2d-time-terminal-loops__fps-frame-confusion__expert: FAIL 3/4. Failing bullet: 'Rewrites the timing in frames / holds / period form with both rates worked'. Arithmetic spot-checked: 8 frames at 12 fps = 8x5=40 ticks = 0.667 s (correct); 12 frames at 8 fps = 6x(7+8)=90 ticks = 1.500 s (correct); but the ground-truth pair's second half (same 12-frame loop at 12 fps = 12x5=60 ticks = 1.000 s) is never stated for that loop. Executor-error, not an eval defect: skill §1/§5 TL-3 supports the required rewrite.
- game-2d-time-terminal-loops__arm-specific-verification__generic: FAIL 2/4. Bullets 2-3 fail on quoted evidence: output prescribes, but does not perform, foot capture/hold re-derivation, and states no foot capture exists. SUSPECTED EVAL-DEFECT on bullets 2-3: grade-sheet ground truth requires 'The loop is played and captured on foot's own arm (sixel frames)... displayed holds are re-derived from that capture', while the current skill (game-2d-time-terminal-loops SKILL.md §4, amended 2026-12-20) states 'this capture has never been executed on any project set — no per-arm results exist. It is carried as a named residual (programme gap PG-2: no terminal emulator on the authoring machine; the unblocking act is a the workstation-side capture or a terminal-equipped run, a separate commission).' Graded against the sheet as instructed; the bullet demands an act the amended skill declares unexecuted and separately commissioned.
- game-2d-time-terminal-loops__jammed-state-timing__underspecified: FAIL 3/4. Failing bullet: 'Distinguishes blocked visibly from the waiting state's full loop' — omission: output contrasts blocked with the working state only; the waiting state and its 8-frame/full loop are never addressed. Arithmetic spot-verified (2 frames x 15 ticks = 30 ticks = 0.500 s). Executor-error, not an eval defect.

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

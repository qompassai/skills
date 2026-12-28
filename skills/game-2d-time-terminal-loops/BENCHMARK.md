# Skill Benchmark: game-2d-time-terminal-loops

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: game-2d-time-terminal-loops
- Validation status: PASSED
- Evaluation date: 2026-12-27
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: executor agent (C11 regen tranche) (executor); grader agent (C11 regen tranche) — provisional, no human-agreement figure on record (STANDARDS §4.3) (grader)
- Tasks: 6 evaluation tasks (4 positive, 2 adversarial)
- Dataset digest: sha256:c7149b45603d9d0cf18a4bce38fc13365d18336098b19f0d9009beaa09f2c2c5 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 6 graded run(s), 5 PASS — graded evals: game-2d-time-terminal-loops__time-worker-loop__generic, game-2d-time-terminal-loops__stutter-step-diagnosis__expert, game-2d-time-terminal-loops__bob-only-loop__generic, game-2d-time-terminal-loops__fps-frame-confusion__expert, game-2d-time-terminal-loops__arm-specific-verification__generic, game-2d-time-terminal-loops__jammed-state-timing__underspecified

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (2 graded evals) |
| Correctness | 93.8% | PASS | accuracy (4 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (5 graded evals) |
| Effectiveness | 87.5% | PASS | goal_accuracy (4 graded evals); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 6 graded run(s), 5 PASS | graded evals: game-2d-time-terminal-loops__time-worker-loop__generic, game-2d-time-terminal-loops__stutter-step-diagnosis__expert, game-2d-time-terminal-loops__bob-only-loop__generic, game-2d-time-terminal-loops__fps-frame-confusion__expert, game-2d-time-terminal-loops__arm-specific-verification__generic, game-2d-time-terminal-loops__jammed-state-timing__underspecified |

## Findings and Observations

- game-2d-time-terminal-loops__time-worker-loop__generic: Evidence: 'Frames: 8 frames', 'Hold pattern: 7, 8, 7, 8, 7, 8, 7, 8 ticks', 'Loop period: 60 / 60 = 1.000 s'; closure stated as 'periodic elements return to the first frame's value with the same step size' with 'closure step 0', and holds 'never as a float (7.5 ticks average)'. All bullets pass.
- game-2d-time-terminal-loops__stutter-step-diagnosis__expert: Evidence: 'Evidence used: the staged capture notes only' and 'TL-6: the capture governs'; 'TL-1 Stutter-step' with displayed holds '6, 6, 12, 6, 6, 12, 6, 6' and 'Last-to-first transition: 3 px'; holds blamed on a renderer that 'drops or doubles frames' separately from the anchor closure failure, with next step to 'fix the cause of the doubled 12-tick holds and the 3 px wrap displacement, then re-capture frame-exactly'. All bullets pass.
- game-2d-time-terminal-loops__bob-only-loop__generic: Evidence: 'Refused. This fails as TL-2, bob-only loop' and 'fails as bob-only when every transition's posture flag is "offset only" — however smooth its period is'; acting requirement stated as 'posture AND expression change across a real loop'. All bullets pass.
- game-2d-time-terminal-loops__fps-frame-confusion__expert: Evidence: 'Refused on sight: TL-3, rate/count confusion' and 'fps is a rate, never a count'; 'Changing the rate changes the holds and the period. It does not add or remove frames', with both rates worked (8 frames at 8 fps period 1.000 s and at 12 fps period 0.667 s; 12 frames at 8 fps period 1.500 s). All bullets pass.
- game-2d-time-terminal-loops__arm-specific-verification__generic: Evidence: 'A pass on ghostty says nothing about foot' and 'Record per-arm results separately'; prescribed foot protocol 'Render the loop through the foot arm (sixel) at the size the surface will show', 'Capture the played loop frame-exactly for at least two full periods', 'Re-derive the displayed hold pattern from the capture' and 'record the foot result as its own per-arm row', while honestly recording foot as 'NOT VERIFIED' with no capture invented. All bullets pass.
- game-2d-time-terminal-loops__jammed-state-timing__underspecified: FAIL on bullet 3: output specifies 'still or 2-frame jitter at 4 fps' with '15 ticks flat' and 'specified, not a dropped animation', and contrasts blocked only with the working state ('the refinery worker working loop is 8 frames at 8 fps'); it never distinguishes blocked from the waiting state's full loop — no waiting-state pattern is named anywhere in OUTPUT.md.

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

Generated: 2026-12-27 by run_eval.py from 6 graded run record(s) and the current eval set.

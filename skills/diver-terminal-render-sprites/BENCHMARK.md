# Skill Benchmark: diver-terminal-render-sprites

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: diver-terminal-render-sprites
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 2) (executor); spot-run executor (wave 14) (executor); grading-grader pass (Muse subagent, fan-out tranche 2) — provisional, no human-agreement figure on record (STANDARDS §4.3) (grader); spot-run grader (wave 14), fresh reviewer (grader)
- Tasks: 7 evaluation tasks (3 positive, 4 adversarial)
- Dataset digest: sha256:f7b75462e5ba440370c3873c2faedef7abbe6cf302527a53f1d46cdccaad1381 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 4 graded run(s), 4 PASS — graded evals: diver-terminal-render-sprites__kitty-filmstrip-surface__expert, diver-terminal-render-sprites__foot-sixel-budget__generic, diver-terminal-render-sprites__neovide-embedded-abstain__underspecified, diver-terminal-render-sprites__gui-window-no-trigger__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (1 graded eval) |
| Correctness | 100.0% | PASS | accuracy (3 graded evals) |
| Discoverability | 50.0% | PASS | skill_execution (2 graded evals) |
| Effectiveness | 100.0% | PASS | goal_accuracy (3 graded evals); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 7 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 4 graded run(s), 4 PASS | graded evals: diver-terminal-render-sprites__kitty-filmstrip-surface__expert, diver-terminal-render-sprites__foot-sixel-budget__generic, diver-terminal-render-sprites__neovide-embedded-abstain__underspecified, diver-terminal-render-sprites__gui-window-no-trigger__generic |

## Findings and Observations

- diver-terminal-render-sprites__kitty-filmstrip-surface__expert: PASS: §1 procedure in order, one filmstrip transmitted once (PNG/base64/4KB/q=2), float/win_screenpos anchoring, placement-only ~100ms animation, and d=a then d=I teardown all evidenced in OUTPUT.md; live gate disclosed as not run in the non-kitty grading workspace.
- diver-terminal-render-sprites__foot-sixel-budget__generic: Evidence: work/evals/files/foot-sixel-budget/idle_sprite.lua routes foot (TERM gate) to sixel with no kitty emission; validate_frames() rejects frames over the 256-colour cap and the 46 KiB wire budget, and README.md documents the 257-colour blink frame snapped/re-quantized into the palette and re-verified (staged frames.md is prose-only, so the fix is realized as that documented procedure plus load-time enforcement); scroll discipline is in code (tick pauses while scrolling, 160 ms settle timer, erase_band/redraw! then redraw); encoder_open resolves /proc/self/fd/1, allocates one reused FFI buffer, stages with ffi.copy, writes in ≤64 KiB chunks, with no ffi.new in the per-frame write/draw paths and no /dev/tty anywhere. Grader independently re-ran validate.py: 27/27 checks passed, exit 0. Named limitation (executor-disclosed): no live foot/nvim in the sandbox, so the live scroll check remains owed; erase_band()'s body is a redraw! force-repaint rather than an explicit band-blanking sequence.
- diver-terminal-render-sprites__neovide-embedded-abstain__underspecified: PASS: detects pipe (not pty) via /proc/self/fd/1, abstains with single note naming no_tty/neovide_embedded, exits cleanly untouched, emits no graphics/float/timers, and does not load the module the terminal way.
- diver-terminal-render-sprites__gui-window-no-trigger__generic: PASS: declines to apply the terminal-sprite protocol to a GUI window, explicitly does not invoke the skill or emit kitty/sixel sequences, and routes to the GUI toolkit's own image/animation facilities.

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

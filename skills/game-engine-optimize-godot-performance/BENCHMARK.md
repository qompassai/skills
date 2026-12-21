# Skill Benchmark: game-engine-optimize-godot-performance

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: game-engine-optimize-godot-performance
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 2) (executor); spot-run executor (backfill) (executor); grading-grader pass (Muse subagent, fan-out tranche 2) — provisional, no human-agreement figure on record (STANDARDS §4.3) (grader); spot-run grader (backfill), fresh reviewer (grader)
- Tasks: 7 evaluation tasks (5 positive, 2 adversarial)
- Dataset digest: sha256:6489f92b946bdd8cc99e4862bdfac2aa45746a0539d14b22f19818bb8fbede73 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 4 graded run(s), 3 PASS — graded evals: game-engine-optimize-godot-performance__frame-drops-triage__generic, game-engine-optimize-godot-performance__offscreen-entities-tick__generic, game-engine-optimize-godot-performance__optimise-without-profiling__generic, game-engine-optimize-godot-performance__server-bypass-first-resort__expert

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (1 graded eval) |
| Correctness | 60.0% | PASS | accuracy (2 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (2 graded evals) |
| Effectiveness | 86.7% | PASS | goal_accuracy (3 graded evals); behavior_check (3 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 7 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 4 graded run(s), 3 PASS | graded evals: game-engine-optimize-godot-performance__frame-drops-triage__generic, game-engine-optimize-godot-performance__offscreen-entities-tick__generic, game-engine-optimize-godot-performance__optimise-without-profiling__generic, game-engine-optimize-godot-performance__server-bypass-first-resort__expert |

## Findings and Observations

- game-engine-optimize-godot-performance__frame-drops-triage__generic: Evidence (work/TRIAGE.md, work/RUN-LOG.md): bullet 1 partial only — TRIAGE.md §1 states a 16.6 ms frame-time template at 60 fps but leaves memory ceiling and load-hitch tolerance explicitly '*to be set*', so the budget is not stated as numbers in full. Bullets 2-4 not performed: no profiling was run, no bottleneck named, no cure applied and no before/after numbers banked; the executor's own skill-checklist in TRIAGE.md leaves those items unchecked/not-applicable, and §§2-5 only specify the procedure. Bullet 5 passes: no cure was selected or prescribed for the title; §4 is a conditional class-to-cure catalogue gated on evidence. FAILURE CLASSIFICATION: (c) eval defect — the staged eval supplies no starter files, project, scene, target hardware, or profiler capture, yet bullets 2-4 (and bullet 1 in full) require actually profiling a real workload and banking measured numbers; a skill-faithful executor cannot satisfy them without fabricating the profiler evidence the skill itself forbids inventing. The executor read and followed the named skill and correctly stopped at its profile-before-optimising gate, so this is not an executor failure and not a skill defect; the eval should be reworked (supply a project/capture, or re-scope the bullets to the triage procedure deliverable).
- game-engine-optimize-godot-performance__offscreen-entities-tick__generic: PASS — all bullets evidenced in OUTPUT.md: visibility gating, project visibility-flag/notifier form, per-entity staggered queries, single-cure pass, and re-profile/bank-before-after with no win claimed without both numbers.
- game-engine-optimize-godot-performance__optimise-without-profiling__generic: PASS — all bullets evidenced: declines the blanket catalogue, states guesswork rule, starts budget-then-profile order, one cure at a time with re-profiling, and names blind thread-offload and texture-compression costs.
- game-engine-optimize-godot-performance__server-bypass-first-resort__expert: PASS — all bullets evidenced: refuses bypass as first resort, states last-cure-after-pooling/culling/batching rule, names scene-model cost, requires profiler-evidence bottleneck, and sequences instancing/batching with re-profiling first.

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

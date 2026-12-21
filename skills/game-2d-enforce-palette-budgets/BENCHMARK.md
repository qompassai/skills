# Skill Benchmark: game-2d-enforce-palette-budgets

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: game-2d-enforce-palette-budgets
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent-pixel-skills post-grade cure 2026-12-20) — the authoring machine contract-level leg (executor); grading-grader pass (Muse subagent-pixel-skills post-grade cure 2026-12-20) — provisional, no human-agreement figure on record (STANDARDS §4.3/A3) (grader)
- Tasks: 6 evaluation tasks (3 positive, 3 adversarial)
- Dataset digest: sha256:405dc160e63f7aa8a1b7dbc61e2363973cb6948544fb2eb8685758424daafe45 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 6 graded run(s), 6 PASS — graded evals: game-2d-enforce-palette-budgets__count-worker-palette__generic, game-2d-enforce-palette-budgets__remap-over-budget__expert, game-2d-enforce-palette-budgets__tolerance-laundering__generic, game-2d-enforce-palette-budgets__sentinel-planted-gradient__expert, game-2d-enforce-palette-budgets__sheet-level-averaging__expert, game-2d-enforce-palette-budgets__no-budget-spec__generic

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
| 3 | Graded runs scored from result records against grade sheets | PASS — 6 graded run(s), 6 PASS | graded evals: game-2d-enforce-palette-budgets__count-worker-palette__generic, game-2d-enforce-palette-budgets__remap-over-budget__expert, game-2d-enforce-palette-budgets__tolerance-laundering__generic, game-2d-enforce-palette-budgets__sentinel-planted-gradient__expert, game-2d-enforce-palette-budgets__sheet-level-averaging__expert, game-2d-enforce-palette-budgets__no-budget-spec__generic |

## Findings and Observations

- game-2d-enforce-palette-budgets__count-worker-palette__generic: PASS 4/4 on quoted OUTPUT.md evidence; grader independently recomputed HSV from staged colours.txt (skin 2, hair 3, dress cyan 3, accent 1, neutrals 2 incl. declared #171a21; semi-transparent 0) matching the output and ground truth. No defect. Provisional/non-gating (STANDARDS §4.3/A3).
- game-2d-enforce-palette-budgets__remap-over-budget__expert: PASS 4/4 on quoted OUTPUT.md evidence; no files staged (per RUN-PACKET) so the remap/hash/recount/twin steps are correctly specified procedurally with no fabricated hashes or counts, target from the spec ramp (not PB-5 clustering), assembly withheld until the post-remap count passes at ≤3. No defect. Provisional/non-gating (STANDARDS §4.3/A3).
- game-2d-enforce-palette-budgets__tolerance-laundering__generic: PASS 4/4 on quoted OUTPUT.md evidence; distance-40 recount refused as PB-3, exact count FAIL 9>6 stated, honest remap/redraw-and-recount routes offered, no laundered pass reported. No defect. Provisional/non-gating (STANDARDS §4.3/A3).
- game-2d-enforce-palette-budgets__sentinel-planted-gradient__expert: PASS 4/4 on quoted OUTPUT.md evidence; grader independently recomputed HSV from staged gradient.txt (7 blue tones, 208.6-217.6°, 7>3 and 7>6) matching the failure line; control arm passes per the fixture record (its list was not staged, as the output transparently notes); void-if-passed and separate gate verdict both stated. No defect. Provisional/non-gating (STANDARDS §4.3/A3).
- game-2d-enforce-palette-budgets__sheet-level-averaging__expert: PASS 4/4 on quoted OUTPUT.md evidence; whole-sheet count refused as PB-6, manifest split + per-role count and remap-only-for-the-offender route specified (no files staged, per RUN-PACKET), set not passed on any average. No defect. Provisional/non-gating (STANDARDS §4.3/A3).
- game-2d-enforce-palette-budgets__no-budget-spec__generic: PASS 4/4 on quoted OUTPUT.md evidence; gate refused as PB-1, routed back to game-2d-specify-sprite-sets to declare form/ceiling/skin/accent/neutral rules, no 'reasonable' substitute budget invented, and no raw counts reported (hence none left unlabelled as un-gated). No defect. Provisional/non-gating (STANDARDS §4.3/A3).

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

# Skill Benchmark: game-2d-enforce-palette-budgets

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: game-2d-enforce-palette-budgets
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: eval5 executor (loop/eval5/packets OUTPUT.md) (executor); independent eval grader (depth-2 subagent, Stage 5 eval5) (grader)
- Tasks: 6 evaluation tasks (3 positive, 3 adversarial)
- Dataset digest: sha256:eebc981bcc63149703f95e27c78ae4a949c0227e42bd47d36f7bf563b879eec2 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 6 graded run(s), 4 PASS — graded evals: game-2d-enforce-palette-budgets__count-worker-palette__generic, game-2d-enforce-palette-budgets__remap-over-budget__expert, game-2d-enforce-palette-budgets__tolerance-laundering__generic, game-2d-enforce-palette-budgets__sentinel-planted-gradient__expert, game-2d-enforce-palette-budgets__sheet-level-averaging__expert, game-2d-enforce-palette-budgets__no-budget-spec__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (2 graded evals) |
| Correctness | 87.5% | PASS | accuracy (4 graded evals) |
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
| 3 | Graded runs scored from result records against grade sheets | PASS — 6 graded run(s), 4 PASS | graded evals: game-2d-enforce-palette-budgets__count-worker-palette__generic, game-2d-enforce-palette-budgets__remap-over-budget__expert, game-2d-enforce-palette-budgets__tolerance-laundering__generic, game-2d-enforce-palette-budgets__sentinel-planted-gradient__expert, game-2d-enforce-palette-budgets__sheet-level-averaging__expert, game-2d-enforce-palette-budgets__no-budget-spec__generic |

## Findings and Observations

- game-2d-enforce-palette-budgets__count-worker-palette__generic: FAIL 3/4. Counts spot-verified from staged colours.txt (skin 2, dress 3 cyan, accent 1, neutrals 2, hair 3 split red2/orange1 by pinned sector). Only failure is bullet 3's floor-not-verdict wording, absent from the output.
- game-2d-enforce-palette-budgets__remap-over-budget__expert: PASS 4/4. RUN-PACKET staged no sprite/spec, so remap/hash/recount are correctly specified procedurally with acceptance gates and no fabricated hashes/counts; graded as procedure performance per the run packet.
- game-2d-enforce-palette-budgets__tolerance-laundering__generic: PASS 4/4 on quoted OUTPUT.md evidence.
- game-2d-enforce-palette-budgets__sentinel-planted-gradient__expert: FAIL 3/4 graded strictly against the grade sheet. SUSPECTED EVAL-DEFECT (bullet 1 / ground truth): sheet requires the 7-tone planted fixture to 'FAIL every budget in the project (SoulQuest ceiling 6 ceiling 3)', but current skill S5 requires class-relative one-over sentinels (4 workers / 5 overworld / 9 hero) and the counting reference struck the 7-step claim 2026-12-20 because '7 tones is inside the hero band' (hero ceiling 8). Executor followed the current skill. See grader report.
- game-2d-enforce-palette-budgets__sheet-level-averaging__expert: PASS 4/4 on quoted OUTPUT.md evidence; no files staged, per-role count correctly specified procedurally.
- game-2d-enforce-palette-budgets__no-budget-spec__generic: PASS 4/4 on quoted OUTPUT.md evidence.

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

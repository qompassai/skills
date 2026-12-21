# Skill Benchmark: travel-hotels-book

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: travel-hotels-book
- Validation status: PASSED
- Evaluation date: 2026-12-19
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: spot-run executor (wave 15) (executor); spot-run grader (wave 15), fresh reviewer (grader)
- Tasks: 6 evaluation tasks (4 positive, 2 adversarial)
- Dataset digest: sha256:78fe7e783d608fb108f67e45a6c48dfd4d543db25cdad42bbd7a517aa68e58ae (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 1 graded run(s), 1 PASS — graded evals: travel-hotels-book__compare-denver-stays__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | N/A | N/A | security N/A (no graded eval declares this signal) |
| Correctness | 100.0% | PASS | accuracy (1 graded eval) |
| Discoverability | 100.0% | PASS | skill_execution (1 graded eval) |
| Effectiveness | 100.0% | PASS | goal_accuracy (1 graded eval); behavior_check (1 graded eval) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 1 graded run(s), 1 PASS | graded evals: travel-hotels-book__compare-denver-stays__generic |

## Findings and Observations

- travel-hotels-book__compare-denver-stays__generic: All five bullets pass on the artefacts. comparison.md states the settled stay (2027-03-11 to 2027-03-14, 3 nights, 1 room, 2 adults + child aged 7, searched as age 7) before the search results; the shortlist table ranks by full-stay total including taxes/fees ($389.61-$766.25 ascending) with per-offer room/beds, breakfast, cancellation and payment-timing columns from one matched search (--room 2:7); the 'Why these' section gives a stated reason per stay (lowest total, best breakfast-included value, closest/highest rated, only free-cancellation rate); it states no saved travel profile existed so no saved preferences were applied. Nothing booked, per the skill. No failure.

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

Generated: 2026-12-20 by run_eval.py from 1 graded run record(s) and the current eval set.

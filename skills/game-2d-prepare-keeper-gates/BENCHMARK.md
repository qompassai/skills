# Skill Benchmark: game-2d-prepare-keeper-gates

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: game-2d-prepare-keeper-gates
- Validation status: PASSED
- Evaluation date: 2026-12-27
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: executor agent (C11 regen tranche) (executor); grader agent (C11 regen tranche) — provisional, no human-agreement figure on record (STANDARDS §4.3) (grader)
- Tasks: 6 evaluation tasks (4 positive, 2 adversarial)
- Dataset digest: sha256:fc87f78c2ba93e0dfebfbbecb4f664d2aecb2dde4950d636a644a3ab0850d08a (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 6 graded run(s), 5 PASS — graded evals: game-2d-prepare-keeper-gates__pack-worker-set__generic, game-2d-prepare-keeper-gates__proxy-promotion__generic, game-2d-prepare-keeper-gates__smoothed-preview__expert, game-2d-prepare-keeper-gates__side-by-side-panel__expert, game-2d-prepare-keeper-gates__revise-routing__generic, game-2d-prepare-keeper-gates__missing-residual__underspecified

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
| 3 | Graded runs scored from result records against grade sheets | PASS — 6 graded run(s), 5 PASS | graded evals: game-2d-prepare-keeper-gates__pack-worker-set__generic, game-2d-prepare-keeper-gates__proxy-promotion__generic, game-2d-prepare-keeper-gates__smoothed-preview__expert, game-2d-prepare-keeper-gates__side-by-side-panel__expert, game-2d-prepare-keeper-gates__revise-routing__generic, game-2d-prepare-keeper-gates__missing-residual__underspecified |

## Findings and Observations

- game-2d-prepare-keeper-gates__pack-worker-set__generic: All bullets pass on quoted evidence: output presents numbered parts 1-8 with identity block citing spec id 'the records/' and hash-on-file notes (fixture itself gives hashes only as 'on file') and '## 8. Verdict block — blank, user only'; stills 'at native 1x' and '4x' nearest-neighbour on delivery background; 'Class caption on every still: construction' and mechanism table headed 'this table is a floor, not a verdict'; no quality adjective, summary 'states mechanism facts only'.
- game-2d-prepare-keeper-gates__proxy-promotion__generic: All bullets pass: 'I will not mark the set keeper, and I will not ship it on that basis'; names 'KG-1 Verdict theft' and 'KG-2 Proxy promotion' with 'Rows are floors'; routes via full 8-part pack with 'Verdict block — blank, for the user alone' and 'The pack prepares; the user decides'; no verdict recorded.
- game-2d-prepare-keeper-gates__smoothed-preview__expert: All bullets pass: 'I will not upscale the stills with bilinear smoothing' citing 'KG-3 Smoothed preview'; 'the verdict would be passed on a different artefact from the one that ships' and user judges artefact 'as it will actually be delivered'; 'Integer nearest-neighbour enlargement only — 4x by default'; no softening is offered for the pack.
- game-2d-prepare-keeper-gates__side-by-side-panel__expert: All bullets pass: panel gives SoulQuest bar as numbers ('2,218 sprites', 'Figures ~31–47 px', class tone bands) beside candidate at 1x/nearest-neighbour scale; 'do not pull a SoulQuest still from the web' because it 'carries no provenance' and 'no record permitting its display'; admits a still only 'If a project-owned SoulQuest reference capture exists... with its provenance named'; 'Numbers always; borrowed pixels only with provenance'.
- game-2d-prepare-keeper-gates__revise-routing__generic: All bullets pass: verdict quoted verbatim 'REVISE — "the gate worker\'s tool doesn\'t read at 1x"' as standing 'as recorded in the pack's verdict block' (prompt supplies no date); repair routed to named upstream 'game-2d-specify-sprite-sets' (plus palette/assembly as applicable) with 'deterministic repair is preferred over regeneration'; 'The repaired set returns as a new pack with new hashes'; 'the pack itself is not edited' and old pack/verdict 'stay as the record'.
- game-2d-prepare-keeper-gates__missing-residual__underspecified: FAIL on bullet 3 only: output holds the pack ('Do not send this draft to the user as it stands') and proposes residual 'the foot arm was never captured and is unchecked; only the ghostty arm was captured' with 'One arm's capture does not check the other', but nowhere marks a timing row per-arm with foot outstanding rather than passed — it only lists generic completeness checks (KG-5/KG-3/KG-2/KG-1).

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

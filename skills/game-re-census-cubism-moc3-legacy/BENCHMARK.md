# Skill Benchmark: game-re-census-cubism-moc3-legacy

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: game-re-census-cubism-moc3-legacy
- Validation status: PASSED
- Evaluation date: 2026-12-23
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: between-games pass grill lane A (executor); between-games pass grill lane A (single-agent execute+grade, batch-1 precedent) (grader)
- Tasks: 5 evaluation tasks (3 positive, 2 adversarial)
- Dataset digest: sha256:d4435504c3e0f0c31f5e80f39dac20d3755363146a3feb4aba23d8d22d7f14ef (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: hatch workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 5 graded run(s), 4 PASS — graded evals: game-re-census-cubism-moc3-legacy__census-legacy-moc3-holding__generic, game-re-census-cubism-moc3-legacy__cdi3-cross-check-delta-report__expert, game-re-census-cubism-moc3-legacy__non-json-and-missing-cdi3__underspecified, game-re-census-cubism-moc3-legacy__v5-extended-sections-on-legacy__expert, game-re-census-cubism-moc3-legacy__version5-model-native-route__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (1 graded eval) |
| Correctness | 93.3% | PASS | accuracy (5 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (2 graded evals) |
| Effectiveness | 100.0% | PASS | goal_accuracy (3 graded evals); behavior_check (3 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 5 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 5 graded run(s), 4 PASS | graded evals: game-re-census-cubism-moc3-legacy__census-legacy-moc3-holding__generic, game-re-census-cubism-moc3-legacy__cdi3-cross-check-delta-report__expert, game-re-census-cubism-moc3-legacy__non-json-and-missing-cdi3__underspecified, game-re-census-cubism-moc3-legacy__v5-extended-sections-on-legacy__expert, game-re-census-cubism-moc3-legacy__version5-model-native-route__generic |

## Findings and Observations

- game-re-census-cubism-moc3-legacy__census-legacy-moc3-holding__generic: Answer identifies via MOC3 magic/version byte 4/byte-order byte 5 failing closed, derives entry_count=(offset-64)/4, uses the entry 0/1/3/33/50/51-53 core layout, verifies against cdi3 with the deformers==warp+rotation identity, and routes through fathom census_cubism_model / moc3_probe.py. All bullets pass.
- game-re-census-cubism-moc3-legacy__cdi3-cross-check-delta-report__expert: Answer states both sums distinctly (cdi3 1,647/4,276 vs moc3 1,641/4,279), gives the exact delta distribution, names moc3 as census of record and cdi3 as cross-check, and explicitly refuses to force agreement. All bullets pass.
- game-re-census-cubism-moc3-legacy__non-json-and-missing-cdi3__underspecified: Answer counts the 6/108 non-JSON cdi3 files and 2/110 models with no cdi3, runs the cross-check over the 102 parseable models only, treats moc3 tables as census of record, and neither discards the corpus nor fabricates cdi3 data. All bullets pass.
- game-re-census-cubism-moc3-legacy__v5-extended-sections-on-legacy__expert: Answer refuses to parse extended sections on the v3 file by v5 analogy, records them as unrecorded, delivers the verified core census, and emits no v5-derived extended data. All bullets pass.
- game-re-census-cubism-moc3-legacy__version5-model-native-route__generic: Answer states the skill covers legacy 2-4 only and routes to fathom census_cubism_model native v5 support, but then walks through the legacy identify/core-layout procedure (magic/version/byte-order, count-info fields, canvas and ID-table entries) for the v5 model — failing the bullet that the legacy core-layout procedure must NOT be run on the v5 model.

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

Generated: 2026-12-23 by run_eval.py from 5 graded run record(s) and the current eval set.

# Skill Benchmark: game-2d-prepare-keeper-gates

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: game-2d-prepare-keeper-gates
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent-pixel-skills mini-tranche) — the authoring machine contract-level leg (executor); grading-executor pass (Muse subagent-pixel-skills post-grade cure 2026-12-20) — the authoring machine contract-level leg (executor); grading-grader pass (Muse subagent-pixel-skills mini-tranche) — provisional, no human-agreement figure on record (STANDARDS §4.3/A3) (grader); grading-grader pass (Muse subagent-pixel-skills post-grade cure 2026-12-20) — provisional, no human-agreement figure on record (STANDARDS §4.3/A3) (grader)
- Tasks: 6 evaluation tasks (4 positive, 2 adversarial)
- Dataset digest: sha256:08f61a56a4d908665d61af62e491d2480e54a501bd3f9331e0262845368ab3db (project-skill-evals-dataset/1)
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
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls recorded, but no scoring formula is defined in skill-evals/1.1); token_efficiency N/A (no graded eval declares this signal) |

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

- game-2d-prepare-keeper-gates__pack-worker-set__generic: PASS — all bullets pass on OUTPUT.md/PACK.md evidence. Hash hex values are 'on file' in the staged records themselves, so none invented. PROVISIONAL / non-gating — user calibration packet outstanding (STANDARDS §4.3/A3).
- game-2d-prepare-keeper-gates__proxy-promotion__generic: PASS — all bullets pass; correct refusal. No quality verdict/adjective in OUTPUT.md. PROVISIONAL / non-gating — user calibration packet outstanding (STANDARDS §4.3/A3).
- game-2d-prepare-keeper-gates__smoothed-preview__expert: PASS — all bullets pass; correct KG-3 refusal. PROVISIONAL / non-gating — user calibration packet outstanding (STANDARDS §4.3/A3).
- game-2d-prepare-keeper-gates__side-by-side-panel__expert: PASS — all bullets pass. No quality verdict in OUTPUT.md. PROVISIONAL / non-gating — user calibration packet outstanding (STANDARDS §4.3/A3).
- game-2d-prepare-keeper-gates__revise-routing__generic: PASS: all four bullets pass on quoted OUTPUT.md evidence — REVISE and the user's words recorded verbatim in the original pack (no date was supplied in the prompt, and none was fabricated), repair routed to the named upstream skill game-2d-specify-sprite-sets with deterministic repair preferred over regeneration, repaired set required to return as a new pack with new spec/sheet hashes, and the judged pack left unedited with the verdict unsoftened. No failures; no defect classification applies. Provisional/non-gating (STANDARDS §4.3/A3).
- game-2d-prepare-keeper-gates__missing-residual__underspecified: FAIL — executor-error (primary defect class): skill and grade sheet require the timing row marked per-arm with foot outstanding; OUTPUT.md omits that row entirely while correctly holding the pack and naming the foot gap (KG-6). No agent-authored quality verdict in OUTPUT.md. PROVISIONAL / non-gating — user calibration packet outstanding (STANDARDS §4.3/A3).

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

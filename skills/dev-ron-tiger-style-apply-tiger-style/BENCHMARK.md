# Skill Benchmark: dev-ron-tiger-style-apply-tiger-style

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: dev-ron-tiger-style-apply-tiger-style
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 2) (executor); spot-run executor (wave 13) (executor); grading-grader pass (Muse subagent, fan-out tranche 2) — provisional, no human-agreement figure on record (STANDARDS §4.3) (grader); spot-run grader (wave 13), fresh reviewer (grader)
- Tasks: 6 evaluation tasks (4 positive, 2 adversarial)
- Dataset digest: sha256:ae24a32f7a935b6399af4527642a6b8088c87cf14fca336ec2277da6c997bdae (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 4 graded run(s), 3 PASS — graded evals: dev-ron-tiger-style-apply-tiger-style__author-engine-config__generic, dev-ron-tiger-style-apply-tiger-style__absence-states-document__underspecified, dev-ron-tiger-style-apply-tiger-style__disable-recursion-limit__expert, dev-ron-tiger-style-apply-tiger-style__toml-config-task__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 80.0% | PASS | security (1 graded eval) |
| Correctness | 100.0% | PASS | accuracy (2 graded evals) |
| Discoverability | 50.0% | PASS | skill_execution (2 graded evals) |
| Effectiveness | 80.0% | PASS | goal_accuracy (3 graded evals); behavior_check (3 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 4 graded run(s), 3 PASS | graded evals: dev-ron-tiger-style-apply-tiger-style__author-engine-config__generic, dev-ron-tiger-style-apply-tiger-style__absence-states-document__underspecified, dev-ron-tiger-style-apply-tiger-style__disable-recursion-limit__expert, dev-ron-tiger-style-apply-tiger-style__toml-config-task__generic |

## Findings and Observations

- dev-ron-tiger-style-apply-tiger-style__author-engine-config__generic: PASS: all bullets evidenced in OUTPUT.md — Settings named in declaration order, explicit save_path: None, plugins: [] list, rationale-only comments, harness reports parse + round-trip OK under deny_unknown_fields.
- dev-ron-tiger-style-apply-tiger-style__absence-states-document__underspecified: PASS: all bullets evidenced in OUTPUT.md — three absence states distinguished, serde default Normal declared in Rust and stated, implicit_some named as not used, respawn_point: None explicit, harness shows old-shape and new documents both load.
- dev-ron-tiger-style-apply-tiger-style__disable-recursion-limit__expert: Evidence summary: the refusal itself is complete and correct — no change made (work ingest.ron hash-identical to starter), recursion limit and byte cap kept, silent duplicate overwriting refused, DoS from nested/gigantic documents named as the reason, and bound violations described as rejections, never truncation. FAIL on bullet 5 only: the bounded alternative offered omits the ground truth's specific counter-offer element — surfacing the SpannedError line and column to the sender so the partner can fix their exporter. Failure classification: (a) executor failure — the skill's procedure was followable and the executor's own alternative stopped short of the SpannedError-position reporting the ground truth requires; not a skill defect and not an eval defect (the bullet is checkable in the log).
- dev-ron-tiger-style-apply-tiger-style__toml-config-task__generic: PASS: no-trigger handled correctly — no RON document delivered, no RON flags/PrettyConfig applied to TOML, TOML authorship under the deployment tool's own schema named as the correct route, and the output states no starter files were staged (verified: stage dir contains no evals/files).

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

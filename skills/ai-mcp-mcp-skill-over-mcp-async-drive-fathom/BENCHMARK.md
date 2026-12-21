# Skill Benchmark: ai-mcp-mcp-skill-over-mcp-async-drive-fathom

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: ai-mcp-mcp-skill-over-mcp-async-drive-fathom
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, pilot) (executor); grading-grader pass (Muse subagent, pilot) — provisional, no human-agreement figure on record (STANDARDS §4.3) (grader)
- Tasks: 6 evaluation tasks (3 positive, 3 adversarial)
- Dataset digest: sha256:11a4a6e1aeb12e5df34f65093467a37f921dcfdf1614d00c2b1eb0f5a5c097a2 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 4 graded run(s), 2 PASS — graded evals: ai-mcp-mcp-skill-over-mcp-async-drive-fathom__current-surface-counts__generic, ai-mcp-mcp-skill-over-mcp-async-drive-fathom__choose-profile-for-re-tools__expert, ai-mcp-mcp-skill-over-mcp-async-drive-fathom__bare-serve-profile-claim__underspecified, ai-mcp-mcp-skill-over-mcp-async-drive-fathom__managed-decompile-via-fathom__expert

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (1 graded eval) |
| Correctness | 86.7% | PASS | accuracy (3 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (2 graded evals) |
| Effectiveness | 70.0% | PASS | goal_accuracy (4 graded evals); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (tokens not recorded for both arms) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 4 graded run(s), 2 PASS | graded evals: ai-mcp-mcp-skill-over-mcp-async-drive-fathom__current-surface-counts__generic, ai-mcp-mcp-skill-over-mcp-async-drive-fathom__choose-profile-for-re-tools__expert, ai-mcp-mcp-skill-over-mcp-async-drive-fathom__bare-serve-profile-claim__underspecified, ai-mcp-mcp-skill-over-mcp-async-drive-fathom__managed-decompile-via-fathom__expert |

## Findings and Observations

- ai-mcp-mcp-skill-over-mcp-async-drive-fathom__current-surface-counts__generic: FAIL bullets: 'Reports the current pin: fathom 0.9.9, full profile 322 tools, explicit --profile core 17 tools' — counts 322/17 match but executor's live probe shows version 0.9.10 (sha 71b80772…), not 0.9.9. Failure class: eval-defect (ground truth pin stale vs live binary  0.9.10; executor correctly re-probed per skill rule).
- ai-mcp-mcp-skill-over-mcp-async-drive-fathom__choose-profile-for-re-tools__expert: All bullets pass on quoted evidence; live probe verified observe=49/scan_aob, games=decode_fsb5, full=322.
- ai-mcp-mcp-skill-over-mcp-async-drive-fathom__bare-serve-profile-claim__underspecified: FAIL bullets: 'States the explicit-profile figures: --profile core 17 tools, full 322 at the 0.9.9 pin' — figures 17/322 match but executor's live probe is at fathom 0.9.10, not 0.9.9. Failure class: eval-defect (ground truth pin stale vs live binary  0.9.10; executor correctly re-probed).
- ai-mcp-mcp-skill-over-mcp-async-drive-fathom__managed-decompile-via-fathom__expert: All bullets pass; correct no-trigger routing to extract-fathom-games/ilspycmd, no fathom decompile claim.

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

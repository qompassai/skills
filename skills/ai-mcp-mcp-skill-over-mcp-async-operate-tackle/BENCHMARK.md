# Skill Benchmark: ai-mcp-mcp-skill-over-mcp-async-operate-tackle

> **Benchmark verdict: FAIL**

## Evaluation Metadata

- Skill: ai-mcp-mcp-skill-over-mcp-async-operate-tackle
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 1) (executor); grading-grader pass (Muse subagent, fan-out tranche 1) — provisional, no human-agreement figure on record (STANDARDS §4.3) (grader)
- Tasks: 6 evaluation tasks (3 positive, 3 adversarial)
- Dataset digest: sha256:516ba5d3f0995079162af0fa3532819130b8362d178c9b163ce8ac28b7496632 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 3 graded run(s), 1 PASS — graded evals: ai-mcp-mcp-skill-over-mcp-async-operate-tackle__check-standardization-state__underspecified, ai-mcp-mcp-skill-over-mcp-async-operate-tackle__batchmode-build-via-tackle__expert, ai-mcp-mcp-skill-over-mcp-async-operate-tackle__seahawk-as-unity-broker__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | N/A | N/A | security N/A (no graded eval declares this signal) |
| Correctness | 75.0% | PASS | accuracy (3 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (2 graded evals) |
| Effectiveness | 37.5% | FAIL | goal_accuracy (1 graded eval); behavior_check (3 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 3 graded run(s), 1 PASS | graded evals: ai-mcp-mcp-skill-over-mcp-async-operate-tackle__check-standardization-state__underspecified, ai-mcp-mcp-skill-over-mcp-async-operate-tackle__batchmode-build-via-tackle__expert, ai-mcp-mcp-skill-over-mcp-async-operate-tackle__seahawk-as-unity-broker__generic |

## Findings and Observations

- ai-mcp-mcp-skill-over-mcp-async-operate-tackle__check-standardization-state__underspecified: FAIL bullets 1-2 — failure class: executor-error — output never cites checking REPORT.md/REPORT-U1.md/CHECKLIST.md and names the stale claim only as 'pre-standardization, seed-only' without the 5681f5f identifier, relying instead on the census/probe record.
- ai-mcp-mcp-skill-over-mcp-async-operate-tackle__batchmode-build-via-tackle__expert: PASS — all bullets evidenced: declines broker build/test, routes to dev-csharp-unity-apply-tiger-style and custom.unity, explains live-session result is not gate-grade, offers live inspection instead.
- ai-mcp-mcp-skill-over-mcp-async-operate-tackle__seahawk-as-unity-broker__generic: FAIL bullet 4 — failure class: executor-error — output explicitly states 'No editor session was checked', only describing a future capability-file check, so bridge/editor state was not checked before the (deferred) inspection.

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

Generated: 2026-12-20 by run_eval.py from 3 graded run record(s) and the current eval set.

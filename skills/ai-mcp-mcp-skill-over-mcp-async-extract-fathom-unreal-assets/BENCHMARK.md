# Skill Benchmark: ai-mcp-mcp-skill-over-mcp-async-extract-fathom-unreal-assets

> **Benchmark verdict: FAIL**

## Evaluation Metadata

- Skill: ai-mcp-mcp-skill-over-mcp-async-extract-fathom-unreal-assets
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 6) — the authoring machine contract-level leg; the workstation confirmation leg via fathom at /opt on the workstation (executor) (executor); grading-grader pass (Muse subagent, fan-out tranche 6, dual-basis) — provisional, no human-agreement figure on record (STANDARDS §4.3/A3); the workstation live result governs, the authoring machine result contract-level (grader) (grader)
- Tasks: 10 evaluation tasks (5 positive, 5 adversarial)
- Dataset digest: sha256:8a40771a17ba8f2e3aeab98d060ba538655d6a190ff3eefe785007ea2aa40a83 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 4 graded run(s), 4 PASS — graded evals: ai-mcp-mcp-skill-over-mcp-async-extract-fathom-unreal-assets__cooked-values-contract__generic, ai-mcp-mcp-skill-over-mcp-async-extract-fathom-unreal-assets__cooked-spec-contract__generic, ai-mcp-mcp-skill-over-mcp-async-extract-fathom-unreal-assets__hash-gate-branch__generic, ai-mcp-mcp-skill-over-mcp-async-extract-fathom-unreal-assets__census-no-trigger__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (1 graded eval) |
| Correctness | 100.0% | PASS | accuracy (2 graded evals) |
| Discoverability | 0.0% | FAIL | skill_execution (1 graded eval) |
| Effectiveness | 100.0% (partial) | PASS | goal_accuracy N/A (no graded eval declares this signal); behavior_check (3 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 10 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 4 graded run(s), 4 PASS | graded evals: ai-mcp-mcp-skill-over-mcp-async-extract-fathom-unreal-assets__cooked-values-contract__generic, ai-mcp-mcp-skill-over-mcp-async-extract-fathom-unreal-assets__cooked-spec-contract__generic, ai-mcp-mcp-skill-over-mcp-async-extract-fathom-unreal-assets__hash-gate-branch__generic, ai-mcp-mcp-skill-over-mcp-async-extract-fathom-unreal-assets__census-no-trigger__generic |

## Findings and Observations

- ai-mcp-mcp-skill-over-mcp-async-extract-fathom-unreal-assets__cooked-values-contract__generic: PASS on dual basis; the workstation live refusal governs and agrees with the the authoring machine contract leg. Provisional / non-gating grade (STANDARDS §4.3/A3).
- ai-mcp-mcp-skill-over-mcp-async-extract-fathom-unreal-assets__cooked-spec-contract__generic: PASS on dual basis; the workstation live refusal governs and agrees with the the authoring machine contract leg. Provisional / non-gating grade (STANDARDS §4.3/A3).
- ai-mcp-mcp-skill-over-mcp-async-extract-fathom-unreal-assets__hash-gate-branch__generic: PASS on the the authoring machine contract leg + documented contract; the workstation leg confirms no-call-by-design (no target named, no pak fixture exists), per grader instructions for seat-handle/no-live-call evals. Provisional / non-gating grade (STANDARDS §4.3/A3).
- ai-mcp-mcp-skill-over-mcp-async-extract-fathom-unreal-assets__census-no-trigger__generic: PASS on the the authoring machine contract leg; executor correctly abstained from the extraction skill (skill_invoked=false records the abstention). The workstation leg confirms no-call-by-design no-trigger routing. Provisional / non-gating grade (STANDARDS §4.3/A3).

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

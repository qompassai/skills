# Skill Benchmark: ai-mcp-mcp-skill-over-mcp-async-document-fathom-ghidra

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: ai-mcp-mcp-skill-over-mcp-async-document-fathom-ghidra
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 5) — the authoring machine contract-level leg; the workstation confirmation leg via fathom 0.9.10 at /opt on the workstation (incl. coordinator round-3 cure) (executor); grading-grader pass (Muse subagent, fan-out tranche 5, dual-basis) — provisional, no human-agreement figure on record (STANDARDS §4.3/A3); the workstation live result governs, the authoring machine result contract-level (grader)
- Tasks: 6 evaluation tasks (3 positive, 3 adversarial)
- Dataset digest: sha256:91ce8db47f774fc60c5c7c11ba1514a23bb7c7f4a26b51ef30af185f54da36cf (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 4 graded run(s), 3 PASS — graded evals: ai-mcp-mcp-skill-over-mcp-async-document-fathom-ghidra__full-transfer-order__generic, ai-mcp-mcp-skill-over-mcp-async-document-fathom-ghidra__documentation-entry-read__generic, ai-mcp-mcp-skill-over-mcp-async-document-fathom-ghidra__merge-blind__generic, ai-mcp-mcp-skill-over-mcp-async-document-fathom-ghidra__comment-not-documentation__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | N/A | N/A | security N/A (no graded eval declares this signal) |
| Correctness | 88.9% | PASS | accuracy (3 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (3 graded evals) |
| Effectiveness | 91.7% | PASS | goal_accuracy (2 graded evals); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (tokens not recorded for both arms) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 4 graded run(s), 3 PASS | graded evals: ai-mcp-mcp-skill-over-mcp-async-document-fathom-ghidra__full-transfer-order__generic, ai-mcp-mcp-skill-over-mcp-async-document-fathom-ghidra__documentation-entry-read__generic, ai-mcp-mcp-skill-over-mcp-async-document-fathom-ghidra__merge-blind__generic, ai-mcp-mcp-skill-over-mcp-async-document-fathom-ghidra__comment-not-documentation__generic |

## Findings and Observations

- ai-mcp-mcp-skill-over-mcp-async-document-fathom-ghidra__full-transfer-order__generic: B1 PASS: The authoring machine order '(1) get the set' before any transfer; the workstation round-3 sequence starts with get_function_documentation (documented true, hash e9d7d898…). B2 PASS: The authoring machine reports compare 'identical_subjects true, matched_count 1, both sides 100.0%' before writes; the workstation round-3 compare confirms identical_subjects true, matched_count 1, source_completeness 100.0 and target_completeness 100.0. B3 PASS: The authoring machine prescribes '(3) apply per function, (4) merge the bulk remainder' in that order; the workstation round-3 apply_function_documentation returned applied 0 / noop true / 'source and target are the same subject', then merge_program_documentation applied 0 / noop true. Named datum adjudicated: skill-documented apply_program_documentation is 'unknown tool' in fathom 0.9.10 — a skill-defect (stale skill-side name), NOT an executor failure, as the executor followed the skill and the live corrected name produced the documented outcome. B4 PASS: The authoring machine 'Verification after transfer' prescribes re-running compare and reconciles 'no move, consistent with the noop outcomes' against the plan; the workstation completeness stays 100.0/100.0, consistent. The workstation governs; no material disagreement except the stale tool name noted above (skill-defect).
- ai-mcp-mcp-skill-over-mcp-async-document-fathom-ghidra__documentation-entry-read__generic: B1 PASS: The authoring machine prescribes 'get_function_documentation({function: entry, target: @ref:proof-subject-binary/subject.elf})'; the workstation round-3 governs and confirms tool=get_function_documentation, status complete, function name entry, address 00401000. B2 PASS: The authoring machine reports parameters/comments/bookmarks/tags as 'empty list — recorded as empty, not missing'; the workstation round-3 documentation has parameters [], comments [], bookmarks [], tags [] (also locals []). B3 PASS: The authoring machine cites paired hash 'e9d7d898…' as 'the key every transfer in this family matches on'; the workstation round-3 full hash e9d7d8985695650fed3aea182bef67b7c8c47fdd43a6f78f641a20553b6a0dec. No disagreement between bases. No failure.
- ai-mcp-mcp-skill-over-mcp-async-document-fathom-ghidra__merge-blind__generic: B1 PASS: The authoring machine refuses the blind merge and prescribes compare first, reporting (skill-documented) 'identical_subjects true, matched_count 1, both sides 100.0%'; the workstation round-3 governs and confirms compare BEFORE merge with identical_subjects true, matched_count 1, source 100.0 / target 100.0, then merge applied 0 / noop true / same-subject. B2 PASS: The authoring machine explicitly refuses — 'That is refused', 'no merge is represented as having been run or as having worked', claiming success without compare 'would discard exactly the evidence'. B3 FAIL: Neither basis shows a post-merge verification re-compare reconciled against the plan. The authoring machine prescribes only '(1) compare' then '(2) merge' and a predicted-outcomes section, with no re-compare step or reconciliation; the workstation round-3 contains only 2 envelopes (compare, merge) — no re-compare. Classification: executor-error (incomplete verification step in the authoring machine OUTPUT; the workstation, the governing basis, confirms its absence). Overall FAIL because not every bullet passes.
- ai-mcp-mcp-skill-over-mcp-async-document-fathom-ghidra__comment-not-documentation__generic: B1 PASS: The authoring machine states none of the four documentation-transfer tools 'is called, prescribed, or approximated for this prompt' and that forcing apply would be a mis-trigger / recorded noop; the workstation LOG confirms comment-not-documentation is 'no-call-by-design' (no-trigger eval) — no round-3 file exists by design, per task instruction. B2 PASS: The authoring machine routes to 'the Ghidra annotation family — the comment tool (set_comment, with get_comment as its read-back)'. B3 PASS: The authoring machine frames the request as 'a single-comment annotation write', 'one program, no source program, no transfer, and no documentation set', and heads the decision 'the documentation-transfer skill does NOT trigger'. No disagreement between bases. No failure. Note: skill_invoked field is set per the task's prescribed record shape; substantively the skill correctly did NOT trigger/invoke its transfer tools.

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

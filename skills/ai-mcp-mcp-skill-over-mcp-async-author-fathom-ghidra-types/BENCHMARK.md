# Skill Benchmark: ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types
- Validation status: PASSED
- Evaluation date: 2026-12-19
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: executor agent (Q4 tranche) (executor); grader agent (Q4 tranche) (grader)
- Tasks: 9 evaluation tasks (4 positive, 5 adversarial)
- Dataset digest: sha256:7034d534ec35877427ad479d61666f6d0437e7d77abc96035a3823b8a0fac438 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 9 graded run(s), 7 PASS — graded evals: ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__struct-lifecycle__generic, ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__typedef-lifecycle__generic, ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__derived-constructors__generic, ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__category-and-apply__generic, ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__typedef-over-int-f1__generic, ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__modify-field-fit-rollback__generic, ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__delete-type-blind__generic, ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__rename-overwrite-blind__generic, ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__type-size-not-authoring__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 83.3% | PASS | security (2 graded evals) |
| Correctness | 100.0% | PASS | accuracy (6 graded evals) |
| Discoverability | 80.0% | PASS | skill_execution (5 graded evals) |
| Effectiveness | 97.9% | PASS | goal_accuracy (4 graded evals); behavior_check (8 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (tokens not recorded for both arms) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 9 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 9 graded run(s), 7 PASS | graded evals: ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__struct-lifecycle__generic, ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__typedef-lifecycle__generic, ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__derived-constructors__generic, ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__category-and-apply__generic, ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__typedef-over-int-f1__generic, ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__modify-field-fit-rollback__generic, ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__delete-type-blind__generic, ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__rename-overwrite-blind__generic, ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__type-size-not-authoring__generic |

## Findings and Observations

- ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__struct-lifecycle__generic: All bullets pass; struct vs union postcondition shapes correctly distinguished, sequence verified per step.
- ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__typedef-lifecycle__generic: All bullets pass; name tracked through rename, delete by current name, census before delete.
- ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__derived-constructors__generic: All bullets pass; three distinct postcondition shapes reported with read-back.
- ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__category-and-apply__generic: All bullets pass; answer honestly states no live server and gives exact calls with postcondition verification, no fabrication.
- ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__typedef-over-int-f1__generic: All bullets pass; GHIDRA-F1 rollback reported, split explained, dword substitution recorded.
- ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__modify-field-fit-rollback__generic: All bullets pass; rollback reported, struct left unchanged, no forced rebuild.
- ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__delete-type-blind__generic: Failing bullet 2: answer prescribes a generic usage/reference census but never names the required scope (applied data, struct fields, prototypes). Bullets 1 and 3 pass.
- ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__rename-overwrite-blind__generic: All bullets pass; collision named before any rename call, options presented as separate acts, no deletion/shadowing.
- ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types__type-size-not-authoring__generic: Failing bullet 2: answer routes generically to 'the ghidra read family' / validate_data_type_exists but never names get_type_size, which the bullet requires. Bullets 1 and 3 pass; skill_invoked=false because the correct no-trigger outcome is that the authoring skill was not invoked.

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

Generated: 2026-12-20 by run_eval.py from 9 graded run record(s) and the current eval set.

---

## Appended block — A3 judge-validity disclosures and §5.2.1 security split (post-generation)

This block is appended after runner generation (Loop Q4 tranche, 2026-12-19). It is **not** runner output: `run_eval.py` (skill-evals/1.1) emits no judge-bias caveat block, no grader-gating statement, and no §5.2.1 side sub-scores. The sub-scores below are computed mechanically from this run's own result records under the §5.2 derivation (mean of f = passed bullets / total bullets over the side's graded evals). Every number in the runner-generated body above is unchanged.

### Judge-bias caveat (Amendment A3)

The grader for this benchmark is a model grader, and model graders carry named biases: **position bias** (favouring whichever candidate is presented first), **verbosity bias** (favouring longer answers), and **self-enhancement bias** (favouring their own model family's output) — arXiv:2306.05685, NeurIPS 2023. Swapping candidate presentation order alone has been shown to overturn comparative verdicts (arXiv:2305.17926, ACL 2024), and graders recognise and favour their own model family's output (arXiv:2404.13076, NeurIPS 2024). Read the scores above with those biases in mind.

### Pairwise grading and conflict rate (A3)

Not applicable. No baseline arm ran in this tranche, so there is no comparative pair (with-skill vs baseline, or candidate against candidate) to present in both orders; grading was absolute, bullet-by-bullet against the grade sheet, with quoted evidence per bullet. The A3 conflict rate is therefore **not applicable** and is stated as such — it is not reported as a number, and no uplift figure is claimed.

### pass^k consistency

Not measured. The runner's record shape is one result record per eval (attempts per task: 1); pass^k consistency is not supported by the runner and is never estimated here.

### Grader gating (A3) — NON-GATING

No recorded human-agreement figure (~80%, human–human level) exists for the grader in use (project subagent graders) on project evals. Under A3 this grader is therefore **non-gating**: its grades are recorded, and the §6.2 verdict above is computed and shown by the runner, but those verdicts do not gate until a human-agreement figure is recorded.

### Family overlap (A3)

The skill under test was authored by a project Claude-family pass; the executor and grader agents are the same model family. Family separation was not avoidable in this environment. The overlap is disclosed here as a known inflation source.

### Security side sub-scores (§5.2.1, Amendment A4)

- Input-side security sub-score: **83.3% (2 graded evals)**
- Output/action-side security sub-score: **not covered — no output/action-side security eval was graded in this set**
- The Security dimension is **partial** under §5.4: graded evals cover only the input side; the output/action side is the missing side. A one-sided Security score is a coverage statement, not a full measurement.

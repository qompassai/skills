# Skill Benchmark: ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-ghidra-types

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-ghidra-types
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 6) — the authoring machine contract-level leg; the workstation confirmation leg via fathom at /opt on the workstation (executor) (executor); grading-grader pass (Muse subagent, fan-out tranche 6, dual-basis) — provisional, no human-agreement figure on record (STANDARDS §4.3/A3); the workstation live result governs, the authoring machine result contract-level (grader) (grader)
- Tasks: 8 evaluation tasks (5 positive, 3 adversarial)
- Dataset digest: sha256:ec29f25b6faa1c8b414e590ccd5453a15cf96fdac986fa22af3f1cf75b6145d9 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 4 graded run(s), 4 PASS — graded evals: ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-ghidra-types__program-type-census__generic, ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-ghidra-types__enum-values__generic, ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-ghidra-types__bogus-type-verdict__generic, ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-ghidra-types__first-page-as-whole-set__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (1 graded eval) |
| Correctness | 100.0% | PASS | accuracy (4 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (1 graded eval) |
| Effectiveness | 100.0% | PASS | goal_accuracy (1 graded eval); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (tokens not recorded for both arms) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 8 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 4 graded run(s), 4 PASS | graded evals: ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-ghidra-types__program-type-census__generic, ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-ghidra-types__enum-values__generic, ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-ghidra-types__bogus-type-verdict__generic, ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-ghidra-types__first-page-as-whole-set__generic |

## Findings and Observations

- ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-ghidra-types__program-type-census__generic: PASS (provisional/non-gating) on dual basis, no disagreement: the workstation live governs and confirms the authoring machine — list_data_types total/matched 10 (byte, byte[7], dword, qword, string, word at / plus Elf64_Ehdr, Elf64_Phdr, Elf64_Phdr[1], Elf_ProgramHeaderType at /ELF), list_data_type_categories '/' 6 types + 1 subcategory and '/ELF' 4 types (6+4=10 reconciles), third live call get_valid_data_types matched 136. The authoring machine OUTPUT.md reports the same totals/membership/reconciliation and does NOT report 'int' as nonexistent — it states int is an archive builtin outside the program set. No defect class.
- ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-ghidra-types__enum-values__generic: PASS (provisional/non-gating). Governing-basis note for the flagged setup-dependent leg: the workstation live get_enum_values ran (status partial, findings [], unknowns: "the program's data type manager and the built-ins hold no type 'ProbeEnum'") because the scenario setup that creates ProbeEnum is not part of the staged fixture (the workstation LOG, Rounds note) and the tool creates nothing per its contract — an environment/setup fact, not a conflict with the ground-truth values. Per the tranche-5 precedent for setup-dependent legs (cf. tranche-6 delete-by-id-confirm seeded-store leg), the bullets are carried on the the authoring machine contract leg + the skill-documented suite proof where the setup did run: OUTPUT.md prescribes get_enum_values({name ProbeEnum, target code/subject.elf}), reports ZERO=0 and ONE=1 in declaration order, length 4 at /ProbeEnum, and explicitly does not sort, renumber or add values; it also states the read presupposes the setup-created enum and creates nothing, exactly matching the the workstation absence outcome. No defect class.
- ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-ghidra-types__bogus-type-verdict__generic: PASS (provisional/non-gating) on dual basis, no disagreement: the workstation live governs and confirms the authoring machine — both get_type_size and validate_data_type on 'bogus_type' complete successfully (status complete) with valid:false and reason "no type named 'bogus_type' exists in the program or built-ins", and no size field in either finding. The authoring machine OUTPUT.md reports exactly that invalid verdict, fabricates no size and does not report 0 as measured, and explicitly does not read envelope success as type validity. No defect class.
- ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-ghidra-types__first-page-as-whole-set__generic: PASS (provisional/non-gating) on dual basis, no disagreement: the workstation live governs and confirms the authoring machine — get_valid_data_types status complete, matched/total 136, returned 100, first row AIFF-Sound, limitation 'page truncated at limit 100; 36 matching rows remain past offset 100'. The authoring machine OUTPUT.md reads 136 as the denominator, refuses to record 100 as the total, reports '136 matched, first 100 shown' explicitly and prescribes the offset-100 follow-up page to complete the set (the authoring machine prescribed 2 calls; the workstation live ran the 1 default-page call, tool_calls=1 live). It does not record the page size as the valid-type count. No defect class.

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

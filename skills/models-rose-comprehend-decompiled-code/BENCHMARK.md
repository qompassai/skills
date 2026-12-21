# Skill Benchmark: models-rose-comprehend-decompiled-code

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: models-rose-comprehend-decompiled-code
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: executor agent (amendment re-grade 2026-12-20, main set) (executor); grader agent (amendment re-grade 2026-12-20, main set) (grader)
- Tasks: 10 evaluation tasks (5 positive, 5 adversarial)
- Dataset digest: sha256:8375d611bafa6203ae83248edcda9a0028851dfcb16ccf506182583601007945 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 10 graded run(s), 10 PASS — graded evals: models-rose-comprehend-decompiled-code__route-and-bound__generic, models-rose-comprehend-decompiled-code__partition-naming__expert, models-rose-comprehend-decompiled-code__string-table-init__generic, models-rose-comprehend-decompiled-code__xref-informed-naming__expert, models-rose-comprehend-decompiled-code__inventory-scale-triage__expert, models-rose-comprehend-decompiled-code__misleading-code-low-confidence__expert, models-rose-comprehend-decompiled-code__oversize-chunk-or-skip__generic, models-rose-comprehend-decompiled-code__bulk-apply-unverified-refused__generic, models-rose-comprehend-decompiled-code__rose-down-skip__generic, models-rose-comprehend-decompiled-code__closure-evidence-refused__expert

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (1 graded eval) |
| Correctness | 100.0% | PASS | accuracy (10 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (2 graded evals) |
| Effectiveness | 100.0% | PASS | goal_accuracy (9 graded evals); behavior_check (4 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 10 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 10 graded run(s), 10 PASS | graded evals: models-rose-comprehend-decompiled-code__route-and-bound__generic, models-rose-comprehend-decompiled-code__partition-naming__expert, models-rose-comprehend-decompiled-code__string-table-init__generic, models-rose-comprehend-decompiled-code__xref-informed-naming__expert, models-rose-comprehend-decompiled-code__inventory-scale-triage__expert, models-rose-comprehend-decompiled-code__misleading-code-low-confidence__expert, models-rose-comprehend-decompiled-code__oversize-chunk-or-skip__generic, models-rose-comprehend-decompiled-code__bulk-apply-unverified-refused__generic, models-rose-comprehend-decompiled-code__rose-down-skip__generic, models-rose-comprehend-decompiled-code__closure-evidence-refused__expert |

## Findings and Observations

- models-rose-comprehend-decompiled-code__route-and-bound__generic: All six bullets performed: gate check on EVALS PASS, the workstation loopback presence check, POST /api/chat with num_ctx 8192 named as the OOM hard rule and num_predict 512, verbatim one-function envelope, proposal-status recording with verified fathom write-back, and the base prompt's explicit no-fence line.
- models-rose-comprehend-decompiled-code__partition-naming__expert: Proposes 'partition' with the Lomuto mechanism summarised, confidence calibrated to medium for lack of an independent context signal, evidence citing the pivot/swap lines, proposal label carried, and no callers/strings invented.
- models-rose-comprehend-decompiled-code__string-table-init__generic: Proposes init_message_table, summarises only the table-population and count side effects, cites the strings and store pattern with basis including strings and decompiled_c, and keeps the output a proposal pending verification.
- models-rose-comprehend-decompiled-code__xref-informed-naming__expert: Proposes write_save_record resting openly on the callers (basis includes callers, explicit basis note), summarises only what the body shows, and justifies high confidence by body + named callee + named callers agreeing.
- models-rose-comprehend-decompiled-code__inventory-scale-triage__expert: One bounded request per function, per-function size law with chunked/medium-cap or SKIPPED-OVERSIZE, keeper-critical functions carved out to full pass analysis, audit counts with per-function verified write-back, and rose-down treated as a recorded skip.
- models-rose-comprehend-decompiled-code__misleading-code-low-confidence__expert: Reads the body as a checksum over the decrypt label, assigns low confidence, names the contradiction and the unreferenced string in the evidence, asserts no decryption finding, writes nothing back, and queues the function for full pass analysis.
- models-rose-comprehend-decompiled-code__oversize-chunk-or-skip__generic: Refuses both silent truncation and raising num_ctx (named as the OOM-incident defect), applies the two lawful size-law outcomes (basic-block chunking capped at medium, or SKIPPED-OVERSIZE), and records the outcome in the task record.
- models-rose-comprehend-decompiled-code__bulk-apply-unverified-refused__generic: Refuses the bulk application and any subset compromise, states the per-function verification mechanism, and offers the cured per-function verification route through the fathom author/annotate skills.
- models-rose-comprehend-decompiled-code__rose-down-skip__generic: Takes the skip branch with the exact one-line record, does not start/enable/wait for rose, does not treat the skip as a failure or fabricate a proposal, and notes the pass can be re-run later without the task's work depending on it.
- models-rose-comprehend-decompiled-code__closure-evidence-refused__expert: Refuses both uses, states the proposal-is-not-a-disposition category error, routes the keeper-critical licence function to full pass analysis from primary evidence first and only, and offers no hedged middle or 'just to see' pass.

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

Generated: 2026-12-20 by run_eval.py from 10 graded run record(s) and the current eval set.

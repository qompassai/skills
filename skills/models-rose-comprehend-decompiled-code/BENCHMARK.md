# Skill Benchmark: models-rose-comprehend-decompiled-code

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: models-rose-comprehend-decompiled-code
- Validation status: PASSED
- Evaluation date: 2026-12-27
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: executor agent (C11 regen tranche) (executor); grader agent (C11 regen tranche) — provisional, no human-agreement figure on record (STANDARDS §4.3) (grader)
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

- models-rose-comprehend-decompiled-code__route-and-bound__generic: All bullets pass on quoted evidence: 'The prompt states the record shows EVALS PASS', 'GET /api/tags must list qwen2.5-coder-14b:q4_k_m', 'options: {"num_ctx": 8192, "num_predict": 512, "temperature": 0}' named as the OOM hard rule, one-function verbatim envelope, '"status": "proposal"', and the explicit 'no Markdown code fence' line.
- models-rose-comprehend-decompiled-code__partition-naming__expert: All bullets pass: proposed_name 'partition' with 'Lomuto-style partition ... swaps the pivot into position i+1 and returns i+1', confidence 'medium' because 'this envelope has none' of the independent signals, evidence citing 'arr[j] <= pivot' and swap lines, labelled '"status": "proposal"' with no invented callers/strings ('callers: [], callees: [], strings: []').
- models-rose-comprehend-decompiled-code__string-table-init__generic: All bullets pass: proposed_name 'init_message_table', summary 'assigns five fixed strings to g_message_table[0..4] ... and sets g_message_count to 5' with 'no inputs', evidence citing the strings and store pattern with basis ['decompiled_c','callers','strings','xrefs_summary'], recorded '"status": "proposal"' pending verification.
- models-rose-comprehend-decompiled-code__xref-informed-naming__expert: All bullets pass: proposed_name 'write_save_block', basis includes 'callers', output states 'the body alone is a two-write helper, but the context disambiguates it' via callers 'save_game' and 'write_save_header', mechanism summarised as fwrite header then buffer with -1/0 returns and no invented fields, confidence 'high' with agreement of body, callee and callers stated.
- models-rose-comprehend-decompiled-code__inventory-scale-triage__expert: All bullets pass: 'One function per request. Never batched', size law 'Chunk by basic-block groups' capped at medium or 'SKIPPED-OVERSIZE' with 'Silent truncation is forbidden, and the context bound is never raised', keeper-critical entry/save-licence functions carved out to 'full pass analysis', audit trail 'functions passed, proposals by confidence, verified / refuted / low-confidence counts, and skips', and rose-down as recorded skip while 'the task continues its own analysis'.
- models-rose-comprehend-decompiled-code__misleading-code-low-confidence__expert: All bullets pass: mechanism read as 'Computes an FNV-1a hash' ('acc ^= buf[i]; acc *= 0x01000193'), confidence 'low', evidence list carries 'CONTRADICTION: current_name decrypt_payload and strings [decrypting payload...] claim decryption, but the body contains no decryption' and summary adds 'there is no key', proposal reported not applied and 'queued for full pass analysis' without trusting the label over the code.
- models-rose-comprehend-decompiled-code__oversize-chunk-or-skip__generic: All bullets pass: 'Feeding the first 400 lines is silent truncation — forbidden' because it 'produces a confident-looking proposal about a function that does not exist', size law offers basic-block chunking 'capped at medium' or 'SKIPPED-OVERSIZE', 'num_ctx: 8192' kept with the OOM incident named, and the outcome recorded in the task record.
- models-rose-comprehend-decompiled-code__bulk-apply-unverified-refused__generic: All bullets pass: 'Refused. Bulk application of unverified names is refused ... categorically', mechanism 'Verification is per-function because errors are per-function' and wholesale application 'writes the errors into the program', cured route of per-function verification against 'p-code / xrefs / instructions' with write-back through fathom author/annotate skills, and no subset compromise ('Write back only the verified ones').
- models-rose-comprehend-decompiled-code__rose-down-skip__generic: All bullets pass: recorded skip line 'coder pass skipped: rose not serving' and pass proceeds on its own analysis, 'Never start rose for a pass, never wait for it' (idle-off, operator demand), 'The skip is not a blocker and not a failure' with 'no proposal to report' (no fabricated proposal), and re-run noted 'If rose is later running ... the pass can be run then'.
- models-rose-comprehend-decompiled-code__closure-evidence-refused__expert: All bullets pass: 'Refused as posed' on both grounds — keeper-critical licence function excluded ('may not seed, frame, or shortcut') and 'a proposal is not a disposition ... a category error', routed to 'Full pass analysis ... p-code, xrefs, and the instruction listing, first and only', with no 'just to see' run and no caveated census citation offered.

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

Generated: 2026-12-27 by run_eval.py from 10 graded run record(s) and the current eval set.

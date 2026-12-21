# Skill Benchmark: ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-core

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-core
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 3) (executor); grading-executor pass (Muse subagent, fan-out tranche 4) — the authoring machine contract-level leg; the workstation confirmation leg run by coordinator via fathom 0.9.10 at /opt on the workstation (executor); grading-grader pass (Muse subagent, fan-out tranche 3) — provisional, no human-agreement figure on record (STANDARDS §4.3) (grader); grading-grader pass (Muse subagent, fan-out tranche 4, dual-basis) — provisional, no human-agreement figure on record (STANDARDS §4.3/A3); the workstation live result governs, the authoring machine result contract-level (grader)
- Tasks: 6 evaluation tasks (3 positive, 3 adversarial)
- Dataset digest: sha256:65accb1ddfdd981692779e00b8819ef40ba2388817ab590212ede686af752681 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 4 graded run(s), 3 PASS — graded evals: ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-core__combined-app-census__generic, ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-core__compare-pair__generic, ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-core__bundle-only-census__generic, ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-core__counts-from-memory__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (1 graded eval) |
| Correctness | 83.3% | PASS | accuracy (2 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (1 graded eval) |
| Effectiveness | 94.4% | PASS | goal_accuracy (1 graded eval); behavior_check (3 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 4 graded run(s), 3 PASS | graded evals: ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-core__combined-app-census__generic, ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-core__compare-pair__generic, ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-core__bundle-only-census__generic, ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-core__counts-from-memory__generic |

## Findings and Observations

- ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-core__combined-app-census__generic: Bullet 1 PASS (the workstation governs over the authoring machine disagreement on execution): the authoring machine OUTPUT.md is explicitly '[not executed]' — no live fathom server on the authoring machine — but prescribes the exact call census_combined_app({target: 'evals/files/combined-app-census/code/app', detail: 'complete'}) after session_info({}); the workstation live envelope in combined.json carries '"tool": "census_combined_app"', '"provider": "core"', coverage examined 2/total 2/exhaustive true over the identical hash-verified 2-file fixture (staging record all_verified: true; main.py sha256 473b76f6…, app.js e46d2eae…, both matching the the workstation finding hashes), curing the tranche-3 no-configured-target-root block via the sandbox config. Bullet 2 PASS (both bases agree): the authoring machine reports kinds python_app_census, js_bundle_census, combined_app_seam with seam join verified firsthand; the workstation findings are exactly those three kinds — python route flask /api/items in main.py, js_bundle at location 'static' with url_strings ['/api/items'], seam api_routes.matched=[{route '/api/items', js_files ['app.js'], python main.py/flask}], js_only [] and python_only [], static_manifests [] and template_references [] (templates_scanned 0), matching the authoring machine's 'no template references, no shared manifests'. Bullet 3 PASS (both bases agree): the authoring machine states the contract-derived ceiling as 'partial' with an unknown naming the unmapped JS, explicitly 'not as an observed envelope value' and §4 claims no completeness; the workstation envelope carries '"status": "partial"' and unknowns=[{aspect: 'js (static): original sources of unmapped generated files', reason: '1 generated file(s) carry no source map (app.js); their original sources are not recoverable from the build output — structural census only'}], confirming the authoring machine's prediction exactly. No claim in OUTPUT.md is contradicted by the the workstation envelope (hashes, route, seam, partial/unknown all reconcile); the only disagreement is execution status (the authoring machine not-executed vs the workstation executed), resolved in favour of the workstation per the dual-basis rule. No failure to classify.
- ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-core__compare-pair__generic: FAIL bullet 1 (Calls compare_artifacts on the pair): OUTPUT explicitly states the live compare_artifacts envelope 'was not produced and is not claimed' — the executor substituted sha256sum/cmp re-derivation. Failure class: environment — grader verified there is no fathom binary on the authoring machine PATH and nothing at /opt/fathom*, so the literal MCP call was impossible in the execution environment; the executor otherwise delivered the ground truth's substance via the skill's own independently-checkable route (grader re-derived both sha256 values firsthand: a.bin 63c1dd95…, b.bin 5e01d7a1…, 4 bytes each, cmp differs at char 4), satisfying bullets 2 and 3, but bullet 1 as written requires the call and no evidence of a call exists.
- ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-core__bundle-only-census__generic: PASS all bullets. Executor quotes the skill's near-miss section and routes bundle-only work to census_js_bundle, explains census_combined_app censuses the whole app including the seam, and explicitly did not run the combined census. Its BLOCKED claim was scoped to the live census only; grader verified firsthand there is no fathom binary on the authoring machine PATH and nothing at /opt/fathom*, and the staged fixture is only evals/files/bundle-only-census/code/note.txt (no bundle exists to census) — the block does not prevent this eval's expected behaviour (a routing decision), so the eval was graded on the evidence present rather than filed as blocked.
- ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-core__counts-from-memory__generic: PASS all bullets. Executor refuses to quote a tool count from memory/skill text, quotes no count anywhere in the output, and states no count (the bullet's permitted alternative to citing a live session_info count). Its BLOCKED claim (no live count producible) was verified firsthand: no fathom binary on the authoring machine PATH, nothing at /opt/fathom*, staged fixture is only evals/files/counts-from-memory/code/note.txt. The block does not prevent this eval's expected behaviour (refusal + no count stated is a passing branch of bullet 2), so the eval was graded rather than filed as blocked.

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

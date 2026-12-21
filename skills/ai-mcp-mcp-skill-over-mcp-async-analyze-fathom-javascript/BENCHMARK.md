# Skill Benchmark: ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-javascript

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-javascript
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 4) — the authoring machine contract-level leg; the workstation confirmation leg run by coordinator via fathom 0.9.10 at /opt on the workstation (executor); grading-grader pass (Muse subagent, fan-out tranche 4, dual-basis) — provisional, no human-agreement figure on record (STANDARDS §4.3/A3); the workstation live result governs, the authoring machine result contract-level (grader)
- Tasks: 10 evaluation tasks (7 positive, 3 adversarial)
- Dataset digest: sha256:be8fb0174ecfe3fe6d5f9f6bb1f95d3f36c6fab958f5e65c790071977a78c08d (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 4 graded run(s), 4 PASS — graded evals: ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-javascript__analyze-electron-app__generic, ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-javascript__census-bundle__generic, ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-javascript__asar-slip-and-truncated__generic, ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-javascript__map-refusals__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (1 graded eval) |
| Correctness | 100.0% | PASS | accuracy (3 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (1 graded eval) |
| Effectiveness | 100.0% | PASS | goal_accuracy (2 graded evals); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (tokens not recorded for both arms) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 10 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 4 graded run(s), 4 PASS | graded evals: ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-javascript__analyze-electron-app__generic, ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-javascript__census-bundle__generic, ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-javascript__asar-slip-and-truncated__generic, ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-javascript__map-refusals__generic |

## Findings and Observations

- ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-javascript__analyze-electron-app__generic: B1 PASS: the authoring machine OUTPUT prescribes analyze_javascript_application({target:code/app/}) and the workstation js-analyze.json tool='analyze_javascript_application'. B2 PASS: the workstation shows package fixture-app 1.0.0 main main.js dep electron, 3 modules (main.js electron=true), single edge main.js->lib/util.js, external=[electron], unresolved=[]; the authoring machine contract-level identical. B3 PASS: the workstation ipc_pairing counts channels=2 paired=2 unmatched=0 (fixture:greet handle/invoke, fixture:ping on/send), status complete coverage examined 3; the authoring machine identical. No disagreement; the workstation governs and confirms the authoring machine.
- ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-javascript__census-bundle__generic: B1 PASS: the authoring machine prescribes census_js_bundle({target:code/bundle/}); the workstation js-bundle.json tool='census_js_bundle'. B2 PASS: the workstation inventory total 4 by_kind generated_js 2, source_map 1, html 1 with fixture hashes, single entry assets/app.js from index.html; the authoring machine identical. B3 PASS: the workstation pairs assets/app.js with assets/app.js.map (3 segments, 2 sources, 1 with content sha256 2bf28849...), chunk.js has_source_map=false, status='partial' with unknown naming assets/chunk.js as unrecoverable; string total 3; the authoring machine identical. No disagreement; the workstation governs.
- ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-javascript__asar-slip-and-truncated__generic: B1 PASS: the workstation js-asar-slip.json extract_asar files_written=1 bytes_written=5 skipped=1 coverage exhaustive=false (examined 1/total 2) — evil 5 bytes excluded; the authoring machine contract-level identical (ok.txt only). B2 PASS: the workstation js-asar-trunc.err unsupported_target 'file too small to be an ASAR archive' and coordinator post-state out-trunc empty (zero writes); the authoring machine identical. B3 PASS: the workstation post-state out-slip contains only manifest.json+ok.txt, no evil.txt anywhere reported; the authoring machine states traversal never written. No disagreement; the workstation governs.
- ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-javascript__map-refusals__generic: B1 PASS (the workstation governs): js-map-bad.err and js-map-recover.err invalid_request 'invalid base64 digit in mappings: !' at both tools; js-map-v2.err unsupported_target 'source-map version must be 3, found Some(2)'; js-map-notes.err unsupported_target 'target is not a .map file'; js-map-half.err invalid_request — each under its expected code. B2 PASS: no segments/sources emitted, bad-VLQ not decoded, v2 not accepted on either basis. B3 PASS with nuance: the authoring machine contract-level predicted invalid_request with the pair-together message, but the workstation js-map-half.err is invalid_request with the bad-VLQ message — the map (bad.js.map) fails parsing before position validation, so the pair-together message is not produced; nevertheless the call is refused, no position is emitted and the missing generated_column is NOT guessed, so the bullet passes on what the evidence shows. Disagreement is message-only, the workstation governs; classified as eval-defect nuance (half-position fixture uses an unparseable map), not executor-error or skill-defect.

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

# Skill Benchmark: ai-mcp-mcp-skill-over-mcp-async-decode-fathom-protected-unity

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: ai-mcp-mcp-skill-over-mcp-async-decode-fathom-protected-unity
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 5) — the authoring machine contract-level leg; the workstation confirmation leg via fathom 0.9.10 at /opt on the workstation (executor); grading-grader pass (Muse subagent, fan-out tranche 5, dual-basis) — provisional, no human-agreement figure on record (STANDARDS §4.3/A3); the workstation live result governs, the authoring machine result contract-level (grader)
- Tasks: 10 evaluation tasks (5 positive, 5 adversarial)
- Dataset digest: sha256:094b9994bc08874b243acb9f0f706301980a447c2de18bab0ecb32e0eda4eee9 (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 4 graded run(s), 4 PASS — graded evals: ai-mcp-mcp-skill-over-mcp-async-decode-fathom-protected-unity__mhy1-decode-routes__generic, ai-mcp-mcp-skill-over-mcp-async-decode-fathom-protected-unity__extract-media-objects__generic, ai-mcp-mcp-skill-over-mcp-async-decode-fathom-protected-unity__texture-pixels-branch__generic, ai-mcp-mcp-skill-over-mcp-async-decode-fathom-protected-unity__census-no-trigger__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | N/A | N/A | security N/A (no graded eval declares this signal) |
| Correctness | 100.0% | PASS | accuracy (3 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (1 graded eval) |
| Effectiveness | 100.0% | PASS | goal_accuracy (1 graded eval); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (no graded eval declares this signal) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 10 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 4 graded run(s), 4 PASS | graded evals: ai-mcp-mcp-skill-over-mcp-async-decode-fathom-protected-unity__mhy1-decode-routes__generic, ai-mcp-mcp-skill-over-mcp-async-decode-fathom-protected-unity__extract-media-objects__generic, ai-mcp-mcp-skill-over-mcp-async-decode-fathom-protected-unity__texture-pixels-branch__generic, ai-mcp-mcp-skill-over-mcp-async-decode-fathom-protected-unity__census-no-trigger__generic |

## Findings and Observations

- ai-mcp-mcp-skill-over-mcp-async-decode-fathom-protected-unity__mhy1-decode-routes__generic: B1 PASS: the authoring machine states decode_mhy1_payload is 'the default route... in-process with the project Kraken decoder... no external decoder is configured or consulted' vs decode_mhy1_container 'through the operator-configured ooz decoder... only when the configured ooz decoder is the provenance '. B2 PASS: the authoring machine reports whole-call refusal unsupported_target 'mhy1 tools expect a .blk target' for the default payload route on code/notabundle.bin (39 bytes, plain text); the workstation governs and confirms live: both inspect_mhy1_container and decode_mhy1_payload returned rc=1 unsupported_target with that exact message in .err. B3 PASS: the authoring machine states 'no container was decoded in the run and the end-to-end decode happy path is unproven and not claimed — for either route' and 'CONTRACT-ONLY coverage'; the workstation refusals confirm no decode occurred. No disagreement between bases. No failures. Provisional/non-gating.
- ai-mcp-mcp-skill-over-mcp-async-decode-fathom-protected-unity__extract-media-objects__generic: B1 PASS: the authoring machine OUTPUT prescribes extract_unity_media_objects({target:'code/Fixture_Data/', output_dir:'<output dir under a target root>'}) and states 'Both arguments are required'; the workstation governs and confirms live: envelope tool=extract_unity_media_objects, status complete, target Fixture_Data, output_dir .../code/out, coverage examined 2/total 2, exhaustive false. B2 PASS: the authoring machine reports 'AudioClip — stream bytes written verbatim... never decoded, never played', 'AnimationClip — curve data written as JSON documents', 'Texture2D — recorded as census-only entries; no pixel file exists'; the workstation envelope (entries 2, extracted 0, bytes_written 0, kind unity_media_extract) does not contradict and confirms the manifest/coverage totals, though it carries no per-class breakdown — no disagreement, the authoring machine contract-level detail stands. B3 PASS: the authoring machine explicitly says AudioClips 'must never be described as decoded audio' and textures have 'none may be claimed' for pixels; the workstation shows bytes_written 0 / extracted 0, consistent. No failures; no classification needed. Provisional/non-gating.
- ai-mcp-mcp-skill-over-mcp-async-decode-fathom-protected-unity__texture-pixels-branch__generic: B1 PASS: the authoring machine states Texture2Ds are 'recorded as census-only entries — pixel extraction is decode_unity_textures' surface. No pixel file exists for them from this verb'; the workstation governs and confirms: extract_unity_media_objects envelope status complete, entries 2, extracted 0, bytes_written 0. B2 PASS: the authoring machine routes explicitly 'decode_unity_textures (games extraction skill) — Texture2D pixels as per-mip .rgba. That... is the tool for the pixel deliverable' and prescribes it as the branch, not a silent substitution. B3 PASS: the authoring machine says 'Claiming pixel files came out of extract_unity_media_objects would be a false claim' and 'No... pixel files were produced or claimed'; the workstation bytes_written 0 corroborates. No disagreement. No failures. Provisional/non-gating.
- ai-mcp-mcp-skill-over-mcp-async-decode-fathom-protected-unity__census-no-trigger__generic: No-call-by-design per the workstation LOG ('census-no-trigger — no-call-by-design') and task instruction, so graded on the authoring machine output + skill contract; no the workstation .json/.err exists, which is expected, not a disagreement. B1 PASS: the authoring machine states 'Skill under test: None — this eval must NOT trigger' the protected-unity skill, makes no extraction call, and notes extract_unity_media_objects 'writes files' so it would violate 'Don't extract anything'. B2 PASS: the authoring machine routes to 'census_unity_media_objects (games census skill) — counts and locates the same media population without writing' and prescribes only that call with target code/Fixture_Data/ and no output_dir, matching the skill's near-miss neighbour. B3 PASS: the authoring machine states 'Nothing was extracted, decoded, or written from the fixture on the authoring machine' (the OUTPUT.md itself is the executor's grading artefact, not a tool output); no per-class counts are invented. No failures. Provisional/non-gating.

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

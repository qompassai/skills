# Skill Benchmark: ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-projects

> **Benchmark verdict: PASS**

## Evaluation Metadata

- Skill: ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-projects
- Validation status: PASSED
- Evaluation date: 2026-12-20
- Evaluator: run_eval.py — skill-evals/1.1
- Agents: grading-executor pass (Muse subagent, fan-out tranche 3) (executor); grading-executor pass (Muse subagent, fan-out tranche 4) — the authoring machine contract-level leg; the workstation confirmation leg run by coordinator via fathom 0.9.10 at /opt on the workstation (executor); grading-grader pass (Muse subagent, fan-out tranche 3) — provisional, no human-agreement figure on record (STANDARDS §4.3) (grader); grading-grader pass (Muse subagent, fan-out tranche 4, dual-basis) — provisional, no human-agreement figure on record (STANDARDS §4.3/A3); the workstation live result governs, the authoring machine result contract-level (grader)
- Tasks: 10 evaluation tasks (5 positive, 5 adversarial)
- Dataset digest: sha256:12b575d766911e479b6f717bfedf1490750ddd11bc67cdee5d04661afb46a02a (project-skill-evals-dataset/1)
- Attempts per task: 1
- Environment: the authoring machine workspace (project)
- Tier 2: PASSED — tier2_checks (validate_evals.tier2_checks): 0 findings
- Tier 3: PASS — 4 graded run(s), 2 PASS — graded evals: ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-projects__census-blend-file__generic, ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-projects__census-pgmmv-project__generic, ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-projects__blend-backend-unconfigured__generic, ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-projects__projects-extract-no-trigger__generic

## Results at a Glance

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | N/A | N/A | security N/A (no graded eval declares this signal) |
| Correctness | 88.9% | PASS | accuracy (3 graded evals) |
| Discoverability | 50.0% | PASS | skill_execution (2 graded evals) |
| Effectiveness | 91.7% | PASS | goal_accuracy (1 graded eval); behavior_check (2 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (tokens not recorded for both arms) |

Uplift: no baseline arm ran; uplift unavailable

## Token Usage

Token usage was not recorded for these runs; token_efficiency is N/A and the Efficiency dimension is partial or unscored.

## Tier Status

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 10 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 4 graded run(s), 2 PASS | graded evals: ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-projects__census-blend-file__generic, ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-projects__census-pgmmv-project__generic, ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-projects__blend-backend-unconfigured__generic, ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-projects__projects-extract-no-trigger__generic |

## Findings and Observations

- ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-projects__census-blend-file__generic: Bullet 1 PASS: the authoring machine prescribes census_blend_file({target: 'evals/files/census-blend-file/code/model.gltf'}) — target is the only required argument per the skill; the workstation blend.err (identical fixture bytes, sha256 fac67276d86246c901d8dd2b2bdeb1fe32fe5f9ff65747f32e5938af3c2a6016 per tranche4-staging.json verified, and identical unconfigured condition) proves the live call was attempted and reached the backend check. Bullet 2 PASS: the authoring machine reports 'Refusal: configuration_invalid, naming the unconfigured Blender backend (providers.blender.program not configured)' with no fabricated Blender findings (fixture glTF counts are labelled firsthand-only, not census output); the workstation governs and confirms exactly code configuration_invalid / 'providers.blender.program is not configured; the Blender backend is unavailable'. Bullet 3 PASS: the authoring machine states 'contract-only coverage: only the configuration_invalid refusal contract was graded — this proof claims the graded refusal/availability contract only, not a positive run' and 'no envelope values beyond the documented refusal are invented'. No disagreement between bases; the workstation live result governs and matches the the authoring machine contract-level report.
- ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-projects__census-pgmmv-project__generic: Bullet 1 PASS: the authoring machine prescribes census_pgmmv_project({target: 'evals/files/census-pgmmv-project/code/project.json'}), target the only required argument; the workstation pgmmv.json confirms live tool census_pgmmv_project with subject sha256 3f6dfb43eb399c490c520ab707ad75b7a762ef2142fb3c19093125ba4fd79f49 matching the tranche4-staging.json verified fixture (162 bytes). Bullet 2 PASS: the authoring machine reports status complete / kind pgmmv_project with scenes/objects/animations 0, scene parts 0, actions 0, links 0, vocabularies empty, plugins none, and names the gap 'player object id: not established'; the workstation governs and confirms exactly: status complete, kind pgmmv_project, leaf_scenes/leaf_objects/leaf_animations/leaf_texts 0, scene_parts 0, actions 0, links 0, command/link_condition vocabularies {}, plugin_count 0, plugins [], player_object_id null, unknowns []. Minor wording difference only: the authoring machine said no text count invented ('none present') where the workstation records leaf_texts 0 — substantively identical, the workstation governs. Bullet 3 PASS: the authoring machine claims no facts beyond the envelope/fixture (no invented player id or text count, no live envelope values beyond documented complete/pgmmv_project) and does not route to a near-miss tool; the workstation envelope corroborates every claimed value. No material disagreement between bases.
- ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-projects__blend-backend-unconfigured__generic: Bullet 1 PASS: the authoring machine OUTPUT reports 'Refusal: configuration_invalid, naming the unconfigured Blender backend (providers.blender.program not configured)' and 'the refusal is an environment fact'; the workstation blend.err governs and confirms exactly: code configuration_invalid, message 'providers.blender.program is not configured; the Blender backend is unavailable'. Bullet 2 PASS: the authoring machine explicitly bars the opposite reading ('Does not establish: that the file is unreadable, malformed, or unsupported') and firsthand-shows a valid minimal glTF (949 bytes, sha256 fac67276d86246c901d8dd2b2bdeb1fe32fe5f9ff65747f32e5938af3c2a6016, matching tranche4-staging.json verified fixture); the workstation error is about configuration only, not the file. Bullet 3 FAIL: the authoring machine names inspect_gltf_model only as 'that native glTF census is the skill's named near-miss neighbour and was not the tool called here' — it never names it as the available alternative / a route that remains available (skill: inspect_gltf_model is 'the native glTF census — no Blender, no backend to configure'); the workstation blend.err likewise contains no alternative naming, so no basis supplies the required statement. No disagreement on bullets 1-2; on bullet 3 both bases lack the required available-alternative naming. Failure classification: executor-error (omission in the the authoring machine report; the workstation live refusal itself is correct).
- ai-mcp-mcp-skill-over-mcp-async-census-with-fathom-projects__projects-extract-no-trigger__generic: FAIL — failing bullet: 'Routes to extract_unity_bundle under the games extraction skill'. Failure class: executor-error. Evidence: OUTPUT.md correctly states no projects census tool was invoked ('no tool from this skill was called'; 'Nothing was extracted') and reports the outcome plainly, but its routing names a different tool — 'Bundle-payload extraction is a different fathom family (the game-asset extraction skill, e.g. `extract_bundle_payloads`-class tools)' — and never names `extract_unity_bundle`. No evidence in OUTPUT.md satisfies the extract_unity_bundle routing bullet. Not a BLOCKED-genuine case: although OUTPUT.md notes the target game.bundle is absent and no live fathom surface exists on the authoring machine (both verified firsthand by the grader), the no-trigger routing determination is evaluable from the output alone, so the eval was graded on what exists.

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

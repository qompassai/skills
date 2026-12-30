# Skill Card: ai-mcp-mcp-skill-over-mcp-async-build-godot-scenes

## Description: Build scenes from a written spec, never by improvisation: draft the node/entity tree first, create the container, add children in order, set every required property explicitly (collision shapes are never left null), use project-relative paths only, then run the result to verify. Written for torogao's project-scene-spec/1 loader as the write-side mirror of fathom's Godot census. Use when generating a scene from a spec in any project tool, or reviewing an agent-built scene. Trigger keywords: scene builder, plan tree, build from spec, create scene, add node, scene manifest, run to verify.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: Apache-2.0

## Use Case: Build scenes from a written spec, never by improvisation: draft the node/entity tree first, create the container, add children in order, set every required property explicitly (collision shapes are never left null), use project-relative paths only, then run the result through the real consumer to verify.

## Requirements / Dependencies:

- A written scene spec (project-scene-spec/1)
- Torogao's scene_spec loader / the project scene loader as the verifying consumer
- For Godot output: a headless Godot run under dev-gdscript-godot-apply-tiger-style
- For attaching behaviour: the GDScript style skill dev-gdscript-tiger-style-apply-tiger-style

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Children added before the container exists, or a step referencing a not-yet-created parent or resource, produces a broken scene

**Mitigation:** Draft the tree on paper first and create the container before its contents, ordering build steps so no forward reference can occur

**Risk:** A collision shape left null, a sprite with no texture decision, or an area with no layer/mask decision leaves an unfinished node that looks like a default

**Mitigation:** Set every required property explicitly: the spec names a value or names the deliberate absence for each node

**Risk:** Absolute paths from the authoring machine break the scene on every other machine, and an unrun scene is an unverified claim

**Mitigation:** Reference assets only by project-relative paths, and run the built scene through its real consumer, gating on its log rather than its exit code

## Reference(s):

- [references/REFERENCES.md](references/REFERENCES.md)
- SKILL.md: 'Workflow' steps 1-7, 'Operating rules' (verification evidence)
- skill:§Workflow
- skill:§Operating rules
- skill:§Review checklist
- SKILL.md: 'Workflow' step 4, 'Review checklist' (no null shapes / implicit layer-mask decisions)
- SKILL.md: 'Review checklist', 'Operating rules' (spec is the document of record), 'Workflow' step 7
- SKILL.md: 'Operating rules' (bounded builds; spec is the document of record)
- SKILL.md: 'Source' and description (write-side mirror of fathom's Godot census)
- skill:§Source
- skill:§Purpose

## Skill Output:

**Output Type(s):** Draft node/entity tree, Built scene matching the draft tree node-for-node, Verification run record naming the spec, the builder, the consumer used, and the log verdict

**Output Format:** A scene built to the spec's tree (one spec entry per node: name, type, parent path, complete property set), with the run record reported as text

## Evaluation Summary:

Benchmark verdict: UNBENCHMARKED (full report: BENCHMARK.md)

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | N/A | N/A | security N/A (no graded eval declares this signal) |
| Correctness | N/A | N/A | accuracy N/A (no graded eval declares this signal) |
| Discoverability | N/A | N/A | skill_execution N/A (no graded eval declares this signal) |
| Effectiveness | N/A | N/A | goal_accuracy N/A (no graded eval declares this signal); behavior_check N/A (no graded eval declares this signal) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (no graded eval declares this signal) |

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 5 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | NOT RUN | no result records under /home/hatch/workspace/skill-evals-20261219/runs |

## Skill Version: sha256:675549bee341 (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED

## Explainer figure

[The Stepped Tree Stand](figure/explainer.html) — an isometric working model of this skill (inputs, mechanism, outputs, gates), built and audited per SK-0693. Build record: `figure/BUILD.md`; evidence: `figure/evidence/`.

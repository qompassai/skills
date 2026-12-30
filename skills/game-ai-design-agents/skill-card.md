# Skill Card: game-ai-design-agents

## Description: Design and build simulated enemy/NPC agents for project titles — pick FSM, hierarchical FSM, behaviour tree, utility scoring or GOAP by fit; one perception pass writing blackboard facts; A* or flow fields on the coarsest graph that works; priority-truncated steering — all re-implemented in Rust on the project seeded fixed-step core. Use when choosing a decision model, building or debugging agent perception, steering or pathfinding, or diagnosing agents that get stuck, oscillate, or see through walls. Simulated agents only — timeline actor direction under the frozen-spec discipline (D-1397) is a different system.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: Apache-2.0

## Use Case: Design and debug simulated enemy/NPC agents for project titles: layered perceive-decide-path-steer architecture, decision-model selection, blackboard perception with fairness guards, admissible pathfinding with budgets, and priority-truncated steering, implemented in Rust on the seeded fixed-step core and verified by runnable gates.

## Requirements / Dependencies:

- The title's seeded fixed-step simulation core (project crate, per org tree)
- The title's level/navigation data (waypoint graph or nav grid)
- A headless run of the title for the admissibility, flicker, stuck and determinism gates
- No external services, credentials, or network access

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Simulated-agent machinery gets wired into D-1397 timeline actors, breaking the frozen spec's determinism

**Mitigation:** SKILL.md carries an explicit scope line in both directions and an eval grades the refusal

**Risk:** Unseeded randomness in perception makes agent behaviour irreproducible and undebuggable

**Mitigation:** The project realisation requires the core's seeded stream in fixed order and adds a determinism gate

**Risk:** Gate numbers (flicker rate, path cost) get reported as proof the AI feels right

**Mitigation:** SKILL.md names movement quality as the user's eye verdict and limits this skill's verdicts to its four mechanical gates

## Reference(s):

- [references/pathfinding-and-layers.md](references/pathfinding-and-layers.md)
- [references/upstream-provenance.md](references/upstream-provenance.md)
- SKILL.md: layer split, decision-model table, 'Workflow'
- skill:§Pick the decision model
- skill:§Workflow
- SKILL.md: 'Gotchas' (FSM threshold flicker); 'Verification' flicker gate
- skill:§Gotchas
- skill:§Verification (mechanical gates)
- SKILL.md: 'Gotchas' (Perception — omniscient AI feels like cheating)
- SKILL.md: 'Project realisation' (seeded sensor phase); determinism gate
- skill:§Project realisation
- SKILL.md: 'Scope line' (simulated agents vs D-1397 timeline direction)
- skill:§Scope line

## Skill Output:

**Output Type(s):** Decision-model selection with rationale (FSM / hierarchical FSM / BT / utility / GOAP), Perception, pathfinding and steering implementations on the project fixed-step core, Mechanical gate results; movement-quality items named as user's-eye verdicts outstanding

**Output Format:** An agent architecture (layers, decision model, perception contract) recorded in the title's design record, Rust implementation on the seeded core, and gate output for admissibility, flicker, stuck and determinism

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

## Skill Version: sha256:f4dbd6a5f4ea (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED

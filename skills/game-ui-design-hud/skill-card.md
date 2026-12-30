# Skill Card: game-ui-design-hud

## Description: Design a game's HUD and menu flow for project titles — anchor-and-container layout, one recorded scaling policy, safe-area insetting, full gamepad focus discipline, screens as a stack, and event-driven HUD state, on the project Slint + deterministic-core idiom. Use when building or fixing a HUD, menu, inventory or overlay screen; when UI breaks at other resolutions, ignores safe areas, strands a gamepad user, or polls game state every frame. Mechanical layout gates live here; whether a HUD reads well in play is the user's eye verdict, not this skill's.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: Apache-2.0

## Use Case: Design and verify game HUDs and menu flows for project titles: anchor/container layout under one recorded scaling policy, safe-area insetting, gamepad focus discipline with modal traps, screens as a deterministic-core stack, event-driven HUD state, and accessibility floors — with verification split between mechanical gates and the user's eye.

## Requirements / Dependencies:

- The title's design record (recorded reference resolution and scaling policy)
- The project deterministic core + Slint surface crates in the title's org tree (torogao or lumen)
- A headless run of the title for the focus and size-sweep gates
- No external services, credentials, or network access

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** An agent's screenshot reading or a green layout sweep gets reported as proof the HUD reads well in play

**Mitigation:** SKILL.md splits verification into mechanical gates and user's-eye verdicts and forbids reporting a green sweep as a quality verdict

**Risk:** Foreign-engine snippets (Godot/Unity) get pasted into an project title as an authoring shortcut

**Mitigation:** The adaptation removes all foreign-engine code and states the core + Slint realisation per org tree; the provenance reference names D-456/D-457 as the bar

**Risk:** An inherited 1920x1080 reference resolution silently governs a phone-first title

**Mitigation:** SKILL.md makes the reference resolution a recorded per-project decision in the design record, with phone-playable targets named

## Reference(s):

- [references/layout-and-flow.md](references/layout-and-flow.md)
- [references/upstream-provenance.md](references/upstream-provenance.md)
- SKILL.md: 'Workflow' steps 1-8
- skill:§Workflow
- file:references/layout-and-flow.md
- SKILL.md: 'Workflow' step 5; references/layout-and-flow.md: 'Safe-area maths'
- SKILL.md: 'Verification — two kinds, never merged'
- skill:§Verification — two kinds, never merged
- SKILL.md: 'Workflow' step 8 (events, never polling)
- SKILL.md: preamble (project realisation, D-456/D-457 via provenance 'Project changes' 1)
- skill:§Game UI / HUD design (project)
- file:references/upstream-provenance.md

## Skill Output:

**Output Type(s):** Anchor/container layout and scaling-policy contract for a title's HUD and menus, Safe-area, focus-trap and screen-stack specifications as deterministic-core state, Mechanical gate results (focus, size sweep, pointer-free walkthrough) with user-verdict items named as outstanding

**Output Format:** HUD/menu design decisions recorded in the project design record, core-state layout/focus/stack contracts, and a verification report that separates mechanical gate results from the user's-eye verdicts still owed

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

## Skill Version: sha256:f8badba6e54f (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED

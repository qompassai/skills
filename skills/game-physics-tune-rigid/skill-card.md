# Skill Card: game-physics-tune-rigid

## Description: Tune rigid-body physics in project titles on the fixed-step simulation — solver step rate, collision margins, friction and restitution, continuous collision for fast movers — verified by two probes re-implemented in Rust against the project sim, namely a tunnelling test and a step-rate probe. Use when bodies tunnel through geometry, jitter, stack badly, or feel wrong in ways that trace to solver parameters. Rigid bodies only — bone, spring and auxiliary-chain dynamics are a disjoint system (project_bone_dynamics and the R-6 spring work) and are never tuned here.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: Apache-2.0

## Use Case: Tune rigid-body physics for project titles on the fixed-step sim — step rate, collision margins, material pairs, CCD, sleep — with every change reproduced first and verified by the Rust tunnel test and step-rate probe, inside a hard boundary against the disjoint spring/bone-dynamics system.

## Requirements / Dependencies:

- The title's fixed-step simulation and physics data (rates, margins, material pairs)
- A headless build of the title for probe runs
- Measured gameplay velocities for the fastest body archetypes
- No external services, credentials, or network access

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Rigid-body tools get applied to spring/bone dynamics, corrupting both systems' evidence

**Mitigation:** The boundary is the skill's opening section and an eval grades routing spring work away

**Risk:** A step-rate change silently invalidates every value tuned under the old rate

**Mitigation:** SKILL.md records tuned values with their step rate and the probe is the only justification for a rate change

**Risk:** A probe failure gets shipped because the defect 'looks fine' in play

**Mitigation:** SKILL.md bars feel verdicts from overriding probe failures and an eval grades the refusal

## Reference(s):

- [references/rigid-probes.md](references/rigid-probes.md)
- [references/upstream-provenance.md](references/upstream-provenance.md)
- SKILL.md: probe 1 (tunnel test); 'Workflow' steps 1-3
- skill:§The two probes (Rust, against the project fixed-step sim)
- skill:§Workflow
- SKILL.md: probe 2 (step-rate probe); references/rigid-probes.md: decision rule
- file:references/rigid-probes.md
- SKILL.md: 'Gotchas' (margin as a jitter cure-all); 'Workflow' steps 1-3
- skill:§Gotchas
- SKILL.md: scope boundary (rigid bodies only; disjoint from project_bone_dynamics)
- skill:§Scope boundary, stated first because it is the commonest error in this area
- SKILL.md: 'Gotchas' (feel as the only gate)

## Skill Output:

**Output Type(s):** Rigid-body tuning changes (rate, margin, friction/restitution, CCD, sleep) with probe evidence, Tunnel-test and step-rate probe reports for project titles, Boundary routings for spring/bone-dynamics requests (to project_bone_dynamics / R-6)

**Output Format:** Tuned physics values recorded in the title's data with the step rate they were tuned under, plus probe reports (pass-through counts per grid cell; divergence per candidate rate)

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

## Skill Version: sha256:4706cbb9c8a2 (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED

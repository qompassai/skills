# Skill Card: game-rpg-design-numbers

## Description: RPG systems design for project titles — stats and derived values, XP and level curves, damage formulas, economy sources and sinks, loot tables — expressed as data shapes bound to project content formats and checked by a balance check implemented in Rust. Use when designing or auditing RPG numbers, when a curve or formula needs a stated shape, or when play balance is argued from impressions. Every default number is labelled an unmeasured starting point until project play data replaces it.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: Apache-2.0

## Use Case: Design and audit RPG numbers for project titles — stats, XP curves, damage formulas, economies, loot — as project content data with every constant labelled or measured, verified by a Rust balance check against the design record's targets.

## Requirements / Dependencies:

- The title's content data in project formats (stats, curves, loot, economy) and its design record with stated targets
- The Rust balance check tooling over that content data
- Play data, when it exists, to replace unmeasured starting points
- No external services, credentials, or network access

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Inherited or first-draft constants get quoted as tuned numbers

**Mitigation:** The labelling rule is stated in SKILL.md and graded by an eval; unlabelled constants are review errors

**Risk:** A balance check pass gets reported as proof the game is fun, or feel gets recorded as balance verification

**Mitigation:** SKILL.md separates the check's verdict (numbers vs targets) from the fun verdict (play, the user)

**Risk:** Curves are validated against optimal play instead of the intended path

**Mitigation:** The balance check's time-to-level is defined over the intended path's grants; an eval grades the optimal-route refusal

## Reference(s):

- [references/rpg-data-shapes.md](references/rpg-data-shapes.md)
- [references/upstream-provenance.md](references/upstream-provenance.md)
- SKILL.md: 'The systems'; 'The labelling rule'
- skill:§The systems
- skill:§The labelling rule
- SKILL.md: 'The balance check (Rust)'
- skill:§The balance check (Rust)
- SKILL.md: 'The labelling rule'; 'Gotchas' (silent defaults)
- skill:§Gotchas
- SKILL.md: 'Gotchas' (curves tuned to the designer); balance check time-to-level definition
- SKILL.md: 'The balance check (Rust)' (check proves numbers match design; fun is the user's verdict)

## Skill Output:

**Output Type(s):** Stat/curve/damage/economy/loot designs as project content data shapes, Balance-check reports with deviations by number, Labelling corrections for silent defaults found in existing data

**Output Format:** RPG systems as content data with labelled constants, a design record entry per formula decision, and balance-check reports (time-to-level, time-to-kill, source/sink sums, loot expected value) against recorded targets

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

## Skill Version: sha256:19d3240bfaec (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED

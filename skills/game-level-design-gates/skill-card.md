# Skill Card: game-level-design-gates

## Description: Level design for project titles as checked structure — blockout before dressing, sightlines and landmarks, critical path versus optional space, encounter placement on player state, difficulty as data — verified by three runnable gates re-implemented in Rust against project level data, namely a held-keys soft-lock search, a measured-jump traversal gate, and pacing read as data. Use when laying out or reviewing a level, diagnosing soft-locks or unreadable spaces, or checking that traversal and pacing claims are proven rather than eyeballed. Distinct from game-design-construct-level, which governs design-side level construction judgement.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: Apache-2.0

## Use Case: Lay out and verify levels for project titles — blockout, sightlines, critical path vs optional space, encounters on player state, difficulty as data — and prove the structural claims with three Rust gates over the shipped level data (held-keys soft-lock search, measured-jump traversal, pacing-as-data).

## Requirements / Dependencies:

- The title's level data in project formats (zones, traversals, interactions, difficulty numbers)
- The title's design record (pacing contract, traversal margin, guaranteed-kit points)
- A headless build of the title for envelope measurement
- No external services, credentials, or network access

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** A designer's walkthrough or screenshot gets recorded as traversal/soft-lock verification

**Mitigation:** SKILL.md states claims are gated, not reviewed by eye, and an eval grades refusing the walkthrough sign-off

**Risk:** Traversal is checked against design-document jump numbers instead of the shipped movement envelope

**Mitigation:** The measured-envelope rule is a hard gate input requirement; paper numbers are reported as context only

**Risk:** Gate output hardens into design rulings that belong to game-design-construct-level

**Mitigation:** SKILL.md writes the boundary in and an eval grades routing design rulings to game-design-construct-level

## Reference(s):

- [references/level-checks.md](references/level-checks.md)
- [references/upstream-provenance.md](references/upstream-provenance.md)
- SKILL.md: 'Discipline' steps 1-5
- skill:§Discipline
- SKILL.md: gate 1 (held-keys soft-lock search); references/level-checks.md: state graph construction
- skill:§The three gates (Rust, against project level data)
- file:references/level-checks.md
- SKILL.md: gate 2 (measured-jump traversal gate)
- SKILL.md: 'Boundary' (vs game-design-construct-level)
- skill:§Boundary
- SKILL.md: gates preamble (claims are gated, not reviewed by eye); 'Gotchas' (designer playtest fallacy)
- skill:§Gotchas

## Skill Output:

**Output Type(s):** Blockout/critical-path/encounter layout work on project level data, Soft-lock search, measured-jump and pacing gate reports, Named unverified state when gates have not run (never an eyeball sign-off)

**Output Format:** Level layout discipline applied to the title's level data, plus gate reports — soft-lock states with reaching paths, traversal margins by id, pacing sequence with deviations — each naming its numbers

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

## Skill Version: sha256:285d1afb1037 (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED

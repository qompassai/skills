# Skill Card: fleet-pstack-setup

## Description: Configure which fleet seats the p-stack route skills use per role and at what effort budget, by writing the estate role-to-model mapping. Use when asked to set up p-stack, configure p-stack models or seats, change the p-stack budget, or re-map a p-stack role. Not for running a workflow itself; that is fleet-pstack-mode. Not for writing any ~/.cursor file; the estate mapping is a references artefact, never a Cursor rule.

This skill is ready for use within the Owner's estate.

## Owner — the Owner

### License/Terms of Use: MIT

## Use Case: [Not yet recorded]

## Requirements / Dependencies:

[Not yet recorded]

**Requires API Key or External Credential:** [Not yet recorded]

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

[Not yet recorded]

## Reference(s):

- [references/provenance-and-basis.md](references/provenance-and-basis.md)
- [references/pstack-models-fleet.md](references/pstack-models-fleet.md)
- SKILL.md: 'Steps'
- skill:§Steps
- file:references/provenance-and-basis.md
- SKILL.md: 'Guardrails'
- skill:§Guardrails

## Skill Output:

**Output Type(s):** [Not yet recorded]

**Output Format:** [Not yet recorded]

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
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 6 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | NOT RUN | no result records under /home/hatch/workspace/skill-evals-20261219/runs |

## Skill Version: sha256:d5772dfa142c (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Estate skill signing (the skill.oms.sig analogue) waits for the estate root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED

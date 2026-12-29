# Skill Card: fleet-pstack-arena

## Description: Spawn N parallel candidate lanes at the same non-trivial task, cross-judge them with an other-vendor seat, pick a base, and graft the strongest parts of the losers into it. Use when asked to arena a task, or when one attempt would lock in the wrong shape. Not for partitioned coverage of independent slices; that is fleet-pstack-swarm. Not for adversarial defect-hunting; that is fleet-pstack-interrogate.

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
- SKILL.md: 'Phase A: Frame'
- skill:§Phase A: Frame
- file:references/provenance-and-basis.md
- SKILL.md: 'Phase E: Graft'
- skill:§Phase E: Graft
- SKILL.md: 'Phase C: Cross-judge'
- skill:§Phase C: Cross-judge
- SKILL.md: 'Trigger-scoped loading'
- skill:§Trigger-scoped loading
- SKILL.md: 'Phase F: Verify'
- skill:§Phase F: Verify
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

## Skill Version: sha256:17d820f8d8f7 (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Estate skill signing (the skill.oms.sig analogue) waits for the estate root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED

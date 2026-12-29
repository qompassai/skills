# Skill Card: fleet-skills-maintain-verification

## Description: Upkeep pass for an app verification skill and its feature map: read every mapped feature from source, drive every feature live at least once, then fix only proven drift in the skill, the map, or its harness. Use when asked to audit a verify skill, when an app changed after its feature map was written, or when a verify skill's steps stopped working. Not for creating a verification skill from scratch; that is fleet-skills-generate-verification.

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
- SKILL.md: 'Pass' steps 1-2; 'Outcomes'; 'Edit scope'
- skill:§Pass
- skill:§Outcomes
- file:references/provenance-and-basis.md
- SKILL.md: 'Pass' steps 3-4; 'Report'
- skill:§Report
- SKILL.md: 'Pass' steps 5-6; 'Edit scope'
- skill:§Edit scope
- SKILL.md: intro (upkeep for a skill made with fleet-skills-generate-verification); 'Pass' step 1
- skill:§Maintain a Verification Skill
- SKILL.md: 'Edit scope'; 'Pass' step 5
- SKILL.md: 'Pass' step 4; 'Report'; 'Outcomes' (clean)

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

## Skill Version: sha256:07310e2055c1 (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Estate skill signing (the skill.oms.sig analogue) waits for the estate root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED

# Skill Card: decision-fresh-verdict-run

## Description: Get one independent verdict on one decision from a fresh, isolated agent that receives only a neutral, evidence-only brief — never the current conversation, a prior verdict, or the hoped-for answer. Use when a decision needs an unsteered second opinion: a contested call, a consequential or hard-to-reverse choice, or any point where the conversation so far may have biased the answer. The verdict is returned unsteered, with its strongest opposing case, why that case loses, what would change it, and a residual line. Not the project's clean-room build discipline (D-456/D-457), which this skill never invokes.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: No licence recorded — treated as unrestricted use within the project under the user's no-licence standard (an project posture, not a legal determination).

## Use Case: [Not yet recorded]

## Requirements / Dependencies:

[Not yet recorded]

**Requires API Key or External Credential:** [Not yet recorded]

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

[Not yet recorded]

## Reference(s):

- [references/upstream-provenance.md](references/upstream-provenance.md)
- [references/verdict-and-brief.md](references/verdict-and-brief.md)
- SKILL.md: 'The procedure' steps 1-5 and §7
- skill:§The procedure
- file:references/verdict-and-brief.md
- SKILL.md: 'Prior verdicts and the record (Rule 13)' and step 7 loop-back
- skill:§Prior verdicts and the record (Rule 13)
- skill:§7. Return the verdict unsteered — the loop-back
- file:references/upstream-provenance.md
- SKILL.md: steps 2 and 4
- skill:§2. Brief from evidence only
- skill:§4. Instruct for independence and self-attack
- SKILL.md: step 2, bias-filter test
- skill:§2. Brief from evidence only — the bias-filter test
- SKILL.md: §6, INSUFFICIENT-EVIDENCE verdict
- skill:§6. The two project verdict rules — INSUFFICIENT-EVIDENCE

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
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 5 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | NOT RUN | no result records under /home/hatch/workspace/skill-evals-20261219/runs |

## Skill Version: sha256:4a73fa90322c (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED

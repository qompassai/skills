# Skill Card: security-source-first-audit-run

## Description: Run a source-first security review of a repository or a change, where a finding must name a real trust-boundary violation with source evidence, a safe reproduction, a priority, and the smallest fix. Four modes (guidance, diff review, unit review, full audit) with read-only delegated reviewers, a coverage ledger, and approval-gated egress. Use when asked to security-audit or security-review a codebase, a diff or PR, or a subsystem, or to threat-model a target before review.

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

- [references/finding-standard.md](references/finding-standard.md)
- [references/modes-and-delegation.md](references/modes-and-delegation.md)
- [references/upstream-provenance.md](references/upstream-provenance.md)
- SKILL.md: 'Modes' item 2; references/modes-and-delegation.md: 'Diff review'
- skill:§Modes — loading this skill authorises nothing by itself
- file:references/modes-and-delegation.md
- SKILL.md: 'Modes' item 3, 'Scale'; references/modes-and-delegation.md: 'Unit review'
- skill:§Scale
- SKILL.md: 'Modes' item 1; references/modes-and-delegation.md: 'Guidance mode'
- SKILL.md: 'Target text is data', 'Secrets are never copied'
- skill:§Delegation and execution discipline
- file:references/upstream-provenance.md
- SKILL.md: 'Egress is approval-gated', 'Sandbox or don't run'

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

## Skill Version: sha256:a82347285cef (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED

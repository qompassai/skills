# Skill Card: repo-gated-intake-plan-run

## Description: Scan a repository README-first and return the smallest trustworthy plan for working with it — structure summary, documented-command inventory classified inference / evaluation / training / other with an anti-bypass training gate, and the project's intake gates applied (licence/terms recorded, hash manifest, model-artefact gate, lane-brief-shaped output). Use at the start of repo intake or reproduction work, when a fast honest map must exist before anything is run. Scan and plan only — it never installs, downloads assets, executes the target's commands, or decides high-risk patching.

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

- [references/project-gates.md](references/project-gates.md)
- [references/scan-rules.md](references/scan-rules.md)
- [references/upstream-provenance.md](references/upstream-provenance.md)
- SKILL.md: 'The procedure' steps 1-3, 6
- skill:§The procedure
- file:references/scan-rules.md
- SKILL.md: 'The procedure' step 4
- skill:§The procedure — 'Apply the anti-bypass training gate'
- file:references/upstream-provenance.md
- SKILL.md: 'The procedure' steps 1, 5, 6; references/scan-rules.md: project widenings
- file:references/project-gates.md
- SKILL.md: 'Boundaries — what this skill never does'
- skill:§Boundaries — what this skill never does
- SKILL.md: 'The procedure' step 5; references/project-gates.md §§1, 3, 5
- skill:§The procedure — 'Apply the project gates'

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

## Skill Version: sha256:f1ff856cd02b (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED

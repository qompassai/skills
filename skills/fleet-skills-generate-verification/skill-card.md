# Skill Card: fleet-skills-generate-verification

## Description: Generate a project-local skill that drives a real app the way a user does (launch, doctor, drive, evidence, cleanup) plus a feature map that names every user entry point and the end state that proves it works. Use when a repo has no scripted way to prove UI, CLI, TUI, MCP server, or service behaviour, or when each session re-discovers how to run and exercise the same app. Not for proving code properties; that is fleet-skills-generate-formal-verification.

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
- SKILL.md: '1. Interview the repo'; '2. Write the skill'
- skill:§1. Interview the repo
- file:references/provenance-and-basis.md
- SKILL.md: '3. Seed the feature map'
- skill:§3. Seed the feature map
- SKILL.md: '4. Prove it before handing it over'; 'Hand off'
- skill:§4. Prove it before handing it over
- skill:§Hand off
- SKILL.md: description ('Not for proving code properties; that is fleet-skills-generate-formal-verification')
- skill:§Create a Verification Skill
- SKILL.md: '1. Interview the repo' (Isolate); '2. Write the skill' (Cleanup)
- skill:§2. Write the skill
- SKILL.md: 'Estate fences'; '1. Interview the repo' (Run)
- skill:§Estate fences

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

## Skill Version: sha256:14c5bfaa89cb (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Estate skill signing (the skill.oms.sig analogue) waits for the estate root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED

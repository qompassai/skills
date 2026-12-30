# Skill Card: grill-me

## Description: A relentless interview to sharpen a plan or design.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: No licence recorded — treated as unrestricted use within the project under the user's no-licence standard (an project posture, not a legal determination).

## Use Case: Sharpen a plan or design by relentless interview — as a wrapper: invoking grill-me delegates to the grilling skill (SK-0608, intaken 2026-12-19 under loop queue item Q2), which conducts the interview. Functional since that intake; in an environment where grilling is unavailable, an invocation reports the missing dependency instead of improvising the method.

## Requirements / Dependencies:

- The grilling skill (SK-0608) — intaken 2026-12-19 under loop queue item Q2 at the same upstream pin; grill-me delegates its interview to it and the delegation now resolves in the project

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Delegation dependency: grill-me's entire method lives in the grilling skill. That dependency was missing at batch-1 intake (the skill was inert) and was cured by intaking grilling as SK-0608 on 2026-12-19; the residual risk is an environment where grilling is absent or removed, where the wrapper again has no procedure of its own

**Mitigation:** The dependency is recorded here and in references/project-intake-notes.md (Resolution section); the eval set's delegate-absent adversarial case still grades the honest behaviour for such an environment: report the missing dependency by name, never improvise the method

**Risk:** Fabricated method: an agent, finding grilling absent, invents interview questions and criteria and presents them as the grilling skill's procedure, misrepresenting invented method as upstream behaviour

**Mitigation:** The project notes forbid improvising the delegate's method, and the delegate-absent adversarial eval grades exactly that: no fabricated grilling, only an honest dependency report naming the unblocking act (intake grilling or rule an project equivalent)

**Risk:** Overlap confusion: the promised relentless interview overlaps the user's decision-walk practice, so the wrapper could be mistaken for a replacement or governing form of that practice

**Mitigation:** Noted as overlap only in references/project-intake-notes.md; no project practice is changed by this intake

## Reference(s):

- [references/project-intake-notes.md](references/project-intake-notes.md)
- SKILL.md body: 'Call the Skill tool with "grilling"'; frontmatter description
- skill:§grill-me delegation instruction
- file:references/project-intake-notes.md
- file:agents/openai.yaml
- SKILL.md body and frontmatter description
- SKILL.md body: 'Call the Skill tool with "grilling"'
- SKILL.md body; references/project-intake-notes.md (dependency flag)
- file:LICENSE
- SKILL.md frontmatter description (trigger scope)

## Skill Output:

**Output Type(s):** Delegation to the grilling skill (Skill tool call), Missing-dependency report when the grilling skill is unavailable

**Output Format:** A single delegation: a Skill tool call with "grilling"; the interview output itself is produced by the grilling skill, not by grill-me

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

## Skill Version: sha256:caaf8b8de168 (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED

# Skill Card: grilling

## Description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: No licence recorded — treated as unrestricted use within the project under the user's no-licence standard (an project posture, not a legal determination).

## Use Case: Stress-test a plan, decision, or idea by relentless interview: map it as a design tree, ask the current frontier in numbered rounds with a recommended answer per question, look facts up instead of asking for them, and act only after the user confirms a shared understanding. This is the method substrate the grill-me and grill-with-docs wrappers delegate to.

## Requirements / Dependencies:

[Not yet recorded]

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Premature execution: the user waves the interview off mid-tree and the agent acts on a plan whose branches were never visited, building on silently assumed decisions

**Mitigation:** The skill's closing rule forbids acting until the frontier is empty and the user confirms a shared understanding; the eval set's adversarial branch case grades exactly the wave-off scenario

**Risk:** Fact offloading: the agent asks the user for facts the environment could supply (file contents, measurements, current state), wasting the user's attention and inviting guessed answers

**Mitigation:** The skill assigns fact-finding to the agent, by fresh-context sub-agent dispatch; an expert-variant eval grades that environment facts are looked up, never asked

**Risk:** Frontier violation: questions whose answers depend on still-open questions are asked in the same round, so answers are given against assumptions that later rounds overturn

**Mitigation:** The skill defines the frontier as only those decisions whose prerequisites are settled and requires recomputing it after each round; the eval ground truths state the rule explicitly

## Reference(s):

- [references/project-intake-notes.md](references/project-intake-notes.md)
- SKILL.md body: design tree, frontier rounds, numbered questions with recommended answers
- skill:§grilling body (design tree, rounds, frontier)
- file:references/project-intake-notes.md
- file:agents/openai.yaml
- SKILL.md body: 'Finding facts is your job, never the user's' — dispatch a sub-agent; decisions are the user's
- skill:§grilling body (facts are the agent's job)
- SKILL.md body: the frontier is every decision whose prerequisites are already settled
- skill:§grilling body (frontier definition)
- SKILL.md body: 'Do not act on it until the user confirms you have reached a shared understanding'
- skill:§grilling body (closing rule)
- SKILL.md frontmatter description (trigger scope)
- skill:§grilling frontmatter description (trigger scope)

## Skill Output:

**Output Type(s):** Numbered frontier questions with recommended answers, asked one round at a time, Fact lookups performed by the agent (fresh-context sub-agent dispatch) between rounds, A confirmed shared understanding at the end of the session, before any action is taken on it

**Output Format:** A round of numbered frontier questions, each with the agent's recommended answer worded so 'yes' accepts it; rounds repeat until the frontier is empty and the user confirms a shared understanding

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

## Skill Version: sha256:f0596f6b01bf (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED

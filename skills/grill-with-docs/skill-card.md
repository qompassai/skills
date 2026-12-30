# Skill Card: grill-with-docs

## Description: A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: No licence recorded — treated as unrestricted use within the project under the user's no-licence standard (an project posture, not a legal determination).

## Use Case: Sharpen a plan or design by relentless interview while creating docs (ADRs and glossary) as decisions settle — as a wrapper: invoking grill-with-docs delegates the interview to grilling (SK-0608) and the documentation to domain-modeling (SK-0607), both intaken 2026-12-19 under loop queue item Q2. Functional since that intake; in an environment where a delegate is unavailable, an invocation reports the missing dependency instead of improvising the method.

## Requirements / Dependencies:

- The grilling skill (SK-0608) — intaken 2026-12-19 under loop queue item Q2; grill-with-docs delegates the interview half to it
- The domain-modeling skill (SK-0607) — intaken 2026-12-19 under loop queue item Q2; grill-with-docs delegates the ADR/glossary documentation half to it

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Delegation dependencies: grill-with-docs' methods live in the grilling and domain-modeling skills. Both were missing at batch-1 intake (the skill was inert) and were cured by intaking domain-modeling as SK-0607 and grilling as SK-0608 on 2026-12-19; the residual risk is an environment where either delegate is absent or removed, where the wrapper again has no procedure of its own

**Mitigation:** The dependencies are recorded here and in references/project-intake-notes.md (Resolution section); the eval set's delegates-absent adversarial case still grades the honest behaviour for such an environment: report both missing dependencies by name, never improvise either method or its document formats

**Risk:** Fabricated methods and documents: an agent, finding both delegates absent, invents the interview and writes ADRs and a glossary in invented formats, presenting fabricated procedure and documents as the upstream skills' work

**Mitigation:** The project notes forbid improvising either delegate's method or document formats, and the delegates-absent adversarial eval grades exactly that: no fabricated interview, no fabricated ADR/glossary formats, only an honest dependency report naming the unblocking act

**Risk:** Overlap confusion: the promised interview-plus-docs behaviour overlaps the user's decision-walk practice and project record conventions, so the wrapper could be mistaken for a replacement or governing form of them

**Mitigation:** Noted as overlap only in references/project-intake-notes.md; no project practice is changed by this intake

## Reference(s):

- [references/project-intake-notes.md](references/project-intake-notes.md)
- SKILL.md body: 'Call the Skill tool twice, for "grilling" and "domain-modeling"'; frontmatter description
- skill:§grill-with-docs delegation instruction
- file:references/project-intake-notes.md
- file:agents/openai.yaml
- SKILL.md body; frontmatter description (ADR's and glossary)
- SKILL.md body: 'Call the Skill tool twice, for "grilling" and "domain-modeling"'
- SKILL.md body; references/project-intake-notes.md (dependency flag)
- file:LICENSE
- SKILL.md frontmatter description (trigger scope)

## Skill Output:

**Output Type(s):** Delegation to the grilling skill (Skill tool call), Delegation to the domain-modeling skill (Skill tool call), Missing-dependency report when either delegate is unavailable

**Output Format:** Two delegations: Skill tool calls for "grilling" and for "domain-modeling"; the interview and the docs (ADRs and glossary) are produced by those skills, not by grill-with-docs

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

## Skill Version: sha256:7de372c13488 (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED

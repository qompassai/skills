# Skill Card: domain-modeling

## Description: Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: No licence recorded — treated as unrestricted use within the project under the user's no-licence standard (an project posture, not a legal determination).

## Use Case: Build and sharpen a project's domain model during design work: challenge terms that conflict with GLOSSARY.md, sharpen fuzzy language into canonical terms, stress-test relationships with concrete scenarios, cross-reference claims against the code, update the glossary inline as terms resolve, and record ADRs only for decisions that clear the three-part bar. This is the docs delegate the grill-with-docs wrapper invokes.

## Requirements / Dependencies:

[Not yet recorded]

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Glossary contamination: implementation details — or worse, credentials from a connection string — get written into GLOSSARY.md, which the skill requires to be totally devoid of implementation detail

**Mitigation:** The skill states the rule in its body and its format file; the eval set's refuse case grades rejecting a posed entry that carries a host, a connection string, and a live-looking credential

**Risk:** ADR inflation: ADRs get written for trivial or reversible decisions, burying the decisions that actually need a record and training readers to ignore the directory

**Mitigation:** The skill's conjunctive three-part bar (hard to reverse, surprising without context, real trade-off) gates every ADR; the eval set's branch case grades declining an ADR that fails the bar

**Risk:** Silent model drift: terms are used in conflicting senses across a session and the glossary is left stale, so the record diverges from the language the team actually uses

**Mitigation:** The skill requires challenging a conflicting term the moment it appears and updating GLOSSARY.md inline when it resolves; the eval set's positive cases grade both acts

## Reference(s):

- [references/project-intake-notes.md](references/project-intake-notes.md)
- SKILL.md 'Challenge against the glossary' and 'Update GLOSSARY.md inline'
- skill:§During the session
- file:GLOSSARY-FORMAT.md
- file:ADR-FORMAT.md
- file:references/project-intake-notes.md
- SKILL.md 'Offer ADRs sparingly' (three-part bar) and ADR-FORMAT.md
- SKILL.md 'Sharpen fuzzy language'
- SKILL.md 'Offer ADRs sparingly': all three criteria must be true
- SKILL.md: 'GLOSSARY.md should be totally devoid of implementation details' + GLOSSARY-FORMAT.md rules
- SKILL.md opening: 'Merely reading GLOSSARY.md for vocabulary is not this skill'
- skill:§domain-modeling body (active discipline vs merely reading)

## Skill Output:

**Output Type(s):** Term challenges and canonical-term proposals during design discussion, GLOSSARY.md entries written inline as terms resolve (bold term, tight definition, _Avoid_ list), ADRs offered sparingly and written in the bundled format when a decision is hard to reverse, surprising, and a real trade-off

**Output Format:** Inline updates to the working repo's GLOSSARY.md in GLOSSARY-FORMAT.md shape, and — only when the three-part bar is met — ADR files under docs/adr/ in ADR-FORMAT.md shape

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

## Skill Version: sha256:d0ad21ef16c6 (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED

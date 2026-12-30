# Skill Card: dev-tdd-run

## Description: Run test-driven development in any language — the red → green loop at pre-agreed seams, with the project's 50/50 validation/adversarial test split, boundary-only mocking, and vertical tracer-bullet slices. Use when building a feature test-first, fixing a bug test-first, working a red-green cycle, writing integration tests, or reviewing a test suite for tautological, implementation-coupled, mock-drifted, or all-happy-path tests. For Rust-specific TDD, the Rust TDD skill governs its scope; this skill is the language-general loop.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: MIT

## Use Case: Run test-driven development in any language: build features or fix bugs test-first in vertical tracer-bullet slices at seams pre-agreed in the lane brief or design record, with the project's 50/50 validation/adversarial split, boundary-only mocking, independent-source expected values, and refactoring confined to a named post-green step. Also the reference for reviewing a test suite against the five anti-patterns (implementation-coupled, tautological, mock drift, horizontal slicing, all-happy-path).

## Requirements / Dependencies:

- The lane brief or design record naming the seams under test (the skill's seam agreement lives there)
- The target codebase's own test runner, whatever language it is in
- No external services, credentials, or network access

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** A suite of validation-only tests gives false confidence at exactly the seams (auth, parsing, money) where adversarial cases matter most

**Mitigation:** SKILL.md names all-happy-path as an anti-pattern and makes the 50/50 validation/adversarial split a rule of the loop with a completion check

**Risk:** Tautological tests or drifted mocks pass by construction, certifying behaviour that does not exist

**Mitigation:** Expected values must come from an independent source of truth (literal, worked example, spec), and a mock's behaviour likewise (recorded response, docs/types, contract test)

**Risk:** Tests written at unagreed seams pin internals, break on refactor, and spend effort off the critical paths

**Mitigation:** Seams are agreed in the lane brief or design record before tests are written; no test is written at an unagreed seam and no lane stops mid-cycle to renegotiate

## Reference(s):

- [references/mocking-at-boundaries.md](references/mocking-at-boundaries.md)
- [references/test-examples.md](references/test-examples.md)
- [references/upstream-provenance.md](references/upstream-provenance.md)
- SKILL.md: 'Rules of the loop' (red before green, one slice at a time); 'Seams: where tests go'
- skill:§Seams: where tests go
- skill:§Rules of the loop
- file:references/test-examples.md
- SKILL.md: 'The 50/50 split (project rule)', 'Anti-patterns' (tautological); references/test-examples.md: 'Independent expected values'
- skill:§The 50/50 split (project rule)
- skill:§Anti-patterns
- SKILL.md: 'Seams: where tests go' (agreement in the brief or design record), 'Mocking'
- skill:§Mocking
- file:references/mocking-at-boundaries.md
- SKILL.md: 'Anti-patterns' (horizontal slicing), 'Rules of the loop' (refactoring as a named post-green step)
- SKILL.md: 'Mocking' (never your own modules), 'The 50/50 split (project rule)'; references/mocking-at-boundaries.md: 'Mock drift'

## Skill Output:

**Output Type(s):** Behaviour tests at pre-agreed seams (validation and adversarial), Minimal implementations that pass the current test, Named post-green refactoring steps in the run record

**Output Format:** Tests written at the agreed seams plus the minimal implementation that passes them, worked in vertical slices; the run record names any post-green refactoring steps and states the suite's validation/adversarial split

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

## Skill Version: sha256:fe46e925df44 (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED

---
name: dev-tdd-run
license: MIT
description: Run test-driven development in any language — the red → green loop at pre-agreed seams, with the project's 50/50 validation/adversarial test split, boundary-only mocking, and vertical tracer-bullet slices. Use when building a feature test-first, fixing a bug test-first, working a red-green cycle, writing integration tests, or reviewing a test suite for tautological, implementation-coupled, mock-drifted, or all-happy-path tests. For Rust-specific TDD, the Rust TDD skill governs its scope; this skill is the language-general loop.
compatibility: Requires a project with a runnable test suite and its test runner available in the working environment; language-agnostic — no language-specific toolchain, host service, or account is required. Seams and the run record live in the lane brief or design record the run serves.
metadata:
  domain: software-development
---

# Test-Driven Development (project)

Adapted for the project from Matt Pocock's `tdd` skill
(github.com/mattpocock/skills @ 6634aff3, MIT) — see
[references/upstream-provenance.md](references/upstream-provenance.md)
for what was kept and the three project changes (adversarial half,
post-green refactoring step, brief-recorded seams).

The loop is red → green, one vertical slice at a time. This skill is
the reference that keeps the loop producing tests worth keeping: what
a good test is, where tests go, the anti-patterns, and the rules of
the loop. Consult it before and during the loop, not after.

When exploring the codebase, use the project's own domain vocabulary
(glossary, ADRs, the lane brief) for test names and interface terms,
so a test reads as a statement about the domain, not about the code.

## What a good test is

A test verifies **behaviour through a public interface**, never an
implementation detail. Internals may be rewritten wholesale; the test
should not notice. A good test reads like a specification sentence —
"a cart with a valid payment method confirms at checkout" — naming a
capability a caller can rely on, with one logical assertion per test.

Two worked contrasts (behaviour vs implementation detail, and
verifying through the interface vs around it) are in
[references/test-examples.md](references/test-examples.md).

## Seams: where tests go

A **seam** is a public boundary at which behaviour can be observed
without reaching inside the thing under test. Tests live at seams.
(The seam / interface / depth vocabulary itself lives in the project's
codebase-design material, folded into `fleet-engineering-apply-workflows`;
consult it when the shape of an interface is itself in question.)

**Seams are agreed before tests are written against them, and the
agreement is written down.** In project work the agreement sits in the
lane brief or the design record: the seams under test are named there,
each with a one-line note on what a test at that seam catches and what
it misses. A lane does not stop mid-cycle to renegotiate a seam, and
no test is written at a seam no brief or design record has agreed.
You cannot test everything; the recorded agreement is how effort
lands on the critical paths and the complex logic.

## The 50/50 split (project rule)

Every suite this loop produces is **half validation, half
adversarial**, by count of intent:

- **Validation tests** confirm the agreed behaviour: the capability
  works as specified, through the seam, for the inputs the spec
  blesses.
- **Adversarial tests** try to break it: malformed input, boundary
  abuse, empty/oversized/duplicate cases, expired or tampered values,
  calls in the wrong order or state — whatever the seam's contract
  forbids or fails to mention.

A cycle that lands a validation test owes its adversarial counterpart
before the work is called done. An all-happy-path suite is an
anti-pattern (below), not a style choice.

## Anti-patterns

- **Implementation-coupled** — the test mocks an internal collaborator,
  calls a private method, asserts on call counts or order, or verifies
  through a side channel (reading the database instead of the
  interface). Tell: it breaks on a refactor that changed no behaviour.
- **Tautological** — the assertion recomputes the expected value the
  way the code computes it, so the test passes by construction and can
  never disagree with the code. Expected values come from an
  independent source of truth: a known-good literal, a worked example,
  the spec.
- **Mock drift** — a boundary mock returns, raises, or writes
  something the real dependency never would, so the test passes
  against behaviour that does not exist. A mock's behaviour also comes
  from an independent source of truth: a recorded response, the
  dependency's documentation or types, a contract test.
- **Horizontal slicing** — all the tests first, then all the
  implementation. Bulk-written tests verify imagined behaviour, go
  insensitive to real change, and lock in test structure before the
  implementation has taught anything. Work in **vertical slices**:
  one test → one implementation → repeat, each test a **tracer
  bullet** shaped by what the last cycle showed.
- **All-happy-path** — only validation tests; nothing probes what the
  code must reject, survive, or refuse. This is the missing
  adversarial half (§ The 50/50 split).

## Mocking

Mock at **system boundaries only**: external APIs, time and
randomness, and — sometimes — the database or filesystem, where a real
test instance is preferred when one is cheap. Never mock your own
modules or internal collaborators; that is implementation coupling
with extra steps. Boundary interfaces are designed to be mockable
(dependency injection; one specific function per external operation
rather than one generic fetcher). Detail:
[references/mocking-at-boundaries.md](references/mocking-at-boundaries.md).

## Rules of the loop

- **Red before green.** Write the failing test first; watch it fail
  for the right reason; then write only enough code to pass it. No
  anticipating later tests, no speculative features.
- **One slice at a time.** One seam, one test, one minimal
  implementation per cycle.
- **Refactoring is a named post-green step.** It never happens inside
  a red/green cycle: while a test is red or being made green, the code
  changes only to pass that test. Once the slice is green, refactoring
  may run as its own named step — stated as a step, done on green,
  tests re-run after — before the next slice starts. It is neither
  banned nor deferred to an unspecified later review.

## Completion

A TDD run is done when: every agreed seam in the brief or design
record carries tests; the suite's validation/adversarial split is
50/50 in intent; no test in the suite matches an anti-pattern above;
and the full suite passes on the final code, with any post-green
refactoring step named in the run record.
## Outputs

- Artefact: the test suite at the agreed seams in the project's own tree, plus the run record in the lane brief or design record the run serves, naming the seams, the validation/adversarial split, and any post-green refactoring step.
- Verification: the full suite passing on the final code, reported from the run that produced it; a seam with no tests is reported as untested, not as passing.
- Failure output: the failing test's name and output excerpt with the anti-pattern or seam finding it matches, reported before any retry.

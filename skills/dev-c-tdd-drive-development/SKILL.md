---
name: dev-c-tdd-drive-development
description: >-
  Drive C development test-first: dev-tdd-run's loop in C
  idiom — one failing unit test first (ctest plus a Unity/CMocka-class
  framework, through the public header), the RED failure observed,
  the minimum production change for GREEN, refactor only under a
  green suite, sanitizer build in the landing gate, and the
  half-validation / half-adversarial split per cycle. Use when
  implementing, bug-fixing, or refactoring C and the work should
  be led by tests. Trigger keywords: C TDD, red-green-refactor,
  failing test first, test-led C, regression test.
license: MIT
compatibility: Requires the project's C toolchain and build, ctest, one unit framework in the Unity/CMocka class, an ASan/UBSan build, and clang-tidy with the Tiger Style check set for the landing gate.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# C TDD — dev-tdd-run's loop in C idiom

One job: no production C lands ahead of the unit test that
specifies it. This skill adapts the agnostic loop of
`dev-tdd-run` — failing test first, observed RED, minimum GREEN,
refactor under green — into C idiom; `dev-tdd-run` remains the
method of record and this skill does not restate it wholesale.
The code standard is `dev-c-tiger-style-apply-tiger-style`; the
suite discipline (ctest, framework, sanitizer evidence, the
half-validation / half-adversarial split) is
`dev-c-testing-write-tests`' cell — a TDD cycle here produces
tests that already satisfy it.

## The cycle in C

1. **RED — one failing unit test, failing for the right reason.**
   Write a single test in the project's unit framework
   (Unity/CMocka class), registered with ctest, naming the next
   behaviour: one input class, one status value, one boundary.
   Run it — `ctest --test-dir build -R <test-name>
   --output-on-failure`, or the test binary directly — and read
   the failure: a link error naming the missing function, or an
   assertion failure on the behaviour itself. A test that fails
   because the harness or fixture is broken, or that passes
   immediately, is not a RED — fix the test first.
2. **GREEN — the minimum production change.** Only the code
   that turns that test green: no speculative generality, no
   neighbouring cleanup, no second behaviour. Hard-coding a
   return to pass is a smell that the test is too weak —
   strengthen the test (a second case, the boundary case)
   rather than generalising blind.
3. **REFACTOR — cleanup under green.** With the whole ctest
   suite passing, remove duplication, name the bounds, apply
   Tiger Style contracts. Re-run the suite after each step; a
   red suite during refactor means the step changed behaviour —
   revert the step, not the test.
4. **Repeat at the next behaviour.** One cycle per increment.
   A bug fix starts the same way: a test that reproduces the
   bug and fails — investigate-and-reproduce first; the
   reproduction IS the RED — then the fix.

## C idiom for the tests

- **Seam:** tests exercise the module through its public header
  only. If a behaviour cannot be reached through the header,
  that is a design finding about the module, surfaced before
  the cycle proceeds — not a licence to include the `.c` file.
- **Shape:** Arrange-Act-Assert, one behaviour per test
  function, names that state the contract
  (`rejects_empty_name`, `count_past_max_returns_status_range`).
- **Errors are status values:** assert on the returned status
  enum and on outputs-unchanged-on-failure, never on message
  strings. Memory discipline is asserted too: failure-path
  tests run under the sanitizer build so a leak or overflow in
  the new path fails the cycle, not just the campaign.
- **The estate split, per cycle:** the validation case proves
  the contract for a legitimate input; the adversarial case
  attacks it — empty, max, max+1, malformed, allocation failure
  via a failing allocator stub where the path allocates. A
  cycle that adds only the validation case is half done.
- **Bounds are tested, not trusted:** a named limit gets its
  test at the limit and one past it, in the cycle that creates
  the limit.

## Gate

- Per cycle: the RED failure is observed (command and failure
  kind recorded) before the production change, and the same
  test passes after it — gate numbers or it didn't happen.
- Per landing: full `ctest --test-dir build
  --output-on-failure` green in the normal build and in the
  ASan/UBSan build, plus clang-tidy clean on changed code
  under the Tiger Style check set.

## Pitfalls

- **Production code first, test retrofitted** — the retrofitted
  test ratifies whatever the code does, bugs included. Catch:
  the observed RED in the gate; a test never seen failing
  proves nothing.
- **A cycle that swallows a refactor** — behaviour change and
  cleanup in one step make a red suite un-diagnosable. Catch:
  refactor only under green, one step at a time.
- **Testing through internals** — assertions on static helpers
  or included `.c` files pass while the header contract is
  wrong. Catch: the public-header seam rule.
- **Deleting or weakening a failing test to land** — never.
  A test contradicting the intended contract is a design
  question to surface, not an obstacle to remove.

## Guardrails

- Preconditions: one behaviour is in flight per cycle, specified by a single test through the public header, and its RED failure is observed before any production change.
- Forbidden: production code ahead of its test; hard-coding a return to pass a weak test instead of strengthening the test; refactoring on a red suite; deleting or weakening a failing test to land.
- Stop conditions: a test passes immediately (not a RED), fails for a harness reason, or the suite goes red during refactor — the cycle stops and the step is reverted or the test fixed first, never pushed through.
- Owner-escalation acts: changing the intended contract when a test contradicts it is a design question for the Owner; this skill surfaces it, it does not silently re-decide the contract.

## Outputs

- Artefacts: the production change and the tests that specify it, landed one cycle at a time, with the RED/GREEN evidence per cycle.
- Homes: the project's production tree and tests/ suite, registered with ctest; cycle evidence in the calling lane's record.
- Formats: Unity/CMocka-class unit tests through the public header; per-cycle record of the RED command and failure kind, then the same test passing.
- Verification: the Gate: per cycle the observed RED then GREEN; per landing the full ctest suite green in the normal and ASan/UBSan builds and clang-tidy clean on changed code.
- Failure output: the cycle or gate line that failed named with its output — never a landing described as test-led without the observed RED.

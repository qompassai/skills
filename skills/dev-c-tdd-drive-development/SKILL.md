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
metadata:
  origin_lane: language-skills-programme-20261229
---

# C TDD — dev-tdd-run's loop in C idiom

One job: no production C lands ahead of the unit test that
specifies it. This skill adapts the agnostic loop of
`dev-tdd-run` — failing test first, observed RED, minimum GREEN,
refactor under green — into C idiom; `dev-tdd-run` remains the
method of record and this skill does not rproject it wholesale.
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
- **The project split, per cycle:** the validation case proves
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


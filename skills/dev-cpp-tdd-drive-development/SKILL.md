---
name: dev-cpp-tdd-drive-development
description: >-
  Drive C++ development test-first in estate idiom: dev-tdd-run's red-green-
  refactor loop run through GoogleTest or Catch2 and CTest filters, one
  failing test observed before the minimum production change, refactoring only
  under a green suite, and the half validation / half adversarial split inside
  every cycle. Covers unit and integration placement in CMake targets and the
  sanitizer check that closes a landing. Use when implementing, bug-fixing, or
  refactoring C++ test-first. Trigger keywords: C++ TDD, red-green-refactor,
  failing test first, gtest TDD, Catch2 TDD.
license: MIT
compatibility: Requires the project's C++ toolchain and CMake presets, one test framework per target (GoogleTest or Catch2 — the project's existing choice, never mixed), CTest, an ASan/UBSan preset, and clang-tidy for the landing gate.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# C++ TDD — dev-tdd-run's loop, in C++ idiom

One job: no production C++ in this estate lands ahead of the
test that specifies it. The method is the agnostic parent's —
`dev-tdd-run`: red → green at pre-agreed seams, tests that
verify behaviour through a public interface, the estate's
50/50 validation/adversarial split. This skill is that loop
translated into C++ tooling and idiom; where the two disagree
on C++ specifics, this skill governs. The code standard is
`dev-cpp-tiger-style-apply-tiger-style`; the test method in
full is `dev-cpp-testing-write-tests`.

## The cycle

1. **RED — one failing test, failing for the right reason.**
   Write a single test naming the next behaviour: the smallest
   observable contract increment (one input class, one error
   value, one boundary). Run it alone —
   `ctest --preset debug -R <test-name> --output-on-failure`,
   or the framework's own filter while iterating — and read the
   failure: a compile error naming the missing item, or an
   assertion failure on the behaviour itself. A test that fails
   because the harness or the CMake target is broken, or that
   passes immediately, is not a RED — fix the test first.
2. **GREEN — the minimum production change.** Only the code
   that turns that test green. No speculative generality, no
   neighbouring cleanup, no second behaviour. Hard-coding a
   return to pass is a smell that the test is too weak:
   strengthen the test (a second case, a boundary case) rather
   than generalising blind.
3. **REFACTOR — cleanup under green.** With the whole CTest
   suite passing, remove duplication, name the bounds, apply
   Tiger Style (explicit contracts, bounded work, typed
   errors). Re-run the suite after each refactor step; a red
   suite during refactor means the step changed behaviour —
   revert the step, not the test.
4. **Repeat at the next behaviour.** One cycle per increment.
   A bug fix starts the same way: first a test that reproduces
   the bug and fails (investigate-and-reproduce first — the
   reproduction IS the RED), then the fix.

## C++ idiom for the tests

- **Placement:** unit tests in the `tests/` tree mirroring the
  source tree, one test target per library target, registered
  with CTest (`gtest_discover_tests` / `catch_discover_tests`)
  so a single test is runnable by name filter. Framework:
  GoogleTest or Catch2 — the project's existing choice, never
  mixed in one target.
- **Shape:** Arrange-Act-Assert, one behaviour per test case,
  names that state the contract (`RejectsEmptyName`,
  `OverflowReturnsErrorNotWrap`).
- **Errors are values:** assert the `std::expected` result —
  the value, or the exact error variant — never a message
  substring. The test pins the variant; the surface owns the
  wording.
- **The estate split, inside the cycle:** the validation half
  proves the contract for legitimate inputs; the adversarial
  half attacks it — empty, maximum, one past every named
  bound, malformed input, integer and lifetime edges
  (moved-from, self-assignment), and the failure path of every
  dependency the code touches. A cycle that adds only
  validation tests is half done, and is reported as such.
- **Bounds are tested, not trusted:** a named limit gets a
  test at the limit and one past it, in the cycle that
  introduces the limit.

## Gate

- Per cycle: the filtered CTest run shows the RED failure
  before the production change and the GREEN pass after it —
  both observed, not assumed.
- Per landing: full `ctest --preset debug --output-on-failure`
  for the project, plus the ASan+UBSan preset run clean
  (memory and UB defects are exactly what a green functional
  suite cannot see), plus clang-tidy clean under Tiger Style
  review.
- Gate numbers or it didn't happen: report the test count and
  the validation/adversarial split for the landing.

## Pitfalls

- **Production code first, test retrofitted** — the retrofit
  ratifies whatever the code does, including its bugs. Catch:
  the RED observation in the gate; a test never seen failing
  proves nothing.
- **A cycle that swallows a refactor** — behaviour change and
  cleanup in one step make a red suite un-diagnosable. Catch:
  refactor only under green, one step at a time.
- **Testing the mock instead of the contract** — GoogleMock
  expectations on internal call counts pass while behaviour is
  wrong. Catch: assert on outputs, state, and error values;
  mock only at the seam where the interaction is the contract.
- **Deleting or weakening a failing test to land** — never.
  A test that contradicts the intended contract is a design
  question to surface, not an obstacle to remove.
- **Skipping the sanitizer close** — a landing that never ran
  under ASan+UBSan carries unseen memory risk. Catch: the
  sanitizer preset is in the landing gate, not a follow-up.

## Guardrails

- Preconditions: one behaviour is in flight per cycle, specified by a single test through the public interface, and its RED failure is observed — a compile error naming the missing item or an assertion failure on the behaviour — before any production change.
- Forbidden: production code ahead of its test; hard-coding a return to pass a weak test instead of strengthening the test; refactoring on a red suite; deleting or weakening a failing test to land; a cycle that adds only validation tests reported as complete.
- Stop conditions: a test passes immediately (not a RED), fails for a harness or CMake-target reason, or the suite goes red during refactor — the cycle stops, the step is reverted or the test fixed first, never pushed through.
- Owner-escalation acts: changing the intended contract when a test contradicts it is a design question for the Owner; this skill surfaces it, it does not silently re-decide the contract.

## Outputs

- Artefacts: the production change and the tests that specify it, landed one cycle at a time, with the RED/GREEN evidence per cycle.
- Homes: the project's production tree and tests/ tree mirroring it, registered with CTest (gtest_discover_tests / catch_discover_tests); cycle evidence in the calling lane's record.
- Formats: GoogleTest or Catch2 tests through the public interface asserting std::expected values or exact error variants; per-cycle record of the filtered RED run, then the same test passing.
- Verification: the Gate: per cycle the observed RED then GREEN; per landing the full CTest suite green in the debug and ASan+UBSan presets, clang-tidy clean, and the test count with the validation/adversarial split reported.
- Failure output: the cycle or gate line that failed named with its output — never a landing described as test-led without the observed RED.

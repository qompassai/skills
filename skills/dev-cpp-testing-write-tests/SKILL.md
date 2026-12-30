---
name: dev-cpp-testing-write-tests
description: >-
  Write C++ tests in project idiom: GoogleTest or Catch2 driven by CTest,
  fixtures and parameterised cases, the project split of half validation and
  half adversarial tests, and separate sanitizer build trees (ASan, UBSan,
  TSan) as part of the gate. Covers what belongs in unit, integration, and
  end-to-end tests, bounded deterministic runs, and coverage as a diagnostic
  rather than a target. Use when writing, extending, or reviewing a C++ test
  suite. Trigger keywords: gtest, Catch2, ctest, C++ tests, sanitizer tests,
  parameterised test.
license: MIT
metadata:
  origin_lane: language-skills-programme-20261229
---

# C++ testing — GoogleTest/Catch2, CTest, sanitizers, the project split

One job: a C++ test suite that proves the contract and attacks
it, in equal halves, and that runs the same way on every machine.
This skill composes `dev-cpp-tiger-style-apply-tiger-style` for
the code under test and supplies the testing method the project
otherwise carries only in its Rust testing skill. It is the
method `dev-cpp-tdd-drive-development` runs inside its loop and
`dev-cpp-fullstack-build-apps` wires from day one.

## Framework and runner

- **One framework per project:** GoogleTest (with GoogleMock
  available) or Catch2 — chosen once, pinned, never mixed in one
  target. Tests register with CTest (`gtest_discover_tests` or
  `catch_discover_tests`) so one command runs everything:
  `ctest --preset <preset> --output-on-failure`.
- **Layout:** unit tests beside the layer they test, in a
  `tests/` tree mirroring the source tree; one test target per
  library target, so a failure names its layer.
- **Determinism:** no wall-clock sleeps, no network, no ambient
  files. Time, randomness, and I/O enter through seams the test
  controls. A flaky test is a bug — quarantine it by disabling
  with a named issue, never by retry-until-green.

## Test shape

- Arrange-Act-Assert, one behaviour per test case, names that
  state the contract (`RejectsEmptyName`,
  `CountPastBoundReturnsErrorNotWrap`).
- Fixtures (`TEST_F`) only for genuinely shared setup; a fixture
  that hides the arrange step makes the test unreadable — prefer
  a small factory function.
- Parameterised tests (`TEST_P` / Catch2 `GENERATE`) for input
  classes: one body, a table of cases, each row named. Tables
  are where boundary cases belong — at the limit, one past it,
  empty, maximum.
- Assertions on behaviour and typed results: with
  `std::expected`, assert the value or the exact error variant,
  not a message substring. Mocks assert interactions only where
  the interaction IS the contract (a save happened, a callback
  fired); asserting internal call counts for ordinary logic is
  testing the mock, not the code.
- Death tests (`EXPECT_DEATH`) sparingly, only where an
  assertion-guarded contract is the specified behaviour.

## The project split — half validation, half adversarial

For every behaviour, the suite carries both halves:

- **Validation half:** the contract holds for legitimate
  inputs — representative cases, round-trips, the documented
  happy paths, invariants preserved after each operation.
- **Adversarial half:** the contract survives attack — empty
  and maximum inputs, one past every named bound, malformed
  and truncated data, integer edges (overflow, sign change),
  moved-from and self-assignment cases, allocation-failure and
  I/O-failure paths where a seam allows injecting them, and
  concurrent access where the type claims thread safety.

A suite that is all validation is half a suite; report it as
such, with the missing adversarial classes named.

## Sanitizers are part of the gate, not a garnish

- Separate build trees (presets) for **ASan+UBSan** and, where
  threads are in scope, **TSan** — sanitizers are never combined
  in one binary and never mixed into the release build.
- The sanitizer presets run the full CTest suite. Any sanitizer
  finding is a failing gate: the report, the input that caused
  it, and a regression test are the deliverable.
- **MSan** only where the whole dependency chain is
  instrumented; where it is not, say so rather than running a
  half-instrumented MSan build and trusting its silence.
- Coverage (`llvm-cov` or `gcov`) is a diagnostic for finding
  untested code, reported as named uncovered regions — never a
  percentage target to be gamed with empty tests.

## Gate

- `ctest --preset debug --output-on-failure` — all tests pass;
  report the count and the split (validation vs adversarial).
- `ctest --preset asan-ubsan --output-on-failure` — clean, no
  sanitizer reports.
- `ctest --preset tsan --output-on-failure` where threading is
  in scope — clean.
- New code lands with its tests in the same change; a change
  that only adds validation tests states that plainly.

## Pitfalls

- **Testing implementation, not contract** — tests that break
  on every refactor while behaviour is unchanged. Catch: assert
  through the public interface.
- **The all-happy-path suite** — green and meaningless. Catch:
  the split, counted and reported.
- **Sanitizer theatre** — an ASan build configured but never
  run in the gate. Catch: the preset is in the gate commands.
- **Shared mutable fixtures** — order-dependent tests. Catch:
  fresh state per test; CTest `--repeat until-fail` and shuffled
  runs surface the dependence.
- **Sleep-based synchronisation** in concurrency tests. Catch:
  latches/barriers and TSan, not timing luck.

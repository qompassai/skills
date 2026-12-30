---
name: dev-c-testing-write-tests
description: >-
  Write C test suites in the project shape: ctest as the runner
  of record, one unit framework in the Unity/CMocka class,
  sanitizer runs (ASan/UBSan, plus valgrind where supported) as
  gate evidence, an NDEBUG pass, and the half-validation /
  half-adversarial split — boundaries, malformed input, overflow
  edges, allocation-failure injection. Use when writing, extending,
  or auditing tests for a C module or application. Trigger
  keywords: C tests, ctest, Unity, CMocka, sanitizer testing,
  adversarial tests.
license: MIT
metadata:
  origin_lane: language-skills-programme-20261229
---

# C testing — ctest, a unit framework, and sanitizer evidence

One job: write C test suites that prove behaviour and attack it —
ctest as the runner of record, one unit framework in the
Unity/CMocka class for the assertions and fixtures, sanitizer
runs as part of the suite's evidence, and the project split: half
validation, half adversarial. Code under test follows
`dev-c-tiger-style-apply-tiger-style`; test-first sequencing is
`dev-c-tdd-drive-development`'s cell — this skill is the suite
itself, however the code arrived.

## Suite shape

- **Runner:** ctest drives everything — unit binaries, end-to-end
  fixture runs, sanitizer-configured builds — so one command
  (`ctest --test-dir build --output-on-failure`) is the whole
  gate. Each test is registered with `add_test` and a timeout.
- **Unit framework:** one framework per project (Unity or CMocka
  class): setup/teardown fixtures, assertion macros, and test
  registration. Unit tests link the module under test directly
  and exercise it through its public header — the seam is the
  header contract, never the `.c` file's internals.
- **Placement:** `tests/` mirrors the module tree; one test file
  per module, one behaviour per test function, names that state
  the contract (`rejects_record_over_max`, `write_failure_leaves_
  previous_file_intact`).

## The project split

- **Validation half:** the contract holds for legitimate inputs —
  representative cases per input class, round-trips through
  persistence, correct outputs and status codes, resource
  ownership balanced (every acquire released) on success paths.
- **Adversarial half:** the contract holds against attack —
  boundary values (empty, zero, max, max+1), size arithmetic at
  overflow edges, malformed and truncated input files, NULL
  where the contract forbids it, allocation-failure injection
  (a failing allocator stub) on every path that allocates, and
  the failure path of every external dependency the module
  touches. A named limit gets a test at the limit and one past
  it: bounds are tested, not trusted.

## Sanitizers and memory evidence

- The suite runs clean under `-fsanitize=address,undefined` —
  a separate build tree, same ctest command. A sanitizer finding
  is a failing test, never a warning to note and ship past.
- Where the platform supports it, a valgrind pass over the unit
  binaries backs the leak claim; the claim made is only ever the
  one the run actually supports.
- Release-shape runs matter too: the suite also passes built
  with `-DNDEBUG`, so no test secretly depends on `assert()`
  side effects, and no production check lives only inside an
  assert.

## Gate

- `ctest --test-dir build --output-on-failure` — all tests pass
  in the normal build.
- Same command in the ASan/UBSan build tree — all pass, zero
  sanitizer reports.
- Same command in the `-DNDEBUG` build — all pass.
- The split is countable: adversarial tests are named/tagged so
  a count shows roughly half the suite attacks the contract.

## Pitfalls

- **Testing internals through included `.c` files** — the suite
  then ratifies implementation and breaks on any refactor.
  Catch: test through the public header only.
- **All-happy-path suites** — validation without the adversarial
  half proves the code works on inputs nobody attacks with.
  Catch: the countable split in the gate.
- **Sanitizer run treated as optional garnish** — memory bugs in
  C are the defect class; an unrun sanitizer is an unmade claim.
  Catch: sanitizer ctest is a gate line, not a suggestion.
- **Assert-dependent tests** — pass in debug, vanish or corrupt
  under `NDEBUG`. Catch: the NDEBUG gate run.
- **Deleting or loosening a failing test to go green** — never.
  A failing test is evidence about code or contract; surface
  which, fix that.


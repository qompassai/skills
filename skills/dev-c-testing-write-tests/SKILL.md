---
name: dev-c-testing-write-tests
description: >-
  Write C test suites in the estate shape: ctest as the runner
  of record, one unit framework in the Unity/CMocka class,
  sanitizer runs (ASan/UBSan, plus valgrind where supported) as
  gate evidence, an NDEBUG pass, and the half-validation /
  half-adversarial split — boundaries, malformed input, overflow
  edges, allocation-failure injection. Use when writing, extending,
  or auditing tests for a C module or application. Trigger
  keywords: C tests, ctest, Unity, CMocka, sanitizer testing,
  adversarial tests.
license: MIT
compatibility: Requires the project's C toolchain and build, ctest as the runner of record, one unit framework in the Unity/CMocka class, ASan/UBSan builds, a -DNDEBUG build, and valgrind where the platform supports it.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# C testing — ctest, a unit framework, and sanitizer evidence

One job: write C test suites that prove behaviour and attack it —
ctest as the runner of record, one unit framework in the
Unity/CMocka class for the assertions and fixtures, sanitizer
runs as part of the suite's evidence, and the estate split: half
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

## The estate split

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

## Guardrails

- Preconditions: the suite exercises the module through its public header only, and every test is registered with add_test and a timeout so one ctest command is the whole gate.
- Forbidden: testing internals through included .c files; an all-happy-path suite; deleting or loosening a failing test to go green; treating the sanitizer run as optional.
- Stop conditions: any of the three gate builds (normal, ASan/UBSan, NDEBUG) fails or reports — the suite stops at that line and the failure is surfaced as evidence about code or contract, not edited away.
- Owner-escalation acts: deciding whether a failing test indicts the code or the contract, where the two genuinely conflict, is the Owner's call; this skill names which it believes and why.

## Outputs

- Artefacts: the C test suite: unit tests per module, end-to-end fixture runs where the module has them, with the validation/adversarial split countable from test names or tags.
- Homes: tests/ mirroring the module tree, one test file per module; gate evidence in the calling lane's record.
- Formats: ctest-registered test programs in the project's one unit framework; adversarial tests named/tagged so the split is countable.
- Verification: the Gate: ctest all-pass in the normal build, the ASan/UBSan build with zero sanitizer reports, and the -DNDEBUG build; the split count shown.
- Failure output: the failing build or test named with its output — never a suite described as passing on one of its three gate builds alone.

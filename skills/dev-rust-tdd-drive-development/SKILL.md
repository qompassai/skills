---
name: dev-rust-tdd-drive-development
description: >-
  Drive Rust development in the project test-first shape: a failing
  test is written before the production code that makes it pass, the
  production change is the smallest one that turns that test green,
  and refactoring happens only under a green suite. Covers the
  red-green-refactor cycle in Rust idiom (unit tests in cfg(test)
  modules, integration tests under tests/, typed-error assertions),
  the project's half-validation / half-adversarial test split, and
  the bounded, locked gate commands that prove a cycle is done. Use
  when implementing, bug-fixing, or refactoring Rust and the work
  should be led by tests rather than retrofitted with them. Trigger
  keywords: TDD, red-green-refactor, failing test first, test-led,
  regression test.
compatibility: >-
  Requires cargo/rustc on Linux; every cycle runs the bounded, locked gate commands (cargo build/test --locked) and the project half-validation / half-adversarial test split applies to the tests the cycle writes.
metadata:
  domain: software-development
  language: rust
---

# Rust TDD — test-first development, project shape

One job: no production Rust in this project lands ahead of the test
that specifies it. The cycle is small and strict — a test that
fails for the right reason, the minimum production change that
passes it, then refactoring with the suite green — and it composes
with the project's existing disciplines instead of replacing them:
Tiger Style contracts (`dev-rust-tiger-style-apply-tiger-style`) decide what the
code must guarantee, and the project test split (half validation,
half adversarial) decides what the tests must attack.

Adaptation basis: **concepts-only clean room.** The general
red-green-refactor method (a long-standing public practice, not
any one author's invention) was evaluated against rtk-ai/rtk's
`rtk-tdd` skill on skills.sh (fetched 2026-12-18); no text,
wording, or structure was carried over, and no licence for that
source was verified, so nothing here depends on it. Everything
below is project-authored.

## The cycle

1. **RED — one failing test, failing for the right reason.**
   Write a single test naming the next behaviour: the smallest
   observable contract increment (one input class, one error
   variant, one boundary). Run it and read the failure: a compile
   error naming the missing item, or an assertion failure on the
   behaviour itself. A test that fails because the harness is
   broken, or that passes immediately, is not a RED — fix the
   test first.
2. **GREEN — the minimum production change.** Write only the
   production code that turns that test green. No speculative
   generality, no neighbouring cleanup, no second behaviour.
   Hard-coding a return value to pass is a smell that the test
   is too weak, not a shortcut: strengthen the test (a second
   case, a boundary case) rather than generalising blind.
3. **REFACTOR — cleanup under green.** With the whole suite
   passing, remove duplication, name the bounds, and apply
   Tiger Style (explicit contracts, bounded work, typed errors).
   Re-run the suite after each refactor step; a red suite during
   refactor means the step changed behaviour — revert the step,
   not the test.
4. **Repeat at the next behaviour.** One cycle per behaviour
   increment. A bug fix starts the same way: first a test that
   reproduces the bug and fails (investigate-and-reproduce
   first — the reproduction IS the RED), then the fix.

## Rust idiom for the tests

- **Placement:** unit tests in a `#[cfg(test)] mod tests` at the
  foot of the module under test; cross-crate / public-API tests
  as integration tests under `tests/`. Test modules are part of
  the deliverable — never deleted or thinned to make a cycle
  pass.
- **Shape:** Arrange-Act-Assert, one behaviour per test function,
  names that state the contract (`rejects_empty_name`,
  `overflow_is_checked_error_not_panic`).
- **Errors are values:** assert on the typed error variant
  (`assert!(matches!(err, Error::OutOfRange { .. }))`), not on
  message substrings. Production error types follow the crate's
  existing discipline (typed enums in core crates; context-carrying
  propagation at surfaces) — the test pins the variant, the
  surface owns the wording.
- **The project split:** for every behaviour, the validation half
  proves the contract holds for legitimate inputs; the
  adversarial half attacks it — boundary values (empty, max,
  max+1), malformed input, checked-arithmetic edges, and the
  failure path of every external dependency the code touches.
  A cycle that only adds validation tests is half done.
- **Bounds are tested, not trusted:** a named limit
  (`output_bytes_max`, `retry_count`) gets a test at the limit
  and one past it.

## Gate

- Per cycle: `cargo test --locked -p <crate> <test-name>` shows
  the RED failure before the production change and the GREEN
  pass after it — both observed, not assumed.
- Per landing: full `cargo test --locked` for the workspace (on
  the workstation: under the heavy broker, cargo/test class, declared
  peak 12 GiB), plus `cargo clippy --locked` clean under the
  project's Tiger Style review (`dev-rust-tiger-style-apply-tiger-style`).
- Edition 2024 in every crate; versions pinned per the owning
  framework skill where one applies.

## Pitfalls

- **Production code first, test retrofitted** — the retrofitted
  test ratifies whatever the code happens to do, including its
  bugs. Catch: the RED observation in the gate; a test never
  seen failing proves nothing.
- **A cycle that swallows a refactor** — behaviour change and
  cleanup in one step make a red suite un-diagnosable. Catch:
  refactor only under green, one step at a time.
- **Testing the mock instead of the contract** — assertions on
  internal call counts pass while the behaviour is wrong.
  Catch: assert on outputs, state, and error variants.
- **Deleting or weakening a failing test to land** — never.
  A test that contradicts the intended contract is a design
  question to surface, not an obstacle to remove.

## Outputs

- Artefact: the production change landed test-first: the failing test that specified it, the smallest change that turned it green, and any refactor done only under a green suite, in the project tree the procedure names.
- Verification: the recorded red run (the test failing for the right reason) and the green cargo build/test --locked output after; a change with no red run on the record was not test-driven and is reported as such.
- Failure output: the failing gate's log excerpt and the named pitfall or failure-catalogue entry it matches, reported before any retry.

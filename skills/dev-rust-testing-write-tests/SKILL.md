---
name: dev-rust-testing-write-tests
description: >-
  Rust testing in the project shape: unit tests beside the code,
  integration tests against the public surface only, async tests on a
  real runtime, property-based tests for input validation and
  round-trips, snapshot tests only where the snapshot is the contract,
  and benchmarks measured — never asserted — in tests. Every suite is
  split half validation / half adversarial (the user's standing 50/50
  rule): happy paths and the attacks, boundary values, and corrupt
  inputs that try to break them. Use when writing or reviewing Rust
  tests, adding coverage to a crate, choosing a test kind, or setting
  up property-based or async testing. Trigger keywords: cargo test,
  unit test, integration test, proptest, property-based, mock, async
  test, coverage, TDD, benchmark, adversarial test.
compatibility: >-
  Requires cargo/rustc on Linux; suites run under cargo test --locked, async tests use a real runtime, property tests use proptest where named, and every gate number is quoted with its run artefact.
metadata:
  domain: software-development
  language: rust
---

# Rust Testing — the project test discipline

One job: a test suite in this project proves two things — the code
does what its contract says, and it refuses what the contract
forbids. The user's standing split applies to every suite: roughly
half validation tests, half adversarial tests. A suite of only happy
paths is half a suite, and a gate number quoted without its run
artefact is not a gate.

Clean-room adaptation (concepts rewritten, project rules substituted)
of the test-kind taxonomy surveyed in affaan-m/ECC `rust-testing`
(MIT — see PROVENANCE.md in this directory). Where that skill and
project law differ — the 50/50 split, gate provenance — project law
governs.

## Which test kind, when

| Question the test answers | Kind | Home |
|---|---|---|
| Does this function keep its contract on known inputs? | Unit | `#[cfg(test)]` module beside the code |
| Does the crate behave through its public API only? | Integration | `tests/*.rs`, public surface only |
| Does this hold for *every* input in a class? | Property-based | `proptest` (or `quickcheck`) in `tests/` or unit module |
| Does the async path complete, cancel, and shut down cleanly? | Async | `#[tokio::test]` on a real runtime, with timeouts |
| Is this exact output the contract (help text, wire format)? | Snapshot | `insta`, with the snapshot reviewed like code |
| How fast is it, and did it regress? | Benchmark | Criterion/hyperfine — measured in a bench run, never asserted inside `cargo test` |

## Rules of the house

- **Names state the contract:** `name_of_unit__scenario__expected`
  or plain-language equivalents; a failing test name alone should
  say what broke.
- **One behaviour per test.** Multiple assertions are fine when they
  assert one behaviour; a test that needs "and then also" in its
  name is two tests.
- **Adversarial half, concretely:** boundary values (0, 1, max,
  max+1), empty and oversized inputs, malformed bytes, duplicate
  submission, out-of-order calls, cancelled futures, panicking
  dependencies where the contract names a behaviour. Each
  adversarial test cites the failure it guards in a comment.
- **Property-based tests** state the invariant in the test name or
  doc line (round-trip, idempotence, never-panics, monotonicity);
  shrinking stays on; a found counterexample becomes a fixed
  regression test with the seed case written out.
- **Async tests** run on the real runtime flavour the binary uses,
  carry an explicit timeout, and never rely on wall-clock sleeps for
  ordering — synchronise on channels/conditions, or use tokio's
  paused time where the runtime is tokio's.
- **Mocking is the last resort.** Prefer a real core type, a fake
  (in-memory implementation of the same trait), then a mock — in
  that order. A mock that re-implements the logic under test tests
  nothing. Framework surfaces are tested headlessly through the real
  router/handler (the oneshot route described in the
  `dev-rust-axum-work-on` skill), not against mocks of the framework.
- **No test touches the network, the clock, or the filesystem
  outside a temp dir** unless it is explicitly an integration test
  named and gated as such.
- **Coverage is a diagnostic, not a target.** Use it to find
  untested contract surface; never quote a coverage percentage as a
  quality gate (project quality-bar rule: measured ratios behind
  claims, falsifiers named).

## Checked procedure — add tests to an existing crate

1. Write the contract list first: every public behaviour, every
   rejection, every bound. The list is the suite's table of
   contents; a behaviour with no test is a named gap, not a
   surprise.
2. Validation half: one unit or integration test per behaviour,
   driving the public surface where one exists.
3. Adversarial half: for each behaviour, the inputs and orderings
   that would break it if the implementation were naive (§Rules).
4. Property tests for any parser, serializer, arithmetic on external
   values, or state machine — the classes where examples under-sample.
5. Run the full gate: `cargo test --locked` (all targets, all
   features the template pins), plus clippy per
   dev-rust-tiger-style-apply-tiger-style. Record the run: command, date, counts —
   the numbers a later claim will cite.

## Pitfalls / failure catalogue

- **Testing the mock** — assertions pass while the real dependency
  path is untested. Catch: §Rules mocking order; at least one
  integration test per external boundary.
- **Sleep-synchronised async tests** — flaky under load, green on a
  quiet machine. Catch: condition synchronisation or paused time.
- **Snapshot accepted unread** — `cargo insta accept` as a reflex
  turns the snapshot into a recording of current behaviour, right or
  wrong. Catch: snapshot diffs are reviewed in the change, like code.
- **Benchmark assertions in `cargo test`** — timing asserts flake
  and teach the suite to be ignored. Catch: benches measure and
  report; regressions are judged from recorded runs
  (hyperfine-benchmark / local-edge-llm-benchmark-* discipline).
- **Adversarial half quietly dropped** under deadline pressure.
  Catch: the contract list (step 1) names the adversarial cases
  before implementation starts; a missing half is visible in review.

## Gate list

- `cargo test --locked` green, with the run recorded (command, date,
  test counts by kind).
- Suite split check: adversarial tests are identifiable (names or
  module) and roughly half the suite.
- Theodolite: zero error diagnostics over the changed Rust files.
- Discoverability: `muse.skill_search` for "rust testing" returns
  `dev-rust-testing-write-tests`.

## Outputs

- Artefact: the test suite in the project shape — unit tests beside the code, integration tests against the public surface only, split half validation / half adversarial — landed in the crate the procedure names.
- Verification: the cargo test --locked run output quoted with its run artefact, showing both halves of the split; a gate number quoted without its run artefact is not a gate.
- Failure output: the failing gate's log excerpt and the named pitfall or failure-catalogue entry it matches, reported before any retry.

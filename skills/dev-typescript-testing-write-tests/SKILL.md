---
name: dev-typescript-testing-write-tests
description: >-
  Write TypeScript tests in the project shape: vitest by default
  (jest where the repo already runs it) for unit and integration
  tests, Playwright for browser end-to-end, behaviour asserted
  through public interfaces, and the project split of half
  validation and half adversarial cases for every behaviour.
  Covers layer choice, mocking only at boundaries you do not own,
  async and determinism discipline, and the vitest, Playwright
  and tsc gates. Use when writing, completing, or reviewing a
  TypeScript test suite. Trigger keywords: vitest, jest,
  Playwright, unit test, integration test, adversarial tests.
license: MIT
metadata:
  origin_lane: language-skills-programme-20261229
---

# TypeScript testing — vitest, jest, and Playwright, project split

One job: TypeScript tests that prove behaviour through public
interfaces and survive refactors — written in the ecosystem's real
idiom (vitest by default, jest where the repo already runs it,
Playwright for browser end-to-end), and split the project way:
half validation, half adversarial. This skill is the testing
method for TypeScript; `dev-typescript-tdd-drive-development`
governs when the tests are written test-first.

## Choosing the layer

- **Unit tests** — one module's contract: pure domain functions,
  validators, formatters. Fast, no I/O, no server.
- **Integration tests** — the seams where modules meet: API
  handlers against an in-process server (the framework's inject /
  test client) and a real test database, data modules against
  the real store engine in a throwaway schema. Mock only at
  boundaries you do not own (a third-party HTTP API, the clock,
  randomness); never mock your own domain.
- **End-to-end tests** — Playwright against the running app:
  the primary user flows only. E2E proves the stack composes;
  it is not where edge cases live — those belong at the unit and
  integration layers, where they run in milliseconds.

## Idiom

- **Runner:** vitest (`describe` / `it` / `expect`, `vi.fn`,
  `vi.spyOn`) unless the repo's jest setup is the standing
  idiom — then jest's equivalents, and no second runner is
  introduced. One runner per repo.
- **Shape:** Arrange-Act-Assert, one behaviour per test, names
  that state the contract (`rejects a note title over the
  length bound`, not `test 3`).
- **Assertions on behaviour:** outputs, state, status codes,
  and typed error codes — never on internal call counts or
  private structure. A test that breaks when internals are
  renamed but behaviour is unchanged is testing the mock.
- **Async discipline:** every promise awaited or explicitly
  asserted to reject (`await expect(p).rejects.toThrow(...)`);
  no test passes because its assertion never ran. Fake timers
  only with the clock as the subject; real timers otherwise.
- **Determinism:** seeded randomness, frozen clock where time
  matters, isolated test data per test (unique rows, temp
  directories), no order dependence — the suite passes under
  `--sequence.shuffle` / random order.
- **Fixtures:** small builders and factories over shared mutable
  fixtures; a fixture a test must defensively copy is a bug.

## The project split — half validation, half adversarial

For every behaviour under test, count the cases:

- **Validation half** proves the contract holds for legitimate
  inputs: the happy path, each documented variant, the exact
  boundary values that should pass.
- **Adversarial half** attacks it: empty, missing, and
  wrong-typed fields; values at a named bound and one past it
  (`TITLE_MAX`, `TITLE_MAX + 1`); malformed JSON and oversized
  payloads at the API boundary; duplicate and out-of-order
  submissions; the failure path of every external dependency
  (store down, upstream 500, timeout); prototype-polluting keys
  (`__proto__`, `constructor`) in parsed input; and rendered
  output checked for unescaped user content.

A suite that is all validation is half a suite and is reported
as such, with the missing adversarial classes named.

## Gate

- `pnpm exec vitest run` (or `pnpm exec jest`) green, with the
  validation/adversarial count for the behaviour under test
  stated in the report.
- `pnpm exec playwright test` green for the end-to-end paths
  in scope.
- `pnpm exec tsc --noEmit` clean — test files are TypeScript
  and type-check with the strict profile; `any` in a test is a
  finding, not a convenience.
- Coverage is read as a gap-finder (uncovered branches named),
  never quoted as a quality score.

## Pitfalls

- **Snapshot everything** — snapshots ratify whatever the code
  does today, bugs included. Catch: snapshots only for stable,
  reviewed serialised shapes; behaviour gets explicit assertions.
- **The un-awaited assertion** — an async test that cannot fail.
  Catch: await every promise; assert rejections explicitly.
- **Mocking your own code** — the suite passes while the real
  seam is broken. Catch: mocks only at boundaries you do not own.
- **Shared mutable fixtures** — order-dependent, flaky suites.
  Catch: per-test isolation, builders over shared state.
- **E2E for edge cases** — slow, flaky, and shallow. Catch:
  edges at unit/integration; E2E carries the primary flows.


---
name: dev-python-testing-write-tests
description: >-
  Write tests for Python code in pytest idiom: fixtures, parametrize,
  markers, tmp_path and monkeypatch, and Hypothesis property-based
  tests, in the estate split of half validation and half adversarial.
  Covers what a good Python test is (behaviour through a public
  interface, one behaviour per test, exception types asserted not
  message text), fixture scope discipline, mocking only at boundaries,
  and the bounded pytest gate commands. Use when writing, completing,
  or reviewing a Python test suite. Trigger keywords: pytest, fixtures,
  parametrize, hypothesis, property-based tests, Python test suite,
  adversarial tests, conftest.
license: MIT
compatibility: >
  Requires Python managed by uv with pytest and ruff; Hypothesis is added where a contract generalises into a property test. Suites run offline — external dependencies are simulated at their boundaries, never called live from a test.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# Python testing — write tests in pytest idiom

One job: a Python test suite that proves behaviour, in the estate
split — **half validation, half adversarial**. The validation half
proves each contract holds for legitimate inputs; the adversarial
half attacks it: boundary values, malformed input, hostile types,
and the failure path of every external dependency the code touches.
A suite that only covers the happy path is half a suite, and it is
reported as half done. This skill is the Python-idiom companion to
`dev-rust-testing-write-tests` and composes with
`dev-python-tdd-drive-development`, which owns the order tests are
written in; this skill owns their shape and coverage.

## Procedure

1. **Map the contracts before writing tests.** For each public
   function, method, or endpoint: its inputs and their bounds, its
   outputs, its typed exceptions, and the external dependencies it
   touches (filesystem, network, clock, database, environment).
   The map decides the test list; a test with no contract behind it
   is noise, and a contract with no test is a gap to name.
2. **Write the validation half.** One test per behaviour, named as a
   contract sentence (`test_empty_name_is_rejected`,
   `test_total_rounds_half_up_at_the_boundary`). Arrange-Act-Assert,
   one logical assertion per test. Assert on outputs, state, and
   exception *types* — `pytest.raises(TypedError)` and, where the
   error carries data, its attributes — never on message substrings,
   which pin wording instead of behaviour.
3. **Write the adversarial half.** For every behaviour: empty,
   zero, negative, maximum, and one-past-maximum inputs;
   `parametrize` the boundary set so each case is its own reported
   test. Malformed input: wrong types, `None` where a value is
   required, truncated or oversized payloads, unicode and encoding
   edges. Dependency failure: the file is missing, the request
   times out, the database refuses — simulated at the boundary,
   asserted as the typed error or the documented fallback.
4. **Add property tests where a rule generalises.** When a contract
   is a rule over a space of inputs (round-trips, ordering,
   invariants, idempotence, "never raises for valid input"), state
   it once with Hypothesis: `@given(...)` with strategies matched to
   the real input domain, `@settings` bounding examples and
   deadline, and `assume()` used sparingly — a strategy that needs
   heavy filtering is the wrong strategy. A failing example is
   shrunk by Hypothesis; the shrunk case is then pinned as an
   ordinary regression test as well.
5. **Mock only at boundaries.** Fakes and stubs stand in for
   external systems (an HTTP transport, a clock, a filesystem via
   `tmp_path`), never for the unit under test or its internal
   collaborators. `monkeypatch` is for environment and attribute
   seams, scoped to the test, never leaked through a session-scoped
   fixture. A test that asserts how many times an internal helper
   was called tests the implementation, not the contract — rewrite
   it against the observable result.

## pytest idiom

- **Layout:** `tests/` mirroring the package, `conftest.py` only as
  high as the fixtures it holds are shared — a fixture in the root
  conftest is visible everywhere, so most fixtures live in the test
  module or the nearest conftest.
- **Fixture scope discipline:** function scope by default. Broader
  scopes (`module`, `session`) only for genuinely immutable or
  expensive setup, and never for mutable state — a session-scoped
  mutable fixture is cross-test contamination with a schedule.
- **Parametrize with ids:** `@pytest.mark.parametrize(..., ids=...)`
  so a failing boundary case names itself in the report.
- **Real filesystem over fake:** `tmp_path` gives a real directory
  per test; reach for an in-memory fake only when the real one
  cannot express the failure (permissions, full disk).
- **Async code:** `pytest-asyncio` (or `anyio`) with the mode stated
  in configuration, one event loop policy for the suite — never a
  hand-rolled `asyncio.run` per test mixed with the plugin.
- **Markers:** slow and integration tests carry markers and are
  selectable (`-m "not slow"`); the default run is the fast,
  hermetic suite — no network, no wall-clock sleeps, no dependence
  on test order (`pytest -p no:randomly` passing is not a licence
  to depend on order; run with random ordering in the gate when the
  plugin is present).

## Dynamic tool loading

Minimal default surface: `uv`, `pytest`, `ruff`. Loads on stated
conditions only: Hypothesis when step 4's generalising rule exists;
`pytest-asyncio`/`anyio` when the code under test is async; a
coverage tool only when a coverage floor is being audited, reported
as a floor check, never as the suite's purpose.

## Gate

- `uv run pytest -q` — the whole suite passes.
- `uv run pytest --collect-only -q` — the collected count is
  reported with the result; a shrinking count is a finding, not a
  cleanup.
- The split is counted and stated: validation tests vs adversarial
  tests, per behaviour area. A claim of "tested" without the split
  count is unverified.
- `uv run ruff check tests/` — the suite itself is clean; tests are
  code and carry the same Tiger Style bar
  (`dev-python-tiger-style-apply-tiger-style`).

## Pitfalls

- **Asserting message text** — the test breaks on a wording fix and
  passes on a behaviour break that keeps the wording. Catch: assert
  the exception type and its data.
- **The mock is the test** — assertions on internal call counts pass
  while the behaviour is wrong. Catch: mock only at boundaries,
  assert on observable results.
- **Shared mutable fixtures** — tests pass in file order and fail
  shuffled. Catch: function scope, fresh state per test.
- **`time.sleep` for async or timing behaviour** — slow and flaky.
  Catch: inject a clock or await the actual condition.
- **Hypothesis as fuzz theatre** — a strategy over the wrong domain
  proves a rule nobody relies on. Catch: strategies matched to the
  real input domain; pin shrunk failures as regressions.
- **Coverage as the target** — 100% line coverage with no
  adversarial half is a well-lit empty room. Catch: the split count
  in the gate, not the percentage, carries the claim.

## Guardrails

- Preconditions: a Python module, endpoint or existing suite whose contracts can be mapped: inputs and bounds, outputs, typed exceptions, external dependencies
- Forbidden: asserting message text instead of exception types and carried data; mocking the module's internals instead of its boundaries; shared mutable fixtures; time.sleep for timing behaviour; calling a live external service from a test
- Stop conditions: a contract cannot be mapped from the code or its brief — the gap is named and the suite is reported against the contracts that could be mapped, never padded with contract-free tests
- Owner-escalation acts: a failing adversarial test that appears to mis-state the contract — surfaced as a deliberate contract change for a decision, never loosened to make the suite green

## Outputs

- Artefacts: the pytest suite in both halves — validation and adversarial — with property tests where a rule generalises, and the gate report
- Homes: the project's tests/ tree; fixtures function-scoped with fresh state per test
- Formats: one behaviour per test with contract-stating names; boundary sets parametrized with ids; Hypothesis strategies matched to the real input domain, shrunk failures pinned as plain regression tests
- Verification: uv run pytest -q passes, uv run pytest --collect-only -q gives the collected count, the validation/adversarial split is counted and stated, and uv run ruff check tests/ is clean
- Failure output: a shrinking collected count or a missing adversarial half is reported as a finding — the suite is stated as half done, not as tested

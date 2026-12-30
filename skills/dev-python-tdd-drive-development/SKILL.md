---
name: dev-python-tdd-drive-development
description: >-
  Drive Python development test-first in pytest idiom: a failing test
  is written before the production code that makes it pass, the
  production change is the smallest one that turns that test green,
  and refactoring happens only under a green suite. Covers the
  red-green-refactor cycle from dev-tdd-run expressed in Python
  (pytest test functions, parametrize for boundary sets, fixtures kept
  minimal, exception types asserted with pytest.raises), the project
  half-validation / half-adversarial split, and the bounded pytest
  gate commands that prove a cycle is done. Use when implementing,
  bug-fixing, or refactoring Python and the work should be led by
  tests. Trigger keywords: TDD, red-green-refactor, failing test
  first, test-led Python, pytest TDD, regression test.
license: MIT
metadata:
  origin_lane: language-skills-programme-20261229
---

# Python TDD — test-first development, project shape

One job: no production Python in this project lands ahead of the
pytest test that specifies it. This skill adapts the agnostic loop
of `dev-tdd-run` into Python idiom — it does not rproject that skill:
the loop's rules (tests at pre-agreed seams, behaviour through a
public interface, vertical tracer-bullet slices) come from there.
What lives here is how the loop runs in Python: where the tests sit,
how RED is observed with pytest, and which gate commands prove a
cycle happened. Tiger Style
(`dev-python-tiger-style-apply-tiger-style`) decides what the code
must guarantee; the project split (half validation, half adversarial)
decides what the tests must attack; suite shape and coverage belong
to `dev-python-testing-write-tests`.

## The cycle

1. **RED — one failing test, failing for the right reason.** Write a
   single test naming the next behaviour: the smallest observable
   contract increment (one input class, one exception type, one
   boundary). Run it — `uv run pytest -q tests/test_<area>.py::<test>`
   — and read the failure: an `ImportError`/`AttributeError` naming
   the missing item, or an assertion failure on the behaviour itself.
   A test that fails because a fixture is broken, or that passes
   immediately, is not a RED — fix the test first.
2. **GREEN — the minimum production change.** Write only the code
   that turns that test green. No speculative generality, no
   neighbouring cleanup, no second behaviour. Hard-coding a return
   value to pass is a smell that the test is too weak, not a
   shortcut: strengthen the test (a second case, a boundary case)
   rather than generalising blind.
3. **REFACTOR — cleanup under green.** With the whole suite passing,
   remove duplication, name the bounds, apply Tiger Style (explicit
   contracts, bounded work, typed exceptions). Re-run the suite after
   each refactor step; a red suite during refactor means the step
   changed behaviour — revert the step, not the test.
4. **Repeat at the next behaviour.** One cycle per behaviour
   increment. A bug fix starts the same way: first a test that
   reproduces the bug and fails (investigate-and-reproduce first —
   the reproduction IS the RED), then the fix. Gate numbers or it
   didn't happen: a cycle whose RED was never observed is reported
   as unverified, not as TDD.

## pytest idiom for the cycle

- **Placement:** tests under `tests/`, mirroring the package, one
  test module per area under change. The test being written is run
  by node id during the cycle; the full suite is the landing gate.
- **Shape:** one behaviour per test function, names that state the
  contract (`test_rejects_empty_name`,
  `test_overflow_raises_out_of_range`). Plain `assert` statements —
  pytest's rewriting shows the values; assertion helpers that hide
  the compared values defeat that.
- **Exceptions are values:** `with pytest.raises(OutOfRange):` —
  assert the typed exception (and its attributes where it carries
  data), never a `match=` on message wording as the primary check;
  the test pins the type, the surface owns the wording.
- **Parametrize is for sets, not for the first case.** The RED test
  is a single named case. Once GREEN, a boundary set (empty, max,
  max+1) is folded into `@pytest.mark.parametrize` with ids — each
  parameter set is still its own reported test, so the RED of a new
  boundary is observable before its GREEN.
- **Fixtures stay minimal during the cycle.** A fixture is earned
  when the third test needs the same setup; before that, setup lives
  in the test. Fixture discipline (scope, placement) follows
  `dev-python-testing-write-tests`.
- **The project split:** for every behaviour, the validation half
  proves the contract for legitimate inputs; the adversarial half
  attacks it — boundary values, malformed input, wrong types, and
  the failure path of every external dependency the code touches.
  A cycle that only adds validation tests is half done.

## Dynamic tool loading

Minimal default surface: `uv`, `pytest`, `ruff`. Loads on stated
conditions only: Hypothesis when a behaviour is a rule over an
input space (via `dev-python-testing-write-tests`);
`pytest-asyncio`/`anyio` when the code under change is async.

## Gate

- Per cycle: `uv run pytest -q tests/test_<area>.py::<test>` shows
  the RED failure before the production change and the GREEN pass
  after it — both observed, not assumed.
- Per landing: full `uv run pytest -q` for the project, the
  collected count and the validation/adversarial split stated, plus
  `uv run ruff check .` clean under Tiger Style review.

## Pitfalls

- **Production code first, test retrofitted** — the retrofitted test
  ratifies whatever the code happens to do, including its bugs.
  Catch: the RED observation in the gate; a test never seen failing
  proves nothing.
- **A cycle that swallows a refactor** — behaviour change and
  cleanup in one step make a red suite un-diagnosable. Catch:
  refactor only under green, one step at a time.
- **Testing the mock instead of the contract** — assertions on
  internal call counts pass while the behaviour is wrong. Catch:
  assert on outputs, state, and exception types.
- **Deleting or weakening a failing test to land** — never. A test
  that contradicts the intended contract is a design question to
  surface, not an obstacle to remove.
- **Parametrize first** — a ten-case table written before any case
  passes hides which behaviour is missing. Catch: one named case
  RED first; the table is a refactor of the test set under green.

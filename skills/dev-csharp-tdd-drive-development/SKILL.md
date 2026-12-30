---
name: dev-csharp-tdd-drive-development
description: >-
  Drive C# development test-first in dotnet idiom: one failing
  xUnit or NUnit test is written before the production code that
  passes it, the RED failure is observed via a filtered dotnet test
  run, the GREEN change is the minimum that passes, and refactoring
  happens only under a green suite. Adapts dev-tdd-run's loop to C#,
  carrying the project half-validation / half-adversarial split and
  bounded build/test gates. Use when implementing, bug-fixing, or
  refactoring C# and the work should be led by tests. Trigger
  keywords: TDD, red-green-refactor, failing test first, dotnet test,
  xUnit, NUnit.
license: MIT
metadata:
  origin_lane: language-skills-programme-20261229
---

# C# TDD — test-first development, dotnet idiom

One job: no production C# in this project lands ahead of the test
that specifies it. This skill adapts the agnostic loop of
`dev-tdd-run` — red → green at pre-agreed seams, boundary-only
mocking, vertical tracer-bullet slices — into C# idiom; it does not
rproject that skill, and where the two disagree on method, `dev-tdd-run`
governs and this skill governs the C# mechanics. Tiger Style
(`dev-csharp-tiger-style-apply-tiger-style`) decides what the code must guarantee;
the project split — half validation, half adversarial — decides what
the tests must attack. Test-writing craft itself lives in
`dev-csharp-testing-write-tests`.

## The cycle

1. **RED — one failing test, failing for the right reason.** Write a
   single test at an agreed seam naming the next behaviour: the
   smallest observable contract increment (one input class, one typed
   error, one boundary). Run it filtered and read the failure: a
   compile error naming the missing member, or an assertion failure
   on the behaviour itself. A test that fails because the harness is
   broken, or that passes immediately, is not a RED — fix the test
   first.
2. **GREEN — the minimum production change.** Only the code that
   turns that test green. No speculative generality, no neighbouring
   cleanup, no second behaviour. Hard-coding a return to pass is a
   smell that the test is too weak: strengthen the test (a second
   case, a boundary row) rather than generalising blind.
3. **REFACTOR — cleanup under green, as its own named step.** With
   the whole suite passing, remove duplication, name the bounds,
   apply Tiger Style (explicit contracts, bounded work, precise
   exceptions). Re-run the suite after each step; a red suite during
   refactor means the step changed behaviour — revert the step, not
   the test.
4. **Repeat at the next behaviour.** One cycle per increment. A bug
   fix starts the same way: first a test that reproduces the bug and
   fails — investigate-and-reproduce first; the reproduction IS the
   RED — then the fix.

## C# idiom for the cycle

- **Framework**: the solution's one framework (xUnit default, NUnit
  where established); the cycle's test goes in the mirrored
  `*.Tests` project, one behaviour per method, contract-stating
  names (`RejectsEmptyName`, `OverflowIsTypedErrorNotSilentWrap`).
- **Filtered runs are the cycle's instrument**:
  `dotnet test --filter "FullyQualifiedName~<TestName>"` shows the
  one test's RED, then its GREEN, without running the world. The
  full-suite run is the landing gate, not the cycle's loop.
- **Assertions** on values, state, and typed exceptions
  (`Assert.ThrowsAsync<T>` / `ThrowAsync<T>`), never message
  substrings; expected values from an independent source of truth,
  never recomputed as the code computes them.
- **Seams in C#** are public interfaces and types: constructor
  injection makes a seam mockable; doubles appear at system
  boundaries only (external APIs, `TimeProvider`, randomness) —
  never for the project's own collaborators.
- **The project split, per behaviour**: the validation case proves
  the contract for legitimate inputs; the adversarial case attacks
  it — empty, max, max+1, malformed input, wrong state or order,
  the failure path of each dependency. A cycle that adds only the
  validation case is half done, and the adversarial counterpart is
  owed before the work is called done.

## Dynamic tool loading

Default surface: `dotnet test` (filtered and full) and the Roslyn
language server for diagnostics between steps. Load coverlet only
for a coverage check at landing; load debugging (`netcoredbg`)
only when a RED failure cannot be read from its output.

## Gate

- Per cycle: the filtered `dotnet test` run shows the RED failure
  before the production change and the GREEN pass after it — both
  observed, not assumed. Gate numbers or it didn't happen.
- Per landing: full `dotnet test` for the solution plus
  `dotnet build --locked-mode` warning-free under the house policy
  (nullable enabled, warnings as errors in CI), reviewed under C#
  Tiger Style.
- The run record names: each cycle's test, its RED and GREEN
  observations, any post-green refactor step, and the final suite
  counts with the validation/adversarial split.

## Pitfalls

- **Production code first, test retrofitted** — the retrofitted test
  ratifies whatever the code does, including its bugs; a test never
  seen failing proves nothing. Catch: the RED observation in the
  gate.
- **Horizontal slicing** — all tests first, then all implementation.
  Catch: vertical slices, one test → one implementation → repeat.
- **A cycle that swallows a refactor** — behaviour change and cleanup
  in one step make a red suite un-diagnosable. Catch: refactor only
  under green, named as its own step.
- **Testing the double instead of the contract** — assertions on
  substitute call counts pass while behaviour is wrong. Catch:
  assert on outputs, state, and typed exceptions.
- **Deleting or weakening a failing test to land** — never. A test
  that contradicts the intended contract is a design question to
  surface, not an obstacle to remove.


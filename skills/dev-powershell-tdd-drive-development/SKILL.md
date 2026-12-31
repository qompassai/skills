---
name: dev-powershell-tdd-drive-development
description: >-
  Drive PowerShell development test-first in Pester idiom: the
  dev-tdd-run red-green loop adapted to modules and scripts — one
  failing It written before the function that passes it, the RED
  failure observed with a filtered Invoke-Pester run, the minimum
  GREEN change, and refactoring only under a green suite. Covers
  seams in PowerShell (exported functions, mocked boundary cmdlets),
  the estate half-validation / half-adversarial split, and bug fixes
  that start as a failing reproduction test. Use when implementing,
  fixing, or refactoring PowerShell and the work should be led by
  tests. Trigger keywords: PowerShell TDD, Pester test-first,
  red-green-refactor, failing test first, Invoke-Pester.
license: MIT
compatibility: >
  Requires PowerShell with Pester 5 (Invoke-Pester with filtered runs for the RED observation) and a module or script tree whose seams — exported functions, mocked boundary cmdlets — can be agreed before tests are written. The agnostic loop is dev-tdd-run; test craft follows dev-powershell-testing-write-tests.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# PowerShell TDD — dev-tdd-run's loop, in Pester idiom

One job: no production PowerShell in this estate lands ahead of the
Pester test that specifies it. This skill is `dev-tdd-run` — the
agnostic loop: red before green, one vertical slice at a time, seams
agreed and recorded before tests are written against them, mocking at
boundaries only — expressed in PowerShell's own idiom. Where the two
disagree on PowerShell specifics, this skill governs; on the loop
itself, `dev-tdd-run` governs. Test craft (structure, assertions,
TestDrive) follows `dev-powershell-testing-write-tests`; the code
standard is `dev-powershell-tiger-style-apply-tiger-style`.

## The cycle

1. **RED — one failing `It`, failing for the right reason.** Write a
   single test naming the next behaviour: the smallest observable
   contract increment (one parameter class, one error case, one
   boundary). Run it filtered —
   `Invoke-Pester -Path ./Tests -FullNameFilter '*rejects an empty
   device id*'` — and read the failure: "command not found" naming
   the missing function, or an assertion failure on the behaviour
   itself. A test that fails because the harness is broken (module
   won't import, a mock is mis-shaped), or that passes immediately,
   is not a RED — fix the test first.
2. **GREEN — the minimum production change.** Write only the function
   code that turns that test green: the advanced-function skeleton
   with its validation attributes and throwing guards, no speculative
   parameters, no neighbouring cleanup. Hard-coding a return to pass
   is a smell that the test is too weak — strengthen the test (a
   second case, the boundary case) rather than generalising blind.
3. **REFACTOR — a named step, under green only.** With the whole
   suite passing, clean up: extract the Private helper, name the
   bound constants, apply Tiger Style. Re-run the full suite after
   each refactor step; a red suite mid-refactor means the step
   changed behaviour — revert the step, not the test.
4. **Repeat at the next behaviour.** One cycle per increment. A bug
   fix starts the same way: investigate-and-reproduce first — the
   reproduction test IS the RED — then the fix, then the adversarial
   cases the bug exposed.

## PowerShell seams and idiom

- **Seams** are the exported functions (the Public surface) and, for
  a Data function, its mocked boundary. The brief or design record
  names the seams under test before the first cycle, per `dev-tdd-run`.
- **Placement:** tests in `Tests/<Unit>.Tests.ps1` mirroring the
  source; the function under construction lives in Public/ or
  Private/ from its first GREEN — no scratch `.ps1` that later gets
  "promoted".
- **Mocks** replace only what is outside the unit: the data-access
  function when testing a Public cmdlet, the native wrapper, the
  clock. Never mock the function being written — a GREEN earned
  against its own mock is fiction.
- **Assertions** state the contract: objects and properties via
  `Should -BeExactly` / `-HaveCount`, contract violations via
  `Should -Throw`. Expected values are literals or worked examples,
  never recomputed the way the code computes them.
- **The estate split, per cycle:** a validation test owes its
  adversarial counterpart before the behaviour is called done —
  `$null` / `''` / `@()` as distinct cases, the named limit at and
  past, the boundary mocked to fail. A cycle that lands only the
  validation half is half a cycle.

## Dynamic tool loading

Default surface: `pwsh` with Pester 5. Load on stated condition
only: PSScriptAnalyzer when the landing gate runs (it always runs
before a landing is claimed); nothing else.

## Gate

- Per cycle: the filtered `Invoke-Pester` run shows the RED failure
  before the production change and the GREEN pass after it — both
  observed, not assumed. Gate numbers or it didn't happen: report
  the run's counts.
- Per landing: full `Invoke-Pester -Path ./Tests` green (total /
  passed / failed reported), the validation/adversarial split
  roughly equal, and `Invoke-ScriptAnalyzer` at zero findings under
  Tiger Style review.
- A cycle record names any post-green refactor step, per
  `dev-tdd-run`'s completion rule.

## Pitfalls

- **Function first, test retrofitted** — the retrofitted test
  ratifies whatever the code does, including its bugs. Catch: the
  RED observation in the gate; a test never seen failing proves
  nothing.
- **Horizontal slicing** — writing the whole `.Tests.ps1` file up
  front, then the module. Bulk tests verify imagined behaviour.
  Catch: one `It`, one function increment, repeat.
- **GREEN by mock** — mocking the boundary so loosely the test
  passes against behaviour that does not exist (mock drift). Catch:
  mock shapes come from a recorded response or the dependency's
  documented contract.
- **Deleting or loosening a failing test to land** — never. A test
  contradicting the intended contract is a design question to
  surface, not an obstacle to remove.

## Guardrails

- Preconditions: a behaviour or bug to land, Pester 5 available, and the seams agreed and recorded before tests are written against them
- Forbidden: writing production PowerShell ahead of its It; deleting or weakening a failing test to land; refactoring on a red suite; mocking anywhere but the boundary cmdlets
- Stop conditions: the RED failure cannot be observed with a filtered Invoke-Pester run, or fails for a harness reason — the cycle is unverified, never reported as TDD
- Owner-escalation acts: a test that contradicts the intended contract — a design question surfaced to the Owner, not an obstacle to remove

## Outputs

- Artefacts: the new or fixed function, its Pester test, and the cycle's RED/GREEN record
- Homes: tests beside the module under work, in its Tests/ tree; production code in the same change
- Formats: one failing It per cycle written before the function that passes it; the minimum GREEN change; the estate half-validation / half-adversarial split across the suite
- Verification: the RED failure observed for the right reason, then the full Invoke-Pester run green with counts reported
- Failure output: the failing test and its observed failure, reported as the cycle's state — nothing lands on a suite made green by removal

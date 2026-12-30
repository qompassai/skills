---
name: dev-powershell-testing-write-tests
description: >-
  Write Pester tests for PowerShell in the project idiom:
  Describe/Context/It structure, BeforeAll setup, Should assertions on
  pipeline objects and error records, Mock and InModuleScope for
  module-internal seams, TestDrive for filesystem cases, and
  data-driven -ForEach cases. Carries the project test split — half
  validation, half adversarial — applied to cmdlets and scripts:
  parameter validation, $null/empty/boundary inputs, native exit-code
  failures, and mocked boundary failures. Use when writing or
  reviewing tests for a PowerShell module, script, or cmdlet, or when
  a suite is all happy-path. Trigger keywords: Pester, Describe, It,
  Should, Mock, InModuleScope, TestDrive, Invoke-Pester.
license: MIT
metadata:
  origin_lane: language-skills-programme-20261229
---

# PowerShell testing — Pester, project shape

One job: a PowerShell test suite in this project proves the contract
twice — once that it holds for legitimate input, once that it refuses
or survives illegitimate input. Pester 5 is the framework; the project
split (half validation, half adversarial, by count of intent) is the
discipline. The code under test follows
`dev-powershell-tiger-style-apply-tiger-style`; this skill governs
only the tests.

## Structure

- One test file per unit, mirroring the source layout:
  `Get-DeviceRecord.ps1` → `Get-DeviceRecord.Tests.ps1`, discovered
  by `Invoke-Pester` with no custom runner.
- `Describe` names the unit, `Context` names the condition class
  (valid input / invalid input / boundary failure), `It` names one
  behaviour as a specification sentence: "rejects an empty device id",
  "returns no objects when the API page is empty". One behaviour, one
  logical assertion per `It`.
- Setup in `BeforeAll` (imports, fixtures, mocks shared by the file);
  per-case variation through `-ForEach` / `-TestCases` hashtables, not
  copy-pasted `It` blocks. Expected values are literals or worked
  examples from an independent source of truth — never recomputed the
  way the code computes them (a tautological test passes by
  construction and proves nothing).

## Pester idiom

- **Assert on objects and errors, not text.** `Should -Be`,
  `-BeExactly`, `-HaveCount`, `-Match` on property values; a thrown
  contract violation is asserted with `Should -Throw` and, where the
  error id is part of the contract, `-ExpectedMessage` or the error
  record's `FullyQualifiedErrorId` — never a scrape of formatted
  output.
- **Mock at boundaries only.** `Mock` the data-access function, the
  native command wrapper, the clock — the seams where the unit meets
  something external. Never mock the module's own internal functions
  to make a test pass; that tests the mock. A mock's behaviour comes
  from a recorded response or the dependency's documented shape, not
  from what would make the assertion green (mock drift).
- **`InModuleScope`** is for reaching module-internal state a test
  legitimately needs (a Private function's contract); prefer testing
  through the exported surface whenever the behaviour is observable
  there.
- **`TestDrive:`** for every filesystem case — files the test creates
  live and die inside it; tests never write to real paths, and a test
  that depends on machine state (a real profile, a real tenant) is a
  defect, not a test.
- **Determinism:** no network, no real credentials, no sleeps as
  synchronisation, no dependence on hashtable enumeration order —
  sort before comparing serialized output.

## The project split, in Pester terms

For every behaviour under test, two halves:

- **Validation half** — the contract holds: valid parameters produce
  the specified objects; pipeline input is accepted where the contract
  promises it; `-WhatIf` on a state-changing function changes nothing
  and reports what it would do.
- **Adversarial half** — the contract defends itself:
  `$null`, `''`, and `@()` kept distinct (each gets its own case);
  boundary values at a named limit and one past it; malformed ids and
  wrong-type input rejected by the validation attributes or a throwing
  guard; a mocked boundary that returns an error status, an empty
  page, or garbage; a native command exiting non-zero; a missing file
  under `-LiteralPath` handling. A suite whose `Context` blocks are
  all happy-path is half a suite — report it as such.

## Dynamic tool loading

Default surface: `pwsh` with Pester 5. Load on stated condition only:
PSScriptAnalyzer when the task also gates style; a coverage tool
(Pester's built-in code coverage) when the brief names a coverage
gate. Nothing else.

## Gate

- `Invoke-Pester -Path ./Tests` — all tests pass; the run's counts
  are reported (total / passed / failed), never just "green".
- Split check: validation vs adversarial `It` counts are roughly
  equal by intent; an all-validation suite fails this gate even when
  every test passes.
- Hermetic check: the suite passes under `pwsh -NoProfile` with the
  network unavailable and no real credentials present.
- `Invoke-ScriptAnalyzer` on the test files themselves — zero
  findings; tests are code.

## Pitfalls

- **Asserting on formatted output** — `Format-Table` text changes
  with width and culture; the test breaks on a refactor that changed
  no behaviour. Catch: assert on objects and properties.
- **Mocking the unit's own internals** — the test verifies call
  counts on a mock of the function next door. Catch: mock boundaries
  only; assert on outputs and state.
- **`$null` blindness** — one "empty input" case that passes `@()`
  and claims the `$null` and `''` cases too. Catch: the three are
  distinct inputs with distinct cases.
- **The live-tenant test** — a test that only passes on one machine
  or against a real API. Catch: the hermetic gate; mock the boundary
  from a recorded response.
- **Weakening a red test to land** — never. A failing test that
  contradicts the intended contract is a design question to surface,
  not an obstacle to remove.

---
name: dev-typescript-tdd-drive-development
description: >-
  Drive TypeScript development test-first: dev-tdd-run's loop
  in TypeScript idiom — one failing vitest test written before
  the production code, its RED failure observed, the minimum
  change that turns it green, and refactoring only under a green
  suite, with strict tsc and biome in every gate and the project
  half-validation / half-adversarial split. Covers vitest and
  jest placement, typed assertions, async discipline, and
  bug-fix-as-reproduction-first. Use when implementing,
  bug-fixing, or refactoring TypeScript test-first. Trigger
  keywords: TDD, red-green-refactor, failing test first, vitest,
  test-led, regression test.
license: MIT
metadata:
  origin_lane: language-skills-programme-20261229
---

# TypeScript TDD — dev-tdd-run's loop in TypeScript idiom

One job: no production TypeScript in this project lands ahead of
the test that specifies it. The method is `dev-tdd-run`'s loop —
failing test first, observed RED, minimum GREEN, refactor under
green — rendered here in TypeScript idiom: vitest as the runner
(jest where the repo already runs it), strict type-checking as
part of every gate, and the project split (half validation, half
adversarial) deciding what the tests attack. Tiger Style
(`dev-typescript-tiger-style-apply-tiger-style`) decides what
the code must guarantee; this skill decides the order it is
written in.

## The cycle

1. **RED — one failing vitest test, failing for the right
   reason.** Write a single test naming the next behaviour: the
   smallest observable contract increment (one input class, one
   error code, one boundary). Run it —
   `pnpm exec vitest run <file> -t <test-name>` — and read the
   failure: an assertion failure on the behaviour itself, or a
   type/compile error naming the missing item. A test that fails
   because the harness is broken, or that passes immediately,
   is not a RED — fix the test first.
2. **GREEN — the minimum production change.** Only the code
   that turns that test green. No speculative generality, no
   neighbouring cleanup, no second behaviour. Hard-coding a
   return to pass is a smell that the test is too weak:
   strengthen the test (a second case, a boundary case) rather
   than generalising blind.
3. **REFACTOR — cleanup under green.** With the whole suite
   passing, remove duplication, name the bounds (`*_MAX`), and
   apply Tiger Style (explicit contracts, typed errors, bounded
   async work). Re-run the suite after each step; a red suite
   during refactor means the step changed behaviour — revert
   the step, not the test.
4. **Repeat at the next behaviour.** One cycle per increment.
   A bug fix starts the same way: first a test that reproduces
   the bug and fails — investigate-and-reproduce first; the
   reproduction IS the RED — then the fix.

## TypeScript idiom for the tests

- **Placement:** unit tests beside the module
  (`foo.ts` / `foo.test.ts`) or under the repo's standing test
  directory — follow the repo, never both. API-level cycles run
  through the framework's in-process test client against a real
  test store.
- **Shape:** Arrange-Act-Assert, one behaviour per `it`, names
  that state the contract (`rejects a title over the bound`).
- **Types are part of the contract:** the test file type-checks
  under the strict profile; an expected type error is asserted
  with the repo's type-test idiom (`expectTypeOf` or a
  `// @ts-expect-error` with a reason), never by casting to
  `any`. Runtime behaviour is asserted on outputs, status
  codes, and typed error codes — not message substrings, not
  internal call counts.
- **Async discipline:** every promise awaited; rejections
  asserted with `await expect(p).rejects...`. An un-awaited
  assertion is a test that cannot fail, and it is not a RED.
- **The project split:** for every behaviour, the validation
  half proves the contract for legitimate inputs; the
  adversarial half attacks it — empty and wrong-typed input,
  values at a named bound and one past it, malformed payloads,
  and the failure path of every dependency the code touches.
  A cycle that only adds validation tests is half done.
- **Bounds are tested, not trusted:** a named limit gets a
  test at the limit and one past it.

## Gate

- Per cycle: `pnpm exec vitest run <file> -t <test-name>` shows
  the RED failure before the production change and the GREEN
  pass after it — both observed, not assumed.
- Per landing: `pnpm exec vitest run` green for the whole
  suite, `pnpm exec tsc --noEmit` clean under the strict
  profile, and `pnpm exec biome check .` clean.
- Gate numbers are reported from the runs that produced them.

## Pitfalls

- **Production code first, test retrofitted** — the retrofitted
  test ratifies whatever the code does, bugs included. Catch:
  the RED observation in the gate; a test never seen failing
  proves nothing.
- **A cycle that swallows a refactor** — behaviour change and
  cleanup in one step make a red suite un-diagnosable. Catch:
  refactor only under green, one step at a time.
- **Testing the mock instead of the contract** — assertions on
  `vi.fn` call counts pass while the behaviour is wrong.
  Catch: assert on outputs, state, and error codes.
- **Deleting or weakening a failing test to land** — never.
  A test that contradicts the intended contract is a design
  question to surface, not an obstacle to remove.


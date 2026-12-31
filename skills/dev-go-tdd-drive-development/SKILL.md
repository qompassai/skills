---
name: dev-go-tdd-drive-development
description: >-
  Drive Go development test-first in the go test idiom: one
  failing table case or test function written before the code
  that passes it, the RED observed via go test -run, the minimum
  GREEN change, and refactoring only under a green suite. Adapts
  the estate dev-tdd-run loop — vertical tracer-bullet slices,
  seams agreed in the brief, half validation / half adversarial —
  to Go: subtests, errors.Is assertions, httptest seams, fuzz
  seeds grown from adversarial cases. Use when implementing,
  bug-fixing, or refactoring Go and the work should be led by
  tests rather than retrofitted with them. Trigger keywords:
  Go TDD, red-green-refactor Go, failing test first, go test
  -run, test-led Go.
license: MIT
compatibility: >
  Requires the Go toolchain at the version the project's go.mod declares, with module downloads pinned by go.mod/go.sum (never @latest for a shipped dependency), and gofmt/go vet available. Gate commands run locally and bounded; no artefact is claimed from a build that was not run.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# Go TDD — the estate loop in go test idiom

One job: no production Go lands ahead of the test that specifies
it. The method is `dev-tdd-run`'s — red before green, one
vertical tracer-bullet slice at a time, seams agreed and written
in the brief before tests are written against them, refactoring
a named post-green step. This skill is that loop expressed in Go
idiom; where the two disagree on method, `dev-tdd-run` governs,
and on code standard `dev-go-tiger-style-apply-tiger-style`
governs. Test shape details live in `dev-go-testing-write-tests`.

## The cycle

1. **RED — one failing test, failing for the right reason.**
   Write the single test (or single new table case) naming the
   next behaviour: the smallest observable contract increment —
   one input class, one error, one boundary. Run it scoped:
   `go test -run '^TestName$' ./internal/<pkg>/` (add
   `-run '^TestName$/case_name$'` for one subtest) and read the
   failure: a compile error naming the missing item, or an
   assertion failure on the behaviour. A test that fails on a
   broken harness, or passes immediately, is not a RED — fix the
   test first.
2. **GREEN — the minimum production change.** Only the code that
   turns that test green. No speculative generality, no
   neighbouring cleanup, no second behaviour. If hard-coding a
   return would pass, the test is too weak — strengthen it (a
   second case, the boundary case) instead of generalising blind.
3. **REFACTOR — cleanup under green.** With
   `go test ./... -count=1` passing, remove duplication, name
   the bounds, apply Tiger Style. Re-run after each step; a red
   suite during refactor means the step changed behaviour —
   revert the step, not the test.
4. **Repeat at the next behaviour.** One cycle per increment.
   A bug fix starts identically: first a test that reproduces
   the bug and fails — investigate-and-reproduce first, the
   reproduction IS the RED — then the fix.

## Go idiom for the cycle

- **Slices are vertical:** one seam, one test, one minimal
  implementation. Never write all the table cases first and the
  code after (horizontal slicing — the cases would specify
  imagined behaviour).
- **Seams in Go:** the public function, the handler through
  `httptest` against the real router, the store against a real
  instance. Tests verify behaviour through the seam, never
  internals: no assertions on a fake's call counts, no reaching
  for unexported state where the seam can observe the result.
- **Errors are values:** assert with `errors.Is`/`errors.As` on
  the sentinel/typed error the contract names — the test pins
  the error, the surface owns the wording. Never assert on
  message substrings.
- **The estate split:** each behaviour's cycle owes both halves.
  The validation case proves the contract for legitimate inputs;
  the adversarial case attacks it — empty, at-limit, past-limit,
  malformed, dependency failure, cancelled context. A cycle that
  lands only validation is half done. Adversarial cases double
  as fuzz seeds (`f.Add`) when the surface parses untrusted
  input; that growth belongs to the testing skill's shape.
- **Concurrency behaviour is test-first too:** a worker or
  shared-state behaviour starts with a test run under
  `go test -race`; the race detector's silence is part of GREEN.
- **Determinism:** no sleeps to synchronise, no dependence on
  goroutine scheduling or map order — the RED and GREEN
  observations must mean the same thing on every run.

## Gate

- Per cycle: the scoped `go test -run ...` shows the RED failure
  before the production change and the GREEN pass after — both
  observed, not assumed. Gate numbers or it didn't happen.
- Per landing: `go test ./... -count=1` (uncached) for the
  module, `go test -race ./...` where concurrency is touched,
  `go vet ./...` clean, `gofmt -l .` empty.

## Pitfalls

- **Production code first, test retrofitted.** The retrofitted
  test ratifies whatever the code does, bugs included; a test
  never seen failing proves nothing. Catch: the gate's RED
  observation.
- **Whole table up front.** Twenty cases written before any code
  is horizontal slicing. Catch: one case per cycle; the table
  grows by cycles.
- **A cycle that swallows a refactor.** Behaviour change plus
  cleanup in one step makes red un-diagnosable. Catch: refactor
  only under green, as its own named step.
- **Deleting or weakening a failing test to land.** Never. A
  test contradicting the intended contract is a design question
  to surface, not an obstacle to remove.
- **Cached green.** `go test` serving a cached pass hides the
  current state. Catch: `-count=1` at every landing gate.

## Guardrails

- Preconditions: the seam and the slice are agreed and written in the brief before the test is written against them — one vertical tracer-bullet slice at a time.
- Forbidden: production code written before its test, with the test retrofitted to ratify the code; a refactor folded into a behaviour change in the same step; deleting or weakening a failing test to land; growing fuzz seeds from anything but the cycle's own adversarial cases.
- Stop conditions: the RED run does not fail, or fails for a harness reason rather than the named behaviour — the cycle stops and the harness or test is fixed first; a test that contradicts the intended contract stops the cycle as a design question.
- Owner-escalation acts: changing the intended contract a test encodes, and accepting a cycle whose RED was never observed, are the Owner's acts; this skill runs the loop inside the gates and names failures.

## Outputs

- Artefacts: the cycle's production change with its Go test written first, the adversarial counterpart in the same cycle (fuzz seeds grown from it where the surface allows), and the cycle record — the scoped RED observation, the GREEN pass, the refactor step where taken, and the landing counts.
- Homes: code and tests in the project tree; the cycle record in the calling lane's record.
- Formats: scoped go test -run per cycle; per landing go test ./... -count=1, go test -race ./... where concurrency is touched, go vet, and gofmt -l, per the Gate.
- Verification: the Gate: the RED failure is observed via the scoped run before the production change and the GREEN pass after it — both observed, not assumed; per landing the full uncached suite passes, race is clean where required, vet is clean, and gofmt lists nothing.
- Failure output: the missing observation named — a RED never seen, counts not quoted — never a cycle described as TDD on an assumed red.

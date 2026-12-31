---
name: dev-go-testing-write-tests
description: >-
  Write Go tests in the go test idiom: table-driven tests,
  subtests, httptest handler tests, benchmarks with b.Loop,
  native fuzzing with testing.F, example tests, and the race
  detector as a routine gate. Carries the estate split — half
  validation, half adversarial — expressed in Go: boundary and
  malformed inputs, error-path and context-cancellation cases,
  fuzz corpora grown from adversarial seeds. Use when writing,
  completing, or reviewing tests for Go code, or when a Go suite
  is all happy-path and needs its adversarial half. Trigger
  keywords: go test, table test, benchmark, fuzzing, testing.F,
  httptest, -race, test coverage.
license: MIT
compatibility: >
  Requires the Go toolchain at the version the project's go.mod declares, with go vet and gofmt available. The race-detector gate needs CGO with a C compiler on the seat; fuzz runs are bounded local runs (-fuzztime named), never open-ended. No external test framework is required; testify-style libraries only where the project already uses them.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# Go testing — write tests in go test idiom

One job: Go suites that prove behaviour through public seams and
attack it in equal measure. The estate split is the spine — half
validation, half adversarial, by count of intent — and Go's own
tooling (`go test`, the race detector, native fuzzing) is the
whole harness. No external test framework; testify-style assertion
libraries only where the project already uses them. Test style
follows `dev-go-tiger-style-apply-tiger-style`.

## Shape of a Go test

- **Placement:** `*_test.go` beside the code; package `foo` for
  white-box unit tests, `foo_test` for public-seam tests — prefer
  the public seam. Integration tests that need a real dependency
  sit behind no tag by default; slow suites get `-short` respect,
  not build-tag exile.
- **Table-driven by default:** one test function, a slice of named
  cases (`name`, inputs, expected value, expected error), each run
  as a subtest with `t.Run`. One behaviour per test function; case
  names state the contract (`empty_name_rejected`,
  `at_limit_ok`, `past_limit_fails`).
- **Assertions:** plain `if got != want { t.Errorf(...) }` with
  got/want wording; errors asserted with `errors.Is`/`errors.As`
  on the typed/sentinel error, never on message substrings.
  `t.Fatal` only where continuing is meaningless (setup failure,
  nil result under test).
- **Helpers:** `t.Helper()` in every test helper; fixtures built
  in code, `testdata/` for files; `t.TempDir()` and `t.Cleanup`
  for anything that must not leak between tests.
- **HTTP:** handlers tested through `net/http/httptest` against
  the real router — request in, status/body/headers asserted.
  Never assert on handler internals.

## The estate split, in Go

- **Validation half:** the contract holds for legitimate inputs —
  the happy path, each documented input class, each success
  variant, through the seam.
- **Adversarial half:** the contract survives attack — empty,
  zero, at-limit and past-limit values; malformed encodings
  (truncated JSON, wrong types, unknown fields); nil maps/slices
  where the signature allows them; the failure path of every
  dependency (store error, downstream 500, deadline exceeded);
  context cancellation mid-operation; concurrent callers where
  sharing is possible. A named bound gets a case at the bound
  and one past it — bounds are tested, not trusted.
- A suite that lands validation cases owes the adversarial
  counterparts before it is called done; report the split when
  you report the suite.

## Benchmarks and fuzzing

- **Benchmarks** (`BenchmarkX`) for anything with a stated
  performance bound or a hot loop: `b.Loop()` body, results kept
  alive, sizes varied by sub-benchmark. A benchmark is evidence
  for a claim, run with `-bench . -benchmem -count` enough to
  see variance — never a gate on its own.
- **Native fuzzing** (`FuzzX` with `testing.F`) for parsers,
  decoders, validators, and anything consuming untrusted bytes:
  seed the corpus with the adversarial table cases first
  (`f.Add`), then let `go test -fuzz` run a bounded time in the
  lane, not in CI-by-default. A fuzz-found failure becomes a
  permanent table case (and its corpus entry) before the fix.
- **Example tests** (`ExampleX` with an `// Output:` comment)
  where the example is the documentation a caller will copy.

## Race and determinism

- `go test -race ./...` is a routine gate for any package with
  goroutines, shared state, or a worker pool — not a debugging
  last resort.
- Tests must not depend on scheduling order, wall-clock sleeps,
  or map iteration order: inject clocks where time matters,
  synchronise with channels/`sync.WaitGroup`, sort before
  comparing unordered results. A flaky test is a failing test.

## Gate

- `go test ./... -count=1` passes (no cached green).
- `go test -race ./...` passes for packages with concurrency.
- `go vet ./...` clean; `gofmt -l .` empty.
- Where fuzz targets exist: each has seed corpora checked in and
  at least one bounded local fuzz run recorded
  (`go test -run xxx -fuzz FuzzX -fuzztime 30s`).
- Coverage is read, not worshipped: `go test -cover ./...`
  reported; an uncovered error path is a finding, a percentage
  is not a verdict.

## Pitfalls

- **All-happy-path suite.** The missing adversarial half. Catch:
  count the split when reporting; at-limit/past-limit and
  dependency-failure cases exist or the suite is half done.
- **Message-substring error assertions.** They pass while the
  error contract is wrong and break on rewording. Catch:
  `errors.Is`/`errors.As` on typed errors.
- **Sleeping to synchronise.** `time.Sleep` in a test is a flake
  scheduled. Catch: channels, condition waits, injected clocks.
- **Testing the mock.** Asserting the fake store was called
  instead of what the code returned. Catch: assert on outputs,
  state, and errors through the seam; mock only at system
  boundaries.
- **Benchmark theatre.** One run, no `-benchmem`, result quoted
  as a bound. Catch: repeated counts and variance reported.

## Guardrails

- Preconditions: the code under test and its public seams are identified first — package layout, exported surface, the router for handler tests — and the existing suite's conventions (test package placement, helper style) are read before new cases are written.
- Forbidden: message-substring error assertions; time.Sleep used to synchronise; asserting on a mock's call counts instead of behaviour through the seam; a suite reported complete with its adversarial half missing; benchmark numbers quoted from a single run without -benchmem.
- Stop conditions: go test ./... -count=1 or go test -race ./... fails, vet is not clean, or gofmt lists a file — the suite stops at that gate line instead of being described as passing; a fuzz-found failure is recorded as a permanent table case before any fix is attempted.
- Owner-escalation acts: changing the behaviour a test encodes (the contract under test), accepting a suite whose split is not half validation / half adversarial, and waiving the race gate for a concurrency package are the Owner's acts; this skill writes tests inside the gates and names failures.

## Outputs

- Artefacts: the Go test set — table-driven tests with named subtests through the public seams, the adversarial half (boundary, malformed, dependency-failure, context-cancellation), fuzz targets with checked-in seed corpora, benchmarks and example tests where the skill's sections call for them — plus the gate report with the counted validation/adversarial split.
- Homes: test files beside the code under test in the project tree (external _test packages per the skill's placement rule); the gate report in the calling lane's record.
- Formats: go test ./... -count=1, go test -race ./... for concurrency packages, go vet ./..., gofmt -l ., bounded fuzz runs (go test -run xxx -fuzz FuzzX -fuzztime 30s) with seed corpora checked in, and go test -cover ./... read and reported.
- Verification: the Gate: uncached suite passes, race passes where required, vet clean, gofmt lists nothing, each fuzz target has seed corpora and one recorded bounded run, and the split is counted and reported half/half by intent.
- Failure output: the failing gate line named with its output, or the uncounted split stated — never a suite described as complete on a partial gate.

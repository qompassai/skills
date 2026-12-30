---
name: dev-csharp-testing-write-tests
description: >-
  Write C# tests in xUnit and NUnit idiom: unit, integration, and
  end-to-end tests for services, libraries, and clients, carrying the
  project split — half validation, half adversarial. Covers test
  placement and naming, assertions on values and typed exceptions,
  fakes and substitutes at system boundaries only, WebApplicationFactory
  and Testcontainers integration tests, and bounded dotnet test gates
  with coverlet coverage. Use when adding, completing, or reviewing a
  C# test suite. Trigger keywords: xUnit, NUnit, dotnet test,
  FluentAssertions, NSubstitute, Moq, Testcontainers, coverlet.
license: MIT
metadata:
  origin_lane: language-skills-programme-20261229
---

# C# testing — write tests in xUnit / NUnit idiom

One job: a C# test suite that proves the contract and attacks it.
The project split governs every suite this skill produces: **half
validation, half adversarial**, by count of intent. Validation tests
prove the agreed behaviour for legitimate inputs; adversarial tests
try to break it — malformed input, boundary abuse, wrong order or
state, failure paths of every dependency. An all-happy-path suite is
half done, and is reported as such.

The code standard for the tests themselves is C# Tiger Style
(`dev-csharp-tiger-style-apply-tiger-style`); the test-first loop, when the work is
driven by tests, is `dev-csharp-tdd-drive-development`.

## Choose the framework and hold it

- **One framework per solution**: xUnit by default (the project's
  common case), NUnit where the solution already uses it. Never mix
  frameworks in one test project. The runner is `dotnet test` either
  way; assertions may use FluentAssertions where the solution carries
  it, or the framework's own asserts — one style per project.
- **Placement mirrors the code**: one test project per production
  project under test (`*.Tests`), test classes named after the type
  under test plus the behaviour area, one behaviour per test method,
  names that state the contract (`RejectsEmptyName`,
  `OverflowIsTypedErrorNotSilentWrap`). `[Fact]` / `[Test]` for single
  cases; `[Theory]` / `[TestCase]` with named data for input classes —
  data rows are the natural home of the boundary set (empty, max,
  max+1).
- **Shape**: Arrange-Act-Assert, visibly separated. Expected values
  come from an independent source of truth — a spec literal, a worked
  example — never recomputed the way the code computes them (a
  tautological test can never disagree with the code).

## What to assert

- **Values, state, and typed failures through the public interface.**
  Exceptions are asserted on type and contract-relevant state
  (`Assert.ThrowsAsync<DomainException>` / `Assert.ThrowsAsync<T>`,
  or FluentAssertions' `ThrowAsync<T>`), never on message substrings —
  wording is the surface's, the type is the contract.
- **Async is tested async**: `async Task` test methods, awaited all
  the way; no `.Result` in a test any more than in production.
  Time-dependent behaviour runs against an injected `TimeProvider`
  fake, never `Thread.Sleep` or wall-clock waits.
- **Bounds are tested, not trusted**: every named limit gets a case
  at the limit and one past it.

## Doubles only at system boundaries

Mock or substitute **system boundaries only**: external HTTP APIs,
time, randomness, and — sometimes — the database or filesystem,
where a real instance is preferred when cheap (Testcontainers,
SQLite in-memory, EF Core's in-memory provider only where its
semantics match the real provider for the behaviour under test —
where they diverge, the real provider via Testcontainers is the
test). Never substitute your own modules or internal collaborators:
that is implementation coupling, and the test will break on a
refactor that changed no behaviour. A double's behaviour comes from
an independent source — a recorded response, the dependency's
documented contract — never from what the code under test happens
to want (mock drift).

## Integration and end-to-end

- **Service integration**: `WebApplicationFactory<Program>` hosts the
  real service in-process; tests replace only boundary services
  (external APIs, mail, clock) via `WithWebHostBuilder`. Status code,
  contract DTO shape, and error shape are asserted, not internals.
- **Data integration**: migrations are applied to a throwaway real
  database (Testcontainers) and the queries run against it; a suite
  that only ever runs on an in-memory substitute has not tested the
  data layer.
- **End-to-end** tests are few, named, and bounded: they prove the
  critical paths through the whole stack and are kept separate
  (trait/category) so the fast gate can run without them.

## Dynamic tool loading

Default surface: `dotnet test` and the chosen framework's packages.
Load coverlet only for a coverage run; load Testcontainers only when
integration tests are in scope; load the Unity skill's test route
only for Unity projects (EditMode/PlayMode tests are its surface,
not this one's).

## Gate

- `dotnet test` for the solution (or the named test project) —
  observed pass/fail counts reported, never assumed.
- The split is counted and stated: validation vs adversarial cases,
  by intent. A suite reported without its split count is ungated.
- Coverage, when run: `dotnet test --collect:"XPlat Code Coverage"`
  (coverlet) — reported as a number with its run, never as a bare
  claim; coverage is evidence about reach, not about correctness.
- Flaky is a failure: a test that passes on re-run without a code
  change is investigated and fixed or quarantined by name — never
  silently re-run until green.

## Pitfalls

- **All-happy-path suite** — the missing adversarial half. Catch:
  the split count in the gate.
- **Tautological assertions** — expected value recomputed as the code
  computes it. Catch: independent source of truth for every expected
  value.
- **Testing the double** — assertions on substitute call counts pass
  while behaviour is wrong. Catch: assert on outputs, state, and
  typed failures through the interface.
- **In-memory database standing in for the real one** — provider
  semantics diverge silently. Catch: Testcontainers integration for
  anything the provider's semantics decide.
- **Sleep-based async tests** — slow and flaky by construction.
  Catch: injected `TimeProvider`, awaited completion, bounded waits.


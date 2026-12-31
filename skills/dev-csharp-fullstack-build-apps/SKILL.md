---
name: dev-csharp-fullstack-build-apps
description: >-
  Build full-stack C# applications end to end: an ASP.NET Core
  service, its client, and its data layer in C# idiom, with dotnet
  tooling, an explicit solution shape, EF Core data access, and tests
  wired in from day one. Covers project layout, layered architecture,
  configuration and secrets discipline, and the bounded dotnet
  build/test gates that prove the stack works. Composes C# Tiger
  Style, and the Unity Tiger Style skill when a Unity client is in
  scope. Use when scaffolding, extending, or restructuring a C#
  application. Trigger keywords: ASP.NET Core, full-stack C#, dotnet
  new, Minimal APIs, Blazor, MAUI, EF Core, WebApplicationFactory.
license: MIT
compatibility: Requires the .NET SDK pinned by the repo's global.json (current LTS, e.g. net10.0 target with an explicit LangVersion), CSharpier pinned as a dotnet tool, and a throwaway database for the gate's smoke round trip — secrets come from the secret store or environment, never appsettings.json in the repo.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# C# full-stack — build the whole app in C# idiom

One job: a C# application that builds, serves, persists, and is
tested as one stack — service, client, and data layer shaped on day
one, not bolted together later. The code standard is C# Tiger Style
(`dev-csharp-tiger-style-apply-tiger-style`): explicit contracts,
nullable reference types as contract law, bounded work, async all the
way. When the client is a Unity client, the Unity skill
(`dev-csharp-unity-apply-tiger-style`) governs that project; this
skill governs the stack around it.

## Shape the solution first

1. **Pin the toolchain.** `global.json` pins the SDK; every project
   states its target framework (current LTS, e.g. `net10.0`) and an
   explicit `LangVersion` — never `latest` in shipped code. Shared
   policy lives in `Directory.Build.props`: nullable enabled,
   warnings as errors in CI, analysis level current.
2. **Lay out the projects.** A small, named set, one responsibility
   each: `*.Api` (the ASP.NET Core host — Minimal APIs or controllers,
   one style per service, not both), `*.Domain` (pure logic, no I/O,
   no framework references it does not need), `*.Data` (EF Core
   `DbContext`, migrations, repositories only where they earn their
   place), the client project (Blazor, MAUI, a console/TUI client, or
   a Unity project routed to the Unity skill), and `*.Tests` per layer
   that carries behaviour. Dependencies point inward: the API depends
   on Domain and Data; Domain depends on neither.
3. **Tests from day one.** The test projects are created with the
   solution, not after the features: the testing skill
   (`dev-csharp-testing-write-tests`) owns their shape, and the first
   gate run happens on the empty skeleton, so a broken gate is found
   while it is still cheap.

## Build each layer in C# idiom

- **Service.** `WebApplication.CreateBuilder` with explicit
  configuration: configuration from the standard providers, secrets
  from the environment or a secret store — never committed, never on
  argv. Endpoints are thin: bind and validate input at the boundary
  (precise exceptions or a validation result, never a `Debug.Assert`),
  call the domain, map the result. DTOs at the wire boundary are
  separate types from domain and EF entities; serialisation is
  explicit (`System.Text.Json` options named, ordinal comparisons for
  machine strings). Every async path takes and honours a
  `CancellationToken`; no `.Result` or `.Wait()` anywhere. One
  long-lived `HttpClient` via `IHttpClientFactory` for outbound calls,
  with named timeouts and bounded retries on idempotent operations
  only.
- **Domain.** Records and pattern matching for shapes, switch
  expressions with a throwing discard arm at trust boundaries, typed
  results or precise domain exceptions for expected failures. All
  sizes, counts, retries, and timeouts are named constants with units
  in the name (`PayloadSizeBytes`). Clocks and randomness are injected
  (`TimeProvider`, `RandomNumberGenerator` for tokens), never read
  from ambient statics.
- **Data.** EF Core with migrations checked in and applied as a named
  deploy step, never silently at startup in production. Queries are
  parameterised by construction — no string-interpolated SQL, ever;
  raw SQL, where unavoidable, is parameterised and reviewed. LINQ is
  deferred work: materialise once, at a named point, under a count
  bound. Transactions have one stated owner per use case; the
  `DbContext` lifetime is scoped and disposed by its creator.
- **Client.** The client talks to the service only through its DTO
  contract, generated or hand-written in one place. It holds no
  business rules that the service also holds — one home per rule.
  Cancellation and timeouts apply on the client exactly as on the
  service.

## Dynamic tool loading

Default surface: `dotnet` (SDK), the Roslyn language server, and
CSharpier. Load `netcoredbg` only when a live debugging session is
the task; load the Unity skill and its CLI only when a Unity client
project is actually in the solution; load database tooling
(`dotnet ef`) only for migration work.

## Gate

- Skeleton and every landing: `dotnet build --locked-mode` (restore
  locked against the committed lock files) warning-free under the
  house policy, then `dotnet test` for the whole solution — both
  observed, counts reported.
- Formatting: CSharpier check passes; `dotnet format --verify-no-changes`
  for style. One formatter only.
- A running smoke: the service starts on a scratch configuration,
  answers its health endpoint, and completes one round trip through
  the data layer against a throwaway database — evidence is the log
  and the response, not the exit code alone.

## Pitfalls

- **One project that does everything** — API, domain, and EF types in
  a single assembly makes every layer untestable in isolation. Catch:
  the project layout above, dependencies pointing inward.
- **Entities on the wire** — returning EF entities couples the API
  contract to the schema and leaks navigation cycles. Catch: DTOs at
  the boundary, mapped explicitly.
- **Async over sync and sync over async** — `.Result` deadlocks and
  thread-pool starvation. Catch: async all the way, tokens flowing.
- **Configuration by folklore** — settings scattered in code, secrets
  in `appsettings.json` in the repo. Catch: standard providers, secret
  store or environment, one documented shape per environment.
- **Tests as a final phase** — a stack whose first test run is at the
  end has no gate, only a hope. Catch: test projects in the skeleton,
  first gate run before the first feature.

## Guardrails

- Preconditions: the solution shape exists first — *.Api, *.Domain, *.Data and test projects with dependencies pointing inward, global.json and Directory.Build.props policy in place — and the skeleton gate has run before any feature code lands.
- Forbidden: EF entities returned on the wire instead of DTOs mapped explicitly at the boundary; .Result or other sync-over-async anywhere in the stack; secrets or per-environment settings scattered in code or committed in appsettings.json; tests treated as a final phase after the features.
- Stop conditions: dotnet build --locked-mode warns or fails, dotnet test reports a failure, the CSharpier or dotnet format check reports, or the running smoke does not answer its health endpoint or complete its data-layer round trip — the landing stops at that gate line instead of being described as landed.
- Owner-escalation acts: choosing the production hosting form and data store, provisioning production secrets, and accepting a known gate failure as a limitation are the Owner's acts; this skill builds inside the gates and names failures.

## Outputs

- Artefacts: the full-stack application — ASP.NET Core service, its client, and its EF Core data layer — with its test projects wired in from the skeleton, plus the gate evidence (build, test counts, smoke log and response).
- Homes: the solution tree (*.Api / *.Domain / *.Data / test projects, global.json, Directory.Build.props); gate evidence in the calling lane's record.
- Formats: dotnet build --locked-mode against the committed lock files; dotnet test for the whole solution; one documented configuration shape per environment with secrets from the store or environment.
- Verification: the Gate: warning-free locked build, dotnet test counts reported from the run, CSharpier check and dotnet format --verify-no-changes clean, and the running smoke answering its health endpoint with one data-layer round trip against a throwaway database — evidence is the log and the response, not the exit code alone.
- Failure output: the failing gate line named with its output — a warning, a failing test count, a smoke that did not answer — never a stack described as landed on a partial gate.

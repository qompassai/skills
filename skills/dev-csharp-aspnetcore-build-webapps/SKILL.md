---
name: dev-csharp-aspnetcore-build-webapps
description: >-
  Build an ASP.NET Core web application or API in C#: minimal
  APIs or controllers over a framework-free domain layer, bounded
  parameterised data access, published per runtime identifier
  for Windows and Linux x86_64 and aarch64 servers. States that
  Android is not an ASP.NET Core target. Covers hosting forms,
  health checks, configuration and secrets discipline, and the
  publish-and-smoke gate. Use when scaffolding, extending, or
  packaging an ASP.NET Core webapp or API. Trigger keywords:
  ASP.NET Core, minimal API, controllers, Kestrel, dotnet
  publish, linux-arm64, web API.
license: MIT
compatibility: Requires the .NET SDK pinned by the repo's global.json, a server host per claimed runtime identifier (win-x64, linux-x64, linux-arm64 — the ASP.NET Core Hosting Bundle where IIS hosting is chosen), and configuration from environment variables / user-secrets in development and the secret store in deployment — never secret values in appsettings.json.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# ASP.NET Core — build web apps and APIs

One job: an ASP.NET Core web application or API — C# endpoints (minimal APIs or controllers) that stay thin, over a domain layer with no web-framework imports, over bounded data access. All four platform cells are about **server hosts**: Windows and Linux machines run the artefact; an Android phone does not. **ASP.NET Core has no Android target** — there is no project type, runtime pack or publish route that turns an ASP.NET Core app into a phone app. A phone consumes this API over HTTPS, or the phone app itself is built with MAUI / Blazor Hybrid. Any brief that asks to "ship the ASP.NET Core app to Android" is corrected at the platform table, not worked around.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes — server host | self-contained publish folder (`win-x64`); IIS or Windows-service hosting | Server artefact; clients are browsers / apps |
| Linux x86_64 | Yes — server host | self-contained publish folder (`linux-x64`); systemd service behind a reverse proxy (or Kestrel direct for internal tools) | Server artefact; the estate's default host |
| Linux aarch64 | Yes — server host | self-contained publish folder (`linux-arm64`) | Server artefact for ARM64 hosts; verify apphost architecture |
| Android | **No** | — | Not a target. No ASP.NET Core Android runtime or project type exists. Phones consume the API, or use `dev-csharp-maui-build-apps` / `dev-csharp-blazor-build-webapps` (Hybrid) for the app itself |

## Scaffold

```sh
dotnet new webapi -n MyApp        # minimal APIs + OpenAPI — the template DEFAULT (MapGet endpoints in Program.cs, no Controllers/ directory)
dotnet new webapi -n MyApp --use-controllers   # controller shape: adds Controllers/ with attribute-routed controllers
dotnet new mvc -n MyApp           # server-rendered web UI
dotnet new web -n MyApp           # empty host, grow by hand (ponytail default for small tools)
```

Layout of record:

```
MyApp/
  Program.cs               # host builder: services, middleware order, route map
  Endpoints/ (minimal-API shape) or Controllers/ (only with --use-controllers)
  Domain/                  # rules; no Microsoft.AspNetCore imports
  Data/                    # one module per store; parameterised, bounded queries
  appsettings.json         # shape only — no secret values, ever
  MyApp.Tests/             # xUnit + WebApplicationFactory integration tests
  global.json
```

Middleware order is written deliberately in `Program.cs` (forwarded headers behind a proxy, exception handling, auth, routing) — order is behaviour, not boilerplate.

## Build, run and test loop

- Inner loop: `dotnet watch run` — hot reload for endpoint and Razor changes; restart for host-builder changes.
- Integration tests use `WebApplicationFactory<Program>` against the real pipeline with a test data store: the request is validated at the boundary, the domain rule runs, the store is hit — a test that mocks all three proves nothing.
- Contract surface: OpenAPI is generated from the running app definition and kept on in non-production environments per the brief; the published contract is a build artefact clients consume.
- Tests: `dotnet test` in the same change as the endpoint.

Tests land with the code, in the same change, under the estate split — half validation, half adversarial (malformed input, oversized payloads, missing files, hostile paths, wrong-architecture artefacts). `references/framework-docs.md` distils the primary documentation this skill was built from; work from it when the network is down.

## Cross-compilation per platform

Publishing is per runtime identifier; there is no separate cross toolchain for managed code, and native dependencies (if any) pin the RID set.

- **Linux x86_64:** `dotnet publish -c Release -r linux-x64 --self-contained` → run `./MyApp` under systemd (`WorkingDirectory` at the publish folder), behind a reverse proxy that sets forwarded headers; the app trusts them only from the proxy (`ForwardedHeaders` + known proxies/networks configured, never `All`).
- **Linux aarch64:** `-r linux-arm64`; verify with `file`. Data stores with native drivers (SQLite, some compression/crypto libs) must have an ARM64 build in the restore — a publish that succeeds and fails at first query is the known shape of this trap; the gate's smoke test must touch the store.
- **Windows:** `-r win-x64`; IIS hosting needs the ASP.NET Core Hosting Bundle on the target and the publish-emitted `web.config`; Windows-service hosting uses `UseWindowsService` and the service name from the brief.
- **Android:** no commands exist — see the platform table. The deliverable for a phone brief is the API contract plus a client built by the MAUI/Blazor skills.
- Configuration: environment variables / user-secrets in development, the secret store in deployment; connection strings and keys never in `appsettings.json` in the repo. Health checks (`/health` or the brief's path) are wired from day one and exercised in the gate.

## Estate defaults

- Code standard: Tiger Style via the sibling tiger-style skill named in the touch map; ponytail — the smallest change that solves the problem, nothing speculative.
- Compose, do not restate, the language sibling family: the fullstack, testing, TDD and red-team skills for this language carry the general build, test and adversarial idiom.
- Tests are wired from day one, half validation / half adversarial. A layer or platform route with no tests is reported as untested, never as passing.
- Toolchains are pinned in the repo (lockfiles, SDK/toolchain pins, a Nix flake where the estate pins the toolchain); nothing is installed globally.
- Bounded work: every loop, retry, queue, payload and build-matrix entry carries a named maximum. Gate commands are bounded and report the numbers from the run that produced them.

## Gate

- `dotnet publish -c Release -r linux-x64 --self-contained` succeeds; the artefact starts on a test port and its health endpoint returns success within the gate, with the data store reachable.
- `file` on each apphost matches the RID claimed (linux-x64, linux-arm64, win-x64).
- `dotnet test` green — unit plus `WebApplicationFactory` integration tests, reported from the run.
- The Android cell is reported NOT A TARGET with the client route named.

## Pitfalls

- **Fat endpoints** — rules and queries inside handlers until nothing is testable without a server. Catch: handler validates, calls the domain, maps the result.
- **String-built SQL** — injection and untestable data access. Catch: parameterised queries only, one module per store, lists bounded and paginated.
- **Secrets in appsettings** — the file is committed; the secret ships. Catch: shape only in the repo, values from environment/store.
- **Forwarded-headers trust-all** — behind a proxy, accepting forwarded headers from anywhere lets clients spoof scheme/IP. Catch: known proxies only.
- **RID/native-driver mismatch on ARM64** — publish green, first query dead. Catch: the gate smoke test touches every store on the target architecture, or reports that leg untested.

## Guardrails

- Preconditions: the platform table has been read first: ASP.NET Core has no Android target, and any brief asking to ship it to Android is corrected at the table with the MAUI / Blazor Hybrid client route named; endpoints stay thin — handler validates, calls the domain, maps the result — and the domain layer carries no Microsoft.AspNetCore imports.
- Forbidden: rules or string-built SQL inside handlers (data access is parameterised, bounded and paginated, one module per store); secret values in appsettings.json; ForwardedHeaders trusted from all proxies instead of known proxies/networks only; presenting a phone client as an ASP.NET Core artefact.
- Stop conditions: a publish fails, the published artefact does not start or its health endpoint does not answer on the test port, `file` disagrees with the claimed RID, or dotnet test reports — that leg stops and is reported with its cause, never passed over.
- Owner-escalation acts: choosing the production hosting form (IIS, Windows service, systemd behind a proxy), provisioning production secrets, and any deployment are the Owner's acts; this skill builds, publishes and smoke-tests inside the named route.

## Outputs

- Artefacts: the ASP.NET Core application: the self-contained publish folder per claimed RID, its OpenAPI contract artefact, and the health-check wiring exercised in the gate.
- Homes: the project tree (Program.cs, Endpoints/ or Controllers/, Domain/, Data/, MyApp.Tests/, global.json); publish folders at the project's output home; gate evidence in the calling lane's record.
- Formats: dotnet publish per RID, self-contained; xUnit tests with WebApplicationFactory<Program> integration tests against a test data store; appsettings.json carries shape only.
- Verification: the Gate: the linux-x64 publish succeeds and the artefact starts with its health endpoint answering and the data store reachable, `file` matches the RID on each apphost, dotnet test is green from its run, and the Android cell is reported NOT A TARGET with the client route named.
- Failure output: the leg that could not run named with its cause — a store unreachable on the target architecture, a failing test — never a publish described as verified on compilation alone.

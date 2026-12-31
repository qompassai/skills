---
name: dev-csharp-blazor-build-webapps
description: >-
  Build a Blazor web application in C# and Razor components:
  Blazor Web App with server and WebAssembly render modes
  published as a Linux or Windows server artefact, plus the
  Android route stated honestly — Blazor reaches Android only
  as Blazor Hybrid inside a .NET MAUI shell. Covers render-mode
  choice, publish per runtime identifier, and the MAUI
  dependency for the phone cell. Use when scaffolding or
  packaging a Blazor webapp or a Blazor Hybrid phone app.
  Trigger keywords: Blazor, Razor components, Blazor Web App,
  WebAssembly, Blazor Hybrid, BlazorWebView, render mode.
license: MIT
compatibility: Requires the .NET SDK pinned by global.json, bUnit for component tests, and — only for the Android cell — the .NET MAUI workload with its Android SDK and JDK, because Blazor reaches Android solely as Blazor Hybrid inside a MAUI shell built by dev-csharp-maui-build-apps' route.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# Blazor — build web apps, and Android via Blazor Hybrid in MAUI

One job: a Blazor application — Razor components in C#, rendered one of three ways: on the server (interactive server rendering over a SignalR circuit), in the browser (WebAssembly), or inside a native shell (**Blazor Hybrid**). The platform honesty for this skill is about what the artefact *is*: the web cells ship a server artefact (an ASP.NET Core app whose output is HTML/WASM delivered to a browser — Windows and Linux are server platforms here, not client installs), and **Blazor has no standalone Android target**. Android exists only through Blazor Hybrid in a .NET MAUI app: the Razor components run in a `BlazorWebView` inside a real MAUI Android app. That makes the Android cell depend on the MAUI skill and inherit MAUI's rules — native shell, WebView-rendered UI inside it, signed APK/AAB, and no Linux consequence either way.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes — as server host | self-contained publish folder (`win-x64`), run behind IIS or as a service | Webapp server artefact; clients use a browser. Not a desktop client install |
| Linux x86_64 | Yes — as server host | self-contained publish folder (`linux-x64`), run under systemd / reverse proxy | Webapp server artefact; the estate's default Blazor host |
| Linux aarch64 | Yes — as server host | self-contained publish folder (`linux-arm64`) | Webapp server artefact for ARM64 hosts |
| Android | Yes — **only via Blazor Hybrid in MAUI** | signed APK / AAB from the MAUI head | Real native shell (MAUI) with Razor UI in a `BlazorWebView` (system WebView). Dependency: `dev-csharp-maui-build-apps`. There is no Blazor-only Android build |

## Scaffold

```sh
dotnet new blazor -n MyApp -int Auto       # Blazor Web App, Auto render mode: server project + MyApp.Client (WASM) project
dotnet new blazor -n MyApp                 # default: InteractiveServer only — ONE project, no .Client project
dotnet new blazorwasm -n MyApp             # standalone WebAssembly app (static hosting)
dotnet new maui-blazor -n MyApp            # Blazor Hybrid: MAUI shell + Razor components (Android route)
```

Blazor Web App layout of record (the `-int Auto` scaffold above; the default scaffold is the single server project only, with the same `Components/` tree and no `MyApp.Client/`):

```
MyApp/
  MyApp/                    # server project: Program.cs, Components/, wwwroot/
    Components/Pages/  Components/Layout/  Components/App.razor  Routes.razor
  MyApp.Client/             # WebAssembly project: per-component WASM/interactive-auto pages
  MyApp.Tests/              # bUnit component tests + service tests (xUnit)
  global.json
```

Render mode is a per-component decision, recorded where the component is declared (`@rendermode InteractiveServer` / `InteractiveWebAssembly` / `InteractiveAuto`), never a global afterthought. The Hybrid scaffold is a MAUI project (see the MAUI skill for its layout) whose `MainPage.xaml` hosts a `BlazorWebView` pointing at the shared Razor class library.

## Build, run and test loop

- Inner loop: `dotnet watch run --project MyApp` — hot reload covers Razor and CSS; restart for `Program.cs` and service-registration changes.
- Component tests with bUnit render components in-process: assertions on markup and events without a browser. End-to-end paths use Playwright against the running server artefact.
- For the Hybrid route the loop is the MAUI loop (`dotnet build -t:Run -f net10.0-android`); Razor changes inside the shared library redeploy with the app — there is no browser refresh on device.
- Tests: `dotnet test` — bUnit + service tests in the same change as the component.

Tests land with the code, in the same change, under the estate split — half validation, half adversarial (malformed input, oversized payloads, missing files, hostile paths, wrong-architecture artefacts). `references/framework-docs.md` distils the primary documentation this skill was built from; work from it when the network is down.

## Cross-compilation per platform

The web artefact is an ASP.NET Core publish per runtime identifier; it is built once per server architecture, not per client.

- **Linux x86_64:** `dotnet publish MyApp -c Release -r linux-x64 --self-contained` — run the produced executable behind a reverse proxy (or directly for internal tools); static WASM assets are served by the same app. systemd unit + proxy config are the app's deployment files, kept in the repo.
- **Linux aarch64:** same publish with `-r linux-arm64`. Verify the apphost architecture with `file`; a mismatched apphost is the standard silent failure.
- **Windows:** `-r win-x64`; host under IIS (with the ASP.NET Core Hosting Bundle on the target) or as a Windows service. State which hosting form the brief chose — the publish output differs (IIS expects the `web.config` the publish emits).
- **Android (Hybrid):** there is no `dotnet publish` for Blazor alone. Build the MAUI shell: `dotnet publish -f net10.0-android -c Release` from the `maui-blazor` project, with the MAUI keystore signing properties injected from the secret store; verify with `apksigner verify`. Every MAUI trap applies (workload versions, API levels), and the UI inside the shell is WebView-rendered — performance and offline behaviour are the WebView's, stated to the brief owner before the route is chosen.
- Traps: prerendering double-invoking component initialisation (guard expensive work); WASM download size creeping (trim and audit the published `wwwroot/_framework` payload); SignalR circuit limits on the server render mode under load (name a circuit maximum and a reconnect policy).

## Estate defaults

- Code standard: Tiger Style via the sibling tiger-style skill named in the touch map; ponytail — the smallest change that solves the problem, nothing speculative.
- Compose, do not restate, the language sibling family: the fullstack, testing, TDD and red-team skills for this language carry the general build, test and adversarial idiom.
- Tests are wired from day one, half validation / half adversarial. A layer or platform route with no tests is reported as untested, never as passing.
- Toolchains are pinned in the repo (lockfiles, SDK/toolchain pins, a Nix flake where the estate pins the toolchain); nothing is installed globally.
- Bounded work: every loop, retry, queue, payload and build-matrix entry carries a named maximum. Gate commands are bounded and report the numbers from the run that produced them.

## Gate

- `dotnet publish -c Release -r linux-x64 --self-contained` succeeds; the artefact starts and answers an HTTP request on a test port within the gate.
- `file` on the apphost matches the RID claimed for each server artefact.
- `dotnet test` green (bUnit + services), and one Playwright path through the primary flow passes against the published artefact.
- Hybrid leg, when in scope: the MAUI Android publish emits an APK and `apksigner verify` passes; without an Android SDK on the seat, report that leg UNTESTED with the reason.

## Pitfalls

- **Selling Blazor as an Android framework** — there is no such build; the phone artefact is a MAUI app. Catch: the platform table names the dependency; the brief repeats it.
- **Render mode by accident** — a component silently server-rendered needs a live circuit and fails offline; a WASM component ships code to the client. Catch: the mode is written at the component and reviewed like a security boundary.
- **Secrets in WASM** — anything in the `.Client` project is public by construction. Catch: no keys, no privileged logic client-side; the server API validates every request.
- **Prerender surprises** — initialisation running twice (prerender + interactive). Catch: persist state across prerender or make initialisation idempotent and cheap.
- **Unsigned Hybrid APK** — the MAUI signing rules apply unchanged; verify in the gate.

## Guardrails

- Preconditions: the platform table has been read first: there is no Blazor-only Android build, and the Hybrid dependency is stated to the brief owner before the route is chosen; every component's render mode is written at the component (@rendermode) and reviewed like a security boundary, never left a global afterthought.
- Forbidden: selling Blazor as an Android framework or packaging a web build as a native app; keys or privileged logic in the .Client (WebAssembly) project — anything there is public by construction; expensive or non-idempotent work in component initialisation that prerendering will invoke twice.
- Stop conditions: a publish fails, `file` disagrees with the claimed RID, dotnet test or the Playwright path reports, or the Hybrid leg has no Android SDK on the seat — that leg stops and is reported failed or UNTESTED with its reason, never passed over.
- Owner-escalation acts: choosing the render-mode posture for a sensitive component, provisioning MAUI signing credentials, and any deployment are the Owner's acts; this skill builds and verifies inside the named route.

## Outputs

- Artefacts: the Blazor application: the server publish folder per claimed RID (with its wwwroot/_framework WebAssembly payload where a .Client project exists), and — where the Hybrid cell is in scope — the signed MAUI Android APK/AAB hosting the Razor components in a BlazorWebView.
- Homes: the Blazor Web App tree (server project with Components/, MyApp.Client/ for the Auto/WebAssembly forms, MyApp.Tests/, global.json); the Hybrid scaffold is a MAUI project per the MAUI skill; gate evidence in the calling lane's record.
- Formats: dotnet publish per RID, self-contained; bUnit component tests plus service tests under dotnet test; one Playwright path against the published artefact.
- Verification: the Gate: the linux-x64 publish succeeds and the artefact answers an HTTP request on a test port, `file` matches each apphost's RID, dotnet test is green with the Playwright path passing, and the Hybrid leg's apksigner verification passes where that leg runs.
- Failure output: the leg that could not run named with its cause — the Hybrid leg reported UNTESTED without an Android SDK, a WASM payload finding named — never a web artefact described as a native Android app.

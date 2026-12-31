---
name: dev-csharp-maui-build-apps
description: >-
  Build a .NET MAUI application in C# and XAML: one single-project
  app rendering real native controls on Android and on Windows
  (WinUI 3), with the maui workload, per-target builds, Android
  signing and the dotnet test gate. States plainly that MAUI has
  no Linux target and routes Linux work to Avalonia. Use when
  scaffolding, extending, or packaging a MAUI phone or Windows
  desktop app. Trigger keywords: MAUI, dotnet maui, single project,
  net-android, net-windows WinUI, XAML native controls.
license: MIT
compatibility: >
  Requires the .NET SDK pinned by global.json with the MAUI workload installed (dotnet workload install maui-android for Android work, maui for the full set — an Owner-side machine act), the Android SDK with apksigner for Android artefacts, and a Windows host for the WinUI 3 target. MAUI has no Linux target: Linux work routes to dev-csharp-avalonia-build-apps.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# .NET MAUI — build native phone and Windows apps

One job: a .NET MAUI application — one C# / XAML codebase in a single project that renders **real native controls** on each target (Android views on Android, WinUI 3 on Windows). This is not a WebView shell and not a wrapper: the UI layer is MAUI handlers over the platform's own widgets. The limiting fact comes first, because it decides framework choice: **.NET MAUI has no Linux target** — not on x86_64, not on aarch64. Microsoft Learn's supported-platforms list is Android, iOS, macOS (Mac Catalyst) and Windows. If Linux is in the shipping matrix, stop and use `dev-csharp-avalonia-build-apps` instead; do not promise a MAUI Linux build, and do not treat community or experimental Linux backends as a supported target.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes | unpackaged exe for development; MSIX for distribution | Native — WinUI 3 controls via the Windows App SDK |
| Linux x86_64 | **No** | — | Not a target. Microsoft Learn lists no Linux target for MAUI. Use Avalonia (`dev-csharp-avalonia-build-apps`) |
| Linux aarch64 | **No** | — | Not a target, same reason as x86_64. Use Avalonia |
| Android | Yes | signed APK (device/sideload) and signed AAB (store) | Real native app — .NET for Android, native Android controls |

## Scaffold

Install the workload once per machine (an Owner-side machine act, not a project step): `dotnet workload install maui-android` for Android work, `dotnet workload install maui` for the full set. Pin the SDK with a `global.json` in the repo root.

```sh
dotnet new maui -n MyApp            # single-project MAUI app
dotnet new maui-blazor -n MyApp     # only if the brief asks for Blazor Hybrid content
```

Layout of record (single project, platform code fenced, never scattered):

```
MyApp/
  MyApp.csproj            # one project; TargetFrameworks selects the heads
  MauiProgram.cs          # builder: fonts, services, handlers
  App.xaml / AppShell.xaml
  MainPage.xaml(.cs)
  ViewModels/  Services/  Models/
  Platforms/Android/      # MainActivity, AndroidManifest.xml, Resources/
  Platforms/Windows/      # App.xaml, Package.appxmanifest
  Resources/              # images, fonts, splash, raw assets
  MyApp.Tests/            # separate test project (xUnit), references the app
```

The `.csproj` carries one `TargetFrameworks` list, for example `net11.0-android;net11.0-windows10.0.19041.0` on a Windows build host. There is no Linux entry to add — adding a `net11.0` plain target does not produce a Linux MAUI app.

## Build, run and test loop

- Inner loop on the host target: `dotnet build -t:Run -f net11.0-windows10.0.19041.0` (Windows host) deploys and launches; for Android, `dotnet build -t:Run -f net11.0-android` deploys to the attached device or running emulator.
- Edit XAML with Hot Reload where the host supports it; restart the app when `MauiProgram.cs`, handlers or platform code change — Hot Reload does not cover those.
- Keep platform code behind `#if ANDROID` / `#if WINDOWS` blocks or in `Platforms/` partial classes. Shared code never names a platform type.
- Tests: `dotnet test MyApp.Tests` — view-model and service tests run on plain .NET with no device; UI/device behaviour is verified by a scripted run on the target, reported as such, never implied by unit tests.

Tests land with the code, in the same change, under the estate split — half validation, half adversarial (malformed input, oversized payloads, missing files, hostile paths, wrong-architecture artefacts). `references/framework-docs.md` distils the primary documentation this skill was built from; work from it when the network is down.

## Cross-compilation per platform

MAUI does not cross-compile in the C sense: each target framework builds with its own platform toolchain, and the build host constrains the matrix. A Windows host builds Android and Windows. A Linux host can build the Android target only (the Windows/WinUI target needs Windows and the Windows App SDK) — and builds no Linux app, because none exists.

- **Android:** install the Android SDK and a JDK the workload accepts (`dotnet workload install maui-android` checks both). Build: `dotnet publish -f net11.0-android -c Release` produces the signed APK/AAB when signing properties are set: `AndroidSigningKeyStore`, `AndroidSigningKeyAlias`, `AndroidSigningKeyPass`, `AndroidSigningStorePass` — supplied from the secret store at build time, never committed. Set `AndroidPackageFormat` to `apk`, `aab`, or both. The keystore file itself is an Owner-held asset; losing it ends store updates for that app identity.
- **Windows:** `dotnet publish -f net11.0-windows10.0.19041.0 -c Release` gives an unpackaged build for internal runs. Distribution packaging is MSIX (`WindowsPackageType=Msix`) and store / enterprise signing is Owner-side.
- **Linux x86_64 / aarch64:** no command exists. The correct action is the framework switch to Avalonia, which shares C#, XAML idioms and view-models with this codebase shape.
- Traps: workload / SDK version drift between machines (pin `global.json` and record `dotnet workload list` output); Android API level in the manifest below the target framework's minimum; building the Windows head on a non-Windows host and reading the failure as a code error.

## Estate defaults

- Code standard: Tiger Style via the sibling tiger-style skill named in the touch map; ponytail — the smallest change that solves the problem, nothing speculative.
- Compose, do not restate, the language sibling family: the fullstack, testing, TDD and red-team skills for this language carry the general build, test and adversarial idiom.
- Tests are wired from day one, half validation / half adversarial. A layer or platform route with no tests is reported as untested, never as passing.
- Toolchains are pinned in the repo (lockfiles, SDK/toolchain pins, a Nix flake where the estate pins the toolchain); nothing is installed globally.
- Bounded work: every loop, retry, queue, payload and build-matrix entry carries a named maximum. Gate commands are bounded and report the numbers from the run that produced them.

## Gate

- `dotnet workload list` shows the MAUI workload at the pinned SDK version.
- `dotnet build -f net11.0-android -c Release` succeeds and the publish step emits an APK whose signature verifies (`apksigner verify` from the Android SDK build-tools).
- On a Windows host: `dotnet build -f net11.0-windows10.0.19041.0` succeeds.
- `dotnet test` green for the test project, reported from the run.
- The Linux cells are reported as NOT A TARGET with the Avalonia route named — a gate that claims a Linux MAUI artefact has failed by definition.

## Pitfalls

- **Promising Linux** — the standing failure for this framework. Catch: the platform table is the contract; Linux means Avalonia.
- **Unsigned or debug-signed release builds** — a Release publish without the signing properties silently falls back or fails late. Catch: verify the artefact signature in the gate, every time.
- **Keystore in the repo** — signing passwords or the `.keystore` committed to git. Catch: secrets from the store at build time; the repo carries only property names.
- **Platform code in shared files** — an Android type referenced outside `#if ANDROID` breaks every other head. Catch: partial classes under `Platforms/`, interfaces in shared code.
- **Treating an emulator pass as a device pass** — report which one ran; camera, biometrics and push behaviour differ.

## Guardrails

- Preconditions: the platform table has been read first and the shipping matrix names only supported targets — Android and Windows — with any Linux requirement routed to Avalonia before scaffolding; platform code lives under Platforms/ or in partial classes, never in shared files.
- Forbidden: promising or attempting a MAUI Linux build, or treating a community Linux backend as a supported target; an unsigned or debug-signed artefact presented as a release; the keystore or its passwords committed to the repo; an emulator pass reported as a device pass.
- Stop conditions: the workload is absent at the pinned SDK version, a per-target build fails, apksigner verification fails, or dotnet test reports — that target stops and is reported not built, not signed, or not tested, as the case is.
- Owner-escalation acts: code signing for distribution, provisioning signing credentials, and accepting a target verified only on an emulator are the Owner's acts; this skill builds and verifies inside the named targets.

## Outputs

- Artefacts: the MAUI application per claimed target: the signed Android APK (device/sideload) and AAB (store), and the Windows unpackaged exe for development or MSIX for distribution — real native controls on each target, never a WebView shell presented as native.
- Homes: the single-project tree (shared code, Platforms/ folders, test project, global.json); gate evidence in the calling lane's record.
- Formats: dotnet build per target framework (net-android, net-windows WinUI 3); signing properties supplied from the secret store at build time, the repo carrying only property names.
- Verification: the Gate: dotnet workload list shows the workload at the pinned SDK, the Android Release build's APK signature verifies under apksigner, the Windows build succeeds on a Windows host, dotnet test is green from its run, and the Linux cells are reported NOT A TARGET with the Avalonia route named.
- Failure output: the target or gate step that could not run named with its cause — never a gate that claims a Linux MAUI artefact, which has failed by definition.

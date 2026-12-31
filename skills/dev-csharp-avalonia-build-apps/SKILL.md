---
name: dev-csharp-avalonia-build-apps
description: >-
  Build an Avalonia UI application in C# and XAML: one codebase
  rendered by Avalonia's own Skia drawing, shipping native
  artefacts on Windows, Linux x86_64, Linux aarch64 and Android
  via .NET for Android. Covers the multi-head project shape,
  dotnet publish per runtime identifier, Android signing, and
  the Linux system-library traps. Use when scaffolding,
  extending, or packaging an Avalonia desktop or phone app, and
  whenever a .NET app must ship on Linux. Trigger keywords:
  Avalonia, AXAML, linux-arm64, .NET for Android, Skia.
license: MIT
compatibility: Requires the .NET SDK pinned by global.json, the Avalonia templates pinned to the 11 line this skill teaches (Avalonia.Templates::11.3.8 — the unversioned pack delivers a different generation), and — for the Android head — the .NET for Android workload pieces, Android SDK and JDK; Linux targets need their named system libraries (fontconfig, freetype, libX11 and friends).
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# Avalonia — build .NET desktop and Android apps, Linux included

One job: an Avalonia application — C# and AXAML, one shared UI project, with a thin platform head per target. Avalonia draws its own controls with Skia, so the app looks the same on every platform instead of adopting each platform's widgets; that is the trade against MAUI's native controls, and it is what buys the platform MAUI cannot reach: **Linux, on both x86_64 and aarch64, is a first-class Avalonia target**, and Android is a real app via .NET for Android (Avalonia views hosted in an Android activity — not a WebView, not a wrapper). This is the estate's .NET route when Linux is in the matrix.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes | self-contained publish folder / installer built from it | Native artefact; Avalonia-drawn (Skia) controls, not WinUI |
| Linux x86_64 | Yes | self-contained publish folder; bundle as AppImage / .deb / flatpak as the brief requires | Native artefact; X11 target (Wayland via XWayland or the framebuffer/DRM backends where configured) |
| Linux aarch64 | Yes | self-contained publish folder for `linux-arm64`; same bundle forms | Native artefact; runtime identifier `linux-arm64` |
| Android | Yes | signed APK (device/sideload) and signed AAB (store) | Real native app — .NET for Android head, Avalonia view in an activity; no WebView |

## Scaffold

Install the templates once per machine, **pinned to the Avalonia 11 line this skill teaches**: `dotnet new install Avalonia.Templates::11.3.8`. Pin the SDK with `global.json`. Do not install the templates unversioned: the unversioned pack currently delivers Avalonia 12, whose templates generate net11.0 heads and a different Android bootstrap than this skill teaches — the pin is what makes the scaffold below produce the net9.0 shape. Moving to Avalonia 12 is a re-distill of this skill (new bootstrap, new TFMs), not an in-place upgrade.

```sh
dotnet new avalonia.mvvm -n MyApp            # single-project desktop app (MVVM, CommunityToolkit)
dotnet new avalonia.xplat -n MyApp           # multi-head: shared UI + Desktop/Android/Browser heads
```

Use the cross-platform (`avalonia.xplat`) shape whenever Android or more than one desktop OS is in the matrix:

```
MyApp/
  MyApp/                  # shared: App.axaml, Views/, ViewModels/, Assets/
  MyApp.Desktop/          # desktop head: Program.cs, net9.0, all desktop RIDs
  MyApp.Android/          # Android head: net9.0-android, MainActivity
  MyApp.Tests/            # xUnit; Avalonia.Headless for UI tests
  global.json
```

The shared project holds no platform API. Heads are entry points only: the desktop head calls `BuildAvaloniaApp().StartWithClassicDesktopLifetime(args)`, the Android head's activity derives from the generic `AvaloniaMainActivity<App>` (the Avalonia 11 bootstrap this skill teaches).

## Build, run and test loop

- Desktop inner loop: `dotnet run --project MyApp.Desktop` on the dev host; AXAML Hot Reload / the Avalonia DevTools (F12 in a debug build) for live visual inspection.
- Android loop: `dotnet build -t:Run -f net9.0-android` from the Android head deploys to the attached device or emulator.
- Headless UI tests use `Avalonia.Headless.XUnit`: view-models and rendered views are tested without a display, so the gate runs on a headless Linux host.
- Tests: `dotnet test` — view-model/service tests plus headless UI tests, in the same change as the feature.

Tests land with the code, in the same change, under the estate split — half validation, half adversarial (malformed input, oversized payloads, missing files, hostile paths, wrong-architecture artefacts). `references/framework-docs.md` distils the primary documentation this skill was built from; work from it when the network is down.

## Cross-compilation per platform

Avalonia desktop is ordinary .NET publishing per runtime identifier (RID); there is no C cross toolchain. The Android head is the .NET for Android toolchain, shared with MAUI.

- **Windows:** `dotnet publish MyApp.Desktop -c Release -r win-x64 --self-contained` — a folder with `MyApp.exe`; wrap in an installer only if the brief asks. Framework-dependent publish is allowed only when the target machines are known to carry the runtime.
- **Linux x86_64:** `dotnet publish MyApp.Desktop -c Release -r linux-x64 --self-contained`. Runtime needs on the target: fontconfig and freetype, libX11 and friends for the X11 backend, OpenGL/EGL for Skia hardware rendering (software rendering is the fallback, and is slower — say so if you ship it). Bundle as AppImage/.deb/flatpak when the brief names a distribution form.
- **Linux aarch64:** same command with `-r linux-arm64`. Cross-publishing from an x86_64 host works for managed + Skia native assets because the RID packages carry the ARM64 natives; verify the artefact architecture (`file` on the apphost) before calling it done — a win-x64 apphost in an arm64 folder is the classic silent mix-up.
- **Android:** the `maui-android`-free route — install the Android workload pieces the head needs (`dotnet workload install android`), Android SDK + JDK, then `dotnet publish MyApp.Android -c Release -f net9.0-android`. Signing is the .NET for Android keystore property set (`AndroidSigningKeyStore` and friends), injected from the secret store, never committed; `AndroidPackageFormat` selects APK/AAB. Verify with `apksigner verify`.
- Traps: forgetting `--self-contained` and shipping to a machine with no runtime; Skia native asset missing for a RID (restore must include that RID — publish with `-r` does it, a plain build does not); Linux target missing fontconfig giving blank or box-glyph text.

## Estate defaults

- Code standard: Tiger Style via the sibling tiger-style skill named in the touch map; ponytail — the smallest change that solves the problem, nothing speculative.
- Compose, do not restate, the language sibling family: the fullstack, testing, TDD and red-team skills for this language carry the general build, test and adversarial idiom.
- Tests are wired from day one, half validation / half adversarial. A layer or platform route with no tests is reported as untested, never as passing.
- Toolchains are pinned in the repo (lockfiles, SDK/toolchain pins, a Nix flake where the estate pins the toolchain); nothing is installed globally.
- Bounded work: every loop, retry, queue, payload and build-matrix entry carries a named maximum. Gate commands are bounded and report the numbers from the run that produced them.

## Gate

- `dotnet publish MyApp.Desktop -c Release -r linux-x64 --self-contained` succeeds on the host and the apphost runs `--help`/first-screen headlessly where the app supports it.
- `file` on each published apphost matches its RID's architecture (x86-64, aarch64, PE32+).
- `dotnet test` green, including the headless UI tests.
- Android leg: publish emits an APK and `apksigner verify` passes; if no Android SDK is present on the seat, report the Android leg UNTESTED with that reason, not passed.

## Pitfalls

- **Single-project template for a multi-platform job** — the desktop-only template has no Android head; retrofitting costs more than the xplat scaffold. Catch: choose the head shape from the platform table before scaffolding.
- **RID mix-ups** — publishing without `-r` ships the host's architecture under another platform's name. Catch: `file` check per artefact in the gate.
- **Missing Linux system libraries** — Avalonia's managed code runs, then Skia/X11 loading fails on the target. Catch: name the distro packages in the release notes and test on a clean VM/container of the target distro family.
- **Platform APIs in the shared project** — breaks the other heads at compile time if lucky, at runtime if not. Catch: heads own platform code; shared code takes interfaces.
- **Unsigned Android release** — same failure as every .NET Android route: verify the signature in the gate.

## Guardrails

- Preconditions: the head shape is chosen from the platform table before scaffolding — the multi-head avalonia.xplat shape whenever Android or more than one desktop OS is in the matrix — and the shared project holds no platform API; heads are entry points only.
- Forbidden: the single-project desktop template for a multi-platform job; platform APIs in the shared project; framework-dependent publish to machines not known to carry the runtime; Android signing keys committed instead of injected from the secret store.
- Stop conditions: a publish emits an apphost whose architecture disagrees with its RID, a Skia native asset is missing for a RID, dotnet test or the headless UI tests report, or no Android SDK is present on the seat — that leg stops and is reported failed or UNTESTED with its reason, never passed.
- Owner-escalation acts: moving to a newer Avalonia generation (a re-distill of this skill, not an in-place upgrade), code signing for distribution, and accepting an Android leg untested are the Owner's acts.

## Outputs

- Artefacts: the Avalonia application per claimed target: self-contained publish folders for win-x64, linux-x64 and linux-arm64 (bundled as AppImage/.deb/flatpak where the brief requires), and the signed Android APK/AAB from the Android head.
- Homes: the multi-head project tree (shared UI project, Desktop head, Android head, Tests project, global.json); gate evidence in the calling lane's record.
- Formats: dotnet publish per RID, self-contained; xUnit tests with Avalonia.Headless UI tests; AndroidPackageFormat selecting APK/AAB with the keystore property set injected from the secret store.
- Verification: the Gate: the linux-x64 publish succeeds and the apphost runs headlessly where the app supports it, `file` matches each apphost's RID architecture, dotnet test is green including headless UI tests, and the Android publish's signature passes apksigner verify where the leg runs.
- Failure output: the leg that could not run named with its cause — the Android leg reported UNTESTED when no Android SDK is present, a RID mix-up named — never an artefact described as verified on the publish exit code alone.

---
name: dev-go-wails-build-apps
description: >-
  Build a Wails application: a Go backend with a web frontend
  rendered in the operating system's own WebView — WebView2 on
  Windows, WebKitGTK on Linux — shipping desktop artefacts for
  Windows and Linux x86_64 and aarch64. States the labels
  plainly: the UI is a system WebView, and Wails v3 mobile is
  experimental and outside its stability promise, so Android
  is not a supported cell. Covers wails build, bindings, CGO
  and WebKitGTK dependencies. Trigger keywords: Wails, wails3,
  wails build, WebView2, WebKitGTK, Go desktop frontend.
license: MIT
compatibility: >
  Requires the Go toolchain at the version go.mod declares, the Wails v3 CLI (wails3) with its doctor checks, and the platform WebView dependencies: WebView2 (runtime and SDK) on Windows and WebKitGTK development headers/libraries plus a C toolchain (CGO) on Linux; cross builds need a target C toolchain and sysroot or a target-architecture host. The host-platform artefact must be launch-tested (a virtual display on headless seats).
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# Wails — build Go desktop apps with a system-WebView UI

One job: a Wails application — a Go backend exposing bound methods to a web frontend (any JS framework, or plain HTML/JS), packaged as one desktop binary. Two honesty labels are part of the framework, not fine print. First: **the UI renders in the system WebView** — WebView2 (Chromium) on Windows, WebKitGTK on Linux. That keeps the binary small and the look platform-current, and it means rendering behaviour is the WebView's, not a bundled browser's and not native widgets'. Second: **Android is not a supported cell in this skill.** Wails v3 adds iOS/Android builds, and its own documentation marks mobile **experimental — outside the stability promise**, with API and build process subject to change. The estate rule for experimental cells is to mark them down, not sell them: this skill teaches the desktop matrix as the shipping route and names the v3 mobile experiment for what it is.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes | `.exe` (NSIS installer with `-nsis` where the brief asks) | **System-WebView UI** — WebView2 runtime required on the target (evergreen on current Windows) |
| Linux x86_64 | Yes | binary (package as .deb/AppImage in the app's own packaging step) | **System-WebView UI** — WebKitGTK is a target-machine dependency, not bundled |
| Linux aarch64 | Yes | binary for `linux/arm64` | **System-WebView UI** — same WebKitGTK dependency; cross build needs the ARM64 C toolchain + WebKitGTK sysroot (see cross section) |
| Android | **No — experimental, not supported** | — | Wails v3 mobile exists but is documented EXPERIMENTAL and outside the stability promise. Not a shipping route in this skill. For a Go phone app use `dev-go-fyne-build-apps` |

## Scaffold

Two lines exist; choose by the brief and record the choice — v3 is the current line (application/service model, `wails3` CLI), v2 is the mature line (`wails` CLI, `wails.json`). Commands below are v3; the v2 equivalents are named in `references/framework-docs.md`.

```sh
go install github.com/wailsapp/wails/v3/cmd/wails3@latest
wails3 init -n myapp -t vanilla   # scaffold the app from the named template (or the brief's frontend template)
# Template AUTHORING is a different command — `wails3 generate template` creates a new project template for others to init from; it does not scaffold an app and is never the first step of building one.
```

Layout of record (v3):

```
myapp/
  go.mod
  main.go               # application.New, services registered, window created
  greetservice.go       # the vanilla template's bound service, at the project root; add further Go services beside it (or in a services/ package you create) — all bound to the frontend the same way
  frontend/             # web UI; built by its own toolchain, dist/ embedded
    dist/               # generated — embedded via go:embed, never hand-edited
  build/                # platform packaging assets (icons, info, taskfile)
  Taskfile.yml          # wails3 task entry points (dev / build / package)
```

The Go↔JS boundary is generated bindings: frontend code calls bound service methods through the generated client, never hand-written fetch calls to invented endpoints.

## Build, run and test loop

- Inner loop: `wails3 dev` (v2: `wails dev`) — rebuilds Go, rebuilds the frontend, reloads the WebView; service-signature changes regenerate bindings, and the frontend compile fails until call sites match — that failure is the contract working.
- Go tests are plain `go test ./...` against services with the application harness faked at the boundary; services never import the frontend.
- Frontend tests use the frontend stack's own runner; the estate split applies to both sides (validation + adversarial: malformed binding payloads, oversized events, unknown methods).
- `wails3 doctor` (v2: `wails doctor`) is the environment check of record — run it before diagnosing a build failure as a code failure.

Tests land with the code, in the same change, under the estate split — half validation, half adversarial (malformed input, oversized payloads, missing files, hostile paths, wrong-architecture artefacts). `references/framework-docs.md` distils the primary documentation this skill was built from; work from it when the network is down.

## Cross-compilation per platform

Wails builds are CGO builds: the WebView glue is C (WebView2 headers on Windows, WebKitGTK on Linux), so `CGO_ENABLED=1` and a target C toolchain are required for every non-host target — the same trap class as Fyne, with WebKitGTK as the extra dependency.

- **Windows:** on a Windows host, `wails3 build` / `wails build` produces the `.exe`; `-nsis` (v2 flag; v3 packaging tasks in `build/`) adds the installer. Cross-building Windows from Linux needs MinGW-w64 and the WebView2 headers and is a specialist route — the estate default is a Windows host or CI-class Windows seat for the Windows artefact.
- **Linux x86_64:** host build: install the WebKitGTK development package the line requires (v3 defaults to GTK4 + WebKitGTK 6.0; v2 uses WebKitGTK 4.0/4.1 — the doctor output names the exact packages), then `wails3 task build` / `wails build`. The **target** machine needs the matching WebKitGTK runtime — this is a deployment dependency to state in release notes, not a build detail.
- **Linux aarch64:** build on an ARM64 host, or cross with `CC=aarch64-linux-gnu-gcc` plus an ARM64 sysroot carrying WebKitGTK headers and libraries. Without that sysroot the link fails — that failure is the toolchain telling the truth; do not stub the WebView to make it link.
- **Android:** not built. The v3 experimental route (`wails3 task android:run` class commands, NDK-based, Go compiled as a shared library behind an Android WebView) may be explored in a named experiment with the experimental label in every artefact and report — and is never the answer to a brief that asks for a supported Android app. Route those briefs to Fyne.
- Traps: frontend `dist/` stale or empty in the embed (the app opens blank); bindings generated from a different service shape than the running binary; WebKitGTK major-version mismatch between build host and target.

## Estate defaults

- Code standard: Tiger Style via the sibling tiger-style skill named in the touch map; ponytail — the smallest change that solves the problem, nothing speculative.
- Compose, do not restate, the language sibling family: the fullstack, testing, TDD and red-team skills for this language carry the general build, test and adversarial idiom.
- Tests are wired from day one, half validation / half adversarial. A layer or platform route with no tests is reported as untested, never as passing.
- Toolchains are pinned in the repo (lockfiles, SDK/toolchain pins, a Nix flake where the estate pins the toolchain); nothing is installed globally.
- Bounded work: every loop, retry, queue, payload and build-matrix entry carries a named maximum. Gate commands are bounded and report the numbers from the run that produced them.

## Gate

- `wails3 doctor` clean (or every finding named and owned) on the build seat.
- `go test ./...` green; frontend test runner green where a frontend suite exists.
- Host-platform build produces a binary that launches and renders its first window (under a virtual display on headless seats), with the embedded frontend served — a blank window fails the gate.
- Each cross artefact's architecture verified with `file`; the Android cell is reported EXPERIMENTAL / NOT SUPPORTED with the Fyne route named.

## Pitfalls

- **Selling the WebView as native** — Wails UI is web technology in a system WebView. Catch: the label is in the platform table and in every brief that chooses Wails.
- **Selling v3 mobile as supported** — the project's own docs mark it experimental and outside the stability promise. Catch: Android briefs route to Fyne; experiments are named experiments.
- **WebKitGTK amnesia** — the Linux binary "works on my machine" and fails on a target without the runtime. Catch: the dependency is a release-note line and a doctor/gate check.
- **Hand-edited bindings or dist/** — generated files drift from the services. Catch: regenerate in the build; generated trees are never edited.
- **CGO-free cross-compile attempts** — `CGO_ENABLED=0` cannot link the WebView glue. Catch: target C toolchain + sysroot, or a target-architecture host.

## Guardrails

- Preconditions: the platform table is settled first — which of Windows / Linux x86_64 / Linux aarch64 ship, with the Android cell marked experimental / not supported — and the scaffold route (wails3 init with a named template) is chosen before code is written.
- Forbidden: selling the system-WebView UI as native widgets; listing Wails v3 mobile (Android/iOS) as a supported platform; hand-editing generated bindings or dist/ instead of regenerating; CGO_ENABLED=0 cross-compile attempts for a WebView artefact; stubbing or removing the WebView to force a link.
- Stop conditions: wails3 doctor reports an unowned finding, go test fails, or the host binary does not launch and render its first window (a blank window fails) — the build stops at that gate line instead of being described as built.
- Owner-escalation acts: choosing the shipped platform set, running the v3 mobile experiment under its experimental label, and accepting a doctor finding as a known limitation are the Owner's acts; this skill builds inside the gates and names failures.

## Outputs

- Artefacts: the Wails application — Go services bound through generated bindings, the frontend as scaffolded, the platform table with its honesty labels — plus the built desktop artefacts per claimed platform and the gate evidence (doctor output, go test, launch/render result, per-artefact file checks).
- Homes: the project tree; built artefacts in the project's build/bin tree; gate evidence in the calling lane's record.
- Formats: wails3 doctor, go test ./..., the host-platform build launched and rendering its first window (virtual display on headless seats), and `file` architecture verification per cross artefact, with the Android cell reported EXPERIMENTAL / NOT SUPPORTED and the Fyne route named.
- Verification: the Gate: doctor clean or every finding named and owned, go test green, the host binary launching and rendering, every claimed artefact architecture-verified, and the WebKitGTK runtime stated as a target-machine dependency in the build record.
- Failure output: the failing gate line named with its output — a doctor finding, a blank window, a wrong-architecture artefact — never an app described as built on a partial gate.

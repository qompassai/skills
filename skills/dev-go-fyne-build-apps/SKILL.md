---
name: dev-go-fyne-build-apps
description: >-
  Build a Fyne application in Go: one codebase with native
  OpenGL-rendered widgets shipping on Windows, Linux x86_64,
  Linux aarch64 and Android. Covers the fyne CLI and fyne-cross
  packaging route, FyneApp.toml metadata, Android signing, and
  the real trap — Fyne needs CGO with a target C toolchain, so
  plain GOOS cross-compiles fail. Use when scaffolding,
  extending, or packaging a Fyne desktop or phone app. Trigger
  keywords: Fyne, fyne-cross, fyne package, FyneApp.toml, CGO,
  GOOS GOARCH, Android APK.
license: MIT
compatibility: >
  Requires the Go toolchain, CGO_ENABLED=1 with a C compiler for each target (the fyne-cross prepared-image route, or a hand-assembled target toolchain with sysroot where containers are unavailable), the fyne CLI, and — for Android release — the Android SDK toolchain and signing identity supplied by the Owner. Fyne does not cross-compile as pure Go; a GOOS-only build is not a Fyne artefact.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# Fyne — build Go desktop and Android apps

One job: a Fyne application — Go code, Fyne's own widget set rendered with OpenGL, one codebase for desktop and phone. The Android artefact is a real native app (a Go shared library inside an APK, launched by Fyne's Android activity — not a WebView). The fact that decides every build instruction in this skill: **Fyne uses CGO.** Pure-Go cross-compilation (`GOOS=windows go build`) does not work for Fyne, because the graphics stack calls C libraries (OpenGL, X11/Wayland glue, the Android NDK). Every cross build therefore needs `CGO_ENABLED=1` plus a C compiler for the target — and the supported way to get that without hand-assembling toolchains is **fyne-cross**, which builds inside prepared container images carrying the target compilers. The estate has a no-Docker default for its own services; fyne-cross is the framework's documented route and is used here as a build tool only, with the manual `CC=` route named for seats where containers are not available.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes | `.exe` plus a packaged folder / zip from `fyne package` or fyne-cross (`windows/amd64`) | Native artefact, OpenGL-rendered Fyne widgets; release packaging for public distribution is a Windows-host step per fyne-cross docs |
| Linux x86_64 | Yes | binary in a `.tar.xz` package from `fyne package` / fyne-cross (`linux/amd64`) | Native artefact; needs OpenGL and X11/Wayland runtime libraries on the target |
| Linux aarch64 | Yes | package from fyne-cross (`linux/arm64`) | Native artefact; cross route is fyne-cross — a hand-rolled build needs an aarch64 C toolchain and target sysroot headers |
| Android | Yes | APK from `fyne package -os android` / fyne-cross (`android/arm64` etc.); signed for release | Real native app (Go `.so` in an APK). Not a WebView. AAB/store form follows the Android toolchain, stated in the brief |

## Scaffold

```sh
go install fyne.io/fyne/v2/cmd/fyne@latest        # the fyne CLI (per-machine tool)
go install github.com/fyne-io/fyne-cross@latest   # the cross-packaging route
mkdir MyApp && cd MyApp && go mod init example.com/myapp
# write the minimal main.go (the layout's first source file) BEFORE go get / go mod tidy — with no source file present, go mod tidy prints '"all" matched no packages', prunes the Fyne requirement from go.mod and leaves an empty go.sum, and the first build then fails with 'no required module provides package fyne.io/fyne/v2/app'
cat > main.go <<'EOF'
package main

import (
	"fyne.io/fyne/v2/app"
	"fyne.io/fyne/v2/widget"
)

func main() {
	a := app.NewWithID("com.example.myapp")
	w := a.NewWindow("MyApp")
	w.SetContent(widget.NewLabel("hi"))
	w.ShowAndRun()
}
EOF
go get fyne.io/fyne/v2        # records the Fyne module in go.mod/go.sum — without this step the first build fails on missing go.sum entries
go mod tidy
```

Layout of record:

```
myapp/
  go.mod  go.sum
  main.go               # app.NewWithID, window, widget tree — thin
  FyneApp.toml          # metadata of record: name, ID, version, icon, build number
  Icon.png              # 512x512 source for the generated icons
  internal/ui/          # screens and widgets
  internal/app/         # logic; no fyne imports below this line where avoidable
  internal/app/*_test.go
```

`FyneApp.toml` carries the identity (`[Details] Icon, Name, ID, Version, Build`) — the Android application ID lives there, and changing it after release creates a different app in the store's eyes.

## Build, run and test loop

- Desktop inner loop: `go run .` on the dev host (needs the host C toolchain and GL/X11 dev packages — on Debian-family: `gcc`, `libgl1-mesa-dev`, `xorg-dev`). `fyne serve` / hot reload is not Fyne's model; the loop is run-edit-run, kept fast by keeping `main.go` thin.
- Widget tests use `fyne.io/fyne/v2/test`: `test.NewApp()`, tap and type simulation, and canvas assertions run headless — the gate needs no display.
- Logic tests are plain `go test ./...`; keep Fyne types out of `internal/app` so most tests never touch the toolkit.
- Package early, not at release time: a `fyne package` run per target in the weekly rhythm catches CGO/toolchain drift while it is cheap.

Tests land with the code, in the same change, under the estate split — half validation, half adversarial (malformed input, oversized payloads, missing files, hostile paths, wrong-architecture artefacts). `references/framework-docs.md` distils the primary documentation this skill was built from; work from it when the network is down.

## Cross-compilation per platform

Two routes, chosen per target and stated in the build record: **fyne-cross** (containerised target toolchains; the default for cross builds) and **manual** (`GOOS`/`GOARCH` + `CGO_ENABLED=1` + `CC=<target compiler>` on a prepared host).

- **Windows:** `fyne-cross windows -arch amd64 -app-id com.example.myapp` → `fyne-cross/dist/windows-amd64/`. Manual route: MinGW-w64 compiler as `CC=x86_64-w64-mingw64-gcc`. Note from the fyne-cross docs: release-mode Windows packaging for public distribution is supported on Windows hosts — an internal `.exe` from a Linux host is fine, a signed public installer is a Windows-host, Owner-side step.
- **Linux x86_64:** `fyne-cross linux -arch amd64`, or natively `fyne package -os linux`. Target machines need GL and X11/Wayland runtime libraries; a binary that builds is not a binary that starts — the gate runs it.
- **Linux aarch64:** `fyne-cross linux -arch arm64`. Manual route needs `gcc-aarch64-linux-gnu` plus ARM64 GL/X11 headers in a sysroot — the point where hand-rolling stops being ponytail and fyne-cross earns its place.
- **Android:** `fyne-cross android -arch arm64 -app-id com.example.myapp` (NDK inside the image), or on a host with the Android SDK+NDK installed: `fyne package -os android -appID com.example.myapp`. Release signing uses the separate `fyne release` command — the keystore flags exist ONLY there, not on `fyne package`: `fyne release -os android -keyStore <keystore file> -keyStorePass <password> -keyName <alias> -keyPass <password>`, with the keystore and passwords supplied from the secret store at build time — never in `FyneApp.toml`, never in the repo. Verify the APK signature (`apksigner verify`) in the gate.
- Traps: `CGO_ENABLED=0` (the Go cross-compile default) producing `build constraints exclude all Go files` or missing-C errors; Go and fyne-cross image version drift; icon/metadata read from defaults instead of `FyneApp.toml` when packaging from the wrong directory — always package from the module root.

## Estate defaults

- Code standard: Tiger Style via the sibling tiger-style skill named in the touch map; ponytail — the smallest change that solves the problem, nothing speculative.
- Compose, do not restate, the language sibling family: the fullstack, testing, TDD and red-team skills for this language carry the general build, test and adversarial idiom.
- Tests are wired from day one, half validation / half adversarial. A layer or platform route with no tests is reported as untested, never as passing.
- Toolchains are pinned in the repo (lockfiles, SDK/toolchain pins, a Nix flake where the estate pins the toolchain); nothing is installed globally.
- Bounded work: every loop, retry, queue, payload and build-matrix entry carries a named maximum. Gate commands are bounded and report the numbers from the run that produced them.

## Gate

- `go vet ./...` and `go test ./...` green (headless `test` package tests included), reported from the run.
- `fyne-cross linux -arch amd64` (or the host-native package) produces an artefact that starts on the host class and opens its first window under a virtual display, or the run leg is reported UNTESTED with the reason.
- Artefact architecture checked per target (`file`): PE32+ for Windows, ELF x86-64 / aarch64 for Linux.
- Android leg: an APK is produced and `apksigner verify` passes for release builds; debug-signed artefacts are labelled debug, never shipped as release.

## Pitfalls

- **Assuming pure-Go cross-compile** — the defining Fyne trap. Any instruction that omits CGO and the target C compiler is wrong for this framework.
- **fyne-cross without its container runtime** — the tool is a front end to prepared images; on a seat with no container runtime, use the manual `CC=` route and say so in the build record.
- **App ID drift** — `-app-id` flag, `FyneApp.toml` and the store listing disagreeing. Catch: `FyneApp.toml` is the single source; flags repeat it, never invent it.
- **Keystore passwords in flags history / repo** — signing secrets come from the secret store at build time; shell history is a leak, so use the environment/flag-file route the fyne CLI documents for release builds.
- **GL-less target machines** — servers and minimal VMs without OpenGL cannot run the desktop artefact; report the requirement instead of debugging the app.

## Guardrails

- Preconditions: FyneApp.toml metadata and the platform table are settled first, and the minimal main.go exists before go get / go mod tidy runs (tidy with no source file prunes the Fyne requirement — the proven scaffold trap).
- Forbidden: claiming a pure-Go (CGO_ENABLED=0) cross-compile as a Fyne artefact; shipping a debug-signed Android artefact as a release; hand-assembling a target toolchain silently where the fyne-cross route was the brief; claiming a platform whose artefact was not produced in the gate.
- Stop conditions: vet or tests fail, a claimed artefact is not produced, `file` does not match the claimed architecture, or a release APK fails apksigner verify — the platform cell stops at that line instead of being reported packaged.
- Owner-escalation acts: supplying Android signing keys and store credentials, choosing the shipped platform set, and accepting an UNTESTED run leg as a limitation are the Owner's acts; this skill packages inside the gates and names failures.

## Outputs

- Artefacts: the Fyne application — one Go codebase, FyneApp.toml, native OpenGL-rendered widgets — and the packaged artefacts per claimed platform (Windows .exe/package, Linux packages, signed Android APK), plus the gate report.
- Homes: the project tree; packaged artefacts in the project's package tree; the gate report in the calling lane's record.
- Formats: go vet and go test, fyne-cross (or host-native fyne package) per platform, `file` architecture checks, a virtual-display start of the host artefact or the run leg reported UNTESTED with its reason, and apksigner verify for release APKs.
- Verification: the Gate: vet and tests green, each claimed artefact produced and architecture-checked, the host artefact starting under a virtual display (or UNTESTED named), and release Android artefacts passing apksigner verify with debug artefacts labelled debug.
- Failure output: the failing cell named with its evidence — a missing artefact, a wrong architecture, a debug-signed release — never a matrix described as packaged on partial evidence.

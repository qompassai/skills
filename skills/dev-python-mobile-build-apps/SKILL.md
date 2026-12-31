---
name: dev-python-mobile-build-apps
description: >-
  Build a real Android phone app in Python, choosing between the estate's two routes: Kivy with buildozer (self-drawn OpenGL ES UI, python-for-android packaging) and BeeWare Briefcase with Toga (native platform widgets, Gradle/Chaquopy Android packaging, native desktop installers). Covers what the artefact on each platform really is, scaffolding both routes, the desktop-first test loop, Android signing with the project keystore, and Linux aarch64 host-bound packaging. Use when scaffolding or packaging a Python mobile app, or choosing between Kivy and BeeWare. Trigger keywords: Kivy, buildozer, BeeWare, Briefcase, Toga, Android APK, AAB, python-for-android, mobile app.
license: MIT
compatibility: >
  Requires a Linux build host for Android packaging (WSL2 or a VM on Windows workstations): Kivy route needs buildozer/python-for-android with a host JDK and the SDK/NDK buildozer pins; BeeWare route needs Briefcase with the distro GTK host prerequisites for desktop dev. Releases are signed with the project keystore.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# Python mobile — Kivy/buildozer and BeeWare Briefcase, compared honestly

One job: a real Android phone app written in Python — and the
desktop builds that share its codebase — choosing between the two
estate routes and stating what the artefact on each platform
really is. This skill composes `dev-python-fullstack-build-apps`
and `dev-python-tiger-style-apply-tiger-style`; it replaces
neither. It does not cover PySide6's Android route
(`dev-python-pyside-build-apps`) except to name it as the third
option when the app is already Qt.

**What the artefact really is.** Neither route produces a
Kotlin/Java app, and neither is a WebView wrapper. Both produce a
real, installable, signed APK/AAB that bundles a CPython
interpreter and runs the app's Python code on the device. They
differ in the UI layer:

- **Kivy + buildozer:** the UI is Kivy's own widget toolkit,
  drawn by Kivy itself with OpenGL ES. It looks like Kivy on every
  platform — consistent, fully customisable, and visibly not the
  platform's native widgets. Buildozer drives python-for-android,
  which cross-compiles CPython and the app's native dependencies
  into the package.
- **BeeWare (Toga + Briefcase):** the UI is Toga, which calls the
  platform's **native widgets** (on Android, real Android widgets
  through the Gradle project Briefcase generates, with CPython
  embedded via Chaquopy). The same Briefcase workflow packages
  the codebase for Windows and Linux desktops with native
  installers/packages. Toga's widget set is smaller than Kivy's
  canvas — the price of native.

Choose Kivy for custom-drawn, graphics-heavy or game-like
interfaces and an Android-first target. Choose BeeWare for a
forms-and-controls app that should look native and ship on
desktop from the same tree.

## Platform table

| Platform | Kivy + buildozer | BeeWare Briefcase (+ Toga) |
|---|---|---|
| Windows | App runs under Python on Windows; package with PyInstaller into an `.exe`/folder. No native-widget claim — Kivy draws its own UI. | Briefcase creates a Windows app and a system installer package using native Windows widgets via Toga. Build on a Windows host. |
| Linux x86_64 | App runs under Python; package with PyInstaller on an x86_64 host. | Briefcase builds a system package for the host distro family (deb/rpm; Flatpak/AppImage routes per Briefcase config). Native GTK widgets via Toga on Linux. |
| Linux aarch64 | Runs on aarch64 Python; PyInstaller artefact built on a native aarch64 host (no cross-compile). Native-extension deps need aarch64 wheels or a target build. | Briefcase Linux packaging is host-bound: build on a native aarch64 host for the target distro. Same wheel caveat for dependencies. |
| Android | **Real signed APK/AAB** via buildozer (Linux host; Windows only via WSL2/VM). Kivy-drawn UI, bundled CPython — real app, not native widgets, not a WebView. | **Real signed APK/AAB**: Briefcase generates a Gradle project (Chaquopy embeds CPython) and packages a signed bundle. Toga renders with native Android widgets. |

## Scaffold

Kivy route:

```bash
uv init myapp && cd myapp
uv add kivy
uv add --dev buildozer
uv run buildozer init        # writes buildozer.spec
# entry point: main.py at the project root (buildozer requires it)
```

BeeWare route:

```bash
uv tool install briefcase
briefcase new                # answers: GUI toolkit = Toga FIRST (the wizard asks it first), then formal name, app name, bundle id
cd myapp
briefcase dev                # run in dev mode
```

**Host prerequisite for `briefcase dev` on Linux (install
first):** on a stock Linux host the dev loop stops until the
distro's GTK system packages are present — they are a host
(sudo) act, not a Python dependency, and Briefcase cannot
install them for you. Debian/Ubuntu form:

```bash
sudo apt install gir1.2-gtk-3.0 libcanberra-gtk3-module \
  libgirepository1.0-dev libgirepository-2.0-dev \
  libcairo2-dev pkg-config python3-dev
```

(the GTK 3 runtime binding, the canberra GTK module, and
the PyGObject build dependencies; other distros install
the same components under their own package names). Only
then is `briefcase dev` the plain next step. Version-drift
trap: BOTH girepository dev packages are named on purpose —
older Briefcase/PyGObject generations build against
`libgirepository1.0-dev`, while Briefcase 0.4.8 stops with
`Unable to build … Run: sudo apt install
libgirepository-2.0-dev` until the 2.0 package is present.
The 1.0/2.0 split moves with the Briefcase/system
generation; when `briefcase dev` names a missing package,
install exactly what it names and expect this set to drift.

Layout, both routes: application code in one package imported by
a thin `main.py` (Kivy) or the Briefcase app module; UI
construction separated from logic; logic modules free of UI
imports and unit-tested as plain Python. Assets (images, fonts,
data) inside the package tree, referenced relative to the app —
never by absolute host paths, which do not exist on the phone.
A cold reader starts here: scaffold one route only, run it on
desktop, and only then configure the Android build.

## Build/run/test loop

- Desktop dev loop first, on both routes: the app must run and be
  tested on desktop before any phone build is attempted — the
  phone toolchain is the slowest, least debuggable surface.
  Kivy: `uv run python main.py`. BeeWare: `briefcase dev`.
- Tests from day one: `uv run pytest` over the logic layer, plus
  widget-construction smoke tests that build the UI headlessly
  where the toolkit allows. The estate split applies: half
  validation (screens build, navigation works, data round-trips),
  half adversarial (empty and oversized data, permission denied,
  storage unavailable, lifecycle interruption — pause, resume,
  rotation on Android). On-device lifecycle behaviour is tested
  on a device or emulator before release, not assumed from
  desktop runs. See `dev-python-testing-write-tests`.
- Android dev loop: Kivy — `uv run buildozer android debug deploy
  run` to a connected device. BeeWare — `briefcase create
  android`, then `briefcase build android`, then
  `briefcase run android`.

## Cross-compilation per platform

- **Android via buildozer:** Linux host is the supported route
  (Windows hosts use WSL2 or a VM; budget for it, do not discover
  it mid-release). buildozer downloads and pins its own Android
  SDK/NDK only — it does NOT download a JDK: a host JDK
  (JDK 17 or newer, with `JAVA_HOME` set) must already be
  installed before the first Android build, or the Gradle
  step has nothing to run on. `buildozer.spec` carries the package name,
  version, permissions, `android.archs` (ship `arm64-v8a` at
  minimum) and the requirements list — every requirement with a
  native part needs a python-for-android recipe, and a requirement
  without one fails the build, late. The first build is long
  (toolchain download plus CPython cross-compile); later builds
  reuse it. Release: `uv run buildozer android release`, then sign
  with the project keystore — a debug-signed APK is never a
  release.
- **Android via Briefcase:** `briefcase create android` generates
  the Gradle project; `briefcase build android` builds it;
  `briefcase package android --keystore <path> --key-alias
  <alias>` produces the signed AAB for the Play Store. Briefcase
  provisions its own JDK and Android SDK. The signing identity is
  the project's upload keystore, credentials from the estate
  secret store.
- **Windows:** Kivy — PyInstaller on a Windows host. BeeWare —
  `briefcase create windows`, `briefcase build windows`,
  `briefcase package windows` on a Windows host, producing the
  installer package. Neither route cross-compiles from Linux.
- **Linux x86_64 / aarch64:** as the platform table states —
  host-bound packaging on both routes; aarch64 artefacts are
  built on aarch64 hosts (or emulation), and any dependency with
  a native extension needs an aarch64 wheel or a target build.
  Note the asymmetry: the Android build is a cross-compile from
  the Linux host regardless of the desktop cells.

## Estate defaults

Tiger Style: named bounds on asset sizes, list lengths and
background work; storage and permission failures handled as
named states, never tracebacks. Ponytail: one route per app —
do not scaffold both toolchains "just in case"; the route choice
is recorded with its reason. uv everywhere for the Python side;
never pip. Where a proven hot path needs Rust, a maturin-built
extension can ship inside a Kivy/python-for-android build only
with a recipe that builds it for Android — treat that as a
project of its own, not a default; on the BeeWare route, prefer
pure-Python dependencies. Siblings composed:
`dev-python-fullstack-build-apps`,
`dev-python-tiger-style-apply-tiger-style`,
`dev-python-testing-write-tests`, `dev-python-uv-release-package`.

## Gate

- The project's locked environment (`uv sync --frozen`, or the
  Briefcase project's environment) succeeds from a clean checkout.
- `uv run pytest` green on the logic layer and UI smoke tests.
- Desktop artefact for the chosen route builds and launches.
- Android: the release build completes, is signed with the
  project keystore, and the signed APK/AAB installs and launches
  on a device or emulator, surviving a pause/resume cycle —
  reported from that run, with route, arch (`arm64-v8a`) and
  signing stated.
- A platform or route not exercised is reported as untested.

## Pitfalls

- **"Native" claimed for Kivy** — Kivy's UI is self-drawn. It is
  a real app; it is not native widgets. Say which one shipped.
- **Requirement without a recipe (buildozer)** — a PyPI package
  with native code and no python-for-android recipe fails the
  Android build after the desktop build passed. Catch: check
  recipes for every requirement before scaffolding the app
  around it.
- **Absolute paths and desktop assumptions** — host file paths,
  desktop screen sizes, always-on windows: all false on a phone.
  Catch: package-relative assets, lifecycle tests on device.
- **Windows host for buildozer** — the Android build is a Linux
  route (WSL2/VM on Windows). Catch: plan the build host first.
- **Debug-signed release** — on either route. Catch: signing is
  a gate step with the project keystore, verified by installing
  the signed artefact.
- **Missing host prerequisites** — no host JDK for the
  buildozer route (buildozer provisions SDK/NDK, never a
  JDK), or the distro GTK packages missing for
  `briefcase dev` on Linux: both stop the route before any
  project code runs. Catch: the prerequisite steps in
  Scaffold and Cross-compilation, checked first.
- **Two toolchains, one app** — Kivy and Briefcase scaffolds in
  one tree drift apart. Catch: one route, recorded.

## Guardrails

- Preconditions: a phone app to scaffold or package, with the route (Kivy/buildozer or BeeWare Briefcase/Toga) chosen and its reason recorded
- Forbidden: describing Kivy's self-drawn UI as native widgets, or either route's artefact as a Kotlin/Java app or a WebView wrapper; shipping a debug-signed APK; claiming Android support from a desktop-only run
- Stop conditions: the signed artefact does not install and launch on a device or emulator, or does not survive pause/resume — the platform claim stops at untested
- Owner-escalation acts: choosing the project's signing keystore and any store-submission act — Owner acts, named in the packaging output

## Outputs

- Artefacts: the application: desktop builds sharing the codebase, and the signed Android APK/AAB from the chosen route, with logic in UI-free modules and pytest tests
- Homes: the project tree under work; the keystore stays in its project home, never in the repo
- Formats: Kivy route: buildozer release for arm64-v8a with declared permissions; BeeWare route: Briefcase packaging with native Toga widgets — each described as what it really is
- Verification: desktop dev loop verified first, then the signed artefact installed and launched on a device or emulator and surviving pause/resume, reported from that run
- Failure output: the failing build or launch step and its output; Android not yet built is reported as not yet built, never as supported

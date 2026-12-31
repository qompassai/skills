---
name: dev-python-pyside-build-apps
description: >-
  Build a PySide6 Qt application in the estate shape: uv-managed project, main.py entry, Widgets or Qt Quick interface over Qt-free logic modules, pytest-qt tests running headless from day one, and pyside6-deploy standalone packaging for Windows and Linux. Covers the pyside6-android-deploy route with its maturity stated: Unix host only, pinned NDK, subset of Qt modules, signed APK/AAB output. Use when scaffolding, extending, or packaging a PySide6 desktop app, or evaluating its Android route. Trigger keywords: PySide6, Qt for Python, pyside6-deploy, pyside6-android-deploy, Qt Widgets, QML, desktop GUI.
license: MIT
compatibility: >
  Requires Python managed by uv with PySide6, pytest-qt under QT_QPA_PLATFORM=offscreen, and pyside6-deploy for desktop packaging. The Android route (pyside6-android-deploy) works only from a Unix host with JDK 17+, the Android SDK, the NDK version pinned for the PySide6 version, and an entry point named main.py.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# PySide6 — build the desktop (and young Android) Qt app, estate shape

One job: a Qt 6 desktop application written in Python with PySide6
— Widgets or Qt Quick/QML interface, signals and slots, Qt's model
classes for data — packaged as a standalone desktop artefact with
`pyside6-deploy`, with an Android route whose maturity is stated
plainly below. This skill composes
`dev-python-fullstack-build-apps` and
`dev-python-tiger-style-apply-tiger-style`; it replaces neither.
For C++ Qt, see `dev-cpp-qt-build-apps` — this skill is the Python
binding only.

**Android maturity, up front:** `pyside6-android-deploy` is the
official Qt for Python route and it produces a real APK/AAB — a
bundled CPython interpreter plus cross-compiled PySide6/shiboken6
wheels running the app's own Qt UI, not a WebView wrapper. It is
also a young route: it works only from a Unix (Linux/macOS) host,
supports a subset of Qt modules, pins exact NDK/SDK versions, and
the entry point must be a file named `main.py`. Treat Android as a
target you verify per app, not a checkbox.

## Platform table

| Platform | Supported? | Artefact form | Honesty label |
|---|---|---|---|
| Windows | Yes | Standalone executable / app folder from `pyside6-deploy` (Nuitka-based); installer is an Owner-side packaging step | — |
| Linux x86_64 | Yes | Standalone binary / app folder from `pyside6-deploy`; bundle as AppImage/deb outside this skill's gate | — |
| Linux aarch64 | Yes, with a wheel check | Same standalone form, built on a native aarch64 host; first confirm the pinned PySide6 release ships a Linux aarch64 wheel, else build Qt for Python from source on the target | Wheel availability is per-release — verify, never assume |
| Android | Yes — **young route** | Signed APK/AAB from `pyside6-android-deploy` (buildozer/python-for-android under the hood), built from a Linux/macOS host only | Young: subset of Qt modules, pinned NDK, `main.py` entry; real native Qt app, not a WebView |

## Scaffold

```bash
uv init myapp && cd myapp
uv add pyside6
```

Layout: `main.py` at the project root (required name for the
Android route — keep it even for desktop-only apps so the route
stays open); UI definitions in `app/` (`main_window.py`, QML under
`app/qml/` where Quick is used); logic in plain Python modules
with no Qt imports where the logic allows it, so it is testable
headless. `.ui` files are compiled with `pyside6-uic`, `.qrc`
resource files with `pyside6-rcc`; generated files are build
outputs, regenerated in the build, not hand-edited. A cold reader
starts here: create the tree below, put a minimal `MainWindow` in
`app/main_window.py`, and run step one of the loop.

## Build/run/test loop

- Dev: `uv run python main.py`. Designer for `.ui` work:
  `uv run pyside6-designer`.
- Import path: add to `pyproject.toml`
  `[tool.pytest.ini_options]` with `pythonpath = ["."]`.
  `uv init` does not put the project root on pytest's import
  path, so the root-level `app/` package is not importable
  from tests (`ModuleNotFoundError: No module named 'app'`)
  until this is set. It is part of the scaffold.
- Tests from day one: `uv add --dev pytest pytest-qt` and run
  headless with the offscreen platform:
  `QT_QPA_PLATFORM=offscreen uv run pytest`. pytest-qt drives real
  widgets; the estate split applies — half validation (signals
  fire, models hold the right rows, views update), half
  adversarial (empty and oversized model data, files that fail to
  load, slots receiving out-of-range values, window close with
  unsaved state). Qt-free logic modules are tested without a
  QApplication at all. See `dev-python-testing-write-tests`.
- Threads: long work goes to a `QThread`/worker object with
  signals back to the GUI thread; widgets are only touched from
  the GUI thread. That rule is a correctness gate, not style.

## Cross-compilation per platform

- **Deploy prerequisite (uv/pip collision — read first):**
  `pyside6-deploy` shells out to `python -m pip freeze`, and
  a uv-managed venv contains no pip, so the deploy command
  below dies in a plain uv project with
  `RuntimeError: [DEPLOY] Command '.../.venv/bin/python -m
  pip freeze' failed`. Cure, proven: `uv add --dev pip`
  before the deploy step. That is the one deliberate
  exception to this skill's uv-only rule — pip is installed
  as a dev dependency because the deploy tool requires it,
  never used to install the project's own dependencies.
- **Windows:** `uv run pyside6-deploy main.py` reads
  `pysidedeploy.spec` and produces the standalone executable
  (Nuitka under the hood). Trap: missing Qt plugins (platforms,
  imageformats, sqldrivers) only show up on a clean machine —
  test the artefact on a machine/VM without Qt installed.
- **Linux x86_64:** same `pyside6-deploy` route on a Linux host;
  the artefact links the host's glibc, so build on the oldest
  glibc you intend to support.
- **Linux aarch64:** build on a native aarch64 host. First check:
  does the pinned PySide6 version publish a Linux aarch64 wheel?
  Wheel coverage has varied by release; if the wheel is absent,
  the route is building Qt for Python from source on the target —
  say so in the plan before promising the platform. Do not pass
  off an x86_64 artefact as an aarch64 build.
- **Android:** from a Linux (or macOS) host only — never a Windows
  host. Prerequisites per the Qt for Python docs: JDK 17 or
  later, the Android SDK, and the exact NDK the current docs pin
  (the docs pin NDK r28c, `28.2.13676358`, for the current release
  line; confirm against the docs for your pinned PySide6 version,
  because this pin moves). The route, as numbered steps —
  every step is required, and the bare command alone fails:

  1. Do NOT fetch the wheels with `qtpip` — that is the
     commercial-license trap. `qtpip` is Qt's commercial
     wheel installer (a separate package; the Qt for Python
     Commercial Use docs describe it as requiring a Qt
     commercial license, detected via MaintenanceTool
     credentials). On an open-source install,
     `qtpip download PySide6 --android --arch aarch64`
     stops with `[ERROR] Commercial License NOT found` /
     `No Commercial License found. Use MaintenanceTool to
     generate local credentials`, downloads NO wheels —
     and still exits 0. Never gate this step on an exit
     code; gate it on the wheel files existing (step 2).
     (It also loads system Qt runtime libraries, so a
     `libdouble-conversion.so.3`-style load error is the
     other way it dies on a bare host.) Reserve `qtpip`
     for hosts that actually hold a commercial license.
  2. Fetch the Android wheels from the Qt for Python
     downloads page — the docs' first-listed route, and
     the one that works for open-source (LGPL/GPL) use.
     From `https://download.qt.io/official_releases/QtForPython/`
     take, for your pinned PySide6 version and device arch
     (`aarch64` or `x86_64`), BOTH Android wheels:
     `pyside6/` → the `*android_aarch64.whl` PySide6 wheel
     (e.g. `pyside6-6.12.1-6.12.1-cp310-abi3-android_aarch64.whl`)
     and `shiboken6/` → the matching `*android_aarch64.whl`
     shiboken6 wheel of the same version. The deploy
     command needs both paths. Then verify — this
     existence check, not any tool's exit code, is the
     step's gate:

     ```bash
     ls -l *android_aarch64.whl
     # must list BOTH wheels, non-empty: the PySide6 wheel
     # (tens of MB) and the shiboken6 wheel, same version.
     # Zero or one file here means the fetch failed,
     # whatever any command's exit code said.
     ```
  3. Install the deploy tool's own dependencies, which it
     refuses to run without (`jinja2`, `pkginfo`, `tqdm` —
     its `requirements-android.txt`):
     `uv add --dev jinja2 pkginfo tqdm`.
  4. Name the entry point `main.py`, then run the deploy
     with the required wheel arguments — the bare
     `--name main` form fails verbatim with
     `--wheel-pyside, --wheel-shiboken are required`:

     ```bash
     uv run pyside6-android-deploy --name main \
       --wheel-pyside <path-to-PySide6-android-wheel> \
       --wheel-shiboken <path-to-shiboken6-android-wheel> \
       --ndk-path <path-to-NDK-r28c> --sdk-path <path-to-Android-SDK>
     ```

     (`--ndk-path`/`--sdk-path` may be omitted only when the
     pyside-setup download script's cache already holds them.)
     The tool drives buildozer/python-for-android and emits
     the `.apk`/`.aab` in the project tree. Supported Qt modules on Android are a subset
  (QtCore, QtGui, QtWidgets, QtNetwork, QtOpenGL, QtQml, QtQuick,
  QtQuickControls2 and others per the docs list for your version);
  an app using an unsupported module does not deploy. Signing:
  release builds are signed with the project's own keystore
  (credentials from the estate secret store); never ship a
  debug-signed or unsigned release build.

## Estate defaults

Tiger Style: bounded model sizes and worker queues, explicit
error signals instead of silent failure, no widget mutation off
the GUI thread. Ponytail: Qt's own classes (models, network,
settings) before third-party packages; one deploy tool
(`pyside6-deploy`), not a hand-rolled freezer, unless the gate
proves it cannot carry the app. uv everywhere; never pip. A Rust
extension via maturin is the route for a proven hot path, called
from the logic layer, never from widget code. Siblings composed:
`dev-python-fullstack-build-apps`,
`dev-python-tiger-style-apply-tiger-style`,
`dev-python-testing-write-tests`, `dev-python-uv-release-package`.

## Gate

- `uv sync --frozen` succeeds from a clean checkout.
- `QT_QPA_PLATFORM=offscreen uv run pytest` green.
- `uv run pyside6-deploy main.py` produces the desktop artefact,
  and the artefact launches on a clean environment (no Qt on the
  path) — reported from that run.
- Android, where claimed: both downloaded Android wheel files
  (PySide6 + shiboken6, same version) exist on disk — checked
  by listing them, never by a fetch command's exit code —
  `pyside6-android-deploy` completes and
  the signed APK/AAB installs and launches on a device or
  emulator — reported from that run, with the NDK version used.
- A platform not exercised is reported as untested, not passing.

## Pitfalls

- **Works on my machine** — dev machine has Qt; the artefact
  misses a plugin. Catch: clean-environment launch in the gate.
- **GUI-thread blocking** — a slow load freezes the window. Catch:
  worker threads with signals; test with a slow fixture.
- **Android assumed from desktop success** — unsupported module,
  wrong NDK, entry not named `main.py`, Windows host: each fails
  the Android build independently. Catch: run the Android route
  early on a skeleton before the app grows.
- **aarch64 wheel assumed** — see Cross-compilation; verify per
  pinned release.
- **Hand-edited generated code** — `pyside6-uic` output edited,
  then lost on regeneration. Catch: subclass, never edit.
- **Unsigned/debug release APK** — never distributed; signing is
  part of the release gate.
- **Deploy tool vs uv venv** — `pyside6-deploy` needs pip
  inside the venv (it runs `python -m pip freeze`); a uv
  venv has none. Catch: `uv add --dev pip` before deploying
  (see Cross-compilation).
- **Android route's missing steps** — the deploy tool's own
  deps (`jinja2`/`pkginfo`/`tqdm`) missing, or the deploy
  command run without `--wheel-pyside`/`--wheel-shiboken`:
  each stops the route independently. Catch: the numbered
  steps in Cross-compilation, in order.
- **qtpip commercial-license trap** — `qtpip download`
  requires a Qt commercial license; on an open-source
  install it prints `Commercial License NOT found`,
  downloads nothing, and exits 0. Catch: fetch both wheels
  from the Qt for Python downloads page instead, and check
  the wheel files exist — never trust the exit code.

## Guardrails

- Preconditions: a Qt application to scaffold, extend or package, with its interface form (Widgets or Qt Quick/QML) and target platforms named
- Forbidden: testable logic inside window or handler code where pytest-qt cannot reach it; unbounded widget items where a bounded Qt model belongs; claiming the Android route from a Windows host; shipping a debug-signed APK as a release
- Stop conditions: a gate step fails (uv sync --frozen, offscreen pytest, pyside6-deploy launch in a clean environment) — the artefact does not count until the full gate passes
- Owner-escalation acts: signing the release build and choosing the estate's standard runtime — Owner-side acts, named in the packaging output

## Outputs

- Artefacts: the PySide6 application: main.py entry, Widgets or QML interface over Qt-free logic modules, pytest-qt tests, and the pyside6-deploy standalone artefact (plus the Android APK/AAB where that route is exercised)
- Homes: the project tree under work; packaging output beside the project it packages
- Formats: signals and slots over Qt model classes with named size bounds; Android output only via pyside6-android-deploy with the Android wheels, signed with the project keystore
- Verification: uv sync --frozen, pytest-qt green under QT_QPA_PLATFORM=offscreen, and the deployed artefact launched in a clean environment — Android verified by install and launch on a device or emulator
- Failure output: the failing gate step on the named target; a route not exercised is reported as untested with its limits stated, never as supported

---
name: dev-cpp-qt-build-apps
description: >-
  Build a GUI application in C++ with Qt 6: CMake with qt_standard_project_setup and qt_add_executable, Widgets or Quick/QML, Qt Test under CTest with the offscreen platform, and an ASan/UBSan host gate. Covers Windows deployment with windeployqt, Linux x86_64, Linux aarch64 cross-compilation with a host Qt plus a target Qt (no official prebuilt aarch64 kit, stated), and Qt for Android as a real native app: qt-cmake with the Android kit, SDK and NDK, apk and aab targets, and keystore signing verified with apksigner. Use when scaffolding, extending, cross-compiling or packaging a Qt 6 C++ app for desktop or Android. Trigger keywords: Qt6, qt-cmake, Qt for Android, windeployqt, androiddeployqt, QML, qt_add_executable, AAB.
license: MIT
compatibility: Requires CMake and a Qt 6 kit (the estate apt route delivers Qt 6.4.2; this skill's docs were distilled from Qt 6.12 — APIs newer than the installed kit must be checked against it or a newer kit installed and pinned), a host Qt plus a target Qt for every cross build, and — for Android — the Qt for Android kit with its documented Android SDK, NDK and JDK.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# Qt 6 in C++ — desktop and Android GUI apps

One job: a GUI application in C++ against Qt 6 — Widgets or
Quick/QML — built with CMake, tested with Qt Test under CTest,
shipped as a Windows bundle, Linux binaries for x86_64 and
aarch64, and a **real native Android app**: Qt for Android
compiles the same C++ into an APK/AAB whose UI is Qt itself,
not a WebView. This is the estate's default route when one C++
codebase must reach desktop and phone.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows 11 | Yes | `.exe` plus Qt DLLs/plugins from `windeployqt`, as a folder or installer | Native app. Code signing for distribution is Owner-side |
| Linux x86_64 | Yes | Binary plus the Qt libraries/plugins it needs (distro package, or a self-contained bundle) | Native app, first-class platform |
| Linux aarch64 | Yes | Same forms, cross-built | Native, but there is no official prebuilt Qt kit for Linux-aarch64 targets: you cross-build Qt itself for the target (with a host Qt) or use the target distro's Qt in a sysroot. Budget for the Qt build |
| Android | Yes | Signed APK (device install) / signed AAB (Play) per ABI, built with `qt-cmake` + Gradle packaging | Real native app: C++ and Qt libraries inside the package, Qt renders the UI. A small Java/Kotlin shim and the Qt Android platform plugin are part of every Qt Android app — that is the platform model, not a wrapper |

## Scaffold

CMake with Qt's project setup is the only scaffold this skill
teaches (qmake is legacy; do not start new work on it):

Install-route honesty: this skill's docs were distilled from
Qt 6.12, but the estate apt route (`qt6-base-dev` on Ubuntu
24.04) delivers **Qt 6.4.2**. Everything taught here
(`qt_standard_project_setup`, `qt_add_executable`, the signing
variables) exists in 6.4.2; where a 6.12 doc names a newer API,
check it against the installed kit before using it, or install
the newer kit and pin `qt_dir` to it.

```sh
mkdir myapp && cd myapp
# CMakeLists.txt, src/main.cpp, src/mainwindow.*, qml/, tests/, android/
cmake -S . -B build -DCMAKE_PREFIX_PATH=$QT_DIR
cmake --build build
./build/myapp
```

`CMakeLists.txt` calls `qt_standard_project_setup()` and
`qt_add_executable(myapp ...)`; QML modules go through
`qt_add_qml_module`. Layout: `src/` for C++ (model/logic classes
kept free of widget code where practical), `qml/` for Quick UI,
`android/` for the Android package source directory
(`AndroidManifest.xml`, Gradle files, icons) referenced by
`QT_ANDROID_PACKAGE_SOURCE_DIR`, `tests/` for Qt Test classes
registered with `add_test` so CTest runs them.

## Build, run, test loop

- Dev loop: configure once per target directory, build, run.
  For QML, a QML lint pass (`qmllint`) on changed files is
  part of the loop, not a release extra.
- Tests: Qt Test (`QTEST_MAIN`, `QCOMPARE`/`QVERIFY`) for logic
  and model classes; GUI tests drive widgets offscreen via the
  environment variable `QT_QPA_PLATFORM=offscreen` so they run
  headless under CTest. Do NOT pass `-platform offscreen` as a
  Qt Test argument — the test binary rejects it ("Unknown
  option: '-platform'"); the env-var form is the working one.
  Android-only behaviour (permissions, lifecycle, intents) is
  tested on a device or emulator through `adb` — there is no
  host substitute, and untested-on-device is reported as such.
- Tests land with the feature, half validation (model updates,
  navigation, state restore) and half adversarial (empty and
  malformed data files, permission denied on Android, lifecycle
  kill-and-restore, oversized input rejected at the boundary).

## Estate defaults

- **Tiger Style, C/C++ profiles.** Follow `dev-cpp-tiger-style-apply-tiger-style`
  for the code standard: bounded loops and buffers with named
  `*_MAX` constants, explicit error handling on every call that can
  fail, assertions for programmer errors, and no hidden global state.
  Ponytail applies: the smallest change that solves the problem,
  nothing speculative, no framework inside the framework.
- **Sanitizers are part of the gate, not an afterthought.** A debug
  build with AddressSanitizer and UndefinedBehaviorSanitizer runs the
  test suite before any release build is believed (flags per skill
  below).
- **Tests from day one, half validation / half adversarial.** Every
  feature lands with its tests in the same change, wired through
  CTest (`ctest --output-on-failure`) or the framework's test runner
  named below. Compose `dev-cpp-testing-write-tests` and
  `dev-cpp-fullstack-build-apps`; this skill does not restate them.
- **Toolchains pinned.** Where the estate pins a toolchain, pin it in
  the project (Nix flake at the project root, a Meson native/cross
  file, or a CMake toolchain file in the repo) — never rely on
  whatever compiler happens to be on `PATH`. No Docker, no paid
  services, free and open tooling only.

For Qt specifically: the host gate build carries
`-fsanitize=address,undefined` with the offscreen Qt Test run
under it. Qt's own containers hide some defects from ASan;
where a defect class matters, the adversarial tests, not the
sanitizer, are the evidence.

## Cross-compilation per platform

Qt cross builds always need **two** Qt builds in view: a host
Qt (its `moc`, `rcc`, `uic` and `androiddeployqt` run on the
build machine) and a target Qt. Qt's wrapper scripts encode
this — use them instead of hand-rolling toolchain files.

- **Windows:** native MSVC or MinGW kit on Windows, or the
  MinGW cross route from Linux per `dev-c-cross-build-apps`
  with a Qt built for that target. Deploy with
  `windeployqt --release build/myapp.exe` into the bundle
  directory; the trap is a bundle that runs on the dev machine
  because Qt is on its `PATH` — test in a clean VM/folder with
  no Qt installed.
- **Linux aarch64:** configure the app against a target Qt:
  either a Qt you cross-built (`-qt-host-path <host-qt>
  -xplatform linux-aarch64-gnu-g++` in Qt's own configure, per
  Qt's build-from-source docs) or the aarch64 distro Qt inside
  the sysroot named by your CMake toolchain file. Point
  `CMAKE_PREFIX_PATH` at the target Qt, never the host's, and
  confirm the configure log resolved target `Qt6Config.cmake`.
- **Android:** install the Qt for Android kit for the ABI
  (`arm64-v8a` for phones) plus the Android SDK and NDK the
  kit requires; JDK is needed for the Gradle packaging step.
  Build from the command line with the kit's wrapper:

  ```sh
  $QT_ANDROID_DIR/bin/qt-cmake \
    -DANDROID_SDK_ROOT=$ANDROID_SDK_ROOT \
    -DANDROID_NDK_ROOT=$ANDROID_NDK_ROOT \
    -S . -B build-android -GNinja
  cmake --build build-android            # the app library
  cmake --build build-android --target apk   # unsigned/debug package
  cmake --build build-android --target aab   # bundle form
  ```

  Release signing: set `QT_ANDROID_SIGN_APK` /
  `QT_ANDROID_SIGN_AAB` and supply the keystore through the
  four environment variables Qt's publishing docs name —
  `QT_ANDROID_KEYSTORE_PATH`, `QT_ANDROID_KEYSTORE_ALIAS`,
  `QT_ANDROID_KEYSTORE_STORE_PASS`,
  `QT_ANDROID_KEYSTORE_KEY_PASS` — the keystore held outside
  the repo and the passwords never committed.
  Traps that bite: host and target Qt versions drifting apart;
  an NDK newer than the Qt kit supports (the kit's documented
  NDK is the pin, not the newest); multi-ABI builds attempted
  without `QT_ANDROID_BUILD_ALL_ABIS` / `QT_ANDROID_ABIS`;
  and a debug-signed APK presented as a release artefact.

## Gate

Bounded, host platform first, then each claimed target:

```sh
cmake -S . -B build-asan -DCMAKE_BUILD_TYPE=Debug \
  -DCMAKE_CXX_FLAGS='-fsanitize=address,undefined'
cmake --build build-asan
QT_QPA_PLATFORM=offscreen ctest --test-dir build-asan --output-on-failure   # Qt Test, offscreen via env var
# Android, when claimed:
cmake --build build-android --target apk
$ANDROID_SDK_ROOT/build-tools/<ver>/apksigner verify --print-certs build-android/android-build/build/outputs/apk/release/*.apk
```

Report results from the runs, including which targets were
configured against which Qt kit. A target not built is
reported as not built.

## Pitfalls

- **Host Qt leaking into a target build** — `CMAKE_PREFIX_PATH`
  pointing at the desktop kit. Catch: per-target build
  directories and the configure-log check.
- **The bundle that only runs at home** — missing plugins
  (platform, image formats, TLS) that `windeployqt` /
  `androiddeployqt` exist to collect. Catch: deploy into a
  clean directory and run there, every release.
- **Treating Android as a recompile** — permissions, lifecycle
  and the manifest are part of the app. Catch: the `android/`
  package source is reviewed code, and device tests are in
  the loop.
- **QML/C++ boundary drift** — properties renamed on one side.
  Catch: `qmllint` in the loop and a Qt Test that loads the
  root QML object offscreen.
- **Unsigned or debug-signed release artefacts** — Catch: the
  gate verifies the release APK signature with `apksigner`.

## Guardrails

- Preconditions: the scaffold is CMake with qt_standard_project_setup and qt_add_executable (qmake is legacy and never a start), model/logic classes are kept free of widget code where practical, and GUI tests run offscreen via QT_QPA_PLATFORM=offscreen — never the rejected -platform test argument.
- Forbidden: starting new work on qmake; CMAKE_PREFIX_PATH pointing at the host Qt for a target build; keystore passwords committed (the keystore lives outside the repo); an unsigned or debug-signed APK presented as a release artefact.
- Stop conditions: dependency resolution finds no Qt for a claimed target, the configure log shows the host Qt resolved for a target, the offscreen CTest run fails, or apksigner verification fails — that target stops and is reported not built, not tested, or not signed, as the case is.
- Owner-escalation acts: code signing for distribution, choosing and provisioning a newer Qt kit, and accepting an Android build untested on a device are the Owner's acts; this skill builds and verifies inside the named kit.

## Outputs

- Artefacts: the Qt 6 application per claimed target: the Windows bundle from windeployqt, the Linux x86_64 and aarch64 binaries with their Qt libraries/plugins, and the signed Android APK/AAB per ABI.
- Homes: the CMake project (src/, qml/, tests/, android/ package source); bundles at the project's packaging home; gate evidence in the calling lane's record.
- Formats: CMake with qt_add_executable / qt_add_qml_module; Qt Test classes registered with add_test under CTest; QT_ANDROID_SIGN_APK / QT_ANDROID_SIGN_AAB with the keystore supplied by environment.
- Verification: the Gate: the ASan/UBSan host build's offscreen ctest all-pass, qmllint clean on changed QML, `file` naming the target architecture on cross artefacts, a clean-directory bundle run, and apksigner verification of release Android artefacts.
- Failure output: the platform or gate step that could not run named with its cause — an unprovisioned target Qt, a failing device test — never a bundle presented as verified untested.

---
name: dev-cpp-imgui-build-apps
description: >-
  Build an immediate-mode GUI application in C++ with Dear ImGui hosted by SDL3: vendored imgui sources with the SDL3 platform backend and one renderer backend, a logic layer that never includes imgui.h, CMake builds for Windows and Linux x86_64, aarch64 cross-compilation with vendored SDL3, and Android as a real native app through SDL3's android-project Gradle route and the NDK, with release signing verified by apksigner. Covers CTest unit tests, a scripted smoke run, and an ASan/UBSan gate. Use when scaffolding, extending or porting an ImGui plus SDL tool, editor or overlay app across desktop and Android. Trigger keywords: Dear ImGui, imgui_impl_sdl3, SDL3, immediate mode, android-project, Gradle NDK, smoke test.
license: MIT
compatibility: Requires a C++ toolchain and CMake, the pinned vendored sources fetched first (SDL3 release-3.2.28, Dear ImGui v1.92.5), and — for Android — SDL3's android-project Gradle route with the NDK and apksigner; cross targets need their named toolchain (MinGW for Windows, the aarch64 toolchain file for Linux aarch64).
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# Dear ImGui + SDL3 in C++ — immediate-mode GUI apps

One job: an application in C++ whose UI is Dear ImGui —
immediate-mode widgets drawn every frame — hosted by SDL3,
which owns the window, input, and the Android activity. This
is the route for tools, editors, overlays and instrument-style
apps that need the same UI on desktop and on a phone. The
Android artefact is a real native app: SDL3's Android project
packages your C++ and ImGui into an APK; SDL provides a small
Java shim because Android apps need one — the UI and logic are
native code, not a WebView.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows 11 | Yes | `.exe` plus `SDL3.dll` (or static SDL) as a folder/zip | Native app |
| Linux x86_64 | Yes | Binary plus SDL3 (system or vendored) | Native app, first-class platform |
| Linux aarch64 | Yes | Same forms, cross-built with the aarch64 toolchain | Native; SDL3 and the app cross together |
| Android | Yes | Signed APK (AAB via the Gradle bundle task) per ABI | Real native app via SDL3's `android-project` + NDK. SDL's Java shim loads the native library — that is SDL's platform model, stated, not a WebView wrapper |

## Acquire the vendored sources FIRST (pinned)

There is no SDL3 package in Ubuntu 24.04's apt route
(`apt-cache policy libsdl3-dev` returns nothing) and no sources
on disk — vendoring starts with this fetch, before any configure:

```sh
mkdir -p third_party
git clone --depth 1 --branch release-3.2.28 https://github.com/libsdl-org/SDL.git third_party/SDL3
git clone --depth 1 --branch v1.92.5 https://github.com/ocornut/imgui.git third_party/imgui
```

Pins of record: SDL3 `release-3.2.28` (libsdl-org/SDL),
Dear ImGui `v1.92.5` (ocornut/imgui). Layout after the fetch:
`third_party/SDL3/` is the SDL tree (its `android-project/` and
`CMakeLists.txt` at its root); `third_party/imgui/` holds the
core `imgui*.cpp` files with `backends/` inside it — the paths
the root CMakeLists names. Changing a pin is a deliberate edit
to this section and the spec together, never a floating clone.

## Scaffold

ImGui is vendored source, not a package: the `imgui` tree is
part of your repo, and the backends you use are compiled into
the app.

```sh
mkdir mytool && cd mytool
# CMakeLists.txt, src/main.cpp, src/app.*, third_party/imgui/, third_party/SDL3/
cmake -S . -B build -DCMAKE_BUILD_TYPE=Debug
cmake --build build
./build/mytool
```

`CMakeLists.txt` adds SDL3 (`add_subdirectory` on the vendored
tree, or `find_package(SDL3)` for a system SDL), compiles
`imgui.cpp`, `imgui_draw.cpp`, `imgui_tables.cpp`,
`imgui_widgets.cpp` (plus `imgui_demo.cpp` in debug builds
only) and exactly two backend files: the platform backend
`backends/imgui_impl_sdl3.cpp` and one renderer backend —
`imgui_impl_sdlrenderer3`, `imgui_impl_opengl3`, or
`imgui_impl_vulkan` — chosen once per project. Layout: `src/
app.*` holds application state and logic with no ImGui calls;
`src/main.cpp` owns the SDL window, the frame loop, and the
ImGui calls that render `app` state. That split is what makes
the app testable.

## Build, run, test loop

- Dev loop: build, run, interact. Keep the demo window
  available behind a debug flag while building UI — it is
  the fastest control reference there is — and compile it
  out of release builds.
- Tests: the `app` layer is unit-tested under CTest like any
  C++ logic. UI-level testing uses ImGui's test-engine
  approach only where the project has adopted it; otherwise
  the honest minimum is a scripted smoke run: start the app
  with a `--smoke` flag that builds every window for a fixed
  number of frames against canned state and exits non-zero
  on an assertion — run headless on Linux with SDL's dummy
  video driver (`SDL_VIDEODRIVER=dummy`) where the renderer
  allows, and on-device via `adb` for Android.
- Tests land with the feature, half validation (state changes
  produce the expected model results, windows build without
  assertion) and half adversarial (empty and oversized data,
  zero-size window, context loss / renderer reset on Android,
  malformed config file falling back to defaults).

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

For ImGui specifically: the host gate build carries
`-fsanitize=address,undefined`; immediate-mode UI re-runs its
code every frame, so a sanitizer run under the smoke test
exercises far more of the UI than a single render would.

## Cross-compilation per platform

- **Windows:** MSVC or MinGW native, or the MinGW cross route
  from Linux (`dev-c-cross-build-apps`) with SDL3 built for
  the same target. Ship `SDL3.dll` beside the exe when SDL is
  shared; a static SDL removes the DLL and the licence-notice
  question does not change — SDL's licence file ships either
  way. Signing for distribution is Owner-side.
- **Linux aarch64:** one CMake toolchain file
  (`aarch64-linux-gnu-gcc/g++`, sysroot with the target's
  libraries); SDL3 cross-builds from the same vendored tree
  in the same configure, which is the advantage of vendoring.
  Trap: `find_package(SDL3)` resolving a host SDL — when in
  doubt, vendor for cross builds. Verify with `file`.
- **Android:** SDL3's documented route, not an improvised
  one. Copy SDL's `android-project` into the project (it is
  the Gradle wrapper with the Java shim), place SDL as a
  subdirectory of `app/jni` (or consume the SDL3 `.aar` via
  prefab), point `app/build.gradle`'s `externalNativeBuild`
  at your `CMakeLists.txt`, and set the ABI and API level in
  Gradle/CMake (`arm64-v8a`; SDL's documented minimum API
  applies — check the SDL version you vendored). Build and
  package:

  ```sh
  cd android-project
  ./gradlew assembleRelease   # signed per the project's signing config
  ```

  Your `main()` stays the SDL entry point; ImGui's SDL3
  platform backend and the chosen renderer backend compile
  unchanged — the renderer choice is the porting decision:
  OpenGL ES 3 via `imgui_impl_opengl3` (with the GLSL-ES
  preamble) or Vulkan. Traps: signing config left on the
  debug key for a "release" build; assets loaded by host
  path instead of through SDL's Android asset APIs; and
  assuming the desktop GL renderer backend works unmodified
  on GLES.

## Gate

Bounded, host platform first, then each claimed target:

```sh
cmake -S . -B build-asan -DCMAKE_BUILD_TYPE=Debug \
  -DCMAKE_CXX_FLAGS='-fsanitize=address,undefined'
cmake --build build-asan
ctest --test-dir build-asan --output-on-failure
SDL_VIDEODRIVER=dummy ./build-asan/mytool --smoke
# Android, when claimed:
cd android-project && ./gradlew assembleRelease
$ANDROID_SDK_ROOT/build-tools/<ver>/apksigner verify --print-certs app/build/outputs/apk/release/*.apk
```

Report results from the runs. A target not built is reported
as not built.

## Pitfalls

- **ImGui calls in the logic layer** — the app becomes
  untestable and unportable. Catch: `app.*` never includes
  `imgui.h`; only the frame loop renders its state.
- **Demo window in release** — dead weight and a false
  surface. Catch: `imgui_demo.cpp` and `ShowDemoWindow`
  behind a debug-only flag.
- **Wrong renderer backend for the target** — desktop GL on
  Android GLES is the classic. Catch: the renderer backend
  is chosen per project with the Android target in view
  from day one.
- **Host SDL in a cross build** — Catch: vendored SDL for
  cross targets, and `file` on the artefact in the gate.
- **Debug-key "release" APK** — Catch: the gate verifies the
  release APK's certificate with `apksigner`.

## Guardrails

- Preconditions: the pinned vendored sources are acquired before any configure, exactly one renderer backend is chosen per project, and src/app.* holds logic with no ImGui calls — only the frame loop in src/main.cpp renders app state.
- Forbidden: ImGui calls in the logic layer; imgui_demo.cpp or the demo window in a release build; a desktop GL renderer backend carried unmodified to Android GLES; a debug-key APK presented as a release.
- Stop conditions: a claimed target cannot be configured or built from the vendored tree, the ASan/UBSan CTest run or the --smoke run fails, or apksigner verification fails — that target stops and is reported not built or not signed, never passed over.
- Owner-escalation acts: changing a vendored pin, code signing for distribution, and accepting an unverified target as shipped are the Owner's acts; this skill builds and verifies inside the pinned route.

## Outputs

- Artefacts: the ImGui application per claimed target: desktop executable (with SDL3.dll where SDL is shared), the Linux aarch64 binary, and the signed Android APK/AAB per ABI.
- Homes: the project tree (CMakeLists.txt, src/main.cpp, src/app.*, third_party/imgui/, third_party/SDL3/, android-project/ for Android); gate evidence in the calling lane's record.
- Formats: CMake over the vendored trees with exactly two backend files (SDL3 platform backend + one renderer backend); Gradle assembleRelease for Android.
- Verification: the Gate: the ASan/UBSan build's ctest all-pass, the --smoke run clean (dummy video driver where the renderer allows), `file` naming the target architecture on cross artefacts, and apksigner verification of every release APK.
- Failure output: the target or gate step that could not run named with its cause — never an artefact list presented as complete on partial targets.

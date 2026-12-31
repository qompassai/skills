---
name: dev-cpp-android-ndk-build-apps
description: >-
  Build a real Android phone app in C++ with the Android NDK and no framework: NativeActivity or a JNI-hosting activity, ANativeWindow rendering with Vulkan or OpenGL ES, the NDK's android.toolchain.cmake with explicit ANDROID_ABI, ANDROID_PLATFORM and ANDROID_STL, Gradle externalNativeBuild packaging, and release signing verified with apksigner. States plainly that Linux x86_64 and aarch64 are build-host roles only and Windows is not a target. Covers host CTest unit tests under sanitizers, on-device native tests via adb, an adb-driven lifecycle smoke suite, and traps such as API-level drift and 16 KB page alignment. Use when scaffolding, extending, testing or packaging a native NDK app. Trigger keywords: Android NDK, NativeActivity, ANativeWindow, android.toolchain.cmake, ANDROID_ABI, JNI, native_app_glue, apksigner.
license: MIT
compatibility: Requires a Linux build host, the pinned Android NDK (its android.toolchain.cmake, ANDROID_ABI, ANDROID_PLATFORM and ANDROID_STL named in the project), Gradle with externalNativeBuild, adb, and apksigner with the release keystore for signed artefacts.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# Android NDK in C++ — native Android apps without a framework

One job: a real Android phone app whose code is C++ on the
Android NDK — a `NativeActivity` (or a small Kotlin/Java
activity hosting JNI) driving `ANativeWindow`, with rendering
through Vulkan or OpenGL ES and input, lifecycle, assets and
sensors through the NDK's stable C APIs. No Qt, no SDL: this
is the framework-free native route, and the price of that is
owning the activity lifecycle yourself. Read the platform
table first: in this skill Linux is a **build host**, not a
place the app runs.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows 11 | **No** | — | Not a target and not this skill's build host. The app runs only on Android; the estate NDK route builds on Linux. (An upstream Windows NDK host package exists; it is outside this skill's route and is not taught here.) |
| Linux x86_64 | Build host only | The host that runs the NDK Clang, CMake/Gradle and `adb` | **Build-host role, stated plainly:** no Linux version of the app exists. This cell is where the APK is made, not where it runs |
| Linux aarch64 | Build host only | Same host role on an aarch64 machine, using the NDK's aarch64 Linux host toolchain where the pinned NDK provides one | Build-host role, same honesty label; if the pinned NDK ships no aarch64 host tools, the host is x86_64 and this cell is not claimed |
| Android | Yes | Signed APK (device) / signed AAB (Play), per ABI (`arm64-v8a` for phones), native `.so` inside | Real native app: your C++ is the application, loaded by the activity. `NativeActivity` gives a fully native app; a JNI-behind-Kotlin app is equally native in its logic and is the route when platform APIs demand it |

## Scaffold

The project is an Android Gradle project whose native layer
is a CMake build driven by the NDK's own toolchain file:

```text
myapp/
  settings.gradle, build.gradle, gradle.properties
  app/
    build.gradle                 # externalNativeBuild -> CMakeLists.txt
    src/main/
      AndroidManifest.xml
      java/.../MainActivity.kt   # only if the JNI route is chosen
      cpp/
        CMakeLists.txt
        main.cpp                 # android_main / JNI entry points
        app.*, render.*
      assets/, res/
```

```sh
# native configure, exactly as Gradle runs it, runnable by hand:
cmake -S app/src/main/cpp -B build-native-arm64 \
  -DCMAKE_TOOLCHAIN_FILE=$ANDROID_NDK/build/cmake/android.toolchain.cmake \
  -DANDROID_ABI=arm64-v8a -DANDROID_PLATFORM=android-26 \
  -DANDROID_STL=c++_static -DCMAKE_BUILD_TYPE=Release
cmake --build build-native-arm64
./gradlew assembleDebug          # package, install via adb
```

Scaffold decisions to make once, in writing: the entry model
(`NativeActivity` with `android_main` and the native-app-glue,
or a Kotlin activity calling JNI), the renderer (Vulkan or
GLES3 — the NDK ships both; pick one), the minimum API level
(`ANDROID_PLATFORM`; it gates which NDK APIs exist), and the
STL (`c++_static` by default; `c++_shared` only when several
`.so` files must share one C++ runtime). Pin the NDK version
in `gradle.properties`/project docs — the NDK is the toolchain.

## Build, run, test loop

- Dev loop: `./gradlew installDebug`, launch, read `adb
  logcat`. Native crashes come back as tombstones; symbolicate
  with the NDK's `ndk-stack` against the unstripped `.so` from
  the build directory — keep unstripped libraries per release.
- Tests, in three honest layers. (1) Pure logic is written
  platform-free and unit-tested on the host with a native
  CMake build and CTest — this is most of the test mass.
  (2) Native on-device tests: a gtest (or plain assertion)
  test binary built with the NDK toolchain, pushed with
  `adb push` and run under `adb shell`, for code that needs
  real NDK APIs. (3) Lifecycle smoke on a device/emulator:
  launch, rotate, background, resume, kill, restore — driven
  by `adb` commands in a script under `tests/`.
- Tests land with the feature, half validation (renders,
  input handled, state saved and restored) and half
  adversarial (asset missing, window destroyed mid-frame,
  pause during a write, low-memory kill, malformed saved
  state rejected instead of trusted).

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

For the NDK specifically: sanitizers are a host-build tool
here (the host CTest build carries ASan/UBSan); on device,
the evidence is the adversarial lifecycle suite plus clean
tombstone-free runs, and the report says which layer each
result came from.

## Cross-compilation per platform

There is one target. The "cross" work is doing it exactly:

- **Toolchain:** always the NDK's own
  `android.toolchain.cmake` (never a hand-written substitute),
  with `ANDROID_ABI` (`arm64-v8a` primary; add `x86_64` only
  for emulator coverage), `ANDROID_PLATFORM`, and
  `ANDROID_STL` set explicitly on every configure, Gradle or
  manual.
- **Per-ABI builds:** one build directory per ABI; Gradle's
  `externalNativeBuild` manages this in packaged builds, and
  the manual configure above mirrors it for tests. Never mix
  ABIs in one directory.
- **Packaging and signing:** `./gradlew assembleRelease`
  produces the release APK; `bundleRelease` the AAB. Signing
  comes from the project's release signing config pointing
  at a keystore held outside the repo. Verify every release
  artefact:

  ```sh
  $ANDROID_SDK/build-tools/<ver>/apksigner verify --print-certs app/build/outputs/apk/release/*.apk
  $ANDROID_SDK/platform-tools/adb install -r app/build/outputs/apk/release/app-release.apk
  ```

- **Traps that bite:** an API level below an NDK API you call
  (links fine, crashes on older devices — the platform level
  is a contract, not a suggestion); native-app-glue and
  `NativeActivity` lifecycle callbacks ignored (the app that
  renders but never handles `APP_CMD_DESTROY` leaks and dies
  badly); `c++_shared` with the runtime `.so` not packaged;
  16 KB page-size alignment for native libraries on current
  Android (check the NDK's documented linker flags for the
  pinned NDK); and stripped-only releases with no symbols
  kept, making every field crash undebuggable.

## Gate

Bounded, host build plus one device/emulator run:

```sh
# host logic tests under sanitizers
cmake -S tests/host -B build-host -DCMAKE_CXX_FLAGS='-fsanitize=address,undefined'
cmake --build build-host && ctest --test-dir build-host --output-on-failure
# native build + package + verify
cmake -S app/src/main/cpp -B build-native-arm64 \
  -DCMAKE_TOOLCHAIN_FILE=$ANDROID_NDK/build/cmake/android.toolchain.cmake \
  -DANDROID_ABI=arm64-v8a -DANDROID_PLATFORM=android-26 -DANDROID_STL=c++_static
cmake --build build-native-arm64
./gradlew assembleRelease
$ANDROID_SDK/build-tools/<ver>/apksigner verify --print-certs app/build/outputs/apk/release/*.apk
python3 tests/lifecycle_smoke.py   # adb-driven, on the connected device/emulator
```

Report each result from its layer. With no device or emulator
available, the lifecycle layer is reported as not run — the
gate does not pass on packaging alone.

## Pitfalls

- **Treating Linux as an app target** — there is no Linux
  build of the app; there is a Linux host that builds it.
  Catch: the platform table's build-host labels.
- **Lifecycle handled by optimism** — Catch: every
  `APP_CMD_*` transition (or the JNI equivalents) has a
  handler and an adversarial test.
- **API-level drift** — code creeping above
  `ANDROID_PLATFORM`. Catch: the level is set in one place
  and new NDK calls are checked against it.
- **Unsigned or debug release artefacts** — Catch: the
  gate's `apksigner` verification on the release output.
- **No symbols kept** — Catch: unstripped `.so` files are
  archived per release beside the artefact they came from.

## Guardrails

- Preconditions: the platform table has been read first: Linux is a build host only, Windows is not a target, and the pinned NDK version and API level are named in the project before scaffolding.
- Forbidden: claiming a Linux or Windows version of the app; an unpinned NDK or drifting API level; shipping an unsigned or apksigner-unverified artefact as a release.
- Stop conditions: the pinned NDK ships no host tools for the build machine, the on-device tests cannot run (no device or emulator via adb), or signing verification fails — that leg stops and is reported not run or not signed, never passed over.
- Owner-escalation acts: release signing credentials, Play submission, and accepting an ABI or API-level change are the Owner's acts; this skill builds and verifies inside the pinned route.

## Outputs

- Artefacts: the signed APK (device) or AAB (Play) per ABI with the native .so inside, plus the host and on-device test evidence.
- Homes: the Android Gradle project with its native layer; artefacts at the project's build outputs; gate evidence in the calling lane's record.
- Formats: Gradle externalNativeBuild over the NDK's android.toolchain.cmake; host CTest unit tests under sanitizers; the adb-driven lifecycle smoke suite on device or emulator.
- Verification: apksigner verification of every signed artefact, host ctest clean under sanitizers, and the adb lifecycle smoke suite's recorded result per ABI claimed.
- Failure output: the leg that could not run named with its cause — no device for the smoke suite, a failed signature check — never an APK described as verified on the build alone.

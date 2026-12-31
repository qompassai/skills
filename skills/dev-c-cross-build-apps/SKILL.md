---
name: dev-c-cross-build-apps
description: >-
  Cross-compile C applications with the two mechanisms that cover every estate target: Meson cross files and CMake toolchain files. Gives the checked-in toolchain scaffold layout, the load-bearing sections of each file type, per-target setup for x86_64-w64-mingw32 Windows, aarch64-linux-gnu with sysroot and pkg-config discipline, and the Android NDK Clang route (API-levelled compiler names, android.toolchain.cmake, ANDROID_ABI and STL selection), plus artefact verification with file and readelf and the rule that cross tests need an executor or are reported not run. Use when adding a target, writing or fixing a cross or toolchain file, or diagnosing a cross build that linked host libraries. Trigger keywords: cross file, toolchain file, mingw-w64, aarch64-linux-gnu, sysroot, NDK clang, CMAKE_TOOLCHAIN_FILE.
license: MIT
compatibility: Requires Meson and/or CMake, the cross toolchains for every target claimed (x86_64-w64-mingw32 for Windows, aarch64-linux-gnu GCC/Clang with a target sysroot for Linux aarch64, the pinned Android NDK for Android), and an executor (qemu-aarch64, Wine where the project accepts it, or adb on a device) for any cross test reported as run.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# C cross-compilation — Meson cross files and CMake toolchain files

One job: take a C application that builds on the host and
produce correct, verified artefacts for Windows, Linux x86_64,
Linux aarch64, and Android — where "the framework" is the
toolchain mechanism itself. Two mechanisms cover every target:
**Meson cross files** and **CMake toolchain files**. Every other
C and C++ skill in this programme uses what this skill teaches;
this skill is the source of truth for the mechanism.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows 11 | Yes | `.exe` plus its runtime DLLs as one bundle/installer | Cross from Linux with MinGW-w64, or native MSYS2/MinGW on Windows. Code signing for distribution is Owner-side |
| Linux x86_64 | Yes | Native binary plus bundle (package/AppImage/tarball per project) | The usual build host; also a target in its own right |
| Linux aarch64 | Yes | Same forms, built for aarch64 | Cross with `aarch64-linux-gnu` GCC/Clang and a target sysroot; cross binaries do not run on the host |
| Android | Yes | Native library (`.so`) or executable for an ABI, packaged into a signed APK/AAB by the app's packaging step | The cross build produces the native code; an APK needs the Android packaging layer (Gradle/manifest/keystore) — see `dev-cpp-android-ndk-build-apps`. The compiler is the NDK's Clang, never the host GCC |

## Scaffold

There is no app scaffold; there is a **toolchain scaffold**,
checked into the consuming project:

```text
cross/
  meson/
    mingw64.txt            # Windows x86_64
    linux-aarch64.txt      # Linux aarch64
    android-arm64.txt      # Android arm64-v8a, NDK Clang
  cmake/
    mingw64.cmake
    linux-aarch64.cmake
    android-ndk.cmake      # or the NDK's own android.toolchain.cmake
```

Plus one native file per build system when host tools must be
pinned. Rule: a cross file is code — review it, version it, and
never generate one ad hoc at release time.

A Meson cross file has four load-bearing sections:

```ini
[binaries]
c = 'aarch64-linux-gnu-gcc'
ar = 'aarch64-linux-gnu-ar'
strip = 'aarch64-linux-gnu-strip'
pkg-config = 'aarch64-linux-gnu-pkg-config'
[host_machine]
system = 'linux'
cpu_family = 'aarch64'
cpu = 'aarch64'
endian = 'little'
[properties]
sys_root = '/opt/sysroots/aarch64-linux-gnu'
```

A CMake toolchain file carries the same facts as variables:
`CMAKE_SYSTEM_NAME`, `CMAKE_SYSTEM_PROCESSOR`,
`CMAKE_C_COMPILER`, `CMAKE_SYSROOT`, and
`CMAKE_FIND_ROOT_PATH` with the `FIND_ROOT_PATH_MODE_*` set so
programs come from the host and libraries/headers/packages only
from the target.

## Build, run, test loop

- One build directory per target, named for it
  (`build-linux-x86_64`, `build-win64`, `build-android-arm64`).
  Never reconfigure a directory for a different target; Meson
  and CMake both cache the toolchain.
- Commands, Meson: `meson setup build-win64 --cross-file
  cross/meson/mingw64.txt && meson compile -C build-win64`.
  CMake: `cmake -S . -B build-win64
  -DCMAKE_TOOLCHAIN_FILE=cross/cmake/mingw64.cmake &&
  cmake --build build-win64`.
- Tests: native tests run normally (CTest / `meson test`).
  Cross tests run only through an executor — Meson's
  `exe_wrapper` property or a CTest test that invokes
  `qemu-aarch64`, a Wine run for a Windows logic test where the
  project accepts it, or `adb` on a device for Android. If no
  executor exists for a target, its tests are reported as
  **not run**, never as passed.
- Test wiring is the consuming project's (half validation /
  half adversarial); this skill's own test is the artefact
  verification in the gate.

## Estate defaults

- **Tiger Style, C/C++ profiles.** Follow `dev-c-tiger-style-apply-tiger-style`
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
  named below. Compose `dev-c-testing-write-tests` and
  `dev-c-fullstack-build-apps`; this skill does not restate them.
- **Toolchains pinned.** Where the estate pins a toolchain, pin it in
  the project (Nix flake at the project root, a Meson native/cross
  file, or a CMake toolchain file in the repo) — never rely on
  whatever compiler happens to be on `PATH`. No Docker, no paid
  services, free and open tooling only.

For cross work specifically: sanitizer builds are native-only
(ASan runtimes do not cross to MinGW or the NDK in this estate's
routes) — the native ASan/UBSan run is what stands in for the
cross targets' memory safety, which is one more reason the
native gate is never skipped.

## Cross-compilation per platform

- **Windows, `x86_64-w64-mingw32`:** cross compiler
  `x86_64-w64-mingw32-gcc`; Meson `host_machine.system =
  'windows'`; CMake `CMAKE_SYSTEM_NAME=Windows` with
  `CMAKE_RC_COMPILER` set for resources. Bundle every non-system
  DLL the binary imports. Traps: linking the host's `.so` files
  by a stray `-L`, and `pkg-config` without the target prefix —
  both produce a build that "succeeds" and an artefact that is
  wrong; the `file` check in the gate catches the first.
- **Linux aarch64, `aarch64-linux-gnu`:** install the executor
  first — `sudo apt-get install qemu-user gcc-aarch64-linux-gnu`
  — and set the Meson cross file's wrapper in its working form,
  `exe_wrapper = ['qemu-aarch64', '-L', '/usr/aarch64-linux-gnu']`
  (bare `'qemu-aarch64'` fails at `meson setup`: cross executables
  "are not runnable" without the `-L` sysroot path). Sysroot
  discipline is the whole game. Every target dependency (headers, `.pc`
  files, libraries) comes from the sysroot or a target package
  prefix, never from `/usr`. Set `PKG_CONFIG_LIBDIR` and
  `PKG_CONFIG_SYSROOT_DIR` for Meson builds; set
  `CMAKE_FIND_ROOT_PATH_MODE_LIBRARY=ONLY` (and INCLUDE /
  PACKAGE likewise) for CMake. Trap: a dependency found on the
  host is silently an x86_64 library until the link fails — or
  worse, until it does not fail because the link was skipped.
- **Android, NDK Clang:** the compilers are named by API level:
  `$NDK/toolchains/llvm/prebuilt/linux-x86_64/bin/aarch64-linux-android<API>-clang`
  (and `clang++` for C++). Meson: a cross file whose
  `[binaries]` point at those, `host_machine.system =
  'android'`, `cpu_family = 'aarch64'`. CMake: prefer the
  NDK's own file, `-DCMAKE_TOOLCHAIN_FILE=$ANDROID_NDK/build/
  cmake/android.toolchain.cmake -DANDROID_ABI=arm64-v8a
  -DANDROID_PLATFORM=android-<API> -DANDROID_STL=c++_shared`
  (or `c++_static`). Pin the NDK version and the API level in
  the project; an unpinned NDK is a different toolchain every
  quarter. The output is a `.so`/executable per ABI; signing
  and APK/AAB packaging belong to the packaging step (keystore,
  `apksigner`), taught in `dev-cpp-android-ndk-build-apps`.
- **Linux x86_64 native:** still write it down — a native file
  or an explicit plain configure — so "native" is a choice in
  the repo, not an accident of the machine that ran it.

## Gate

Bounded, per target actually claimed:

```sh
# native
meson setup build-native && meson compile -C build-native && meson test -C build-native
# each cross target: configure + compile exit 0, then verify the artefact
file build-win64/src/*.exe build-aarch64/src/* build-android-arm64/*.so
readelf -h build-aarch64/src/<binary> | grep Machine
```

`file` (and `readelf -h` where ambiguous) must name the claimed
architecture and OS for every artefact. An artefact whose
architecture was not verified is reported as unverified, not
as built.

## Pitfalls

- **One build directory, many targets** — cached toolchains
  contaminate each other. Catch: one directory per target,
  deleted and recreated when the cross file changes.
- **Host dependency leakage** — the sysroot rules above exist
  because this is the default failure, not an edge case.
  Catch: find-root modes / pkg-config libdir, plus the
  configure-log check in the consuming skill.
- **Running cross tests by wishful thinking** — a test that
  never executed reported green. Catch: an executor or an
  explicit "not run" in the report.
- **Unpinned NDK / API level / MinGW version** — the build
  changes under you. Catch: versions named in the cross file
  header comment and in the project's toolchain pin.
- **Treating a `.so` as an Android app** — native code is one
  layer of an APK. Catch: hand off to the packaging route;
  no artefact is called an app until it is a signed APK/AAB.

## Guardrails

- Preconditions: the project builds natively first, and every target's cross/toolchain file is checked into the project — never generated ad hoc at release time.
- Forbidden: reconfiguring one build directory for a second target; resolving any target dependency from the host's /usr; reporting a cross test as passed when no executor ran it.
- Stop conditions: a target's toolchain, sysroot, or executor is absent, or the configure log shows a host library resolved for a target — the target stops there and is reported unverified, not built.
- Owner-escalation acts: code signing for distribution, and accepting a release whose targets are unverified, are the Owner's acts; this skill produces verified artefacts and names the rest.

## Outputs

- Artefacts: checked-in cross/toolchain files per target, one build directory per target, and the artefacts for each target actually claimed.
- Homes: cross/meson/ and cross/cmake/ in the consuming project; build-<target>/ directories beside them; run evidence in the calling lane's record.
- Formats: Meson cross files with [binaries]/[host_machine]/[properties]; CMake toolchain files with CMAKE_SYSTEM_NAME/PROCESSOR, compiler, sysroot and find-root modes.
- Verification: the Gate: per target, configure + compile exit 0 and `file` (plus `readelf -h` where ambiguous) names the claimed architecture and OS for every artefact.
- Failure output: the target that could not be configured, built, or verified named with its cause — never an artefact list presented as complete on partial targets.

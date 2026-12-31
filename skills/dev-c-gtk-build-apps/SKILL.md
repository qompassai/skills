---
name: dev-c-gtk-build-apps
description: >-
  Build a desktop GUI application in C with GTK 4: GtkApplication structure, widgets in code or GtkBuilder .ui files, GResource assets, a Meson build with dependency('gtk4'), GLib-framework tests under meson test, and an ASan/UBSan gate build. Covers Windows bundling (MSYS2 UCRT64 native, MinGW Meson cross file from Linux), Linux x86_64 packaging, Linux aarch64 cross-compilation with a sysroot-scoped pkg-config, and states plainly that GTK has no Android app route, naming the Qt, NDK and ImGui alternatives. Use when scaffolding, extending, cross-compiling or packaging a GTK 4 C app. Trigger keywords: GTK4, GtkApplication, GtkBuilder, GResource, Meson, MinGW cross, MSYS2 gtk4.
license: MIT
compatibility: Requires Meson, the GTK 4 development stack (dependency('gtk4')), a virtual display (xvfb-run) for headless GUI smoke tests, and — for the Windows cell — a Windows-provisioned GTK prefix (MSYS2 UCRT64 or gvsbuild tree) named by MINGW_GTK_PREFIX; the aarch64 cell requires the arm64 ports packages and qemu-user per the body's provisioning steps.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# GTK 4 in C — desktop GUI apps

One job: a desktop GUI application written in C against GTK 4 —
`GtkApplication`, widgets in code or `GtkBuilder` `.ui` files,
`GResource` for bundled assets — built with Meson, tested with
CTest/Meson test, and packaged for Windows and Linux. GTK is a
desktop toolkit. It has no Android app route, and this skill does
not pretend otherwise (see the platform table).

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows 11 | Yes | Portable folder / installer bundling the `.exe` plus the GTK DLLs, schemas and icon theme | Native desktop app; GTK is bundled by you — there is no official end-user GTK installer |
| Linux x86_64 | Yes | Binary plus bundle: distro package, AppImage, or Flatpak as the project chooses | Native desktop app, first-class platform |
| Linux aarch64 | Yes | Same forms as x86_64, built with the aarch64 cross file (or natively on aarch64) | Native; cross builds cannot run their tests on the build host |
| Android | **No** | — | Not a target. GTK ships no supported Android SDK, packaging route, or app-store path; GDK lists an `android-backend` among its backends (experimental, GTK 4.18+), and a third-party builder (gtk-android-builder) builds real Android apps on it — but it is an experimental upstream backend with third-party builders, not a supported GTK SDK, packaging or app-store route, so Android stays N/A here. For a phone app use `dev-cpp-qt-build-apps`, `dev-cpp-android-ndk-build-apps`, or `dev-cpp-imgui-build-apps` |

## Scaffold

Meson is GTK's own build system and this skill's default:

```sh
mkdir myapp && cd myapp
# Create EVERY file below verbatim from the framework spec
# (work/framework-specs/dev-c-gtk-build-apps.md): root meson.build,
# src/meson.build, data/meson.build, tests/meson.build — the root file
# subdir()s into all three, so a missing subdir file fails setup.
meson setup builddir
meson compile -C builddir
./builddir/src/myapp
```

Layout: `meson.build` declares `dependency('gtk4')` and the project
warning/sanitizer options; `src/` holds `main.c` (a `GtkApplication`
with an application ID in reverse-domain form) and one file per
window or view; `data/` holds `.ui` files and the `.gresource.xml`
compiled in with `gnome.compile_resources()`; `tests/` holds the
test programs registered with `test()`. Keep widget-construction
code separate from application logic: logic lives in plain C
functions that never include `<gtk/gtk.h>`, so it is testable
without a display.

## Build, run, test loop

- Dev loop: `meson compile -C builddir && ./builddir/src/myapp`.
  UI files and resources are rebuilt by Meson when they change;
  a stale UI is a stale build directory, not a code problem.
- Tests: GLib's test framework (`g_test_add_func`) for logic, run
  by `meson test -C builddir` (equivalently `ctest` is not used —
  Meson test is the runner of record for a Meson project; where the
  project is CMake, register the same test programs with CTest).
  GUI smoke tests run headless under a virtual display
  (`xvfb-run meson test`) and cover: the app activates, the main
  window maps, and each primary action fires once.
- Tests land with the feature, half validation (correct window,
  correct model update) and half adversarial (empty and oversized
  input files, malformed `.ui`/resource data rejected with an
  error, never a crash; callbacks fed NULL and out-of-range
  values).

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

For GTK specifically: the debug gate build is
`meson setup builddir-asan -Db_sanitize=address,undefined` and its
`meson test` run must be clean before a release build is packaged.

## Cross-compilation per platform

The mechanism is the **Meson cross file** (and, for a CMake
project, the equivalent CMake toolchain file) — see
`dev-c-cross-build-apps` for the general discipline; this skill
carries the GTK-specific parts.

- **Windows (from Linux):** cross file naming the MinGW toolchain:

  ```ini
  [binaries]
  c = 'x86_64-w64-mingw32-gcc'
  pkg-config = 'x86_64-w64-mingw32-pkg-config'
  windres = 'x86_64-w64-mingw32-windres'
  [host_machine]
  system = 'windows'
  cpu_family = 'x86_64'
  cpu = 'x86_64'
  endian = 'little'
  ```

  **Provision the Windows GTK stack FIRST — and note which host
  can.** The wrapper below scopes pkg-config to
  `$MINGW_GTK_PREFIX`, a prefix that must ALREADY hold a Windows
  GTK stack (`lib/pkgconfig/gtk4.pc` plus the DLLs). No step on a
  Linux host creates that stack: GTK's Windows routes run on a
  Windows host — MSYS2 (`pacman -S mingw-w64-ucrt-x86_64-gtk4`,
  tree under the MSYS2 `ucrt64/` prefix) or gvsbuild for MSVC.
  Provision it there, copy the whole tree to the Linux host
  (e.g. `/opt/mingw-gtk`), and set `MINGW_GTK_PREFIX` to the copy.
  With no provisioned prefix the wrapper works and Meson finds
  pkg-config — then configure dies with `Dependency "gtk4" not
  found`, which is a missing stack, not a wrapper fault. Scope,
  stated plainly: from a Linux host this skill completes the
  Windows build ONLY against a Windows-provisioned prefix; a
  Linux-only reader cannot finish the Windows cell from these
  steps alone, and the native Windows-host route (MSYS2/gvsbuild,
  below) is the complete one.

  The cross file names `x86_64-w64-mingw32-pkg-config`, which the
  normal install route does NOT provide — create the wrapper first
  (the form the Meson cross docs describe), once per machine:

  ```sh
  sudo tee /usr/local/bin/x86_64-w64-mingw32-pkg-config >/dev/null <<'EOF'
  #!/bin/sh
  # $MINGW_GTK_PREFIX = prefix holding the target GTK stack
  # (MSYS2 mingw-w64-ucrt-x86_64-gtk4 tree or a gvsbuild output tree,
  # extracted under e.g. /opt/mingw-gtk).
  export PKG_CONFIG_LIBDIR=$MINGW_GTK_PREFIX/lib/pkgconfig:$MINGW_GTK_PREFIX/share/pkgconfig
  export PKG_CONFIG_SYSROOT_DIR=$MINGW_GTK_PREFIX
  exec pkg-config "$@"
  EOF
  sudo chmod +x /usr/local/bin/x86_64-w64-mingw32-pkg-config
  ```

  `meson setup builddir-win --cross-file cross/mingw64.txt`, then
  bundle: the `.exe`, every GTK stack DLL your `ldd`-equivalent
  walk finds, `share/glib-2.0/schemas` (compiled with
  `glib-compile-schemas`), and the icon theme, laid out as one
  install prefix. On a Windows host the native route is MSYS2
  UCRT64 (`pacman -S mingw-w64-ucrt-x86_64-gtk4`) or gvsbuild for
  MSVC; the artefact form is the same bundle. Code signing for
  distribution is an Owner-side act, noted here, not automated.
- **Linux aarch64:** the sysroot is the cross prefix the distro
  already installs to — do not assume `/opt/sysroots/...` exists.
  Install the target GTK and create the wrapper:

  ```sh
  sudo dpkg --add-architecture arm64   # once, on a multiarch host
  # Ubuntu's stock archive serves amd64 only — arm64 packages live in
  # the PORTS archive. Without this source the install below fails:
  # the stock sources 404 on binary-arm64 and apt reports "Unable to
  # locate package libgtk-4-dev:arm64". (noble = Ubuntu 24.04;
  # substitute your release codename in all three lines.)
  sudo tee /etc/apt/sources.list.d/ports-arm64.list >/dev/null <<'EOF'
  deb [arch=arm64] http://ports.ubuntu.com/ubuntu-ports noble main universe multiverse
  deb [arch=arm64] http://ports.ubuntu.com/ubuntu-ports noble-updates main universe multiverse
  deb [arch=arm64] http://ports.ubuntu.com/ubuntu-ports noble-security main universe multiverse
  EOF
  # Arch-scoped update: fetch ONLY the ports indexes. A plain
  # `apt-get update` after --add-architecture also tries the stock
  # archive for arm64, 404s there, and exits 100 even though the
  # ports indexes landed fine — the scoped form avoids that.
  sudo apt-get update -o Dir::Etc::sourcelist="sources.list.d/ports-arm64.list" -o Dir::Etc::sourceparts="-" -o APT::Get::List-Cleanup="0"
  sudo apt-get install gcc-aarch64-linux-gnu libgtk-4-dev:arm64 qemu-user
  sudo tee /usr/local/bin/aarch64-linux-gnu-pkg-config >/dev/null <<'EOF'
  #!/bin/sh
  export PKG_CONFIG_LIBDIR=/usr/lib/aarch64-linux-gnu/pkgconfig:/usr/share/pkgconfig
  export PKG_CONFIG_SYSROOT_DIR=/
  exec pkg-config "$@"
  EOF
  sudo chmod +x /usr/local/bin/aarch64-linux-gnu-pkg-config
  ```

  Cross file with `c = 'aarch64-linux-gnu-gcc'`, that wrapper as
  `pkg-config`, and `sys_root = '/usr/aarch64-linux-gnu'`. The trap
  that bites: pkg-config silently finding the host's x86_64 GTK —
  check `meson-logs` for the resolved library paths before
  believing a cross build. Cross test binaries do not run on the
  host; run them under `qemu-aarch64` via Meson's `exe_wrapper`
  or on target hardware, and say which you did.
- **Android:** none. Do not spend time porting GTK; pick the
  alternative skill named in the platform table.

## Gate

Bounded, on the host platform:

```sh
meson setup builddir -Db_sanitize=address,undefined
meson compile -C builddir
meson test -C builddir --print-errorlogs
meson setup builddir-rel -Dbuildtype=release && meson compile -C builddir-rel
```

Report each command's result from the run. A cross build's gate
adds: the cross `meson compile` exits 0 and `file` on the artefact
names the target architecture.

## Pitfalls

- **Host libraries in a cross build** — pkg-config resolving the
  build machine's GTK. Catch: sysroot-scoped pkg-config wrapper,
  and read the Meson log's dependency paths.
- **Missing schemas/icons at runtime on Windows** — the app runs
  on the build machine and falls over on a clean one. Catch:
  bundle schemas and icons, then test the bundle in a clean
  prefix/VM with no GTK on `PATH`.
- **Logic welded to widgets** — untestable without a display.
  Catch: the no-GTK logic layer above; widgets only adapt it.
- **Leaked objects and unfreed callbacks** — GLib ownership is
  manual. Catch: the ASan/UBSan gate build, plus Valgrind on the
  logic tests where available.
- **Chasing an Android port** — there is no route. Catch: the
  platform table; switch frameworks, do not fork GTK.

## Guardrails

- Preconditions: the scaffold's four meson.build files exist verbatim from the framework spec before setup is run, and widget-construction code is kept separate from application logic that never includes <gtk/gtk.h>.
- Forbidden: presenting GTK as having an Android route; believing a Windows cross build whose MINGW_GTK_PREFIX was never provisioned; shipping a bundle untested in a clean prefix with no GTK on PATH.
- Stop conditions: dependency('gtk4') is not found for a claimed target, the ASan/UBSan gate build's meson test reports, or the clean-prefix bundle test fails — that target stops and is reported as not built, not packaged.
- Owner-escalation acts: code signing for distribution, and choosing the phone framework (Qt, NDK, or ImGui skills) when Android is the real target, are the Owner's acts.

## Outputs

- Artefacts: the GTK 4 application and its per-platform bundles: the portable Windows folder/installer with the GTK DLLs, schemas and icon theme; the Linux binary plus its chosen bundle form.
- Homes: the Meson project (meson.build, src/, data/, tests/); bundles at the project's packaging home; gate evidence in the calling lane's record.
- Formats: Meson build with dependency('gtk4'); .ui files and .gresource.xml compiled via gnome.compile_resources(); GLib g_test programs registered with test().
- Verification: the Gate: the ASan/UBSan build compiles and its meson test run is clean, the release build compiles, and each cross artefact's `file` names the target architecture.
- Failure output: the platform or gate step that could not run named with its cause — an unprovisioned Windows prefix, a failing test — never a bundle presented as verified untested.

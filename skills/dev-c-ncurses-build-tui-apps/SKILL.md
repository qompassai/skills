---
name: dev-c-ncurses-build-tui-apps
description: >-
  Build a terminal UI application in C with the curses API: a curses-free core layer under a thin ncurses UI layer, CMake with find_package(Curses), CTest unit tests plus a pseudo-terminal keystroke harness, and an ASan/UBSan gate build. Covers Linux x86_64 native ncursesw, Linux aarch64 cross-compilation with a sysroot toolchain file, Windows as the curses API via PDCursesMod or the MinGW ncurses port with the common-subset rule, and states that Android is a terminal session, not an app target. Use when scaffolding, extending, porting or cross-compiling an ncurses or curses TUI in C. Trigger keywords: ncurses, curses, TUI, PDCurses, initscr, WINDOW, terminfo, pty test.
license: MIT
compatibility: Requires CMake (or Meson with dependency('ncursesw')), a curses development library per target — libncursesw on Linux, PDCursesMod or the MinGW ncurses port on Windows, the target sysroot's ncurses for aarch64 — and python3 for the pseudo-terminal keystroke harness.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# ncurses in C — terminal UI apps

One job: a terminal user-interface application in C against the
curses API — `WINDOW` trees, panels where needed, keyboard and
mouse input, colour pairs — with all application logic in a
curses-free layer underneath. The artefact is a console
executable for Windows and Linux. A TUI is not a phone app:
Android is not a target (see the table).

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows 11 | Yes | Console `.exe` plus the curses DLL it links | The curses API, not the ncurses library: on native Windows the implementation is PDCursesMod (the maintained PDCurses fork), or ncurses built under MinGW, which ncurses itself ships a MinGW/Windows driver for. Code to the common curses subset; ncurses-only extensions do not port |
| Linux x86_64 | Yes | Console binary (distro package or portable tarball) | Native ncurses (`libncursesw`), first-class platform |
| Linux aarch64 | Yes | Same binary form, cross-built with the aarch64 toolchain | Native ncurses for the target, from the target sysroot |
| Android | **No** | — | Not an app form. The binary can run inside a terminal emulator app on a phone, but that is a terminal session, not an Android app: no APK, no activity, no store route. For a phone app use `dev-cpp-qt-build-apps` or `dev-cpp-android-ndk-build-apps` |

## Scaffold

CMake is the default here because its toolchain-file story is
the same one the cross skill teaches; a Meson project with
`dependency('ncursesw')` is equivalent.

```sh
mkdir mytui && cd mytui
# CMakeLists.txt, src/main.c, src/app.c, src/ui.c, tests/
cmake -S . -B build -DCMAKE_BUILD_TYPE=Debug
cmake --build build
./build/mytui
```

Layout: `src/app.*` is the curses-free core — state, commands,
parsing, formatting — with no `<curses.h>` include anywhere.
`src/ui.*` is the only file set that touches curses: `initscr()`,
window creation, the input loop, drawing from core state.
`src/main.c` wires them. `CMakeLists.txt` finds curses portably:
`find_package(Curses)` on Linux, an explicit PDCursesMod target
on Windows, and registers the tests with `enable_testing()`.

## Build, run, test loop

- Dev loop: build, run in a real terminal. A TUI that has only
  ever run in the developer's terminal is untested: also run it
  at 80x24, at an odd size, and with `TERM` set to a limited
  terminal (`xterm`, `vt100`) before calling a screen done.
- Tests: the core layer is unit-tested with plain C test
  programs under CTest — `ctest --test-dir build
  --output-on-failure`. UI behaviour is tested through a
  pseudo-terminal harness (a small Python `pty` driver in
  `tests/`): spawn the binary, send keystrokes, assert on the
  resulting screen text. Cover resize (`SIGWINCH`/`KEY_RESIZE`)
  and clean exit restoring the terminal (`endwin()` on every
  exit path, including error paths).
- Tests land with the feature, half validation (navigation,
  editing, correct rendering of known state) and half
  adversarial (unknown and malformed escape sequences, paste
  floods past the named input bound, zero-size terminal,
  missing terminfo entry failing with a message, not a crash).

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

For ncurses specifically: the gate's debug build carries
`-fsanitize=address,undefined` (GCC/Clang) on the core and UI
objects, and the pty harness runs under that build — curses code
is exactly where out-of-bounds cell writes hide.

## Cross-compilation per platform

The mechanism is the **CMake toolchain file** (or the Meson
cross file) — the general discipline is `dev-c-cross-build-apps`;
the curses-specific parts follow.

- **Windows:** two honest routes. (a) Native or cross with
  MinGW: toolchain file naming `x86_64-w64-mingw32-gcc`, linking
  PDCursesMod built for the same target; bundle the `.exe` with
  `pdcurses.dll`. PDCursesMod is not packaged for this route —
  obtain and build it first (pinned):

  ```sh
  git clone --depth 1 --branch v4.5.3 https://github.com/Bill-Gray/PDCursesMod.git
  make -C PDCursesMod/wincon CC=x86_64-w64-mingw32-gcc AR=x86_64-w64-mingw32-ar
  # install prefix (default /opt/pdcursesmod-mingw64):
  sudo mkdir -p /opt/pdcursesmod-mingw64/include /opt/pdcursesmod-mingw64/lib
  sudo cp PDCursesMod/curses.h /opt/pdcursesmod-mingw64/include/
  sudo cp PDCursesMod/wincon/pdcurses.a /opt/pdcursesmod-mingw64/lib/
  ```

  The toolchain file imports that prefix as the `PDCursesMod`
  imported target (see the framework spec) — `find_package(Curses)`
  alone dies with "Could NOT find Curses" on this route. (b) ncurses' own MinGW port built from source
  with the same cross compiler. Either way, restrict the code
  to the common subset (`<curses.h>`, no `ncursesw`-only calls)
  and test in Windows Terminal and in a plain console host —
  their key and colour behaviour differ. Code signing for
  distribution is Owner-side, noted, not automated.
- **Linux aarch64:** toolchain file with
  `CMAKE_SYSTEM_PROCESSOR=aarch64`,
  `CMAKE_C_COMPILER=aarch64-linux-gnu-gcc`, and
  `CMAKE_SYSROOT`/`CMAKE_FIND_ROOT_PATH` pointing at a sysroot
  that contains the target's `libncursesw` and headers. No such
  sysroot exists by default — build the target ncurses into it
  first (same cure shape as PDCursesMod: obtain, cross-build,
  install into the prefix the toolchain names):

  ```sh
  curl -O https://ftp.gnu.org/gnu/ncurses/ncurses-6.6.tar.gz
  tar xf ncurses-6.6.tar.gz && cd ncurses-6.6
  ./configure --host=aarch64-linux-gnu --prefix=/usr \
    --with-shared --enable-widec \
    --with-build-cc=gcc --with-build-cflags='-O2' \
    --with-strip-program=aarch64-linux-gnu-strip
  make && sudo make DESTDIR=/opt/sysroots/aarch64-linux-gnu install
  # sysroot is now /opt/sysroots/aarch64-linux-gnu (headers+libs under usr/)
  ```

  Two traps in this route, both hit in practice. (1) Strip:
  `make install` strips the target programs (`tic` and friends)
  and the HOST `strip` cannot read an aarch64 binary — install
  dies at the progs step ("Unable to recognise the format of the
  input file"). The `--with-strip-program=` flag above is
  ncurses configure's documented override for the strip program
  used at install; `--disable-stripping` is its other documented
  form. Do not drop the flag and hope. (2) Wide library naming:
  the `--enable-widec` build installs ONLY `libncursesw` — there
  is no `libncurses` in the sysroot. CMake's `FindCurses` seeks
  `libncurses` unless `CURSES_NEED_WIDE` is set to `TRUE` before
  `find_package(Curses)` runs; the spec's aarch64 toolchain file
  sets it. Without it the app configure dies with the original
  `Could NOT find Curses (missing: CURSES_LIBRARY)` even with a
  correct sysroot. The trap:
  CMake's `FindCurses` finding the host's ncurses — print the
  resolved library path at configure time and check the
  architecture with `file` on the artefact. Cross tests do not
  run on the host; run the core tests under `qemu-aarch64` or
  on target hardware and say which.
- **Android:** none. Do not package a terminal binary as an
  app; use the alternative skills in the table.

## Gate

Bounded, on the host platform:

```sh
cmake -S . -B build-asan -DCMAKE_BUILD_TYPE=Debug \
  -DCMAKE_C_FLAGS='-fsanitize=address,undefined'
cmake --build build-asan
ctest --test-dir build-asan --output-on-failure
python3 tests/pty_smoke.py build-asan/mytui
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release && cmake --build build
```

Report each result from the run. A cross build's gate adds the
cross configure/build exiting 0 and `file` naming the target
architecture.

## Pitfalls

- **ncurses extensions on Windows** — code that compiles on
  Linux and fails or misbehaves against PDCursesMod. Catch:
  common subset only; one `ui_port.h` shim owns every
  divergence.
- **Terminal left broken on error exit** — missing `endwin()`
  on an early return. Catch: a single cleanup path; the pty
  harness asserts the terminal mode is restored.
- **Logic inside drawing code** — untestable, unportable.
  Catch: the curses-free core; `ui.*` only renders core state.
- **Assuming one terminal** — terminfo, colour counts and key
  codes vary. Catch: query capabilities, degrade colour and
  mouse off cleanly, test the limited-`TERM` run.
- **Buffer sizes from the terminal, unchecked** — a huge or
  zero geometry breaks layout math. Catch: named `*_MAX`
  bounds and clamped geometry in the core, adversarially
  tested.

## Guardrails

- Preconditions: the curses-free core / thin UI split is in place before features land: src/app.* includes no <curses.h> anywhere, and src/ui.* is the only file set that touches curses.
- Forbidden: ncurses-only extensions in code that must port to PDCursesMod; application logic inside drawing code; a screen called done that has only run in the developer's own terminal at one size and one TERM.
- Stop conditions: the ASan/UBSan ctest run or the pty smoke harness fails, or the terminal mode is not restored on an error exit — the build stops at that gate line.
- Owner-escalation acts: accepting a terminal-capability degradation (colour or mouse off) as the shipped behaviour, and code signing for distribution, are the Owner's acts.

## Outputs

- Artefacts: the console executable per target claimed — Linux binary or tarball, Windows console .exe plus the curses DLL it links — with the core/UI source split intact.
- Homes: the CMake project (src/main.c, src/app.*, src/ui.*, tests/); gate evidence in the calling lane's record.
- Formats: CMake with find_package(Curses) on Linux and an explicit PDCursesMod target on Windows; CTest unit tests plus the python3 pty harness.
- Verification: the Gate: the ASan/UBSan build's ctest all-pass, the pty smoke run passing, the release build compiling, and `file` naming the target architecture on cross artefacts.
- Failure output: the failing gate step named with its output — a failing ctest case, a pty assertion, a broken terminal restore — never a TUI described as done on the dev loop alone.

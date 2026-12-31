---
name: dev-lua-love-build-apps
description: >-
  Build a LÖVE (love2d) Lua application: main.lua and conf.lua project, .love packaging, fused Windows executable, Linux bundles for x86_64 and aarch64, and a real native Android app through love-android Gradle embed builds producing signed APK and AAB artefacts. Covers the dev loop, headless busted tests for love-free modules, per-platform packaging commands, version pinning and signing traps. Use when scaffolding, packaging or cross-building a LÖVE app or game. Trigger keywords: LÖVE, love2d, .love file, love-android, fused exe, Lua game app.
license: MIT
compatibility: >
  Requires the LÖVE (love2d) runtime at one pinned version across desktop, the fused runtime and love-android, with busted for the love-free module tests. The Android form additionally requires love-android cloned with submodules, JDK 17, CMake 3.21+, SDK API 34 and NDK 26.1.10909125 with ANDROID_HOME set, and a Gradle signing config; releases are signed and verified with apksigner. The obsolete apktool repack route is not used.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---


# LÖVE — build Lua apps and games for desktop and phone

One job: a LÖVE (love2d) application written in Lua — `main.lua`
plus modules and assets — that runs on desktop and ships as a
real Android app. LÖVE is a 2D framework: the code draws with
`love.graphics`, handles input, and updates in `love.update`.
This skill composes `dev-lua-fullstack-build-apps` for general
Lua shape, `dev-lua-love2d-build-games` where it already covers
game-specific work, and `dev-lua-tiger-style-apply-tiger-style`
for the code standard; it replaces none of them. The scaffold
source of truth is the programme framework spec for this skill.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes | Portable folder: `love.exe` fused with the `.love` file, plus required DLLs, zipped; no installer by default | Native runtime |
| Linux x86_64 | Yes | `.love` file run by the installed `love` binary, or a fused binary / AppImage-style bundle built around the distro `love` runtime | Native runtime; the `.love` alone needs LÖVE installed |
| Linux aarch64 | Yes, with limits | Same `.love` form, run by an aarch64 `love` build where one is packaged for the target distro | No official prebuilt aarch64 desktop binary is promised — build LÖVE from source or use the distro package, and say which |
| Android | Yes | Signed APK for direct install, signed AAB for Play, built with love-android (Gradle embed build) | Real native runtime app: the LÖVE C++ runtime runs inside an Android activity; it is not a WebView wrapper |

## Scaffold

There is no official project generator. Scaffold by hand:

```text
myapp/
  main.lua          -- love.load, love.update, love.draw
  conf.lua          -- love.conf(t): window, modules, identity
  game/             -- Lua modules (require "game.<name>")
  assets/           -- images, fonts, audio (loaded by relative path)
  tests/            -- busted specs run outside LÖVE where possible
```

Set `t.identity` in `conf.lua` — it names the save directory, so
changing it later orphans user saves. Set `t.window.title`,
`t.window.width/height`, and disable modules the app does not
use (`t.modules.joystick = false` and so on) to cut startup cost.

Package a `.love` file (a zip whose root is `main.lua`, never a
parent folder):

```sh
cd myapp && zip -9 -r ../myapp.love . -x "tests/*"
love ../myapp.love            # run the packaged form, not just the folder
```

## Build, run, test loop

- Run during development: `love .` from the project root.
- Keep simulation and data logic in plain Lua modules that do
  not `require "love"`, so they run under `busted` headlessly:
  `busted tests/`. Presentation code that needs `love.*` is
  tested by a scripted run: launch, drive fixed inputs, assert
  state, quit — never by eye alone.
- Tests are wired from day one, half validation (load, update,
  save round-trip, known layouts) and half adversarial (missing
  asset, corrupt save, zero-size window, hostile input strings,
  oversized level data). Every bound is named: asset counts,
  entity counts, save sizes are `*_MAX` constants.

## Cross-compilation per platform

LÖVE apps are not compiled per platform; the Lua source is the
same and each platform supplies its runtime. The work is
packaging, and each route below is exact.

**Windows.** Download the official LÖVE Windows zip matching
the project's LÖVE version. Fuse: `copy /b love.exe+myapp.love
myapp.exe` (run it under `cmd`), ship `myapp.exe` with every DLL
from that zip except `love.exe` itself. A fused exe that is
missing `lua51.dll`, `SDL2.dll` or `OpenAL32.dll` fails on a
clean machine — test on one.

**Linux x86_64.** Ship the `.love` plus a launcher, or fuse the
same way with the Linux `love` binary where the licence and
distro allow. State the required LÖVE version in the README of
the bundle; a `.love` built for one major LÖVE version is not
guaranteed on another.

**Linux aarch64.** Use the target distro's `love` package if it
exists; otherwise build LÖVE from its source on or for aarch64
with its documented CMake route, then package identically.
Verify the artefact on aarch64 hardware or emulation — an
x86_64 run proves nothing about this cell.

**Android (love-android).** Clone
`https://github.com/love2d/love-android` with submodules
(`git clone --recurse-submodules`). Requirements from that
repo: JDK 17 exactly, CMake 3.21 or later, Android SDK API 34
and NDK 26.1.10909125, `ANDROID_HOME` set. Embed the game:
either copy the project so `app/src/embed/assets/main.lua`
exists, or place the zip as `app/src/embed/assets/game.love`.
Set the application id, version code and string, display name
and icons (the repo's Game Packaging wiki names each field).
Build a release APK and AAB:

```sh
./gradlew assembleEmbedNoRecordRelease   # APK (use *Record* only if the app records microphone)
./gradlew bundleEmbedNoRecordRelease     # AAB for Play
```

Sign release artefacts with the project's keystore through the
Gradle signing config; never ship a debug-signed or unsigned
release. The old embed-plus-apktool repack method is obsolete —
the love-android README says so; do not teach or use it.

## Estate defaults

Tiger Style applies through
`dev-lua-tiger-style-apply-tiger-style`: explicit contracts,
bounded loops, no hidden behaviour. Ponytail: smallest project
that runs; no engine framework layered over LÖVE, no speculative
abstraction. Pin the LÖVE version in `conf.lua` comments and in
the bundle, and pin tool versions in a Nix dev shell where the
project already uses Nix (`dev-nix-cross-packaging` for the
packaging layer). No paid tooling at any step.

## Gate

Bounded, on the host, before any platform claim:

```sh
cd myapp && zip -9 -r ../myapp.love . -x "tests/*"
busted tests/
timeout 30 love ../myapp.love --version
```

For Android, the gate additionally runs the two Gradle release
tasks above and checks both artefacts exist and verify:
`apksigner verify` on the APK. Report each command's real
result; a platform not built is reported unbuilt, not passing.

## Pitfalls

- **Zip with a parent folder** — LÖVE looks for `main.lua` at
  the zip root and exits silently or with a boot error. Catch:
  zip from inside the project root.
- **Version drift** — desktop LÖVE, the fused runtime and
  love-android at different versions behave differently. Catch:
  one version, named in three places, checked in the gate.
- **Save-path surprise** — `t.identity` unset means saves land
  under a default name shared with other prototypes. Catch: set
  identity in the first commit.
- **Desktop-only assumptions** — mouse hover, right-click,
  keyboard-only input and a fixed window size all break on
  Android. Catch: touch and resize handlers from the first slice.
- **Unsigned or debug release** — an APK that will not install
  as an update or an AAB Play rejects. Catch: signing config in
  Gradle, verified with `apksigner`.

## Guardrails

- Preconditions: the platform table is settled first, the LÖVE version is pinned in conf.lua comments and in the bundle, t.identity is set in the first commit, and testable logic lives in modules that do not require love so the busted suite can run headlessly.
- Forbidden: zipping the .love from outside the project root (main.lua must sit at the archive root); shipping an unsigned or debug-signed Android release; presenting a .love file or a WebView as the Android app (the Android form is the native love-android runtime app); using the obsolete apktool repack method; claiming a platform that was not built.
- Stop conditions: busted tests/ fails, the packaged .love does not run under the bounded gate run, a Gradle release task fails, or apksigner verify fails — the release stops at that line; a platform was not built — it is reported unbuilt, not passing.
- Owner-escalation acts: choosing the shipped platform set and the signing identity, and accepting an artefact that fails apksigner verification are the Owner's acts; this skill builds and packages inside the gates and names failures.

## Outputs

- Artefacts: the LÖVE application — main.lua and conf.lua (t.identity set), game/ modules and assets/ — plus its packaged forms per claimed platform: the .love file, the fused Windows executable, the Linux x86_64 and aarch64 bundles, and the signed Android APK and AAB from the love-android embed build — plus the busted test suite for love-free modules and the gate report.
- Homes: the project tree; packaged artefacts in the project's release home the calling brief names; gate evidence in the calling lane's record.
- Formats: the bounded gate of record: zip -9 -r from inside the project root, busted tests/, timeout-bounded love run of the packaged .love; for Android, both Gradle release tasks (assembleEmbedNoRecordRelease and bundleEmbedNoRecordRelease) with apksigner verify on the APK.
- Verification: the Gate: tests pass, the packaged form runs (not only the folder), every claimed artefact exists and — for Android — verifies under apksigner, and the LÖVE version is named consistently in conf.lua, the bundle and love-android.
- Failure output: the failing gate line named, or the unbuilt platform reported unbuilt — never a release described as shipped on a folder run or an unverified artefact.

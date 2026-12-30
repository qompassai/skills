# Framework docs distilled — LÖVE / love-android

Source: LÖVE wiki (love2d.org) and the love2d/love-android
repository README and Game Packaging wiki.
Version distilled: LÖVE 11.5 line; love-android as documented
for JDK 17 / SDK API 34 / NDK 26.1.10909125.
Distilled: 2026-12-30. Work from this file with the network down;
re-check the source before relying on a version-specific field.

## Build system

- A project is a directory (or a zip of it, extension `.love`)
  whose root holds `main.lua`; optional `conf.lua` runs first
  and configures the runtime through `love.conf(t)`.
- Callbacks: `love.load(args)`, `love.update(dt)`,
  `love.draw()`, plus event handlers (`love.keypressed`,
  `love.touchpressed`, `love.resize`, ...). Modules the app does
  not use can be disabled in `conf.lua` to cut startup cost.
- `t.identity` names the per-user save directory; the filesystem
  module writes only inside it.

## Platform model

- Desktop (Windows, Linux): the same Lua source runs on the
  platform's native LÖVE runtime — a C++ binary embedding Lua,
  SDL2 and OpenGL. There is no per-platform compile of the game
  code; packaging supplies the runtime.
- Android: love-android is a Gradle project wrapping the native
  runtime in an Android activity. The game is embedded as assets
  (`app/src/embed/assets/main.lua` tree, or `game.love`). It is a
  native app, not a WebView.
- Linux aarch64: no promised official prebuilt desktop binary;
  a distro package or a source build of LÖVE supplies the runtime.

## Packaging

- `.love`: `zip -9 -r ../game.love .` from the project root.
- Windows fused exe: concatenate `love.exe` + `game.love`;
  ship all DLLs from the official Windows zip alongside.
- Android: `./gradlew assembleEmbedNoRecordRelease` (APK) and
  `./gradlew bundleEmbedNoRecordRelease` (AAB); use the
  `Record` variants only when the app uses the microphone.

## Signing

- Android release artefacts are signed through the Gradle
  signing config with the project's keystore; verify with
  `apksigner verify`. Debug signing is for development installs
  only. Windows code signing for distribution is user-side.

## Traps

- Zip root wrong (parent folder inside) — boot failure.
- JDK other than 17, or SDK/NDK other than the repo's named
  versions — Gradle build failures that look like code errors.
- The embed + apktool repack method is obsolete per the
  love-android README; the Gradle embed build replaces it.
- Desktop input assumptions (hover, right-click, fixed window)
  break on Android touch and resizing.

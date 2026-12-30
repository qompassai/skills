# Capacitor — distilled framework docs

Source: Capacitor documentation (capacitorjs.com/docs —
introduction, getting started, environment setup, Android
workflow, plugin development).
Version distilled: Capacitor 9 documentation track
(9.2.1 — the version the skill's `^9` pin installs; v9 is
the Active track and v8 is in Maintenance per Capacitor's
support policy), as consulted 2026-12-30. A distillation,
not a copy; re-distil when the track moves.

## Build system

- Capacitor is added to an existing web project, not
  scaffolded: install `@capacitor/core` and the CLI, `cap init`
  (app name, appId, webDir), `cap add android` generates the
  native project. Every web change flows through
  `cap sync` (or `cap copy` for assets only), which copies the
  built web bundle from webDir into the native projects and
  updates plugin wiring.
- Toolchain for the 9 track: Node 24 or newer (the CLI's
  engines floor is >=24; it refuses older Node), JDK 21 for
  Android builds (Android Studio's bundled JDK satisfies
  this), and the Android SDK. Every `@capacitor/*` package
  in a project sits on the same major (`^9` here); mixing
  majors is a defect, and an unpinned install silently
  takes whatever the newest major is.
- The native projects are real, checked-in projects (Gradle /
  Android Studio on Android, Xcode on iOS) and are built with
  the platform toolchains — Gradle wrapper commands produce
  the APK/AAB.

## Platform model

- The runtime is a native container hosting a WebView:
  Android System WebView on Android, WKWebView on iOS. The
  web app's HTML/CSS/JS is the UI. JavaScript reaches device
  APIs through the plugin bridge — official plugins, community
  plugins, or local plugins written against the bridge
  (TypeScript interface, Kotlin/Java on Android, Swift on
  iOS).
- Platforms are iOS and Android (plus the plain web). There is
  no Windows or Linux app target; those machines are
  development and build hosts, and Android builds run on any
  of them.

## Packaging

- Android artefact: APK (direct) or AAB (Play), produced by
  the generated Gradle project (`assembleRelease` /
  `bundleRelease`). The web bundle inside is whatever the web
  build emitted into webDir at sync time — a stale web build
  ships a stale app.

## Signing

- Standard Android signing: the release build is signed with
  the project's keystore via Gradle signing config fed from
  properties/environment. Keystores are never committed.
  Play distribution uses the upload key under Play App
  Signing; the local artefact still must be properly signed.

## Traps distilled

- `server.url` in the config can point the shell at a remote
  site instead of the bundled assets — the result is a
  bookmark with an icon: no offline behaviour, likely store
  rejection, and dishonest as an "app".
- WebView behaviour is the device's WebView version, not the
  developer's Chrome; features and bugs vary across the
  installed base.
- Plugins declare permissions and native dependencies on the
  native side; a web-side call to a plugin that is not
  installed/synced fails at runtime on device only.
- Native project edits and web assets live on opposite sides
  of `cap sync`: web assets are overwritten by sync, native
  code is not regenerated — misfiled changes are silently
  lost or silently stale.

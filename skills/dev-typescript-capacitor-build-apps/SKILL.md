---
name: dev-typescript-capacitor-build-apps
description: >-
  Build a phone app with Capacitor and TypeScript by wrapping
  an existing web application in a native shell: the web UI
  runs in the system WebView, native device features are
  reached through Capacitor plugins with Kotlin or Swift code
  behind them, and the result ships as a signed Android APK or
  AAB from a real Gradle project. Capacitor is a WebView
  wrapper, not a native UI framework, and this skill teaches
  when not to use it. Use when deliberately wrapping a web app
  for Android, adding a Capacitor plugin, or judging whether
  Capacitor fits a brief. Trigger keywords: Capacitor, WebView
  wrapper, hybrid app, cap sync, native plugin, wrap web app,
  APK, AAB.
license: MIT
compatibility: Requires Node and pnpm, the Capacitor CLI, a JDK and the Android SDK/Gradle toolchain for Android builds, and a real Android device for the device gate; signing keys stay in the project's own keystore, never in the repo.
metadata:
  origin_lane: framework-app-skills-20261230
---

# Capacitor — a WebView wrapper, used knowingly

**Honesty label, first and always: Capacitor is a wrapper.**
The app's UI is a web application — HTML, CSS, TypeScript —
rendered inside the system WebView (Android System WebView on
Android) within a native shell project. Native code exists in
the shell and in plugins; the screens the user touches are web
screens. Per the user's ruling, a phone app must be a real
phone app with its gaps built, not theatre: a Capacitor app is
real as an installable, signed, store-shipped artefact, and it
is **not** a native-UI app. Never describe it as native, never
let a brief, a store listing, or a report call it one.

One job: take a web app that already earns its keep in a
browser, wrap it with Capacitor where that trade is honestly
worth it, build the native gaps (plugins, permissions,
offline behaviour) properly, and ship a signed APK/AAB. This
skill composes `dev-typescript-fullstack-build-apps` (the web
app being wrapped), `dev-typescript-tiger-style-apply-tiger-style`,
and `dev-typescript-testing-write-tests`.

## When NOT to use Capacitor

- The brief needs native UI behaviour, native navigation
  feel, heavy animation, or sustained 60fps interaction —
  use `dev-typescript-react-native-build-apps`.
- The "app" is a thin shell around a remote website with no
  offline or device capability — that is theatre; ship the
  website (or a PWA via `dev-typescript-nextjs-build-webapps`)
  and say so.
- The core feature lives behind an API the WebView cannot
  reach well (background execution, low-level Bluetooth,
  precise media pipelines) and no plugin exists or can be
  built — the gap is the app; choose the native route.
- Anyone in the chain intends to call the result "native".
  Correct the word before writing any code.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Host / web only | Dev host; the web app itself also runs in a Windows browser | No Windows app artefact — Capacitor does not target Windows |
| Linux x86_64 | Host only | Dev/build host for the Android Gradle build | Build-host role only |
| Linux aarch64 | Host only | Dev/build host for the Android Gradle build | Build-host role only; the artefact targets Android ABIs |
| Android | Yes | Signed APK / signed AAB from the generated Gradle project | **WebView wrapper**: UI is the web app in Android System WebView; native only in shell and plugins |

## Scaffold

Capacitor is added to an existing web app; it does not
scaffold one.

This skill teaches the **Capacitor 9 track** (9.2.1, the
version the `^9` pin installs). Every `@capacitor/*` package
is installed on the same named-major range — an unpinned
install is exactly how a project silently lands on a new
major whose CLI then refuses the project's Node floor.
Capacitor 8 is the previous track, in maintenance; a
project pinned to it is a different revision of this skill,
not a variant of this one.

pnpm is not assumed to be on PATH. Bootstrap it once per
machine, pinned, before any step below:

```bash
npm install -g pnpm@10.34.10
# if the npm global prefix is not on PATH, install into the
# user prefix instead and put ~/.local/bin on PATH:
#   npm install -g --prefix ~/.local pnpm@10.34.10
# or, where the Node install ships Corepack:
#   corepack enable && corepack prepare pnpm@10.34.10 --activate
pnpm --version   # must print 10.34.10 before continuing
```

The project then pins that same version in the
`packageManager` field of `package.json`.

```bash
# inside the existing web app (built output must be static files)
pnpm add @capacitor/core@^9 && pnpm add -D @capacitor/cli@^9
pnpm exec cap init <AppName> <com.example.appid> --web-dir=dist
pnpm add @capacitor/android@^9
pnpm exec cap add android
pnpm build && pnpm exec cap sync android
```

Pin Node 24 in `.nvmrc` — the Capacitor 9 CLI's engines
floor is Node >=24 and it refuses older Node — and
`packageManager` in `package.json`. Layout:

- The web app keeps its own layout; its build output folder is
  the `webDir` Capacitor copies.
- `capacitor.config.ts` — appId, appName, webDir, server and
  plugin config. Reviewed as code. (`cap init` writes the
  `.ts` form in a TypeScript web app and
  `capacitor.config.json` in a plain-JavaScript one; the
  fields are the same.)
- `android/` — a real Gradle project, checked in after
  `cap add`: the shell Activity, manifests, plugin wiring.
  This project is source, not a build artefact; changes to it
  are deliberate.
- `src/` (web side) — device access only through plugin
  interfaces defined in TypeScript, with a web fallback or an
  explicit unavailable state per feature.

## Build, run, test loop

- Web loop first: the app must pass its own web gates
  (`tsc --noEmit`, its unit/e2e suites) in a plain browser
  before any device run counts.
- Device loop: `pnpm build && pnpm exec cap sync android`,
  then open/run from Android Studio or
  `pnpm exec cap run android` to a device or emulator. Test on
  a real device before release claims — WebView versions vary
  by device in ways emulators hide.
- Test: vitest for web and plugin-interface logic; end-to-end
  in the browser for UI; on-device checks for every plugin
  call (granted, denied, unavailable). Tests land with each
  feature, half validation, half adversarial (permission
  denied, plugin missing on web, offline start, stale WebView)
  per the project split.

## Cross-compilation per platform

- **Toolchain (host):** Node 24 or newer (the Capacitor 9
  CLI refuses older Node), JDK 21 (the JDK bundled with
  Android Studio satisfies this; a standalone Gradle route
  names JDK 21 explicitly), and the Android SDK, Gradle via
  the generated project's wrapper. Windows and both
  Linux architectures are hosts; the build is identical.
  On a host with no JDK / Android SDK the Gradle leg is
  UNTESTABLE-HERE — `./gradlew` stops at `JAVA_HOME is not
  set...` — and is reported as such, never as a build result.
- **Build:** `pnpm build` (web), `pnpm exec cap sync android`,
  then in `android/`: `./gradlew assembleRelease` (APK) or
  `./gradlew bundleRelease` (AAB).
- **Signing:** release artefacts are signed with the project's
  keystore, referenced from Gradle properties or the
  environment; the keystore and its passwords never enter the
  repo. An unsigned or debug-signed build is a dev artefact,
  never a release.
- **Plugins:** official plugins cover common device APIs; a
  gap is built as a local plugin — TypeScript interface,
  Android implementation in Kotlin/Java registered with the
  bridge — with its permission declarations in the manifest
  and its denied/unavailable behaviour designed, not
  discovered. A feature whose gap cannot be built is a reason
  to leave Capacitor (see When NOT to use it).
- **Traps:** `cap sync` overwriting web assets while native
  edits survive — know which side of the line a change lives
  on; WebView fragmentation across Android versions; remote-
  URL `server.url` configs that turn the "app" into a browser
  bookmark (store-rejection and honesty failure in one);
  permissions requested by plugins the config never declared.

## Project defaults

Tiger Style: plugin interfaces are explicit contracts with
typed results and named bounds; web fallbacks are explicit
states, never silent no-ops. Ponytail: wrap only what exists
and works as a web app; build only the plugins the brief
actually needs. Tests from day one in the project split. The
honesty label travels with the artefact: release notes and
store copy say WebView/wrapper where a user-facing claim about
the app's nature is made.

## Dynamic tool loading

Default surface: shell, editor, `tsc`, the web app's test
runners. Android SDK/Gradle tooling loads for device runs and
release builds; Android Studio is a user-side tool, not a gate
dependency.

## Gate

- Web gates green in a browser: `pnpm exec tsc --noEmit` and
  the web test suites.
- `pnpm build && pnpm exec cap sync android` clean, and
  `./gradlew assembleRelease` produces an APK whose signing
  verifies (`apksigner verify`).
- The APK installs and runs on a real Android device, with
  every plugin feature exercised in granted and denied states.
- All reporting calls the artefact a WebView-wrapped app.

## Pitfalls

- **Wrapper sold as native** — the founding failure of this
  route. Catch: the honesty label, in the skill, the record,
  and the store copy.
- **Remote-URL shell** — `server.url` pointing at the live
  site. Catch: bundle the web build (`webDir`); offline start
  is part of the gate.
- **Theatre gaps** — features stubbed to look present. Catch:
  every plugin call has a designed denied/unavailable state,
  tested on device.
- **WebView drift** — behaviour differing by the device's
  WebView version. Catch: real-device gate, minimum WebView
  assumptions stated in the config review.
- **Sync confusion** — editing copied web assets inside
  `android/` (lost on next sync) or expecting native edits to
  regenerate. Catch: web changes in the web app, native
  changes in the Gradle project, sync in between.
## Outputs

- Artefact: the wrapped app in the web app's own tree — the Capacitor configuration, the checked-in `android/` Gradle project, any local plugins, and the signed APK/AAB from the release build, every report calling the artefact a WebView-wrapped app.
- Verification: the web gates, `cap sync` and `assembleRelease` output, `apksigner verify` on the artefact, and the real-device run with plugin features exercised in granted and denied states.
- Failure output: the failing gate's log excerpt and the named pitfall it matches, reported before any retry; an unrun device gate is reported as unrun, not as passing.

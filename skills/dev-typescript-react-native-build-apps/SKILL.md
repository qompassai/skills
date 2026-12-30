---
name: dev-typescript-react-native-build-apps
description: >-
  Build a real native phone app with React Native and Expo in
  TypeScript: create-expo-app scaffold, file-based routing, native
  modules through the Expo SDK and config plugins, Jest and React
  Native Testing Library tests from day one, and signed Android
  APK/AAB builds through EAS Build or the local Gradle route.
  Linux and Windows appear only as development and build hosts,
  never as app targets. Use when scaffolding, extending, or
  releasing a React Native or Expo phone app. Trigger keywords:
  React Native, Expo, EAS Build, Android APK, AAB, native module,
  config plugin, phone app.
license: MIT
metadata:
  origin_lane: framework-app-skills-20261230
---

# React Native + Expo — a real native phone app

One job: a phone app whose UI is real native views rendered by
React Native, written in TypeScript, scaffolded with Expo, and
released as a signed Android APK/AAB. This skill composes
`dev-typescript-tiger-style-apply-tiger-style` for the code
standard, `dev-typescript-testing-write-tests` for the test
idiom, and `dev-typescript-fullstack-build-apps` when the app
talks to a TypeScript backend; it replaces none of them.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Host only | Dev/build host; Android emulator or a physical device for runs | Not an app target — React Native does not ship this app to Windows |
| Linux x86_64 | Host only | Dev/build host; local Gradle builds and `eas build --local` run here | Build-host role only, stated plainly: no Linux phone/desktop artefact exists |
| Linux aarch64 | Host only | Dev host; Android builds still target Android ABIs (arm64-v8a etc.) | Build-host role only; the host CPU is not an app target |
| Android | Yes | Signed APK (direct install) / signed AAB (Play Store) | Real native app: native views, native modules, Hermes JS engine |

Windows as a target would be the separate react-native-windows
fork; it is out of scope here and is never claimed by this skill.

## Scaffold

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
pnpm create expo-app@latest <app-name> --template default
cd <app-name>
pnpm install
```

Pin Node in `.nvmrc` and the package manager in the
`packageManager` field of `package.json`; one lockfile
(`pnpm-lock.yaml`), never two package managers. Layout the
scaffold produces and this skill keeps:

- `src/app/` — file-based routes (expo-router); screens only.
  The current default template nests the routes under `src/`;
  there is no root-level `app/`.
- `src/components/`, `src/constants/`, `src/hooks/` — as the
  template ships them; add `src/features/` as features grow.
- `src/lib/` — framework-free domain code, typed errors, named
  `*_MAX` bounds; no React Native imports here.
- `app.json` / `app.config.ts` — app identity, `android.package`,
  permissions; dynamic config in `app.config.ts` only.
- `eas.json` — NOT produced by the scaffold. It is created by
  the EAS configure step under Cross-compilation below; the
  build profiles (development / preview / production) live
  there once it exists.
- `plugins/` — NOT produced by the scaffold either. Create it
  only when a local config plugin must survive `expo prebuild`.

## Build, run, test loop

- Develop: `pnpm expo start`, then a development build on a
  device or emulator (`pnpm expo run:android`). Expo Go is a
  smoke check only; any native module takes the app out of
  Expo Go, so the development build is the loop of record.
- After changing native dependencies or config: `pnpm expo
  prebuild` regenerates `android/`; never hand-edit generated
  native files that a config plugin should own.
- Types: the untouched template FAILS `pnpm exec tsc --noEmit`
  (TS2307 / TS2882): it imports `./animated-icon.module.css`
  and side-effect-imports `@/global.css`, and ships no CSS
  type declarations. Add `src/types/css.d.ts` (the template
  tsconfig's `**/*.ts` include picks it up):

  ```ts
  declare module "*.module.css" {
    const classes: { [key: string]: string };
    export default classes;
  }
  declare module "*.css";
  ```

  With that file, the untouched scaffold's `tsc --noEmit`
  exits 0 (verified on the Expo 58 template, 2026-12-30).
- Test tooling: the template ships none — no `test` script,
  no Jest, no React Native Testing Library. Install and wire
  it before gating on tests:

  ```bash
  pnpm add -D jest jest-expo @testing-library/react-native @types/jest test-renderer
  ```

  In `package.json` add the script `"test": "jest"` and the
  config `"jest": { "preset": "jest-expo", "moduleNameMapper":
  { "\\.css$": "<rootDir>/test/css-stub.js" } }`, and create
  `test/css-stub.js` containing `module.exports = {};` — Jest
  cannot parse CSS, so the imports the declarations above
  satisfy for `tsc` are stubbed for Jest. RNTL v14's `render`
  is async: `await render(...)`. Verified end-to-end on the
  template: `pnpm test` runs and passes with this wiring.
- Test: `pnpm exec tsc --noEmit`, then `pnpm test`. Tests
  land with each feature,
  half validation (renders, navigation, happy-path data) and
  half adversarial (denied permission, offline failure, malformed
  API payload, oversized list) per the project split.
- Type and lint gates run before every build profile is cut.

## Cross-compilation per platform

There is no desktop cross-compile in this skill; the build
targets are Android ABIs inside one APK/AAB.

- **Toolchain (host):** Node pinned as above, JDK 17, Android
  SDK with the platform and build-tools the project's Gradle
  plugin selects, `ANDROID_HOME` set. EAS Build supplies this
  toolchain on its runners; a local route must match it.
  JDK 17 and the Android SDK are prerequisites of the local
  Gradle leg specifically: on a host without them `./gradlew`
  stops at `JAVA_HOME is not set and no 'java' command could
  be found in your PATH` — that leg is UNTESTABLE-HERE there,
  not failed, and is reported as such.
- **EAS configure (once, before any `eas build`):** the
  scaffold produces no `eas.json`, so there are no profiles
  for `eas build` to run until:

  ```bash
  pnpm add -D eas-cli
  pnpm exec eas init               # link the project to an Expo account
  pnpm exec eas build:configure    # writes eas.json with the build profiles
  ```

  The hosted route needs an Expo account at `eas init`; with
  no account, the local Gradle route below is the route.
- **EAS route (default):**
  `pnpm exec eas build --platform android --profile preview`
  produces a signed APK for testers;
  `--profile production` produces a signed AAB for Play.
  EAS manages the upload keystore unless the project brings its
  own credentials.
- **Local Gradle route (offline / project-only):**
  `pnpm expo prebuild --platform android`, then
  `cd android && ./gradlew assembleRelease` (APK) or
  `./gradlew bundleRelease` (AAB). Signing reads a keystore
  referenced from `android/gradle.properties` variables or the
  environment — the keystore file and its passwords never enter
  the repo.
- **Signing:** every release artefact is signed. A debug build
  is not a release; an unsigned or debug-signed APK is never
  shipped or reported as one.
- **Traps:** ABI splits silently shrinking device coverage;
  Hermes vs JSC differences hiding a runtime error until release
  mode; native modules that work in Expo Go's subset and fail in
  a real build; SDK/NDK drift between the EAS image and a local
  machine producing different binaries; permissions declared in
  `app.json` not matching what a library actually requests.

## Project defaults

Tiger Style throughout (explicit contracts, bounded work, typed
errors, no hidden behaviour); ponytail — the smallest change
that solves the problem, no speculative native modules. Tests
from day one in the project half/half split. Node and the
toolchain are pinned (`.nvmrc`, `eas.json` image where used);
where the project pins toolchains with Nix, the flake lives in
the app repo, never inside this skill. Changesets bookkeeping
per `dev-typescript-changesets-declare-changes` for user-visible
changes.

## Dynamic tool loading

Default surface: shell, editor, `tsc`, Jest. The Android SDK /
Gradle tooling loads only for local builds and native work;
EAS CLI loads only when a build profile is configured or run.

## Gate

- `pnpm install --frozen-lockfile` succeeds.
- `pnpm exec tsc --noEmit` clean; `pnpm test` green.
- `pnpm exec eas build --platform android --profile preview`
  (or the local `./gradlew assembleRelease`) produces an APK
  that installs and launches on a device or emulator.
- The artefact's signing is verified (`apksigner verify`) for
  local builds; an unverified artefact is reported as such.
- On a host with no JDK / Android SDK, the Gradle leg is
  reported UNTESTABLE-HERE (its named prerequisites), never
  as a build result; on a host with no Expo account, the EAS
  leg is likewise not run and the Gradle route is the gate.

## Pitfalls

- **Claiming Linux or Windows as targets** — they are hosts.
  Catch: the platform table above; correct anyone who asks for
  a "Linux build" of the app to the build-host route.
- **Expo Go as proof** — it hides native-module failures.
  Catch: gate on a development build, not Expo Go.
- **Hand-edited generated native code** — wiped by the next
  prebuild. Catch: config plugins own native changes.
- **Keystore in the repo or chat** — Catch: credentials live in
  EAS or the project secret store, never in files under version
  control.
- **Release-mode-only bugs** — Hermes, minification, and
  ProGuard/R8 only bite in release. Catch: the preview profile
  is a release build; test it, not only the dev loop.

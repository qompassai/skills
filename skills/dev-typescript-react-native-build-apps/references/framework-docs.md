# React Native + Expo — distilled framework docs

Source: React Native documentation (reactnative.dev — get
started, environment setup) and Expo documentation
(docs.expo.dev — EAS Build introduction, Android build-process
reference, local builds).
Version distilled: current docs track as consulted 2026-12-30
(React Native docs recommend building new apps with a framework
such as Expo; EAS Build docs as published for the current EAS
CLI). This file is a distillation, not a copy; re-distil when
the docs track moves.

## Build system

- One TypeScript codebase; Metro bundles the JavaScript, Hermes
  is the JS engine on device. Native code compiles through the
  generated Gradle (Android) / Xcode (iOS) projects.
- Expo's Continuous Native Generation: `expo prebuild` generates
  the `android/` and `ios/` projects from `app.json` /
  `app.config.ts` plus config plugins. Generated projects are
  build artefacts of the config, not hand-maintained sources.
- EAS Build runs the same steps remotely: prepare credentials,
  tarball the project, in a fresh container install dependencies,
  run `expo-doctor`, run prebuild for CNG projects, inject the
  signing configuration into Gradle (`android/app/eas-build.gradle`),
  run `./gradlew`, and return the artefact. `eas build --local`
  runs those steps on the developer's own machine (macOS or
  Linux for Android).

## Platform model

- Targets are phones: Android and iOS. UI is native views —
  React components map to platform widgets, native modules call
  platform SDKs. There is no Linux or Windows app target in
  React Native itself; Windows and Linux machines are
  development/build hosts (Android builds run on Linux runners
  under EAS; iOS builds require macOS runners).
- Android ABIs (arm64-v8a, armeabi-v7a, x86_64 for emulators)
  are packaged inside one APK/AAB; ABI splits trade size for
  coverage and must be chosen deliberately.

## Packaging

- Preview/internal distribution: APK. Play Store: AAB (the
  production profile default under EAS).
- Build profiles live in `eas.json` (development / preview /
  production); the profile selects distribution channel, build
  type, and credentials behaviour. `eas.json` is not scaffold
  output: `eas init` + `eas build:configure` create it.

## Signing

- Android requires every installable artefact to be signed with
  a keystore certificate. EAS can generate and hold the upload
  keystore, or the project supplies its own credentials; the
  keystore is injected at build time and is never committed.
- Local route: signing config in Gradle reads keystore path and
  passwords from properties/environment. Verify with
  `apksigner verify --print-certs` before calling an APK done.

## Traps distilled

- Expo Go ships a fixed native-module set; a project with any
  other native module needs a development build.
- Release builds differ from dev: Hermes bytecode, minified JS,
  R8/ProGuard on the native side — test the preview profile.
- SDK, NDK, JDK and Gradle-plugin versions are a matched set;
  the EAS image and a local machine that disagree produce
  different binaries and different failures.
- The default template imports CSS (`*.module.css` plus a
  side-effect `global.css` import) and ships no CSS type
  declarations: `tsc --noEmit` fails TS2307/TS2882 until a
  declaration file (`declare module "*.module.css"` /
  `declare module "*.css"`) is added, and Jest needs the same
  imports stubbed through `moduleNameMapper`.
- The template ships no test tooling at all (no `test`
  script, Jest or React Native Testing Library) — all three
  are an explicit install-and-wire step, not scaffold output.
- Permissions are declared in config (`app.json` /
  `app.config.ts`) and enforced by the OS at runtime; a library
  that needs a permission the config does not declare fails on
  device, not at build time.

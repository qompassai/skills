---
name: dev-kotlin-gradle-build-android-apps
description: >-
  Run the Gradle workflow for an estate Android project in Kotlin DSL: committed Wrapper and one compatible Gradle/AGP/Kotlin version set, settings and module layout, version catalogs, build types and product flavors, unit and instrumented test wiring, honest signing (Play App Signing or external keystore, never credentials in the repo), and AAB/APK production for the Play and F-Droid routes, with the native jniLibs packaging variant. Worked shapes are ghost and LightShow on primo. Use when building, configuring, or releasing an Android app. Trigger keywords: Gradle, gradlew, build.gradle.kts, AAB, APK, version catalog, product flavor, signing, AGP.
license: MIT
compatibility: >
  Requires a JDK 17 Android Gradle project with a committed Wrapper, and the Android SDK for the project's compileSdk. Tiger Style Kotlin discipline is loaded, not restated.
metadata:
  origin_lane: skills-gap-audit-20261231
  content_label: sfw
---

# Gradle — build and release Android apps (Kotlin DSL)

One job: the Gradle workflow for an estate Android project — layout, version pinning, variants, test wiring, signing, and bundle/APK production. Gradle *discipline* (committed Wrapper, compatible-version pinning, Wrapper changes treated as executable changes, dependency verification) is owned by `dev-kotlin-tiger-style-apply-tiger-style` and is loaded, not restated. UI work is K-2's (`dev-kotlin-compose-build-android-apps`), which presupposes this skill.

Two estate shapes of record, both verified on primo:
- **Conventional app — ghost:** primo `~/.GH/Qompass/ghost/android/` — top-level `build.gradle.kts` pins AGP 8.8.2 / Kotlin 2.2.10 / Compose plugin 2.2.10 (`apply false`), app module compileSdk/targetSdk 36, minSdk 26, a `fastlane directory` directory, and an F-Droid recipe draft weighing Play App Signing against F-Droid source builds.
- **Native-packaging app — LightShow:** primo `~/.GH/Qompass/LightShow/android/` — compileSdk 36, buildTools 37.0.0, NDK 30.0.16248370, per-ABI `jniLibs` (arm64-v8a / armeabi-v7a / x86_64) packaging a Rust cdylib, release minification on, and no signingConfig declared on purpose (Play App Signing holds the keys).

## Procedure

1. **Wrapper first.** Commit `gradlew` and `the gradle wrapper directory`; every build runs through `gradlew`, never a system Gradle. Pin Gradle, AGP, Kotlin and plugin versions together in the top-level build file and check them against tiger-style's compatibility references before changing any one of them.
2. **Kotlin DSL layout.** `settings.gradle.kts` names the project and its modules; root `build.gradle.kts` declares plugins with versions (`apply false`); each module applies what it uses. Shared dependency versions go in a version catalog (`the gradle version catalog file`) once a second module or a second use site exists — not before.
3. **Module and SDK facts in one place.** `namespace`, `applicationId`, compileSdk/targetSdk/minSdk, Java/Kotlin target (17 in both estate shapes) live in the app module's `defaultConfig`; nothing repeats them elsewhere.
4. **Variants and flavors only for a real difference.** `debug`/`release` build types by default (debug may carry an `applicationIdSuffix`, as ghost's does). Product flavors only where the shipped artefact genuinely differs (a different applicationId, endpoint, or feature set) — each flavor is a build, test and release cost, named before it is added.
5. **Wire both test kinds into `check`.** JVM unit tests (`test`) and instrumented tests (`connectedAndroidTest`, runner `androidx.test.runner.AndroidJUnitRunner`) are declared with their dependencies in the module build file, so `check` proves only what is wired — wire both, per tiger-style's warning.
6. **Signing honestly.** Release signing comes from an external keystore referenced by properties/environment, never credentials in the build file or the repo. Where Play App Signing holds the keys, declare no signingConfig and say so in a comment (LightShow's shape). Where F-Droid builds from source, the recipe and the build must agree on applicationId and version facts (ghost's draft discipline).
7. **Produce the artefact the route needs.** `gradlew bundleRelease` for the Play route (AAB); `gradlew assembleRelease` for a direct/F-Droid APK. Record the exact task, the artefact path, its versionCode/versionName, and its hash in the run record.
8. **Native variant (when the app packages a native library).** Declare `ndkVersion`, `abiFilters`, and the `jniLibs` source dir (LightShow's shape); the per-ABI `.so` files are built by their own toolchain route (e.g. `cargo ndk`) and land in `jniLibs` before the Gradle build — Gradle packages them, it does not build them.

## Dynamic tool loading

Minimal default: `gradlew` (the committed Wrapper), JDK 17. Loads on stated conditions only: fastlane when the Play release route is exercised; `cargo ndk` only for the native variant (step 8); dependency-verification tooling when the lock/verification files change.

## Gate

- `gradlew --version` — the Wrapper's pinned Gradle runs.
- `gradlew check` — unit tests and lint wired into check pass.
- `gradlew bundleRelease` (Play route) or `assembleRelease` (APK route) — the release artefact is produced.
- Artefact inspection: applicationId, versionCode/versionName and (native variant) the per-ABI `.so` entries inside the artefact match the record.
- No secrets check: no keystore password or key material appears in any build file or committed properties file.

## Pitfalls

- **System Gradle instead of the Wrapper** — a different Gradle than the project pins. Catch: step 1.
- **Version drift one plugin at a time** — AGP/Kotlin/Compose pins are a compatible set, not independent numbers. Catch: step 1's set check.
- **A flavor for every idea** — build/test/release cost multiplies silently. Catch: step 4's named-difference rule.
- **Credentials in the build file** — the repo becomes the keystore. Catch: step 6 and the gate's no-secrets check.
- **Instrumented tests declared but never wired** — `check` passes while the device tests never run. Catch: step 5.

## Guardrails

- Preconditions: an Android Gradle project (or a scaffold brief) with its release route — Play, F-Droid, or direct APK — named or explicitly assumed on the record
- Forbidden: system Gradle; credentials or key material in build files or the repo; UI/Compose content (K-2 owns it); general JVM/server Gradle content (no estate artefact); CI service setup
- Stop conditions: any gate step fails — the build does not count until the full gate passes
- Owner-escalation acts: adding a product flavor, changing the release route, or any signing-key act (key generation, Play Console enrolment) — named and escalated; signing acts are the Owner's

## Outputs

- Artefacts: the Gradle project (Wrapper, settings, root and module build files, version catalog where earned), wired test tasks, and the produced AAB/APK
- Homes: the Android project tree under work
- Formats: Kotlin DSL throughout; versions pinned as one compatible set; release artefact with recorded hash and version facts
- Verification: the full gate above, reported from real runs
- Failure output: the failing gate step and its output; a test kind declared but not wired is reported as unproven, not covered

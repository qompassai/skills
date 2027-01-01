---
name: dev-kotlin-compose-build-android-apps
description: >-
  Build a Jetpack Compose Android app on the Gradle substrate: scaffold against the pinned Compose BOM, single-activity setContent entry, screens as stateless composables with state hoisted to ViewModels, sealed-result state collected lifecycle-aware, typed navigation, one Material 3 theme module, and the test pairing of JVM unit tests for logic plus instrumented Compose UI tests for screens. Worked example is ghost on primo. Use when building or extending a Compose app. Trigger keywords: Jetpack Compose, composable, Compose BOM, Material 3, NavHost, ViewModel, createComposeRule, Android app UI.
license: MIT
compatibility: >
  Requires an Android project on the dev-kotlin-gradle-build-android-apps substrate, the Compose plugin and a pinned Compose BOM, and a device or emulator for the instrumented UI-test leg. Android only.
metadata:
  origin_lane: skills-gap-audit-20261231
  content_label: sfw
---

# Jetpack Compose — build Android apps on the Gradle substrate

One job: build a Jetpack Compose Android app — scaffold, single-activity structure, navigation, state discipline, Material 3 theming, and the test pairing — on the substrate `dev-kotlin-gradle-build-android-apps` (K-3) provides. Every step here runs through that Gradle workflow; this skill teaches no Gradle content of its own. Code discipline is `dev-kotlin-tiger-style-apply-tiger-style` (sealed result types, structured concurrency, lifecycle discipline), loaded not restated.

Worked example of record: ghost, primo `~/.GH/Qompass/ghost/android/` — app module applies `org.jetbrains.kotlin.plugin.compose`, compileSdk/targetSdk 36, Compose BOM 2024.10.00, Material 3, `activity-compose` 1.9.2, lifecycle-viewmodel-compose 2.8.6; screens under `the ghost app ui source directory` (inbox, compose, reader, setup, Tor gate, theme); unit tests `MessageBodyExtractorTest`, `ReaderDecryptFlowTest`, `RecipientKeyStoreTest`; instrumented Compose UI test `MessageReaderScreenTest`.

## Procedure

1. **Scaffold against the pinned BOM.** App module per K-3 with the Compose plugin applied, `buildFeatures.compose = true`, and the Compose BOM as a platform dependency so every Compose artefact version comes from one pinned set (ghost's BOM 2024.10.00 shape). Add `activity-compose`, Material 3, and lifecycle-compose artefacts deliberately, each for a named use.
2. **Single activity, Compose entry.** One `ComponentActivity` whose `setContent` installs the theme and the root composable (ghost's `MainActivity`/`GhostApp` shape). No fragment or View hierarchy beside it; a named interop need is the only exception, recorded.
3. **Screens as stateless composables, state hoisted.** Each screen takes its state and event callbacks as parameters; state lives in a ViewModel (or a named state holder) above the screen. A composable that reaches for a repository, a network call, or a global object is a defect, not a shortcut.
4. **State as sealed results.** Loading / content / error are a sealed type the screen renders exhaustively — the estate's sealed-result discipline from tiger-style. Collection of flows in the UI uses the lifecycle-aware route (`collectAsStateWithLifecycle`), never a bare collect that outlives the screen.
5. **Navigation with typed routes.** One navigation host, routes as typed destinations, arguments validated at the destination boundary. Deep links only where the app's contract names them.
6. **Material 3 theming in one theme module.** Colour scheme, typography and shapes defined once (ghost's `the theme package` shape); screens consume theme values, never raw colours or sizes scattered per screen. Preview annotations on representative screens, with preview data that is fake by construction.
7. **Media surfaces only when named.** A Media3/ExoPlayer surface enters via an `AndroidView`/player holder with its lifecycle owned by the screen's ViewModel and released on dispose — only when the brief names media playback; it is not scaffold furniture.
8. **Test in the demonstrated pairing.** Plain JVM unit tests for logic (extractors, flows, stores — ghost's three unit tests); instrumented Compose UI tests for screens (`createComposeRule`/`createAndroidComposeRule`, semantics assertions — ghost's `MessageReaderScreenTest`). Every new screen lands with its UI test; every new logic unit with its unit test.

## Dynamic tool loading

Minimal default: `gradlew` tasks via K-3, the Kotlin compiler gate via tiger-style. Loads on stated conditions only: Compose tooling/preview artefacts in debug builds only; Media3 only under step 7's named-media condition.

## Gate

Run through K-3's Gradle gate, plus:
- `gradlew test` — unit tests pass, including the new logic tests.
- `gradlew connectedAndroidTest` on a device or emulator — Compose UI tests pass (where no device is available this leg is reported NOT RUN with its reason, never as passed).
- Compiler warnings-as-errors clean (tiger-style's load-bearing gate).
- ktlint and detekt clean at their pinned versions.

## Pitfalls

- **State inside the composable** — recomposition resets or duplicates it, and the screen is untestable. Catch: step 3's hoisting.
- **Bare flow collection** — work outlives the screen and leaks across configuration changes. Catch: step 4's lifecycle-aware collection (tiger-style's lifecycle discipline).
- **Logic in the screen** — decrypt/parse/store work inside a composable cannot be unit-tested. Catch: ghost's pairing — logic in units with JVM tests, screens with UI tests.
- **Per-screen styling** — the app drifts into N themes. Catch: step 6's single theme module.
- **Debug tooling in release** — `ui-tooling` as an `implementation` dependency ships tooling to users. Catch: tooling artefacts are `debugImplementation` (ghost's shape).

## Guardrails

- Preconditions: an Android project on the K-3 Gradle substrate (or a scaffold brief that lands it first), with the app's screens and navigation named or explicitly assumed on the record
- Forbidden: Gradle workflow changes (K-3 owns them — route them there); a second activity/View hierarchy without a named interop reason; state or side effects inside composables; Compose Multiplatform content (separately grilled, NOT ADAPTED); mail/PGP/Tor content (ghost is the worked example, not the subject)
- Stop conditions: any gate step fails, or a gate leg cannot run and is reported NOT RUN — the app does not count as fully gated until every leg has run
- Owner-escalation acts: adding a media surface, a deep-link contract, or a new navigation root the brief never gave — named and escalated

## Outputs

- Artefacts: the Compose app — single activity, root composable and theme, screens with hoisted state and sealed results, typed navigation, and the unit + instrumented UI test pairing
- Homes: the Android project tree under work (app module sources and both test source sets)
- Formats: Material 3 theme from one module; Compose versions from one pinned BOM
- Verification: the full gate above, reported from real runs, with any NOT RUN leg named
- Failure output: the failing gate step and its output; a screen without its UI test is reported as untested, not covered

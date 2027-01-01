# Estate artefacts — verified on primo 2026-12-31

- primo `~/.GH/Qompass/ghost/android/app/build.gradle.kts` — Compose plugin applied, compileSdk/targetSdk 36, minSdk 26, `compose = true`, BOM `androidx.compose:compose-bom:2024.10.00` as platform for main and androidTest, Material 3, `activity-compose:1.9.2`, `lifecycle-viewmodel-compose:2.8.6`, `lifecycle-runtime-compose:2.8.6`, coroutines-android 1.8.1, junit 4.13.2 (unit), `ui-test-junit4` + `androidx.test.ext:junit:1.2.1` (instrumented), `ui-tooling` as debugImplementation only.
- The ghost app sources on primo (under the ghost android app module) — `GhostApp.kt`, `MainActivity.kt`, ui screens (ComposeScreen, InboxScreen, MessageReaderScreen, SetupScreen, TorGateScreen) plus the theme package.
- Tests: unit — `MessageBodyExtractorTest`, `ReaderDecryptFlowTest`, `RecipientKeyStoreTest`; instrumented — `MessageReaderScreenTest`.
- Partial coverage this skill closes: tiger-style references carry Compose compatibility tables and a lifecycle eval case — evaluation material, not a build workflow.

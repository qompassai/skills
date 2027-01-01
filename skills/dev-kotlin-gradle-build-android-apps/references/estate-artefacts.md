# Estate artefacts — verified on primo 2026-12-31

- primo `~/.GH/Qompass/ghost/android/` — root `build.gradle.kts`: AGP 8.8.2, Kotlin 2.2.10, Compose plugin 2.2.10 (all `apply false`); app module: namespace/applicationId `ai.qompass.ghost`, compileSdk/targetSdk 36, minSdk 26, debug `applicationIdSuffix = ".debug"`, Java/Kotlin 17, `fastlane directory` present, F-Droid recipe draft in the tree.
- primo `~/.GH/Qompass/LightShow/android/app/build.gradle.kts` — namespace `ai.qompass.lightshow`, compileSdk 36, buildTools 37.0.0, `ndkVersion = "30.0.16248370"`, abiFilters arm64-v8a/armeabi-v7a/x86_64, `jniLibs` srcDir for the Rust cdylib, release minify on, no signingConfig on purpose (Play App Signing), Java/Kotlin 17.
- Partial coverage this skill closes: primo served `dev-kotlin-tiger-style-apply-tiger-style` references carry Gradle discipline and an unexecuted JVM-only DSL fragment — no workflow, variants, signing, or release route.

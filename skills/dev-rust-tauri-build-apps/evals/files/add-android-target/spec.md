# Spec

Existing Tauri 2 desktop app. Add the Android target: initialise the generated project, add the four Android rustup targets, gate the desktop-only updater plugin out of the mobile build, and produce a signed release APK/AAB using the keystore configured in the generated Android project (keystore.properties loaded by the release signingConfigs in app/build.gradle.kts). Do not commit any credential.

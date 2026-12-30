# Framework docs distilled — Godot 4

Source: Godot Engine official documentation
(docs.godotengine.org, stable): Exporting for Android,
exporting / presets and command-line export pages.
Version distilled: Godot 4 (stable docs).
Distilled: 2026-12-30. Work from this file with the network down.

## Build system

- A project is `project.godot` plus scenes (`.tscn`), scripts
  (`.gd`) and resources. There is no compile step for GDScript
  at export: the export template binary for the target carries
  the engine, and the project's data ships as a `.pck` beside
  (or embedded in) the binary.
- Export templates must be installed and must match the editor
  version exactly; exports are driven by presets stored in
  `export_presets.cfg`.

## Platform model

- Each platform/architecture pair has its own template:
  Windows x86_64, Linux x86_64, Linux arm64, Android, and more.
  Exporting is therefore a cross step from any editor host.
- Headless export: `godot --headless --path . --export-release
  "<preset name>" <output path>` (and `--export-debug`).
- Android: two export methods — the pre-built APK template, or
  a Gradle build from the installed Android build template.
  New Play submissions require AAB, and AAB requires the
  Gradle build.

## Packaging

- Windows: `.exe` + `.pck`. Linux: binary + `.pck`, per
  architecture. Android: APK (direct install / other stores)
  or AAB (Play).
- Android setup: OpenJDK 17; Android SDK with platform-tools,
  build-tools, platform, NDK and CMake at the versions the
  docs name for the engine version; Java SDK Path and Android
  SDK Path set in Editor Settings. Do not use a distro-packaged
  Android SDK on Linux — the docs warn it is often outdated.

## Signing

- Debug exports sign with an auto-generated debug keystore.
- Release: generate a keystore with
  `keytool -v -genkey -keystore <name>.keystore -alias <alias>
  -keyalg RSA -validity 10000`, fill the Android preset's
  Release / Release User / Release Password fields, and uncheck
  Export With Debug. Keystore and key passwords currently must
  match. Environment variables can supply export signing
  options outside the editor.

## Traps

- Template/editor version mismatch — the standing export failure.
- APK size: by default an APK carries both armv7 and arm64
  native libraries; the preset's architecture checkboxes trim it.
- Same package name with a different signing key already
  installed on a device blocks install until it is removed.
- C# projects exporting to Android are experimental (docs) —
  GDScript projects do not carry that limit.

---
name: dev-gdscript-godot-build-apps
description: >-
  Build a Godot 4 GDScript application and export it cross-platform: export templates matched to the editor version, one reviewed preset per platform in export_presets.cfg, headless --export-release builds for Windows, Linux x86_64 and Linux arm64, and Android signed APK plus Gradle-build AAB with a release keystore. Composes the project Godot scene-building skill for scenes and covers export, signing and template traps only. Use when setting up Godot export presets, packaging or cross-exporting a GDScript app. Trigger keywords: Godot export, export_presets.cfg, export templates, GDScript app, Android AAB Godot, headless export.
license: MIT
metadata:
  origin_lane: framework-app-skills-20261230
---


# Godot — build GDScript apps and export them per platform

One job: a Godot 4 project written in GDScript that exports to
Windows, Linux x86_64, Linux aarch64 and Android through export
presets and the matching export templates. The engine is the
framework; the cross-compile route is templates + presets, not
a compiler flag on the script. This skill composes
`ai-mcp-mcp-skill-over-mcp-async-build-godot-scenes` for scene
construction — it does not rproject it — plus
`dev-gdscript-fullstack-build-apps` and
`dev-gdscript-tiger-style-apply-tiger-style`. The scaffold
source of truth is the programme framework spec for this skill.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes | Exported `.exe` with its `.pck` (or embedded-pck build), zip or installer wrapper | Native engine binary from the official template |
| Linux x86_64 | Yes | Exported x86_64 binary + `.pck` | Native template binary |
| Linux aarch64 | Yes | Exported arm64 binary + `.pck`, using the Linux arm64 export template | Native template binary; the editor host is normally x86_64 — export is a cross step, test on aarch64 |
| Android | Yes | Signed APK for direct install; signed AAB for Play (AAB requires the Gradle build template) | Real native app: the engine's Android runtime (native library + activity), not a WebView wrapper |

## Scaffold

Create the project in the editor (New Project) or by hand —
`project.godot` is a text file and the minimal tree is:

```text
myapp/
  project.godot
  export_presets.cfg
  icon.svg
  scenes/main.tscn
  scripts/main.gd
  tests/            -- GdUnit4 or GUT suites, plus scripted smoke scenes
```

Install the export templates matching the editor version
exactly (Editor → Manage Export Templates, or `--export-*`
fails with "no export template found"). Template version and
editor version are one unit; a mismatch is the most common
export failure.

## Build, run, test loop

- Run in editor (F5) for iteration; run headless for gates:
  `godot --headless --path . --quit-after 120` as a smoke boot,
  and the project's test runner (GdUnit4/GUT command line) for
  suites.
- Tests wired from day one, half validation (scene loads, state
  machines, save round-trips, signal wiring) and half
  adversarial (missing resource, corrupt save, zero/negative
  values into every exported property, input floods). Keep game
  logic in scripts that tests can instantiate without the full
  scene tree where the design allows.
- One preset per platform lives in `export_presets.cfg` in the
  repo, reviewed like code — a preset edited only in a local
  editor is an unreviewed build config.

## Cross-compilation per platform

All exports are headless-reproducible once templates and
presets exist:

```sh
godot --headless --path . --export-release "Windows Desktop" build/windows/myapp.exe
godot --headless --path . --export-release "Linux x86_64"    build/linux-x64/myapp
godot --headless --path . --export-release "Linux arm64"     build/linux-arm64/myapp
godot --headless --path . --export-release "Android"         build/android/myapp.apk
```

**Windows / Linux.** Presets select the matching template
architecture (x86_64, arm64). Ship binary + `.pck` together;
test the exported folder on a clean machine, not the editor's
"run" button, which hides missing-resource errors the export
strips differently.

**Android.** Setup per the official Exporting for Android
docs: OpenJDK 17 and the Android SDK (platform-tools,
build-tools, platform, NDK and CMake at the versions the docs
name for the engine version in use), with the Java SDK Path
and Android SDK Path set in Editor Settings. A plain APK
export uses the pre-built template; an AAB — required for new
Play submissions — needs a Gradle build: install the Android
build template into the project (Project → Install Android
Build Template), enable the Gradle build in the preset, and
export with format AAB. Signing: create the release keystore
once (`keytool -v -genkey -keystore myapp.keystore -alias
myapp -keyalg RSA -validity 10000`), fill the preset's Release
keystore / user / password fields, and uncheck Export With
Debug for release. Debug exports use the auto-generated debug
keystore and are never a release. Keep the keystore in the
project secret store; losing it breaks update continuity.

**Traps that bite.** Template/editor version mismatch; an
Android package name that is not a valid unique reverse-domain
identifier; version code not raised between Play uploads; APK
carrying both armv7 and arm64 native libraries when one would
do (preset architecture checkboxes control size); C# projects
on Android are experimental — this skill is GDScript, and a
project that mixes in C# inherits that limit.

## Project defaults

Tiger Style through
`dev-gdscript-tiger-style-apply-tiger-style`: explicit types
where GDScript allows, named bounds, no unguarded awaits on
freed objects. Ponytail: engine built-ins (signals, groups,
resources) before custom frameworks; no plugin without a named
need. Scene construction itself follows the composed Godot
scene skill. Where the project pins the engine, the version is
recorded in `project.godot` and the gate, and Nix packaging of
exports follows `dev-nix-cross-packaging`.

## Gate

Bounded, headless, on the host:

```sh
godot --headless --path . --quit-after 120
godot --headless --path . --export-release "Linux x86_64" build/linux-x64/myapp
```

Plus the project's test runner (GdUnit4 or GUT, invoked by its
own documented headless command) — the gate report names the
runner used and its real result. An export preset never run
is reported unbuilt, not passing.

## Pitfalls

- **Template mismatch** — exports fail or silently use stale
  templates. Catch: templates installed per editor version,
  version named in the gate log.
- **Editor-run success, export failure** — resources referenced
  by string paths that the export strips. Catch: gate on the
  exported artefact, on a clean folder.
- **Debug-signed release** — Export With Debug left checked.
  Catch: release checklist in the preset review.
- **AAB without Gradle build** — Play export fails or produces
  an APK where an AAB was claimed. Catch: Gradle build enabled
  in the preset, artefact extension checked in the gate.
- **Scene work drifting into this skill** — building scenes
  belongs to the composed scene skill; this skill owns presets,
  templates, export and signing.

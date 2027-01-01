# Touch map — dev-kotlin-compose-build-android-apps

What this skill touches across the estate. Paths use $-variable form wherever a variable form exists and are machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - gradlew (via K-3)
  - java (JDK 17)
paths_read:
  - primo ~/.GH/Qompass/ghost/android/app/build.gradle.kts (BOM, plugins, test deps; read-only)
  - the ghost app ui screens and theme on primo (read-only)
  - primo ~/.GH/Qompass/ghost/android/app/src/test/ and src/androidTest/ (test pairing; read-only)
paths_written:
  - the project tree: app/src/main/java/<pkg>/ (activity, screens, theme, navigation)
  - the project tree: app/src/test/ (unit tests)
  - the project tree: app/src/androidTest/ (Compose UI tests)
processes_services:
  - gradlew test and connectedAndroidTest via K-3 (local/emulator processes only)
sibling_skills:
  - dev-kotlin-gradle-build-android-apps (K-3 substrate, presupposed)
  - dev-kotlin-tiger-style-apply-tiger-style (sealed results, lifecycle and coroutine discipline loaded)
external_services:
  - none (free/open toolchain only: Compose, Material 3, AndroidX)

provenance:
  generated_from: bundle text (author-written at authoring time)
  sources: SKILL.md, skill.yaml
  date: 2026-12-31
  verification: artefacts named in references verified firsthand on primo 2026-12-31 via hatch the hatch primo-ssh wrapper

dynamic_loading:
  default_surface: gradlew tasks via K-3, Kotlin compiler gate
  conditional:
    - Media3/ExoPlayer: loads only when the brief names media playback

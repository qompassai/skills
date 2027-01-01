# Touch map — dev-kotlin-gradle-build-android-apps

What this skill touches across the estate. Paths use $-variable form wherever a variable form exists and are machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - gradlew (committed Wrapper)
  - java (JDK 17)
paths_read:
  - primo ~/.GH/Qompass/ghost/android/build.gradle.kts and app/build.gradle.kts (conventional shape, read-only)
  - primo ~/.GH/Qompass/LightShow/android/app/build.gradle.kts (native shape, read-only)
  - the project tree: settings.gradle.kts
  - the project tree: the gradle version catalog file
paths_written:
  - the project tree: build.gradle.kts
  - the project tree: app/build.gradle.kts
  - the project tree: app/build/outputs/ (AAB/APK artefacts)
processes_services:
  - gradlew build, check, bundle and assemble tasks (local build processes only)
sibling_skills:
  - dev-kotlin-tiger-style-apply-tiger-style (Gradle discipline loaded, not restated)
  - dev-kotlin-compose-build-android-apps (K-2: UI on this substrate)
external_services:
  - none (free/open toolchain only: Gradle Wrapper, AGP, Kotlin; Play Console and F-Droid are release routes, not build dependencies)

provenance:
  generated_from: bundle text (author-written at authoring time)
  sources: SKILL.md, skill.yaml
  date: 2026-12-31
  verification: artefacts named in references verified firsthand on primo 2026-12-31 via hatch the hatch primo-ssh wrapper

dynamic_loading:
  default_surface: gradlew, JDK 17
  conditional:
    - fastlane: loads when the Play release route is exercised
    - cargo ndk: loads only for the native jniLibs variant

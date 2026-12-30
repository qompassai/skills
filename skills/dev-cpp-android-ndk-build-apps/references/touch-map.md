# Touch map — dev-cpp-android-ndk-build-apps

What this skill touches across the project, in the exemplar's shape.
Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - cmake (host tests and manual native configure)
  - ctest
  - gradle (project gradlew)
  - $ANDROID_NDK/build/cmake/android.toolchain.cmake
  - $ANDROID_NDK ndk-stack
  - $ANDROID_SDK/build-tools apksigner
  - $ANDROID_SDK/platform-tools adb
  - file
paths_read:
  - $PWD (the app under construction: build files, sources, toolchain/cross files)
paths_written:
  - the app tree: Gradle project, app/src/main/cpp/, AndroidManifest.xml, assets/, res/, tests/ (host tests, lifecycle_smoke.py), per-ABI build directories, archived unstripped .so files per release
processes_services:
  - the app's own build, test and dev-run processes, started and stopped by the gate runs
sibling_skills:
  - dev-cpp-tiger-style-apply-tiger-style (the C++ code standard)
  - dev-cpp-testing-write-tests (the test idiom)
  - dev-cpp-fullstack-build-apps (general C++ app shape)
  - dev-c-cross-build-apps (the general cross-file discipline this skill specialises for the NDK)
external_services:
  - none required; source and package downloads use the distro, MSYS2, Qt, or Android SDK/NDK channels the skill names only

dynamic_loading:
  default: shell, editor, the native build system and CTest named in SKILL.md
  on_condition: a device or emulator (adb target) loads only for install, on-device tests and the lifecycle smoke suite

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml; Android Developers NDK documentation (developer.android.com/ndk)
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme

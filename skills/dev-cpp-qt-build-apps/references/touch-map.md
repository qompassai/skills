# Touch map — dev-cpp-qt-build-apps

What this skill touches across the project, in the exemplar's shape.
Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - cmake
  - ctest
  - ninja
  - qt-cmake (per-kit wrapper)
  - windeployqt
  - androiddeployqt
  - qmllint
  - $ANDROID_SDK_ROOT/build-tools apksigner / adb
  - keytool (keystore creation, user-side)
  - qemu-aarch64 (aarch64 tests, when used)
paths_read:
  - $PWD (the app under construction: build files, sources, toolchain/cross files)
paths_written:
  - the app tree: CMakeLists.txt, src/, qml/, android/ package source, tests/, one build directory per target (build-android, build-aarch64, ...)
processes_services:
  - the app's own build, test and dev-run processes, started and stopped by the gate runs
sibling_skills:
  - dev-cpp-tiger-style-apply-tiger-style (the C++ code standard)
  - dev-cpp-testing-write-tests (the test idiom)
  - dev-cpp-fullstack-build-apps (general C++ app shape)
  - dev-c-cross-build-apps (toolchain-file discipline under the Qt wrappers)
external_services:
  - none required; source and package downloads use the distro, MSYS2, Qt, or Android SDK/NDK channels the skill names only

dynamic_loading:
  default: shell, editor, the native build system and CTest named in SKILL.md
  on_condition: the Qt for Android kit, SDK/NDK and Gradle packaging load only for an Android build; the aarch64 Qt build loads only for that target

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml; Qt 6 documentation at doc.qt.io (Android command-line builds, Google Play publishing, build from source)
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme

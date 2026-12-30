# Touch map — dev-cpp-imgui-build-apps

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
  - gradle (android-project gradlew)
  - $ANDROID_NDK clang via Gradle/CMake
  - $ANDROID_SDK_ROOT/build-tools apksigner / adb
  - file
paths_read:
  - $PWD (the app under construction: build files, sources, toolchain/cross files)
paths_written:
  - the app tree: CMakeLists.txt, src/, third_party/imgui/, third_party/SDL3/, android-project/, one build directory per target
processes_services:
  - the app's own build, test and dev-run processes, started and stopped by the gate runs
sibling_skills:
  - dev-cpp-tiger-style-apply-tiger-style (the C++ code standard)
  - dev-cpp-testing-write-tests (the test idiom)
  - dev-cpp-fullstack-build-apps (general C++ app shape)
  - dev-c-cross-build-apps (toolchain-file discipline for the desktop cross builds)
external_services:
  - none required; source and package downloads use the distro, MSYS2, Qt, or Android SDK/NDK channels the skill names only

dynamic_loading:
  default: shell, editor, the native build system and CTest named in SKILL.md
  on_condition: Gradle, the NDK and the Android signing tools load only for an Android package build

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml; SDL3 wiki (README-android, README-cmake) and Dear ImGui project docs
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme

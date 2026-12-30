# Touch map — dev-c-cross-build-apps

What this skill touches across the project, in the exemplar's shape.
Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - meson
  - ninja
  - cmake
  - ctest
  - x86_64-w64-mingw32-gcc
  - aarch64-linux-gnu-gcc
  - $ANDROID_NDK clang (aarch64-linux-android<API>-clang)
  - pkg-config (target-prefixed)
  - file
  - readelf
  - qemu-aarch64 (cross tests, when used)
  - adb (Android test runs, when used)
paths_read:
  - $PWD (the app under construction: build files, sources, toolchain/cross files)
paths_written:
  - the consuming project's cross/ tree (Meson cross files, CMake toolchain files) and one build directory per target
processes_services:
  - the app's own build, test and dev-run processes, started and stopped by the gate runs
sibling_skills:
  - dev-c-tiger-style-apply-tiger-style (the C code standard)
  - dev-c-testing-write-tests (the test idiom)
  - dev-c-fullstack-build-apps (general C app shape)
  - dev-cpp-android-ndk-build-apps (the Android packaging and signing route this skill hands off to)
external_services:
  - none required; source and package downloads use the distro, MSYS2, Qt, or Android SDK/NDK channels the skill names only

dynamic_loading:
  default: shell, editor, the native build system and CTest named in SKILL.md
  on_condition: qemu-aarch64 / Wine / adb executors load only when cross tests are actually executed for that target

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml; Meson Cross compilation docs, CMake cmake-toolchains manual, Android NDK guides
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme

# Touch map — dev-c-ncurses-build-tui-apps

What this skill touches across the project, in the exemplar's shape.
Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - cmake
  - ctest
  - gcc / clang
  - x86_64-w64-mingw32-gcc
  - aarch64-linux-gnu-gcc
  - python3 (pty test harness)
  - qemu-aarch64 (cross tests, when used)
paths_read:
  - $PWD (the app under construction: build files, sources, toolchain/cross files)
paths_written:
  - the app tree: CMakeLists.txt, src/ (core, ui, main), tests/ (CTest programs, pty_smoke.py), cmake/ toolchain files, build directories
processes_services:
  - the app's own build, test and dev-run processes, started and stopped by the gate runs
sibling_skills:
  - dev-c-tiger-style-apply-tiger-style (the C code standard)
  - dev-c-testing-write-tests (the test idiom)
  - dev-c-fullstack-build-apps (general C app shape)
  - dev-c-cross-build-apps (CMake toolchain-file discipline)
external_services:
  - none required; source and package downloads use the distro, MSYS2, Qt, or Android SDK/NDK channels the skill names only

dynamic_loading:
  default: shell, editor, the native build system and CTest named in SKILL.md
  on_condition: PDCursesMod build tooling loads only for the Windows target; qemu-aarch64 loads only to run aarch64 cross tests

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml; ncurses project docs and PDCursesMod docs
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme

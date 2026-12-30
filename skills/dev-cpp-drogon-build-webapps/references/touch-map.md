# Touch map — dev-cpp-drogon-build-webapps

What this skill touches across the project, in the exemplar's shape.
Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - cmake
  - ctest
  - drogon_ctl
  - aarch64-linux-gnu-gcc / g++
  - conan (Windows dependencies)
  - curl (gate health check)
  - file
  - systemd (deployment, where used)
  - qemu-aarch64 (cross tests, when used)
paths_read:
  - $PWD (the app under construction: build files, sources, toolchain/cross files)
paths_written:
  - the service tree: CMakeLists.txt, main.cc, config.json, controllers/, filters/, models/, views/, plugins/, tests/, cmake/ toolchain files, build directories; the deployment directory (binary + config + views/static)
processes_services:
  - the app's own build, test and dev-run processes, started and stopped by the gate runs
sibling_skills:
  - dev-cpp-tiger-style-apply-tiger-style (the C++ code standard)
  - dev-cpp-testing-write-tests (the test idiom)
  - dev-cpp-fullstack-build-apps (general C++ app shape)
  - dev-c-cross-build-apps (toolchain-file discipline)
external_services:
  - none required; source and package downloads use the distro, MSYS2, Qt, or Android SDK/NDK channels the skill names only

dynamic_loading:
  default: shell, editor, the native build system and CTest named in SKILL.md
  on_condition: Conan loads only for the Windows dependency route; qemu-aarch64 loads only to run aarch64 tests

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml; Drogon project README and installation wiki (drogonframework/drogon)
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme

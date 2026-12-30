# Touch map — dev-c-gtk-build-apps

What this skill touches across the project, in the exemplar's shape.
Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - meson
  - ninja
  - gcc / clang
  - x86_64-w64-mingw32-gcc
  - aarch64-linux-gnu-gcc
  - pkg-config
  - glib-compile-schemas
  - xvfb-run (headless GUI tests)
  - qemu-aarch64 (cross tests, when used)
paths_read:
  - $PWD (the app under construction: build files, sources, toolchain/cross files)
paths_written:
  - the app tree: meson.build, src/, data/ (.ui, .gresource.xml), tests/, cross/ files, build directories, the Windows bundle prefix
processes_services:
  - the app's own build, test and dev-run processes, started and stopped by the gate runs
sibling_skills:
  - dev-c-tiger-style-apply-tiger-style (the C code standard)
  - dev-c-testing-write-tests (the test idiom)
  - dev-c-fullstack-build-apps (general C app shape)
  - dev-c-cross-build-apps (Meson cross-file / CMake toolchain discipline)
external_services:
  - none required; source and package downloads use the distro, MSYS2, Qt, or Android SDK/NDK channels the skill names only

dynamic_loading:
  default: shell, editor, the native build system and CTest named in SKILL.md
  on_condition: MSYS2/gvsbuild tooling loads only for a Windows-host build; qemu-aarch64 loads only to run aarch64 cross tests

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml; GTK official docs (gtk.org Windows installation; docs.gtk.org Building GTK)
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme

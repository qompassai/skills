# Touch map — dev-go-wails-build-apps

What this skill touches across the project. Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - go
  - wails3 (v3 line) / wails (v2 line)
  - npm (frontend toolchain, where the frontend uses one)
  - file (artefact architecture check)
paths_read:
  - $PWD (the app under construction: project files, lockfiles, per-platform heads)
paths_written:
  - the app tree: source, per-platform project heads, packaging and signing config, tests
processes_services:
  - the app's own dev server / hot-reload process and test runners, started and stopped by the gate runs
sibling_skills:
  - dev-go-tiger-style-apply-tiger-style (the code standard every layer is written to)
  - dev-go-fullstack-build-apps (the general Go build shape this skill specialises)
  - dev-go-testing-write-tests (the test idiom the day-one wiring follows)
  - dev-go-tdd-drive-development (test-first loop, when a slice is built test-first)
  - dev-go-fyne-build-apps (the supported Go route for Android briefs)
external_services:
  - none required; package restores use the configured public package registry only (NuGet / Go module proxy)

dynamic_loading:
  default: shell, editor, go, the framework CLI of record
  on_condition: frontend toolchain (npm and its dev server) loads when the frontend is built or tested; NSIS/packaging tooling loads only for the installer leg; Android NDK tooling never loads — the cell is not supported

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml, references/framework-docs.md
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme

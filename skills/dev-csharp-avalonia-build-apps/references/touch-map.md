# Touch map — dev-csharp-avalonia-build-apps

What this skill touches across the project. Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - dotnet
  - apksigner (Android SDK build-tools)
  - file (artefact architecture check)
paths_read:
  - $PWD (the app under construction: project files, lockfiles, per-platform heads)
paths_written:
  - the app tree: source, per-platform project heads, packaging and signing config, tests
processes_services:
  - the app's own dev server / hot-reload process and test runners, started and stopped by the gate runs
sibling_skills:
  - dev-csharp-tiger-style-apply-tiger-style (the code standard every layer is written to)
  - dev-csharp-fullstack-build-apps (the general C# build shape this skill specialises)
  - dev-csharp-testing-write-tests (the test idiom the day-one wiring follows)
  - dev-csharp-tdd-drive-development (test-first loop, when a slice is built test-first)
external_services:
  - none required; package restores use the configured public package registry only (NuGet / Go module proxy)

dynamic_loading:
  default: shell, editor, dotnet, the framework CLI of record
  on_condition: Android SDK tooling loads when the Android head is built or deployed; packaging tools (AppImage/deb tooling) load only for the bundle leg the brief names

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml, references/framework-docs.md
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme

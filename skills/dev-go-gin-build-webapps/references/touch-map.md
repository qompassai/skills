# Touch map — dev-go-gin-build-webapps

What this skill touches across the project. Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - go
  - templ (server-rendered form only)
  - file (artefact architecture check)
  - curl (gate smoke requests)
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
external_services:
  - none required; package restores use the configured public package registry only (NuGet / Go module proxy)

dynamic_loading:
  default: shell, editor, go, the framework CLI of record
  on_condition: templ CLI loads only for the server-rendered form; database migration tooling loads for data-layer work; proxy/systemd tooling loads when deployment files are written

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml, references/framework-docs.md
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme

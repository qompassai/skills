# Touch map — dev-typescript-fullstack-build-apps

What this skill touches across the project, in the exemplar's shape.
Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - node
  - pnpm
  - tsc
  - biome
  - vitest
  - playwright
paths_read:
  - $PWD/package.json, pnpm-workspace.yaml, tsconfig*.json (the app under construction)
paths_written:
  - the app workspace: apps/, packages/, migrations, tests
processes_services:
  - the app's own dev/test servers, started and stopped by the gate runs
sibling_skills:
  - dev-typescript-tiger-style-apply-tiger-style (the code standard every layer is written to)
  - dev-typescript-changesets-declare-changes (release bookkeeping per user-visible change)
  - dev-typescript-testing-write-tests (the test idiom the day-one wiring follows)
  - dev-tdd-run (the agnostic test-first loop, when a slice is built test-first)
external_services:
  - none required; package installs use the configured npm registry only

dynamic_loading:
  default: shell, editor, tsc, biome, vitest
  on_condition: Playwright browser tooling loads when an end-to-end path is written or run; database tooling loads for migration or data-layer work

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported at authoring; central resolution check by the programme

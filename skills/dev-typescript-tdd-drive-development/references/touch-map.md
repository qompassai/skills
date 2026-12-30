# Touch map — dev-typescript-tdd-drive-development

What this skill touches across the project, in the exemplar's shape.
Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - node
  - pnpm
  - vitest
  - jest
  - tsc
  - biome
paths_read:
  - $PWD/package.json, tsconfig*.json, the repo's existing test setup
paths_written:
  - test files beside the module under test; the production change each cycle specifies
processes_services:
  - none beyond the test runner; API-level cycles use the framework's in-process test client
sibling_skills:
  - dev-tdd-run (the agnostic parent loop this skill renders in TypeScript idiom)
  - dev-typescript-tiger-style-apply-tiger-style (the code standard GREEN and REFACTOR apply)
  - dev-typescript-testing-write-tests (the test idiom and split the cycle's tests follow)
  - dev-rust-tdd-drive-development (sibling statement of the same loop in Rust idiom)
external_services:
  - none required

dynamic_loading:
  default: shell, editor, vitest (or the repo's jest), tsc, biome
  on_condition: no further surface loads; Playwright belongs to the testing and full-stack skills, not this loop

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported at authoring; central resolution check by the programme

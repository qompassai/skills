# Touch map — dev-typescript-testing-write-tests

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
  - playwright
  - tsc
paths_read:
  - $PWD/package.json, tsconfig*.json, existing test setup of the repo under test
paths_written:
  - test files beside the code under test and under the repo's test directories; Playwright specs
processes_services:
  - the app under test in-process or as a test server; throwaway test database/schema
sibling_skills:
  - dev-typescript-tiger-style-apply-tiger-style (strict profile the tests type-check under)
  - dev-typescript-tdd-drive-development (governs when these tests are written test-first)
  - dev-tdd-run (the agnostic loop and split this skill renders in TypeScript idiom)
  - dev-rust-testing-write-tests (sibling statement of the project split in Rust idiom)
external_services:
  - none required; third-party APIs under test are mocked at the boundary, never called live

dynamic_loading:
  default: shell, editor, vitest (or the repo's jest), tsc
  on_condition: Playwright browser tooling loads when end-to-end tests are written or run

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported at authoring; central resolution check by the programme

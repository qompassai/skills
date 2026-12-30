# Touch map — dev-typescript-nextjs-build-webapps

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - node
  - pnpm
  - tsc
  - vitest
  - playwright
  - next (project-local via pnpm exec)
paths_read:
  - $PWD/package.json, next.config.ts, tsconfig.json (the app under construction)
paths_written:
  - the app tree: src/app/, src/server/, src/components/, src/lib/, .next/ build output (standalone unit when configured)
processes_services:
  - the Next.js dev server during development and the production server during gate runs, both stopped afterwards
sibling_skills:
  - dev-typescript-fullstack-build-apps (layering and contracts discipline)
  - dev-typescript-tiger-style-apply-tiger-style (code standard)
  - dev-typescript-testing-write-tests (test idiom)
  - dev-typescript-react-native-build-apps (the native Android alternative this skill names)
  - dev-typescript-capacitor-build-apps (the WebView-wrapper alternative, with its label)
external_services:
  - none required; deployment target is a host the project controls; package installs use the configured npm registry

dynamic_loading:
  default: shell, editor, tsc, vitest
  on_condition: Playwright loads for end-to-end runs against the production build; database tooling loads for migration or data-layer work

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml, references/framework-docs.md
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme

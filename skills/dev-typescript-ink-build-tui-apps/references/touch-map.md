# Touch map — dev-typescript-ink-build-tui-apps

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - node
  - pnpm
  - tsc
  - vitest
  - tsup (or the project's bundler, on condition, for executable builds)
paths_read:
  - $PWD/package.json, tsconfig.json (the app under construction)
  - stdin/stdout terminal capabilities at runtime (TTY detection, window size)
paths_written:
  - the app tree: src/cli.tsx, src/App.tsx, src/components/, src/core/, src/hooks/, dist/ build output
processes_services:
  - the TUI process itself during dev and gate runs, exited before the run ends
sibling_skills:
  - dev-typescript-tiger-style-apply-tiger-style (code standard)
  - dev-typescript-testing-write-tests (test idiom)
  - dev-typescript-fullstack-build-apps (framework-free domain discipline)
  - dev-typescript-react-native-build-apps (the Android alternative this skill names)
external_services:
  - none required; npm registry only when the package route is published or installed

dynamic_loading:
  default: shell, editor, tsc, vitest, ink-testing-library
  on_condition: bundler and single-executable tooling load when a distribution artefact is built

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml, references/framework-docs.md
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme

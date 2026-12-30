# Touch map — dev-typescript-electron-build-apps

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - node
  - pnpm
  - tsc
  - vitest
  - playwright (Electron driver, on condition)
  - electron
  - electron-builder / electron-forge (one per project, project-local)
  - electron-rebuild (native modules, on condition)
paths_read:
  - $PWD/package.json, tsconfig*.json, forge.config.* or electron-builder.yml (the app under construction)
paths_written:
  - the app tree: src/main/, src/preload/, src/renderer/, src/shared/, out/ or dist/ packaging output
processes_services:
  - the app's own Electron processes during dev and gate runs, stopped afterwards
  - renderer dev server in development only
sibling_skills:
  - dev-typescript-tiger-style-apply-tiger-style (code standard)
  - dev-typescript-testing-write-tests (test idiom)
  - dev-typescript-fullstack-build-apps (renderer frontend shape, when it is a full web app)
  - dev-typescript-react-native-build-apps (the Android alternative this skill names)
  - dev-typescript-capacitor-build-apps (the WebView-wrapper Android alternative, with its label)
external_services:
  - none required; package installs use the configured npm registry and the Electron binary mirror the packager is configured with

dynamic_loading:
  default: shell, editor, tsc, vitest
  on_condition: Playwright Electron driver loads for end-to-end work; packager and electron-rebuild load when a release target is built

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml, references/framework-docs.md
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme

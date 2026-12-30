# Touch map — dev-typescript-capacitor-build-apps

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - node
  - pnpm
  - tsc
  - cap (Capacitor CLI, project-local via pnpm exec)
  - java (JDK 21 for Gradle builds)
  - gradle (via the generated android/gradlew wrapper only)
  - adb / apksigner (Android SDK, device runs and signing verification)
paths_read:
  - $PWD/package.json, capacitor.config.ts, tsconfig.json (the web app under wrapping)
paths_written:
  - the web app's build output (webDir), capacitor.config.ts, the checked-in android/ Gradle project, local plugin code
processes_services:
  - the web dev server during the web loop, stopped afterwards
  - the app on an emulator or device during on-device checks
sibling_skills:
  - dev-typescript-fullstack-build-apps (the web app being wrapped)
  - dev-typescript-tiger-style-apply-tiger-style (code standard)
  - dev-typescript-testing-write-tests (test idiom)
  - dev-typescript-react-native-build-apps (the native alternative this skill names)
  - dev-typescript-nextjs-build-webapps (the PWA alternative this skill names)
external_services:
  - none required; package installs use the configured npm registry

dynamic_loading:
  default: shell, editor, tsc, web test runners
  on_condition: Android SDK/Gradle tooling loads for device runs, plugin work and release builds

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml, references/framework-docs.md
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme

# Touch map — dev-python-mobile-build-apps

What this skill touches across the project, in the exemplar's shape.
Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - uv
  - python
  - buildozer
  - briefcase
  - pytest
  - pyinstaller (Kivy desktop packaging)
  - gradle (via Briefcase Android builds)
  - apksigner / keytool (signing)
  - Android SDK/NDK + JDK (managed by buildozer or Briefcase)
paths_read:
  - $PWD/pyproject.toml, uv.lock (the app under construction)
  - $PWD/main.py, buildozer.spec (Kivy route)
  - $PWD/pyproject.toml [tool.briefcase] (BeeWare route)
paths_written:
  - the app project tree: source, tests, packaging config, build output
processes_services:
  - the app's own dev/test servers and packaged builds, started and stopped by the gate runs
sibling_skills:
  - dev-python-tiger-style-apply-tiger-style (the code standard every module is written to)
  - dev-python-fullstack-build-apps (the general Python app shape this skill specialises)
  - dev-python-testing-write-tests (the test idiom the day-one wiring follows)
  - dev-python-uv-release-package (uv packaging and release bookkeeping)
  - dev-tdd-run (the agnostic test-first loop, when a slice is built test-first)
external_services:
  - none required; package installs use the configured PyPI index only; Android/Play store upload is the user's act

dynamic_loading:
  default: shell, editor, uv, pytest
  on_condition: packaging/deploy tooling loads only for a release build; Android SDK/NDK tooling loads only for an Android build

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml; public Kivy, buildozer and BeeWare Briefcase documentation consulted 2026-12-30
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme

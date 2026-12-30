# Touch map — dev-python-pyside-build-apps

What this skill touches across the project, in the exemplar's shape.
Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - uv
  - python
  - pyside6-deploy
  - pyside6-android-deploy
  - pyside6-uic
  - pyside6-designer
  - pytest
  - keytool (Android keystore)
  - Android SDK/NDK + JDK 17 (Android builds only)
paths_read:
  - $PWD/pyproject.toml, uv.lock (the app under construction)
  - $PWD/main.py, pysidedeploy.spec, app/ (the app under construction)
  - $ANDROID_SDK_ROOT, $ANDROID_NDK_ROOT (Android builds only)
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
  sources: SKILL.md, skill.yaml; public Qt for Python documentation (doc.qt.io/qtforpython-6) consulted 2026-12-30
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme

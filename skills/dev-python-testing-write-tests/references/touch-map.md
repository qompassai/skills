# Touch map — dev-python-testing-write-tests

What this skill touches across the project. Paths use $-variable form
wherever a variable form exists and are machine-named (hatch / primo)
where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - uv
  - python3
paths_read:
  - $PROJECT/pyproject.toml (pytest and Hypothesis configuration)
  - $PROJECT/src/<pkg>/ (the code under test)
paths_written:
  - $PROJECT/tests/ (test modules, conftest.py at the narrowest level that fits)
processes_services:
  - none (the default suite is hermetic: no network, no external services)
sibling_skills:
  - dev-python-tdd-drive-development (owns the order tests are written in)
  - dev-tdd-run (agnostic parent: what a good test is, boundary-only mocking)
  - dev-rust-testing-write-tests (the project split in its original language form)
  - dev-python-tiger-style-apply-tiger-style (the suite carries the same code bar)
  - dev-python-fullstack-build-apps (day-one layer tests in built apps)
external_services:
  - none (free/open toolchain only: pytest, Hypothesis, pytest-asyncio/anyio, ruff)

provenance:
  generated_from: bundle text (author-written at authoring time)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported at authoring; central spot-verification pending

dynamic_loading:
  default_surface: uv, pytest, ruff
  conditional:
    - hypothesis: loads when a contract is a rule over an input space (property tests)
    - pytest-asyncio / anyio: loads when the code under test is async
    - coverage tooling: loads only for a stated coverage-floor audit

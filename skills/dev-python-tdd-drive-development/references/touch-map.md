# Touch map — dev-python-tdd-drive-development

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
  - $PROJECT/pyproject.toml (pytest configuration)
paths_written:
  - $PROJECT/tests/ (the test written first, per cycle)
  - $PROJECT/src/<pkg>/ (the minimum production change, after RED)
processes_services:
  - none (pytest runs are local, bounded, and hermetic by default)
sibling_skills:
  - dev-tdd-run (the agnostic parent loop — adapted here, not rprojectd)
  - dev-python-testing-write-tests (suite shape, fixture discipline, coverage)
  - dev-python-tiger-style-apply-tiger-style (contracts the code must guarantee)
  - dev-rust-tdd-drive-development (the same language-TDD shape in Rust idiom)
  - dev-python-fullstack-build-apps (day-one tests in built apps follow this loop)
external_services:
  - none (free/open toolchain only: pytest, ruff)

provenance:
  generated_from: bundle text (author-written at authoring time)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported at authoring; central spot-verification pending

dynamic_loading:
  default_surface: uv, pytest, ruff
  conditional:
    - hypothesis: loads when a behaviour is a rule over an input space
    - pytest-asyncio / anyio: loads when the code under change is async

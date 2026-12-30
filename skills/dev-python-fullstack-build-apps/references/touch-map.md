# Touch map — dev-python-fullstack-build-apps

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
  - uvicorn (via uv run, project environment only)
paths_read:
  - $PROJECT/pyproject.toml
  - $PROJECT/uv.lock
paths_written:
  - $PROJECT/src/<pkg>/ (entry/API, domain, data layers)
  - $PROJECT/tests/
  - $PROJECT/migrations/ (Alembic) or per-app migrations/ (Django)
processes_services:
  - the app under development, run locally via uv run (uvicorn / Django dev server) for the boot smoke only
sibling_skills:
  - dev-python-tiger-style-apply-tiger-style (code standard composed)
  - dev-python-uv-release-package (packaging/release route composed)
  - dev-python-testing-write-tests (suite shape composed)
  - dev-python-tdd-drive-development (new behaviour driven test-first)
  - dev-tdd-run (agnostic TDD parent)
external_services:
  - none (free/open toolchain only: uv, FastAPI, Django, SQLAlchemy, Alembic, pytest, ruff)

provenance:
  generated_from: bundle text (author-written at authoring time)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported at authoring; central spot-verification pending

dynamic_loading:
  default_surface: uv, pytest, ruff
  conditional:
    - alembic: loads when the data layer is SQLAlchemy outside Django
    - hypothesis: loads when property tests are added, via dev-python-testing-write-tests
    - maturin: loads only when a hot path is measured to need a Rust extension

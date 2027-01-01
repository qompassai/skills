# Touch map — dev-python-maturin-build-rust-extensions

What this skill touches across the estate. Paths use $-variable form wherever a variable form exists and are machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - uv
  - cargo
  - python3
paths_read:
  - the project tree: pyproject.toml
  - the project tree: Cargo manifest
  - primo ~/.GH/Qompass/Qonfig/pyproject.toml (worked example, read-only)
  - primo ~/.GH/Qompass/Rust/Qxet/hf_xet/pyproject.toml (worked example, read-only)
paths_written:
  - the project tree: src/ (Rust crate)
  - the project tree: <python-source>/ (Python package, .pyi stubs, py.typed)
  - the project tree: tests/
processes_services:
  - none (build and test commands only)
sibling_skills:
  - dev-python-fullstack-build-apps (step 6 rule this skill expands)
  - dev-python-uv-release-package (clean-install check reused)
  - dev-rust-python-port-code (fenced out: porting, not binding)
  - dev-python-tiger-style-apply-tiger-style (code discipline)
external_services:
  - none (free/open toolchain only: uv, maturin, PyO3, cargo, pytest)

provenance:
  generated_from: bundle text (author-written at authoring time)
  sources: SKILL.md, skill.yaml
  date: 2026-12-31
  verification: artefacts named in references verified firsthand on primo 2026-12-31 via hatch the hatch primo-ssh wrapper

dynamic_loading:
  default_surface: uv, maturin (via uv run), cargo, pytest
  conditional:
    - stub checker: loads when .pyi stubs change
    - wheel-repair tooling: loads only on a named extra platform target

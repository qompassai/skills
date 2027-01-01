---
name: dev-python-maturin-build-rust-extensions
description: >-
  Build a Rust extension module for a Python project with maturin and PyO3, inside the existing uv project: maturin layout, Bound-API authoring, error mapping to Python exceptions, GIL discipline, abi3-first wheel targeting, .pyi stubs for the compiled surface, and a built-wheel clean-install test gate. Use when a measured Python hot path needs Rust, or when fixing a PyO3 module that fails at import. Trigger keywords: maturin, PyO3, abi3, Rust extension, pyfunction, pyclass, PyInit.
license: MIT
compatibility: >
  Requires a uv-managed Python project, a Rust toolchain (cargo), maturin pinned in [build-system], and PyO3. One uv project and one lockfile; no pip/venv route beside it.
metadata:
  origin_lane: skills-gap-audit-20261231
  content_label: sfw
---

# Maturin / PyO3 — build Rust extensions inside a uv Python project

One job: take a uv project with a *measured* Rust hot path and ship it as a tested extension module. This is the estate default for Rust↔Python (Matt, 2026-12-22: `uv` by default, `maturin` for Rust↔Python). It extends `dev-python-fullstack-build-apps` step 6 and reuses `dev-python-uv-release-package`'s clean-install check; it does not replace either.

## Procedure

1. **Prove the need first.** Name the hot path, the Python baseline timing, and the bound the extension must beat. No measurement, no extension — a compiled module is a permanent per-platform build cost.
2. **Lay out inside the existing uv project.** One project, one lockfile. Rust crate at the project root (or a `rust` subdirectory), Python package under the `[tool.maturin] python-source` directory, `module-name` set to the real import path. Estate shapes of record: primo `~/.GH/Qompass/Qonfig/pyproject.toml` (`python-source = "python"`, the pyo3 extension-module feature in its features list) and primo `~/.GH/Qompass/Rust/Qxet/hf_xet/pyproject.toml` (maturin build-backend, `requires = ["maturin>=1.7,<2.0"]`).
3. **Pin the build system.** `[build-system] requires` pins maturin with a floor and a ceiling; the backend is `maturin`. Install/build only through uv: `uv sync --locked`, `uv run maturin develop` for the edit loop.
4. **Author the binding surface in PyO3 Bound API.** `#[pymodule]` name must equal the compiled module name — a mismatch compiles clean and fails only at `import` (missing `PyInit_<name>`). Keep the surface small: `#[pyfunction]` for functions, `#[pyclass]` only where Python must hold Rust state. Map every Rust error to a named Python exception via `PyErr`; never panic across the boundary (a panic is an abort, not an exception). Detach the GIL (`allow_threads` / `detach`) only around calls that touch no Python objects and run long enough to earn it.
5. **Target abi3 first.** Enable `pyo3/abi3-py<floor>` (Qxet carries `abi3-py37` in its Cargo features) so one wheel serves every CPython at or above the floor. Drop to version-specific wheels only for a named reason recorded in the project. State `requires-python` to match the abi3 floor.
6. **Ship stubs for the compiled surface.** A `.pyi` beside the module plus `py.typed`, covering every exported name with real types. The stub is the type-checker contract; a compiled surface without stubs is untyped by construction.
7. **Test the built artefact, not the source tree.** Build the wheel (`uv run maturin build --release`), install it into a clean environment, and run the extension tests against that install. Source-tree tests pass against stale or wrongly-linked modules and prove nothing about the wheel.

## Idiom notes

- Extension-module feature: always `the pyo3 extension-module feature` in the maturin features, so the module does not link libpython on platforms where that is wrong.
- Errors are data at the boundary: return `PyResult<T>`, convert once, name the Python exception type in the docstring.
- Keep Rust crate craft (ownership, unsafe, performance) with the Rust skills; this skill owns only the binding surface.

## Dynamic tool loading

Minimal default: `uv`, `maturin` (via `uv run`), `cargo`, `pytest`. Loads on stated conditions only: `mypy`/`pyright` stub checking when stubs change; wheel-repair tooling only on a named platform target beyond the local build.

## Gate

- `uv sync --locked` — environment is exactly the lockfile.
- `uv run maturin build --release` — wheel builds with the expected platform/abi3 tag.
- Clean install: install the built wheel into a fresh venv and `python -c "import <module>"` succeeds (the uv-release clean-install check, applied to the compiled wheel).
- `uv run pytest -q` against the installed wheel — extension tests pass.
- Stub check: every name exported by the module appears in the `.pyi`.

## Pitfalls

- **Module-name mismatch** — compiles, fails at import. Catch: step 4's name equality, proven by the clean-install import.
- **Testing the source tree** — green tests, broken wheel. Catch: step 7.
- **Panic across the boundary** — process abort in the host interpreter. Catch: `PyResult` everywhere, no `unwrap` on boundary paths.
- **Holding the GIL through a long pure-Rust call** — every other Python thread stalls. Catch: detach only under step 4's conditions.
- **Second toolchain beside the app** — a separate venv/pip route drifts from the lockfile. Catch: one uv project (step 2).

## Guardrails

- Preconditions: a measured hot path with a named baseline, inside an existing (or newly scaffolded) uv project
- Forbidden: porting Python to Rust wholesale (that is `dev-rust-python-port-code`); pure-Python packaging work (that is `dev-python-uv-release-package`); a pip/venv route beside uv; publishing to PyPI (the uv-release owner-stop gate stands)
- Stop conditions: any gate step fails — the extension does not count until the built-wheel gate passes
- Owner-escalation acts: dropping abi3, or adding a platform target that needs new build infrastructure — named and escalated, never assumed

## Outputs

- Artefacts: the extension crate, the `[tool.maturin]` project config, stubs (`.pyi`/`py.typed`), and tests that run against the built wheel
- Homes: inside the existing uv project tree under work
- Formats: abi3 wheel by default; stub-typed compiled surface
- Verification: the full gate above, reported from real runs
- Failure output: the failing gate step and its output; an extension tested only from source is reported as unproven, not covered

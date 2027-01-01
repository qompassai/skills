# Estate artefacts — verified on primo 2026-12-31

- primo `~/.GH/Qompass/Qonfig/pyproject.toml` — `[tool.maturin] python-source = "python"`, `features = ["the pyo3 extension-module feature"]`, project `qonfig`, `dynamic = ["version"]`.
- primo `~/.GH/Qompass/Rust/Qxet/hf_xet/pyproject.toml` — `[build-system] requires = ["maturin>=1.7,<2.0"]`, `build-backend = "maturin"`, same `[tool.maturin]` shape; its `Cargo manifest` carries the `abi3-py37` PyO3 feature (the abi3 floor of record).
- Doctrine: hatch `the hatch long-term memory file` (Matt, 2026-12-22) — `uv` by default, `maturin` by default for Rust↔Python (PyO3).
- Partial coverage this skill closes: primo served `dev-python-fullstack-build-apps` step 6 (one rule) and `dev-python-uv-release-package` (pure-Python wheels only).

# Framework docs distilled — Textual

- Source: Textual documentation, textual.textualize.io (Textualize), including the testing and web guides
- docs_version: Textual documentation as consulted 2026-12-30 (docs site tracks the current Textual release line)
- Distilled: 2026-12-30. Project-authored condensation; work from this offline, consult the source for depth.

## Build system / project model

- An app is a subclass of `textual.app.App`, composed of screens and widgets, styled with TCSS (Textual's CSS subset) via `CSS`/`CSS_PATH`, state via reactives, concurrency via workers and messages. Bindings map keys to actions.
- Dev tooling ships as `textual-dev`: the `textual` CLI (`textual run --dev`, `textual console`) gives live reload and a debug console.
- No project generator is mandated; a console-script entry point in `pyproject.toml` is the normal runnable form.

## Platform model

- Runs in a terminal on Windows (modern console / Windows Terminal for full colour and Unicode), Linux and macOS. Pure Python on top of Rich; no native compilation.
- Browser serving: `textual serve` (textual-serve package) runs the app on a host and renders it in a browser over a websocket using an xterm.js front end; Textual Web is Textualize's hosted variant, self-described as beta. In both, the app executes on the host — the browser is a display, not a runtime. Terminal serving under Textual Web is documented for macOS/Linux hosts.
- No Android (or any mobile) packaging route exists in the framework.

## Packaging

- The framework ships no packager. Project route: PyInstaller (`--onefile`) per target platform, built on a host of that platform/architecture (PyInstaller does not cross-compile), or distribution as a locked Python project run via its console script.

## Signing

- No framework-level signing. Platform artefact signing (Windows code signing; Android not applicable) is a distribution step outside Textual.

## Traps

- Blocking calls in handlers/workers freeze the UI; all I/O belongs in workers.
- Snapshot tests (pytest-textual-snapshot) render SVG snapshots — blind regeneration destroys their regression value. A brand-new snapshot is generated once with `pytest --snapshot-update` (in this project: `uv run pytest --snapshot-update`); a first plain run on a new snapshot fails as a mismatch and writes nothing.
- Pilot tests are async: they need `pytest-asyncio` installed plus `asyncio_mode = "auto"` in the pytest config, or they fail with `async def functions are not natively supported`. A root-level `app.py` also needs `[tool.pytest.ini_options] pythonpath = ["."]` to be importable from tests in a `uv init` project.
- Layouts must be exercised at small terminal sizes; the dev terminal's size is not the user's.
- Serving a terminal over Textual Web exposes a shell — the docs warn to share such URLs only with people trusted with machine access.

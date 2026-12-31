---
name: dev-python-textual-build-tui-apps
description: >-
  Build a Textual terminal application in the estate shape: uv-managed project, an App with screens, widgets and TCSS styling, logic kept free of Textual imports, Pilot-driven tests and SVG snapshot tests wired from day one, and PyInstaller standalone packaging built per target host. Covers the dev console loop, worker discipline, the Windows and Linux terminal matrix, Linux aarch64 build-host requirements, the experimental textual serve browser route labelled as experimental, and why Android is not a Textual target. Use when scaffolding, extending, or packaging a Textual TUI. Trigger keywords: Textual, TUI, terminal app, Pilot, snapshot testing, textual serve, TCSS.
license: MIT
compatibility: >
  Requires Python managed by uv with textual, textual-dev, pytest, pytest-asyncio and pytest-textual-snapshot, and a Unicode-capable true-colour terminal. PyInstaller packaging is per target host and does not cross-compile: a Linux aarch64 artefact is built on a native or emulated aarch64 host. Android is not a target.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# Textual — build the terminal app, estate shape

One job: a Textual terminal user interface — an `App` with screens,
widgets, CSS-like styling (TCSS) and reactive state — that runs the
same in a local terminal on Windows and Linux, tested with
Textual's own Pilot harness and snapshot tests, and packaged as a
standalone executable where a release binary is wanted. This skill
composes `dev-python-fullstack-build-apps` and
`dev-python-tiger-style-apply-tiger-style`; it replaces neither.

Two honesty labels up front. First, a Textual app is a terminal
app: its Android story is a terminal emulator on the phone, which
is not a phone app form (see the platform table). Second, browser
serving exists — `textual serve` (via textual-serve) runs the app
on a host and renders it in a browser over a websocket, and
Textual Web is the project's hosted variant — and both are
**experimental** routes in which the app still executes on the
host, not in the browser. Teach them as such, never as a web
framework or a mobile route.

## Platform table

| Platform | Supported? | Artefact form | Honesty label |
|---|---|---|---|
| Windows | Yes | The app run under Windows Terminal / a modern console; standalone `.exe` via PyInstaller | Terminal app — needs a Unicode-capable terminal with true colour for the full UI |
| Linux x86_64 | Yes | The app in any modern terminal; standalone binary via PyInstaller | — |
| Linux aarch64 | Yes | Same app; PyInstaller build executed on a native aarch64 host (PyInstaller does not cross-compile) | Build-host bound, not cross-compiled |
| Android | **Not a target** | None | Textual has no Android packaging route. Running the app inside a phone terminal emulator (e.g. Termux) is a terminal session, not an Android app; browser serving renders a host-run app and is experimental. For a real phone app see `dev-python-mobile-build-apps`. |

## Scaffold

```bash
uv init mytui && cd mytui
uv add textual
uv add --dev textual-dev pytest pytest-asyncio pytest-textual-snapshot
```

Add the pytest configuration to `pyproject.toml` — the
taught test loop cannot run without both entries:

```toml
[tool.pytest.ini_options]
pythonpath = ["."]
asyncio_mode = "auto"
```

Why: Pilot tests are `async def`, and pytest does not run
async tests natively — without `pytest-asyncio` installed
and `asyncio_mode = "auto"` set, every Pilot test fails with
`Failed: async def functions are not natively supported`.
And `uv init` does not put the project root on pytest's
import path, so the root-level `app.py` is not importable
from tests (`ModuleNotFoundError`) until `pythonpath` is
set. `pytest-textual-snapshot` is a scaffold dependency,
not prose: the snapshot tests below need the plugin
installed.

Layout: a package with `app.py` (the `App` subclass), one module
per screen (`screens/`), widgets in `widgets/`, TCSS beside the
code it styles (`app.tcss` or per-app `CSS_PATH`). Keep non-UI
logic — data loading, parsing, domain rules — in modules with no
Textual imports, so they test as plain Python. Entry point: a
console script in `pyproject.toml` (`[project.scripts]`) so the
app runs as one command. A cold reader starts here: create the
tree from the framework-template spec, write the minimal `App`
with one screen, and run it with the dev loop below.

## Build/run/test loop

- Dev: `uv run textual run --dev app.py` (dev mode with the
  Textual console: `uv run textual console` in a second terminal)
  for live reload and widget inspection; plain
  `uv run python app.py` for the uninstrumented run.
- Tests from day one: Textual's Pilot (`async with app.run_test()
  as pilot:`) drives key presses and clicks against the real app
  headlessly, and `pytest-textual-snapshot` (the framework's
  snapshot-testing plugin) renders screens to SVG snapshots that
  fail on visual regression. One-time first step for snapshots:
  on a brand-new snapshot a plain `uv run pytest` fails with a
  snapshot mismatch and writes nothing — generate the snapshot
  once with `uv run pytest --snapshot-update`, review the SVG,
  and only then does the plain run verify against it. The estate split applies: half
  validation (screens compose, bindings fire, reactives update
  the right widgets), half adversarial (empty and oversized data
  sets, terminal sizes down to the smallest supported, keys the
  app did not bind, slow workers, exceptions inside workers
  surfaced not swallowed). See `dev-python-testing-write-tests`.
- Workers: long operations run as Textual workers, never blocking
  the event loop; a frozen UI during a load is a defect the Pilot
  tests should catch with a slow fixture.

## Cross-compilation per platform

Textual is pure Python (its dependency `rich` likewise); there is
no compilation of the app itself. The platform work is the
terminal matrix and the packaging build host.

- **Windows:** run under Windows Terminal (or another
  true-colour, Unicode-capable console); the legacy console host
  degrades the UI. Package: add PyInstaller as a dev dependency
  and run `uv run pyinstaller --onefile app.py` on a Windows host.
- **Linux x86_64:** any modern terminal; test at small sizes and
  over SSH, not only in the dev terminal. Package with
  PyInstaller on an x86_64 Linux host; build on the oldest glibc
  to be supported.
- **Linux aarch64:** the app runs unchanged; the PyInstaller
  artefact must be built on a native aarch64 host (or an emulated
  aarch64 environment) because PyInstaller packages for its host
  platform only. State that plainly in the release plan — an
  x86_64 binary is not an aarch64 build.
- **Android:** not applicable — see the platform table.

## Estate defaults

Tiger Style: named bounds on list/table sizes, worker counts and
message queues; errors surfaced as notifications or a dedicated
error screen, never a silent swallow or a raw traceback as the
user interface. Ponytail: Textual's built-in widgets, screens and
bindings before custom widgets; the smallest app that does the
job. uv everywhere; never pip. PyInstaller is the packaging route
of record for a standalone artefact; where no binary is needed,
the release is the locked project plus its console script
(`uv run` / `uvx` form). A Rust hot path, if one is ever proven,
enters as a maturin-built extension called from the logic layer.
Siblings composed: `dev-python-fullstack-build-apps`,
`dev-python-tiger-style-apply-tiger-style`,
`dev-python-testing-write-tests`, `dev-python-uv-release-package`.

## Gate

- `uv sync --frozen` succeeds from a clean checkout.
- `uv run pytest` green, including Pilot tests and snapshot tests
  (snapshots reviewed, not blindly regenerated, on failure).
- The app launches and exits cleanly at the smallest supported
  terminal size and at a large size, scripted via Pilot.
- Where a binary is claimed: the PyInstaller artefact, built on
  the target platform's host, launches and passes a smoke run
  (start, one interaction, quit) — reported from that run.
- Untested platforms are reported as untested, not passing.

## Pitfalls

- **Blocking the event loop** — a sync load inside a handler
  freezes every widget. Catch: workers for all I/O and heavy
  compute; slow-fixture tests.
- **Snapshot tests as rubber stamps** — regenerating snapshots on
  every failure deletes the regression signal. Catch: a snapshot
  change is reviewed like a diff.
- **Designing at one terminal size** — layouts break at 80x24 and
  overflow on huge data. Catch: Pilot runs at the size bounds
  with empty and oversized fixtures.
- **Selling browser serving as a web app** — `textual serve` /
  Textual Web execute the app on the host and stream it;
  experimental, and not an Android route. Catch: the honesty
  labels in this skill's opening and platform table.
- **PyInstaller cross-compile assumed** — it packages for its
  host only. Catch: one build host (or emulation) per target.

## Guardrails

- Preconditions: a terminal application to scaffold, extend or package, in the estate shape (uv-managed, logic free of Textual imports)
- Forbidden: presenting textual serve or Textual Web as a web framework, a mobile route or an Android app; relabelling an x86_64 PyInstaller artefact as an aarch64 build; testable logic inside widget code Pilot cannot reach; unbounded widget data where a named maximum belongs
- Stop conditions: a gate step fails (uv sync --frozen, pytest including snapshot tests, the packaged artefact's smoke run on its target host) — the artefact does not count until the full gate passes on that host
- Owner-escalation acts: a real phone app requirement — routed to dev-python-mobile-build-apps and named to the Owner, never answered with a terminal session or a served page

## Outputs

- Artefacts: the Textual application: App, screens and widgets over Textual-free logic modules, Pilot and snapshot tests, and the PyInstaller standalone artefact where a release binary is wanted
- Homes: the project tree under work (uv project, console-script entry point); packaging output beside the project it packages
- Formats: pytest configuration with asyncio_mode = "auto" and pythonpath set from day one; tables bounded by a named maximum; a reviewed SVG snapshot (a brand-new snapshot is generated once with --snapshot-update, then reviewed)
- Verification: uv sync --frozen and pytest green including snapshot tests, reported from real runs; the packaged artefact started, interacted with once, and quit cleanly on its target platform
- Failure output: the failing gate step on the named target; a platform not actually built on is reported as untested for that platform, never as supported

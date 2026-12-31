---
name: dev-python-fullstack-build-apps
description: >-
  Build a full-stack application in Python: a uv-managed project with a
  service/API layer, a frontend-serving layer, a data layer, and pytest
  tests wired from day one. Covers project shape (src layout,
  pyproject.toml, uv lock), framework choice in Python idiom (FastAPI or
  Django for the API, templates or a served frontend bundle), settings
  and secrets discipline, migrations, and the bounded gate commands that
  prove the app builds and its tests pass. Use when starting, extending,
  or restructuring a Python web service, API, or full-stack app.
  Trigger keywords: FastAPI, Django, Flask, uv, pyproject, full-stack
  Python, Python API, migrations, uvicorn.
license: MIT
compatibility: >
  Requires Python managed by uv (uv init --package, uv sync --locked as the only install route), one web framework (FastAPI or Django, chosen with a named reason), pytest, and ruff. Settings come from the environment through one validated settings object that fails fast at boot.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# Python full-stack — build apps in Python idiom

One job: a Python application that serves real users end to end —
HTTP entry, domain logic, stored data, a served frontend — shaped so
every layer is testable from the first commit, and managed with uv
from the first command. This skill composes the estate's Python
disciplines rather than replacing them: Tiger Style
(`dev-python-tiger-style-apply-tiger-style`) decides how the code is
written, `dev-python-uv-release-package` decides how a package ships,
and the testing and TDD skills decide how behaviour is proven.

## Procedure

1. **Scaffold with uv, src layout, lockfile from day one.**
   `uv init --package <name>` gives a `pyproject.toml` project; keep
   the package under `src/<name>/` so tests can never pass by
   importing the working directory by accident. State
   `requires-python` and an oldest version for every dependency, then
   `uv lock` and commit the lockfile. An application locks all of its
   dependencies (`uv sync --locked` is the only install route); a
   library leaves the newest open per
   `dev-python-uv-release-package`.
2. **Choose one framework, and name the reason.** FastAPI when the
   surface is API-first and typed request/response schemas earn their
   keep; Django when the app needs its batteries (auth, admin, ORM,
   migrations in one frame); Flask only for a small, single-purpose
   surface. One framework per app — a FastAPI router bolted onto a
   Django project is two settings systems, two test clients, and no
   owner for either.
3. **Lay out the layers, and keep them separate.**
   - *Entry/API:* routers or views only — parse and validate the
     request (pydantic models in FastAPI, forms/serializers in
     Django), call the domain, shape the response. No business rules
     here, no ORM queries here.
   - *Domain:* plain Python services and dataclasses that import
     neither the framework nor the ORM session. This is the layer
     unit tests hit hardest, because it needs no server and no
     database to run.
   - *Data:* SQLAlchemy 2.0 typed mappings (or the Django ORM),
     sessions scoped per request, Alembic migrations (or Django
     migrations) generated, reviewed, and never edited after they
     have been applied anywhere.
   - *Frontend serving:* server-rendered Jinja2 templates plus a
     static directory for a template-first app, or a built frontend
     bundle served as static files with the API mounted under `/api`
     for a SPA-first app. Either way the Python process serves the
     whole app in development; a reverse proxy in production is a
     deployment detail, not an app layer.
4. **Settings and secrets discipline.** Configuration comes from the
   environment through one settings object (`pydantic-settings` or
   Django settings reading env vars), validated at startup: a missing
   required value fails fast at boot, never mid-request. Secrets
   never appear in code, in settings defaults, or in the repo; a
   local `.env` is for development only and is git-ignored from the
   first commit.
5. **Tests wired from day one.** `tests/` exists in the scaffold
   commit, with one test per layer: a domain unit test, a data test
   against a throwaway database, and an entry test through the
   framework's test client (`fastapi.testclient.TestClient`, Django's
   test `Client`). New behaviour is then driven by
   `dev-python-tdd-drive-development` and the suite is kept to the
   estate split by `dev-python-testing-write-tests`.
6. **Rust extension only when measured.** If a hot path is proven to
   need Rust, it enters as a maturin-built extension module inside
   the same uv project (the estate rule: uv by default, maturin for
   Rust↔Python) — never as a second toolchain beside the app.

## Python idiom notes

- Async is a choice with a cost: in FastAPI, a blocking call inside an
  `async def` handler stalls the event loop for every request — use
  sync handlers for blocking work and let the framework thread them,
  or make the whole call chain genuinely async.
- Type the boundaries: request/response schemas, domain function
  signatures, and ORM models are typed; `Any` at a boundary is an
  unvalidated input wearing a costume.
- One application factory / settings entry point, so tests can build
  the app with test settings without importing side effects.

## Dynamic tool loading

Minimal default surface: `uv`, `pytest`, `ruff` (check + format).
Loads on stated conditions only: Alembic when the data layer uses
SQLAlchemy outside Django; Hypothesis when property tests are added
(via `dev-python-testing-write-tests`); maturin only under step 6's
measured-need condition.

## Gate

All bounded, all run from the project root:

- `uv sync --locked` — the environment is exactly the lockfile.
- `uv run pytest -q` — the whole suite passes, including the
  day-one layer tests.
- `uv run ruff check .` and `uv run ruff format --check .` — clean
  under Tiger Style review.
- Boot smoke: `uv run uvicorn <pkg>.main:app --port 8123` (or
  `uv run python -m django check --settings=<settings>` for Django)
  starts with only environment configuration present, and the test
  client's health route answers.
- Migrations current: `uv run alembic check` (or
  `makemigrations --check --dry-run`) reports no model drift.

## Pitfalls

- **Business logic in the view/router** — untestable without a
  server, duplicated at the next entry point. Catch: the domain
  layer imports no framework; if it does, the layers have merged.
- **Flat layout** — tests pass against the checkout and fail against
  the installed package. Catch: src layout from the scaffold.
- **Unpinned or unlocked dependencies** — tomorrow's build differs
  from today's. Catch: `uv sync --locked` in the gate.
- **Editing an applied migration** — databases that already ran it
  diverge silently. Catch: migrations are append-only once applied;
  write a new one.
- **Secrets as settings defaults** — the default ships in the repo
  and in every error report. Catch: required env values, fail fast
  at boot.
- **Tests added at the end** — the layers were never shaped for
  them, so the suite tests the server instead of the behaviour.
  Catch: the day-one layer tests in step 5.

## Guardrails

- Preconditions: an application to start, extend or restructure, with its framework choice and reason named or explicitly assumed on the record
- Forbidden: combining two frameworks in one app; secrets in code, settings defaults or the repo; business rules in the entry layer or ORM queries in routers; editing an already-applied migration
- Stop conditions: a gate step fails (uv sync --locked, pytest, ruff, boot smoke, migration-drift check) — the app does not count until the full gate passes
- Owner-escalation acts: a framework, database or credential the brief never gave — the missing facts are named and escalated, never fabricated

## Outputs

- Artefacts: the full-stack application: entry/API layer, framework-free domain layer, data layer with migrations, served frontend, and tests per layer from day one
- Homes: the project tree under work (src layout, pyproject.toml, committed uv.lock)
- Formats: typed request/response schemas at the entry layer; settings from the environment through one validated object that fails fast at boot
- Verification: uv sync --locked, uv run pytest -q, ruff check and format clean, a boot smoke, and the no-migration-drift check — all reported from real runs
- Failure output: the failing gate step and its output; a layer the change touched without tests is reported as untested, not as covered

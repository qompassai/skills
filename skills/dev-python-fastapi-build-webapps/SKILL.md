---
name: dev-python-fastapi-build-webapps
description: >-
  Build a FastAPI web application or API in the estate shape: uv-managed project, typed endpoints over a framework-free service layer, Pydantic request and response models at every boundary, generated OpenAPI checked by tests, and pytest with TestClient wired from day one. Covers the fastapi dev and uvicorn serving loop, dependency injection discipline, Linux aarch64 wheel auditing for the compiled pydantic-core dependency, and why Android is not a FastAPI target. Use when scaffolding, extending, or deploying a FastAPI API or templated webapp. Trigger keywords: FastAPI, API, ASGI, uvicorn, Pydantic, OpenAPI, endpoints.
license: MIT
compatibility: >
  Requires Python managed by uv, FastAPI with Pydantic (pydantic-core is a compiled Rust wheel — aarch64 hosts need a manylinux-aarch64 wheel at the pinned version or a native/QEMU resolve), and pytest with TestClient. Android is not a target: FastAPI has no Android runtime or packaging route.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# FastAPI — build the API/webapp, estate shape

One job: a FastAPI service — typed endpoints over a framework-free
service layer, Pydantic models at every boundary, OpenAPI generated
from the code, and pytest tests wired from day one — managed with
uv. Templated HTML (Jinja2) is in scope where the brief asks for
server-rendered pages; the primary form is the API. This skill
composes `dev-python-fullstack-build-apps` and
`dev-python-tiger-style-apply-tiger-style`; it replaces neither.
FastAPI is a server framework: the artefact is a deployed service,
and the platform table says exactly where that service runs.

## Platform table

| Platform | Supported? | Artefact form | Honesty label |
|---|---|---|---|
| Windows | Yes — dev host and server host | Deployed project served by uvicorn behind a reverse proxy | Server, not a desktop app |
| Linux x86_64 | Yes — primary server host | Deployed project; `uv sync --frozen` on the host, uvicorn workers behind a reverse proxy | — |
| Linux aarch64 | Yes — server host | Same deployed project; native aarch64 host, or a wheel-audited dependency set (pydantic-core is a compiled Rust wheel — see Cross-compilation) | — |
| Android | **Not a target** | None | FastAPI has no Android runtime or packaging route. A phone client is a separate app (see `dev-python-mobile-build-apps`); running the API server on the phone is not an app form. |

## Scaffold

```bash
uv init myapi && cd myapi
uv add "fastapi[standard]"
```

Add the import-path configuration to `pyproject.toml` —
without it the gate below cannot run:

```toml
[tool.pytest.ini_options]
pythonpath = ["."]
```

Why: `uv init` does not put this project's root on pytest's
import path, and the layout above keeps the package at the
project root, so `uv run pytest` dies at collection with
`ModuleNotFoundError: No module named 'app'`. The one-line
`pythonpath` entry is the fix; it is part of the scaffold,
not an optional tweak.

Layout: `app/main.py` builds the application and includes routers;
one router module per resource area (`app/routers/items.py`);
Pydantic request/response models in `app/schemas.py` (or per-area
`schemas` modules); business rules in `app/services/` with no
FastAPI imports; data access behind one module per store in
`app/db/`. Configuration via a Pydantic `Settings` object read from
the environment. The `fastapi` CLI (from `fastapi[standard]`) and
uvicorn are the only servers in the loop; pip is never invoked.

## Build/run/test loop

- Dev: `uv run fastapi dev app/main.py` (reload, dev docs at
  `/docs`); production form: `uv run fastapi run` or
  `uv run uvicorn app.main:app --workers N` behind the proxy.
- Tests from day one: `uv add --dev pytest httpx` and test through
  the real app with `TestClient` (httpx-based) or an ASGI transport
  — no live server needed for the gate. The estate split applies:
  half validation (status codes, response models, pagination
  bounds for well-formed requests), half adversarial (malformed
  payloads rejected by Pydantic with 422, auth dependency failures,
  oversized bodies, injection through query parameters, dependency
  overrides leaking between tests). See
  `dev-python-testing-write-tests`.
- Contract discipline: the response model is the contract.
  Endpoints declare `response_model`; internal ORM objects are
  never returned raw. OpenAPI is generated from the code — if the
  schema and the behaviour disagree, the code is wrong.

## Cross-compilation per platform

FastAPI is pure Python, but its core dependency is not:
`pydantic-core` is a Rust extension (built upstream with maturin)
and ships as a platform wheel. "Cross-compilation" here means a
dependency set that installs and starts on the target.

- **Windows:** develop and serve on Windows with uvicorn; the
  standard wheel set covers it. Trap: file-watching reload modes
  are dev-only; the production command is a plain uvicorn run.
- **Linux x86_64:** primary route — deploy the tree,
  `uv sync --frozen --no-dev`, uvicorn workers behind the proxy.
- **Linux aarch64:** pydantic-core and other compiled dependencies
  (cryptography, database drivers) publish manylinux aarch64
  wheels for mainstream versions — verify each pinned version has
  one before promising the deploy, or resolve on a native aarch64
  host / under QEMU. A version pinned for another reason may lack
  the aarch64 wheel; that is a pin change or a source build on the
  target, never a surprise at deploy time. If a dependency must be
  built from source on the estate, it is a maturin/PyO3 build for
  Rust extensions — that is the one place Rust interop enters this
  skill.
- **Android:** not applicable — see the platform table.

## Estate defaults

Tiger Style: named bounds on pagination, request sizes, retries
and worker counts; typed errors mapped to status codes in one
place; no unbounded dependency that opens a resource per request
without a close. Ponytail: FastAPI's own dependency injection,
Pydantic and the standard extras before any added framework; no
ORM mandated by this skill — the data module of record is the
project's choice, parameterised either way. uv everywhere
(`uv add`, `uv run`, `uv sync`); never pip. Nix pins the toolchain
on estate-managed hosts. Siblings composed:
`dev-python-fullstack-build-apps`,
`dev-python-tiger-style-apply-tiger-style`,
`dev-python-testing-write-tests`, `dev-python-uv-release-package`.

## Gate

- `uv sync --frozen` succeeds from a clean checkout.
- `uv run pytest` green, validation/adversarial split visible.
- `uv run python -c "from app.main import app"` imports clean, and
  a TestClient smoke call returns the declared response model.
- The OpenAPI schema generates without error (`/openapi.json`
  fetched in a test).
- Gate numbers are reported from the runs that produced them.

## Pitfalls

- **Returning ORM/internal objects** — leaks fields and couples
  the API to the store. Catch: `response_model` on every endpoint.
- **Blocking calls in async endpoints** — a sync database call or
  `time.sleep` stalls the event loop. Catch: async drivers, or
  plain `def` endpoints (which FastAPI runs in a threadpool) —
  never a blocking call inside `async def`.
- **Validation trusted past the boundary** — Pydantic validates
  the request; it does not make a downstream query safe. Catch:
  parameterised data access in the store module, always.
- **Dependency overrides leaking** — test overrides left in place
  change production wiring. Catch: overrides are test fixtures
  with teardown.
- **aarch64 promised off an x86_64 lockfile** — see
  Cross-compilation; resolve on the target first.
- **Docs as the contract** — `/docs` reflects the code, not the
  promise. Catch: TestClient tests assert the actual responses.

## Guardrails

- Preconditions: a service or API to scaffold, extend or deploy, in the estate shape (uv-managed, typed endpoints over a framework-free service layer)
- Forbidden: installing with pip; business rules inside routers; endpoints without Pydantic request/response models or response_model; unbounded pagination or request sizes; claiming Android as a FastAPI target
- Stop conditions: a gate step fails (uv sync --frozen, pytest, OpenAPI generation) — the change does not count until the full gate passes
- Owner-escalation acts: inventing an endpoint, tenant or credential the brief never gave — named and escalated, never fabricated

## Outputs

- Artefacts: the FastAPI service: typed endpoints, Pydantic models at every boundary, generated OpenAPI, and pytest/TestClient tests from day one
- Homes: the project tree under work; deployment artefacts on the named server host
- Formats: a router per resource over a framework-free service module; OpenAPI generated from the code, never hand-written
- Verification: uv sync --frozen, pytest green (validation plus adversarial TestClient cases), and the OpenAPI schema generating cleanly
- Failure output: the failing gate step and its output; a dependency without an aarch64 wheel is named as a pin change or source build, never silently skipped

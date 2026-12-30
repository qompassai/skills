# Framework docs distilled — FastAPI

- Source: FastAPI documentation, fastapi.tiangolo.com; uvicorn and Pydantic documentation
- docs_version: FastAPI documentation for the 0.1xx series (docs site, consulted 2026-12-30)
- Distilled: 2026-12-30. Project-authored condensation; work from this offline, consult the source for depth.

## Build system / project model

- No mandated project generator in the framework itself; the `fastapi[standard]` extra adds the `fastapi` CLI (built on uvicorn). An application is an ASGI callable: `app = FastAPI()` in a module, routers (`APIRouter`) included per resource area.
- Requests and responses are Pydantic models; type annotations drive validation, serialisation and the generated OpenAPI schema (`/openapi.json`, interactive docs at `/docs`).
- Dependency injection: `Depends(...)` callables for shared logic (settings, sessions, auth); tests override dependencies via `app.dependency_overrides`.

## Platform model

- ASGI server framework; runs on CPython anywhere uvicorn runs (Windows, Linux x86_64, Linux aarch64). No desktop or mobile form.
- FastAPI itself is pure Python; Pydantic v2's `pydantic-core` is a compiled Rust wheel (built upstream with maturin/PyO3) — the wheel, not the framework, decides compiled-platform feasibility.

## Packaging / deployment

- Deployment = project tree + locked environment (`uv sync --frozen`) + an ASGI server process: `fastapi run` or `uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers N`, behind a reverse proxy that terminates TLS.
- Workers multiply processes; per-process state (in-memory caches, globals) is not shared — design for statelessness or an external store.
- Container and platform guides exist in the docs; the project route is the direct process route above.

## Traps

- A root-level `app/` package is not importable by pytest in a
  `uv init` project until `pyproject.toml` carries
  `[tool.pytest.ini_options] pythonpath = ["."]` — without it,
  collection dies with `ModuleNotFoundError: No module named
  'app'`. The skill's scaffold sets it.

## Signing

- No artefact signing applies to the service. TLS at the proxy; auth via the framework's security dependencies (OAuth2/JWT utilities) — secrets from the environment.

## Traps

- Blocking I/O inside `async def` endpoints stalls the event loop; sync endpoints run in a threadpool by design.
- Returning non-model objects bypasses the declared contract and can leak fields.
- `TestClient` requires httpx installed; dependency overrides must be cleared after tests.
- A pinned version of a compiled dependency may lack a manylinux aarch64 wheel even when neighbours have one — check per version.

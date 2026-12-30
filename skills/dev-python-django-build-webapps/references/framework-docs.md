# Framework docs distilled — Django

- Source: Django documentation, docs.djangoproject.com (project docs and deployment checklist)
- docs_version: 5.2 (LTS series documentation, en/5.2)
- Distilled: 2026-12-30. Project-authored condensation; work from this offline, consult the source for depth.

## Build system / project model

- A *project* (`config/`) holds settings, root URLconf, `wsgi.py` and `asgi.py`. *Apps* are importable packages with `models.py`, `views.py`, `urls.py`, `forms.py`, `templates/`, `static/`, `migrations/`, `tests/`.
- Scaffold: `django-admin startproject config .`, then `manage.py startapp <name>`. Register apps in `INSTALLED_APPS`.
- Settings are a Python module; split per environment and read secrets (`SECRET_KEY`, DB credentials) from the environment. `DEBUG` off in production. The split, as a procedure: turn `config/settings.py` into a package `config/settings/` — `base.py` is the generated module, `__init__.py` re-exports it (`from .base import *`), and `prod.py` imports base and overrides `DEBUG = False`, the environment-read `SECRET_KEY`/`ALLOWED_HOSTS`, and the secure-cookie/HSTS/SSL-redirect flags — HSTS in full: `SECURE_HSTS_SECONDS`, `SECURE_HSTS_INCLUDE_SUBDOMAINS = True` and `SECURE_HSTS_PRELOAD = True` (without the last two, `check --deploy` still warns security.W005/W021 and the gate is not clean; preload is effectively one-way, so set it only when every subdomain is HTTPS-only for good). The release gate runs as `DJANGO_SETTINGS_MODULE=config.settings.prod manage.py check --deploy`.
- Pinning: the skill's scaffold installs `django~=5.2`, the LTS series this distillation teaches; an unpinned install takes the current series instead.

## Platform model

- Pure-Python server framework; runs wherever CPython and its dependencies run. Interface: WSGI (sync) or ASGI (async-capable).
- Serving: gunicorn (WSGI) / uvicorn or daphne (ASGI) on Unix; waitress on Windows (gunicorn does not run on Windows).
- Static files are not served by Django in production: `manage.py collectstatic` gathers them for the web server / CDN. Media files likewise served externally.

## Packaging / deployment

- There is no Django binary artefact. Deployment = project tree + locked environment (`uv sync --frozen`) + `migrate` + `collectstatic` + a process supervisor running the server behind a reverse proxy.
- Migrations are generated files (`makemigrations`), reviewed, committed, applied in order (`migrate`). `makemigrations --check --dry-run` detects model changes lacking migrations.
- `manage.py check --deploy` runs the deployment checklist (security middleware, cookies, HSTS, allowed hosts).

## Signing

- No artefact signing applies to the service itself. TLS terminates at the reverse proxy. Session/CSRF security rests on `SECRET_KEY` secrecy and the secure-cookie settings the deploy checklist enforces.

## Traps

- Compiled dependencies (psycopg binary wheel, Pillow, cryptography) decide aarch64 feasibility — each needs a wheel for the pinned version and target, or a source build on the target.
- N+1 queries: use `select_related`/`prefetch_related`; assert query counts in tests.
- Migrations generated on one branch and applied on another drift; never edit an applied migration.
- `runserver` is a dev server only — never the production server.

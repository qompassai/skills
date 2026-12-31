---
name: dev-python-django-build-webapps
description: >-
  Build a Django web application in the estate shape: uv-managed project, django-admin scaffold, one app package per domain area, environment-read settings, ORM-only parameterised data access, and pytest-django tests wired from day one. Covers the dev loop, migrations, the gunicorn/uvicorn and waitress serving routes, Linux aarch64 dependency-wheel auditing, and why Android is not a Django target. Use when scaffolding, extending, or deploying a Django webapp or server-rendered site. Trigger keywords: Django, webapp, django-admin, ORM, migrations, templates, gunicorn.
license: MIT
compatibility: >
  Requires Python managed by uv, Django on the current series the skill teaches, and pytest-django; serving hosts are Linux (x86_64 or aarch64 with wheels audited at the pinned versions) or Windows via waitress. Android is not a target: Django has no Android runtime or packaging route.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# Django — build the webapp, estate shape

One job: a server-rendered Django web application — models, views,
templates, forms, admin, and tests wired from day one — managed
with uv, written to the estate Python standard. This skill composes
`dev-python-fullstack-build-apps` for the general app shape and
`dev-python-tiger-style-apply-tiger-style` for the code standard;
it replaces neither. Django is a server framework: the artefact is
a deployed web service, not a desktop or phone binary, and the
platform table below says exactly where that service runs.

## Platform table

| Platform | Supported? | Artefact form | Honesty label |
|---|---|---|---|
| Windows | Yes — dev host and server host | Deployed project served by waitress or an ASGI/WSGI server behind a reverse proxy | Server, not a desktop app |
| Linux x86_64 | Yes — primary server host | Deployed project served by gunicorn/uvicorn behind a reverse proxy; `uv sync --frozen` on the host | — |
| Linux aarch64 | Yes — server host | Same deployed project; native aarch64 host or a manylinux-aarch64-clean dependency set (see Cross-compilation) | — |
| Android | **Not a target** | None | Django has no Android runtime or packaging route. A phone client for a Django backend is a separate app: see `dev-python-mobile-build-apps` for a Python client, or the TypeScript/Capacitor and Rust/Tauri skills. Serving Django inside a terminal app on a phone is a demo, not an app form. |

## Scaffold

```bash
uv init myapp && cd myapp
uv add "django~=6.1"
uv run django-admin startproject config .
uv run python manage.py startapp core
```

The scaffold pins the 6.1 series (`django~=6.1`, 6.1.4 at re-distill) — the
series this skill's distilled docs teach (see
`references/framework-docs.md`, docs_version 6.1). An
unpinned `uv add django` installs whatever the current
series is, which is not the series the docs describe.

Then register the app — a started app serves nothing until
both wirings exist:

1. Add `'core.apps.CoreConfig'` to `INSTALLED_APPS` in the
   settings module.
2. Include the app's URLs: add
   `path('', include('core.urls'))` (or a prefix of your
   choosing) to `config/urls.py`, with `core/urls.py`
   defining the app's routes.

Layout: `config/` holds settings, urls, `wsgi.py` and `asgi.py`;
one app package per bounded domain area (`core/`, `billing/`, …),
each with its own `models.py`, `views.py`, `urls.py`, `forms.py`
and `tests/`. Settings split by environment — the procedure:
replace the generated `config/settings.py` with a package
`config/settings/` holding `__init__.py` (containing
`from .base import *`), `base.py` (the generated settings,
unchanged) and `prod.py` (below); point
`DJANGO_SETTINGS_MODULE` at `config.settings` for dev and
`config.settings.prod` for the release gate. Every secret
is read from the environment — never a literal in the repo.

```python
# config/settings/prod.py
import os

from .base import *  # noqa: F403

DEBUG = False
SECRET_KEY = os.environ["SECRET_KEY"]
ALLOWED_HOSTS = os.environ["ALLOWED_HOSTS"].split(",")
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = 31536000
# The deploy check also requires both flags below (without them
# `check --deploy` still warns security.W005 and W021, so the
# gate is not clean). Trap: include-subdomains forces HTTPS on
# EVERY subdomain, and preload is effectively one-way — once a
# domain is on the browser preload list, removal is slow. Set
# them only when all subdomains are HTTPS-only for good.
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
```

Pin Python in `pyproject.toml`
(`requires-python`) and let uv own the environment; pip is never
invoked directly anywhere in the estate Python workflow.

## Build/run/test loop

- Dev: `uv run python manage.py runserver` for the local loop;
  `uv run python manage.py migrate` applies migrations, which are
  files in the repo, generated and reviewed, never hand-waved.
- Static files: `collectstatic` at deploy time into the served
  directory; templates and static assets live inside their app.
- Tests from day one: `uv add --dev pytest pytest-django httpx`,
  `DJANGO_SETTINGS_MODULE` set in `pytest.ini`/`pyproject.toml`,
  and `uv run pytest` as the loop gate. Django's own test runner
  (`manage.py test`) is the fallback where pytest-django does not
  fit. The estate split applies — half validation (views return
  the right status, template and body for good input; forms accept
  valid data; queries are bounded), half adversarial (permission
  and auth boundaries, CSRF on every mutating view, injection via
  form and query parameters, unbounded querysets, N+1 blowups
  caught with `assertNumQueries`-style checks). See
  `dev-python-testing-write-tests`.

## Cross-compilation per platform

Django itself is pure Python; "cross-compilation" here means
producing a dependency set and a host the service actually starts
on.

- **Windows:** develop and, where required, serve on Windows with
  waitress (`uv add waitress`) — gunicorn is Unix-only. The trap
  is assuming the Linux serving stack ports unchanged.
- **Linux x86_64:** the primary route. Deploy the project tree,
  `uv sync --frozen --no-dev`, run migrations, serve with gunicorn
  (WSGI) or uvicorn (ASGI) behind the host reverse proxy.
- **Linux aarch64:** run on a native aarch64 host wherever one is
  available — that is the reliable route. Where the build host is
  x86_64, audit every dependency for a manylinux aarch64 wheel
  before promising the deploy: pure-Python wheels are free, but
  compiled dependencies (database drivers such as psycopg's binary
  wheel, Pillow, cryptography) must each have an aarch64 wheel for
  the pinned version, or build from source on the target host or
  under QEMU emulation. Never promise an aarch64 deploy off an
  x86_64 lockfile that was never resolved on aarch64.
- **Android:** not applicable — see the platform table. Do not
  embed Django in a phone package.

## Estate defaults

Tiger Style applies to every module: explicit bounds on querysets,
pagination and retries; typed, named errors at service boundaries;
no hidden behaviour. Ponytail: use Django's built-ins (auth, admin,
forms, ORM) before reaching for a package; the smallest app that
serves the brief. uv everywhere — `uv add`, `uv run`, `uv sync`;
never pip, never a hand-made virtualenv. Where a hot path genuinely
needs Rust, expose it as a Python extension built with maturin and
call it from a service module, keeping Django itself framework-
pure. Nix pins the toolchain where the host is estate-managed.
Sibling skills composed: `dev-python-fullstack-build-apps`,
`dev-python-tiger-style-apply-tiger-style`,
`dev-python-testing-write-tests`, `dev-python-uv-release-package`.

## Gate

- `uv sync --frozen` succeeds from a clean checkout.
- `DJANGO_SETTINGS_MODULE=config.settings.prod uv run python
  manage.py check --deploy` clean for a release gate (the
  prod settings module built by the Scaffold procedure;
  plain `manage.py check --deploy` against dev settings is
  the dev-loop form only).
- `uv run python manage.py makemigrations --check --dry-run`
  reports no missing migrations.
- `uv run pytest` green, with the validation/adversarial split
  visible in the suite.
- A gate number is reported from the run that produced it; an
  untested app is reported as untested, not passing.

## Pitfalls

- **Secrets and DEBUG in prod settings** — `DEBUG = True` and a
  committed `SECRET_KEY` are the classic Django breach. Catch:
  environment-read settings, `check --deploy` in the gate.
- **Unbounded querysets** — `.all()` into a template. Catch:
  paginate and bound every list; assert query counts in tests.
- **Fat views** — business rules in the view until nothing is
  testable without a request. Catch: views validate and delegate;
  rules live in service functions the tests call directly.
- **Raw SQL string building** — injection. Catch: ORM or
  parameterised queries only.
- **Assuming gunicorn on Windows** — it does not run there. Catch:
  waitress on Windows hosts.
- **aarch64 promised from an x86_64 lockfile** — a compiled
  dependency without an aarch64 wheel fails at deploy time. Catch:
  resolve and install on aarch64 (native or QEMU) before claiming
  the platform.

## Guardrails

- Preconditions: a webapp to scaffold, extend or deploy, in the estate shape (uv-managed, one app package per domain area)
- Forbidden: installing with pip; secrets as literals in settings; raw SQL or string-built queries where the ORM expresses the access; claiming Android as a Django target
- Stop conditions: a gate step fails (uv sync --frozen, manage.py check, makemigrations --check --dry-run, pytest) — the change does not count until the full gate passes
- Owner-escalation acts: choosing a serving route or a database the brief never named — surfaced to the Owner, never invented

## Outputs

- Artefacts: the Django project: models with reviewed migrations, views/templates/forms, admin wiring, and pytest-django tests from day one
- Homes: the project tree under work; deployment artefacts on the named server host
- Formats: environment-read settings, ORM-only parameterised data access, bounded paginated list views
- Verification: uv sync --frozen, manage.py check, makemigrations --check --dry-run clean, pytest green — and check --deploy with production settings for a release
- Failure output: the failing gate step and its output; a platform not actually resolved on (aarch64) is reported as untested for that platform

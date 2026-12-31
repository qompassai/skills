---
name: dev-lua-lapis-build-webapps
description: >-
  Build a Lapis Lua web application on OpenResty: lapis new scaffold, LuaRocks install for Lua 5.1 and LuaJIT, routing, etlua templates, sessions and CSRF, database models and migrations, busted specs, and deployment bundles for Windows and Linux x86_64 and aarch64 OpenResty hosts. States plainly that Android is not a Lapis target and names the alternative. Use when scaffolding, extending or deploying a Lapis webapp. Trigger keywords: Lapis, OpenResty, Lua web framework, lapis new, lapis server, LuaJIT, luarocks lapis.
license: MIT
compatibility: >
  Requires OpenResty (Nginx + LuaJIT — plain Nginx binaries do not run Lapis) on a Windows or Linux x86_64/aarch64 host, LuaRocks targeting Lua 5.1 (--lua-version=5.1, matching OpenResty's LuaJIT), Lapis 1.20.0, and busted for the spec suite. Android is not a Lapis target: a server stack has no Android app form; phone users reach the webapp in a browser.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---


# Lapis — build Lua webapps on OpenResty

One job: a server-side web application written in Lua with
Lapis, running inside OpenResty (Nginx + LuaJIT), with routing,
templates, sessions, CSRF protection and database models from
the framework, and tests wired from day one. This skill
composes `dev-lua-fullstack-build-apps` for general Lua shape
and `dev-lua-tiger-style-apply-tiger-style` for the code
standard. The scaffold source of truth is the programme
framework spec for this skill.

## Platform table

A Lapis app is a server program. "Release" means a deployable
server bundle for the host OS and architecture — the artefact
that runs under OpenResty on that host — not a phone or desktop
binary.

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes, as a deployment host | Project tree + pinned rockspec deps, run under a Windows OpenResty build | Server host, not a desktop app; most estate work deploys on Linux instead |
| Linux x86_64 | Yes | Project tree + rockspec, run under OpenResty; optionally a Nix-packaged bundle (see `dev-nix-cross-packaging`) | Primary deployment target |
| Linux aarch64 | Yes | Same tree, run under an aarch64 OpenResty build | OpenResty and any C rocks must be built/available for aarch64 — verify, do not assume |
| Android | No — not a target | — | Lapis/OpenResty has no Android app form. Android clients use the webapp in a browser. For a native phone app use a phone skill (for Lua, `dev-lua-love-build-apps`); do not wrap the server in a shell and call it an app |

## Scaffold

Install and generate (LuaRocks is the package manager of
record; OpenResty uses LuaJIT, which is Lua 5.1-compatible, so
install for 5.1):

```sh
luarocks --lua-version=5.1 install lapis 1.20.0
mkdir myapp && cd myapp
lapis new --lua            # OpenResty project (default)
# lapis new --cqueues      # alternative: lua-http/cqueues server, no OpenResty
```

Generated layout (OpenResty form):

```text
myapp/
  app.lua         -- lapis.Application(), routes
  config.lua      -- lapis.config environments (development, production)
  models.lua      -- model autoload module
  nginx.conf      -- generated Nginx config, templated from config.lua
  mime.types
  spec/           -- busted specs
```

Secrets (session secret, database credentials) come from
environment or the estate secret store, never from a committed
`config.lua`. `config.lua` names per-environment values; the
production environment sets the real session secret and turns
off development error pages.

## Build, run, test loop

- Run: `lapis server` (starts OpenResty with the generated
  `nginx.conf`; `lapis term` stops a backgrounded server).
- Migrations: `lapis migrate`; generators: `lapis generate
  model <name>`, `lapis generate rockspec` for dependency
  pinning.
- Tests: `busted spec/` — plain-Lua specs for actions, models
  and helpers, with the database specs run against a throwaway
  test database, never the development one. Tests are wired
  from day one, half validation (routing, rendering, model
  round-trips, auth flows) and half adversarial (CSRF token
  missing or forged, session fixation, SQL injection attempts
  through parameters, oversized bodies, unauthenticated access
  to every protected route). Every list endpoint is bounded and
  paginated; every bound is a named constant.

## Cross-compilation per platform

There is no cross-compilation of Lua source: the same tree runs
anywhere OpenResty runs. The per-platform work is the runtime
and its C dependencies.

**Windows.** Install a Windows OpenResty build, install Lapis
with LuaRocks targeting 5.1, run `lapis server`. C-based rocks
need a Windows C toolchain; prefer pure-Lua rocks on this host.

**Linux x86_64.** Install OpenResty from its official package
route for the distro, `luarocks --lua-version=5.1 install
--only-deps` from the app's rockspec, deploy the tree, run
under a service manager with the production environment
(`lapis server production`).

**Linux aarch64.** Same steps with an aarch64 OpenResty build.
The trap is binary rocks: a rock with C code must be compiled
for aarch64 on or for that host — an x86_64 `.so` in the tree
fails at load with an architecture error, not a Lua error.
Verify by actually starting the server on aarch64.

**Android.** Not applicable, per the platform table. A request
to "ship the Lapis app on Android" is answered with the
browser route or a real phone-app skill, never a wrapper.

## Estate defaults

Tiger Style through `dev-lua-tiger-style-apply-tiger-style`:
explicit contracts, bounded work, no hidden behaviour — in
practice here: parameterised queries only through the model
layer or explicit placeholders, no string-built SQL, request
bodies size-bounded in `nginx.conf`, sessions server-checked.
Ponytail: use Lapis's built-in routing, templates, sessions and
models before adding any library. Where the estate pins
toolchains, package OpenResty + the tree with Nix via
`dev-nix-cross-packaging`. Free/open tooling only.

## Gate

Bounded, on the host:

```sh
luarocks --lua-version=5.1 install lapis 1.20.0
busted spec/
timeout 20 lapis server & sleep 3; curl -sf http://127.0.0.1:8080/ >/dev/null; lapis term
```

Report each result from the run. A deployment platform whose
OpenResty was never started is reported unverified, not passing.

## Pitfalls

- **Wrong Lua version for LuaRocks** — installing Lapis for
  Lua 5.4 makes it invisible to OpenResty's LuaJIT (5.1). Catch:
  always `--lua-version=5.1` for OpenResty projects.
- **Plain Nginx instead of OpenResty** — Lapis ignores regular
  Nginx binaries; `lapis server` needs the OpenResty `nginx`.
  Catch: `LAPIS_OPENRESTY` points at the OpenResty binary when
  it is not found automatically.
- **Committed secrets** — the generated config invites a literal
  session secret. Catch: environment-sourced secrets from the
  first production config.
- **String-built SQL** — the model layer parameterises; raw
  `db.query` with concatenation does not. Catch: placeholders
  only, adversarial specs prove it.
- **Large request bodies** — bodies over Nginx's
  `client_body_buffer_size` spill to a temp file and string-body
  reads return nil. Catch: bound body size in config and handle
  the nil case explicitly.

## Guardrails

- Preconditions: the platform cell is settled first from the Platform table (Android marked not-a-target with its reason), Lapis is installed for Lua 5.1, and secrets are environment-sourced from the first production config — never a committed literal in config.lua.
- Forbidden: installing Lapis for Lua 5.4 (invisible to OpenResty's LuaJIT); pointing lapis server at a plain Nginx binary; string-built SQL with concatenation instead of the model layer's parameterised placeholders; listing Android as a supported platform or wrapping the server and calling it a native app; reporting a platform whose OpenResty was never started as verified.
- Stop conditions: busted spec/ fails, or the bounded gate run (lapis server up, curl -sf against 127.0.0.1:8080, lapis term) does not answer — the deployment stops at that line; a C rock cannot be rebuilt for the target architecture — that platform is reported unverified, not passing.
- Owner-escalation acts: choosing the shipped platform set, accepting a deployment on a host whose OpenResty could not be started, and any production cutover are the Owner's acts; this skill builds and deploys inside the gates and names failures.

## Outputs

- Artefacts: the Lapis web application — app.lua routes thin over models, etlua templates, sessions and CSRF from the framework, database models and migrations, environment-sourced secrets — plus the busted spec suite (half validation, half adversarial) and the per-platform deployment record.
- Homes: the project tree; deployment bundles per the Platform table in the project's release home; gate evidence in the calling lane's record.
- Formats: the bounded gate of record per platform: luarocks --lua-version=5.1 install lapis 1.20.0, busted spec/, timeout-bounded lapis server start with a curl -sf check on 127.0.0.1:8080 and lapis term, each result reported from the run.
- Verification: the Gate: specs pass, the server starts on the target architecture and answers a request, C rocks are rebuilt for the target (never copied .so files), and the production environment runs with environment-sourced secrets.
- Failure output: the failing gate line or the unstarted platform named as unverified — never a deployment described as passing on an unstarted OpenResty.

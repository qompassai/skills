# Framework docs distilled — Lapis

Source: Lapis Reference Manual (leafo.net/lapis) — Getting
Started, Command Line Interface, Quick Reference — and the
leafo/lapis repository.
Version distilled: Lapis 1.19.0 (the version the reference CLI
reports).
Distilled: 2026-12-30. Work from this file with the network down.

## Build system

- Install: `luarocks install lapis`. For OpenResty, install for
  Lua 5.1 (`luarocks --lua-version=5.1 install lapis`) because
  OpenResty runs LuaJIT, a Lua 5.1-compatible runtime.
- Scaffold: `lapis new` writes `config.lua`, `nginx.conf`,
  `mime.types`, `app.lua`, `models.lua`. Flags: `--cqueues`
  (lua-http/cqueues server instead of OpenResty), `--lua` /
  `--moonscript`, `--rockspec`.
- Dependencies are pinned with a LuaRocks rockspec
  (`lapis generate rockspec`).

## Platform model

- Server-side only: the app runs inside the OpenResty Nginx
  worker, Lua code executing in-process via LuaJIT. There is no
  client, desktop or mobile form; the "platform" is the server
  host's OS and architecture.
- Environments (`development`, `production`, custom) are defined
  in `config.lua` via `lapis.config`; `lapis server <env>` and
  other commands take the environment as an argument.
- Features in the box: URL routing, HTML templating (etlua /
  widgets), CSRF protection, sessions, and models over
  PostgreSQL / MySQL / SQLite with schema generation and
  migrations (`lapis migrate`, `lapis generate model`).

## Packaging

- The deployable unit is the project tree plus its rockspec
  dependencies installed for the host, run by that host's
  OpenResty build. `lapis server` templates `nginx.conf` from
  the environment config and starts the OpenResty binary;
  `LAPIS_OPENRESTY` overrides binary discovery; plain Nginx
  binaries are ignored by design.
- `lapis term` stops a backgrounded server.

## Signing

- No artefact signing applies to a server tree. Transport
  security is the host's TLS termination (Nginx config);
  session secrets and database credentials are configuration,
  sourced from the environment, never committed.

## Traps

- Lua version mismatch (5.4 install vs 5.1 runtime) — the
  framework is installed but invisible to OpenResty.
- Request bodies larger than `client_body_buffer_size` are
  written to a temp file; reading the body as a string can
  return nil.
- Lapis is tested against Lua 5.1–5.4 and LuaJIT, but the
  OpenResty route is the LuaJIT/5.1 one — test on the runtime
  you deploy.

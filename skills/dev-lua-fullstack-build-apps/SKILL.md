---
name: dev-lua-fullstack-build-apps
description: >-
  Build full-stack Lua applications beyond games: host applications
  with an embedded or standalone Lua layer, Neovim plugin and config
  architecture, CLI and service programs, and the scripting layer
  inside a larger system. Covers project shape (entry point, domain
  modules, data and IO boundaries, tests wired from day one), the
  runtime decision (Lua 5.1/LuaJIT, 5.4, or Neovim's runtime), and
  the LuaRocks lifecycle that ships the result. Use when starting,
  structuring, or extending a non-game Lua application. Trigger
  keywords: Lua application, host app, embedded Lua, scripting
  layer, Neovim plugin architecture, Lua project layout, luarocks
  app.
compatibility: >
  Requires a declared Lua runtime — Lua 5.4 standalone, or Lua 5.1/LuaJIT-compatible where that is the target (Neovim-hosted work is LuaJIT/5.1) — with LuaRocks for the lifecycle, busted for the spec suite, stylua for formatting, and LuaLS for diagnostics. Neovim-hosted work additionally needs the Neovim binary for its headless spec route. The suite runs under the declared runtime's interpreter, named in the gate.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# Full-stack Lua — applications beyond games

One job: a Lua application that is a real program, not a game loop
and not a loose pile of scripts — an entry point, domain logic that
does not know its host, explicit IO boundaries, and tests wired in
from the first module. Games are `dev-lua-love2d-build-games`'s
territory; this skill covers everything else Lua runs: host
applications, editor tooling, embedded scripting layers, CLIs, and
services. All code follows Tiger Style Lua
(`dev-lua-tiger-style-apply-tiger-style`): explicit contracts,
bounded work, `return nil, err` at boundaries, no silent globals.

## Decide the runtime first

The runtime is a contract, stated in the rockspec or the plugin
readme before code lands:

- **Lua 5.1 / LuaJIT** — the Neovim runtime and most embedded
  hosts. Write 5.1-compatible code: no integer division, no
  native bitwise operators (LuaJIT `bit` behind a boundary module
  where needed), no `goto`.
- **Lua 5.4** — standalone interpreters and newer hosts: integer
  division and bitwise operators exist, `<close>` and generational
  GC are available. Do not let 5.4-only syntax leak into a tree
  that must also run under LuaJIT.
- **Neovim** — LuaJIT plus the `vim.*` surface; architecture comes
  from `dev-lua-neovim-write-config` (config and plugins) and
  `dev-lua-rose-nvim-develop` (the rose.nvim pattern for a plugin
  with real workflows inside the editor).

One runtime per deliverable. Code that must run on two runtimes
puts every version difference behind one small boundary module
and names both runtimes in its tests.

## Project shape

```
<app>/
  <app>-<version>.rockspec     -- the deliverable's contract
  bin/<app>                    -- thin entry point (or the host loads it)
  lua/<app>/
    init.lua                   -- public surface: setup() / run()
    config.lua                 -- defaults, validation, no IO
    <domain>.lua               -- pure logic, host-agnostic
    host.lua                   -- the one module that touches the host API
    store.lua                  -- persistence boundary (files, sqlite, host store)
  spec/                        -- busted specs, mirroring lua/<app>/
  .busted                      -- runner config (estate shape, see testing skill)
```

- **Entry point is thin.** It parses arguments or receives the
  host's call, builds config, calls `init`, and maps the result to
  an exit path. No domain logic in the entry point.
- **Domain modules are host-agnostic.** They take plain tables and
  return values or `nil, err`. They never call `vim.*`, `io.*`,
  sockets, or the host's API directly — that is what `host.lua`
  and `store.lua` exist for, and it is what makes the domain
  testable under plain `lua5.1` with busted.
- **State is explicit.** A module returns a table `M`; long-lived
  state lives in a named state table created by `setup()` or the
  constructor, never in scattered globals or upvalue soup that no
  test can reset.
- **Errors are values.** Public functions return `nil, err` (a
  string or a typed error table) on expected failure and assert
  only on programmer error — a violated internal contract, never
  on user input.

## The layers

1. **Entry / API layer** — CLI argument parsing, a Neovim
   plugin's commands and keymaps (scoped per
   `dev-lua-neovim-write-config`: global vs buffer-local vs
   command-only, each with `desc`), or the host's embedding API
   (`luaL_newstate`, a sandboxed environment table — see the
   red-team skill for why the sandbox is a security boundary, not
   a convenience).
2. **Domain layer** — the application's actual rules, pure and
   bounded: named constants for every capacity, loops with stated
   bounds, no unbounded string or table growth from external
   input.
3. **Data layer** — one module per store. File access goes
   through it (paths validated, sizes bounded before read),
   as do `luasql`/sqlite or host-provided persistence. Nothing
   else in the tree opens a file.
4. **Tests from day one** — every module lands with its spec
   under `spec/`; the shape is `dev-lua-testing-write-tests`'s,
   and test-first work follows `dev-lua-tdd-drive-development`.

## Shipping: the LuaRocks lifecycle

Distribution and dependency discipline are
`dev-lua-luarocks-manage-lifecycle`'s job — compose it, do not
restate it: the rockspec is authored in the estate layout,
dependencies are pinned there (never installed ad hoc), the
`luarocks make` loop is the inner build, and `luarocks test`
routes the busted suite. This skill's responsibility ends at a
tree that passes that lifecycle's gates; publishing is that
skill's handover, not this one's.

For a Neovim plugin the "ship" shape is the repo itself:
`plugin/` or lazy-load entry per the host's convention, a
`doc/` help file when the plugin exposes commands, and the same
spec suite runnable headlessly (`nvim -l` / `--headless` per
`dev-lua-neovim-write-config`).

## Dynamic tool loading

Default surface: the Lua interpreter of record (`lua5.1` for
LuaJIT-class work, `lua` for 5.4), `luarocks`, `busted`,
`stylua`, and LuaLS. Load `luacheck` when lint gates are in
scope; load the Neovim binary only for Neovim-hosted work; load
host SDKs only inside `host.lua`'s boundary. Nothing else loads
by default.

## Gate

- `luarocks make` in a clean tree installs the rock with no
  missing-module errors.
- The spec suite passes: `busted` via the estate runner shape
  (see `dev-lua-testing-write-tests`) — exit 0, counts reported.
- `stylua --check .` clean; LuaLS diagnostics zero on the tree.
- Smoke: the entry point runs its `--help` / no-op path under
  the declared runtime and exits 0.

## Pitfalls

- **Domain code calling the host directly** — `vim.api` or
  `io.open` inside a domain module makes it untestable outside
  the host and invisible to the plain-interpreter suite. Catch:
  host calls live in `host.lua` / `store.lua` only; grep proves
  it.
- **Globals as architecture** — a `_G` flag set in one module
  and read in another is state no test can reset and no reader
  can trace. Catch: state in the named state table, passed or
  required explicitly.
- **Runtime drift** — 5.4 syntax landing in a LuaJIT tree fails
  only at the user's machine. Catch: the suite runs under the
  declared runtime's interpreter, named in the gate.
- **Scripts that grew into an app** — no rockspec, no spec dir,
  entry point doing domain work. Catch: restructure to the
  project shape above before adding features; the shape is the
  cheapest point to impose it.

## Guardrails

- Preconditions: the runtime is decided and stated first (interpreter and version class, host if any), the project shape is laid out before features are added (rockspec, thin entry point, domain modules, store/host boundaries), and the sibling skills this one composes are read where the work touches them.
- Forbidden: domain logic calling the host directly (vim.* or io.open inside a domain module); state in globals instead of the named state table; dependencies installed ad hoc instead of pinned in the rockspec; restating the LuaRocks lifecycle instead of composing its skill; imposing this host-app shape on a game (games route to the games skill).
- Stop conditions: luarocks make fails in a clean tree, the busted suite is not exit 0, stylua --check is not clean, LuaLS reports diagnostics, or the entry-point smoke run fails — the work stops at that gate line instead of being described as shipped.
- Owner-escalation acts: publishing the rock (the LuaRocks lifecycle skill's handover), changing the runtime target after the shape is laid, and accepting a gate failure as a known limitation are the Owner's acts; this skill builds inside the gates and names failures.

## Outputs

- Artefacts: the Lua application — rockspec as the deliverable's contract, thin bin/ entry point, host-agnostic domain modules under lua/<app>/, file access confined to the store boundary module, state in the named state table — plus the busted spec suite under spec/ mirroring the modules and the gate report.
- Homes: the project tree; the gate report in the calling lane's record.
- Formats: luarocks make in a clean tree, the busted suite run under the declared runtime, stylua --check, LuaLS diagnostics, and an entry-point smoke run (--help / no-op path, exit 0), each reported from its real run.
- Verification: the Gate: clean-tree install with no missing-module errors, spec suite exit 0 with counts reported, stylua clean, LuaLS zero, smoke exit 0 — all five from their own runs.
- Failure output: the failing gate line named with its output — never an application described as shipped on a partial gate.

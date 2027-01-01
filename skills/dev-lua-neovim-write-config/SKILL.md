---
name: dev-lua-neovim-write-config
description: >-
  Write Neovim Lua for the 0.14-dev line in diver idiom: init.lua plus
  lua/ modules, vim.opt/vim.o, vim.keymap.set with desc and scope
  discipline (global vs buffer-local vs project-gated vs
  command-only, blank-buffer test), augrouped autocmds, native
  vim.lsp.config/enable, vim.pack, and headless testing with nvim -l
  and --headless. Use when writing or reviewing Neovim Lua config or
  plugins, or adding, moving, or shelving keymaps. Trigger keywords:
  Neovim Lua, init.lua, vim.api, vim.keymap, leader, blank buffer,
  autocmd, vim.pack, lua_ls.
compatibility: >
  Requires Neovim on the 0.14-dev line (the estate runs v0.14.0-dev; the documented surface taught is the cumulative 0.11-0.13 line), Lua 5.1 via LuaJIT, a config home with init.lua at stdpath('config') and modules under lua/, and headless nvim (-l / --headless) for testing. LuaLS annotations follow the LuaCATS companion skill.
metadata:
  origin_lane: lua-skills-set-20261218
  domain: neovim
  language: lua
---

# Neovim Lua — the 0.14-dev surface, taught honestly

One job: Neovim Lua written against what is actually documented and
shipped, in Tiger Style (`dev-lua-tiger-style-apply-tiger-style`, guide §26). The
estate runs Neovim v0.14.0-dev. Read this caveat before anything
else: **0.14's own news and deprecations pages are still `todo`
placeholders** (checked 2026-12-18; current stable is 0.13). So this
skill teaches the cumulative documented 0.11–0.13 surface a 0.14-dev
user actually faces, plus the one concrete 0.14 item (`:terminal` is
now built on libghostty-vt). Never present a roadmap item — the
planned `vim.o`-over-`vim.opt` soft-deprecation, ui2-by-default — as
current idiom. Re-check `news-0.14` before claiming any 0.14-specific
Lua change.

## The dialect and the shape

- Neovim Lua is **Lua 5.1 permanently** (LuaJIT is the expected
  build). Plugins target 5.1; guard `ffi` and other LuaJIT-only
  facilities with `if jit then ... end`. Only the LuaJIT `bit`
  library is guaranteed.

- Structure: `init.lua` (never both `init.lua` and `init.vim`) at
  `stdpath('config')`; modules under `lua/` loaded by `require`
  (`require("foo.bar")` → `lua/foo/bar.lua` or
  `lua/foo/bar/init.lua`). `require` should load definitions, not
  perform large global side effects (guide §26 module rule).

- Know the three layers and do not duplicate across them: the Nvim
  API (`vim.api`, all arguments required, often 0-based), the Lua
  stdlib (`vim.*`), and the Vimscript bridge (`vim.fn`, `vim.cmd`).

## Idioms that are current

- Options: `vim.opt` for table-friendly values and
  `:append()/:prepend()/:remove()`; `vim.o` / `vim.bo[buf]` /
  `vim.wo[win]` for direct scalars. Since 0.13, `vim.opt` no longer
  supports chaining multiple infix operators — one table per
  operation.

- Keymaps: `vim.keymap.set` — non-recursive by default, always set
  `desc` (without it, listings show only `Lua: <number> file:line`),
  use `buf` for buffer-local maps, and defer module loading by
  wrapping `require()` in the callback function. Which scope a map
  gets is its own discipline: see "Keymap scope" below.

- Autocmds: one `vim.api.nvim_create_augroup(name, { clear = true })`
  per owner, callbacks receiving the event table; validate buffer
  and window handles inside async callbacks before use (guide §26).

- Validation: `vim.validate` in its **new positional signature**
  (0.11+) — the old table-per-argument form is legacy idiom; the
  estate's 0.14 audit already burned a lane on stale forms.

- LSP: define with `vim.lsp.config()`, activate with
  `vim.lsp.enable()`; configs are also discovered from
  `lsp/<name>.lua` on the runtimepath. Defining without enabling
  silently attaches nothing. `require('lspconfig').setup()` is
  superseded. LuaLS wiring lives in `dev-lua-luacats-write-contracts`.

- Plugins: `vim.pack` (0.12+, Git-only) — `vim.pack.add()` in
  `init.lua`, plugins under `site/pack/core/opt`, state in
  `nvim-pack-lock.json` (commit it, never hand-edit),
  `vim.pack.update()` applies through a confirmation buffer. It is
  not a lazy-loader; do not build lazy-loading assumptions on it.

- Processes: `vim.system` with an argv array, never a shell string
  (guide §18, §20). Since 0.13, `SystemObj:wait()` accepts a
  predicate, and stop escalates SIGTERM → SIGKILL after 2 s. Note
  the estate trap in TOOLS.md: `SystemObj:wait()` can return nil
  under load — guard every `:wait()` result.

## Keymap scope — the blank buffer is the test

A leader popup shows what is registered in the current buffer, so a
key appearing on a blank `[No Name]` buffer is not a display quirk:
it was registered globally. Classify every keymap's scope before
registering it, and default to the narrowest scope that serves the
act — global is a ruling, not the default.

- **Global** only for acts meaningful with no file and no project:
  session- and cwd-level acts such as find-file, buffer picking, and
  launching the AI harness. If the act needs buffer content, a
  filetype, an attached client, or a project, it is not global.
- **Buffer-local** for source acts (debug, lint, code actions):
  install with `buf =` from a `FileType`/`BufEnter` autocmd gated on
  the config's source-buffer predicate, so a blank buffer carries
  none of them. A plain `vim.keymap.set` in a setup function is
  global no matter which module file it sits in.
- **Project-gated** for toolchain groups (Android is the worked
  example): register only when the project's own markers are
  present, using the config's existing root-detection idiom, never
  from filetype alone when the act needs the project.
- **Command-only** for acts that do not earn a key (emulator
  start/stop, mail config): a user command with no keymap keeps the
  capability reachable without spending leader surface. Likewise, an
  act already automated (format-on-write) earns no key.
- **Blank-buffer keys** are their own scope, not global keys that
  happen to show there: install only while the blank predicate
  holds (unnamed, empty, no filetype) and clear the moment content,
  a name, or a filetype lands, so they never shadow source keys.

Before assigning or moving a leader letter, census what already
lives under it in every scope — a letter that looks free from a
blank buffer may hold project-gated or buffer-local groups, and a
move that ignores them manufactures collisions. When shelving a
keymap rather than deleting the capability, archive it with its
exact right-hand side and restore instructions in the config's
archive/TODO convention, and leave the underlying command working.

Verify scope by probe, not by reading the registration code: in a
headless run, check the mapping resolves (or does not) on a blank
`[No Name]` buffer, on a source buffer, and inside and outside the
gating project, and report that matrix with the change.

## Deprecations that bite (cumulative, from the official page)

- 0.13: `vim.F.ok_or_nil()` removed from the idiom set; API `buffer`
  key renamed to `buf` in affected functions; `nvim -ll` removed —
  use `nvim -l`.
- 0.12: `vim.lsp.set_log_level()` → `vim.lsp.log.set_level()`;
  `vim.lsp.get_log_path()` → `vim.lsp.log.get_filename()`;
  `vim.lsp.codelens.refresh()/clear()` → `vim.lsp.codelens.enable()`.
- Older but live: the whole `vim.lsp.diagnostic.*` family →
  `vim.diagnostic.*`; `nvim_err_write` family → `nvim_echo()`.

## Testing — headless, honestly sourced

- `nvim -l script.lua [args]` runs a Lua script as a CLI and exits;
  `nvim --headless` for RPC/stdio-driven runs; `nvim --clean` is the
  fresh-install reproducer baseline.

- Neovim core ships **no Lua test framework**. The estate's busted
  route (lua5.1 `busted` CLI via `scripts/run-specs.sh` on primo —
  see TOOLS.md) is a community tool wired into diver, not a builtin;
  never present it as one, and never run specs through
  `nvim --headless -c "lua require('busted.runner')"`.

- Newer surface worth knowing exists: `vim.async` (0.13, structured
  concurrency with cooperative cancellation) — prefer it over
  hand-rolled callback chains for new async work, and re-check
  preconditions after every await (guide §21).

## References

This skill has no detail files. Companion skills, open with
`muse.read` when their subject is in play:

- `~/workspace/custom-skills/dev-lua-tiger-style-apply-tiger-style/SKILL.md` — the
  governing style; open before writing or reviewing config Lua
  (§26 is this skill's checklist source).
- `~/workspace/custom-skills/dev-lua-luacats-write-contracts/SKILL.md` —
  LuaLS setup and gating; open when wiring or gating the config
  tree's language server.
- `~/workspace/custom-skills/diver-docs-query/SKILL.md` — versioned
  language-reference lookup; open before fetching any language
  documentation from the network.
- `~/workspace/custom-skills/diver-lsp-regenerate-configs/SKILL.md` —
  diver LSP config regeneration; open when adding code actions to a
  diver `lsp/<server>_ls.lua` config.

## Guardrails

- Preconditions: the target is the estate's Neovim line (0.14-dev; documented surface 0.11-0.13) and the config shape is init.lua plus lua/ modules before any code is written.
- Forbidden: presenting a roadmap item as current idiom (the planned vim.o-over-vim.opt soft-deprecation, ui2-by-default); carrying both init.lua and init.vim; buffer-unsafe keymaps that fire in the blank buffer or the wrong scope.
- Stop conditions: a claimed 0.14-specific Lua change cannot be re-checked against news-0.14, or a change cannot be tested headlessly — it is labelled untested instead of shipped as proven.
- Owner-escalation acts: changing diver's own config conventions or shelving/moving the Owner's keymaps wholesale is the Owner's act; per-change work follows his validation route.

## Outputs

- Artefacts: Neovim Lua config code: init.lua and lua/ modules, keymaps with desc and declared scope, augrouped autocmds, native vim.lsp.config/enable wiring, and the headless test result.
- Homes: the config home (init.lua at stdpath('config'), modules under lua/) or the plugin tree the brief names; test output in the calling lane's record.
- Formats: Lua 5.1 (LuaJIT) source in diver idiom; tests as headless nvim runs (nvim -l / --headless) with their output quoted.
- Verification: the blank-buffer test passes for every keymap (scope proven, not assumed), startup is clean headlessly, and each deprecation claim traces to the official page it was checked against.
- Failure output: the failing startup, keymap-scope, or test result named with its output — never config described as working on an untested tree.

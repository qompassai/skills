---
name: dev-lua-luacats-write-contracts
description: >-
  Make LuaCATS annotations the contract for Lua code with LuaLS: write
  ---@class/---@field/---@param/---@return annotations, configure
  .luarc.json per runtime (plain Lua, LuaJIT, Neovim, LÖVE), raise the
  diagnostics that gate, and run lua-language-server --check headlessly
  as the pass/fail gate. Use when annotating Lua, setting up LuaLS, or
  gating Lua changes. Trigger keywords: LuaCATS, LuaLS, lua_ls,
  annotations, .luarc.json, diagnostics gate.
compatibility: >
  Requires LuaLS (lua-language-server) pinned for the gate — 3.19.x was current at authoring and diagnostics change between minors — a .luarc.json configured per runtime (plain Lua, LuaJIT, Neovim, or LÖVE), and headless lua-language-server --check as the pass/fail gate.
metadata:
  origin_lane: lua-skills-set-20261218
  domain: software-development
  language: lua
---

# LuaCATS contracts — annotations and LuaLS as the gate

One job: Lua code in this estate carries its contracts in LuaCATS
annotations, and LuaLS (lua-language-server, MIT, LuaLS org) is the
machine that checks them — in the editor and headlessly. The Tiger
Style Lua guide (`dev-lua-tiger-style-apply-tiger-style`, guide §24) already requires
structured annotations; this skill is the operating procedure for
making them real and enforced. Pin the LuaLS version for any gate:
3.19.x was current at authoring (2026-12-18) and diagnostics and
generics behaviour change between minors.

## The annotation core

- Annotate every exported function and every table shape that crosses
  a module boundary. Private leaf helpers get annotations when their
  contract is not obvious from the body.

- Use the load-bearing forms, spelled exactly as LuaLS parses them:

```lua
---@class (exact) ScanBudget
---@field root string
---@field file_count_max integer
---@field timeout_ms integer

---@param budget ScanBudget
---@param path string
---@return boolean? ok
---@return string? error
local function validate_budget(budget, path)
    -- body
end
```

- Reach for the rest deliberately: `---@alias` for named unions and
  literal-string enums, `---@enum` when a runtime table is the enum,
  `---@type` for a variable whose inferred type is wrong,
  `---@overload` for call-shape variants, `---@cast`/`--[[@as T]]`
  only with a comment saying why the checker cannot see it,
  `---@generic` sparingly — upstream still labels generics WIP.

- Treat `---@class (exact)` as the default for config and record
  shapes: `(exact)` makes `inject-field` fire when code adds an
  undeclared field, which is the Lua spelling of "make invalid states
  hard to construct" (Tiger Style Lua guide §1).

- Never silence a diagnostic to make a gate pass. `---@diagnostic
  disable-next-line: <code>` is allowed only with a comment naming
  the false positive and the evidence; a file-wide disable is a
  defect to cure, not a style.

## Configuration — one .luarc.json per runtime

- Commit a `.luarc.json` at each Lua tree's root; it is the portable
  form (the `Lua.` prefix is omitted inside it) and the same file
  drives the editor and the headless gate.

- Set the runtime honestly: `runtime.version` is `"LuaJIT"` for
  Neovim and LÖVE trees, `"Lua 5.4"` (or the declared version) for
  plain-Lua trees. A wrong runtime version manufactures diagnostics
  and hides real ones.

- Declare host globals instead of suffering `undefined-global`:
  `diagnostics.globals: ["vim"]` for Neovim trees; LÖVE and other
  hosts are typed through definition files under
  `workspace.library` (the `---@meta` files), not global lists.

- Point `workspace.library` at the host's own definitions —
  `$VIMRUNTIME` for Neovim (it ships `vim.*` LuaCATS definitions),
  the LÖVE definition set for love2d trees — and set
  `workspace.checkThirdParty: false` so headless runs never stop on
  an addon-manager prompt.

## The gate

- Gate on the type-check and contract codes, raised explicitly in
  `.luarc.json` (`diagnostics.severity` plus `neededFileStatus` /
  `groupFileStatus` set to `Any` for gated codes — many codes only
  fire on opened files by default, so a default CLI run is lenient
  and is **not** a gate):

  - type-check: `assign-type-mismatch`, `param-type-mismatch`,
    `return-type-mismatch`, `undefined-field`, `inject-field`,
    `need-check-nil`
  - unbalanced: `missing-parameter`, `missing-return`,
    `missing-fields`, `redundant-parameter`
  - global: `undefined-global`
  - luadoc hygiene: `undefined-doc-class`, `undefined-doc-name`,
    `undefined-doc-param`, `duplicate-doc-alias`
  - strict: `deprecated`, `discard-returns`

- Run the gate headlessly and read the report, never the exit
  summary alone:

```bash
lua-language-server --check <tree> --checklevel=Error \
  --configpath=.luarc.json --logpath=<logdir>
# report: <logdir>/check.json
```

- Install the binary so its real path is on `PATH` via a wrapper
  script; LuaLS locates its scripts relative to its real location
  and a symlink on `PATH` breaks that (upstream-documented).

## LuaLS beyond the check gate

The sections above make LuaLS a gate. This section is the rest of
the server as a workflow tool — the parts the gate alone does not
teach. (Diver's own `lsp/<server>_ls.lua` config files, including
the strict `lua_ls` profile there, are `diver-lsp-regenerate-configs`'s
territory; this skill complements it and does not restate it.)

### Plugin system — trusted code, pinned in-repo

- LuaLS loads a Lua plugin named by `runtime.plugin` in
  `.luarc.json` (with `runtime.pluginArgs` for its arguments). The
  plugin hooks the server's own pipeline: text transforms when a
  document is set, node-level hooks while LuaCATS comments are
  parsed, and require-path resolution. The estate uses for a
  plugin are narrow: teach the server a house require convention,
  or a house annotation shorthand — never business logic.
- A plugin runs with the language server's privileges, inside
  every tree that loads the config. Treat it as executable
  configuration: it lives in the repo it serves, is version-pinned
  with that repo, is read before it is enabled, and is never
  fetched from a third-party addon at gate time.

### Definition libraries — authoring the `---@meta` side

- Host APIs the checker cannot see (an engine's Lua API, a private
  framework) are taught through definition files: `---@meta`
  files declaring `---@class`/`---@field` shapes and function
  signatures, wired in via `workspace.library`. Authoring rules:
  one file per host module, signatures copied from the host's own
  documentation or source (never invented), and the same
  `(exact)` discipline as ordinary annotations.
- Prefer a checked-in definition set over the interactive addon
  manager for anything a gate depends on: the addon manager
  resolves third-party sets (the LÖVE and Neovim definition sets
  among them) at editor time, which is convenient interactively
  and unreproducible headlessly. A lane gate names the exact
  library paths in `.luarc.json`; an interactive session may add
  addons on top, never instead.

### Config layering and documentation export

- Configuration arrives in layers — command-line `--configpath`,
  the tree's `.luarc.json`, then editor-supplied settings — and
  the layers do not merge field-by-field the way intuition
  suggests. When a diagnostic behaves differently in the editor
  and the gate, dump the effective configuration from both sides
  before touching severities; most "LuaLS disagrees with itself"
  reports are layering, not bugs.
- `lua-language-server --doc <tree>` (with `--doc_out_path`)
  exports the annotation graph as JSON/Markdown documentation.
  Use it when a library's contract must be reviewed or published
  as text; the export is derived, so it is regenerated at release
  time, never edited by hand or committed as a source of truth.

### The gate at lane scale

- One tree's `--check` is the unit gate (above). A lane touching
  several Lua trees runs the same pinned binary per tree, each
  with its own `.luarc.json`, and triages from each tree's
  `check.json` — never from a merged log, and never by lowering a
  severity to make a tree pass. A code that fires across trees is
  a contract question for this skill, not five local suppressions.

## Honest limits

- LuaLS inference is best-effort and the type system is unsound by
  design (dynamic Lua, metatables). Annotations narrow the gap; they
  do not close it. Runtime validation at boundaries (Tiger Style Lua
  guide §4, §8) stays mandatory — the checker is a gate, not a proof.

- LuaCATS is not modern EmmyLua (incompatible since LuaLS v3.0.0).
  Definition files written for one dialect mislead the other; check
  which dialect a third-party definition set uses before adopting it.

## Companions

- `dev-lua-tiger-style-apply-tiger-style` — the style standard this skill enforces.
- `dev-lua-neovim-write-config`, `dev-lua-love2d-build-games` — the two host-API surfaces
  whose definition files this skill wires in.

## Guardrails

- Preconditions: the LuaLS version is pinned for the gate and a .luarc.json exists for the runtime the code targets (plain Lua, LuaJIT, Neovim, or LÖVE) before annotations are judged.
- Forbidden: weakening annotations to silence a diagnostic (blanket ---@diagnostic disable, any-typed escapes) instead of fixing the contract; claiming a gate pass from an unpinned or editor-only check.
- Stop conditions: lua-language-server --check cannot run headlessly, the version cannot be pinned, or a diagnostic class cannot be raised without breaking the runtime's config — name it and stop.
- Owner-escalation acts: changing the estate's annotation standard itself (the Tiger Style Lua guide's §24 requirement) is the Owner's act; this skill operates it, it does not amend it.

## Outputs

- Artefacts: LuaCATS annotations on the code (---@class/---@field/---@param/---@return and kin), the per-runtime .luarc.json, and the headless check result for the gated tree.
- Homes: annotations in the source files themselves; .luarc.json at the project root it governs; the check log in the calling lane's record.
- Formats: annotations in the exact forms LuaLS parses; .luarc.json as JSON; the gate as lua-language-server --check output with its exit state.
- Verification: the headless --check run passes at the pinned version with the gating diagnostics raised, and every exported function and cross-module table shape carries its contract.
- Failure output: the failing diagnostic named with file and line — never a contract described as gated on an editor-only or partial check.

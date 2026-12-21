# Documented basis

Primary sources the procedure in `SKILL.md` rests on, as recorded in
the skill's own text. `SKILL.md` cites no external source by URL; the
formatter and the project artefacts below are the documented basis.

## External sources

- **StyLua (JohnnyMorganz/StyLua)** — the formatter this skill is the
  operating procedure for, named in `SKILL.md`. The project's diver
  adoption rides the branch  `main`
  (StyLua 2.6.0); `sort_requires` is a StyLua 2.x option. No other
  external source is cited in the skill.

## Internal basis (named in `SKILL.md`)

- `dev-lua-tiger-style-apply-tiger-style` — the Tiger Style Lua guide,
  which owns the style values this skill applies (its formatting
  section carries the project `stylua.toml` values); listed under
  Companions.
- `dev-lua-luacats-write-contracts` — the other half of the Lua gate
  (LuaLS proves the contract, StyLua proves the shape); listed under
  Companions.
- `diver-lsp-regenerate-configs` — regenerates diver's `stylua_ls`
  formatter profile; this skill is the discipline it serves.
- `dev-lua-rose-nvim-develop` — one of the pre-skill fragments (a
  repo's StyLua note) this skill consolidates, per the intro.
- Diver's `lsp/stylua_ls.lua` — the formatter profile wiring the same
  StyLua binary into the editor route.

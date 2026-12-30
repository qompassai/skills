---
name: dev-lua-stylua-format
description: >-
  Format Lua with StyLua the project way: one stylua.toml per tree
  carrying the Tiger Style values, a pinned StyLua version,
  format-as-gate with --check in lanes, and a diff-noise-safe
  adoption route for unformatted trees — format in its own commit,
  never mixed with behaviour changes. Use when setting up, pinning,
  gating on, or adopting StyLua in a Lua tree. Trigger keywords:
  StyLua, stylua.toml, .stylua.toml, format gate, stylua --check,
  adoption.
metadata:
  origin_lane: lua-skills-set-20261218
---

# StyLua — formatting as a pinned, gated discipline

One job: Lua formatting in this project is decided once, by a
committed config and a pinned formatter version, and then enforced
mechanically — never re-litigated per file, per lane, or per diff.
StyLua (JohnnyMorganz/StyLua) is the formatter. The style values
themselves belong to the Tiger Style Lua guide (`dev-lua-tiger-style-apply-tiger-style`);
this skill is the operating procedure for the tool that applies
them. Before this skill, StyLua existed only as fragments — a
config block inside the style skill, one repo's note in
`dev-lua-rose-nvim-develop`, and the formatter profile inside diver's
`lsp/stylua_ls.lua` (that file's regeneration is
`diver-lsp-regenerate-configs`'s territory; this skill is the discipline
around it).

## The config — one file per tree, values from the guide

- Commit `stylua.toml` (or `.stylua.toml`) at each Lua tree's
  root. StyLua searches parent directories for it, so a tree
  without one silently inherits whatever an ancestor carries —
  an unconfigured tree is a defect, not a default.
- The project values, from the Tiger Style Lua guide's formatting
  section: `column_width = 100`, `indent_type = "Spaces"`,
  `indent_width = 4`, `line_endings = "Unix"`,
  `quote_style = "AutoPreferDouble"`. A tree that deviates (a
  vendored subtree, an upstream-mirroring tree) says so in its
  config with a comment naming why; the deviation is the tree's,
  recorded, not a per-file choice.
- Set the options StyLua leaves dangerous-by-default explicitly:
  `call_parentheses` stays at its full form (dropping parentheses
  is golf — the anti-golf order applies to the formatter too),
  and `collapse_simple_statement` stays `"Never"` — collapsing a
  function or conditional onto one line is exactly the density
  the project removed from its own config by hand.
- `sort_requires` (StyLua 2.x) is opt-in per tree: enabling it
  reorders require blocks, which is a real diff on first run.
  Adopt it only as part of the adoption commit below, never as a
  drive-by toggle.

## Pinning — the version is part of the format

- A format is a function of (config × StyLua version): the same
  config under two versions can produce different bytes. Pin the
  version wherever the gate runs — the project pin of record is
  StyLua 2.7.0 (moved from 2.6.0 by user ruling 2026-12-21,
  after an A/B re-verification showed byte-identical output on
  project code; the 2.6.0 adoption rode the branch of record
  `pax/stylua-260-adoption-20261208`) — and record the pinned
  version beside the
  config or in the tree's gate script, never as tribal knowledge.
- Upgrading StyLua is its own change: bump, reformat the tree in
  one commit, read the diff for semantic surprises, and only then
  let behaviour work resume. A version bump smuggled into a
  feature diff is rejected at review.

## Format as a gate

- Lanes and gate scripts run the check form and treat any output
  as a failure:

```bash
stylua --check --config-path stylua.toml <tree>
# exit 0 = formatted; a diff printed = unformatted, gate fails
```

- `--verify` (parse the output back and compare ASTs) is the
  adversarial half of the gate for adoption runs and version
  bumps: it is StyLua's own proof that formatting changed no
  meaning. Run it there; the plain `--check` suffices day to day.
- The editor route is the same binary: format-on-save or an
  explicit format command, both pointed at the tree's config.
  Two formatters on one tree (an LSP formatter plus StyLua) is a
  churn generator — StyLua is the one formatter for Lua trees;
  diver's `stylua_ls` profile exists to wire exactly that.

## Adoption without the diff-noise explosion

1. Land the config and the version pin first, alone.
2. Run the formatter over the whole tree in **one dedicated
   commit** whose message says it is formatting-only, with
   `--verify` in the gate. Reviewers check the commit's shape
   (every file touched is formatting-shaped), not its lines.
3. Add the commit to the tree's blame-ignore list
   (`.git-blame-ignore-revs`) in the same change, so history
   archaeology survives the reformat.
4. Only then turn on the `--check` gate for new work. Turning the
   gate on before the adoption commit makes every unrelated diff
   carry formatting debt and teaches lanes to bypass the gate.

## Scope rules

- Never hand-format against the config to make a diff smaller,
  and never reformat a neighbour file inside a behaviour change:
  surgical diffs (Tiger Style) and mechanical formatting are two
  commits, always.
- Generated and vendored Lua is excluded via `.styluaignore`,
  with the reason named per entry — an ignore entry without a
  reason is reviewed as a hole in the gate.
- Range formatting (`--range-start`/`--range-end`) is an editor
  convenience for foreign trees you do not own; in project trees
  the whole file is formatted or the file is in `.styluaignore`.

## Companions

- `dev-lua-tiger-style-apply-tiger-style` — owns the style values this applies.
- `dev-lua-luacats-write-contracts` — the other half of the Lua gate:
  StyLua proves the shape, LuaLS proves the contract.
- `diver-lsp-regenerate-configs` — regenerates diver's `stylua_ls`
  formatter profile; this skill is the discipline it serves.

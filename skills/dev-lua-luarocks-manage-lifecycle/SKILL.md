---
name: dev-lua-luarocks-manage-lifecycle
description: >-
  Make, update, test, and validate Lua rocks before publishing:
  rockspec authoring in the project layout, the luarocks make
  loop, version-and-revision bump discipline, the busted route
  through luarocks test, and the four-gate validation stack
  (lint, LuaLS, StyLua, clean-tree install). Use when creating,
  changing, or bumping a rock, or preparing one for release.
  Trigger keywords: rockspec, luarocks make, luarocks test,
  luarocks lint, busted.
---

# LuaRocks lifecycle — make, update, test, validate

One job: everything that happens to a rock **before** the publish
act — authoring it, iterating on it, testing it, and proving it
release-shaped. Publishing itself (pack, moonrocks upload, public
verification) is the `luarocks` skill's route, through the
`custom.luarocks` connector; this skill ends where that one
begins, and hands over a rock that has passed every gate below.
It is the Lua analogue of what `an external guide` is for Rust
crates — except the crates skill covers the publish act itself,
while here the publish act already had a home and the missing
half was the lifecycle in front of it.

## The project layout ()

- Working home for the diver-* rocks is `qompassai/Diver` under
  `luarocks/`; the publishing source stays
  `qompassai/luarocks`, and published rockspecs bind to it by
  name (`source.url = git+https://github.com/qompassai/luarocks.git`).
  Develop in Diver's tree; never "fix" a rockspec's source to the
  working home — republishing under new bindings is an user act.
- Rockspecs sit at `<group>/<spec>` from the repo root and use
  `source.dir = 'luarocks/<group>'` (the git-clone layout). A
  plain `'<group>'` dir works under `luarocks make` and then
  fails fetch/pack — the layout is chosen for the publish route,
  and the make loop below lives with it deliberately.

## Rockspec authoring

- A rockspec is a Lua table and is held to the same standard as
  code: Tiger Style Lua (`dev-lua-tiger-style-apply-tiger-style`), formatted by
  StyLua (`dev-lua-stylua-format`), annotated where a shape is
  non-obvious.
- Carry `rockspec_format = "3.0"` — the 3.0 format is what makes
  the declarative `test` section (below) available.
- `version` is `<upstream>-<revision>` (`1.4.0-1`): the upstream
  part follows the library's own versioning; the revision after
  the dash counts rockspec-only changes (packaging fixes that do
  not change the code). A code change bumps upstream; a
  packaging-only change bumps only the revision. Never edit a
  published version in place — a changed artefact under an
  existing version is a new version.
- `source` names an immutable ref: a tag or a commit, never a
  moving branch. A rock that cannot be rebuilt byte-for-byte from
  its rockspec's source is not a release, it is a rumour.
- `dependencies` state real lower bounds the code was tested
  against (`lua >= 5.1`, named rocks with constraints), not the
  loosest text that installs. `build.type = "builtin"` with an
  explicit `build.modules` map is the default; reach for `make` /
  `command` build types only when a C or generation step truly
  exists, and say why in a comment — a `command` build runs
  arbitrary shell at install time, for us and for everyone who
  installs the rock.
- `description` carries summary, detailed text, license (SPDX
  spelling), homepage, and maintainer — the license string in the
  rockspec is a claim the publish step's read-back checks against
  the repo's own LICENSE file.

## The make loop (update discipline)

- Iterate with `luarocks make <group>/<spec>` from the repo
  root: it builds and installs the working tree into the local
  tree without a pack/upload round trip. The local tree is
  scratch; a green make proves the build, not the release.
- Work against a throwaway tree (`luarocks --tree=<scratch> make
  …`) when dependency state matters, so the developer tree's
  accumulated rocks cannot mask a missing dependency declaration.
- Update = change code, run the test route, then decide the bump
  (upstream vs revision) by the rule above. The bump is part of
  the same change as the code it versions; a version bumped in a
  separate later commit is how changelogs and artefacts drift.

## The test route

- Declare tests in the rockspec's `test` section
  (`test = { type = "busted" }`, with busted in
  `test_dependencies`) so `luarocks test <spec>` runs the suite
  against the **installed** rock in its tree — the artefact under
  test is the thing that will ship, not the source directory.
- The suite itself is busted, configured by a committed `.busted`
  file at the tree root (helpers, pattern, lua path), written to
  the Tiger Style Lua guide's testing section (§28): half
  validation, half adversarial, every gate with a falsifier.
- For Neovim-carried rocks the project's existing gate pattern is
  the floor: every declared module required in bare
  `nvim -u NONE`, in a fresh scratch tree, installed in dependency
  order (the `luarocks` skill's gate-first step states the same
  rule from the publish side — the two must never drift apart).

## The validation stack (all four, in order)

1. `luarocks lint <spec>` — rockspec hygiene: required fields,
   consistent naming, no placeholder text. Lint-clean is the
   floor, not the ceiling.
2. The LuaLS gate over the rock's sources
   (`dev-lua-luacats-write-contracts`): pinned binary, the tree's
   `.luarc.json`, `check.json` read — annotations are the
   contract the rock ships.
3. The StyLua gate (`dev-lua-stylua-format`): `stylua --check` over
   the tree, rockspec included.
4. The clean-tree install: a fresh scratch tree, install in
   dependency order from the packed `.src.rock`, require every
   declared module, run the shipped tests once more against that
   install. This is the standalone test pass the publish route
   demands, produced here so publishing never has to improvise it.

A rock that has not passed all four is not "ready pending
publish"; it is unfinished, and the publish skill's gate-first
rule will (correctly) refuse it.

## Hand-off

Publishing — pack from the repo-root layout, moonrocks two-step
upload through the connector, probe one rock, verify the public
listing — is the `luarocks` skill, unchanged. This skill's
deliverable to it: the rockspec path, the version, and the four
gate results, recorded. When the lifecycle verbs themselves are
wanted as MCP tools and tasks, `an external guide` is
the composition that wraps this procedure.

## Companions

- `luarocks` — the publish route  (pack, upload, verify).
- `dev-lua-luacats-write-contracts`, `dev-lua-stylua-format` — gates 2
  and 3 of the validation stack.
- `dev-lua-tiger-style-apply-tiger-style` — the style the rockspec and the code
  are written to.
- `an external guide` — this lifecycle served as MCP
  tools and tasks.
- `an external guide` — the Rust analogue; the authorization
  discipline for the publish act is shared with it in spirit.

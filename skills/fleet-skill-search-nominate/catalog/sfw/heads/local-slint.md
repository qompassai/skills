---
name: dev-rust-slint-work-on
description: >-
  Work on Slint 1.19.1 user interfaces in the project shape: Slint is the
  project's one game face, and every Slint surface follows the
  core/surface split — a framework-free deterministic core crate, and a
  surface crate that alone depends on Slint, pins slint and slint-build
  at =1.19.1, compiles its .slint window through build.rs, and binds
  core state to the generated component through properties (core to
  surface) and callbacks (surface to core). Covers the .slint language
  essentials, the generated-code Rust API, the build integration, the
  Royalty-free-2.0 licence duties, and the checked procedures for
  creating a game shell from the ardor scaffold / wannier cell, adding
  a surface unit, and upgrading the pinned version. Use when writing or
  reviewing a Slint UI, a .slint file, a build.rs using slint-build, or
  a game shell for torogao, lumen, or any project title. Trigger
  keywords: slint, .slint, slint-build, game shell, game face,
  include_modules, AboutSlint, royalty-free.
metadata:
  origin_lane: rust-framework-templates-p1-slint-20261212
  content_label: sfw
---


# Slint — the project game face (core/surface game shell)

One job: every Slint surface in this project keeps the same shape — game
logic in a framework-free core crate that never names Slint, and all
Slint contact (the `.slint` window, `build.rs`, generated code,
properties, callbacks, models) in one surface crate pinned to the
census version — so a UI can be re-skinned, a core can be tested
headlessly, and a Slint upgrade is one pinned-version event, never a
treasure hunt.

Authored 2026-12-12 by the Rust framework templates programme, phase P1
(the Slint exemplar lane; record:
`~/workspace/rust-framework-templates-20261212/P1-RECORD.md`). Census of
record: `~/workspace/rust-framework-templates-20261212/CENSUS.md` row 1
— Slint, version of record **1.19.1** (`"max_stable_version": "1.19.1"`,
crates.io API), licence `"GPL-3.0-only OR
LicenseRef-Slint-Royalty-free-2.0 OR LicenseRef-Slint-Software-3.0"`;
coordinator ruling of record: the project relies on
**LicenseRef-Slint-Royalty-free-2.0**. Docs digested from official
sources only (https://docs.slint.dev/latest/docs/slint/, https://docs.slint.dev/latest/docs/rust/slint/,
docs.rs) into `references/docs-digest.md`. Companion artefacts: wannier
cell `cells/rust/templates/slint/game-shell` (wannier repo), boudoir
link-record id `fw-slint` (`catalogue/templates/slint.json`), ardor
scaffold `ardor/scaffolds/slint-game-shell/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (1.19.1) digest of
  the official Slint docs: the `.slint` language essentials, the Rust
  API surface (generated code, callbacks, properties, models), the
  `slint-build` build integration, the core/surface split notes, the
  licence position (what Royalty-free-2.0 requires), and digest-level
  pitfalls — every claim cited to its official page (URL + section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-slint-work-on/SKILL.md (~2550 est. tokens)
- references/docs-digest.md — 9146 bytes
- skill.yaml — 860 bytes

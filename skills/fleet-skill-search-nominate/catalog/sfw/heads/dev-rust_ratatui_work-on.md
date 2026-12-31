---
name: dev-rust-ratatui-work-on
description: >-
  Work on ratatui 0.30.2 terminal user interfaces in the project
  shape: a framework-free core crate holding the domain store, and
  a surface crate that alone pins ratatui at =0.30.2, owns the app
  struct and its widget tree (list + status bar) over a terminal
  backend, and is exercised headlessly through ratatui's
  documented TestBackend route (draw into a TestBackend terminal,
  assert on the buffer contents) in tests. Covers the
  immediate-rendering app model, the run()/init()/restore() entry
  points, the feature graph (defaults = crossterm 0.29 backend,
  all-widgets, macros, layout-cache), and checked procedures for
  creating a TUI app from the ardor scaffold / wannier cell,
  adding a surface unit, and upgrading the pinned version. Use
  when writing or reviewing a ratatui app, a Terminal draw loop,
  a Frame render function, or a widget tree. Trigger keywords:
  ratatui, crossterm, TestBackend, Terminal, Frame, TUI, tui-app.
metadata:
  origin_lane: rust-framework-templates-w4-ratatui-20261213
  content_label: sfw
---


# ratatui — the project tui-app shape (core/surface, headless-tested)

One job: every ratatui surface in this project keeps the same
shape — domain logic in a framework-free core crate that never
names ratatui, and all ratatui contact (the app struct, the
widget tree, the draw/event loop, backend choice) in one surface
crate pinned to the census version — so the core tests anywhere,
the whole UI renders headlessly through `TestBackend` in plain
`cargo test`, and a ratatui upgrade is one pinned-version event,
never a treasure hunt.

Authored 2026-12-13 by the Rust framework templates programme,
wave W4 (the ratatui lane; record:
`~/workspace/rust-framework-templates-20261212/W4-Ratatui-RECORD.md`).
Census of record: `~/workspace/rust-framework-templates-20261212/CENSUS.md`
row 20 — ratatui, version of record **0.30.2**
(`"max_stable_version": "0.30.2"`, crates.io API), licence
`"MIT"`. Docs digested from official sources only
(https://docs.rs/ratatui/latest/ratatui/ at 0.30.2, https://ratatui.rs) into
`references/docs-digest.md`. Companion artefacts: wannier cell
`cells/rust/templates/ratatui/tui-app` (wannier repo), boudoir
link-record id `fw-ratatui` (`catalogue/templates/fw-ratatui.json`),
ardor scaffold `ardor/scaffolds/ratatui-tui-app/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (0.30.2)
  digest of the official ratatui docs: core types and entry
  points, the immediate-rendering app model, layout/text/style,
  the error model, the documented TestBackend headless test
  route, the full feature graph the scaffold's feature set is
  chosen against, the core/surface split notes, and digest-level
  pitfalls — every claim cited to its official page (URL +
  section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-ratatui-work-on/SKILL.md (~2736 est. tokens)
- references/docs-digest.md — 9157 bytes
- skill.yaml — 829 bytes

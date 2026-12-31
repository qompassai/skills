---
name: dev-rust-fyrox-work-on
description: >-
  Work on Fyrox 1.0.1 game scenes in the project shape: a
  framework-free core crate holding the domain store, and a surface
  crate that alone pins fyrox at =1.0.1, owns a Fyrox Scene whose
  node graph mirrors the core store, and carries a plugin-shaped
  controller implementing the documented Plugin trait over the
  store, exercised headlessly at scene-graph level (Scene::new,
  builders, Scene::update — no engine window) in tests. Covers
  the Scene/Graph model, the Plugin trait shape and its derive
  bounds, the Executor bootstrap, the feature graph (default
  fyrox-impl route; dylib not used), and checked procedures for
  creating a game scene from the ardor scaffold / wannier cell,
  adding a surface unit, and upgrading the pinned version. Use
  when writing or reviewing a Fyrox scene, a Graph, a Plugin, or
  a scene node builder. Trigger keywords: fyrox, Scene, Graph,
  Plugin, PivotBuilder, BaseBuilder, game-scene, Executor.
metadata:
  origin_lane: rust-framework-templates-w4-fyrox-20261213
  content_label: sfw
---


# Fyrox — the project game-scene shape (core/surface, headless-tested)

One job: every Fyrox surface in this project keeps the same shape —
domain logic in a framework-free core crate that never names
Fyrox, and all Fyrox contact (the `Scene`, its `Graph`, node
builders, node handles, the `Plugin` impl) in one surface crate
pinned to the census version — so the core tests anywhere, the
scene graph is built and updated headlessly in plain `cargo test`
with no engine window, and a Fyrox upgrade is one pinned-version
event, never a treasure hunt.

Authored 2026-12-13 by the Rust framework templates programme, wave
W4 (the Fyrox lane; record:
`~/workspace/rust-framework-templates-20261212/W4-Fyrox-RECORD.md`).
Census of record: `~/workspace/rust-framework-templates-20261212/CENSUS.md`
row 23 — fyrox, version of record **1.0.1**
(`"max_stable_version": "1.0.1"`, crates.io API), licence
`"MIT"`. Docs digested from official sources only
(https://docs.rs/fyrox/latest/fyrox/ at 1.0.1, https://fyrox.rs) into
`references/docs-digest.md`. Companion artefacts: wannier cell
`cells/rust/templates/fyrox/game-scene` (wannier repo), boudoir
link-record id `fw-fyrox` (`catalogue/templates/fw-fyrox.json`),
ardor scaffold `ardor/scaffolds/fyrox-game-scene/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (1.0.1) digest
  of the official Fyrox docs: core types and entry points (Scene,
  Graph, builders, Plugin, Executor), the idiomatic plugin
  bootstrap, the scene/graph model, the documented headless
  scene-graph test route and its engine boundary, the error model
  (GameResult / GameError, try_get), the full feature graph the
  scaffold's feature set is chosen against, the core/surface split
  notes, and digest-level pitfalls — every claim cited to its
  official page (URL + section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-fyrox-work-on/SKILL.md (~2718 est. tokens)
- references/docs-digest.md — 10477 bytes
- skill.yaml — 834 bytes

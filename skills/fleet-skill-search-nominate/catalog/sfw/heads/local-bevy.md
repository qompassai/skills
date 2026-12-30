---
name: dev-rust-bevy-work-on
description: >-
  Work on Bevy 0.20.1 game scenes in the project shape: a framework-free core
  crate holding the domain store, and a surface crate that alone pins bevy at
  =0.20.1 with a minimal headless feature set (default-features off,
  default_app collection), owns the Plugin, the Resource wrapping the core
  store, and systems that spawn/sync item entities, exercised headlessly
  through MinimalPlugins plus counted App::update() calls asserting on ECS
  world state. Covers ECS model (Component / Resource / system / schedule),
  Plugin app shape, error model (systems return nothing — validation lives in
  the core), feature graph the headless set is chosen against, and procedures
  for creating a scene from the ardor scaffold / wannier cell, adding a
  surface system, and upgrading the pinned version. Use when writing or
  reviewing a Bevy App, Plugin, system, Resource, or headless ECS test.
  Trigger keywords: bevy, ECS, App, Plugin, MinimalPlugins, Resource,
  Component, system, schedule, game-scene, headless.
metadata:
  origin_lane: rust-framework-templates-w4-bevy-20261213
  content_label: sfw
---


# Bevy — the project game-scene shape (core/surface, headless-tested)

One job: every Bevy surface in this project keeps the same shape —
domain logic in a framework-free core crate that never names Bevy,
and all Bevy contact (the `Plugin`, the `Resource` wrapper, the
Components, the systems) in one surface crate pinned to the census
version with a minimal headless feature set — so the core tests
anywhere, the scene syncs deterministically under counted
`app.update()` calls in plain `cargo test` with no window or GPU,
and a Bevy upgrade is one pinned-version event, never a treasure
hunt.

Authored 2026-12-13 by the Rust framework templates programme, wave
W4 (the Bevy lane; record:
`~/workspace/rust-framework-templates-20261212/W4-Bevy-RECORD.md`).
Census of record: `~/workspace/rust-framework-templates-20261212/CENSUS.md`
row 21 — bevy, version of record **0.20.1**
(`"max_stable_version": "0.20.1"`, crates.io API), licence
`"MIT OR Apache-2.0"`. Docs digested from official sources only
(https://docs.rs/bevy/0.20.1/bevy/, https://bevy.org/learn) into
`references/docs-digest.md`. Companion artefacts: wannier cell
`cells/rust/templates/bevy/game-scene` (wannier repo), boudoir
link-record id `fw-bevy` (`catalogue/templates/fw-bevy.json`),
ardor scaffold `ardor/scaffolds/bevy-game-scene/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (0.20.1) digest
  of the official Bevy docs: core types and entry points, the
  idiomatic App/Plugin shape, the ECS model, the error model, the
  documented headless test route (MinimalPlugins + counted
  updates), the full feature graph the scaffold's headless feature
  set is chosen against (A2.5), the core/surface split notes, and
  digest-level pitfalls — every claim cited to its official page
  (URL + section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-bevy-work-on/SKILL.md (~2460 est. tokens)
- references/docs-digest.md — 9432 bytes
- skill.yaml — 857 bytes

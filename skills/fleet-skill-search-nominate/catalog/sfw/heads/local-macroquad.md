---
name: dev-rust-macroquad-work-on
description: >-
  Work on macroquad 0.4.16 game loops in the project shape: a
  framework-free core crate holding the game state (validated,
  bounded entity store with a per-frame step transition), and a
  surface crate that alone pins macroquad at =0.4.16, owns the
  #[macroquad::main] entry, the window_conf, the frame loop and
  all draw calls, and is exercised headlessly by driving its
  factored step_frame method (which delegates every state
  transition to the core) in tests — macroquad documents no
  headless test route, and window creation is the named headless
  limit. Covers the immediate per-frame loop model, the Conf /
  miniquad::Conf pair, the feature graph (6 flags, 0 default),
  and checked procedures for creating a game from the ardor
  scaffold / wannier cell, adding a surface unit, and upgrading
  the pinned version. Use when writing or reviewing a macroquad
  game loop, a #[macroquad::main] entry, or macroquad draw code.
  Trigger keywords: macroquad, miniquad, game loop, next_frame,
  window_conf, draw_circle, game-loop.
metadata:
  origin_lane: rust-framework-templates-w4-macroquad-20261213
  content_label: sfw
---


# macroquad — the project game-loop shape (core/surface, step-tested)

One job: every macroquad surface in this project keeps the same
shape — the game state and its per-frame transition live in a
framework-free core crate that never names macroquad, and all
macroquad contact (the `#[macroquad::main]` entry, `window_conf`,
the frame loop, input polling, every `draw_*` call) lives in one
surface crate pinned to the census version — so the simulation
tests in plain `cargo test` by driving the surface's factored
step method, and a macroquad upgrade is one pinned-version event,
never a treasure hunt.

Authored 2026-12-13 by the Rust framework templates programme, wave
W4 (the macroquad lane; record:
`~/workspace/rust-framework-templates-20261212/W4-Macroquad-RECORD.md`).
Census of record: `~/workspace/rust-framework-templates-20261212/CENSUS.md`
row 22 — macroquad, version of record **0.4.16**
(`"max_stable_version": "0.4.16"`, crates.io API), licence
`"MIT OR Apache-2.0"`. Docs digested from official sources only
(https://docs.rs/macroquad/latest/macroquad/ at 0.4.16, incl. the crate page's
feature list) into `references/docs-digest.md`. Companion
artefacts: wannier cell `cells/rust/templates/macroquad/game-loop`
(wannier repo), boudoir link-record id `fw-macroquad`
(`catalogue/templates/fw-macroquad.json`), ardor scaffold
`ardor/scaffolds/macroquad-game-loop/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (0.4.16) digest
  of the official macroquad docs: core types and the module map,
  the `#[macroquad::main]` entry and `window_conf` bootstrap, the
  immediate per-frame model, the error model, the full feature
  graph the scaffold's feature set is chosen against, the named
  headless boundary (no documented test route; window creation is
  the limit), the core/surface split notes, and digest-level
  pitfalls — every claim cited to its official page (URL +
  section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-macroquad-work-on/SKILL.md (~2835 est. tokens)
- references/docs-digest.md — 11213 bytes
- skill.yaml — 940 bytes

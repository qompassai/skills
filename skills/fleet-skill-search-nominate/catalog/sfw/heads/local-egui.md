---
name: dev-rust-egui-work-on
description: >-
  Work on egui 0.38.0 native/desktop apps in the project shape: a
  framework-free core crate holding the domain store, and a surface
  crate that alone pins egui at =0.38.0 (arriving through
  eframe =0.38.0), owns the eframe::App implementation and the
  CentralPanel content, and is exercised headlessly through egui's
  documented Context::run_ui route (RawInput::default(), no
  viewport, no GPU) in tests. Covers the immediate-mode frame
  model, the eframe App shape (required method ui, not update),
  the feature graph (egui defaults off; eframe enables
  default_fonts), and checked procedures for creating a desktop
  app from the ardor scaffold / wannier cell, adding a surface
  unit, and upgrading the pinned version. Use when writing or
  reviewing an egui app, an eframe App, a Context frame, or a
  Ui widget tree. Trigger keywords: egui, eframe, Context,
  run_ui, run_pass, CentralPanel, immediate mode, desktop-app.
metadata:
  origin_lane: rust-framework-templates-w3-egui-20261213
  content_label: sfw
---


# egui — the project desktop-app shape (core/surface, headless-tested)

One job: every egui surface in this project keeps the same shape —
domain logic in a framework-free core crate that never names egui,
and all egui contact (the `eframe::App` impl, panels, widgets,
widget-local state) in one surface crate pinned to the census
version — so the core tests anywhere, the panel renders headlessly
through `Context::run_ui` in plain `cargo test`, and an egui
upgrade is one pinned-version event, never a treasure hunt.

Authored 2026-12-13 by the Rust framework templates programme, wave
W3 (the egui lane; record:
`~/workspace/rust-framework-templates-20261212/W3-egui-RECORD.md`).
Census of record: `~/workspace/rust-framework-templates-20261212/CENSUS.md`
row 14 — egui, version of record **0.38.0**
(`"max_stable_version": "0.38.0"`, crates.io API), licence
`"MIT OR Apache-2.0"`. Docs digested from official sources only
(https://docs.rs/egui/latest/egui/ at 0.38.0, https://docs.rs/eframe/latest/eframe/ at 0.38.0,
https://github.com/emilk/egui) into `references/docs-digest.md`.
Companion artefacts: wannier cell
`cells/rust/templates/egui/desktop-app` (wannier repo), boudoir
link-record id `fw-egui` (`catalogue/templates/fw-egui.json`),
ardor scaffold `ardor/scaffolds/egui-desktop-app/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (0.38.0) digest
  of the official egui + eframe docs: core types and entry points,
  the immediate-mode frame model (`run_ui`/`run_pass`), the eframe
  App shape, the documented headless test route, the error model,
  the full feature graph the scaffold's feature set is chosen
  against, the core/surface split notes, and digest-level
  pitfalls — every claim cited to its official page (URL +
  section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-egui-work-on/SKILL.md (~2787 est. tokens)
- references/docs-digest.md — 12376 bytes
- skill.yaml — 834 bytes

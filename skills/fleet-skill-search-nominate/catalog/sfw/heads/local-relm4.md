---
name: dev-rust-relm4-work-on
description: >-
  Work on Relm4 0.11.0 desktop apps in the project shape: a
  framework-free core crate holding the domain store, and a surface
  crate that alone pins relm4 at =0.11.0, owns the model, the
  message enum, and a manual SimpleComponent implementation
  presenting the core store's items, exercised headlessly by
  driving the component's message logic directly (GTK widget
  construction is compile-gated only — Relm4 documents no
  in-process test route). Covers the Elm-style component model,
  the RelmApp entry point, the error-as-model-state discipline,
  the feature graph (default features only), and checked
  procedures for creating a desktop app from the ardor scaffold /
  wannier cell, adding a surface unit, and upgrading the pinned
  version. Use when writing or reviewing a Relm4 app, a
  SimpleComponent or Component implementation, a RelmApp bootstrap,
  or a GTK4 desktop surface. Trigger keywords: relm4,
  SimpleComponent, Component, RelmApp, ComponentSender, view!,
  desktop-app, GTK4.
metadata:
  origin_lane: rust-framework-templates-w3-relm4-20261213
  content_label: sfw
---


# Relm4 — the project desktop-app shape (core/surface, logic-tested headlessly)

One job: every Relm4 surface in this project keeps the same shape
— domain logic in a framework-free core crate that never names
Relm4 or GTK, and all Relm4 contact (model, messages, the
`SimpleComponent` implementation, widget construction, the
`RelmApp` entry point) in one surface crate pinned to the census
version — so the core tests anywhere, the component's message
logic tests headlessly with no display, and a Relm4 upgrade is
one pinned-version event, never a treasure hunt.

Authored 2026-12-13 by the Rust framework templates programme,
wave W3 (the Relm4 lane; record:
`~/workspace/rust-framework-templates-20261212/W3-Relm4-RECORD.md`).
Census of record: `~/workspace/rust-framework-templates-20261212/CENSUS.md`
row 17 — Relm4, version of record **0.11.0**
(`"max_stable_version": "0.11.0"`, crates.io API), licence
`"Apache-2.0 OR MIT"`. Docs digested from official sources only
(https://relm4.org book/stable, https://docs.rs/crate/relm4/latest at 0.11.0)
into `references/docs-digest.md`. Companion artefacts: wannier
cell `cells/rust/templates/relm4/desktop-app` (wannier repo),
boudoir link-record id `fw-relm4`
(`catalogue/templates/fw-relm4.json`), ardor scaffold
`ardor/scaffolds/relm4-desktop-app/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (0.11.0)
  digest of the official Relm4 docs: core types/traits and entry
  points, the manual and macro component shapes, the Elm update
  loop, the error model (no error channel — errors are model
  state), the documented headless boundary and the project's
  logic-level test route, the full feature graph the scaffold's
  feature set is chosen against, the core/surface split notes,
  and digest-level pitfalls — every claim cited to its official
  page (URL + section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-relm4-work-on/SKILL.md (~2658 est. tokens)
- references/docs-digest.md — 11714 bytes
- skill.yaml — 836 bytes

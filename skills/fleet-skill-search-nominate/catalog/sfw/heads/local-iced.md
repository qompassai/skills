---
name: dev-rust-iced-work-on
description: >-
  Work on Iced 0.14.0 desktop applications in the project shape: a
  framework-free core crate holding the domain store, and a surface
  crate that alone pins iced at =0.14.0, owns the Elm-style
  new/update/view triplet wired through the documented
  iced::application builder, and is exercised headlessly by driving
  update directly and through the documented iced_test Simulator.
  Covers the core types and entry points, the Task/Subscription
  model, the iced::Error startup-error model, the full feature
  graph (default features only), and checked procedures for
  creating a desktop app from the ardor scaffold / wannier cell,
  adding a surface unit, and upgrading the pinned version. Use when
  writing or reviewing an Iced app, a Message enum, an update/view
  pair, or a headless GUI test. Trigger keywords: iced, Element,
  Message, Task, Subscription, iced_test, Simulator, desktop-app,
  Elm architecture.
metadata:
  origin_lane: rust-framework-templates-w3-iced-20261213
  content_label: sfw
---


# Iced — the project desktop-app shape (core/surface, headless-tested)

One job: every Iced surface in this project keeps the same shape
— domain logic in a framework-free core crate that never names
Iced, and all Iced contact (the state struct, the `Message` enum,
`update`/`view`, the `iced::application` builder) in one surface
crate pinned to the census version — so the core tests anywhere,
the app logic is exercised headlessly by driving `update` and the
`iced_test` `Simulator` in plain `cargo test`, and an Iced upgrade
is one pinned-version event, never a treasure hunt.

Authored 2026-12-13 by the Rust framework templates programme, wave
W3 (the Iced lane; record:
`~/workspace/rust-framework-templates-20261212/W3-Iced-RECORD.md`).
Census of record: `~/workspace/rust-framework-templates-20261212/CENSUS.md`
row 15 — Iced, version of record **0.14.0**
(`"max_stable_version": "0.14.0"`, crates.io API), licence `"MIT"`.
Docs digested from official sources only (https://iced.rs,
https://docs.rs/iced/latest/iced/ at 0.14.0, https://docs.iced.rs/iced_test)
into `references/docs-digest.md`. Companion artefacts: wannier cell
`cells/rust/templates/iced/desktop-app` (wannier repo), boudoir
link-record id `fw-iced` (`catalogue/templates/fw-iced.json`),
ardor scaffold `ardor/scaffolds/iced-desktop-app/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (0.14.0) digest
  of the official Iced docs: core types and entry points, the
  Pocket Guide bootstrap/app shape, the render model, the
  `iced::Error` model, the documented headless test route
  (`update` driving + `iced_test`), the full feature graph the
  scaffold's feature set is chosen against, the core/surface split
  notes, and digest-level pitfalls — every claim cited to its
  official page (URL + section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-iced-work-on/SKILL.md (~2693 est. tokens)
- references/docs-digest.md — 12417 bytes
- skill.yaml — 900 bytes

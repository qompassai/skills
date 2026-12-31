---
name: dev-rust-yew-work-on
description: >-
  Work on Yew 0.23.0 web frontends in the project shape: a framework-free
  core crate owning a validated in-memory item store and its typed error,
  and a surface crate that alone pins yew at =0.23.0 with the ssr feature,
  renders the store through #[component] function components and the
  html! macro, and is tested headlessly via the documented ServerRenderer
  SSR route. Covers the component/render model, the feature graph
  (csr/ssr/hydration), the idiomatic bootstrap, and checked procedures
  for creating a web app from the ardor scaffold / wannier cell, adding
  a surface unit, and upgrading the pinned version. Use when writing or
  reviewing a Yew app, a function component, html! markup, or an SSR
  render. Trigger keywords: yew, function component, html!, ServerRenderer,
  SSR, hydration, wasm frontend.
metadata:
  origin_lane: rust-framework-templates-w2-yew-20261212
  content_label: sfw
---


# Yew — the project web-app contract

One job: Yew work in this project follows one shape — a framework-free
core crate holding the domain state, and a thin Yew surface crate that
renders it — and the procedures that keep that shape true are written
down here, so a scaffold instantiation, a component add, or a Yew
upgrade is a checked drill instead of rediscovered knowledge.

Authored 2026-12-12 by the Rust framework templates programme, W2 Yew
lane. Census of record: CENSUS.md row 11
(`~/workspace/rust-framework-templates-20261212/CENSUS.md`) — crate
`yew`, version 0.23.0, licence MIT OR Apache-2.0 (crates.io API,
quoted). Docs sources digested: https://yew.rs (getting-started and
server-side-rendering guides) and https://docs.rs/yew/0.23.0/yew/ (crate
root, `functional` module, `LocalServerRenderer`). Companion artefacts:
wannier cell `cells/rust/templates/yew/web-app`, boudoir link-record
id `fw-yew`, ardor scaffold `ardor/scaffolds/yew-web-app/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (0.23.0) API
  surface digest: core types/traits and entry points, the idiomatic
  bootstrap, the component/render model, the error model, the
  documented headless SSR test route, the full feature graph the
  scaffold's feature set is chosen against, and the core/surface
  split notes. Every claim cites its official docs page (URL +
  section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-yew-work-on/SKILL.md (~1867 est. tokens)
- references/docs-digest.md — 9298 bytes
- skill.yaml — 886 bytes

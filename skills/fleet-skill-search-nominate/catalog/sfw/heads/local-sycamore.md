---
name: dev-rust-sycamore-work-on
description: >-
  Work on Sycamore 0.9.4 web frontends in the project shape: a
  framework-free core crate holding the domain store, and a surface
  crate that alone pins sycamore at =0.9.4, owns the #[component]
  tree and view! markup, and is exercised headlessly through
  Sycamore's documented render_to_string SSR route in native tests
  (the web backend selects SSR on non-wasm targets). Covers the
  Reactivity v3 signal model, the component/render model, the
  feature graph (default features only), and checked procedures for
  creating a web app from the ardor scaffold / wannier cell, adding
  a surface unit, and upgrading the pinned version. Use when writing
  or reviewing a Sycamore app, a view! tree, a signal, or an SSR
  render. Trigger keywords: sycamore, view!, create_signal,
  render_to_string, SSR, web-app, fine-grained reactivity.
metadata:
  origin_lane: rust-framework-templates-w2-sycamore-20261212
  content_label: sfw
---


# Sycamore — the project web-app shape (core/surface, SSR-tested)

One job: every Sycamore surface in this project keeps the same shape
— domain logic in a framework-free core crate that never names
Sycamore, and all Sycamore contact (components, `view!`, signals,
render entry points) in one surface crate pinned to the census
version — so the core tests anywhere, the page renders headlessly
through SSR in plain `cargo test`, and a Sycamore upgrade is one
pinned-version event, never a treasure hunt.

Authored 2026-12-12 by the Rust framework templates programme, wave
W2 (the Sycamore lane; record:
`~/workspace/rust-framework-templates-20261212/W2-Sycamore-RECORD.md`).
Census of record: `~/workspace/rust-framework-templates-20261212/CENSUS.md`
row 12 — Sycamore, version of record **0.9.4**
(`"max_stable_version": "0.9.4"`, crates.io API), licence `"MIT"`.
Docs digested from official sources only (https://sycamore.dev,
https://docs.rs/sycamore/latest/sycamore/ at 0.9.4) into `references/docs-digest.md`.
Companion artefacts: wannier cell
`cells/rust/templates/sycamore/web-app` (wannier repo), boudoir
link-record id `fw-sycamore` (`catalogue/templates/fw-sycamore.json`),
ardor scaffold `ardor/scaffolds/sycamore-web-app/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (0.9.4) digest of
  the official Sycamore docs: core types and entry points, the
  Reactivity v3 signal model, the component/render model, the SSR
  headless test route, the error model, the full feature graph the
  scaffold's feature set is chosen against, the core/surface split
  notes, and digest-level pitfalls — every claim cited to its
  official page (URL + section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-sycamore-work-on/SKILL.md (~2414 est. tokens)
- references/docs-digest.md — 10423 bytes
- skill.yaml — 776 bytes

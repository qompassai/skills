---
name: dev-rust-dioxus-work-on
description: >-
  Work on Dioxus 0.7.10 web apps in the project shape: every Dioxus app
  follows the core/surface split — a framework-free core crate owning
  the domain logic and its typed errors, and a surface crate that
  alone depends on Dioxus, pins dioxus at =0.7.10 and dioxus-ssr at
  =0.7.10, declares the component tree with rsx!, takes core data in
  as component props, and is tested headlessly through the documented
  SSR route (VirtualDom + dioxus_ssr::render). Covers the component /
  render model, the signals state model, the CapturedError error
  model, the feature graph the scaffold's feature set is chosen
  against, the idiomatic bootstrap, and checked procedures for
  creating a web app from the ardor scaffold / wannier cell, adding a
  component, and upgrading the pinned version. Use when writing or
  reviewing a Dioxus app, rsx! components, VirtualDom rendering, or a
  Rust web frontend. Trigger keywords: dioxus, rsx, component,
  VirtualDom, use_signal, dioxus-ssr, SSR, web app, launch.
metadata:
  origin_lane: rust-framework-templates-w2-dioxus-20261212
  content_label: sfw
---


# Dioxus — web frontend apps (core/surface web-app)

One job: every Dioxus app in this project keeps the same shape —
domain logic in a framework-free core crate that never names Dioxus,
and all Dioxus contact (the `rsx!` component tree, props, hooks, the
VirtualDom lifecycle, the SSR render) in one surface crate pinned to
the census version — so the domain can be tested without a renderer,
the page can be tested headlessly through SSR without a browser or a
port, and a Dioxus upgrade is one pinned-version event, never a
treasure hunt.

Authored 2026-12-12 by the Rust framework templates programme, wave
W2 (the Dioxus lane; record:
`~/workspace/rust-framework-templates-20261212/W2-Dioxus-RECORD.md`).
Census of record: `~/workspace/rust-framework-templates-20261212/CENSUS.md`
row 10 — Dioxus, crate `dioxus`, version of record **0.7.10**
(`"max_stable_version": "0.7.10"`, crates.io API), licence
`"license": "MIT OR Apache-2.0"`. Docs digested from official sources
only (https://docs.rs/dioxus/latest/dioxus/ at 0.7.10, https://docs.rs/dioxus-ssr/latest/dioxus_ssr/ at
0.7.10, https://dioxuslabs.com/learn/0.7/) into
`references/docs-digest.md`. Companion artefacts: wannier cell
`cells/rust/templates/dioxus/web-app` (wannier repo), boudoir
link-record id `fw-dioxus` (`catalogue/templates/fw-dioxus.json`),
ardor scaffold `ardor/scaffolds/dioxus-web-app/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (0.7.10) digest of
  the official Dioxus docs: core types/traits and entry points, the
  idiomatic bootstrap, the component/render model, the error model,
  the documented headless test route (SSR via dioxus-ssr), the
  feature graph (which API surface is feature-gated), the
  core/surface split notes, companion versions of record, and
  digest-level pitfalls — every claim cited to its official page
  (URL + section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-dioxus-work-on/SKILL.md (~2620 est. tokens)
- references/docs-digest.md — 10914 bytes
- skill.yaml — 930 bytes

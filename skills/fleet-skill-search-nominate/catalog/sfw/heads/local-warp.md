---
name: dev-rust-warp-work-on
description: >-
  Work on Warp 0.4.4 web services in the project shape: every Warp
  surface follows the core/surface split — a framework-free core crate
  holding the domain logic (validated, bounded, in-memory), and a
  surface crate that alone depends on Warp, pins warp at =0.4.4 with
  the server and test features enabled, composes its routes as
  Filters, maps core errors to rejections/status codes at the
  boundary, and is exercised headlessly through warp::test (no server
  is started in tests). Covers the Filter composition model, the
  rejection error model, the idiomatic bootstrap on tokio, and the
  checked procedures for creating a web service from the ardor
  scaffold / wannier cell, adding a route, and upgrading the pinned
  version. Use when writing or reviewing a warp service, a Filter
  chain, a rejection handler, or a warp::test test. Trigger keywords:
  warp, Filter, rejection, warp::test, web service, hyper.
metadata:
  origin_lane: rust-framework-templates-w1-warp-20261212
  content_label: sfw
---


# Warp — composable web services (core/surface web-service)

One job: every Warp service in this project keeps the same shape —
domain logic in a framework-free core crate that never names Warp,
and all Warp contact (the filter tree, rejections, JSON DTOs, the
tokio runtime, `warp::serve`) in one surface crate pinned to the
census version — so the domain can be tested without HTTP, the HTTP
surface can be tested headlessly through `warp::test`, and a Warp
upgrade is one pinned-version event, never a treasure hunt.

Authored 2026-12-12 by the Rust framework templates programme, wave
W1 (the Warp lane; record:
`~/workspace/rust-framework-templates-20261212/W1-Warp-RECORD.md`).
Census of record: `~/workspace/rust-framework-templates-20261212/CENSUS.md`
row 7 — Warp, crate `warp`, version of record **0.4.4**
(`"max_stable_version": "0.4.4"`, crates.io API), licence `"MIT"`.
Docs digested from official sources only (https://docs.rs/warp/latest/warp/, the
warp project repo https://github.com/seanmonstar/warp) into
`references/docs-digest.md`. Companion artefacts: wannier cell
`cells/rust/templates/warp/web-service` (wannier repo), boudoir
link-record id `fw-warp` (`catalogue/templates/warp.json`), ardor
scaffold `ardor/scaffolds/warp-web-service/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (0.4.4) digest of
  the official Warp docs: the Filter model and composition, the
  idiomatic bootstrap, the routing/handler model, the rejection error
  model, the documented headless test route (`warp::test`), the
  feature-flag table (0.4.4 has no default features), and the
  core/surface split notes — every claim cited to its official page
  (URL + section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-warp-work-on/SKILL.md (~2707 est. tokens)
- references/docs-digest.md — 8973 bytes
- skill.yaml — 840 bytes

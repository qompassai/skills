---
name: dev-rust-salvo-work-on
description: >-
  Work on Salvo 1.3.0 web services in the project shape: every Salvo
  service follows the core/surface split — a framework-free core crate
  holding the domain state, validation, and bounds, and a surface
  crate that alone depends on Salvo, pins salvo at =1.3.0, owns the
  Router tree and the handlers, maps core outcomes to StatusErrors,
  and is exercised headlessly through salvo::test::TestClient. Covers
  the handler model (#[handler] functions and stateful Handler
  structs), routing with {param} and {id:num} wisps, the StatusError
  error model, the Tokio bootstrap, and checked procedures for
  creating a web service from the ardor scaffold / wannier cell,
  adding a surface unit, and upgrading the pinned version. Use when
  writing or reviewing a Salvo service, a Router, a #[handler]
  endpoint, or a web-service template. Trigger keywords: salvo,
  Router, #[handler], StatusError, TestClient, web service, hoop,
  Depot.
metadata:
  origin_lane: rust-framework-templates-w1-salvo-20261212
  content_label: sfw
---


# Salvo — web services in the core/surface shape

One job: every Salvo service in this project keeps the same shape —
domain logic in a framework-free core crate that never names Salvo,
and all Salvo contact (the Router tree, handlers, StatusError
mapping, the Tokio bootstrap, the listener) in one surface crate
pinned to the census version — so a service's rules can be tested
synchronously with no runtime, the HTTP surface can be tested
headlessly with no socket, and a Salvo upgrade is one pinned-version
event, never a treasure hunt.

Authored 2026-12-12 by the Rust framework templates programme, wave
W1 (the Salvo lane; record:
`~/workspace/rust-framework-templates-20261212/W1-Salvo-RECORD.md`).
Census of record: `~/workspace/rust-framework-templates-20261212/CENSUS.md`
row 6 — Salvo, version of record **1.3.0**
(`"max_stable_version": "1.3.0"`, crates.io API), licence
`"Apache-2.0"`. Docs digested from official sources only
(https://salvo.rs, https://docs.rs/salvo/latest/salvo/) into
`references/docs-digest.md`. Companion artefacts: wannier cell
`cells/rust/templates/salvo/web-service` (wannier repo), boudoir
link-record id `fw-salvo` (`catalogue/templates/salvo.json`), ardor
scaffold `ardor/scaffolds/salvo-web-service/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (1.3.0) digest of
  the official Salvo docs: core types and entry points, the
  idiomatic Tokio bootstrap, the routing/handler model, the
  StatusError error model, the documented headless test route
  (`salvo::test::TestClient`), the core/surface split notes, and
  digest-level pitfalls — every claim cited to its official page
  (URL + section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-salvo-work-on/SKILL.md (~2537 est. tokens)
- references/docs-digest.md — 8714 bytes
- skill.yaml — 874 bytes

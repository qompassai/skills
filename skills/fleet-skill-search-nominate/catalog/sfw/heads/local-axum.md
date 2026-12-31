---
name: dev-rust-axum-work-on
description: >-
  Work on Axum 0.8.9 web services in the project shape: every Axum
  service follows the core/surface split — a framework-free core crate
  owning the domain logic and its typed errors, and a surface crate
  that alone depends on Axum, pins axum at =0.8.9 and tokio at
  =1.54.2, builds the Router, maps core errors to responses through
  IntoResponse, shares state through the State extractor as
  Arc<Mutex<Core>>, and is tested headlessly through the documented
  tower oneshot route. Covers the Router/handler/extractor model, the
  Infallible error model, the idiomatic bootstrap, and checked
  procedures for creating a web service from the ardor scaffold /
  wannier cell, adding a route, and upgrading the pinned version. Use
  when writing or reviewing an Axum service, a Router, handlers or
  extractors, or a Rust web-service backend. Trigger keywords: axum,
  Router, handler, extractor, IntoResponse, web service, oneshot,
  tokio serve.
metadata:
  origin_lane: rust-framework-templates-w1-axum-20261212
  content_label: sfw
---


# Axum — backend web services (core/surface web-service)

One job: every Axum service in this project keeps the same shape —
domain logic in a framework-free core crate that never names Axum,
Tokio, or serde, and all Axum contact (the `Router`, extractors,
DTOs, the error-to-response mapping, the `#[tokio::main]` bootstrap)
in one surface crate pinned to the census version — so the domain can
be tested without HTTP, the HTTP surface can be tested headlessly
without a port, and an Axum upgrade is one pinned-version event,
never a treasure hunt.

Authored 2026-12-12 by the Rust framework templates programme, wave
W1 (the Axum lane; record:
`~/workspace/rust-framework-templates-20261212/W1-Axum-RECORD.md`).
Census of record: `~/workspace/rust-framework-templates-20261212/CENSUS.md`
row 2 — Axum, crate `axum`, version of record **0.8.9**
(`"max_stable_version": "0.8.9"`, crates.io API), licence
`"license": "MIT"`. Docs digested from official sources only
(https://docs.rs/axum/latest/axum/ at 0.8.9 — the crate root guide and the
`error_handling` module) into `references/docs-digest.md`. Companion
artefacts: wannier cell `cells/rust/templates/axum/web-service`
(wannier repo), boudoir link-record id `fw-axum`
(`catalogue/templates/axum.json`), ardor scaffold
`ardor/scaffolds/axum-web-service/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (0.8.9) digest of
  the official Axum docs: core types/traits and entry points, the
  idiomatic bootstrap, the routing/handler model, the `Infallible`
  error model, the documented headless (oneshot) test route, feature
  flags, the core/surface split notes, companion versions of record,
  and digest-level pitfalls — every claim cited to its official page
  (URL + section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-axum-work-on/SKILL.md (~2655 est. tokens)
- references/docs-digest.md — 10027 bytes
- skill.yaml — 932 bytes

---
name: dev-rust-actix-work-on
description: >-
  Work on Actix Web 4.23.0 services in the project shape: every Actix
  service follows the core/surface split — a framework-free core crate
  holding the domain service (validation, storage, invariants), and a
  surface crate that alone depends on actix-web, pins it at =4.23.0,
  owns the App, routing, extractors, shared-state registration, and
  the ResponseError mapping, and is exercised headlessly through
  actix_web::test. Covers the handler/extractor model, the idiomatic
  bootstrap, the error model, the documented headless test route, and
  the checked procedures for creating a web service from the ardor
  scaffold / wannier cell, adding a surface unit, and upgrading the
  pinned version. Use when writing or reviewing an actix-web service,
  an App, a handler, or web extractors. Trigger keywords: actix,
  actix-web, web service, HttpServer, App, handler, extractor,
  Responder, ResponseError, init_service.
metadata:
  origin_lane: rust-framework-templates-w1-actix-20261212
  content_label: sfw
---


# Actix — the project web-service shape (core/surface)

One job: every Actix service in this project keeps the same shape —
domain logic in a framework-free core crate that never names actix,
and all actix contact (the `App`, handlers, extractors, `web::Data`
state, `ResponseError` mapping, the `HttpServer` bootstrap) in one
surface crate pinned to the census version — so the domain can be
tested without a framework, a surface can be re-cut against another
framework, and an actix-web upgrade is one pinned-version event,
never a treasure hunt.

Authored 2026-12-12 by the Rust framework templates programme, wave
W1 (the Actix lane; record:
`~/workspace/rust-framework-templates-20261212/W1-Actix-RECORD.md`).
Census of record:
`~/workspace/rust-framework-templates-20261212/CENSUS.md` row 3 —
Actix, crate of record **actix-web**, version of record **4.23.0**
(`"max_stable_version": "4.23.0"`, crates.io API), licence
`"MIT OR Apache-2.0"`. Crate-name divergence of record: the skill is
`dev-rust-actix-work-on` and the framework is Actix, but the web framework's
crate is `actix-web` — the `actix` crate is the separate actor
framework, a different line; never pin `actix` when you mean the web
framework. Docs digested from official sources only (https://actix.rs
+ https://docs.rs/actix-web/4.23.0/actix_web/) into
`references/docs-digest.md`. Companion artefacts: wannier cell
`cells/rust/templates/actix/web-service` (wannier repo), boudoir
link-record id `fw-actix` (`catalogue/templates/actix.json`), ardor
scaffold `ardor/scaffolds/actix-web-service/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (4.23.0) digest of
  the official Actix docs: core types/traits and entry points, the
  idiomatic bootstrap, the routing/handler model, extractors, the
  error model, the documented headless test route
  (`actix_web::test`), companion-crate pins, the core/surface split
  notes, and digest-level pitfalls — every claim cited to its
  official page (URL + section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-actix-work-on/SKILL.md (~2715 est. tokens)
- references/docs-digest.md — 10969 bytes
- skill.yaml — 848 bytes

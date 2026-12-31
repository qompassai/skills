---
name: dev-rust-poem-work-on
description: >-
  Work on Poem 3.1.12 web services in the project shape: every Poem
  surface follows the core/surface split — a framework-free core crate
  (domain model, validated in-memory store, typed errors, serde DTOs)
  and a surface crate that alone depends on Poem, pins poem at
  =3.1.12, assembles one Route table, shares state through
  Data + EndpointExt::data, maps core errors to HTTP statuses at the
  handler boundary, and exercises its routes headlessly through
  poem::test::TestClient (feature "test"). Covers the handler /
  extractor / routing model, the error model, the documented test
  route, and the checked procedures for creating a web service from
  the ardor scaffold / wannier cell, adding a surface unit, and
  upgrading the pinned version. Use when writing or reviewing a Poem
  service, a #[handler] function, a Route table, or a Rust web-service
  backend. Trigger keywords: poem, #[handler], Route, TestClient,
  extractor, web-service, poem-web-service.
metadata:
  origin_lane: rust-framework-templates-w1-poem-20261212
  content_label: sfw
---


# Poem — web services in the core/surface shape

One job: every Poem service in this project keeps the same shape —
domain logic in a framework-free core crate that never names Poem,
and all Poem contact (handlers, extractors, the Route table, state
sharing, status mapping, the server entry point) in one surface crate
pinned to the census version — so the domain can be tested without
HTTP, the HTTP face can be tested without a port, and a Poem upgrade
is one pinned-version event, never a treasure hunt.

Authored 2026-12-12 by the Rust framework templates programme, wave
W1 (the Poem lane; record:
`~/workspace/rust-framework-templates-20261212/W1-Poem-RECORD.md`).
Census of record: `~/workspace/rust-framework-templates-20261212/CENSUS.md`
row 5 — Poem, version of record **3.1.12**
(`"max_stable_version": "3.1.12"`, crates.io API), licence
`"MIT OR Apache-2.0"`; census WATCH of record: the 3.1.12 stable is
dated 2025-07-28, and the project repo (github.com/poem-web/poem,
read 2026-12-12) is active and preparing a Poem 4 family — a watch,
not a skip (digest §0). Docs digested from official sources only
(https://docs.rs/poem/latest/poem/ + the project repo) into
`references/docs-digest.md`. Companion artefacts: wannier cell
`cells/rust/templates/poem/web-service` (wannier repo), boudoir
link-record id `fw-poem` (`catalogue/templates/poem.json`), ardor
scaffold `ardor/scaffolds/poem-web-service/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (3.1.12) digest of
  the official Poem docs: core types/traits and entry points, the
  idiomatic bootstrap, the routing/handler model, extractors and
  shared state, the error model, the feature table, the documented
  headless test route (TestClient), the core/surface split notes, the
  companion pins, and digest-level pitfalls — every claim cited to
  its official page (URL + section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-poem-work-on/SKILL.md (~2700 est. tokens)
- references/docs-digest.md — 9363 bytes
- skill.yaml — 877 bytes

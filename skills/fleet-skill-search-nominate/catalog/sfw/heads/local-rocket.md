---
name: dev-rust-rocket-work-on
description: >-
  Work on Rocket 0.5.4 web services in the project shape: a
  framework-free core crate holding the domain service and its typed
  errors, and a surface crate that alone depends on Rocket, pins
  rocket at =0.5.4, owns the Rocket builder, managed state, route
  handlers, guards, and responder mapping, and is exercised headlessly
  through Rocket's documented local client (rocket::local::blocking).
  Covers core types and entry points, the idiomatic bootstrap, the
  routing/handler and forwarding model, managed State, the
  Responder/Option/Result error model and catchers, and the checked
  procedures for creating a web service from the ardor scaffold /
  wannier cell, adding a surface unit, and upgrading the pinned
  version. Use when writing or reviewing a Rocket service, route
  handlers, request guards, or a Rocket scaffold. Trigger keywords:
  rocket, rocket.rs, routes!, launch, FromRequest, Responder, managed
  state, local client, web service.
metadata:
  origin_lane: rust-framework-templates-w1-rocket-20261212
  content_label: sfw
---


# Rocket — typed web services (core/surface web service)

One job: every Rocket service in this project keeps the same shape —
domain logic in a framework-free core crate that never names Rocket,
and all Rocket contact (the builder, `.manage(...)`, route attributes,
guards, responders) in one surface crate pinned to the census
version — so the domain can be tested without a server, the surface
can be exercised headlessly through the local client, and a Rocket
upgrade is one pinned-version event, never a treasure hunt.

Authored 2026-12-12 by the Rust framework templates programme, wave
W1 (the Rocket lane; record:
`~/workspace/rust-framework-templates-20261212/W1-Rocket-RECORD.md`).
Census of record: `~/workspace/rust-framework-templates-20261212/CENSUS.md`
row 4 — Rocket, crate `rocket`, version of record **0.5.4**
(`"max_stable_version": "0.5.4"`, crates.io API), licence
`"MIT OR Apache-2.0"`. Docs digested from official sources only
(https://rocket.rs/guide/v0.5/, https://docs.rs/rocket/0.5.4/rocket/)
into `references/docs-digest.md`. Companion artefacts: wannier cell
`cells/rust/templates/rocket/web-service` (wannier repo), boudoir
link-record id `fw-rocket` (`catalogue/templates/rocket.json`), ardor
scaffold `ardor/scaffolds/rocket-web-service/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (0.5.4) digest of
  the official Rocket docs: core types/traits and entry points, the
  idiomatic bootstrap, the routing/handler and forwarding model,
  managed state, the Responder/Option/Result error model, the
  documented headless local-client test route, the core/surface split
  notes, and digest-level pitfalls — every claim cited to its official
  page (URL + section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-rocket-work-on/SKILL.md (~2309 est. tokens)
- references/docs-digest.md — 7443 bytes
- skill.yaml — 829 bytes

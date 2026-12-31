---
name: dev-rust-loco-work-on
description: >-
  Loco (loco-rs) 1.4.0 web services in the project shape: a framework-free core
  crate holding the domain service, and a surface crate that alone depends on
  Loco, pinned loco-rs = "=1.4.0" with default features off (DB-free services
  select cli + cache_inmem; testing in dev-dependencies), with a Hooks impl
  booting via the no-DB create_app, controllers assembled as Routes and
  mounted through AppRoutes::with_default_routes, config/<env>.yaml per
  environment, a cli::main binary, and headless request tests via
  loco_rs::testing::request with #[serial]. Covers the Hooks trait,
  Routes/AppRoutes model, Error status mapping, feature discipline, and
  procedures for creating a service from the ardor scaffold / wannier cell,
  adding a controller, and upgrading the pinned version. Use when
  writing/reviewing a Loco app, a Hooks impl, a Loco controller, or a loco-rs
  dependency. Trigger keywords: loco, loco-rs, Hooks, AppRoutes, Routes,
  create_app, boot_test, testing::request, cargo loco, web service.
metadata:
  origin_lane: rust-framework-templates-w1-loco-20261212
  content_label: sfw
---


# Loco — Rails-shaped web services (core/surface web-service)

One job: every Loco service in this project keeps the same shape — the
domain service in a framework-free core crate that never names Loco,
and all Loco contact (the `Hooks` impl, controllers, config YAML, the
CLI binary, request tests) in one surface crate pinned to the census
version — so the domain can be tested without a framework, the HTTP
surface can be exercised headlessly through Loco's own testing route,
and a Loco upgrade is one pinned-version event, never a treasure hunt.

Authored 2026-12-12 by the Rust framework templates programme, wave
W1 (the Loco lane; record:
`~/workspace/rust-framework-templates-20261212/W1-Loco-RECORD.md`).
Census of record: `~/workspace/rust-framework-templates-20261212/CENSUS.md`
row 8 — Loco, crate of record `loco-rs`, version of record **1.4.0**
(`"max_stable_version": "1.4.0"`, crates.io API), licence
`"Apache-2.0"`. Docs digested from official sources only
(https://loco.rs/, https://docs.rs/loco-rs/latest/loco_rs/) into
`references/docs-digest.md`. Companion artefacts: wannier cell
`cells/rust/templates/loco/web-service` (wannier repo), boudoir
link-record id `fw-loco` (`catalogue/templates/loco.json`), ardor
scaffold `ardor/scaffolds/loco-web-service/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (1.4.0) digest of
  the official Loco docs: what Loco is and its generated-app shape,
  the `Hooks` trait and the no-DB `create_app` bootstrap, the
  `Routes`/`AppRoutes` controller model, the `Error` status mapping,
  configuration/environments, the documented headless request-test
  route, the 1.4.0 feature graph, the core/surface split notes, and
  the companion-crate pins — every claim cited to its official page
  (URL + section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-loco-work-on/SKILL.md (~3146 est. tokens)
- references/docs-digest.md — 11478 bytes
- skill.yaml — 1057 bytes

---
name: dev-rust-gpui-work-on
description: >-
  Work on GPUI 0.3.0 desktop apps in the project dual-surface
  shape: a framework-free core crate holding the domain logic,
  and TWO surface crates over it — a GPUI surface that alone pins
  gpui/gpui_platform at =0.3.0 and owns the root view, and a
  ratatui TUI surface with the same factored operations over the
  same core — both exercised headlessly (GPUI through the
  TestAppContext route, the TUI through ratatui's TestBackend)
  and held to a parity battery. Covers the entity/context model,
  the gpui_platform bootstrap, the div builder and listener
  discipline, the feature graph, and checked procedures for
  creating a dual-surface app from the ardor scaffold / wannier
  cell, adding a surface unit to both surfaces, and upgrading
  the pinned version. Use when writing or reviewing a GPUI app,
  a root view, an Entity, a Render impl, or a dual-surface
  template. Trigger keywords: gpui, gpui_platform, Entity,
  TestAppContext, VisualTestContext, Render, dual-surface,
  dual-app, parity.
metadata:
  origin_lane: gpui-template-verifier-20261215
  content_label: sfw
license: Apache-2.0
---


# GPUI — the project dual-surface shape (core + GPUI + TUI, parity-gated)

One job: every GPUI surface in this project keeps the same shape —
domain logic in a framework-free core crate that never names GPUI,
and framework contact in surface crates pinned to the census
version: a GPUI desktop surface (root view, listeners, platform
bootstrap) and, beside it, a full ratatui TUI surface exposing the
**same factored operations over the same core** — so the core
tests anywhere, both surfaces test headlessly, the parity battery
proves they are one application in two presentations, and a GPUI
upgrade is one pinned-version event, never a treasure hunt.

Authored 2026-12-15 by the GPUI template + verifier lane (record:
`~/workspace/gpui-template-verifier-20261215/RECORD.md`). Census
of record: GPUI, version of record **0.3.0** (crates.io API:
`"max_stable_version": "0.3.0"`, published 2026-12-09), licence
**Apache-2.0** (crates.io version object; repo `LICENSE-APACHE`).
Source: `zed-industries/gpui` (https://github.com/zed-industries/gpui)
— GPUI split out of the Zed monorepo into that repo on
2026-12-09. Attribution: GPUI is a project of Zed Industries.
Adaptation basis: **project-original** — the template, this skill,
and the digest are project-authored; GPUI itself is consumed only
as a pinned dependency, no GPUI code is copied. Docs digested
from official sources only (https://gpui.rs/docs/ and its concept
pages, https://docs.rs/gpui/latest/gpui/ at 0.3.0, the gpui repo) into
`references/docs-digest.md`. Companion artefacts: wannier cell
`cells/rust/templates/gpui/dual-app` (wannier repo), boudoir
link-record id `fw-gpui` (the `fw-gpui.json` file in the
boudoir catalogue's templates directory), ardor scaffold
`gpui-dual-app` (in the ardor repo's scaffolds directory). Sibling skills:
`dev-rust-ratatui-work-on` (the TUI surface's own discipline), `dev-rust-egui-work-on`
and `dev-rust-slint-work-on` (single-surface framework shapes this one
generalises).

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (0.3.0)
  digest of the official GPUI docs: the two-crate split, the
  `gpui_platform::application()` bootstrap, core types
  (App / Context / Entity / Window), the div builder and
  listener discipline, the documented headless test route
  (TestAppContext + VisualTestContext), the Linux platform
  facts, the core/surface split notes, and the named gaps
  (no media element; Android third-party) — every claim cited
  to its official page.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-gpui-work-on/SKILL.md (~3773 est. tokens)
- references/docs-digest.md — 7839 bytes
- skill.yaml — 943 bytes

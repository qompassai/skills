---
name: dev-rust-tauri-work-on
description: >-
  Tauri 2.13.1 desktop apps in the project shape: a framework-free core crate
  owning domain logic/typed errors, and a surface crate that alone depends on
  Tauri, pins tauri at =2.13.1 and tauri-build at =2.8.1, follows the
  documented src-tauri app shape (build.rs, tauri.conf.json, capabilities/),
  exposes the core through #[tauri::command] handlers over managed state, and
  is tested headlessly through the tauri::test mock-runtime route. Covers the
  command/IPC model, managed-state model, command error model, the feature
  graph the scaffold's feature set is chosen against, the idiomatic bootstrap,
  and procedures for creating a desktop app from the ardor scaffold / wannier
  cell, adding a command, and upgrading the pinned version. Use when
  writing/reviewing a Tauri app, tauri commands, tauri.conf.json,
  capabilities, or a Rust desktop frontend/backend. Trigger keywords: tauri,
  command, invoke, generate_handler, generate_context, capabilities,
  MockRuntime, tauri::test, desktop app, src-tauri.
metadata:
  origin_lane: rust-framework-templates-w3-tauri-20261213
  content_label: sfw
---


# Tauri — native/desktop apps (core/surface desktop-app)

One job: every Tauri app in this project keeps the same shape —
domain logic in a framework-free core crate that never names
Tauri, and all Tauri contact (the `Builder`, `generate_context!`,
the `#[tauri::command]` handlers, managed state, the config and
capabilities) in one surface crate pinned to the census version —
so the domain can be tested without a WebView, the app surface
can be tested headlessly through the mock runtime without a
window or a display server, and a Tauri upgrade is one
pinned-version event, never a treasure hunt.

Authored 2026-12-13 by the Rust framework templates programme,
wave W3 (the Tauri lane; record:
`~/workspace/rust-framework-templates-20261212/W3-Tauri-RECORD.md`).
Census of record: `~/workspace/rust-framework-templates-20261212/CENSUS.md`
row 13 — Tauri, crate `tauri`, version of record **2.13.1**
(`"max_stable_version": "2.13.1"`, crates.io API), licence
`"license": "Apache-2.0 OR MIT"`. Docs digested from official
sources only (https://docs.rs/tauri/latest/tauri/ at 2.13.1, https://tauri.app/)
into `references/docs-digest.md`. Companion artefacts: wannier
cell `cells/rust/templates/tauri/desktop-app` (wannier repo),
boudoir link-record id `fw-tauri`
(`catalogue/templates/fw-tauri.json`), ardor scaffold
`ardor/scaffolds/tauri-desktop-app/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (2.13.1)
  digest of the official Tauri docs: core types/traits and entry
  points, the idiomatic bootstrap and app shape, the command/IPC
  model, the error model, the documented headless test route
  (`tauri::test` mock runtime), the feature graph (which API
  surface is feature-gated), the Linux prerequisite set, the
  capabilities system, companion versions of record, and
  digest-level pitfalls — every claim cited to its official page
  (URL + section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-tauri-work-on/SKILL.md (~3482 est. tokens)
- references/docs-digest.md — 16721 bytes
- skill.yaml — 1031 bytes

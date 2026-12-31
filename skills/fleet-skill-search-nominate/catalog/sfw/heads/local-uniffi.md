---
name: dev-rust-uniffi-work-on
description: >-
  Work on UniFFI 0.33.0 bindings in the project shape: a framework-free
  core crate holding the domain store, and a surface crate that alone
  pins uniffi at =0.33.0, owns the proc-macro FFI surface
  (setup_scaffolding!, #[uniffi::export], Record/Error/Object derives),
  builds as a cdylib, and generates foreign-language bindings with the
  documented uniffi-bindgen library-mode route (Python is the language
  of record). Covers the proc-macro model, the feature graph (default
  features + cli only for bindgen), the error model, and checked
  procedures for creating a bindings crate from the ardor scaffold /
  wannier cell, adding an exported unit, and upgrading the pinned
  version. Use when writing or reviewing a UniFFI surface, an exported
  function/object, or a generated binding. Trigger keywords: uniffi,
  setup_scaffolding, uniffi::export, uniffi-bindgen, FFI bindings,
  cdylib, bindings.
metadata:
  origin_lane: rust-framework-templates-w3-uniffi-20261213
  content_label: sfw
---


# UniFFI — the project bindings shape (core/surface, proc-macro route)

One job: every UniFFI surface in this project keeps the same shape —
domain logic in a framework-free core crate that never names UniFFI,
and all UniFFI contact (scaffolding macro, export attributes, derives,
cdylib, bindgen binary) in one surface crate pinned to the census
version — so the core tests anywhere, the exported API is exercised
headlessly by plain Rust tests, the generated binding is a checked
build artefact, and a UniFFI upgrade is one pinned-version event,
never a treasure hunt.

Authored 2026-12-13 by the Rust framework templates programme, wave
W3 (the UniFFI lane; record:
`~/workspace/rust-framework-templates-20261212/W3-UniFFI-RECORD.md`).
Census of record: `~/workspace/rust-framework-templates-20261212/CENSUS.md`
row 18 — UniFFI, crate `uniffi`, version of record **0.33.0**
(`"max_stable_version": "0.33.0"`, crates.io API), licence `"MPL-2.0"`
— project posture (coordinator ruling of record): **dependency-only**;
the scaffold depends on the published crate, no UniFFI source is
copied or vendored into any project tree. Docs digested from official
sources only (https://mozilla.github.io/uniffi-rs,
https://docs.rs/uniffi/latest/uniffi/ at 0.33.0) into `references/docs-digest.md`.
Companion artefacts: wannier cell
`cells/rust/templates/uniffi/bindings` (wannier repo), boudoir
link-record id `fw-uniffi` (`catalogue/templates/fw-uniffi.json`),
ardor scaffold `ardor/scaffolds/uniffi-bindings/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (0.33.0) digest of
  the official UniFFI docs: core types/traits and entry points, the
  proc-macro model, the Record/Error models, the bootstrap and
  bindgen routes, the headless test route, the full feature graph the
  scaffold's feature set is chosen against, the core/surface split
  notes, and digest-level pitfalls — every claim cited to its
  official page (URL + section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-uniffi-work-on/SKILL.md (~2939 est. tokens)
- references/docs-digest.md — 9360 bytes
- skill.yaml — 899 bytes

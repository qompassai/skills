---
name: dev-rust-rtic-work-on
description: >-
  Work on RTIC 2.4.0 embedded applications in the project shape: a
  framework-free, no_std core crate holding the domain store, and a
  surface crate that alone pins rtic at =2.4.0 (thumbv7-backend),
  owns the #[rtic::app] module for the book's lm3s6965 device class,
  and shares the core store as an RTIC resource between
  producer/consumer tasks using the documented .lock() pattern.
  Covers the core types and entry points (app, shared/local
  resources, Mutex, pend, spawn), the SRP model, the error model,
  the full feature graph (one backend feature, none by default),
  and checked procedures for creating an embedded app from the
  ardor scaffold / wannier cell, adding a task, and upgrading the
  pinned version. Use when writing or reviewing an RTIC app, a
  #[task], a shared resource, or an embedded build gate. Trigger
  keywords: rtic, #[rtic::app], SRP, shared resource, Mutex lock,
  dispatcher, lm3s6965, thumbv7m-none-eabi, embedded-task.
metadata:
  origin_lane: rust-framework-templates-w4-rtic-20261213
  content_label: sfw
---


# RTIC — the project embedded-task shape (core/surface, target-gated)

One job: every RTIC surface in this project keeps the same shape
— domain logic in a framework-free, `#![no_std]` core crate that
never names RTIC, and all RTIC contact (the `#[rtic::app]` module,
resource declarations, tasks, `.lock()` calls, device/backend
selection, linker plumbing) in one surface crate pinned to the
census version — so the core tests on any host, the surface's task
logic is host-testable, the app itself is compile-gated for its
embedded target and runtime-tested by the book's documented QEMU
route, and an RTIC upgrade is one pinned-version event, never a
treasure hunt.

Authored 2026-12-13 by the Rust framework templates programme, wave
W4 (the RTIC lane; record:
`~/workspace/rust-framework-templates-20261212/W4-Rtic-RECORD.md`).
Census of record: `~/workspace/rust-framework-templates-20261212/CENSUS.md`
row 25 — RTIC, version of record **2.4.0**
(`"max_stable_version": "2.4.0"`, crates.io API), licence
`"MIT OR Apache-2.0"`. Docs digested from official sources only
(https://rtic.rs — the RTIC book, https://docs.rs/rtic/latest/rtic/ at 2.4.0)
into `references/docs-digest.md`. Companion artefacts: wannier cell
`cells/rust/templates/rtic/embedded-task` (wannier repo), boudoir
link-record id `fw-rtic` (`catalogue/templates/fw-rtic.json`),
ardor scaffold `ardor/scaffolds/rtic-embedded-task/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (2.4.0) digest
  of the official RTIC docs: what RTIC/SRP is, core types and
  entry points, the idiomatic bootstrap/app shape, the task model,
  the error model, the documented headless test route (QEMU on the
  book's lm3s6965 device), the full feature graph the scaffold's
  feature set is chosen against, companion-crate records, the
  core/surface split notes, and digest-level pitfalls — every
  claim cited to its official page (URL + section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-rtic-work-on/SKILL.md (~2778 est. tokens)
- references/docs-digest.md — 11731 bytes
- skill.yaml — 865 bytes

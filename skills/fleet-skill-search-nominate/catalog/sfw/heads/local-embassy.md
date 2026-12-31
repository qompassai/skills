---
name: dev-rust-embassy-work-on
description: >-
  Work on Embassy embedded-task apps, project shape: framework-free
  core crate (domain store) + surface crate alone pinning
  embassy-executor =0.10.0 (host route: platform-std +
  executor-thread), owning Executor bootstrap and #[task]
  producer/consumer pair over embassy-sync statics (Mutex + Signal,
  pin =0.9.0) with embassy-time pacing (pin =0.5.2, std driver),
  exercised headlessly by running real executor on a std thread,
  asserting on consumer's report over mpsc bridge. Covers
  executor/platform model (exactly one platform; no arch-std feature
  in 0.10.0), task/Spawner model, feature graph, checked procedures
  for creating an embedded-task app from ardor scaffold / wannier
  cell, adding a task, upgrading pinned crate set. Use:
  writing/reviewing an Embassy app, embassy-executor Executor, #[task]
  function, or embassy-sync / embassy-time surface. Trigger keywords:
  embassy, embassy-executor, embassy-sync, embassy-time, Executor,
  Spawner, task macro, platform-std, embedded, embedded-task.
metadata:
  origin_lane: rust-framework-templates-w4-embassy-20261213
  content_label: sfw
---


# Embassy — the project embedded-task shape (core/surface, host-tested)

One job: every Embassy surface in this project keeps the same shape —
domain logic in a framework-free core crate that never names Embassy,
and all Embassy contact (the `Executor` bootstrap, the `#[task]`
functions, the `embassy-sync` statics, the `embassy-time` pacing) in
one surface crate pinned to the census crate set — so the core tests
anywhere, the tasks run headlessly on the host through the real
executor's std platform in plain `cargo test`, and an Embassy upgrade
is one pinned-set event, never a treasure hunt.

Authored 2026-12-13 by the Rust framework templates programme, wave
W4 (the Embassy lane; record:
`~/workspace/rust-framework-templates-20261212/W4-Embassy-RECORD.md`).
Census of record: `~/workspace/rust-framework-templates-20261212/CENSUS.md`
row 24 — Embassy, crate of record `embassy-executor`, version of
record **0.10.0** (`"max_stable_version": "0.10.0"`, crates.io API),
licence `"MIT OR Apache-2.0"`. Docs digested from official sources
only (https://docs.embassy.dev/embassy-executor/0.10.0/cortex-m/index.html,
https://docs.rs/embassy-executor/latest/embassy_executor/ at 0.10.0, https://docs.rs/embassy-sync/latest/embassy_sync/
at 0.9.0, https://docs.rs/embassy-time/latest/embassy_time/ at 0.5.2) into
`references/docs-digest.md`. Companion artefacts: wannier cell
`cells/rust/templates/embassy/embedded-task` (wannier repo), boudoir
link-record id `fw-embassy` (`catalogue/templates/fw-embassy.json`),
ardor scaffold `ardor/scaffolds/embassy-embedded-task/`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (executor 0.10.0,
  sync 0.9.0, time 0.5.2) digest of the official Embassy docs: core
  types and entry points (Executor, Spawner, #[task], #[main]), the
  platform model, the idiomatic bootstrap, the error model, the
  documented headless (host) test route, the full feature graphs the
  scaffold's feature sets are chosen against (incl. the absence of
  any `arch-std` flag in 0.10.0), the core/surface split notes, and
  digest-level pitfalls — every claim cited to its official page
  (URL + section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-embassy-work-on/SKILL.md (~2835 est. tokens)
- references/docs-digest.md — 11342 bytes
- skill.yaml — 1047 bytes

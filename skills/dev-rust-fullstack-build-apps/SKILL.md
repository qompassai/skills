---
name: dev-rust-fullstack-build-apps
description: >-
  Build a full-stack Rust application end to end in the estate shape:
  choose the framework surface, then wire API, frontend, data layer,
  and tests as one route from day one. Composes the estate framework
  work-on skills (axum, actix, rocket, poem, salvo, warp; leptos,
  dioxus, yew, sycamore; iced, egui, gpui, relm4, slint, tauri; loco)
  with dev-rust-frameworks-choose, dev-rust-testing-write-tests, and
  dev-rust-tdd-drive-development. Use when starting or extending a
  Rust service, web app, desktop app, or full-stack product that
  needs more than one layer. Trigger keywords: full-stack Rust, new
  Rust app, Rust web service, API plus frontend, axum app, tauri app,
  loco app, scaffold Rust project.
license: MIT
compatibility: >-
  Requires cargo/rustc and the estate framework work-on skills for the chosen surface (server, frontend, data layer). Runs on Linux first; scaffold and test gates run under the primo heavy broker where named.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# Rust full-stack — one route from API to frontend

One job: deliver a Rust application whose layers agree — the API
contract, the frontend that calls it, the data layer under it, and
the tests that prove all three — built in the estate idiom, not as
four separate projects glued together at the end.

This is a capstone. It does not restate framework detail: each
framework's own work-on skill owns its idiom, versions, and
headless test route. This skill owns the route between them.

## Procedure

1. **Choose the surface first.** Run `dev-rust-frameworks-choose`:
   state the job, walk its decision table in order, and land on
   exactly one primary framework skill. Record the choice and the
   criteria that made it. If the request or existing code already
   names the framework, skip the chooser and go straight to that
   member skill. Typical landings: API/service — `dev-rust-axum-work-on`
   (also actix, rocket, poem, salvo, warp); batteries-included web —
   `dev-rust-loco-work-on`; browser frontend — `dev-rust-leptos-work-on`
   (also dioxus, yew, sycamore); desktop — `dev-rust-tauri-work-on`
   (also iced, egui, gpui, relm4, slint).
2. **Fix the project shape.** One Cargo workspace, edition 2024,
   shared values in `[workspace.package]`, crates inheriting with
   `*.workspace = true`. Default crates: a core/domain crate (no
   framework dependency, typed errors, bounded work), an API crate
   (the chosen web framework over the domain), a data crate, and —
   for full-stack web — the frontend crate. Keep the domain free of
   HTTP, SQL, and UI types so it is testable without any of them.
3. **Contract before code.** Write the API contract down first:
   routes, request/response types (shared types live in the domain
   or a contract crate both sides use), status codes, and the typed
   error variants each failure maps to. Frontend and API are built
   against this contract, never against each other's internals.
4. **Data layer.** Migrations owned by the data crate, applied in
   order, reversible where the tool allows. Queries live behind a
   repository-shaped boundary in the data crate; the domain sees
   its own types, not rows. Configuration comes from the
   environment with typed parsing and a failure at startup on a
   missing or malformed value — never a silent default for a
   secret or a connection string.
5. **Build test-first, layer by layer.** Follow
   `dev-rust-tdd-drive-development` inside each crate and
   `dev-rust-testing-write-tests` for suite shape: unit tests in
   `#[cfg(test)]` modules, integration tests under `tests/`
   against the public surface only, API tests that drive the real
   router against a test database, frontend tests through the
   member skill's headless route. Every suite is half validation,
   half adversarial — bad input, missing rows, duplicate submits,
   oversized payloads, and dependency failure paths are tests,
   not surprises.
6. **Wire the frontend last, against the running contract.**
   Frontend state comes from the API contract types; errors are
   rendered from the typed error mapping, not parsed out of
   message strings. No second, hand-copied copy of a contract type.
7. **Close with the gate.** All gate commands below pass, the
   framework choice and its criteria are recorded, and any layer
   not built is named as a residual rather than implied done.

## Estate idiom

- Tiger Style throughout (`dev-rust-tiger-style-apply-tiger-style`):
  explicit contracts, bounded work (every list, queue, payload,
  and retry has a named limit), typed errors, no hidden behaviour.
- Async on tokio where the member skill uses it
  (`dev-rust-tokio-apply-async-patterns`); blocking work never
  runs on async worker threads.
- Secrets are never logged, never committed, and wiped on drop
  where they are long-lived in memory.
- No new framework, ORM, or frontend stack outside the composed
  set without naming why the composed set cannot do the job.

## Dynamic tool loading

Default surface: cargo, the chosen framework's work-on skill, and
the testing/TDD skills. Load the data tooling (migration CLI, the
database client) only when the data layer is in scope; load a
second framework skill only when the app genuinely has a second
surface (for example a tauri shell around a leptos frontend), and
name both in the record.

## Gate

Run on hatch directly, or on primo under the heavy broker
(cargo/test class, declared peak 12 GiB):

- `cargo build --locked --workspace` — exits 0.
- `cargo test --locked --workspace` — all suites pass, counts
  reported from the run output.
- `cargo clippy --locked --workspace -- -D warnings` — clean.
- `cargo fmt --check` — clean.
- The member framework skill's own headless test route — passes.

A gate that was not run is reported as not run, never as passed.

## Pitfalls

- **Layers built in isolation, integrated at the end** — contract
  drift is discovered when fixing it costs the most. Catch: the
  contract is written first and shared as types.
- **Framework types in the domain crate** — the domain becomes
  untestable and unportable. Catch: domain depends on nothing
  above it.
- **Tests wired last** — retrofitted tests ratify bugs. Catch:
  TDD per crate from the first behaviour.
- **A second copy of a contract type in the frontend** — the two
  copies drift silently. Catch: one shared contract crate.
- **Unbounded anything at the boundary** — request bodies, result
  sets, retries. Catch: a named limit and a test at it and past it.

## Outputs

- Artefact: the full-stack app change wired across API, frontend, data layer and tests in the estate shape, landed in the project tree the procedure names.
- Verification: the per-layer build/test output and the end-to-end route check named in the procedure; a change without that output on the record is not done.
- Failure output: the failing gate's log excerpt and the named pitfall or failure-catalogue entry it matches, reported before any retry.

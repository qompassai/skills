---
name: dev-rust-slint-work-on
description: >-
  Work on Slint 1.19.1 user interfaces in the project shape: Slint is the
  project's one game face, and every Slint surface follows the
  core/surface split — a framework-free deterministic core crate, and a
  surface crate that alone depends on Slint, pins slint and slint-build
  at =1.19.1, compiles its .slint window through build.rs, and binds
  core state to the generated component through properties (core to
  surface) and callbacks (surface to core). Covers the .slint language
  essentials, the generated-code Rust API, the build integration, the
  Royalty-free-2.0 licence duties, and the checked procedures for
  creating a game shell from the the engine scaffold / wannier cell, adding
  a surface unit, and upgrading the pinned version. Use when writing or
  reviewing a Slint UI, a .slint file, a build.rs using slint-build, or
  a game shell for lumen, or any project title. Trigger
  keywords: slint, .slint, slint-build, game shell, game face,
  include_modules, AboutSlint, royalty-free.
compatibility: >-
  Requires cargo/rustc on Linux; the surface crate alone pins slint and slint-build at =1.19.1 and compiles its .slint window through build.rs, with the Royalty-free-2.0 licence duties observed and core tests running headlessly.
metadata:
  domain: game-development
  language: rust
---

# Slint — the project game face (core/surface game shell)

One job: every Slint surface in this project keeps the same shape — game
logic in a framework-free core crate that never names Slint, and all
Slint contact (the `.slint` window, `build.rs`, generated code,
properties, callbacks, models) in one surface crate pinned to the
census version — so a UI can be re-skinned, a core can be tested
headlessly, and a Slint upgrade is one pinned-version event, never a
treasure hunt.

Authored 2026-12-12 by the Rust framework templates programme, phase P1
(the Slint exemplar pass; record:
`records/`). Census of
record: `records/` row 1
— Slint, version  **1.19.1** (`"max_stable_version": "1.19.1"`,
crates.io API), licence `"GPL-3.0-only OR
LicenseRef-Slint-Royalty-free-2.0 OR LicenseRef-Slint-Software-3.0"`;
coordinator ruling : the project relies on
**LicenseRef-Slint-Royalty-free-2.0**. Docs digested from official
sources only (https://docs.slint.dev/latest/docs/slint/, https://docs.slint.dev/latest/docs/rust/slint/,
docs.rs) into `references/docs-digest.md`. Companion artefacts: wannier
cell `cells/rust/templates/slint/game-shell` (wannier repo)
link-record id `fw-slint` (`catalogue/templates/slint.json`)
scaffold `~/app`.

## References index

Load this body first; open references on demand.

- `references/docs-digest.md` — the version-pinned (1.19.1) digest of
  the official Slint docs: the `.slint` language essentials, the Rust
  API surface (generated code, callbacks, properties, models), the
  `slint-build` build integration, the core/surface split notes, the
  licence position (what Royalty-free-2.0 requires), and digest-level
  pitfalls — every claim cited to its official page (URL + section).

## The shape 

- **Pins:** `slint = "=1.19.1"` and `slint-build = "=1.19.1"` in the
  surface crate only (exact-requirement pin discipline, following
  its `rmcp = "=3.8.0"` precedent). Edition 2024 in every crate;
  `license = "Apache-2.0"` in every project package; toolchain pin
  `rust-toolchain.toml` = project pin nightly-2026-09-25.
- **Workspace shape:** `slint-game-shell/` — a Cargo workspace with
  `crates/<name>-core` (framework-free: deterministic game state, a
  fixed-step state machine, unit + adversarial tests; its `Cargo.toml`
  dependency list contains no Slint crate — a mechanical grep gate) and
  `crates/<name>-surface` (Slint-owned: `build.rs` calling
  `slint_build::compile`, `ui/app-window.slint`, `main.rs` with
  `slint::include_modules!();`).
- **Binding discipline:** properties flow core→surface (after any
  mutation the handler re-reads core state and calls the generated
  `set_<property>`); callbacks flow surface→core (a `.slint` callback
  such as `tick-step` is handled by the generated `on_tick_step`, which
  mutates the core). Callback closures reach the component through
  `as_weak()` + `upgrade()`, never a strong-reference cycle. Repeated
  data crosses as a `ModelRc` / `VecModel`, never as stringly-typed
  property soup.
- **Licence duties (Royalty-free-2.0):** the shell is a desktop/mobile
  application, inside the grant; a distributed binary must carry the
  attribution — the `AboutSlint` widget in-app or the Slint badge on
  the public download page. Never distribute Slint alone, never expose
  Slint's APIs as the application's own surface, never strip licence
  notices. Detail: digest §5.

## Checked procedures

### Create a game shell from the scaffold

1. Copy `~/app` (or render the wannier cell
   `cells/rust/templates/slint/game-shell` with `wannier copy --defaults`)
   to the new project's home; rename the crates if the title needs its
   own names, keeping the `-core` / `-surface` suffix split.
2. State the title's game state in the core crate first (states, inputs,
   the bounded step function) with its tests; the core must build and
   test with no Slint present: `cargo test --locked -p <name>-core`.
3. Author the window in `ui/app-window.slint`: root properties for every
   core value the UI shows, one callback per user intent.
4. Bind in `main.rs`: construct core state, construct the generated
   component, register one `on_<callback>` per intent, push initial
   property values, `run()`.
5. Run the full gate: `cargo build --locked` + `cargo test --locked`
   for both crates (on the workstation: under the heavy broker, cargo/test class,
   declared peak 12 GiB).

### Add a surface unit (a new shown value or intent)

1. If the value/intent is game logic, add it to the core first, with a
   test (a shown value is a core getter; an intent is a core input).
2. Add the property (shown value) or callback (intent) to the root
   component in the `.slint` file — root-level, non-`private`, or the
   generated Rust API will not expose it.
3. Wire the generated accessor in `main.rs`: `set_<property>` after
   every mutation that can change it; `on_<callback>` for the intent.
   Remember dashes become underscores in generated names.
4. Rebuild `--locked`; a `.slint` error is a build error via
   `slint-build` — fix the markup, not the generated code (generated
   code is never edited by hand).

### Upgrade the framework version

1. Re-run the census method for `slint` (crates.io API
   `max_stable_version` + the matching version object's `license`);
   file the delta against CENSUS.md row 1 — never bump silently.
2. Change both pins (`slint`, `slint-build`) together to the new
   `=<version>`; regenerate `Cargo.lock` (`cargo update -p slint -p slint-build`)
   and commit the lockfile with the pin change.
3. Re-run the full build+test gate and the theodolite validation of the
   template Rust; record the upgrade in the scaffold README's census
   citation and in this skill's shape section in the same act.

## Pitfalls / failure catalogue

- **Slint leaks into the core crate** — a `slint::` type in core state
  makes the core untestable headlessly and un-reusable. Catch: the
  grep gate on the core crate's `Cargo.toml` (no `slint` dependency)
  plus `cargo test -p <name>-core` on a machine path with no display.
- **Editing generated code** — `include_modules!` output is regenerated
  every build; hand edits vanish. Catch: all UI change requests route
  to the `.slint` file or `main.rs` bindings.
- **Strong-reference cycle in a callback** — a closure capturing the
  component handle strongly keeps it alive and can panic on upgrade
  paths. Catch: callbacks capture `as_weak()` and `upgrade()` first
  thing, returning early when the component is gone.
- **Model mutated without notification** — a custom model that changes
  rows without `ModelNotify` shows stale UI. Catch: prefer `VecModel`
  (its `set_row_data` notifies); custom models are reviewed for the
  notify call beside every mutation.
- **Dash/underscore mismatch** — `.slint` `tick-step` is Rust
  `on_tick_step` / `invoke_tick_step`. Catch: compile error names the
  missing method; fix the Rust spelling, never rename the `.slint`
  callback to force a match mid-flight without updating both sides.
- **Attribution forgotten at ship time** — Royalty-free-2.0 §2 is a
  condition of the grant, not a courtesy. Catch: the scaffold README
  carries the ship-time checklist line; a release review names which
  of the two attribution forms the binary uses.
- **`#![forbid(unsafe_code)]` in the surface binary breaks the build**
  — Slint's generated code carries `#[allow(unsafe_code)]` on its
  vtable statics, and an `allow` cannot override a crate-level
  `forbid` (E0453; proven at this template's first build gate,
  2026-12-12). Catch: the surface crate root uses
  `#![deny(unsafe_code)]` (project code stays unsafe-free; the
  generated module's own allow stands). The core crate keeps
  `forbid` — it has no generated code.
- **Version drift between `slint` and `slint-build`** — the compiler
  and runtime must move together. Catch: both pins are changed in one
  commit (upgrade procedure step 2) and the lockfile is committed.

## Gate list

- Scaffold: `cargo build --locked` + `cargo test --locked` (both
  crates) under the the workstation heavy broker, declared peak 12 GiB; verdicts
  from in-log output.
- Core purity: grep of the core crate's `Cargo.toml` dependency list
  for `slint` — zero hits.
- Theodolite: zero error diagnostics over every template Rust file
  (scaffold + rendered wannier payload), planted-error control caught
  at the exact line; caveat `possibly_incomplete: server_not_quiescent`
  recorded verbatim wherever diagnostics are claimed.
- Wannier: `cargo test --test catalogue real_catalogue_pins_match`,
  full `cargo test`, `wannier verify <rendered-dst> --json` on a fresh
  `wannier copy --defaults` render; freeze must-fail control TRIPPED.
- the tool: enrolment of `fw-slint` validates under its own
  catalogue law; wrong-hash refusal control on a scratch copy.
- Discoverability: `muse.skill_search` for "slint" returns
  `dev-rust-slint-work-on`.

## Outputs

- Artefact: the Slint change in the core/surface shape, with the surface crate alone pinning slint and slint-build at =1.19.1, landed in the project tree the procedure names.
- Verification: cargo build --locked and cargo test --locked output for both crates, including the headless core tests; windowed runs are reported separately from headless evidence.
- Failure output: the failing gate's log excerpt and the named pitfall or failure-catalogue entry it matches, reported before any retry.

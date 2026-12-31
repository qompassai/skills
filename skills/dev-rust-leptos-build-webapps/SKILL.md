---
name: dev-rust-leptos-build-webapps
description: >-
  Build a Leptos web application in Rust with Axum: server-side rendering with WASM hydration, server functions, and a single native server binary plus static WASM assets deployed on Windows, Linux x86_64 and Linux aarch64 servers. Covers cargo-leptos scaffold from the start-axum template, the ssr/hydrate feature split, cross-compiling the server binary, and the bounded gate. Android is not a Leptos target. Use when scaffolding, extending or deploying a Leptos SSR webapp. Trigger keywords: Leptos, cargo-leptos, leptos_axum, SSR, hydration, server functions, Rust webapp.
license: MIT
compatibility: >-
  Requires cargo/rustc, cargo-leptos and the wasm32 target for hydration assets, on a Linux or Windows server host (x86_64 or aarch64). Android is not a target of this route. Deploys are a native server binary plus static WASM assets.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# Leptos + Axum — an SSR webapp with WASM hydration

One job: a Leptos full-stack webapp — the page rendered to HTML on the server by an Axum-backed native binary (the `ssr` feature), then hydrated in the browser by the same Rust code compiled to WebAssembly (the `hydrate` feature), with typed server functions as the client-server boundary. **Android disposition, plainly:** Leptos has no Android app form. An Android phone reaches the webapp through its browser, exactly like any other client; there is no APK, no native shell, and this skill does not wrap one around it. Where the brief needs a real Android app, the routes are `dev-rust-tauri-build-apps` or `dev-rust-dioxus-build-apps`.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes (server host) | Native server binary (`.exe`) plus the built site directory (WASM, JS, CSS, assets) | A webapp server, not a desktop app; the client is a browser |
| Linux x86_64 | Yes (server host) | Native server binary plus site directory, run directly or behind a reverse proxy | Same |
| Linux aarch64 | Yes (server host) | Same, built for `aarch64-unknown-linux-gnu` | Same; cross route below |
| Android | N/A | None | Not a target: no native app form exists. Android clients use the webapp in a browser. Alternative skills: `dev-rust-tauri-build-apps`, `dev-rust-dioxus-build-apps` |

## Scaffold

Scaffold from the official Axum starter through cargo-leptos; derive the tree from `work/framework-specs/dev-rust-leptos-build-webapps.md`:

```bash
cargo install --locked cargo-leptos --version 0.3.14   # the version this skill is verified against; confirm with: cargo leptos --version
cargo install --locked cargo-generate
# Non-interactive route: `cargo leptos new` is a wizard and fails with
# "IO error: not a terminal" in a script/agent session — it wraps cargo-generate,
# so call cargo-generate directly and answer its one placeholder by flag:
cargo generate --git https://github.com/leptos-rs/start-axum --name my-webapp -d nightly=No
cd my-webapp
rustup target add wasm32-unknown-unknown
```

Two edits right after scaffolding: (1) **edition** — the start-axum template ships `edition = "2021"` in `[package]`; change that one line to `edition = "2024"` (the estate default; the edited template still builds — the fix leg verified both halves with `cargo check`). (2) **delete the `site-pkg-dir = "pkg"` line** from `[package.metadata.leptos]` — cargo-leptos 0.3.13+ deprecates the key and `"pkg"` is the default (0.3.13 adds `site-pkg-root`/`site-pkg-url` for Leptos 0.9+; on this 0.8 template the key simply goes).

Layout of record:

```text
my-webapp/
  Cargo.toml            # edition = "2024" after the scaffold edit (template ships 2021); [package.metadata.leptos] output-name, site-root, bin/lib features, no site-pkg-dir
  src/lib.rs            # hydrate entry; app component shared by both halves
  src/app.rs            # routes and components — compiled for ssr and hydrate
  src/main.rs           # Axum server under the ssr feature; empty main otherwise
  style/                # CSS/SASS processed by cargo-leptos
  public/               # static assets copied to the site directory
  end2end/              # browser end-to-end tests (template-provided)
```

Minimal app of record — the template's own home page is the counter; application code starts in `src/app.rs` from exactly this shape:

```rust
#[component]
fn HomePage() -> impl IntoView {
    let count = RwSignal::new(0);
    let on_click = move |_| *count.write() += 1;

    view! {
        <h1>"Welcome to Leptos!"</h1>
        <button on:click=on_click>"Click Me: " {count}</button>
    }
}
```

The template provides the rest: `App` (router + `HomePage` route) in the same file, `shell()` beside it, and `hydrate()` in `src/lib.rs` under the `hydrate` feature.

Rules: the two feature sets are exclusive — server-only code (database, secrets, filesystem) sits behind `ssr`-gated modules and server functions; browser-only code behind `hydrate`. Shared components touch neither directly. Every server function validates and bounds its inputs on the server; the client-side type is not validation.

## Build, run and test loop

Dev loop: `cargo leptos watch` (rebuilds server and WASM halves on change, serves the app). Test loop from day one: `cargo test` for shared logic and server functions (server functions are plain async Rust under the macro — test the inner functions), the template's end-to-end browser tests for one primary flow, and a hydration check: the served page must be interactive after load, not merely rendered. Test split: half validation (a route renders its data, a server function returns the right result), half adversarial (a server function rejects malformed and oversized input, an unauthenticated call to a protected function fails, SSR output escapes user text).

## Cross-compilation per platform

The deployable unit is the server binary for the host's target plus the target/site directory cargo-leptos builds; the WASM half is target-independent.

```bash
cargo leptos build --release    # host: target/release/<bin> + target/site — one build, both halves
rustup target add aarch64-unknown-linux-gnu x86_64-pc-windows-msvc
sudo apt install gcc-aarch64-linux-gnu   # provides aarch64-linux-gnu-gcc, the aarch64 linker
```

```toml
# my-webapp/.cargo/config.toml
[target.aarch64-unknown-linux-gnu]
linker = "aarch64-linux-gnu-gcc"
```

```bash
# Linux aarch64 server from a Linux x86_64 host — ONE build: cargo-leptos builds the
# server binary for the named triple and the site directory together:
LEPTOS_BIN_TARGET_TRIPLE=aarch64-unknown-linux-gnu cargo leptos build --release
# Windows server from a Linux host: cross-build ONLY the server binary, and deploy it
# beside target/site from the host build above (the WASM half is target-independent):
cargo install --locked cargo-xwin
cargo xwin build --release --target x86_64-pc-windows-msvc --bin my-webapp --no-default-features --features ssr
```

Never run a host `cargo leptos build` as a step of a cross route: it rebuilds the server for the host, and the pair that ships is then a half-built release (the Windows binary was never in it). Each cross release is: one cargo-leptos build for the site half, one targeted server build, deployed as a pair.

State which route produced a given binary; a cross-compiled server binary still needs its matching site directory from the same build. Traps: building only one half (a stale WASM bundle hydrating new HTML, or the reverse) — always ship binary and site from one `cargo leptos build`; `ssr`-only dependencies leaking into the WASM half and failing the wasm32 build; a linker missing for the aarch64 target (the `.cargo/config.toml` block and the `gcc-aarch64-linux-gnu` install above; `cargo check` does not link and will not catch it); server functions trusted because their inputs are typed — they are HTTP endpoints and are attacked as such. No Android signing exists in this skill because no Android artefact exists.

## Estate defaults

- Code standard: `dev-rust-tiger-style-apply-tiger-style` (Tiger Style: safety first, explicit contracts, named `*_MAX` bounds on loops, queues, retries and payloads, no hidden behaviour). This skill composes it; it does not restate it.
- Minimal change (ponytail, SK-0664): the smallest scaffold and the fewest dependencies that build the named app. No speculative abstraction, no plugin or crate added for a feature the brief does not name.
- Compose the sibling family, do not duplicate it: `dev-rust-fullstack-build-apps` for the general Rust app shape, `dev-rust-testing-write-tests` for the test idiom, and the framework's own `dev-rust-*-work-on` skill for day-to-day framework work.
- Toolchain: Rust edition 2024 in every generated `Cargo.toml` (`edition = "2024"`, workspace values inherited via `*.workspace = true` where a workspace exists). Pin the toolchain in `rust-toolchain.toml` when the brief needs reproducibility; add targets with `rustup target add`, never by hand-editing sysroots.
- Python interop, only when the brief names it: `uv` for Python environments and `maturin` for Rust-to-Python bindings. Neither is a default dependency of a pure Rust app.
- Nix: where the estate pins a toolchain or a system library (WebKitGTK, OpenSSL, Android SDK/NDK), a Nix flake in the *app* repo — never inside this skill — is the pinning route; the skill names the packages, the flake is the app's own file.
- Tests from day one, half validation and half adversarial, wired into the gate below. A platform with no test run is reported untested, not passing.

## Gate

Bounded gate on the host platform, reported from the runs:

```bash
cargo test
cargo clippy -- -D warnings
cargo leptos build --release
# serve the built binary briefly and fetch one page and its WASM asset; both must answer
```

A server target is claimed only when its binary was built by the named route; Android is reported N/A, never as a pending build.

## Pitfalls

- **Half-built release** — binary and site directory from different builds. Catch: one `cargo leptos build --release` per release; deploy the pair together.
- **Feature leakage** — server code compiled into the WASM half (build failure) or browser assumptions on the server (runtime failure). Catch: the ssr/hydrate module split, reviewed in every change.
- **Server functions as trusted code** — Catch: validate, bound and authorise inside every server function, as for any HTTP endpoint.
- **Hydration theatre** — a page that renders but never becomes interactive, reported as working. Catch: the gate's fetch plus an end-to-end interaction test.
- **Android by wrapping** — bolting a WebView shell on and calling it the Android app. Catch: Android is N/A here; use the named alternative skills for a real phone app.

## Dynamic tool loading

Default surface: shell, editor, cargo, rustup, cargo-leptos. Browser end-to-end tooling loads only for end-to-end work; cargo-xwin loads only for the Windows server binary route.

## Outputs

- Artefact: the Leptos SSR webapp: the native server binary and the static WASM hydration assets, landed in the project tree the procedure names.
- Verification: the cargo-leptos build output and the per-target run of the server binary answering its routes; a change without that output on the record is not done.
- Failure output: the failing gate's log excerpt and the named pitfall or failure-catalogue entry it matches, reported before any retry.

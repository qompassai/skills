# Framework docs distilled — Leptos (with Axum)

Source: The Leptos Book (book.leptos.dev — getting started, SSR and cargo-leptos chapters, deployment chapter) and the leptos-rs/start-axum starter.
docs_version: Leptos Book (unversioned book; cargo-leptos build model as documented there); cargo-leptos pinned at 0.3.14 for this skill

## Build system

- A Leptos SSR app is two builds of one codebase: a native server binary compiled with the `ssr` feature, and a WebAssembly bundle compiled with the `hydrate` feature for the browser. `cargo-leptos` coordinates both: `cargo leptos watch` for development, `cargo leptos build` for release, producing the server binary and a site directory (WASM, JS glue, processed CSS, public assets).
- Configuration lives in `[package.metadata.leptos]` in Cargo.toml: output name, site root and address, binary/library names and features, stylesheet and asset directories.
- The start-axum template ships `edition = "2021"`; the project scaffold edits that one line to `"2024"` (verified: both halves pass `cargo check` after the edit). The template also sets `site-pkg-dir = "pkg"`, which cargo-leptos 0.3.13+ deprecates — delete the line; `"pkg"` is the default.
- Client-side-only (CSR) apps use Trunk instead; that is a different shape and not this skill's default.

## Platform model

- The server integrates with Axum (via `leptos_axum`, `.leptos_routes()`) or Actix-web; this skill's route is Axum. Server functions (`#[server]`) are typed Rust functions that compile to HTTP endpoints on the server and to calls on the client.
- Page load: the server renders HTML, the browser loads the WASM bundle, and hydration attaches reactivity to the server-rendered DOM. After hydration, client-side navigation proceeds without full page loads.
- Deployment is host-agnostic: any machine that runs the native binary and serves the site directory, conventionally behind a reverse proxy. There is no mobile or desktop app form; clients are browsers.

## Packaging

- Release artefact pair: the server binary for the deployment target triple plus the site directory from the same build. Both halves ship together, always.
- Cross-compiling the server binary uses the ordinary Rust target machinery (rustup targets, a target linker, or cargo-xwin for Windows MSVC); the WASM half is architecture-independent.

## Signing

- None. A webapp server binary is not a signed store artefact; TLS and host access control are deployment concerns, and Android/Windows store signing does not arise because no such artefact exists.

## Traps

- Hydration mismatches from invalid HTML nesting surface as pages that render but do not respond.
- Server-only code reachable from shared components breaks the wasm32 build or leaks assumptions across the boundary.
- Server functions are public HTTP endpoints regardless of their typed appearance.

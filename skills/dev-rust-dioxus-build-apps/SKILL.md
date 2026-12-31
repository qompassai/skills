---
name: dev-rust-dioxus-build-apps
description: >-
  Build a Dioxus application in Rust: one RSX codebase for web, desktop and mobile, bundled with the Dioxus CLI (dx) for Windows, Linux x86_64 and aarch64, and Android. Covers dx scaffold and serve, renderers (WebView desktop and mobile, WASM web), Android toolchain setup and honest mobile maturity limits, cross-compilation and signing. Use when scaffolding, extending, bundling or cross-compiling a Dioxus app. Trigger keywords: Dioxus, dx CLI, RSX, dioxus-web, dioxus-desktop, dioxus-mobile, Rust GUI.
license: MIT
compatibility: >
  Requires the Dioxus CLI (dx) on the 0.7 line, a Rust toolchain, and per target: WebView system packages on Linux build hosts, and the Android SDK + NDK for Android bundles. Release APK signing uses the configured keystore with credentials from the environment or the estate password store, never committed.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# Dioxus — one RSX codebase, web, desktop and phone

One job: a Dioxus app — user interface written once in Rust with RSX, rendered per platform: WASM in the browser for web, the system WebView for desktop, and the platform WebView for mobile. **Mobile maturity, stated honestly:** Dioxus mobile is the youngest of its renderers. The project's own roadmap describes mobile support as very young, with few support crates for peripherals (camera, GPS, notifications and similar are gaps, not features), and the native WGPU renderer (Blitz) is experimental. A Dioxus Android app is a real installable app, but design it as a WebView-rendered CRUD-style app unless a needed peripheral has a proven crate; where a brief needs deep native peripherals today, name Tauri 2 (`dev-rust-tauri-build-apps`) as the alternative and let the Owner choose.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes | Bundled executable / installer output from `dx bundle` | WebView-rendered UI (WebView2) |
| Linux x86_64 | Yes | Bundled binary / package output from `dx bundle` | WebView-rendered UI (WebKitGTK runtime dependency) |
| Linux aarch64 | Yes | Same, built for `aarch64-unknown-linux-gnu` | Same note; cross route named below, artefact verified on aarch64 before claimed |
| Android | Yes, young | APK from `dx bundle --platform android` / `dx serve --platform android` for dev | Real app, WebView-rendered; mobile support young — peripheral gaps named in the opening, WGPU renderer experimental |

## Scaffold

Scaffold with the Dioxus CLI; derive the tree from `work/framework-specs/dev-rust-dioxus-build-apps.md`:

```bash
cargo install --locked dioxus-cli --version "^0.7"   # pinned to the 0.7 line this skill teaches (0.7.12 at writing)
dx new my-app -y --subtemplate Bare-Bones --option default_platform=desktop
cd my-app
```

That exact invocation is the non-interactive scaffold route of record (proven on dx 0.7.12 with stdin closed: exit 0, project produced). Both extra flags are load-bearing: `dx new -y` alone is **not** non-interactive — without a terminal it dies with `ERROR dx new: IO error: not a terminal`, and under a terminal it still stops at the interactive prompt `Which sub-template should be expanded?`. `--subtemplate` (one of `Bare-Bones`, `Jumpstart`, `Workspace` — exact case) answers that prompt, and Bare-Bones/Jumpstart then run the template's `common.rhai` hook, which prompts `Which platform do you want DX to serve by default?` unless `default_platform` is supplied via `--option` (value one of `web`, `desktop`, `mobile`; match it to the brief's lead platform). Bare-Bones is the single-crate template matching the layout of record below; Jumpstart (router + fullstack scaffold) takes the same flag pair; the Workspace sub-template is a multi-crate workspace layout, not this skill's layout — use it only when the brief names a workspace.

If `dx new` cannot reach the template repository (restricted seats fail with `Error connecting to template repository`), use the CLI's own stated fallback — a plain cargo project carrying the dependency:

```bash
cargo new my-app
cd my-app
# Cargo.toml [dependencies]: dioxus = { version = "0.7", features = ["desktop"] }   # or "web" / "mobile"
```

Linux desktop hosts need the WebView system packages before the first build (Dioxus 0.7 getting-started page, Ubuntu set) — without them the build dies in `gdk-sys` with `Package gdk-3.0 was not found`:

```bash
sudo apt update
sudo apt install libwebkit2gtk-4.1-dev build-essential curl wget file libxdo-dev libssl-dev libayatana-appindicator3-dev librsvg2-dev lld
```

If the scaffold's `Cargo.toml` says `edition = "2021"`, set it to `edition = "2024"` (the estate default) before adding code.

Layout of record:

```text
my-app/
  Cargo.toml           # edition = "2024"; dioxus with per-platform features
  Dioxus.toml          # application name, bundle identifier, asset config
  src/main.rs          # launch(App); platform entry selected by feature/cfg
  src/app.rs           # the root component — platform-free RSX and logic
  assets/              # bundled static assets
  tests/               # logic tests; component tests where the renderer allows
```

Minimal app of record — the counter every Dioxus guide leads with; a cold scaffold starts from exactly this. `src/main.rs`:

```rust
mod app;

fn main() {
    dioxus::launch(app::App);
}
```

`src/app.rs`:

```rust
use dioxus::prelude::*;

#[component]
pub fn App() -> Element {
    let mut count = use_signal(|| 0);
    rsx! {
        h1 { "Count: {count}" }
        button { onclick: move |_| count += 1, "Increment" }
        button { onclick: move |_| count -= 1, "Decrement" }
    }
}
```

Rules: components render and dispatch; state and rules live in plain Rust modules under the components so `cargo test` covers them without a renderer. Renderer selection is a Cargo feature / `cfg` decision in `main.rs` only — no platform `cfg` scattered through components.

## Build, run and test loop

Dev loop: `dx serve` (web, with hot reload), `dx serve --platform desktop`, `dx serve --platform android` against an emulator or device. Test loop from day one: `cargo test` for the platform-free logic modules, plus a `dx bundle` smoke for each platform in the brief before any release claim. Test split: half validation (a component renders the state the logic produced, a route resolves), half adversarial (oversized input rejected at the boundary, a missing asset fails the bundle loudly rather than shipping a blank screen, state updates bounded by named `*_MAX` constants).

## Cross-compilation per platform

Desktop and web:

```bash
rustup target add wasm32-unknown-unknown x86_64-unknown-linux-gnu aarch64-unknown-linux-gnu x86_64-pc-windows-msvc
dx bundle --release                                  # host platform
dx bundle --release --platform web                   # WASM web bundle
cargo build --release --target aarch64-unknown-linux-gnu   # aarch64 binary; bundle on an aarch64 host where dx requires it
cargo install --locked cargo-xwin
cargo xwin build --release --target x86_64-pc-windows-msvc # Windows binary from Linux; bundle on Windows where the bundler requires it
```

The aarch64 plain-cargo build needs the target linker named, with its package installed (`cargo check` does not link and will not catch its absence):

```bash
sudo apt install gcc-aarch64-linux-gnu   # provides aarch64-linux-gnu-gcc
```

```toml
# my-app/.cargo/config.toml
[target.aarch64-unknown-linux-gnu]
linker = "aarch64-linux-gnu-gcc"
```

Android targets are linked by the NDK clang `dx` drives; a plain-cargo Android build names it in the same file, e.g. `[target.aarch64-linux-android] linker = "<NDK_HOME>/toolchains/llvm/prebuilt/linux-x86_64/bin/aarch64-linux-android24-clang"` (match the API level to the app's min SDK).

Say plainly which step ran where: `dx bundle` packaging is host-sensitive, and a cross-compiled binary is not a bundled installer. Record the host and target beside each artefact.

Android:

```bash
# Android SDK + NDK installed via Android Studio; SDK/NDK paths in the environment
rustup target add aarch64-linux-android armv7-linux-androideabi i686-linux-android x86_64-linux-android
dx serve --platform android      # dev on emulator/device
dx bundle --platform android --release
```

Signing: release APKs sign with the keystore the Android tooling is configured with, credentials from the environment or the estate password store, never committed. Traps: NDK/SDK versions the CLI expects drifting from the installed ones; the desktop WebView system packages missing on the Linux build host (the Scaffold step's apt set — the build dies in `gdk-sys` without them); assuming a peripheral (camera, notifications) exists — check for a maintained crate first, and where none exists, build the gap as a named platform module or mark the feature out of scope.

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
dx bundle --platform desktop --debug   # or the brief's host platform
dx bundle --platform android --debug   # only when Android is in scope
```

A platform is claimed only when its bundle command ran for it; Android claims also repeat the maturity label from the platform table.

## Pitfalls

- **Peripheral assumption** — designing on camera/GPS/notifications that mobile Dioxus does not yet carry. Catch: check the peripheral's crate support at design time; gap, alternative or out-of-scope, named.
- **Renderer leakage** — desktop/WebView assumptions (window size, hover, file paths) baked into shared components. Catch: platform differences behind one module selected in `main.rs`.
- **Binary mistaken for a bundle** — a cross-compiled executable reported as an installer. Catch: name the artefact form per platform from the table.
- **Experimental renderer as default** — building the release on the WGPU/Blitz renderer. Catch: WebView is the release renderer; experimental routes are trials, labelled.
- **Unsigned Android release** — Catch: release means signed and verified, as with every estate Android skill.

## Dynamic tool loading

Default surface: shell, editor, cargo, rustup, dx. Android SDK/NDK tooling loads only for Android work; cargo-xwin loads only for the Windows-from-Linux binary route.

## Guardrails

- Preconditions: a Dioxus app to scaffold, extend, bundle or cross-compile, with its target platforms named
- Forbidden: calling the mobile UI native or peripherals fully supported; shipping an unsigned APK as a release; committing keystore credentials; relabelling a cross-compiled binary as a bundled artefact for its target
- Stop conditions: a platform's bundle or signing step fails, or a needed peripheral has no proven crate — stop, name the gap, and offer the gap-build, descope or Tauri route instead of promising the feature
- Owner-escalation acts: choosing Tauri 2 over Dioxus for an app whose brief needs deep native peripherals — the Owner chooses; the skill names the alternative, never decides it

## Outputs

- Artefacts: the scaffolded app and its per-platform bundles: desktop and web from dx bundle, Android APK where in scope, each carrying its honesty label (WebView/WASM-rendered, mobile young)
- Homes: the app's own project tree; bundle output beside the project it packages, with host and target recorded per artefact
- Formats: dx new non-interactive scaffold of record; rules in platform-free Rust modules tested by cargo test; renderers selected only at the entry point
- Verification: cargo test passes and a dx bundle smoke per claimed platform is reported from real runs; release APKs signed and verified; an aarch64 artefact verified on aarch64 before claimed
- Failure output: a platform not actually built and verified is reported as untested for that platform — never listed as supported on the strength of the platform table

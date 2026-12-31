---
name: dev-rust-tauri-build-apps
description: >-
  Build a Tauri 2 application in Rust: native Rust core, system-WebView user interface, desktop installers for Windows and Linux x86_64 and aarch64, and a real signed Android APK/AAB where mobile is a first-class target. Covers scaffold with create-tauri-app and the Tauri CLI, commands and capabilities, cross-compilation, Android SDK/NDK setup, bundling and signing. Use when scaffolding, extending, packaging or cross-compiling a Tauri app. Trigger keywords: Tauri, tauri-apps, create-tauri-app, cargo tauri, WebView app, Rust desktop app, Tauri Android.
license: MIT
metadata:
  origin_lane: framework-app-skills-20261230
compatibility: >-
  Requires cargo/rustc, the Tauri CLI and create-tauri-app on Linux, the named WebKitGTK/GTK development packages for desktop builds, and the Android SDK/NDK with a keystore held outside the repository for signed Android builds.
---

# Tauri 2 — one Rust core, system-WebView UI, desktop and phone

One job: a Tauri 2 app — a native Rust core holding the logic and the authority, a web frontend rendered in the **system WebView** (WebView2 on Windows, WebKitGTK on Linux, Android WebView on Android), and one codebase producing desktop installers and a real Android phone app. State the WebView fact plainly in every design note: the UI is WebView-rendered, the core is native Rust; never sell the app as a native-widget UI. Mobile is a first-class Tauri 2 target: `cargo tauri android init` generates the Android project (Kotlin shell, Rust core loaded as a library) beside the desktop targets, and mobile plugins carry Kotlin or Swift where a platform API needs them.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes | `.msi` (WiX) and NSIS `.exe` installer from `cargo tauri build`; portable `.exe` under `target/<triple>/release/` | System WebView UI (WebView2); code signing for distribution is user-side |
| Linux x86_64 | Yes | Binary plus `.deb`, `.rpm` and AppImage bundles as enabled in `tauri.conf.json` | System WebView UI (WebKitGTK — a runtime dependency, not bundled) |
| Linux aarch64 | Yes | Same bundle set, built for `aarch64-unknown-linux-gnu` | Same WebKitGTK note; build on an aarch64 host or with the cross route below, and say which |
| Android | Yes | Signed APK and AAB from `cargo tauri android build` | Real phone app; UI is Android system WebView, core is native Rust, native shell is generated Kotlin |

## Scaffold

Host prerequisites first on a Linux build host (Tauri 2 prerequisites page, Debian/Ubuntu set) — without them the first build dies in `gdk-sys`/`webkit2gtk-sys` pkg-config probes (`Package gdk-3.0 was not found`); the webkit dev package pulls in the GTK dev set:

```bash
sudo apt update
sudo apt install libwebkit2gtk-4.1-dev build-essential curl wget file libxdo-dev libssl-dev libayatana-appindicator3-dev librsvg2-dev
```

Scaffold with the official generator, then derive everything else from `work/framework-specs/dev-rust-tauri-build-apps.md`. create-tauri-app is interactive by default and fails in a script or agent session with `error: IO error: not a terminal` — always pass the template, the package manager and `-y` (flags verified against create-tauri-app 4.8.0 `--help`):

```bash
cargo install --locked tauri-cli --version "^2"
npm create tauri-app@latest my-app -- --template vanilla --manager npm --identifier com.example.myapp -y
cd my-app
npm install
```

The cargo route (`cargo create-tauri-app my-app --template vanilla --manager npm -y`) exists only after `cargo install --locked create-tauri-app` — the binary is not installed by default; never print it as if it were.

For a pure-Rust frontend (Leptos, Yew or Dioxus compiled to WASM) choose that template at scaffold time; for a JS/TS frontend the generator wires the framework's dev server as `beforeDevCommand`. Layout of record:

```text
my-app/
  src/                 # frontend source (or the Rust frontend crate)
  src-tauri/
    Cargo.toml         # edition = "2024"; tauri, tauri-build, plugins
    tauri.conf.json    # productName, identifier, bundle targets, capabilities
    capabilities/      # permission files — the only IPC surface granted
    src/lib.rs         # #[cfg_attr(mobile, tauri::mobile_entry_point)] run()
    src/main.rs        # thin desktop entry calling lib run()
    icons/
  package.json         # frontend tooling only; the Rust core has none
```

Minimal app of record — the vanilla template's own shape; a cold scaffold starts from exactly this and grows it. The command, in `src-tauri/src/lib.rs`:

```rust
#[tauri::command]
fn greet(name: &str) -> String {
    format!("Hello, {}! You've been greeted from Rust!", name)
}

#[cfg_attr(mobile, tauri::mobile_entry_point)]
pub fn run() {
    tauri::Builder::default()
        .invoke_handler(tauri::generate_handler![greet])
        .run(tauri::generate_context!())
        .expect("error while running tauri application");
}
```

The frontend call, in `src/main.js`:

```js
const { invoke } = window.__TAURI__.core;
const msg = await invoke("greet", { name: "World" });
```

Rules: all privileged work lives behind `#[tauri::command]` functions in the Rust core; the frontend calls only commands named in a capability file; no command takes an unbounded path, size or count — validate and bound at the command boundary.

## Build, run and test loop

Dev loop: `cargo tauri dev` (starts the frontend dev server, builds the Rust core, opens the window with hot reload on the frontend and rebuild on core changes). Android dev loop: `cargo tauri android dev` against an emulator or a USB device. Test loop, from day one: `cargo test` in `src-tauri/` for core logic (commands are thin adapters over plain Rust functions — test the functions, mock nothing that a plain function covers), the frontend's own test runner for UI logic, and one end-to-end smoke per platform bundle before a release is claimed. Test split: half validation (a command returns the right value, a capability grants exactly the named command), half adversarial (a command rejects an out-of-tree path, an oversized payload, a capability file that tries to grant an unnamed command).

## Cross-compilation per platform

Desktop, from a Linux host:

```bash
rustup target add x86_64-unknown-linux-gnu aarch64-unknown-linux-gnu x86_64-pc-windows-msvc
cargo tauri build                                   # host target
cargo tauri build --target aarch64-unknown-linux-gnu
cargo install --locked cargo-xwin
cargo xwin tauri build --target x86_64-pc-windows-msvc   # Windows MSVC from Linux
```

On a Windows host the Windows build is native (`cargo tauri build` with the MSVC toolchain and WebView2 present). Linux bundles need the prerequisite packages from the Scaffold step installed on the build host — a missing `webkit2gtk`/`gdk-3.0` is a build-host defect with that named cure, not a code defect. aarch64: prefer an aarch64 host (the WebKitGTK cross sysroot is the remaining constraint there). The plain-cargo cross route needs the target linker named in the app root's `.cargo/config.toml` — the file's content is part of the scaffold, and `cargo check` does not link, so only a real build proves it:

```bash
sudo apt install gcc-aarch64-linux-gnu   # provides aarch64-linux-gnu-gcc
```

```toml
# my-app/.cargo/config.toml
[target.aarch64-unknown-linux-gnu]
linker = "aarch64-linux-gnu-gcc"
```

A binary built for the wrong glibc is the common silent failure, so record the builder's glibc beside the artefact.

Android:

```bash
# Android SDK + NDK installed; ANDROID_HOME and NDK_HOME set
rustup target add aarch64-linux-android armv7-linux-androideabi i686-linux-android x86_64-linux-android
cargo tauri android init
cargo tauri android build --release   # signed APK + AAB when the keystore is configured
```

Signing — Tauri 2's actual mechanism (there is no `ANDROID_KEYSTORE` environment variable in it): create the upload keystore with `keytool`, then configure the generated Gradle project. `src-tauri/gen/android/keystore.properties` carries exactly three keys — `password`, `keyAlias` and `storeFile` (the file is never committed — gitignore it; the password comes from the project password store at build time), and `src-tauri/gen/android/app/build.gradle.kts` gains a `signingConfigs { create("release") { ... } }` block that loads that file, referenced from the release build type — exactly the shape in Tauri's Android code-signing guide. Upstream uses the single `password=` key for both passwords: the Gradle block reads `keyPassword = keystoreProperties["password"]` and `storePassword = keystoreProperties["password"]`. `keyPassword`/`storePassword` are Gradle signing-config property names, **not** keys in `keystore.properties` — never write them into that file. `cargo tauri android build --release` then produces the signed APK/AAB; verify with `apksigner verify`. Traps that bite: NDK version drift between `NDK_HOME` and the generated project; a capability file edited for desktop that silently under-grants on mobile; plugins that are desktop-only compiled into the mobile build — gate platform plugins with `cfg` and per-platform dependencies.

## Project defaults

- Code standard: `dev-rust-tiger-style-apply-tiger-style` (Tiger Style: safety first, explicit contracts, named `*_MAX` bounds on loops, queues, retries and payloads, no hidden behaviour). This skill composes it; it does not rproject it.
- Minimal change (ponytail, SK-0664): the smallest scaffold and the fewest dependencies that build the named app. No speculative abstraction, no plugin or crate added for a feature the brief does not name.
- Compose the sibling family, do not duplicate it: `dev-rust-fullstack-build-apps` for the general Rust app shape, `dev-rust-testing-write-tests` for the test idiom, and the framework's own `dev-rust-*-work-on` skill for day-to-day framework work.
- Toolchain: Rust edition 2024 in every generated `Cargo.toml` (`edition = "2024"`, workspace values inherited via `*.workspace = true` where a workspace exists). Pin the toolchain in `rust-toolchain.toml` when the brief needs reproducibility; add targets with `rustup target add`, never by hand-editing sysroots.
- Python interop, only when the brief names it: `uv` for Python environments and `maturin` for Rust-to-Python bindings. Neither is a default dependency of a pure Rust app.
- Nix: where the project pins a toolchain or a system library (WebKitGTK, OpenSSL, Android SDK/NDK), a Nix flake in the *app* repo — never inside this skill — is the pinning route; the skill names the packages, the flake is the app's own file.
- Tests from day one, half validation and half adversarial, wired into the gate below. A platform with no test run is reported untested, not passing.

## Gate

Bounded gate on the host platform, all commands run and reported from their runs:

```bash
cd src-tauri && cargo test && cargo clippy -- -D warnings && cd ..
cargo tauri build --debug        # host bundle builds end to end
cargo tauri android build --debug  # only when Android is in scope for the change
```

A cross target is claimed only when its build command above has run for that target; an unrun target is reported unbuilt.

## Pitfalls

- **WebView variance** — WebView2, WebKitGTK and Android WebView differ in CSS and JS support. Catch: test the frontend in the oldest WebView the release claims to support; never infer from desktop Chrome.
- **Capability creep** — granting a whole plugin or filesystem scope to fix one error. Catch: grant the single command and path scope the feature needs; review `capabilities/` in every change.
- **Fat commands** — business rules inside `#[tauri::command]` handlers, untestable without the runtime. Catch: commands validate, bound, and delegate to plain Rust functions.
- **Unsigned Android release** — a debug APK presented as a release. Catch: release means the configured keystore signed it; verify with `apksigner verify` before reporting.
- **Desktop-only plugin on mobile** — build or runtime failure on Android only. Catch: per-platform dependency gating and an Android debug build in the gate when mobile is in scope.

## Dynamic tool loading

Default surface: shell, editor, cargo, rustup, the Tauri CLI and the frontend's package manager. Node tooling loads only for a JS/TS frontend; the Android SDK/NDK tooling loads only for Android builds; cargo-xwin loads only for the Windows-from-Linux route.

## Outputs

- Artefact: the Tauri 2 app for each claimed target: desktop installers (Windows .msi/NSIS, Linux .deb/.rpm/AppImage) and, where mobile is claimed, a signed Android APK/AAB — every artefact labelled system-WebView UI over a native Rust core.
- Verification: cargo test and cargo tauri build output per claimed target from real runs, plus APK signature verification for Android; an unsigned or debug APK is an internal artefact, never a release.
- Failure output: the failing gate's log excerpt and the named pitfall or failure-catalogue entry it matches, reported before any retry.

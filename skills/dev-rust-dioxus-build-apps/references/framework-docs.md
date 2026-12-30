# Framework docs distilled — Dioxus

Source: Dioxus documentation (dioxuslabs.com/learn/0.7 — getting-started, guides for web, desktop and mobile, CLI reference, roadmap/feature-set page) and crates.io release data.
docs_version: Dioxus 0.7.12 documentation set (dioxus and dioxus-cli 0.7.12 on crates.io, 2026-12-10; mobile guide and roadmap consulted)

## Build system

- The Dioxus CLI (`dx`, crate `dioxus-cli`) is the build tool of record: `dx new` scaffolds — the non-interactive form is `dx new <name> -y --subtemplate Bare-Bones --option default_platform=<web|desktop|mobile>` (`-y` alone still prompts for a sub-template, and without a terminal it dies `IO error: not a terminal`), `dx serve` runs with hot reload per platform, `dx bundle` produces release artefacts. Pin the CLI to the line the app targets — `cargo install --locked dioxus-cli --version "^0.7"`; an unpinned install takes the newest line and scaffolds apps that match neither older docs nor older code. `Dioxus.toml` carries application and bundling configuration; Cargo features select renderers.
- One codebase, several renderers: `dioxus-web` (WASM in a browser), `dioxus-desktop` (system WebView via wry/tao), `dioxus-mobile` (a re-export of the desktop renderer adjusted for mobile), fullstack mode adding server functions over an Axum-backed server, and an experimental native renderer (Blitz, WGPU-based).

## Platform model

- Web and desktop are the mature targets. Desktop renders in the platform WebView (WebView2 / WebKitGTK / WKWebView).
- Mobile: the project's roadmap states mobile support is very young, with few support crates for peripherals; the mobile standard-library gaps listed there include GPS, camera, filesystem, biometrics, WiFi, Bluetooth, notifications and clipboard. Mobile renders through the platform WebView; native widgets and native animation are not the mobile model. WGPU/Skia rendering is experimental.
- Android setup per the mobile guide: install the Android rustup targets, Android Studio with SDK and NDK, then serve/bundle for the android platform through `dx`.

## Packaging

- `dx bundle` emits the platform artefact: desktop executable/installer forms per host bundler support, a web asset bundle for the web platform, and an APK for Android.
- Cross-compiled binaries produced with plain cargo/cargo-xwin are binaries, not bundles; bundling steps can be host-bound.

## Signing

- Android release artefacts sign through the Android keystore configuration the Gradle/AGP tooling under `dx` uses; credentials are build-time inputs, never committed.

## Traps

- Peripheral availability is the dominant mobile trap: verify a maintained crate exists before promising a device feature.
- Linux desktop build hosts need the getting-started page's Ubuntu set before the first build (libwebkit2gtk-4.1-dev, build-essential, curl, wget, file, libxdo-dev, libssl-dev, libayatana-appindicator3-dev, librsvg2-dev, lld); without them the build dies in `gdk-sys` (`Package gdk-3.0 was not found`).
- Renderer-specific behaviour (windowing, assets, file access) differs; keep platform code at the entry point.

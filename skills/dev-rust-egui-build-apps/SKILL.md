---
name: dev-rust-egui-build-apps
description: >-
  Build an egui application in Rust with eframe: an immediate-mode native GUI compiled for Windows, Linux x86_64 and Linux aarch64, plus an Android build through eframe's android-activity backends and cargo-ndk packaging, with the route's experimental edges stated. Covers cargo scaffold from the eframe model, the App ui loop, persistence, cross-compilation, Android APK building with cargo-apk and signing, and the bounded gate. Use when scaffolding, extending, packaging or cross-compiling an egui app. Trigger keywords: egui, eframe, immediate mode GUI, cargo-ndk, android-activity, Rust native GUI.
license: MIT
compatibility: >-
  Requires cargo/rustc (edition 2024) on Linux or Windows; Android route additionally requires the Android SDK/NDK, cargo-apk and apksigner. Builds run under the primo heavy broker where the estate gate names it.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# egui + eframe — a native immediate-mode GUI, desktop and phone

One job: an egui app — an immediate-mode GUI written in Rust and run by `eframe`, the framework crate that owns the window, the event loop and the painter (wgpu by default; glow is an opt-in feature), producing a native desktop binary with no WebView and no HTML anywhere. **Android disposition, with its edges stated:** eframe reaches Android through winit's `android-activity` backends — eframe exposes the `android-native-activity` and `android-game-activity` features — and the Rust library is packaged into an APK with `cargo-ndk`-based tooling (the `xbuild`/`cargo-apk` family). This route is real but young: it is not a first-class eframe target with a maintained template, platform integration (soft keyboard, safe-area insets, lifecycle, file access) is thinner than desktop, and each of those gaps must be built or explicitly scoped out per app. Never present the Android build as equal in maturity to the desktop build.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes | Native `.exe` binary (portable; installer only if the brief adds one) | Native immediate-mode GUI — no WebView |
| Linux x86_64 | Yes | Native binary for `x86_64-unknown-linux-gnu` | Native GUI; links the host's windowing/GL stack (Wayland/X11) |
| Linux aarch64 | Yes | Native binary for `aarch64-unknown-linux-gnu` | Same; cross route below, GL/windowing system libraries are the constraint |
| Android | Yes, experimental edges | Signed APK packaging the Rust library via the android-activity route | Real APK, young route: no first-class template, thin platform integration — gaps built or scoped out per app, named in the release notes |

## Scaffold

Scaffold as a plain cargo binary on the eframe model (the upstream `eframe_template` is the reference shape); derive the tree from `work/framework-specs/dev-rust-egui-build-apps.md`:

```bash
cargo new my-app
cd my-app
cargo add eframe
```

Layout of record:

```text
my-app/
  Cargo.toml        # edition = "2024"; eframe with default features (wgpu painter); [lib] crate-type = ["cdylib", "rlib"] so Android has a library target
  src/main.rs       # desktop entry: eframe::run_native
  src/lib.rs        # crate root shared by both entries; android_main here behind cfg(target_os = "android")
  src/app.rs        # impl eframe::App — state, ui(), persistence via eframe::get_value/set_value where enabled
  src/logic.rs      # rules and state transitions with no egui types — unit-tested headlessly
  tests/
```

Minimal app of record — the hello window from eframe's own docs (docs.rs/eframe 0.38.1); a cold scaffold starts from exactly this. `src/app.rs`:

```rust
use eframe::egui;

#[derive(Default)]
pub struct HelloApp {
    name: String,
    count: u64,
}

impl eframe::App for HelloApp {
    fn ui(&mut self, ui: &mut egui::Ui, _frame: &mut eframe::Frame) {
        egui::CentralPanel::default().show(ui, |ui| {
            ui.heading("Hello World!");
            ui.horizontal(|ui| {
                ui.label("Your name:");
                ui.text_edit_singleline(&mut self.name);
            });
            if ui.button("Increment").clicked() {
                self.count += 1;
            }
            ui.label(format!("Hello {}, count is {}", self.name, self.count));
        });
    }
}
```

`src/main.rs`:

```rust
mod app;

fn main() -> eframe::Result<()> {
    eframe::run_native(
        "my-app",
        eframe::NativeOptions::default(),
        Box::new(|_cc| Ok(Box::new(app::HelloApp::default()))),
    )
}
```

Rules: `ui()` draws and dispatches only; rules live in `logic.rs` with no `egui` imports so `cargo test` covers them without a display. Repaint is requested explicitly (`ctx.request_repaint()` / `request_repaint_after`) — an app that repaints unconditionally burns CPU and fails the estate's bounded-work standard. All sizes, counts and retry budgets are named `*_MAX` constants.

## Build, run and test loop

Dev loop: `cargo run` on the desktop host. There is no hot reload; keep the loop tight with logic tests instead. Test loop from day one: `cargo test` over `logic.rs`, plus a headless frame test using `egui::Context::run` with a fixed `RawInput` to assert the app builds a frame and reacts to a scripted interaction without a window. Test split: half validation (a control reflects the state transition, persisted state round-trips), half adversarial (oversized input rejected at the boundary, a corrupt persisted value falls back to defaults instead of panicking, repaint requests bounded under a scripted event flood).

## Cross-compilation per platform

Desktop:

```bash
rustup target add x86_64-unknown-linux-gnu aarch64-unknown-linux-gnu x86_64-pc-windows-msvc
cargo build --release --target x86_64-unknown-linux-gnu
sudo apt install gcc-aarch64-linux-gnu   # provides aarch64-linux-gnu-gcc, the aarch64 linker named below
cargo build --release --target aarch64-unknown-linux-gnu   # with .cargo/config.toml in place; the windowing/GL sysroot is the remaining constraint — name the sysroot used
cargo install --locked cargo-xwin
cargo xwin build --release --target x86_64-pc-windows-msvc # Windows binary from Linux; pure-Rust crates cross cleanly, C dependencies are the exception to check
```

The aarch64 linker config (without it the build dies in the host compiler; `cargo check` does not link and will not catch it):

```toml
# my-app/.cargo/config.toml
[target.aarch64-unknown-linux-gnu]
linker = "aarch64-linux-gnu-gcc"
```

On Windows and Linux hosts the native build is the default `cargo build --release`. Painter: `wgpu` is eframe's default renderer — it has been the default since eframe 0.32 and is in the default feature set of eframe 0.38.1, so a default scaffold builds the wgpu stack. `glow` is opt-in only: enable the `glow` feature and select it via `NativeOptions::renderer`. The choice changes the system-library and driver surface — record it in the app README and do not switch it casually.

Android:

The Android route has three load-bearing pieces the scaffold must actually contain — a library target, an Android entry point, and a packager. The scaffold above is a bin crate; Android loads a library, so:

1. **Library target.** In `Cargo.toml`, the `[lib]` section from the layout (`crate-type = ["cdylib", "rlib"]`), plus the android-activity backend as a *target-gated* dependency — never in the main `[dependencies]`, where it would apply to every target:

```toml
[target.'cfg(target_os = "android")'.dependencies]
eframe = { version = "0.38", features = ["android-game-activity"] }
winit = { version = "0.30", features = ["android-game-activity"] }    # for the AndroidApp type
# Backend choice is load-bearing (proven 2026-12-30, primo): eframe's default features include
# `accesskit`, and eframe 0.38.1 hard-errors "`accesskit` feature is only available with
# `android-game-activity`" when `android-native-activity` is combined with those defaults.
# Use android-game-activity as taught here, OR drop accesskit/default features for native-activity.
```

2. **Entry point.** `src/lib.rs` holds the crate root and the Android entry (this is the shape of egui's own `hello_android` example from the eframe Android support work):

```rust
pub mod app;

#[cfg(target_os = "android")]
#[unsafe(no_mangle)]
fn android_main(app: winit::platform::android::activity::AndroidApp) {
    let options = eframe::NativeOptions {
        android_app: Some(app),
        ..Default::default()
    };
    eframe::run_native(
        "my-app",
        options,
        Box::new(|_cc| Ok(Box::new(app::HelloApp::default()))),
    )
    .expect("eframe failed to run on Android");
}
```

`src/main.rs` stays the desktop entry; the same `HelloApp` serves both.

3. **Packaging.** `cargo-apk` (the packager egui's Android example uses) reads its manifest configuration from `[package.metadata.android]` in `Cargo.toml` and produces the APK from the cdylib:

```bash
# Android SDK + NDK installed; ANDROID_HOME / ANDROID_NDK_HOME set.
# UNTESTABLE-HERE on a seat without SDK/NDK/Java: the steps are complete, the build cannot run there.
rustup target add aarch64-linux-android armv7-linux-androideabi
cargo install --locked cargo-apk
cargo apk build --lib --release   # APK under target/release/apk/
```

Release signing is configured under `[package.metadata.android.signing.release]` in `Cargo.toml`; its passwords come from the `CARGO_APK_RELEASE_KEYSTORE_PASSWORD` / `CARGO_APK_RELEASE_KEY_PASSWORD` environment variables (estate password store at build time), never from committed files, and the produced APK is verified with `apksigner verify`. The named alternative for a hand-rolled Gradle project: `cargo ndk -t arm64-v8a -t armeabi-v7a build --release --lib` (cargo-ndk) builds the same cdylib into the project's `jniLibs`, and the project's own Gradle step assembles and signs the APK. Traps: enabling an android-activity feature in the desktop build (gate it by target, as above); `main` vs the Android entry symbol mismatch (there is no `main` on Android — `android_main` is the entry); soft-keyboard and inset handling absent by default — build them or scope them out, in writing.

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
cargo build --release
cargo apk build --lib --release   # only when Android is in scope; plus apksigner verify on the produced APK
```

The Android claim requires the packaged, signed APK — a compiled `.so` alone is not an Android release.

## Pitfalls

- **Unconditional repaint** — a busy-loop GUI burning a core. Catch: explicit repaint requests, `request_repaint_after` for periodic work, bounded by named constants.
- **Rules inside ui()** — untestable, display-bound logic. Catch: `logic.rs` holds the rules; `ui()` renders and dispatches.
- **Android maturity blur** — desktop confidence carried over to the android-activity route. Catch: the platform table's label repeats in the release notes; keyboard/inset/lifecycle gaps are built or scoped out by name.
- **Painter switch as an afterthought** — glow vs wgpu changes drivers and system libraries per platform. Catch: one painter, chosen at scaffold, recorded.
- **Corrupt persistence panic** — a damaged saved state crashing startup. Catch: fall back to defaults on any decode failure, proven by an adversarial test.

## Dynamic tool loading

Default surface: shell, editor, cargo, rustup. cargo-xwin loads only for the Windows-from-Linux route; cargo-apk (or cargo-ndk for the Gradle route) and the Android SDK/NDK load only for Android builds.

## Outputs

- Artefact: the egui app scaffold, its platform builds and the signed Android APK, landed in the project tree the procedure names.
- Verification: cargo build/test output per target and, for Android, the apksigner verification of the packaged APK; a change without that output on the record is not done.
- Failure output: the failing gate's log excerpt and the named pitfall or failure-catalogue entry it matches, reported before any retry.

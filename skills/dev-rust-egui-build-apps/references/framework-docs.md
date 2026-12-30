# Framework docs distilled — egui / eframe

Source: egui and eframe documentation (docs.rs/eframe 0.38.1 API docs and Cargo feature list, the eframe_template repository as the reference app shape, docs.rs/egui).
docs_version: eframe 0.38.1 crate documentation (docs.rs, verified 2026-12-30; 0.38.1 is the current release on crates.io)

## Build system

- `egui` is the immediate-mode GUI library; `eframe` is its framework crate: it owns the window (via winit/glutin through egui-winit), the event loop and the painter, and calls the app's `update()` each frame. A desktop app is a plain cargo binary calling `eframe::run_native`.
- Painters: `wgpu` (via egui-wgpu) is eframe's default renderer — the default since eframe 0.32 and a member of the default feature set in 0.38.1. `glow` (OpenGL, via egui_glow) is an opt-in feature only, selected at runtime via `NativeOptions::renderer` when enabled. The choice fixes the graphics stack for every platform.
- Persistence is an eframe feature: state serialised with `set_value`/`get_value` (ron) under a storage backend per platform.

## Platform model

- Desktop (Windows, Linux, macOS) is the first-class target; the same crate also compiles to WASM for the web, which is outside this skill's platform set.
- Android: eframe exposes the Cargo features `android-native-activity` and `android-game-activity`, which select winit's android-activity backend (NativeActivity or GameActivity). The crate builds as a library (`[lib] crate-type = ["cdylib", "rlib"]`) whose entry point is `#[unsafe(no_mangle)] fn android_main(app: AndroidApp)`, which passes the `AndroidApp` to eframe via `NativeOptions::android_app` and calls `run_native` — the shape of egui's own `hello_android` example. The android-activity dependency is target-gated (`[target.'cfg(target_os = "android")'.dependencies]`). Packaging that library into an APK (manifest, resources, signing) is done by cargo-apk from `[package.metadata.android]`, or by cargo-ndk plus a hand-rolled Gradle project — there is no eframe-maintained Android template, and platform integration beyond windowing and GL (soft keyboard, insets, intents, storage) is the app's own work.

## Packaging

- Desktop: the cargo binary per target triple; installers are a project addition, not an eframe feature.
- Android: `cargo apk build --lib` produces the APK from the cdylib (manifest from `[package.metadata.android]`); the cargo-ndk route instead produces the per-ABI libraries for a hand-rolled Gradle project, whose build tools assemble and align the APK.

## Signing

- Android release APKs sign with a keystore in the packaging step (apksigner); credentials are build-time inputs, never committed. Desktop binaries carry no framework signing.

## Traps

- The android-activity feature must be enabled only for Android builds; it changes the entry-point contract.
- Immediate-mode means the app requests repaints; continuous repaint is a resource defect.
- egui measures text with its own font machinery; custom fonts are bundled assets, configured at startup in `CreationContext`.

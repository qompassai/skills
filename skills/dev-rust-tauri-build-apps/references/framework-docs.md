# Framework docs distilled — Tauri 2

Source: Tauri documentation, v2 (tauri.app — prerequisites, develop, mobile and distribute guides) and the tauri-apps/tauri repository.
docs_version: Tauri 2 (docs v2)

## Build system

- Two halves: a web frontend (any static-output framework, or a Rust-to-WASM frontend) and a Rust core crate in `src-tauri/`. The Tauri CLI (`cargo tauri`) orchestrates both: `beforeDevCommand` / `beforeBuildCommand` run the frontend build, then the CLI compiles the core and bundles frontend assets into the binary.
- `tauri.conf.json` is the single config of record: product name, reverse-DNS `identifier`, window definitions, `bundle.targets`, updater and per-platform sections. `tauri-build` runs as a build script and validates the config at compile time.
- IPC: the frontend invokes `#[tauri::command]` Rust functions. Tauri 2 gates every command and plugin API behind the capabilities/permissions model — a capability file grants named commands to named windows/platforms; ungranted calls fail.

## Platform model

- Desktop: Windows (WebView2), Linux (WebKitGTK), macOS (WKWebView). The UI is always the system WebView; the core is always native Rust. There is no bundled browser engine.
- Mobile is first-class in Tauri 2: `cargo tauri android init` / `cargo tauri ios init` generate native projects (`src-tauri/gen/android` in Kotlin, `gen/apple` in Swift). The Rust core compiles as a library loaded by the native shell; `#[cfg_attr(mobile, tauri::mobile_entry_point)]` marks the entry. Mobile plugins implement platform APIs in Kotlin/Swift behind the same command surface.
- Android minimum SDK and target SDK are set in the generated Android project; the NDK builds the Rust library for each Android ABI.

## Packaging

- Desktop: `cargo tauri build` produces the binary plus the bundle targets enabled in config — MSI and NSIS on Windows; deb, rpm and AppImage on Linux.
- Android: `cargo tauri android build` produces an APK (direct install) and an AAB (store upload) from the generated Gradle project.
- Cross-building desktop targets uses the ordinary Rust target machinery plus, for Windows MSVC from Linux/macOS, cargo-xwin supplying the MSVC CRT and Windows SDK headers/libraries to clang/lld.

## Signing

- Android release builds sign through the generated Gradle project: `gen/android/keystore.properties` (`password`/`keyAlias`/`storeFile`, never committed) loaded by a `signingConfigs` release block in `gen/android/app/build.gradle.kts`, which reads the single `password` key into both Gradle properties (`keyPassword = keystoreProperties["password"]`, `storePassword = keystoreProperties["password"]`). There is no keystore environment variable in Tauri's mechanism.
- Windows code signing and macOS notarisation are distribution steps performed with the user's certificates; the CLI exposes the certificate thumbprint / signing identity settings, and an unsigned installer is an internal artefact only.

## Traps

- Linux build hosts need the prerequisites page's Debian/Ubuntu set installed before the first build (libwebkit2gtk-4.1-dev, build-essential, curl, wget, file, libxdo-dev, libssl-dev, libayatana-appindicator3-dev, librsvg2-dev); without them the build dies in the gdk-sys/webkit2gtk-sys pkg-config probes.
- WebKitGTK is a Linux runtime dependency: an AppImage or deb does not remove the host's need for a compatible WebKitGTK.
- Capabilities are per window and per platform; a grant that works on desktop does not automatically exist on mobile.
- Not every official plugin supports mobile; check each plugin's platform support before designing a feature on it.
- The generated Android/iOS projects are checked in and editable; regenerating with `init` overwrites native edits.

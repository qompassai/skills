# Wails — distilled framework docs

Source: Wails documentation — v3 docs (v3.wails.io, including the mobile overview/guide and installation pages), the v3.0.0 release notes, and v2 docs (v2.wails.io).
Version distilled: Wails v3.0.0 (desktop stable line) and Wails v2. docs_version: wails-v3.0.0+v2

## Build system

- v3: CLI is `wails3` (`github.com/wailsapp/wails/v3/cmd/wails3`); apps are scaffolded with `wails3 init -n <name> -t <template>` (`wails3 generate template` AUTHORS a new project template — it does not create an app); projects carry a `Taskfile.yml` and a `build/` directory; `wails3 dev` is the live loop, `wails3 task build` the build entry. Requires a current Go toolchain (v3.0.0 built with Go 1.26 per its release notes).
- v2: CLI is `wails`; config is `wails.json`; `wails dev` / `wails build` (flags include `-nsis`, `-platform`).
- Both lines generate Go↔JS bindings from bound Go methods/services; the frontend build output is embedded (`go:embed`) into the binary.

## Platform model

- Desktop: Windows (amd64, arm64), macOS, Linux (amd64, arm64) — stable in v3.
- Rendering: the system WebView on every platform — WebView2 (Windows), WKWebView (macOS), WebKitGTK (Linux; v3 defaults GTK4 + WebKitGTK 6.0). No browser is bundled.
- Builds are CGO builds: WebView glue is native code on every platform.
- Mobile (v3): the same `main.go` and frontend can target iOS and Android (Android: WebView + `WebViewAssetLoader`, Go compiled via the NDK as a shared library). **The v3 documentation marks mobile EXPERIMENTAL; the release notes state it is not covered by the stability promise.** iOS requires macOS + Xcode; Android requires SDK + NDK + JDK.

## Packaging

- Windows: single `.exe`; NSIS installer as a packaging step.
- Linux: single binary; distribution packaging (.deb, AppImage) is the app's own step. WebKitGTK runtime is a target dependency.
- Mobile packaging exists only inside the experimental mobile support.

## Signing

- Desktop artefacts are unsigned by default; Windows installer signing for distribution is user-side.
- No supported Android signing story is taught: the cell is experimental (see Platform model).

## Traps

- Empty or stale embedded `frontend/dist` → blank window.
- WebKitGTK major version differs between build and target machines.
- CGO disabled or missing target C toolchain → link failure on every cross build.
- Treating experimental mobile as a roadmap commitment — the docs explicitly withhold the stability promise.

# Fyne — distilled framework docs

Source: Fyne documentation (developer.fyne.io — started, cross-compiling, packaging pages) and the fyne-cross project documentation (github.com/fyne-io/fyne-cross).
Version distilled: Fyne v2 (module fyne.io/fyne/v2), fyne-cross v1. docs_version: fyne-v2

## Build system

- Standard Go modules. The `fyne` CLI (`fyne.io/fyne/v2/cmd/fyne`) provides `package`, `bundle`, `install`, `release` helpers; `go build` alone produces an unpackaged binary.
- Metadata of record is `FyneApp.toml` in the module root: name, ID, version, build number, icon.
- fyne-cross wraps cross builds in prepared container images (MinGW for Windows, NDK for Android, Linux toolchains) and writes to `fyne-cross/dist/<target>/`.

## Platform model

- Targets: Windows, macOS, Linux (x86_64, 386, arm, arm64), Android (arm, arm64, 386, amd64), iOS (macOS hosts only), FreeBSD.
- Rendering is OpenGL over Fyne's own widget set — consistent across platforms, not native widgets, not a WebView.
- Android: the Go code compiles to a shared library packaged in an APK with Fyne's activity; a real native app.

## Packaging

- `fyne package -os <target>` produces the platform package (`.app`/`.exe` folder, Linux tarball with `.desktop` and icon, Android APK).
- fyne-cross commands: `fyne-cross windows|linux|android|darwin [-arch ...] [-app-id ...]`.
- Linux packages assume target runtime libraries: OpenGL, X11 or Wayland stack.

## Signing

- Android release signing: the `fyne release` command only — `fyne release -os android -keyStore <file> -keyStorePass <pw> -keyName <alias> -keyPass <pw>`. `fyne package` has NO keystore flags. Verify with `apksigner verify`. Passwords are build-time secrets.
- Windows public-distribution release packaging is a Windows-host step (fyne-cross documents this limit); signing there is user-side.

## Traps

- CGO is mandatory: `CGO_ENABLED=1` and a target `CC` for every cross build. This is the framework's real cross-compilation cost, unlike pure-Go programs.
- Host prerequisites for native builds: C compiler plus GL/X11 development packages.
- Packaging reads `FyneApp.toml` and `Icon.png` from the working directory — run from the module root.

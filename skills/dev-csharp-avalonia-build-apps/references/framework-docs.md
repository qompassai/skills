# Avalonia — distilled framework docs

Source: Avalonia documentation (docs.avaloniaui.net), supported-platforms page and platform guides for Linux and Android.
Version distilled: Avalonia 11 (v11.docs.avaloniaui.net). docs_version: avalonia-11

## Build system

- Templates ship as a NuGet template pack, installed PINNED to the 11 line: `dotnet new install Avalonia.Templates::11.3.8`; templates include `avalonia.app`, `avalonia.mvvm`, and `avalonia.xplat` (shared project + Desktop / Android / Browser / iOS heads). The unversioned install delivers Avalonia 12 (net11.0 heads; Android bootstrap is the non-generic activity plus `AvaloniaAndroidApplication<TApp>`, and `CreateAppBuilder` is gone) — that line is NOT what this skill teaches. Docs-watch position: this skill stays on Avalonia 11 until a deliberate Avalonia 12 re-distill replaces it.
- Desktop heads are plain .NET executables published per runtime identifier with `dotnet publish -r <rid> --self-contained`.
- The Android head is a .NET for Android project (`net9.0-android`) using the `Avalonia.Android` package; entry point derives from the generic `AvaloniaMainActivity<TApp>`.

## Platform model

- Supported: Windows, macOS, Linux (x64 and ARM64, including Raspberry Pi-class boards), iOS, Android, WebAssembly (browser head).
- Avalonia renders controls itself with Skia — consistent rendering across platforms, not native widgets. Linux windowing targets X11; embedded routes use DRM/framebuffer backends.
- Android support follows the .NET for Android lifecycle; the app is a real Android application (activity + Avalonia view), not a WebView.

## Packaging

- Desktop: self-contained publish folder per RID; distribution wrapping (installer, AppImage, .deb, flatpak) is the app's own packaging step.
- Linux runtime dependencies: fontconfig, freetype, libX11 stack for X11, GL/EGL for hardware rendering.
- Android: APK/AAB from the Android head's publish.

## Signing

- Android: the .NET for Android keystore property set, same as MAUI; verify with `apksigner verify`. Passwords come from the secret store.
- Desktop: unsigned by default; Windows installer signing for distribution is user-side.

## Traps

- Publish without `-r` produces a host-architecture artefact regardless of intent.
- RID-specific native assets (Skia) restore only when the RID is in the publish/restore.
- Linux text rendering fails soft (missing glyphs) when fonts/fontconfig are absent on the target.

# Framework docs, distilled — dev-c-gtk-build-apps

Source: GTK project documentation — gtk.org (Windows installation) and docs.gtk.org (Gtk 4.0: Building GTK, API reference)
Version distilled: GTK 4 (docs.gtk.org/gtk4) — distilled 2026-12-30
Distilled: project clean-room condensation of the framework's primary documentation, written to be usable with the network down. Not a copy of the source text.

## Build system
Meson + Ninja is GTK's own build system and the app-level default. Dependencies are found with pkg-config: `dependency('gtk4')` in Meson resolves `gtk4.pc`. GTK itself builds GLib, Cairo, Pango, then GTK, in that order. Build types: `plain`, `debug`, `debugoptimized`, `release`; GTK enables extra debugging in debug-flavoured types. `gnome.compile_resources()` compiles `.gresource.xml` bundles; `glib-compile-schemas` compiles GSettings schemas that must ship with the app.

## Platform model
GDK backends select the windowing system: Wayland and X11 on Linux, Win32 on Windows. Linux is the first-class platform. On Windows there is no official end-user GTK installer: developers install the stack via MSYS2 packages (`mingw-w64-ucrt-x86_64-gtk4`) or build it with gvsbuild for MSVC consumption, and the application bundles the runtime itself. docs.gtk.org lists an `android-backend` among the GDK backends (experimental, GTK 4.18+), and a third-party builder (gtk-android-builder) builds real Android apps on it; it is still not an SDK, packaging route, or supported Android app target in GTK itself.

## Packaging
Windows: one install prefix/folder containing the `.exe`, all GTK-stack DLLs, `share/glib-2.0/schemas` (compiled), the icon theme, and a `settings.ini` where a theme must be forced. Linux: distro package, AppImage, or Flatpak per project. aarch64: same forms, cross-built with a Meson cross file and a sysroot-scoped pkg-config.

## Signing
GTK imposes no signing of its own. Windows code signing for distribution is a platform/user act on the finished bundle; Linux packages sign per the distro/flatpak route chosen. No Android artefact exists to sign.

## Traps
- pkg-config resolving the host GTK in a cross build (fix: sysroot-scoped wrapper, read the Meson log).
- Schemas/icons missing at runtime on a clean Windows machine (fix: bundle them, test in a clean prefix).
- Assuming GTK 3 API shapes: GTK 4 is API/ABI incompatible with GTK 3; several GTK 3 widgets do not exist in GTK 4.

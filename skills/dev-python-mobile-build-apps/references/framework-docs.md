# Framework docs distilled — Kivy/buildozer and BeeWare Briefcase

- Sources: Kivy documentation (kivy.org/doc) and buildozer / python-for-android documentation (buildozer.readthedocs.io, python-for-android.readthedocs.io); BeeWare Briefcase documentation (briefcase.readthedocs.io) and Toga documentation
- docs_version: Kivy 2.3.x series documentation with buildozer docs, and Briefcase documentation, both as consulted 2026-12-30
- Distilled: 2026-12-30. Project-authored condensation; work from this offline, consult the sources for depth.

## Kivy + buildozer

- Build system: buildozer drives python-for-android. `buildozer.spec` declares title, package name/domain, version, requirements, permissions, orientation, `android.archs` and the release artefact form. Entry point is `main.py` at the project root.
- Platform model: Kivy is a Python UI toolkit drawing its own widgets with OpenGL ES on every platform (Android, Windows, Linux, macOS). The Android package bundles a cross-compiled CPython and the app's dependencies; native-code requirements need python-for-android *recipes*.
- Packaging: `buildozer android debug` / `android release` produce the APK (AAB form selectable in current buildozer via the release artefact setting). Builds run on Linux hosts (macOS supported by the toolchain; Windows via WSL2/VM).
- Signing: debug builds use an auto-generated debug key. Release builds must be signed with the developer's keystore (buildozer signing options / apksigner) before distribution.
- Traps: first build downloads SDK/NDK only and cross-compiles CPython (long) — buildozer does NOT download a JDK, so a host JDK (17+, `JAVA_HOME` set) is a prerequisite; a requirement without a recipe fails late; Kivy UI is not the platform's native widget set.

## BeeWare Briefcase (+ Toga)

- Build system: project configured in `pyproject.toml` under `[tool.briefcase]`; workflow is `briefcase new`, then `briefcase dev`, then per-platform `briefcase create <platform>`, `briefcase build`, `briefcase run`, `briefcase package`.
- Platform model: Toga is a Python interface to native platform widgets — Android widgets on Android, native controls on Windows, GTK on Linux. Briefcase packages the same codebase per platform.
- Packaging: Windows — app plus system installer package; Linux — system package for the host distro family (with Flatpak/AppImage options per Briefcase support); Android — Briefcase generates a Gradle project embedding CPython via Chaquopy, and `briefcase package android` produces the store artefact.
- Signing: Android release packaging takes the project's keystore and alias (`briefcase package android --keystore ... --key-alias ...`) and emits a signed AAB for the Play Store. Briefcase provisions its own JDK and Android SDK.
- Traps: Toga's widget vocabulary is the common native subset — exotic custom drawing belongs to the Kivy route; Linux packaging is bound to the build host's distro family and architecture (aarch64 artefacts need an aarch64 host); Briefcase is not a packager for Kivy apps. The Linux desktop dev loop (`briefcase dev`) needs the distro's GTK system packages installed on the host first (Debian/Ubuntu: `gir1.2-gtk-3.0`, `libcanberra-gtk3-module`, `libgirepository1.0-dev`, `libgirepository-2.0-dev`, and the rest of the PyGObject dependencies) — a sudo host act Briefcase cannot do for you. Version drift is the trap: Briefcase 0.4.8 demands `libgirepository-2.0-dev` where older generations used the 1.0 package, so the set names both.

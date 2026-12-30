# Framework docs, distilled — dev-cpp-qt-build-apps

Source: Qt 6 documentation — doc.qt.io/qt-6 (Qt for Android: building from source, building projects from the command line, publishing to Google Play; Qt CMake project setup)
Version distilled: Qt 6.12 documentation (doc.qt.io/qt-6) — distilled 2026-12-30
Distilled: project clean-room condensation of the framework's primary documentation, written to be usable with the network down. Not a copy of the source text.

## Build system
CMake is Qt 6's build system (qmake is legacy). Project setup: `qt_standard_project_setup()`, targets via `qt_add_executable`, QML via `qt_add_qml_module`, deployment via `qt_generate_deploy_app_script` / the platform deploy tools. Cross builds are two-Qt builds: a host Qt provides the build tools (`moc`, `rcc`, `uic`, `androiddeployqt`); the target Qt provides the libraries. Qt's per-kit wrapper `qt-cmake` pre-loads the right toolchain — prefer it over hand-written toolchain files.

## Platform model
Desktop: Widgets or Quick/QML rendering natively per platform; deploy tools collect the platform plugin, image-format plugins and TLS backend — a binary without its plugins is not a deployment. Android: Qt for Android is a full Qt build for Android ABIs (`arm64-v8a`, `armeabi-v7a`, `x86`, `x86_64`) requiring a host Qt, the Android SDK, an NDK of the version the Qt kit documents, and a JDK for the Gradle packaging step. The app is packaged by Gradle around the Qt libraries plus a Java entry (`QtActivity`); the UI is Qt-rendered native code, not a WebView. Multi-ABI packages: `QT_ANDROID_BUILD_ALL_ABIS` or the `QT_ANDROID_ABIS` target property. Linux aarch64: no official prebuilt target kit — cross-build Qt from source with `-qt-host-path` and a suitable `-xplatform`, or consume the target distro's Qt inside a sysroot.

## Packaging
Windows: `windeployqt` into the bundle folder, then installer/portable zip per project. Linux: bundle with the Qt libraries/plugins or a distro package. Android: CMake targets `apk` and `aab` in the configured build directory produce the packages through Gradle.

## Signing
Android release: signing is switched on with the CMake properties `QT_ANDROID_SIGN_APK` / `QT_ANDROID_SIGN_AAB` (and the keystore path/password properties Qt's publishing guide names); Google Play requires a signed AAB with a consistent upload key. Verify with the SDK's `apksigner verify --print-certs`. Windows signing is a platform/user act.

## Traps
- Host Qt leaking into a target configure via `CMAKE_PREFIX_PATH` (fix: per-target build dirs, read the configure log).
- NDK newer than the Qt kit supports (fix: the kit's documented NDK is the pin).
- Debug-signed APK treated as a release (fix: the gate verifies the release certificate).
- Missing plugins at runtime on a clean machine (fix: deploy tool into a clean dir, run there).

# Framework docs, distilled — dev-cpp-android-ndk-build-apps

Source: Android Developers NDK documentation — developer.android.com/ndk (guides: stable APIs, CMake toolchain, native activity; API reference: Native Activity, Native Window)
Version distilled: Android NDK developer guides + API reference (developer.android.com/ndk) — distilled 2026-12-30
Distilled: project clean-room condensation of the framework's primary documentation, written to be usable with the network down. Not a copy of the source text.

## Build system
Two supported native build routes: CMake (the project default) and the legacy `ndk-build`. CMake consumes the NDK's own toolchain file, `$NDK/build/cmake/android.toolchain.cmake`, driven by variables: `ANDROID_ABI` (`arm64-v8a`, `armeabi-v7a`, `x86_64`, `x86`), `ANDROID_PLATFORM` (the API level, e.g. `android-26`), `ANDROID_STL` (`c++_static`, `c++_shared`, `system`), `ANDROID_ARM_MODE`, and the toolchain prefix/host tag derived from the NDK layout (`toolchains/llvm/prebuilt/<host>-x86_64`). Gradle's `externalNativeBuild` runs this CMake configure per ABI during packaging; the same configure runs by hand for tests and CI. The NDK version is a toolchain pin: compiler, sysroot and API stubs all move with it.

## Platform model
The app is an Android package (APK/AAB) whose native shared libraries are loaded by an activity. Entry models: `NativeActivity` — the framework calls `ANativeActivity_onCreate`; with the native-app-glue this becomes `android_main(struct android_app*)` and a loop consuming `APP_CMD_*` lifecycle events and input events; or a Kotlin/Java activity that loads the library and calls JNI functions. Stable C APIs (link `libandroid`, and `libnativewindow` for the newer Native Window surface): Native Window (`ANativeWindow`), Native Activity, Asset, Configuration, Input, Looper, Choreographer, Sensor, Storage, Native Hardware Buffers. API availability is gated by the `ANDROID_PLATFORM` level chosen at build time: calling above it links but fails on older devices. Host machines: the NDK ships host toolchains for Linux and Windows (project route uses Linux hosts); the artefact only ever runs on Android.

## Packaging
Gradle assembles the APK (`assembleRelease`) or AAB (`bundleRelease`) embedding `lib/<abi>/lib<app>.so` per ABI. Native libraries on current Android must meet the 16 KB page-size alignment requirement — check the pinned NDK's documented flags. Keep the unstripped `.so` from the build directory for every release: field tombstones are symbolicated with `ndk-stack` against it.

## Signing
Release packages are signed from the Gradle signing config with a keystore held outside the repo (upload key for Play AABs). Verify APKs with the SDK build-tools `apksigner verify --print-certs`; a debug-signed package is a test artefact only.

## Traps
- Calling an NDK API above `ANDROID_PLATFORM` (runtime failure on older devices).
- Ignoring lifecycle commands (`APP_CMD_INIT_WINDOW`, `APP_CMD_DESTROY`, pause/resume) — leaks and dead apps on rotation/backgrounding.
- `c++_shared` chosen but the runtime library not packaged.
- Mixing ABIs or STLs across libraries in one package.
- Shipping only stripped libraries, leaving crashes unsymbolicatable.

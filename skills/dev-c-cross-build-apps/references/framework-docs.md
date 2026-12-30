# Framework docs, distilled — dev-c-cross-build-apps

Source: Meson documentation (mesonbuild.com — Cross compilation, Cross files) and CMake documentation (cmake.org — cmake-toolchains manual, Cross Compiling for Android)
Version distilled: Meson cross-file reference + CMake toolchain manual (CMake 3.x) — distilled 2026-12-30
Distilled: project clean-room condensation of the framework's primary documentation, written to be usable with the network down. Not a copy of the source text.

## Build system
Two file formats carry all cross facts. A **Meson cross file** is INI with `[binaries]` (compiler, ar, strip, pkg-config, exe_wrapper), `[host_machine]` (system, cpu_family, cpu, endian — the TARGET in Meson terms), `[properties]` (sys_root, pkg_config_libdir, needs_exe_wrapper) and optionally `[built-in options]`. A native file (`--native-file`) describes the build machine; confusing the two is the classic error. A **CMake toolchain file** is CMake script loaded before any project via `-DCMAKE_TOOLCHAIN_FILE=` (or `--toolchain`); it sets `CMAKE_SYSTEM_NAME`/`CMAKE_SYSTEM_PROCESSOR` (their presence is what makes CMake consider the build cross-compiling), compilers, `CMAKE_SYSROOT`, and `CMAKE_FIND_ROOT_PATH` with the four `FIND_ROOT_PATH_MODE_*` variables (PROGRAM: NEVER or BOTH; LIBRARY/INCLUDE/PACKAGE: ONLY for strict sysroot builds).

## Platform model
Three machines are always in play: build (runs the compiler), host/target (runs the artefact), and for dependency resolution the sysroot that stands in for the target filesystem. Cross-built test executables cannot run on the build machine: Meson uses `exe_wrapper` (qemu-user, wine, adb scripts); CMake/CTest uses a test command wrapping the same executors, or the tests are not run.

## Per-target facts
- Windows: MinGW-w64 triple `x86_64-w64-mingw32`; Meson host system `windows`; CMake `CMAKE_SYSTEM_NAME=Windows`, RC compiler `x86_64-w64-mingw32-windres`.
- Linux aarch64: triple `aarch64-linux-gnu`; target pkg-config must be sysroot-scoped (`PKG_CONFIG_LIBDIR`, `PKG_CONFIG_SYSROOT_DIR`) or CMake find-root modes ONLY.
- Android: compilers are the NDK Clang wrappers named `<triple><API>-clang` (e.g. `aarch64-linux-android26-clang`); CMake route of record is the NDK's own `build/cmake/android.toolchain.cmake` with `ANDROID_ABI`, `ANDROID_PLATFORM`, `ANDROID_STL`.

## Packaging and signing
The cross files produce binaries/libraries only. Windows bundles collect the target DLLs beside the exe (signing is a platform/user act); Linux bundles package per project; Android native output becomes an app only through Gradle packaging plus keystore signing (`apksigner` verification).

## Traps
- Reconfiguring one build directory for another target (cached toolchain) — one directory per target.
- Host libraries leaking through default find paths — the sysroot discipline above exists because this is the default failure.
- Unpinned toolchain versions (NDK, MinGW, sysroot) — pin them in the repo.
- Reporting cross tests as passed when no executor ran them.

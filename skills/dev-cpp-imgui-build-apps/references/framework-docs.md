# Framework docs, distilled — dev-cpp-imgui-build-apps

Source: SDL3 documentation — wiki.libsdl.org (SDL3 README-android, README-cmake, Android page) and the Dear ImGui project documentation (ocornut/imgui: docs/BACKENDS.md, examples)
Version distilled: SDL 3.x wiki + Dear ImGui backends docs — distilled 2026-12-30
Distilled: project clean-room condensation of the framework's primary documentation, written to be usable with the network down. Not a copy of the source text.

## Build system
Dear ImGui has no library build of its own in the project route: its sources are vendored and compiled into the app — core files `imgui.cpp`, `imgui_draw.cpp`, `imgui_tables.cpp`, `imgui_widgets.cpp` (plus `imgui_demo.cpp` in debug builds), exactly one platform backend (`backends/imgui_impl_sdl3.cpp` for SDL3) and one renderer backend (`imgui_impl_sdlrenderer3`, `imgui_impl_opengl3`, or `imgui_impl_vulkan`). SDL3 builds with CMake on all project platforms; apps consume it as a vendored `add_subdirectory`, via `find_package(SDL3)` (`SDL3::SDL3` target), or on Android via the SDL3 `.aar` with prefab.

## Platform model
SDL owns the window, input, and platform lifecycle; ImGui draws UI into SDL's renderer/GL/Vulkan surface each frame. Android model per SDL's README-android: Android apps are Java-hosted, so SDL ships a small Java shim (`SDLActivity`) that loads the native library and dispatches to SDL's native code over JNI; the application itself is native C++. SDL's documented requirements name an Android SDK and an NDK (the SDL version vendored sets the minimums — SDL's current README-android names SDK 36+ / NDK r28c+ and a minimum API level of 21; check the vendored copy). Two packaging shapes: copy SDL's `android-project` (Gradle project with the shim; `externalNativeBuild` points at the app CMakeLists, or sources live under `app/jni`), or consume the `.aar`.

## Packaging
Desktop: the executable plus `SDL3.dll`/shared library when SDL is shared (static SDL removes the DLL). Android: `./gradlew assembleRelease` / `bundleRelease` in `android-project`, producing the signed APK/AAB per the project's signing config, one ABI set as configured in Gradle.

## Signing
Android release signing is the Gradle signing config pointing at a release keystore held outside the repo; verify with `apksigner verify --print-certs`. A debug-key assembleRelease output is a debug artefact regardless of the task name. Windows signing is a platform/user act.

## Traps
- Desktop OpenGL renderer backend carried to Android unchanged: GLES needs the OpenGL3 backend's GLSL-ES form or the Vulkan backend.
- Assets opened by host filesystem path on Android (use SDL's storage/asset APIs).
- Host SDL found by `find_package` in a cross build (vendor SDL for cross targets).
- Demo window compiled into release builds.
- SDL/ImGui version drift: the backend files must come from the same ImGui tree as the core sources.

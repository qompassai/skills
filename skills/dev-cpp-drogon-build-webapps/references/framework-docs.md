# Framework docs, distilled — dev-cpp-drogon-build-webapps

Source: Drogon project documentation — github.com/drogonframework/drogon (README, wiki: ENG-02 Installation and the framework guides)
Version distilled: Drogon 1.8.7 (project route: Ubuntu 24.04 `libdrogon-dev 1.8.7`) — README + installation wiki, distilled 2026-12-30
Distilled: project clean-room condensation of the framework's primary documentation, written to be usable with the network down. Not a copy of the source text.

## Build system
CMake throughout. Drogon itself: clone with submodules (its network library Trantor is a submodule), `cmake -DCMAKE_BUILD_TYPE=Release`, build, install; options include `BUILD_EXAMPLES` and `BUILD_CTL` (the `drogon_ctl` code generator). Dependencies: JsonCpp, OpenSSL, zlib, Brotli, c-ares, yaml-cpp, and the client library of each database used (SQLite3, PostgreSQL, MySQL/MariaDB, Redis). Applications: `drogon_ctl create project <name>` scaffolds the app (on the Ubuntu route `drogon_ctl` ships in the separate `drogon` package, NOT in `libdrogon-dev`) (CMakeLists, `main.cc`, `config.json`, controllers/filters/models/views/plugins); `find_package(Drogon)` + `Drogon::Drogon` in the app CMake. Tests use Drogon's integrated test framework (`DROGON_TEST` cases, `drogon_test` runner) and compose with CTest.

## Platform model
Drogon is a server framework: the artefact is a long-running HTTP/WebSocket server process configured by `config.json` (listeners, thread count, upload/body limits, logging, plugins). Documented platforms: Linux, macOS, FreeBSD, OpenBSD, Haiku, Windows. There is no Android target or packaging. Windows route per the installation wiki: Visual Studio (MSVC) with dependencies supplied by Conan, keeping the Conan and CMake build types identical.

## Packaging
One directory: server binary, `config.json`, views and static files, and the shared libraries it links (on Windows, the DLL set). Run directly or under a service manager (systemd on Linux). Cross-compilation is documented as a CMake toolchain file defining `CMAKE_SYSTEM_NAME` and `CMAKE_SYSTEM_PROCESSOR`, with examples disabling examples/ctl for the target build — dependencies must be built for the target first.

## Signing
No framework signing. Windows distribution signing of the exe is a platform/user act. No mobile artefact exists to sign; TLS certificates are deployment configuration, not code signing.

## Traps
- Conan/CMake build-type mismatch on Windows (documented classic).
- Host-architecture dependencies linked into a cross build (build every dependency for the target into the sysroot).
- The upstream Docker route exists in Drogon's docs; the project does not use Docker — build natively or via Conan.
- Secrets committed in `config.json`; SQL string-built in controllers (use the ORM/models layer or parameterised queries).

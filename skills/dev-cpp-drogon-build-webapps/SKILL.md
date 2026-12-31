---
name: dev-cpp-drogon-build-webapps
description: >-
  Build a web application or HTTP/WebSocket API server in C++ with the Drogon framework: drogon_ctl project scaffolding, controllers and filters, a models layer with parameterised data access, config.json discipline, drogon_test cases under CTest, and an ASan/UBSan gate build with a live curl health check. Covers Linux x86_64 native deployment, Linux aarch64 cross-compilation with a CMake toolchain file and sysroot-built dependencies, Windows via MSVC and Conan, and states that Android is not a Drogon target, naming the Qt and NDK client skills instead. Use when scaffolding, extending, testing or cross-compiling a Drogon service. Trigger keywords: Drogon, drogon_ctl, C++ web framework, HTTP controller, filter, drogon_test, Conan Windows, aarch64 toolchain.
license: MIT
compatibility: Requires a C++ toolchain and CMake, Drogon built from source at the pinned tag (v1.8.7, submodules on) with only the named database backend ON, drogon_ctl, and a real test database of the same engine as production for the database layer's tests.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# Drogon in C++ — web application and API servers

One job: a web application or HTTP/WebSocket API server in
C++ on the Drogon framework — controllers, filters, ORM or
explicit SQL, CSP views where HTML is served — built with
CMake, run as a native server binary on Windows and Linux.
A server is not a phone app: Android is not a Drogon target
(see the table), and this skill teaches the honest split —
Drogon serves, a client app built with another skill talks
to it.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows 11 | Yes | Server `.exe` plus its DLLs and `config.json`, run as a console app or service | Native server; Drogon's Windows route is MSVC + Conan-provided dependencies per its installation docs. No installer magic is promised |
| Linux x86_64 | Yes | Server binary plus config, run directly or under systemd | Native server, first-class platform (Drogon's home ground) |
| Linux aarch64 | Yes | Same binary form, cross-built with a CMake toolchain file | Native server; Drogon documents cross-compilation via `CMAKE_SYSTEM_NAME`/`CMAKE_SYSTEM_PROCESSOR` in a toolchain file. Dependencies must exist for the target in the sysroot |
| Android | **No** | — | Not a target. Drogon's documented platforms are Linux, macOS, the BSDs, Haiku and Windows — no Android. Running a server binary under a phone terminal is not an app and not a deployment. The phone artefact is a client: `dev-cpp-qt-build-apps` or `dev-cpp-android-ndk-build-apps`, consuming this server's API |

## Dependencies and version (read before scaffolding)

Route of record: **Drogon 1.8.7**, the Ubuntu package
(`libdrogon-dev 1.8.7` on Ubuntu 24.04). The full dependency
list the package route needs — install it all BEFORE the first
configure; the generated app's `find_package(Drogon)` pulls
every one of these in through `DrogonConfig.cmake`:

```sh
sudo apt-get install drogon libdrogon-dev \
  libjsoncpp-dev libssl-dev zlib1g-dev libbrotli-dev \
  libc-ares-dev libyaml-cpp-dev uuid-dev \
  libpq-dev libsqlite3-dev libhiredis-dev libmariadb-dev
```

Second trap, at the scaffold's first command: `libdrogon-dev`
ships headers and libraries only — no `drogon_ctl` binary. The
tool is the separate `drogon` package (in the list above). The
dev package is not the ctl tool: install the list without
`drogon` and `drogon_ctl create project` is `command not found`
on a clean host.

Known trap in the 1.8.7 package: its `DrogonConfig.cmake`
calls `find_dependency(MySQL)` unconditionally, and its
`FindMySQL.cmake` only accepts a library named `mysqlclient_r`
or `mariadbclient` — MySQL 8's `libmysqlclient-dev` ships
neither name, so configure dies with "Cannot find MySQL" even
with it installed. `libmariadb-dev` (in the list above) is the
package that satisfies that finder. A project that uses NO
database should not carry this cascade at all: build Drogon
from source (drogonframework/drogon, tag `v1.8.7`, submodules
on) with the unused backends OFF, and the generated
`DrogonConfig.cmake` then never looks for them:

```sh
cmake -S drogon -B drogon/build -DCMAKE_BUILD_TYPE=Release \
  -DBUILD_MYSQL=OFF -DBUILD_POSTGRESQL=OFF -DBUILD_SQLITE=OFF \
  -DBUILD_REDIS=OFF -DBUILD_EXAMPLES=OFF
cmake --build drogon/build && sudo cmake --install drogon/build
```

Turn back ON exactly the backend the project's `db` parameter
names (`BUILD_MYSQL` / `BUILD_POSTGRESQL` / `BUILD_SQLITE` /
`BUILD_REDIS`) — one, not all four.

## Scaffold

Drogon projects are created by its own tool, `drogon_ctl`
(build Drogon once per Dependencies above, or take the pinned
package route, then):

```sh
drogon_ctl create project myapi
cd myapi
# CMakeLists.txt, main.cc, config.json, controllers/, filters/,
# models/, views/, plugins/, tests/
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build
./build/myapi        # reads ./config.json
```

Layout rules: one controller class per resource under
`controllers/` (generated with `drogon_ctl create controller
Name`), cross-cutting checks (auth, rate limits) as filters
under `filters/`, never copied into handlers; database access
behind the models layer (`drogon_ctl create model`) or an
explicit repository module — handlers never build SQL strings;
configuration in `config.json` (listeners, threads, upload
limits, log level), with secrets injected by environment or
the deployment, never committed. Views (`.csp`) only where
the app serves HTML; an API-only app has none and says so.

## Build, run, test loop

- Dev loop: build, run the binary locally, exercise the
  endpoints with `curl`. Rebuilds are CMake-incremental;
  `drogon_ctl` regenerates view code at build time — a stale
  view is a stale build directory.
- Tests: Drogon's own test framework (`drogon_test`, with
  cases registered so CTest runs them) for controller and
  filter behaviour against an in-process app, plus plain
  CTest unit tests for the logic under the handlers. The
  database layer is tested against a real test database of
  the same engine as production, or reported as untested —
  never against a mock that cannot fail the way SQL fails.
- Tests land with the feature, half validation (correct
  status, body and headers for well-formed requests) and
  half adversarial (malformed JSON, oversized bodies against
  the configured client-max-body limit, missing auth,
  injection-shaped strings into every parameter, wrong-method
  and unknown-path requests).

## Estate defaults

- **Tiger Style, C/C++ profiles.** Follow `dev-cpp-tiger-style-apply-tiger-style`
  for the code standard: bounded loops and buffers with named
  `*_MAX` constants, explicit error handling on every call that can
  fail, assertions for programmer errors, and no hidden global state.
  Ponytail applies: the smallest change that solves the problem,
  nothing speculative, no framework inside the framework.
- **Sanitizers are part of the gate, not an afterthought.** A debug
  build with AddressSanitizer and UndefinedBehaviorSanitizer runs the
  test suite before any release build is believed (flags per skill
  below).
- **Tests from day one, half validation / half adversarial.** Every
  feature lands with its tests in the same change, wired through
  CTest (`ctest --output-on-failure`) or the framework's test runner
  named below. Compose `dev-cpp-testing-write-tests` and
  `dev-cpp-fullstack-build-apps`; this skill does not restate them.
- **Toolchains pinned.** Where the estate pins a toolchain, pin it in
  the project (Nix flake at the project root, a Meson native/cross
  file, or a CMake toolchain file in the repo) — never rely on
  whatever compiler happens to be on `PATH`. No Docker, no paid
  services, free and open tooling only.

For Drogon specifically: the gate build carries
`-fsanitize=address,undefined` and the `drogon_test` suite
runs under it — a network-facing C++ server is exactly where
the sanitizer gate earns its keep. Release builds are a
separate directory with the sanitizers off, built only after
the gate passes.

Note the estate divergence from Drogon's own docs: the
upstream Docker route is not used here (no Docker in the
estate). Build Drogon and its dependencies natively or with
Conan, per platform below.

## Cross-compilation and deployment per platform

- **Linux x86_64:** native CMake build of Drogon + the app.
  Deploy the binary, `config.json`, and any views/static
  files as one directory; run under systemd with a dedicated
  user. TLS terminates in Drogon (its OpenSSL support) or at
  a reverse proxy — pick one and write it in the deployment
  notes; do not do both by accident.
- **Linux aarch64:** toolchain file per Drogon's documented
  cross-compilation shape:

  ```cmake
  set(CMAKE_SYSTEM_NAME Linux)
  set(CMAKE_SYSTEM_PROCESSOR aarch64)
  set(CMAKE_C_COMPILER aarch64-linux-gnu-gcc)
  set(CMAKE_CXX_COMPILER aarch64-linux-gnu-g++)
  set(CMAKE_SYSROOT /opt/sysroots/aarch64-linux-gnu)
  set(CMAKE_FIND_ROOT_PATH /opt/sysroots/aarch64-linux-gnu)
  ```

  Build Drogon itself and every dependency (OpenSSL,
  JsonCpp, the database client libraries, zlib, Brotli)
  for the target into that sysroot first — the trap is a
  Drogon built for aarch64 linked against host x86_64
  dependencies. Set `BUILD_EXAMPLES`/`BUILD_CTL` off for the
  target Drogon build (the host's `drogon_ctl` does codegen).
  Verify the server binary with `file`; run its tests on
  target hardware or under qemu, or report them not run.
- **Windows:** MSVC with dependencies via Conan, following
  Drogon's Windows installation route: `conan install` with
  the toolchain file Conan generates, build type matched
  between Conan and CMake (a mismatch is the classic Windows
  failure), then the app. Ship the exe, its DLLs and
  `config.json` as one folder.
- **Android:** none — see the table. The deliverable for a
  phone is the API contract plus a client built elsewhere.

## Gate

Bounded, on the host platform:

```sh
cmake -S . -B build-asan -DCMAKE_BUILD_TYPE=Debug \
  -DCMAKE_CXX_FLAGS='-fsanitize=address,undefined'
cmake --build build-asan
ctest --test-dir build-asan --output-on-failure
./build-asan/myapi & sleep 2; curl -sf http://127.0.0.1:5555/health; kill %1
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release && cmake --build build
```

(The health route and port are the project's own, from its
`config.json`; the gate uses whatever the project declares.)
Report each result from the run.

## Pitfalls

- **SQL built in handlers** — injection and untestable data
  access. Catch: models/repository layer, parameterised
  queries only.
- **Secrets in `config.json` in the repo** — Catch: config
  carries shape, deployment carries secrets.
- **Host dependencies in the aarch64 build** — Catch:
  sysroot-first dependency builds and the `file` check on
  every shipped library, not just the server binary.
- **Conan/CMake build-type mismatch on Windows** — the
  documented classic. Catch: one build type, named in both
  invocations.
- **Selling the server as the mobile app** — a Drogon
  binary is not an Android artefact. Catch: the platform
  table; ship a client skill's app against this API.

## Guardrails

- Preconditions: Drogon's Dependencies section has been read before scaffolding, and exactly the one backend the project's db parameter names is turned ON — the other three stay OFF so no unused cascade enters the build.
- Forbidden: handlers building SQL strings (database access lives behind the models layer or an explicit repository module); cross-cutting checks copied into handlers instead of filters; secrets committed in config.json; presenting a server binary as an Android app.
- Stop conditions: the pinned Drogon build fails, the database layer can only be tested against a mock that cannot fail the way SQL fails, or a gate test reports — that leg stops and is reported untested or failing, never passed.
- Owner-escalation acts: choosing the production database engine, provisioning production credentials, and any deployment are the Owner's acts; this skill builds and tests the service inside the pinned route.

## Outputs

- Artefacts: the Drogon service: the built binary with its config.json, controllers, filters, models and views per the scaffold layout, plus the test evidence.
- Homes: the drogon_ctl project tree (main.cc, config.json, controllers/, filters/, models/, views/, plugins/, tests/); gate evidence in the calling lane's record.
- Formats: CMake build against the source-built Drogon's DrogonConfig.cmake; drogon_test cases registered with CTest plus plain CTest unit tests for handler logic.
- Verification: the build compiles, the drogon_test/CTest suite passes with the half-validation / half-adversarial split exercised, and the running binary answers the exercised endpoints as reported from the run.
- Failure output: the leg that could not run named with its cause — an untested database layer reported as untested, a failing endpoint named — never a service described as verified on compilation alone.

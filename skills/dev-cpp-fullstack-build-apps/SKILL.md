---
name: dev-cpp-fullstack-build-apps
description: >-
  Build a complete C++ application end to end: service or CLI entry layer,
  domain layer, data layer, and tests wired from day one, under CMake
  discipline (presets, Ninja, pinned dependencies, warnings as errors). Covers
  project shape, layer boundaries, RAII ownership across layers, std::expected
  error flow, CTest gates, and the graphics edge via the project OpenGL and
  Vulkan Tiger Style skills. Use when starting or extending a full C++ app,
  service, or tool. Trigger keywords: full-stack C++, CMake project, C++
  service, layered architecture, new C++ app.
license: MIT
metadata:
  origin_lane: language-skills-programme-20261229
---

# C++ full-stack — build the whole app, layered, tested from day one

One job: a C++ application that builds clean, is layered so each
part can be tested without the others, and lands with its tests
already wired — not a demo with tests promised later. This skill
composes the project code standard,
`dev-cpp-tiger-style-apply-tiger-style` (C++23, explicit contracts,
RAII ownership, `std::expected` at boundaries), and adapts the
project build discipline into C++ idiom. Where the app touches
graphics, the graphics edge composes
`dev-cpp-opengl-apply-tiger-style` or
`dev-cpp-vulkan-apply-tiger-style`; this skill owns the host
application around it, not the API calls.

## Project shape

- **Build system:** CMake (3.28+) with `CMakePresets.json` —
  named presets for debug, release, and sanitizer builds; Ninja
  as the generator. One preset per configuration a gate uses, so
  a gate command is short and identical on every machine.
- **Targets, not globs:** every library and executable is an
  explicit `add_library` / `add_executable` with
  `target_sources` listed, `target_include_directories` scoped
  (PUBLIC only for headers a consumer truly needs), and
  `target_compile_features(... cxx_std_23)`.
- **Warnings are the first gate:** `-Wall -Wextra -Wconversion`
  (GCC/Clang) or `/W4` (MSVC) with warnings as errors on project
  targets. A build that warns is not done.
- **Dependencies are pinned:** FetchContent or a manifest-mode
  package manager with exact versions recorded in the repo. No
  floating branches, no system-package roulette. Every new
  dependency is named in the commit that adds it, with its
  licence.

## The layers

1. **Entry / service layer** — the thinnest layer: argument or
   request parsing, wiring, and process lifetime. For a service,
   one HTTP framework, chosen once and pinned (for example Crow
   or cpp-httplib); for a tool, a CLI entry point. This layer
   owns no business rules; it translates transport into domain
   calls and domain results back into responses or exit codes.
2. **Domain layer** — pure logic: types, invariants, and the
   operations the app exists to do. No I/O, no framework headers,
   no globals. Errors are values: functions return
   `std::expected<T, Error>` with a typed error enum; exceptions
   do not cross layer boundaries.
3. **Data layer** — persistence behind an interface the domain
   consumes: SQLite for embedded/local data, libpqxx where
   PostgreSQL is the store. SQL lives only here, parameterised,
   never string-built in the domain. Migrations are files in the
   repo, applied in order, tested like code.
4. **Tests, from day one** — a `tests/` tree and CTest wiring in
   the first commit, following `dev-cpp-testing-write-tests`:
   unit tests per domain type, integration tests across the data
   layer against a throwaway database, and one end-to-end test
   that drives the entry layer. A layer added without its tests
   is not added.

usership follows RAII throughout: resources (files, sockets,
database handles, GL/Vulkan objects at the graphics edge) are
owned by a type whose destructor releases them; raw owning
pointers do not cross a layer boundary — values, spans, string
views with a stated lifetime, or smart pointers with a named
reason.

## Procedure

1. Scaffold: presets, the four target groups (entry, domain,
   data, tests), and a trivial end-to-end test passing under
   CTest before any feature code.
2. Grow one vertical slice at a time, test-first where the
   behaviour is new (`dev-cpp-tdd-drive-development`): entry
   route → domain operation → data access → tests at each layer
   the slice touches.
3. Keep the dependency direction one-way: entry → domain ← data
   (data implements domain-facing interfaces). A domain header
   that includes a framework or SQL header is a defect; fix the
   boundary, not the include path.
4. Run the gate after every slice, not at the end.

## Gate

- `cmake --preset debug && cmake --build --preset debug` —
  clean, zero warnings on project targets.
- `ctest --preset debug --output-on-failure` — the whole suite
  passes; the count is reported, not just the exit code.
- `clang-tidy` over project sources, clean under the checks the
  Tiger Style skill names; `clang-format --dry-run -Werror`
  clean.
- Sanitizer preset (ASan+UBSan) build and CTest run clean
  before a slice is called landed.

## Pitfalls

- **The god-main** — business rules accreting in `main` or the
  request handler. Catch: the domain layer holds the rule or it
  does not ship.
- **Tests retrofitted at the end** — they ratify whatever the
  code does. Catch: the scaffold's end-to-end test exists in
  the first commit; per-slice tests land with the slice.
- **Unpinned dependencies** — a floating FetchContent tag makes
  the build a lottery. Catch: exact versions, recorded.
- **Exceptions leaking across layers** — a data-layer exception
  surfacing as a service crash. Catch: `std::expected` at every
  boundary, one translation point per layer.
- **Header sprawl** — PUBLIC includes exporting the whole tree.
  Catch: scoped include directories; a header a consumer does
  not need is PRIVATE.

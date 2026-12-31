---
name: dev-c-fullstack-build-apps
description: >-
  Build a complete application in C: entry point, domain,
  persistence, and IO layers, a disciplined CMake or Makefile
  build, and tests wired in from day one, in the estate's Tiger
  Style C idiom. Covers layered project shape, validated input at
  the entry boundary, explicit allocator ownership in the domain
  layer, bounded persistence with versioned formats, isolated
  POSIX/Linux IO adapters, and the clean-build, ctest, sanitizer,
  and clang-tidy gates. Use when starting, structuring, or
  extending a C systems program or application. Trigger keywords:
  C application, full-stack C, CMake project layout, layered C,
  build a C program.
license: MIT
compatibility: Requires a C compiler with C23 support, one build system of record (CMake, or a plain Makefile where the platform demands it), ctest, clang-tidy with the pinned Tiger Style check set, and a sanitizer-capable build (ASan/UBSan) on the development host.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# C full-stack build — systems and application programs in C

One job: build a complete C application — entry point, domain,
persistence, and IO layers, with a disciplined build system and
tests wired in from day one — in the estate's C idiom. Code
standard comes from `dev-c-tiger-style-apply-tiger-style` (safety >
performance > developer experience, explicit contracts, bounded
work, disciplined manual ownership); this skill carries the
application shape and the layering, not the style rules themselves.

## Project shape

- One build system of record: CMake (C23) with a `CMakeLists.txt`
  per layer, or a plain Makefile where the target platform demands
  it — never both driving the same artefacts. The build is
  reproducible from a clean checkout with one documented command.
- Strict warnings from the first commit: `-Wall -Wextra -Wpedantic
  -Wconversion -Wshadow`, warnings as errors in CI-class gates.
- Directory shape mirrors the layers: `src/app/` (entry),
  `src/domain/`, `src/store/` (persistence), `src/io/`,
  `include/` for public headers, `tests/` for the test suite.
  Public headers are self-contained, include-guarded, and carry
  one clear API prefix per module.

## The layers

1. **Entry / API layer.** `main()` (or the daemon/event-loop entry)
   does argument parsing, configuration loading, signal handling,
   and wiring only — no domain logic. Every external input is
   validated at this boundary into a documented status enum plus
   output parameters; nothing unvalidated crosses inward.
2. **Domain layer.** Pure, platform-free logic: types, contracts,
   bounded algorithms. No direct syscalls, no file or socket IO,
   no hidden allocation — allocation goes through an explicit
   allocator or arena parameter so ownership is visible at every
   call site. Errors are status enums, never prose, and outputs
   stay unchanged on failure unless the contract says otherwise.
3. **Persistence layer.** File or embedded-database storage
   (plain files with explicit formats, or SQLite-class embedded
   stores) behind a narrow interface: open, read, write, close,
   each with named size bounds (`*_MAX` constants), checked size
   arithmetic before allocation, and a defined on-disk format
   version. A failed write never leaves a silently truncated
   record — write to a temporary file and rename, or report the
   failure as a status.
4. **IO layer.** POSIX/Linux adapters isolated in their own
   modules: sockets, files, terminals, device files. Platform
   specifics never leak into the domain layer; an adapter is the
   only place a given syscall family appears.

## Tests from day one

The test target exists in the first build, not as a later bolt-on:
unit tests per domain module (see `dev-c-testing-write-tests` for
the suite discipline — ctest plus a unit framework, sanitizer
runs, the half-validation / half-adversarial split), and at least
one end-to-end test that runs the built binary against a fixture
input and checks its observable output. Test-first work inside a
layer follows `dev-c-tdd-drive-development`.

## Gate

- Clean build: `cmake -S . -B build -DCMAKE_BUILD_TYPE=Debug &&
  cmake --build build` with zero warnings under the strict set.
- Tests: `ctest --test-dir build --output-on-failure` — all pass.
- Sanitizer pass: a build configured with
  `-fsanitize=address,undefined` runs the same ctest suite clean.
- Static analysis: `clang-tidy` with the pinned check set named in
  `dev-c-tiger-style-apply-tiger-style` reports no findings on new
  code.

## Pitfalls

- **Domain logic in `main()` or in an IO adapter** — untestable
  and unportable. Catch: the layer rule; entry wires, adapters
  translate, the domain decides.
- **Hidden allocation in the domain layer** — ownership becomes
  guesswork and leaks follow. Catch: allocator/arena parameters,
  ownership stated in every header contract.
- **Unbounded reads from files or sockets** — a hostile or
  corrupt input becomes a memory failure. Catch: named `*_MAX`
  bounds and checked size arithmetic at the persistence/IO edge.
- **Tests added after the layers harden** — the seams are then
  wrong for testing and the suite tests implementation, not
  behaviour. Catch: the test target and one end-to-end test land
  with the first build.
- **Two build systems drifting** — artefacts differ by route.
  Catch: one build system of record; the other, if present for a
  platform, generates from it or is removed.

## Guardrails

- Preconditions: the build system of record is chosen and the strict warning set (-Wall -Wextra -Wpedantic -Wconversion -Wshadow, warnings as errors) is on from the first commit; the test target exists in the first build.
- Forbidden: domain logic in main() or in an IO adapter; hidden allocation in the domain layer; unbounded reads from files or sockets; two build systems driving the same artefacts.
- Stop conditions: the clean build warns, ctest fails, the sanitizer run reports, or clang-tidy finds on new code — the landing stops at that gate line instead of being described as passing.
- Owner-escalation acts: accepting a known gate failure as a limitation, and choosing the second build system for a platform, are the Owner's acts; this skill builds inside the gates and names failures.

## Outputs

- Artefacts: the complete application — entry, domain, persistence and IO layers — with its build files and test suite.
- Homes: src/app/, src/domain/, src/store/, src/io/, include/ and tests/ in the project, per the Project shape; gate evidence in the calling lane's record.
- Formats: CMake (C23) with one CMakeLists.txt per layer, or the single Makefile of record; on-disk persistence formats carry a defined version.
- Verification: the Gate: clean strict build with zero warnings, ctest all-pass, the ASan/UBSan build's ctest clean, and clang-tidy reporting no findings on new code.
- Failure output: the failing gate line named with its output — a warning, a failing test, a sanitizer report — never a build described as clean on a partial gate.

# Touch map — dev-cpp-fullstack-build-apps

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - std::expected<T, Error> (domain boundary error type)
binaries:
  - cmake
  - ninja
  - clang++ / g++ (C++23)
  - clang-tidy
  - clang-format
  - ctest
paths_read:
  - $PROJECT/CMakeLists.txt
  - $PROJECT/CMakePresets.json
paths_written:
  - $PROJECT/src/ (entry, domain, data targets)
  - $PROJECT/tests/
processes_services:
  - the built service binary, when the app is a service (dev runs only)
sibling_skills:
  - dev-cpp-tiger-style-apply-tiger-style (code standard composed)
  - dev-cpp-opengl-apply-tiger-style (graphics edge, when in scope)
  - dev-cpp-vulkan-apply-tiger-style (graphics edge, when in scope)
  - dev-cpp-testing-write-tests (test tree idiom)
  - dev-cpp-tdd-drive-development (test-first slices)
external_services:
  - none named in the bundle text

Dynamic tool loading: the minimal default surface is the C++
toolchain binaries named above plus the sibling skills named
above. Sanitizer, fuzzing, coverage, and graphics tooling load
only on the conditions stated in SKILL.md (a sanitizer or fuzz
build is configured, a coverage report is requested, or the
graphics edge is in scope); nothing else loads by default.

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: pending batch spot-verification

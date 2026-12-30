# Touch map — dev-cpp-tdd-drive-development

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - GoogleTest / GoogleMock (one framework per project)
  - Catch2 (alternative, never mixed in one target)
  - std::expected<T, Error> (asserted error type)
binaries:
  - cmake
  - ctest
  - clang++ / g++ (C++23)
  - clang-tidy
paths_read:
  - $PROJECT/CMakePresets.json
  - $PROJECT/tests/
paths_written:
  - $PROJECT/tests/
  - $PROJECT/src/ (production changes, GREEN step only)
processes_services:
  - none named in the bundle text
sibling_skills:
  - dev-tdd-run (agnostic parent method — this skill is its C++ idiom)
  - dev-cpp-testing-write-tests (test method in full)
  - dev-cpp-tiger-style-apply-tiger-style (code standard composed)
  - dev-cpp-fullstack-build-apps (wires the targets this loop runs in)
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

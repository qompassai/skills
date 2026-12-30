# Touch map — dev-cpp-redteam-attack-code

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - references/threat-model-cpp.md (attack-surface table)
binaries:
  - cmake
  - ctest
  - clang++ / g++ (C++23)
  - clang-tidy
  - libFuzzer (clang -fsanitize=fuzzer)
  - AFL++ (afl-fuzz, alternative)
paths_read:
  - $PROJECT/ (own code under engagement)
  - engagement record: threat model file
paths_written:
  - engagement record: threat model, fuzz corpora, minimised reproducers, sanitizer reports
processes_services:
  - none — fuzz and sanitizer runs are local bounded processes
sibling_skills:
  - security-engagement-govern-run (engagement bounds)
  - security-source-first-audit-run (audit order)
  - security-wstg-run-checklist (service surface, when in scope)
  - security-asvs-commission-review (service surface, when in scope)
  - dev-cpp-tiger-style-apply-tiger-style (standard findings are judged against)
  - dev-cpp-testing-write-tests (sanitizer preset discipline)
  - dev-cpp-tdd-drive-development (fixes land test-first, as separate work)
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

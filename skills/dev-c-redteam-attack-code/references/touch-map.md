# Touch map — dev-c-redteam-attack-code

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists and are machine-named (hatch / primo) where a concrete
path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - clang
  - cc (gcc or clang)
  - cmake
  - ctest
  - clang-tidy
paths_read:
  - $HOME/workspace/custom-skills/dev-c-redteam-attack-code/SKILL.md
paths_written:
  - the target C project's source, test, and build files (project-owned paths)
processes_services:
  - none named in the bundle text
sibling_skills:
  - dev-c-tiger-style-apply-tiger-style
  - dev-tdd-run
  - security-engagement-govern-run
  - security-source-first-audit-run
  - security-wstg-run-checklist
  - security-asvs-commission-review
  - dev-c-testing-write-tests
external_services:
  - none named in the bundle text

Dynamic tool loading: the minimal default surface is the C
compiler, the build driver (cmake/make), and the test runner named
in the skill body. Sanitizer, fuzzing, and static-analysis tools
load only on the stated conditions in the body (sanitizer gate,
fuzzing campaign, red-team cell respectively) — never by default.

provenance:
  generated_from: bundle text (author-written)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported, language-skills-programme-20261229

# Touch map — dev-csharp-tdd-drive-development

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists and are machine-named (hatch / primo) where a concrete
path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - dotnet (dotnet test, dotnet build)
  - netcoredbg (only when a RED failure cannot be read from its output, loaded on condition)
paths_read:
  - the solution and projects under development (project-local, named in the task)
paths_written:
  - test files in the mirrored *.Tests projects and the production code each cycle turns green (project-local, named in the task)
processes_services:
  - none named in the bundle text
sibling_skills:
  - dev-tdd-run (agnostic parent: the loop, seams, anti-patterns, 50/50 split — governs method)
  - dev-csharp-tiger-style-apply-tiger-style (code standard the cycles produce)
  - dev-csharp-testing-write-tests (test-writing craft: frameworks, doubles, integration)
  - dev-csharp-fullstack-build-apps (creates the solution shape the cycles run in)
  - dev-rust-tdd-drive-development (project TDD shape of record)
external_services:
  - none named in the bundle text

dynamic_loading:
  default: dotnet test (filtered per cycle, full at landing), Roslyn language server
  on_condition: coverlet for a landing coverage check; netcoredbg only when a RED failure cannot be read from its output

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported (programme gate record)

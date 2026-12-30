# Touch map — dev-csharp-testing-write-tests

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists and are machine-named (hatch / primo) where a concrete
path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - dotnet (dotnet test)
  - docker-compatible container runtime (Testcontainers, integration scope only, loaded on condition)
paths_read:
  - the solution and test projects under test (project-local, named in the task)
paths_written:
  - test projects and test files (project-local, named in the task)
processes_services:
  - throwaway Testcontainers database instances during integration runs
sibling_skills:
  - dev-csharp-tiger-style-apply-tiger-style (code standard for test code)
  - dev-csharp-tdd-drive-development (the test-first loop that consumes these tests)
  - dev-csharp-fullstack-build-apps (creates the test projects this skill fills)
  - dev-tdd-run (agnostic parent: seams, anti-patterns, 50/50 split)
  - dev-rust-testing-write-tests (project testing shape of record)
external_services:
  - none named in the bundle text

dynamic_loading:
  default: dotnet test with the solution's one framework (xUnit default, NUnit where established)
  on_condition: coverlet for coverage runs; Testcontainers for integration scope; Unity test route via the Unity sibling skill for Unity projects only

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported (programme gate record)

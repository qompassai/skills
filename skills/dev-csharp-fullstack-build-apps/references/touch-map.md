# Touch map — dev-csharp-fullstack-build-apps

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists and are machine-named (hatch / primo) where a concrete
path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - dotnet
  - dotnet-ef (migration work only, loaded on condition)
  - netcoredbg (live debugging only, loaded on condition)
paths_read:
  - global.json, Directory.Build.props, appsettings shape per project (project-local, named in the task)
paths_written:
  - solution and project files, migrations, test projects (project-local, named in the task)
processes_services:
  - the ASP.NET Core service under development (scratch configuration for smoke runs)
sibling_skills:
  - dev-csharp-tiger-style-apply-tiger-style (code standard for every C# file)
  - dev-csharp-unity-apply-tiger-style (governs a Unity client project when one is in scope)
  - dev-csharp-testing-write-tests (shape of the test projects wired in from day one)
  - dev-csharp-tdd-drive-development (test-first loop for feature work)
  - dev-tdd-run (agnostic TDD parent)
external_services:
  - none named in the bundle text (databases are local or throwaway instances named in the task)

dynamic_loading:
  default: dotnet SDK, Roslyn language server, CSharpier
  on_condition: netcoredbg for live debugging; unity CLI via the Unity sibling skill only when a Unity client is in the solution; dotnet-ef only for migration work

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported (programme gate record)

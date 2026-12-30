# Touch map — dev-powershell-testing-write-tests

What this skill touches across the project. Paths use $-variable form
wherever a variable form exists and are machine-named (hatch / primo)
where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - pwsh (PowerShell 7.x, 7.6 LTS house target)
  - Pester 5 (module, via pwsh: Invoke-Pester)
  - PSScriptAnalyzer (module, via pwsh — gate on test files only)
processes_services:
  - none; the hermetic gate requires the suite to need no network and no live service
paths_read:
  - the module/script tree under test and its existing Tests/
paths_written:
  - Tests/*.Tests.ps1 in the target project tree; TestDrive scratch only at run time
sibling_skills:
  - dev-powershell-tiger-style-apply-tiger-style (the standard the code under test follows)
  - dev-powershell-tdd-drive-development (the test-first loop these tests serve)
  - dev-tdd-run (agnostic parent of the 50/50 split)
external_services:
  - none

dynamic_loading:
  default: pwsh, Pester 5
  on_condition:
    - PSScriptAnalyzer — when the task also gates style on the test files
    - Pester code coverage — only when the brief names a coverage gate

provenance:
  generated_from: bundle text (authored with the skill)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported at authoring; central search-resolution check pending

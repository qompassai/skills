# Touch map — dev-powershell-tdd-drive-development

What this skill touches across the project. Paths use $-variable form
wherever a variable form exists and are machine-named (hatch / primo)
where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - pwsh (PowerShell 7.x, 7.6 LTS house target)
  - Pester 5 (module, via pwsh: Invoke-Pester, -FullNameFilter)
  - PSScriptAnalyzer (module, via pwsh — landing gate only)
processes_services:
  - none
paths_read:
  - the target module tree and its brief/design record (the agreed seams)
paths_written:
  - Tests/*.Tests.ps1 and the module functions under construction, in the target project tree
sibling_skills:
  - dev-tdd-run (the agnostic parent loop — governs the loop itself)
  - dev-powershell-testing-write-tests (test craft: structure, assertions, TestDrive)
  - dev-powershell-tiger-style-apply-tiger-style (the code standard for the GREEN change)
  - dev-powershell-fullstack-build-apps (the module shape the cycles build toward)
external_services:
  - none

dynamic_loading:
  default: pwsh, Pester 5
  on_condition:
    - PSScriptAnalyzer — at the landing gate, before a landing is claimed

provenance:
  generated_from: bundle text (authored with the skill)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported at authoring; central search-resolution check pending

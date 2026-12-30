# Touch map — dev-powershell-winforms-build-apps

What this skill touches across the project, in the exemplar's shape.
Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - powershell (Windows PowerShell 5.1)
  - pwsh (PowerShell 7, Windows)
  - Pester (Invoke-Pester)
  - PSScriptAnalyzer (Invoke-ScriptAnalyzer)
paths_read:
  - $PWD/MyTool.ps1, MyTool.Tests.ps1, Start-MyTool.cmd (the tool under construction)
paths_written:
  - the tool script, its tests, its launcher and README; a PS2EXE-wrapped exe only when the packaging step chooses it
processes_services:
  - the tool's own form process during dev, smoke and gate runs
sibling_skills:
  - dev-powershell-fullstack-build-apps (general PowerShell shape)
  - dev-powershell-tiger-style-apply-tiger-style (the code standard)
  - dev-powershell-testing-write-tests (Pester idiom)
external_services:
  - none required; the optional PS2EXE module is the free community module from the PowerShell Gallery, named as such when used

dynamic_loading:
  default: shell, editor, Pester, PSScriptAnalyzer
  on_condition: PS2EXE loads only for the optional wrapper packaging step; no other tooling loads by default

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml, references/framework-docs.md
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme

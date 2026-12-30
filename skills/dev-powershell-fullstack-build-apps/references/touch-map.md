# Touch map — dev-powershell-fullstack-build-apps

What this skill touches across the project. Paths use $-variable form
wherever a variable form exists and are machine-named (hatch / primo)
where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - pwsh (PowerShell 7.x, 7.6 LTS house target)
  - Pester (module, via pwsh)
  - PSScriptAnalyzer (module, via pwsh: Invoke-ScriptAnalyzer, Invoke-Formatter)
processes_services:
  - none; external APIs are reached from the built module at run time, not by this skill
paths_read:
  - the target module project tree (manifest, Public/, Private/, Data/, Tests/)
paths_written:
  - the target module project tree (module files, build.ps1, Tests/)
sibling_skills:
  - dev-powershell-tiger-style-apply-tiger-style (the code standard every function follows)
  - dev-powershell-testing-write-tests (the Pester discipline for Tests/)
  - dev-powershell-tdd-drive-development (when the build is test-led)
  - dev-tdd-run (agnostic loop behind the TDD skill)
external_services:
  - Microsoft Graph / REST APIs (named by the built app's data layer only; this skill calls none itself)

dynamic_loading:
  default: pwsh, Pester, PSScriptAnalyzer, Invoke-Formatter
  on_condition:
    - Microsoft Graph SDK cmdlets — only when the data layer targets Graph and the SDK is already present
    - SecretManagement — only when the app handles credentials
    - a TUI framework — only when the brief names an interactive front end

provenance:
  generated_from: bundle text (authored with the skill)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported at authoring; central search-resolution check pending

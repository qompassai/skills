# Touch map — dev-powershell-redteam-attack-code

What this skill touches across the project. Paths use $-variable form
wherever a variable form exists and are machine-named (hatch / primo)
where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - pwsh (PowerShell 7.x, 7.6 LTS house target)
  - Pester 5 (module, via pwsh — the attack harness)
  - PSScriptAnalyzer (module, via pwsh — supporting static pass)
processes_services:
  - local test remoting/JEA endpoint only, created and removed by the run, when the threat model names a remoting surface
paths_read:
  - the target module/script tree (the user's own code under attack)
  - run artefacts the attacks produce (logs, transcripts, canary sinks) inside the run's scratch tree
paths_written:
  - Tests/Security/*.Tests.ps1 in the target project (the attack suite)
  - the run record and finding artefacts in the engagement's named record home
sibling_skills:
  - security-engagement-govern-run (authorisation, rules of engagement)
  - security-redteam-hackerone-run (reporting discipline)
  - security-wstg-run-checklist (checklist coverage where it fits)
  - security-source-first-audit-run (the audit complement; not a substitute for executed attacks)
  - dev-powershell-tiger-style-apply-tiger-style (the standard findings map to)
  - dev-powershell-tdd-drive-development (the test-led fix route after a finding)
external_services:
  - none; attacks never run against a live tenant or third-party service

dynamic_loading:
  default: pwsh, Pester, PSScriptAnalyzer, text search over the target tree
  on_condition:
    - remoting/JEA tooling — only when the threat model names a remoting surface, against a local test endpoint
    - network capture — only under an engagement that names it

provenance:
  generated_from: bundle text (authored with the skill)
  sources: SKILL.md, skill.yaml, references/threat-model.md
  date: 2026-12-29
  verification: self-reported at authoring; central search-resolution check pending

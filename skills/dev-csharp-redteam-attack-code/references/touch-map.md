# Touch map — dev-csharp-redteam-attack-code

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists and are machine-named (hatch / primo) where a concrete
path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - dotnet (build/test of target and harness)
paths_read:
  - the in-scope target source (repos named in the engagement scope)
paths_written:
  - harness projects and payload data files (scratch/staging named in the task)
  - regression cases added to the owner's test suite on fix verification
processes_services:
  - scratch instances only: WebApplicationFactory test host, local container, or scratch Unity copy of the owner's build
sibling_skills:
  - security-engagement-govern-run (engagement governance)
  - security-wstg-run-checklist (web security testing checklist)
  - security-asvs-commission-review (ASVS review)
  - security-source-first-audit-run (source-first audit companion)
  - security-redteam-hackerone-run (engagement-level red-team method)
  - compliance-pentest-run-programme (programme-level pentest discipline)
  - dev-csharp-tiger-style-apply-tiger-style (fix standard)
  - dev-csharp-unity-apply-tiger-style (Unity project discipline when a Unity target is in scope)
  - dev-csharp-testing-write-tests (regression-suite shape for closed findings)
external_services:
  - none — third-party systems are out of scope unless a written engagement names them

dynamic_loading:
  default: source read access, dotnet, the engagement-family skills
  on_condition: network probing tools only against the named scratch instance; Unity skill only for Unity targets; fuzzing tooling only for a named parser/deserializer target with corpus and bounds stated first

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml, references/threat-model.md
  date: 2026-12-29
  verification: self-reported (programme gate record)

# Touch map — dev-python-redteam-attack-code

What this skill touches across the project. Paths use $-variable form
wherever a variable form exists and are machine-named (hatch / primo)
where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - uv
  - python3
paths_read:
  - $PROJECT/src/<pkg>/ (source-first census of attack surfaces)
  - $PROJECT/pyproject.toml and $PROJECT/uv.lock (dependency set)
paths_written:
  - $PROJECT/tests_attacks/ (the attack harness, payloads as data)
  - the engagement findings record (census, findings, dispositions)
processes_services:
  - the owner's own app, run locally in a test environment with throwaway data only — never production, never a third-party deployment
sibling_skills:
  - security-engagement-govern-run (engagement bounds and governance)
  - security-redteam-hackerone-run (reporting discipline)
  - security-wstg-run-checklist (web-surface coverage)
  - security-source-first-audit-run (read the code before attacking it)
  - security-asvs-commission-review (verification standard for fixes)
  - compliance-pentest-run-programme (programme-level commissioning)
  - dev-python-testing-write-tests (regression-suite shape for closed findings)
  - dev-python-tdd-drive-development (the fix cycle: attack test as RED)
  - dev-python-tiger-style-apply-tiger-style (code standard for fixes)
external_services:
  - none (all attacks run against the local test target only)

provenance:
  generated_from: bundle text (author-written at authoring time)
  sources: SKILL.md, skill.yaml, references/threat-model.md
  date: 2026-12-29
  verification: self-reported at authoring; central spot-verification pending

dynamic_loading:
  default_surface: uv, pytest, source search
  conditional:
    - httpx/requests harness: loads when the surface is a running local service
    - hypothesis: loads when a bounded fuzz leg is commissioned
    - dependency-audit tooling: loads when the supply-chain class is worked

# Touch map — dev-gdscript-redteam-attack-games

What this skill touches across the project. Paths use $-variable
form where one exists and are machine-named (hatch / primo) where a
concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - godot (Godot 4, headless; target build under test and hostile-peer instance)
  - timeout (coreutils; bounds every run)
paths_read:
  - the named target build: project source, save module, RPC surface, external-content loaders
  - the engagement scope record (security-engagement-govern-run)
paths_written:
  - scratch copy of the target project (attacks never run on the original)
  - throwaway user:// directories and crafted save/resource fixtures
  - attack harness artefacts (GUT tests, headless tool scripts, hostile-peer project)
  - the engagement record: findings, reproductions, coverage fractions, residual line
processes_services:
  - godot --headless (target instance; second instance as hostile multiplayer peer, local only)
sibling_skills:
  - security-engagement-govern-run (scope and rules of engagement)
  - security-source-first-audit-run (source-led pass)
  - security-wstg-run-checklist (checklist categories where they map)
  - security-asvs-commission-review (verification categories where they map)
  - compliance-pentest-run-programme (programme-level governance)
  - dev-gdscript-godot-apply-tiger-style (headless discipline; static-only handling of studied builds)
  - dev-gdscript-testing-write-tests (attack tests in GUT idiom)
external_services:
  - none (own builds, local instances only)

dynamic_loading:
  default: this skill plus security-engagement-govern-run
  on_condition:
    - source-led pass -> security-source-first-audit-run
    - attack expressed as a GUT test -> dev-gdscript-testing-write-tests
    - checklist/ASVS categories needed -> security-wstg-run-checklist, security-asvs-commission-review

provenance:
  generated_from: bundle text (authored with the skill)
  sources: SKILL.md, skill.yaml, references/threat-model.md
  date: 2026-12-29
  verification: self-reported, language-skills-programme-20261229

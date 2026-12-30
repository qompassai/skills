# Touch map — web-api-generate-client

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - can_use_tool
  - capture_blocked
  - config_invalid
  - credential_defect
  - engine_failure
  - inspect_web_capture
  - permission_denied
binaries:
  - curl
  - npx
paths_read:
  - $HOME/.codex/auth.json (machine: per-machine binding)
  - $HOME/.reverse-api/ (machine: per-machine binding)
  - $HOME/.reverse-api/runs (machine: per-machine binding)
  - $HOME/workspace/skill-batch4-20261219/.fetch-pax/rae-full/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/skill-batch4-20261219/REVIEW-reverse-api-engineer.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/skill-batch4-20261219/sources/reverse-api-engineer/FETCH.md (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - none named in the bundle text
processes_services:
  - none named in the bundle text
sibling_skills:
  - agent-browser (SK-0605)
external_services:
  - pypi.org

provenance:
  generated_from: bundle text (text-extracted); skill was EXPLICIT tier in the 2026-12-20 census
  sources: SKILL.md, references/capture-discipline.md, references/failure-taxonomy.md, references/upstream-provenance.md, references/upstream-source-review.md, skill-card.md
  date: 2026-12-20
  verification: distilled from the bundle's existing explicit reference enumeration; checked against it 2026-12-20

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: curl
      provisioned_by: flake
      flake_attrs: curl
    - binary: npx
      provisioned_by: flake
      flake_attrs: nodejs

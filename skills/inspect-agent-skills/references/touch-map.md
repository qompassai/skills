# Touch map — inspect-agent-skills

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - git
  - jq
  - rg
paths_read:
  - $HOME/workspace/skill-batch6-20261219/REVIEW-skill-inspector.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/skill-evals-20261219/STANDARDS.md (machine: hatch or primo (mirror trees exist on both))
  - /tmp/skill-inspector-report.XXXXXX.json (machine: unspecified in bundle text)
  - /tmp/skill-inspector-report.json (machine: unspecified in bundle text)
paths_written:
  - none named in the bundle text
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/a1-gate-terms.md, references/interim-control.md, references/upstream-provenance.md, references/verdict-mapping.md, skill-card.md
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: git
      provisioned_by: flake
      flake_attrs: git
    - binary: jq
      provisioned_by: flake
      flake_attrs: jq
    - binary: rg
      provisioned_by: flake
      flake_attrs: ripgrep

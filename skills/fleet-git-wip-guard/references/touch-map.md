# Touch map — fleet-git-wip-guard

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
paths_read:
  - $HOME/.GH/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/.GH/NTRanch/<repo (machine: hatch or primo (mirror trees exist on both))
  - $HOME/.GH/Qompass/lumen (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/lumen-mirror-recovery-20261201/REPORT.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/repos/* (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/wip-snapshots/<repo>/<timestamp>/ (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - $HOME/.GH/Qompass/<repo (machine: hatch or primo (mirror trees exist on both))
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/REFERENCES.md, skill-card.md, skill.yaml
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: git
      provisioned_by: flake
      flake_attrs: git

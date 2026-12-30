# Touch map — media-f3d-render-verdicts

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - nix
  - python3
paths_read:
  - $HOME/workspace/f3d-wrapper-20261206/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/repo-review-20261206/REPORT.md (machine: hatch or primo (mirror trees exist on both))
  - $XDG_DATA_HOME/pax/f3d-20261206/ (machine: per-machine binding)
  - /tmp/x/*-front.png (machine: unspecified in bundle text)
paths_written:
  - $HOME/workspace/f3d-wrapper-20261206/RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/gpu-wedge-cure-20261216/RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - $XDG_DATA_HOME/pax/f3d-20261206/upstream/bin/f3d (machine: per-machine binding)
  - /tmp/x (machine: unspecified in bundle text)
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
external_services:
  - github.com
  - unpkg.com

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/MODEL-VIEWER-ATTRIBUTION.md
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: nix
      provisioned_by: host
      note: the provisioning substrate itself; host-provided
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3

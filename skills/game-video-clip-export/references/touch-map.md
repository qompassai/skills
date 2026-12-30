# Touch map — game-video-clip-export

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - skeleton_from_glb
  - validate_clip
binaries:
  - just
paths_read:
  - $HOME/workspace/losslesscut-fold-20261216/SUPERPOSE-DESIGN-NOTE.md (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - $HOME/workspace/animation-gap-g8-20261211/RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/link-review-20261216/RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/losslesscut-fold-20261216/proof/export-record.json (machine: hatch or primo (mirror trees exist on both))
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/loss-report-contract.md
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: just
      provisioned_by: flake
      flake_attrs: just

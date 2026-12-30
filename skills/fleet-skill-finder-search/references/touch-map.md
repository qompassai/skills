# Touch map — fleet-skill-finder-search

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - npx
paths_read:
  - $HOME/workspace/nvidia-skills-review-20261217/REVIEW.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/nvidia-skills-review-20261217/study/skills/<name>/SKILL.md (machine: hatch or primo (mirror trees exist on both))
  - /opt/muse/skills/ (machine: primo)
paths_written:
  - $HOME/workspace/custom-skills/ (machine: hatch or primo (mirror trees exist on both))
processes_services:
  - none named in the bundle text
sibling_skills:
  - dev-cuda-tiger-style-apply-tiger-style (SK-0106)
  - dev-triton-tiger-style-apply-tiger-style (SK-0220)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: npx
      provisioned_by: flake
      flake_attrs: nodejs

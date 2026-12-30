# Touch map — design-ui-motion-review

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - python3
paths_read:
  - $HOME/workspace/custom-skills/design-ui-motion-audit/references/REALISED-CAPTURE.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/engine-terminology-20261103/TERMINOLOGY.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/mcp-registry-motion-review-20261127/REVIEW.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/ui-domain-20261129/REPORT.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/ui-domain-20261129/controls/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/ui-domain-20261129/ui_motion_check.py (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - $HOME/workspace/emilkowalski-skills-review-20261127/REVIEW.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/production-tooling-20261129/TOOLING-MAP.md (machine: hatch or primo (mirror trees exist on both))
processes_services:
  - none named in the bundle text
sibling_skills:
  - design-gestures-apply-physics (SK-0085)
  - design-ui-motion-audit (SK-0088)
  - game-authoring-animate-a-character (SK-0341)
  - game-motion-animate-kinetic-ui (SK-0394)
external_services:
  - github.com

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/CONTROLS.md, references/REALISED-EVIDENCE.md, references/STANDARDS-SLINT.md, skill.yaml
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3

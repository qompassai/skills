# Touch map — media-img2video-produce

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - pass
paths_read:
  - $HOME/img2video-smoke/.venv/bin/python (machine: per-machine binding)
  - $HOME/workspace/minimax-h3-20261026/SUPPORT-REVIEW.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/minimax-h3-parity-20261026/ (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - $HOME/img2video-smoke/ltx_lattice_smoke.mp4 (machine: per-machine binding)
  - $HOME/img2video-smoke/smoke_receipt.json (machine: per-machine binding)
  - $HOME/workspace/dual-usability-rewrites-20261201/GEN-REPRO-RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/ptejack-sfm-tutorials-20261129/extractions/A-25.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/skill-card-audit-20261201/buildout/CURE-IMG2VIDEO.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/torogao-native-parity-20261130/LANE-I-RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/wan22-headtohead/ (machine: hatch or primo (mirror trees exist on both))
processes_services:
  - none named in the bundle text
sibling_skills:
  - game-engine-iterate-wan-parity (SK-0374)
  - media-animation-author-expression-peaks (SK-0694) — the melt
    law's adopted route; Operating Rule 9 points there
external_services:
  - api.dev.runwayml.com
  - api.minimax.io
  - api.x.ai
  - queue.fal.run

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/backlog.md, references/cost-ledger.md, references/local-models.md, references/prompt-style-library.md, references/provider-matrix.md, skill.yaml
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: pass
      provisioned_by: flake
      flake_attrs: pass

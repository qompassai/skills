# Touch map — bunker-binary-cache-operate

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - ai.qompass/bunker
mcp_tools:
  - artifact_index
  - artifact_list
  - artifact_pin
  - artifact_prune
  - artifact_push
  - artifact_verify
  - cache_info
  - path_push
binaries:
  - bunker-mcp
  - nix
paths_read:
  - $HOME/workspace/fleet-grill-evaluation-20261219/L12-slipway-wannier-signet-bunker.md (machine: hatch or primo (mirror trees exist on both))
  - /opt/bunker/ (machine: primo)
  - /opt/bunker/bin.bak-20261215-112641/ (machine: primo)
  - /opt/bunker/bin.bak-20261218-header-cure/ (machine: primo)
  - /opt/bunker/bin/ (machine: primo)
  - /opt/bunker/bin/bunker-mcp (machine: primo)
  - /opt/bunker/specs/ (machine: primo)
paths_written:
  - $HOME/.GH/Qompass/bunker (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/bunker-deploy-update-20261218/RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - /opt/bunker/bin (machine: primo)
  - /opt/bunker/specs/agent-card.json (machine: primo)
processes_services:
  - loopback service on port 8080 (as named in bundle text)
sibling_skills:
  - none named in the bundle text
external_services:
  - bunker.qompass.ai

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/live-census-20261219.md, skill-card.md
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: bunker-mcp
      provisioned_by: mcp-server
    - binary: nix
      provisioned_by: host
      note: the provisioning substrate itself; host-provided

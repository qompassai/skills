# Touch map — ai-mcp-mcp-skill-over-mcp-async-operate-broadside

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - broadside
mcp_tools:
  - broadside_build
  - broadside_deploy
  - broadside_live_check
  - broadside_status
  - broadside_verify
binaries:
  - broadside-mcp
paths_read:
  - $HOME/.GH/Qompass/broadside (machine: hatch or primo (mirror trees exist on both))
  - $HOME/.GH/Qompass/broadside/README.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/fleet-grill-evaluation-20261219/L15-broadside-buccaneer-itchpack-ontrack.md (machine: hatch or primo (mirror trees exist on both))
  - /opt/broadside/bin/ (machine: primo)
  - /opt/broadside/specs/agent-card.json (machine: primo)
  - /opt/broadside/specs/server.json (machine: primo)
paths_written:
  - /opt/broadside/bin/broadside-mcp (machine: primo)
  - /opt/broadside/specs/ (machine: primo)
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/live-census-20261219.md, skill-card.md
  date: 2026-12-20
  verification: author spot-verified 2026-12-20 (batch mechanical-02 sample)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: broadside-mcp
      provisioned_by: mcp-server

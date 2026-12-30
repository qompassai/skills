# Touch map — ai-mcp-mcp-skill-over-mcp-async-operate-maglia

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - maglia-mcp
mcp_tools:
  - maglia_audit_alert
  - maglia_audit_dump
  - maglia_enrol
  - maglia_netmap
  - maglia_presence
  - maglia_schedule
binaries:
  - maglia-coord
  - maglia-mcp
  - maglia-renew
paths_read:
  - /opt/maglia/bin (machine: primo)
  - /opt/maglia/bin/maglia-mcp (machine: primo)
  - /opt/maglia/specs/ (machine: primo)
  - /opt/maglia/specs/maglia-mcp.agent-card.json (machine: primo)
  - /opt/maglia/specs/maglia-mcp.server.json (machine: primo)
  - $HOME/.config/maglia/maglia.toml (machine: primo)
  - $HOME/.local/share/maglia/ (machine: primo)
  - $HOME/.local/share/maglia/ceremony/ (machine: primo)
  - $HOME/.local/share/maglia/policy.json (machine: primo)
  - $HOME/workspace/maglia-ceremony-20261220/PACKAGE.md (machine: hatch)
  - $HOME/workspace/maglia-deployment-20261214/hatch-identity/ (machine: hatch)
paths_written:
  - $HOME/.local/share/maglia/ceremony/approvals/ (machine: primo — user approval artefacts only; the skill never writes one)
  - $HOME/.local/share/maglia/primo-cert.json (machine: primo — enrolment install step only)
  - $HOME/workspace/maglia-deployment-20261214/hatch-identity/hatch-cert.json (machine: hatch — enrolment install step only)
processes_services:
  - maglia-coord-data.service (machine: primo, systemd user unit)
  - maglia-coord-enrol.service (machine: primo, systemd user unit)
  - maglia-renew-hatch.timer (machine: hatch, systemd system unit)
  - maglia-renew.service (machine: primo, systemd user unit)
  - maglia-renew.timer (machine: primo, systemd user unit)
  - maglia-valkey.service (machine: primo, systemd user unit)
sibling_skills:
  - none named in the bundle text
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/live-census-20261220.md, skill-card.md
  date: 2026-12-20
  verification: authored with the bundle in the ceremony V-4 act (2026-12-20); paths checked against the live project the same day

provisioning:
  generated: 2026-12-20, ceremony V-4 act, from this map's binaries field
  rows:
    - binary: maglia-mcp
      provisioned_by: mcp-server

# Touch map — rose-runtime-operate

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - rose
  - systemctl
paths_read:
  - $HOME/.GH/Qompass/rose (machine: primo)
  - $XDG_CONFIG_HOME/systemd/user/rose-serve.service (machine: per-machine binding)
  - $XDG_DATA_HOME/rose/models (machine: per-machine binding)
  - $XDG_DATA_HOME/rose/models (machine: primo)
  - /opt/rose/ (machine: primo)
  - /opt/rose/bin/rose (machine: primo)
  - /opt/rose/config/ (machine: primo)
  - /opt/rose/lib/rose/ (machine: primo)
  - /opt/rose/specs/ (machine: primo)
  - /opt/rose/specs/agent-card.json (machine: primo)
  - /opt/rose/tools/ (machine: primo)
paths_written:
  - $HOME/.GH/Qompass/rose (machine: hatch or primo (mirror trees exist on both))
  - $HOME/.rose (machine: per-machine binding)
  - /opt/rose (machine: primo)
processes_services:
  - loopback service on port 11434 (as named in bundle text)
  - rose-serve.service
sibling_skills:
  - dev-lua-rose-nvim-develop (SK-0144)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/live-surface-20261219.md, skill-card.md
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: rose
      provisioned_by: mcp-server
    - binary: systemctl
      provisioned_by: host
      note: host systemd

# Touch map — ai-mcp-mcp-skill-over-mcp-async-operate-itchpack

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - itchpack
mcp_tools:
  - base_dir
  - itchpack_package
  - itchpack_plan
  - itchpack_verify_pack
  - out_dir
  - pack_dir
  - spec_json
binaries:
  - butler
  - itchpack-mcp
paths_read:
  - $HOME/.GH/Qompass/itchpack/README.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/.GH/Qompass/itchpack/crates/itchpack-mcp/server.json (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/bin/primo-ssh (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/custom-connectors/custom.ntranch/CONNECTOR.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/fleet-grill-evaluation-20261219/L15-broadside-buccaneer-itchpack-ontrack.md (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - $HOME/.GH/NTRanch/itchpack (machine: hatch or primo (mirror trees exist on both))
  - $HOME/.GH/Qompass/itchpack (machine: hatch or primo (mirror trees exist on both))
  - /opt/itchpack/bin/itchpack-mcp (machine: primo)
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
external_services:
  - github.com

provenance:
  generated_from: bundle text (text-extracted); skill was EXPLICIT tier in the 2026-12-20 census
  sources: SKILL.md, references/census-20261220.md, skill-card.md
  date: 2026-12-20
  verification: distilled from the bundle's existing explicit reference enumeration; checked against it 2026-12-20

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: butler
      provisioned_by: flake
      flake_attrs: butler
    - binary: itchpack-mcp
      provisioned_by: mcp-server

# Touch map — game-re-intake

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - allow_tools
  - archive_bytes
  - extract_rc
  - intake_declare
binaries:
  - unzip
paths_read:
  - $HOME/.gg (machine: per-machine binding)
  - $HOME/workspace/corpus-screen-20261209/DESIGN.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/game-intake-20261102/ (machine: hatch or primo (mirror trees exist on both))
  - $XDG_DATA_HOME/ntranch-game-re/ (machine: primo)
paths_written:
  - none named in the bundle text
processes_services:
  - none named in the bundle text
sibling_skills:
  - ai-mcp-mcp-skill-over-mcp-async-extract-fathom-games (SK-0030)
  - fleet-census-reconcile (SK-0245)
  - game-title-screen-strobe-assets (SK-0442)
  - media-mesh-check-repairability (SK-0476)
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
    - binary: unzip
      provisioned_by: flake
      flake_attrs: unzip

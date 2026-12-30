# Touch map — game-re-run-assetripper-rung

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - decode_unity_textures
  - extract_unity_bundle
binaries:
  - AssetRipper
paths_read:
  - $HOME/workspace/assetripper-r1-20261110/ (machine: hatch or primo (mirror trees exist on both))
  - $XDG_DATA_HOME/pax/assetripper-r1-20261110/ (machine: primo)
  - $XDG_DATA_HOME/pax/assetripper-r1-20261110/assetripper-r1.sh (machine: primo)
  - $XDG_DATA_HOME/pax/bundle-native-20261110/ (machine: primo)
  - $HOME/workspace/bundle-native-full-extraction-20261202/RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/fathom-texture-codec-20261116/ (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - none named in the bundle text
processes_services:
  - AssetRipper server (tmux session pax-assetripper-r1, port 18741, as named in bundle text)
sibling_skills:
  - game-re-read-bundle-native (SK-0421)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md
  date: 2026-12-20
  verification: author spot-verified 2026-12-20 (batch mechanical-07 sample)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: AssetRipper
      provisioned_by: host
      note: third-party tool, project seat install

# Touch map — game-re-read-bundle-native

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - decode_unity_textures
  - lz4_flex
binaries:
  - cargo
paths_read:
  - $HOME/workspace/bundle-native-20261110/REPORT.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/bundle-native-20261110/RUNG2-REPORT.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/bundle-native-20261110/mirror/ (machine: hatch or primo (mirror trees exist on both))
  - $XDG_DATA_HOME/pax/bundle-native-20261110/ (machine: primo)
  - $XDG_DATA_HOME/pax/bundle-native-rung2-20261110/ (machine: primo)
  - $XDG_DATA_HOME/pax/il2cpp-index-20261109/ (machine: primo)
  - $XDG_DATA_HOME/pax/serialized-values-rung-20261118/ (machine: primo)
paths_written:
  - $HOME/workspace/bundle-native-full-extraction-20261202/RECORD.md (machine: hatch or primo (mirror trees exist on both))
processes_services:
  - none named in the bundle text
sibling_skills:
  - game-re-run-assetripper-rung (SK-0424)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: cargo
      provisioned_by: host
      note: project Rust toolchain is rustup-managed (nightly default, user ruling 2026-12-08); a nixpkgs cargo would silently substitute a different toolchain

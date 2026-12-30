# Touch map — dev-python-unreal-apply-tiger-style

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - call_tool
  - clear_morph_targets
  - disable_morph_target
  - execute_tool_script
  - get_morph_target
  - package_plugin
  - package_project
  - set_morph_target
  - write_graph_dsl
binaries:
  - pass
  - unity
paths_read:
  - /opt/seahawk/bin/seahawk (machine: primo)
  - $HOME/workspace/engine-terminology-20261103/TERMINOLOGY.md (machine: hatch or primo (mirror trees exist on both))
  - $XDG_CONFIG_HOME/nvim/lua/games/unreal/ (machine: per-machine binding)
  - $XDG_CONFIG_HOME/seahawk/seahawk.toml (machine: per-machine binding)
  - $XDG_DATA_HOME/seahawk/oplog.jsonl (machine: per-machine binding)
  - /opt/Unreal/Engine/Binaries/Linux/UnrealEditor (machine: primo)
  - /opt/Unreal/Engine/Binaries/Linux/UnrealEditor-Cmd (machine: primo)
paths_written:
  - $XDG_DATA_HOME/seahawk/SURFACE.md (machine: per-machine binding)
  - /opt/Unreal (machine: primo)
  - /opt/Unreal/Engine/ (machine: primo)
  - /opt/Unreal/Engine/Build/BatchFiles/RunUAT.sh (machine: primo)
  - /opt/Unreal/Engine/Build/Build.version (machine: primo)
  - /opt/Unreal/GenerateProjectFiles.sh (machine: primo)
processes_services:
  - loopback service on port 8123 (as named in bundle text)
sibling_skills:
  - none named in the bundle text
external_services:
  - 127.0.0.1

provenance:
  generated_from: bundle text (text-extracted); skill was EXPLICIT tier in the 2026-12-20 census
  sources: SKILL.md, references/TIGER_STYLE_UNREAL.md, references/unreal-cli.md, references/unreal-python-api.md, skill.yaml
  date: 2026-12-20
  verification: distilled from the bundle's existing explicit reference enumeration; checked against it 2026-12-20

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: pass
      provisioned_by: flake
      flake_attrs: pass
    - binary: unity
      provisioned_by: host
      note: licensed editor install on primo; not a nixpkgs artefact

# Touch map — dev-csharp-unity-apply-tiger-style

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - content_label
  - editor_state
  - game_simulate
  - project_validate
  - scene_hierarchy
  - start_progress_timer
binaries:
  - unity
paths_read:
  - $HOME/Unity/Hub/Editor (machine: per-machine binding)
  - $HOME/Unity/Hub/Editor/6000.6.6f1/Editor/Data/Managed/ (machine: per-machine binding)
  - $HOME/Unity/Hub/Editor/6000.6.6f1/Editor/Data/Managed/UnityEngine/ (machine: per-machine binding)
  - $HOME/Unity/Hub/Editor/6000.6.6f1/Editor/Data/Resources/ (machine: per-machine binding)
  - $HOME/Unity/Hub/Editor/6000.6.6f1/Editor/Unity (machine: per-machine binding)
  - $HOME/Unity/Hub/Editor/<version>/Editor/Unity (machine: per-machine binding)
  - $HOME/tackle/unity/com.qompass.tackle/package.json (machine: per-machine binding)
  - $HOME/workspace/engine-terminology-20261103/TERMINOLOGY.md (machine: hatch or primo (mirror trees exist on both))
  - $XDG_CONFIG_HOME/nvim/lua/games/unity/ (machine: per-machine binding)
  - $XDG_DATA_HOME/tiger-style/engine-docs/unity/ (machine: per-machine binding)
  - /usr/share/steam/compatibilitytools.d/proton-ge-custom (machine: unspecified in bundle text)
  - /usr/share/vulkan/icd.d/ (machine: unspecified in bundle text)
  - /usr/share/vulkan/icd.d/nvidia_icd.json (machine: unspecified in bundle text)
paths_written:
  - $HOME/.local/bin/unity (machine: per-machine binding)
  - $HOME/workspace/hypnosis2-re-20261201/wine/language-select-verified.png (machine: hatch or primo (mirror trees exist on both))
  - $XDG_DATA_HOME/applications/unityhub.desktop (machine: per-machine binding)
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted); skill was EXPLICIT tier in the 2026-12-20 census
  sources: SKILL.md, references/TIGER_STYLE_UNITY.md, references/unity-census-and-converters.md, references/unity-cli.md, references/unity-editor-api.md, references/unity-owner-diver-unverified.md, references/unity-re-alignment.md, skill.yaml
  date: 2026-12-20
  verification: distilled from the bundle's existing explicit reference enumeration; checked against it 2026-12-20

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: unity
      provisioned_by: host
      note: licensed editor install on primo; not a nixpkgs artefact

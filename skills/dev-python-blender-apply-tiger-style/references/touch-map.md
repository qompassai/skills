# Touch map — dev-python-blender-apply-tiger-style

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - addon_utils
  - asset_listing
  - downstream_ms
  - eyelid_detach_option
  - keyframe_insert
  - relative_key
  - shape_key_add
  - show_only_shape_key
  - use_relative
  - use_shape_key_edit_mode
binaries:
  - blender
  - pass
  - python
  - python3
paths_read:
  - /opt/seahawk/bin/seahawk (machine: primo)
  - $HOME/.local/bin/unity (machine: per-machine binding)
  - $HOME/Unity/Hub/Editor/6000.6.6f1/Editor/ (machine: per-machine binding)
  - $HOME/Unity/Hub/Editor/6000.6.6f1/Editor/Data/Resources/PackageManager/Editor/ (machine: per-machine binding)
  - $HOME/Unity/Hub/Editor/6000.6.6f1/Editor/Unity (machine: per-machine binding)
  - $HOME/scratch/blend_census.py (machine: per-machine binding)
  - $HOME/scratch/census.log (machine: per-machine binding)
  - $HOME/scratch/facial/sk_census.log (machine: per-machine binding)
  - $HOME/scratch/facial/ue_morph_census.py (machine: per-machine binding)
  - $HOME/scratch/facial/ue_morph_census.py (machine: primo)
  - $HOME/scratch/out_ (machine: per-machine binding)
  - $HOME/workspace/blender53-gate-20261111/GATE-REPORT.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/custom-connectors/custom.blender/bin/blender_tools.py (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/custom-skills/game-face-plausibility-gate/SKILL.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/engine-terminology-20261103/TERMINOLOGY.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/engine-tiger-guides-20261102/PROGRAM-REPORT.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/night-school-20261105/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/tools/blender (machine: hatch or primo (mirror trees exist on both))
  - $XDG_CACHE_HOME/azoth/blender-official/blender-5.2.3-linux-x64/ (machine: per-machine binding)
  - $XDG_CONFIG_HOME/seahawk/seahawk.toml (machine: per-machine binding)
  - $XDG_DATA_HOME/pax/night-school/plan-40/rebuild/variant/ (machine: per-machine binding)
  - $XDG_DATA_HOME/seahawk-quarantine (machine: per-machine binding)
  - $XDG_DATA_HOME/seahawk/oplog.jsonl (machine: per-machine binding)
  - $XDG_DATA_HOME/tiger-style/engine-docs/ (machine: per-machine binding)
  - /opt/Blender/5.3/scripts/ (machine: primo)
  - /opt/Blender/bin/blender (machine: primo)
  - /opt/Blender/blender (machine: primo)
  - /opt/Unreal (machine: primo)
  - /opt/Unreal/Engine/Binaries/Linux/UnrealEditor-Cmd (machine: primo)
  - /opt/Unreal/Engine/Source/Runtime/AugmentedReality/Public/ARTrackable.h (machine: primo)
  - /opt/lumen/tools/ (machine: primo)
  - /usr/lib/python3.14/site-packages/blender_mcp/bundled/addon.py (machine: unspecified in bundle text)
  - /usr/share/blender/5.2/scripts/ (machine: unspecified in bundle text)
  - /usr/share/blender/5.2/scripts/addons_core/io_scene_gltf2/__init__.py (machine: unspecified in bundle text)
  - /usr/share/vulkan/icd.d/nvidia_icd.json (machine: unspecified in bundle text)
paths_written:
  - $HOME/scratch/facial/sk_census.py (machine: per-machine binding)
  - $HOME/workspace/blender-toolchain-an1-20261216/RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - $XDG_DATA_HOME/blender-mcp (machine: per-machine binding)
  - /opt/Blender (machine: primo)
  - /tmp/0001.png (machine: unspecified in bundle text)
  - /tmp/blender.crash.txt (machine: unspecified in bundle text)
  - /usr/bin/blender (machine: unspecified in bundle text)
  - /usr/bin/mcp-for-blender (machine: unspecified in bundle text)
processes_services:
  - loopback service on port 8123 (as named in bundle text)
sibling_skills:
  - dev-python-tiger-style-apply-tiger-style (SK-0163)
  - game-face-plausibility-gate (SK-0386)
external_services:
  - 127.0.0.1
  - blender.org
  - docs.blender.org

provenance:
  generated_from: bundle text (text-extracted); skill was EXPLICIT tier in the 2026-12-20 census
  sources: SKILL.md, references/CHECKLIST-RENDER-LANE.md, references/FACIAL-CENSUS-SCRIPTS.md, references/FACIAL-ENGINE-DETAIL.md, references/FACIAL-RIGGING.md, references/FACIAL-TOROGAO-DETAIL.md, references/STILLS-LANE.md, references/TIGER_STYLE_BLENDER.md, references/TOOLCHAIN-DESCRIPTOR.md, references/blender-cli.md, references/bpy-scripting-api.md, skill.yaml
  date: 2026-12-20
  verification: distilled from the bundle's existing explicit reference enumeration; checked against it 2026-12-20

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: blender
      provisioned_by: host
      note: project pins the official Blender build on primo (/opt/Blender); nixpkgs blender is not the build of record
    - binary: pass
      provisioned_by: flake
      flake_attrs: pass
    - binary: python
      provisioned_by: flake
      flake_attrs: python3
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3

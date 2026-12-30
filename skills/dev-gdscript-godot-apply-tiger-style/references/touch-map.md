# Touch map — dev-gdscript-godot-apply-tiger-style

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - add_file
  - add_surface_from_arrays
  - blend_arrays
  - blend_shape_track_interpolate
  - forward_plus
  - get_blend_shape_count
  - get_blend_shape_name
  - gl_compatibility
  - global_transform
  - inspect_godot_pck
  - pck_start
  - set_blend_shape_value
  - set_bone_parent
  - track_get_key_count
  - unique_id
binaries:
  - godot
  - make
  - pass
paths_read:
  - $XDG_CONFIG_HOME/godot (machine: per-machine binding)
  - $XDG_CONFIG_HOME/godot/ (machine: per-machine binding)
  - $XDG_CONFIG_HOME/nvim/ (machine: per-machine binding)
  - $XDG_DATA_HOME/ntranch-game-re/<slug>/ (machine: per-machine binding)
  - /usr/bin/godot (machine: unspecified in bundle text)
paths_written:
  - $XDG_DATA_HOME/godot/export_templates/ (machine: per-machine binding)
  - $XDG_DATA_HOME/godot/export_templates/4.7.2.stable/linux_debug.x86_64 (machine: primo)
processes_services:
  - none named in the bundle text
sibling_skills:
  - dev-gdscript-tiger-style-apply-tiger-style (SK-0114)
  - dev-python-blender-apply-tiger-style (SK-0156)
external_services:
  - docs.godotengine.org

provenance:
  generated_from: bundle text (text-extracted); skill was EXPLICIT tier in the 2026-12-20 census
  sources: SKILL.md, references/TIGER_STYLE_GODOT.md, references/godot-census.md, references/godot-cli.md, references/godot-facial-rigging.md, references/godot-gdscript-api.md, references/godot-golden-tests.md, references/godot-owner-use.md, references/godot-re-alignment.md, skill.yaml
  date: 2026-12-20
  verification: distilled from the bundle's existing explicit reference enumeration; checked against it 2026-12-20

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: godot
      provisioned_by: flake
      flake_attrs: godot_4
    - binary: make
      provisioned_by: flake
      flake_attrs: gnumake
    - binary: pass
      provisioned_by: flake
      flake_attrs: pass

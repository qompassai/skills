# Touch map — game-engine-godot-animation-convert

Converts a Godot title's animation data into frozen torogao-motion-clip/2 documents using the bundle's own Python census/convert/verify tools, validated and frozen by torogao-format's motion-clip-check binary.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - python3 — runs tools/anim_census.py, tools/script_census.py, tools/convert.py and tools/verify_conversion.py in this bundle (stdlib only), plus references/godot_ease.py / references/EASE.md as the fleet Math::ease reference
  - motion-clip-check — torogao-format's validator/freezer; built from the torogao mirror in a seat copy (never in the mirror) before converting, per the bundle
paths_read:
  - the source Godot title's extracted tree — <pck_root> (.tscn/.tres animation data) and the decompiled <scripts_root>, paths per title
  - torogao-format's FORMATS.md (2026-12-17) — the format law the converter targets
paths_written:
  - the conversion output root <out_root> — clips/, rigs/, sidecars/, census.json and index.json (frozen torogao-motion-clip/2 documents, sidecars and loss/refusal reports), path per title
processes_services:
  - none — no unit, process or port is run by this skill
sibling_skills:
  - none
external_services:
  - none — local/free only; no external service is called

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, tools/, references/EASE.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-06)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3
    - binary: motion-clip-check
      provisioned_by: host
      note: project tool

# Touch map — dev-gdscript-tiger-style-apply-tiger-style

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - godot
paths_read:
  - $HOME/.godot/skills (machine: primo)
  - $HOME/workspace/godot-skills-review-20261216/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/skills-adaptation-20261216/tranche2-godot/ (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - none named in the bundle text
processes_services:
  - loopback service on port 6006 (as named in bundle text)
sibling_skills:
  - none named in the bundle text
external_services:
  - docs.godotengine.org
  - github.com

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/TIGER_STYLE_GDSCRIPT.md, references/performance-process-style-detail.md, references/reference-module.md, references/toolchain-arch-sources.md, skill.yaml
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: godot
      provisioned_by: flake
      flake_attrs: godot_4

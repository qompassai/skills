# Touch map — dev-lua-tiger-style-apply-tiger-style

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - ffmpeg
  - lua
  - node
  - stylua
paths_read:
  - $HOME/workspace/custom-skills/dev-lua-tiger-style-apply-tiger-style/references/EXAMPLES.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/custom-skills/dev-lua-tiger-style-apply-tiger-style/references/RICH_MARKDOWN.md (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - none named in the bundle text
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
external_services:
  - github.com
  - lua.org
  - neovim.io

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/EXAMPLES.md, references/RICH_MARKDOWN.md, references/TIGER_STYLE_LUA.md, skill.yaml
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: ffmpeg
      provisioned_by: flake
      flake_attrs: ffmpeg
    - binary: lua
      provisioned_by: flake
      flake_attrs: lua
    - binary: node
      provisioned_by: flake
      flake_attrs: nodejs
    - binary: stylua
      provisioned_by: flake
      flake_attrs: stylua

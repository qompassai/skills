# Touch map — dev-lua-fullstack-build-apps

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists and are machine-named (hatch / primo) where a
concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - lua5.1
  - lua
  - luarocks
  - busted
  - stylua
  - nvim (Neovim-hosted work only, loaded on that condition)
paths_read:
  - $HOME/workspace/custom-skills/<skill>/SKILL.md (sibling skills composed, read-only)
paths_written:
  - the target project's tree: rockspec, bin/, lua/<app>/, spec/, .busted
processes_services:
  - none by default; a service-shaped app states its own process in its project record
sibling_skills:
  - dev-lua-tiger-style-apply-tiger-style
  - dev-lua-love2d-build-games (games only — the boundary this skill does not cross)
  - dev-lua-neovim-write-config
  - dev-lua-rose-nvim-develop
  - dev-lua-luarocks-manage-lifecycle
  - dev-lua-testing-write-tests
  - dev-lua-tdd-drive-development
  - dev-lua-redteam-attack-code (the sandbox/embedding security boundary)
external_services:
  - luarocks.org (dependency resolution through the lifecycle skill only)

dynamic_loading:
  default: lua5.1 / lua, luarocks, busted, stylua, LuaLS
  on_condition:
    - luacheck — when lint gates are in scope
    - nvim — when the app is Neovim-hosted
    - host SDK / embedding API — inside host.lua's boundary only

provenance:
  generated_from: bundle text (hand-authored with the skill)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported (language-skills-programme-20261229)

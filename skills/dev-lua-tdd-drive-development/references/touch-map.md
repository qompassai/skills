# Touch map — dev-lua-tdd-drive-development

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists and are machine-named (hatch / primo) where a
concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - busted (~/.luarocks/bin/busted, the lua5.1 CLI)
  - lua5.1
  - stylua
paths_read:
  - the project's spec/ tree and .busted config
paths_written:
  - spec/*_spec.lua and the production modules under lua/ in the target project
processes_services:
  - none named in the bundle text
sibling_skills:
  - dev-tdd-run (the agnostic parent loop this skill adapts)
  - dev-lua-testing-write-tests (the busted idiom and runner discipline)
  - dev-lua-tiger-style-apply-tiger-style
  - dev-lua-fullstack-build-apps (project shape the cycles build inside)
external_services:
  - none named in the bundle text

dynamic_loading:
  default: busted CLI under lua5.1, stylua, LuaLS
  on_condition:
    - sharded harness wrapper — when the suite is large (per dev-lua-testing-write-tests)
    - nvim headless — never as the busted host; editor-surface checks only

provenance:
  generated_from: bundle text (hand-authored with the skill)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported (language-skills-programme-20261229)

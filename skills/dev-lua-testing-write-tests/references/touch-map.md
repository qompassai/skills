# Touch map — dev-lua-testing-write-tests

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
  - luarocks
  - nvim (headless editor-surface tier only, loaded on that condition)
paths_read:
  - the project's .busted config and spec/ tree
  - hatch $HOME/.config/nvim/scripts/run-specs.sh (the standing sharded harness shape, Diver specs)
paths_written:
  - spec/*_spec.lua files in the target project
  - per-shard logs and summary under the harness state dir ($HOME/.local/state/<harness>/<run-id>/)
processes_services:
  - none named in the bundle text
sibling_skills:
  - dev-lua-tiger-style-apply-tiger-style
  - dev-lua-fullstack-build-apps
  - dev-lua-tdd-drive-development (the test-first loop these specs serve)
  - dev-lua-luarocks-manage-lifecycle (luarocks test routing)
  - dev-lua-neovim-write-config (headless editor testing surface)
  - dev-lua-redteam-attack-code (escape attempts; this skill keeps the regression specs)
external_services:
  - none named in the bundle text

dynamic_loading:
  default: busted CLI, the declared interpreter, luarocks
  on_condition:
    - sharded harness wrapper — large suites or any history of hangs
    - nvim headless — the editor-surface tier only, never as the busted host
    - luacov — only when a coverage gate is explicitly in scope

provenance:
  generated_from: bundle text (hand-authored with the skill)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported (language-skills-programme-20261229)

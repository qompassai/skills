# Touch map — dev-lua-linting-check-code

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists and are machine-named (hatch / primo) where a
concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - luacheck (primo $HOME/.luarocks/bin/luacheck, 1.2.0, Lua 5.1 tree; second copy in primo $HOME/.local/bin)
  - selene (primo /usr/bin/selene, 0.33.0)
  - busted (primo $HOME/.luarocks/bin/busted, lua5.1 CLI; coverage chapter only, via the ci profile)
paths_read:
  - the luacheckrc in primo $HOME/.config/nvim (globals, ignore classes, the types-stub per-file block)
  - the selene TOML in primo $HOME/.config/nvim and its four std YAML files (busted, luajit, lua51, vim — the chained-globals pattern)
  - the SCIP luacheck defs file in primo $HOME/.config/nvim (SCIP defs support file)
  - the .busted config in primo $HOME/.config/nvim (the ci profile: coverage true, a luacov config named as its coverage-config-file, junit output)
paths_absent_named:
  - the luacov config file in primo $HOME/.config/nvim (named by the .busted ci profile; verified absent 2026-12-31)
  - the luacov rock in primo's Lua 5.1 rocks tree (verified absent 2026-12-31; busted, luacheck and luassert are present)
paths_written:
  - lint/coverage reports with the commissioning task's gate record
  - config edits (the luacheckrc, the selene TOML, std YAMLs) only where a task commissions them
processes_services:
  - none named in the bundle text
sibling_skills:
  - dev-lua-stylua-format (formatting; the gate order's first step, not this skill)
  - dev-lua-luacats-write-contracts and dev-lua-neovim-write-config (LuaLS/LuaCATS diagnostics; the gate order's type-check step, not this skill)
  - dev-lua-testing-write-tests (the busted suite the ci profile runs)
  - dev-lua-testmore-write-tests (the TAP tree; its interpreter's std choice is named in this skill's luacheck section)
  - dev-lua-luarocks-manage-lifecycle (owns the luacov install step the coverage chapter names)

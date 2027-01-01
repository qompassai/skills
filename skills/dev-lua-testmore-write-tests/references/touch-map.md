# Touch map — dev-lua-testmore-write-tests

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists and are machine-named (hatch / primo) where a
concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - prove (primo /usr/bin/core_perl/prove, TAP::Harness 3.52 / Perl 5.44; NOT on the default PATH)
  - lua (primo /usr/bin/lua, Lua 5.5.1, the interpreter lua-TestMore is installed for)
paths_read:
  - primo $HOME/.config/nvim/.busted (the two-framework separation contract and the scripts/test-lua citation)
  - primo $HOME/.config/nvim/tests/testmore/ (harness-events.t, harness-policy.t, harness-types.t, README.md — the worked artefacts)
  - primo /usr/share/lua/5.5/Test/More.lua (lua-TestMore install of record)
paths_absent_named:
  - the test-lua script in primo $HOME/.config/nvim/scripts (cited by .busted as the TestMore runner; verified absent 2026-12-31 — named as a gap, never invoked)
  - a prove binary directly under /usr/bin on primo (absent; the binary of record is the core_perl one above)
paths_written:
  - tests/testmore/*.t files in the target tree
processes_services:
  - none named in the bundle text
sibling_skills:
  - dev-lua-testing-write-tests (the busted side of the separation contract; owns describe/it specs)
  - dev-lua-tdd-drive-development (the busted test-first loop; not this framework)
  - dev-lua-linting-check-code (the luacheck/selene/luacov gate workflows for the same Diver tree)

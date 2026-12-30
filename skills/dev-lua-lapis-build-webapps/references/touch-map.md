# Touch map — dev-lua-lapis-build-webapps

What this skill touches across the project, in the exemplar's shape.
Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - lua
  - luarocks
  - lapis
  - openresty (nginx)
  - busted
  - curl
paths_read:
  - $PWD/app.lua, config.lua, models.lua, nginx.conf, *.rockspec (the app under construction)
paths_written:
  - the app project tree, migrations, specs, and deployment bundles per host
processes_services:
  - the OpenResty server during dev, gate and deployment runs
sibling_skills:
  - dev-lua-fullstack-build-apps (general Lua shape)
  - dev-lua-tiger-style-apply-tiger-style (the code standard)
  - dev-lua-testing-write-tests (test idiom)
  - dev-nix-cross-packaging (Nix packaging of the OpenResty bundle)
external_services:
  - none required; OpenResty and LuaRocks packages come from their official free sources only

dynamic_loading:
  default: shell, editor, lapis, busted
  on_condition: Database tooling loads only for migration or model work; Nix packaging loads only when a Nix bundle is built

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml, references/framework-docs.md
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme

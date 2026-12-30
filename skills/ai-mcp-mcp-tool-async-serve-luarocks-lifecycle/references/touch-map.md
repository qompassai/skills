# Touch map — ai-mcp-mcp-tool-async-serve-luarocks-lifecycle

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - rock_lint
  - rock_make
  - rock_publish
  - rock_test
  - rock_update
  - rock_validate
binaries:
  - luarocks
paths_read:
  - $HOME/.GH/Qompass/gunsmith/src/skillserve.rs (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - /opt/gunsmith (machine: primo)
processes_services:
  - none named in the bundle text
sibling_skills:
  - ai-mcp-mcp-skill-async-run-lifecycle (SK-0014)
  - ai-mcp-mcp-skill-async-serve-skills (SK-0015)
  - ai-mcp-mcp-skill-async-verify-publish (SK-0017)
  - ai-mcp-mcp-task-async-author-task-surfaces (SK-0056)
  - dev-lua-luarocks-manage-lifecycle (SK-0138)
  - dev-rust-cargo-publish-crates (SK-0174)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, skill.yaml
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: luarocks
      provisioned_by: flake
      flake_attrs: luarocks

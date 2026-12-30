# Touch map — dev-lua-stylua-format

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - stylua
paths_read:
  - none named in the bundle text
paths_written:
  - none named in the bundle text
processes_services:
  - none named in the bundle text
sibling_skills:
  - dev-lua-luacats-write-contracts (SK-0137)
  - dev-lua-rose-nvim-develop (SK-0144)
  - dev-lua-tiger-style-apply-tiger-style (SK-0146)
  - diver-lsp-regenerate-configs (SK-0234)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/REFERENCES.md, skill-card.md, skill.yaml
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: stylua
      provisioned_by: flake
      flake_attrs: stylua

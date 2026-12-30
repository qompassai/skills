# Touch map — dev-c-tiger-style-apply-tiger-style

Tiger Style standard for C: a writing/review discipline applied to C code in a target project. It touches no MCP server; its only touches are the project's C source files and the C toolchain named in the bundle.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - clang-format — formatter of record, run on the target project's C sources
  - clang-tidy — static analysis of record; clang/gcc are the compilers the standard's contracts are written against
paths_read:
  - the target project's working tree (machine: hatch or primo, wherever that project lives — no fixed path of record): C source files under review
paths_written:
  - the target project's working tree (machine: hatch or primo, wherever that project lives — no fixed path of record): C source files as written or edited under the standard
processes_services:
  - none
sibling_skills:
  - none
external_services:
  - none

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, skill-card.md (where present), references/ files in the bundle
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-02)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: clang-format
      provisioned_by: flake
      flake_attrs: clang-tools
    - binary: clang-tidy
      provisioned_by: flake
      flake_attrs: clang-tools

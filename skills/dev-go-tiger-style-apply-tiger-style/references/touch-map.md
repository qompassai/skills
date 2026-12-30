# Touch map — dev-go-tiger-style-apply-tiger-style

Tiger Style standard for Go: a writing/review discipline applied to Go code in a target project. It touches no MCP server; its only touches are the project's Go source files and the Go toolchain named in the bundle.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - gofmt — formatter of record, run on the target project's Go sources
  - go vet — analysis gate of record (`go vet`)
paths_read:
  - the target project's working tree (machine: hatch or primo, wherever that project lives — no fixed path of record): Go source files under review
paths_written:
  - the target project's working tree (machine: hatch or primo, wherever that project lives — no fixed path of record): Go source files as written or edited under the standard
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
    - binary: gofmt
      provisioned_by: flake
      flake_attrs: go

# Touch map — dev-java-tiger-style-apply-tiger-style

Tiger Style standard for Java: a writing/review discipline applied to Java code in a target project. It touches no MCP server; its only touches are the project's Java source files and the Java toolchain named in the bundle.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - gradle / maven — the target project's build tool of record (either, per the project); formatting and checks (Spotless named in the bundle) run through that build
paths_read:
  - the target project's working tree (machine: hatch or primo, wherever that project lives — no fixed path of record): Java source files under review
paths_written:
  - the target project's working tree (machine: hatch or primo, wherever that project lives — no fixed path of record): Java source files as written or edited under the standard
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
    - binary: gradle
      provisioned_by: flake
      flake_attrs: gradle
    - binary: maven
      provisioned_by: flake
      flake_attrs: maven

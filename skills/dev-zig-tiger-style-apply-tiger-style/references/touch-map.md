# Touch map — dev-zig-tiger-style-apply-tiger-style

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - item_count_max
  - minimum_zig_version
  - payload_size_bytes
  - snake_case
  - timeout_ms
  - zig_version
binaries:
  - lldb-dap
  - zig
  - zls
paths_read:
  - none named in the bundle text
paths_written:
  - none named in the bundle text
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
external_services:
  - github.com
  - ziglang.org

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/TIGER_STYLE_ZIG.md, references/deltas/0.13.md, references/deltas/0.14.md, references/deltas/0.15.md, references/deltas/0.16.md, references/documentation-and-layout.md, references/reference-module.md, references/version-notes.md, skill.yaml
  date: 2026-12-20
  verification: author spot-verified 2026-12-20 (batch mechanical-05 sample)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: lldb-dap
      provisioned_by: flake
      flake_attrs: lldb
    - binary: zig
      provisioned_by: flake
      flake_attrs: zig
    - binary: zls
      provisioned_by: flake
      flake_attrs: zls

# Touch map — dev-rust-tiger-style-apply-tiger-style

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - catch_unwind
  - checked_add
  - checked_end
  - checked_sub
  - elapsed_ms
  - not_started
  - output_bytes_max
  - queue_capacity
  - retry_count
  - session_status
  - size_of
  - snake_case
  - try_reserve
  - unsafe_op_in_unsafe_fn
binaries:
  - cargo
  - rustc
paths_read:
  - none named in the bundle text
paths_written:
  - $HOME/workspace/tutorial-synthesis-20261127/SYNTHESIS.md (machine: hatch or primo (mirror trees exist on both))
processes_services:
  - none named in the bundle text
sibling_skills:
  - ai-mcp-mcp-skill-async-apply-tiger-style (SK-0004)
external_services:
  - blog.rust-lang.org
  - doc.rust-lang.org
  - github.com
  - rust-lang.github.io

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/TIGER_STYLE_RUST.md, skill.yaml
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: cargo
      provisioned_by: host
      note: project Rust toolchain is rustup-managed (nightly default, user ruling 2026-12-08); a nixpkgs cargo would silently substitute a different toolchain
    - binary: rustc
      provisioned_by: host
      note: rustup-managed toolchain of record

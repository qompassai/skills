# Touch map — media-mesh-check-repairability

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - cargo
  - python3
paths_read:
  - $HOME/workspace/mcp-registry-mesh-review-20261127/REVIEW.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/meshmend-adapt-20261127/ (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - $HOME/workspace/mesh3mf-emitter-20261127/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/mesh3mf-emitter-20261127/RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/mesh3mf-rust-20261127/RECORD.md (machine: hatch or primo (mirror trees exist on both))
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/UPSTREAM.md, skill.yaml
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: cargo
      provisioned_by: host
      note: project Rust toolchain is rustup-managed (nightly default, user ruling 2026-12-08); a nixpkgs cargo would silently substitute a different toolchain
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3

# Touch map — fleet-gate-stack-audit

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - artefact_verify
  - card_verify
  - gate_stack_conformance
  - validate_spec
binaries:
  - cargo
  - rg
paths_read:
  - $HOME/workspace/gate-stack-conformance-20261208/battery (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/gate-stack-conformance-20261208/battery/ (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - none named in the bundle text
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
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
    - binary: cargo
      provisioned_by: host
      note: project Rust toolchain is rustup-managed (nightly default, user ruling 2026-12-08); a nixpkgs cargo would silently substitute a different toolchain
    - binary: rg
      provisioned_by: flake
      flake_attrs: ripgrep

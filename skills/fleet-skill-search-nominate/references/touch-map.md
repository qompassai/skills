# Touch map — fleet-skill-search-nominate

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - content_label
  - desc_hash
  - est_tokens
  - head_path
  - shards_read
  - skill_verify
binaries:
  - cargo
paths_read:
  - $HOME/workspace/custom-skills/fleet-skill-search-nominate (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/fleet-skills-audit-20261208/SKILLS-MANIFEST.json (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - $HOME/.cargo/bin (machine: per-machine binding)
processes_services:
  - none named in the bundle text
sibling_skills:
  - fleet-census-reconcile (SK-0245)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, skill.yaml
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: cargo
      provisioned_by: host
      note: project Rust toolchain is rustup-managed (nightly default, user ruling 2026-12-08); a nixpkgs cargo would silently substitute a different toolchain

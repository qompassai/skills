# Touch map — game-authoring-author-springs

Springs authoring for aux chains using the project torogao-springs Rust crate (branch pax/animation-g6-springs-20261211, not on main at distillation) evaluating ai.qompass.torogao.softbody v1 payloads, proven by SHA-256 state_hash twin-runs.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - cargo — builds/tests the torogao-springs crate in the torogao tree (machine: primo mirror / hatch, per seat)
paths_read:
  - $HOME/workspace/animation-gap-g6-20261211/RECORD.md (machine: hatch) — record of record, sealed
  - references/probe-and-calibration.md in this bundle (machine: hatch)
  - the torogao tree, branch pax/animation-g6-springs-20261211 — crate torogao-springs ($HOME/.GH/NTRanch/torogao (machine: primo))
paths_written:
  - AuxChainSpec / softbody payload data authored into the rig's project files (path per project)
processes_services:
  - none — no unit, process or port; the runtime is a library crate
sibling_skills:
  - game-authoring-author-animation (SK-0342)
  - ai-mcp-mcp-skill-over-mcp-async-drive-torogao (SK-0028)
  - ai-mcp-mcp-skill-over-mcp-async-drive-lumen-sprite-to-3d (SK-0027)
external_services:
  - none — local crate only

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, references/probe-and-calibration.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-05)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: cargo
      provisioned_by: host
      note: project Rust toolchain is rustup-managed (nightly default, user ruling 2026-12-08); a nixpkgs cargo would silently substitute a different toolchain

# Touch map — dev-odin-tiger-style-apply-tiger-style

Tiger Style authoring/review guide for Odin: contract-first, bounded, safety-first code work in the user's project tree, using the Odin toolchain named in the bundle.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - odin — invoked as `odin check` / `odin build -vet -strict-style`, `odin test .` and `odin version` (bundle references)
  - ols — the Odin language server, with checker_args carrying the same full-strength flags
  - odinfmt — the formatter shipped with ols, configured by a reviewed odinfmt.json
paths_read:
  - $HOME/workspace/custom-skills/dev-odin-tiger-style-apply-tiger-style/SKILL.md and references/ (machine: hatch) — the skill bundle itself, read to apply the guide
  - the working project's Odin source files (machine: hatch or primo — wherever the agent is invoked; no fixed project path is named in the bundle)
paths_written:
  - the working project's Odin source files (machine: hatch or primo — wherever the agent is invoked; no fixed project path is named in the bundle)
processes_services:
  - ols language-server process (with odinfmt formatting), as configured in the editor
sibling_skills:
  - none
external_services:
  - none — no external service is called; documentation/source URLs in the references are reading matter only

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md + skill.yaml + references/ of the bundle (read on hatch); subject knowledge of the named toolchain/platform; no live primo probe in this batch
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-03)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: odin
      provisioned_by: flake
      flake_attrs: odin
    - binary: ols
      provisioned_by: flake
      flake_attrs: ols
    - binary: odinfmt
      provisioned_by: flake
      flake_attrs: ols

# Touch map — lupin-revenue-run-pipeline

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - ai.qompass/lupin
  - ai.qompass/phaedrus
mcp_tools:
  - by_status
  - capability_context
  - capability_match
  - feed_summary
  - finding_get
  - finding_list
  - opportunity_list
  - opportunity_submit
  - pipeline_summary
  - query_status
  - research_submit
  - revenue_candidate_draft
  - systems_watched
  - watchlist_list
binaries:
  - lupin
  - phaedrus
  - rg
paths_read:
  - $HOME/.GH/Qompass (machine: hatch or primo (mirror trees exist on both))
  - $HOME/.GH/Qompass/lupin (machine: hatch or primo (mirror trees exist on both))
  - $HOME/.GH/Qompass/phaedrus (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/research-feed-20261019 (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/revenue-alignment-20261019 (machine: hatch or primo (mirror trees exist on both))
  - /opt/lupin/ (machine: primo)
  - /opt/lupin/specs/server.json (machine: primo)
  - /opt/phaedrus/ (machine: primo)
  - /opt/phaedrus/specs/ (machine: primo)
  - /opt/phaedrus/specs/server.json (machine: primo)
paths_written:
  - /opt/lupin/bin/lupin (machine: primo)
  - /opt/lupin/specs/ (machine: primo)
  - /opt/phaedrus/bin/phaedrus (machine: primo)
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted); skill was EXPLICIT tier in the 2026-12-20 census
  sources: SKILL.md, references/live-census-20261219.md, skill-card.md
  date: 2026-12-20
  verification: distilled from the bundle's existing explicit reference enumeration; checked against it 2026-12-20

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: lupin
      provisioned_by: mcp-server
    - binary: phaedrus
      provisioned_by: mcp-server
    - binary: rg
      provisioned_by: flake
      flake_attrs: ripgrep

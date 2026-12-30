# Touch map — fleet-skill-router-scope

Project-scoped skill routing pre-filter: a project's project-fingerprint.toml scopes the skill corpus before skill search + skill-trust ranking. Its demonstrator scripts are bundled Python.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - python3 — runs scripts/route.py and scripts/run_probes.py in this bundle (machine: hatch)
paths_read:
  - project-fingerprint.toml in the project tree being routed (path per project; examples in references/examples/)
  - scripts/probes.json in this bundle (machine: hatch)
  - $HOME/workspace/custom-skills/ (machine: hatch) — the skill corpus being scoped, via skill search
paths_written:
  - none fixed — a fingerprint is authored/amended in the project tree that carries it (path per project); the router itself writes no store
processes_services:
  - none — no unit, process or port
sibling_skills:
  - fleet-skill-trust-record (SK-0272) — ranking after this pre-filter
  - fleet-skill-finder-search (SK-0269)
external_services:
  - none — local corpus and project files only

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, references/SPEC.md, references/examples/, scripts/route.py, scripts/run_probes.py, scripts/probes.json
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-05)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3

# Touch map — fleet-skills-evaluate

Three-tier skill evaluation method (validate structure, benchmark with vs without, gate on the delta) for the project custom-skills tree. No vendor tooling is installed by this skill.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - validate_evals.py — $HOME/workspace/skill-evals-20261219/validate_evals.py (machine: hatch) is the project bundle validator used for Tier 1 structure checks in this programme; the bundle itself names no binary
paths_read:
  - $HOME/workspace/custom-skills/<skill>/ (machine: hatch) — the skill under evaluation, and existing skills' names/descriptions for trigger-collision search
paths_written:
  - the evaluation tasks and results, in the evaluating lane's workdir (path per evaluation; no fixed home named in the bundle)
processes_services:
  - none — benchmark runs are agent sessions run by the host, no named unit or port
sibling_skills:
  - fleet-skill-trust-record (SK-0272)
  - fleet-skill-cards-generate (SK-0268)
external_services:
  - github.com/NVIDIA/skills — upstream method source (skillevaluator) only, no auth

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-05)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: validate_evals.py
      provisioned_by: host
      note: project validator script

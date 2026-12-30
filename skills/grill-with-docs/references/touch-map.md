# Touch map — grill-with-docs

A relentless interview that also creates docs (ADRs and a glossary) as it goes — a delegation wrapper only: its entire body calls the Skill tool twice, for "grilling" and "domain-modeling". No touches of its own beyond those delegations.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - none — delegation wrapper only
paths_read:
  - none — it reads only what the user supplies in the interview conversation
paths_written:
  - none by this wrapper — ADR/glossary files are written by the domain-modeling delegate at that skill's own paths
processes_services:
  - none — no unit, process or port
sibling_skills:
  - grilling (SK-0608) — interview delegate
  - domain-modeling (SK-0607) — ADR/glossary delegate
external_services:
  - github.com/mattpocock/skills and skills.sh — upstream provenance only (MIT), not contacted at run time

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, references/project-intake-notes.md, skill-card.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-08)

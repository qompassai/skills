# Touch map — game-ai-design-agents

Game-AI design/build discipline for simulated NPC/enemy agents, re-implemented in Rust on the project seeded fixed-step core (FSM/HFSM/behaviour tree/utility/GOAP, perception/blackboard, A*/flow fields, steering). Code-level method for the host title; no server or binary.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - none — implementation and its mechanical gates are Rust code/tests in the host title, no named binary
paths_read:
  - references/pathfinding-and-layers.md and references/upstream-provenance.md in this bundle (machine: hatch)
paths_written:
  - the host title's agent code at its own repo path (per project; no fixed home named)
processes_services:
  - none — no unit, process or port
sibling_skills:
  - game-authoring-author-animation (SK-0342) — explicitly out of scope here: timeline actor direction is that system's, not this skill's
external_services:
  - github.com/gamedev-skills/awesome-gamedev-agent-skills — upstream source (Apache-2.0), method adapted, no auth

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, skill-card.md, references/pathfinding-and-layers.md, references/upstream-provenance.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-05)

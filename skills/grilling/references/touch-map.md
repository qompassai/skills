# Touch map — grilling

The grilling interview method itself: work a plan/decision as a design tree in rounds, asking the whole frontier each round with a recommended answer, looking up facts (filesystem/tools, via a fresh-context sub-agent) rather than asking the user for them. Conversational method — no fixed server, binary or path.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - none — conversational method; fact lookups use whatever tools the host supplies for the question in hand
paths_read:
  - facts from the environment (filesystem, tools) as a frontier question requires them — paths per question, no fixed set named in the bundle
paths_written:
  - none — the shared understanding is conversational; this skill does not act on it or write a file until the user confirms
processes_services:
  - none — no unit, process or port
sibling_skills:
  - grill-me (SK-0602)
  - grill-with-docs (SK-0603)
external_services:
  - none — no external service is contacted

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, references/project-intake-notes.md, skill-card.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-08)

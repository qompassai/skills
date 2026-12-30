# Touch map — game-level-design-gates

Level-design verification for project titles: blockout/sightline/critical-path discipline plus three gates re-implemented in Rust against the title's own level data (held-keys soft-lock search, measured-jump traversal, pacing-as-data).

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - undetermined: binaries — the three gates are described as Rust re-implementations against project level data, but the bundle names no crate, binary or invocation for them
paths_read:
  - references/level-checks.md and references/upstream-provenance.md in this bundle (machine: hatch)
  - the title's level data as shipped, and its measured movement envelope from the movement implementation — paths per title
  - the title's pacing contract, named in its design record — path per title
paths_written:
  - gate reports — soft-lock states with reaching paths, traversal failures with margins, and the pacing sequence with deviations; destination per title's record
processes_services:
  - none — no unit, process or port is run by this skill
sibling_skills:
  - game-design-construct-level (SK-0361) — design-side counterpart, distinct boundary
external_services:
  - GitHub (github.com) — upstream gamedev-skills/awesome-gamedev-agent-skills (Apache-2.0), adaptation source only; no account/auth use

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, skill-card.md, references/level-checks.md, references/upstream-provenance.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-06)

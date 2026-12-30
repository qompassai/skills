# Touch map — game-rpg-design-numbers

RPG systems design for project titles — stats and derived values, XP/level curves, damage formulas, economy sources and sinks, loot tables — expressed as data shapes bound to project content formats and checked by a balance check implemented in Rust. Every default number is labelled an unmeasured starting point until project play data replaces it.

mcp_servers:
  - none — design/method skill; no MCP server is driven
mcp_tools:
  - none — no MCP tools are called
binaries:
  - none named in the bundle — the balance check is implemented in Rust over the title's shipped content data; no check binary name or path is of record
paths_read:
  - the title's content data in project formats (stats, curves, loot, economy) and its design record with stated targets — in the title's own project (machine: hatch or primo, per title); play data when it exists
paths_written:
  - RPG system designs as content data (with labelled constants and a design-record entry per formula decision) and balance-check reports (time-to-level, time-to-kill, source/sink sums, loot expected value) against the recorded targets (machine: hatch or primo, per title)
processes_services:
  - none — no unit, daemon, process or port is started
sibling_skills:
  - none named in the bundle as a registry sibling
external_services:
  - none — no external services, credentials or network access (skill-card); upstream github.com/gamedev-skills/awesome-gamedev-agent-skills @ 47ad6542 (Apache-2.0) is provenance only

provenance:
  generated_from: author knowledge + bundle text (+ live probe where done)
  sources: SKILL.md, skill-card.md, references/rpg-data-shapes.md, references/upstream-provenance.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-07)

# Touch map — game-2d-direct-sprite-acting

Sprite-acting direction: layered transform/timing math (primary, secondary, ambient) over existing sprites, with Bevy/Rust implementation notes. It creates no new art and touches only the host game's sprite transforms/code.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - none — no binary; implementation is Rust/Bevy code in the host game, per references/bevy-notes.md
paths_read:
  - references/techniques.md and references/bevy-notes.md in this bundle (machine: hatch)
  - the host game's existing sprites and scene code (path per project)
paths_written:
  - the host game's animation/transform code at its own path (per project; no fixed home named)
processes_services:
  - none — no unit, process or port
sibling_skills:
  - game-authoring-author-animation (SK-0342)
external_services:
  - none — local authoring only

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, references/techniques.md, references/bevy-notes.md, skill.yaml
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-05)

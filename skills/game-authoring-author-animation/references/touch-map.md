# Touch map — game-authoring-author-animation

Animation-authoring discipline across six media (2D rig, sprites/pixel, 3D skeletal, cel, GIF, composite): shipped motion is a frozen deterministic spec (torogao-motion-clip/2 for rig/skeletal clips, strip sheets, frame lists). Method over the host project's animation artefacts.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - none named in the bundle — per-medium tooling is the host project's/engine's own
paths_read:
  - the source motion / extracted title's animation, where converting (path per title)
paths_written:
  - frozen motion artefacts — torogao-motion-clip/2 clips, sprite strip sheets, cel/GIF frame lists at the project's own path (per project)
processes_services:
  - none — no unit, process or port
sibling_skills:
  - game-authoring-author-springs (SK-0344)
  - game-2d-direct-sprite-acting (SK-0333)
  - game-2d-author-pixelcore (SK-0328)
external_services:
  - none — local authoring only

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-05)

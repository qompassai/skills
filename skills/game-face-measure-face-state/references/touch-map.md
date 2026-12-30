# Touch map — game-face-measure-face-state

Face-state measurement discipline for torogao candidates: candidates are read at judged display sizes against the §1 metric set (aperture, brow, mouth, fluids) and recorded in candidate tables; the user's eye is the gate, not any automated number.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - none — measurement is by judged-size reading and candidate tables; Blender is named only for its glTF exporter's panel-binding behaviour, no binary invocation is prescribed
paths_read:
  - $HOME/workspace/engine-terminology-20261103/TERMINOLOGY.md (machine: hatch) — D-655 terminology of record
  - $HOME/workspace/rig-lessons-20261127/LESSONS.md (machine: hatch) — cited rig lessons
  - the candidate series under measurement — renders/panels per candidate, path per round
paths_written:
  - candidate measurement tables in the Torogao report format (one row per candidate) — in the round's report/record, path per round
processes_services:
  - none — no unit, process or port is run by this skill
sibling_skills:
  - game-nsfw-face-specify-nsfw-face-states (SK-0292) — the specification counterpart
external_services:
  - none — local/free only; no external service is called

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-06)

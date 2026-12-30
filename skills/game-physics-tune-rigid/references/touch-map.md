# Touch map — game-physics-tune-rigid

Tunes rigid-body physics in project titles on the fixed-step simulation — solver step rate, collision margins, friction/restitution, continuous collision, sleep thresholds — verified by two Rust probes (a tunnelling test and a step-rate probe) against the project sim. Rigid bodies only: bone/spring/auxiliary-chain dynamics are a disjoint system and are never tuned here.

mcp_servers:
  - none — design/method skill; no MCP server is driven
mcp_tools:
  - none — no MCP tools are called
binaries:
  - none named in the bundle — the two probes are re-implemented in Rust against the title's project fixed-step sim and run in its headless build; no probe binary name or path is of record
paths_read:
  - the title's fixed-step simulation, its physics data (rates, margins, material pairs), and measured gameplay velocities for its fastest body archetypes — in the title's own project (machine: hatch or primo, per title)
paths_written:
  - tuned physics values recorded in the title's physics data together with the step rate they were tuned under, plus the tunnel-test and step-rate probe reports (pass-through counts per grid cell; divergence per candidate rate) (machine: hatch or primo, per title)
processes_services:
  - the title's headless sim running the two probes — no named unit or port
sibling_skills:
  - game-authoring-author-springs (SK-0344) — the disjoint spring/R-6 derive-and-probe system this skill routes spring work to (with project_bone_dynamics, named in the bundle as a system, not a skill)
external_services:
  - none — no external services, credentials or network access (skill-card); upstream github.com/gamedev-skills/awesome-gamedev-agent-skills @ 47ad6542 (Apache-2.0) is provenance only

provenance:
  generated_from: author knowledge + bundle text (+ live probe where done)
  sources: SKILL.md, skill-card.md, references/rigid-probes.md, references/upstream-provenance.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-07)

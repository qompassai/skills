# Touch map — game-perf-measure-frames

Performance work for project titles as a measured loop — profile before touching code, triage by frame-time share, fix at the confirmed cause, re-measure the same capture, and report frame-time distributions (median and p95) against the title's own recorded baselines, with a p95 CI-gate shape. Engine-independent; budgets are project measurements or labelled unmeasured starting points.

mcp_servers:
  - none — design/method skill; no MCP server is driven
mcp_tools:
  - none — no MCP tools are called
binaries:
  - none named in the bundle — the frame-stats harness is part of the title's own tooling, re-implemented for the project renderer, usable by hand and by the gate; no harness binary name or path is of record
paths_read:
  - the title's build with the project renderer's frame instrumentation (frame begin/end, per-pass timings) and its recorded baseline captures — in the title's own project (machine: hatch or primo, per title; the bench machine and its load state are named in each capture)
paths_written:
  - frame-capture run artefacts (scene, build hash, hardware, sample count, median/p95, per-system share) and the before/after performance report, kept with the title's run artefacts in its project (machine: hatch or primo, per title)
processes_services:
  - the title's build running under the frame-stats harness on the bench machine — no named unit or port
sibling_skills:
  - game-engine-optimize-godot-performance (SK-0376) — engine-specific Godot tuning; this skill's measurement contract governs what may be claimed where both apply
external_services:
  - none at runtime — no external services, credentials or network access (skill-card); the upstream source, github.com/gamedev-skills/awesome-gamedev-agent-skills @ 47ad6542 (Apache-2.0), is provenance cited in references/upstream-provenance.md, not called

provenance:
  generated_from: author knowledge + bundle text (+ live probe where done)
  sources: SKILL.md, skill-card.md, references/frame-loop.md, references/upstream-provenance.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-07)

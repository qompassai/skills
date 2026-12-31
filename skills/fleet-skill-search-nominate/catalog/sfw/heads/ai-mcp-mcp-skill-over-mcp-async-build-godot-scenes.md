---
name: ai-mcp-mcp-skill-over-mcp-async-build-godot-scenes
description: >-
  Build scenes from a written spec, never by improvisation: draft the
  node/entity tree first, create the container, add children in order,
  set every required property explicitly (collision shapes are never
  left null), use project-relative paths only, then run the result to
  verify. Written for torogao's project-scene-spec/1 loader as the
  write-side mirror of fathom's Godot census. Use when generating a
  scene from a spec in any project tool, or reviewing an agent-built
  scene. Trigger keywords: scene builder, plan tree, build from spec,
  create scene, add node, scene manifest, run to verify.
license: Apache-2.0
compatibility: Requires an project scene runner for the project-scene-spec/1 loader (torogao) to build and run the scene to verify; Godot is an oracle/interop endpoint only, never the authoring engine.
metadata:
  origin_lane: skills-adaptation-20261216/tranche2-godot
  content_label: sfw
---


# Scene Builder — plan, build from spec, run to verify

## Source

Adapted in the project's own words from the `godot-mcp-scene-builder`
skill in the primo Godot skills pack (`/home/phaedrus/.godot/skills` on
primo, a primo path), reviewed in hatch
`~/workspace/godot-skills-review-20261216/` (CENSUS.md, verdict
ADAPT-AS-SKILL, rank (b)5). The source's named third-party MCP tools do
not exist in the fleet; what transfers — and what this skill keeps —
is the workflow, re-pointed at torogao's `scene_spec` loader for
project-scene-spec/1. Licence: none found anywhere in the source pack;
treated as most permissive under the project NO-LICENCE standard
(user ruling 2026-12-16); the terms ledger records "licence: none
found". No source prose or code copied.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-over-mcp-async-build-godot-scenes/SKILL.md (~1455 est. tokens)

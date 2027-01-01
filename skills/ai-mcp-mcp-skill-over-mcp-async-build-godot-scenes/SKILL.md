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
  domain: game-development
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

## Purpose

An agent-built scene fails in predictable ways: children added before
the container exists, a collision node with no shape, absolute paths
from the authoring machine, and no verification pass. The discipline
below removes all four. It applies to any spec-driven builder, Godot
or project.

## Workflow

1. **Draft the tree on paper first.** Root type, every child, every
   child's role, in order. The draft is a reviewable artefact; a tree
   that cannot be written down cleanly is not ready to build.
2. **Create the container before its contents.** No step may reference
   a scene, parent, or resource that an earlier step has not created.
   Order the build steps so this holds mechanically.
3. **Add children in tree order**, one spec entry per node: name,
   type, parent path, and the complete property set for that node.
4. **Set required properties explicitly.** A collision shape with no
   shape resource, a sprite with no texture decision, an area with no
   layer/mask decision — each is an unfinished node, not a default.
   The spec names a value or names the deliberate absence.
5. **Project-relative paths only.** Assets are referenced by their
   in-project path (`res://` in Godot terms; the spec's own asset IDs
   in project terms). A path from the authoring machine's filesystem
   is a defect that breaks on every other machine.
6. **Attach behaviour last**, after structure verifies, and under the
   relevant style skill (for GDScript, `dev-gdscript-tiger-style-apply-tiger-style`).
7. **Run to verify.** Load or run the built scene through the real
   consumer (the project scene loader; a headless Godot run under
   `dev-gdscript-godot-apply-tiger-style` for Godot output) and gate on its log,
   not its exit code. An unrun scene is an unverified claim.

## Operating rules

- **The spec is the document of record.** If the built scene and the
  draft tree disagree, the build is wrong; fix the build or amend the
  draft explicitly — never let the two drift silently.
- **Determinism:** the same spec builds the same tree. Any step whose
  output depends on run order, timing, or machine state is a defect.
- **Bounded builds:** the spec states its node count; a build that
  produces materially more nodes than the draft is stopped and
  reported, not trimmed quietly.
- **Verification evidence:** the run record names the spec, the
  builder, the consumer used to verify, and the log verdict.

## Review checklist

- [ ] Draft tree exists and matches the built scene node-for-node.
- [ ] Creation order valid: no forward references.
- [ ] No null shapes, unassigned required properties, or implicit
      layer/mask decisions.
- [ ] All asset references project-relative.
- [ ] Built scene run through its real consumer; log gated.

## Guardrails

- Preconditions: the written spec (draft node/entity tree) exists before any build step and is the document of record for the scene.
- Forbidden: improvising scene structure the spec does not name; leaving a required property — collision shapes above all — null or defaulted silently; project-external (absolute) paths in the scene.
- Stop conditions: the built scene and the draft tree disagree — stop and fix the build or amend the draft explicitly; a step whose output depends on run order, timing, or machine state is a defect, not a result.
- user-escalation acts: adopting a new scene-spec version or a new external-engine route for a scene stays an user ruling.

## Outputs

- Artefacts: the built scene (container + children in spec order, every required property set explicitly) and the run-to-verify result.
- Homes: the target project's tree, at project-relative paths only; this skill writes nothing of its own.
- Formats: project-scene-spec/1 — the spec document and the scene manifest in the loader's shapes.
- Verification: the built scene is run and its tree diffed against the draft spec; determinism — the same spec builds the same tree.
- Failure output: the spec/build disagreement named node by node; the scene is not called built on a failed run.

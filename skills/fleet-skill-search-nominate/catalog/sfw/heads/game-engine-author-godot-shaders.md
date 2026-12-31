---
name: game-engine-author-godot-shaders
description: >-
  Portable shader-effect recipes rewritten for the project's WGSL/GLSL
  surfaces: alpha-scissor and alpha-hash dissolve, per-instance
  hit-flash without breaking batching, triplanar projection for
  UV-less geometry, wind sway in the vertex stage, depth-based
  screen-space effects, and the cost rules behind them (branchless
  selection, vertex-before-fragment work, no macro toggles). Use when
  porting an effect seen in a Godot project, or authoring one of these
  effects for torogao/lumen. Extends local-vfx-* and
  media-particles-dissolve. Trigger keywords: dissolve, hit-flash,
  instance uniform, triplanar, alpha scissor, alpha hash, wind sway,
  screen-space effect, depth reconstruction.
license: Apache-2.0
metadata:
  origin_lane: skills-adaptation-20261216/tranche2-godot
  content_label: sfw
---


# Shader Effect Recipes — project WGSL/GLSL form

## Source

Adapted in the project's own words from the `godot-shaders-basics`
skill in the primo Godot skills pack (`/home/phaedrus/.godot/skills`
on primo, a primo path), reviewed in hatch
`~/workspace/godot-skills-review-20261216/` (CENSUS.md, verdict
ADAPT-AS-SKILL, rank (c)2). Licence: none found anywhere in the source
pack; treated as most permissive under the project NO-LICENCE standard
(user ruling 2026-12-16); the terms ledger records "licence: none
found". Recipes are re-expressed for project shader surfaces; no source
shader code is copied.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-engine-author-godot-shaders/SKILL.md (~1200 est. tokens)

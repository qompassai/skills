---
name: media-particles-dissolve
description: >-
  A surface breaks into grains around a brush point and reassembles
  when the brush leaves: area-weighted surface sampling (cumulative
  area table, barycentric placement, stable per-grain seeds) and ONE
  erosion function evaluated at rest positions, shared by the solid
  pass and the point pass, so the solid clips and the grains fade over
  the same threshold; picking always against the intact mesh. Project
  form replaces the pointer with the engine's picking (cursor, gaze,
  timeline driver) and the live loop with a frozen exposure parameter.
  Use for inspect/specimen surfaces in 3D scene authoring, reveal and
  examination interactions, or any surface that should shed and regrow
  material. Trigger keywords: particle dissolve, surface sampling,
  erosion function, grains, specimen inspect, brush dissolve.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  origin_lane: mengto-adapt-cluster-a-20261215
  content_label: sfw
---


# Particle Dissolve — one erosion function, two passes

## Provenance

Adapted clean-room from MengTo's `hover-particle-dissolve` (MengTo/
Skills, MIT, © 2026 Meng To; census of record
`~/workspace/mengto-census-lane-20261215/CENSUS.md`, 3d category,
ADAPT-CANDIDATE top-5 #3). The mechanism is renderer-agnostic math;
the project formulation replaces the web pointer with engine picking
and the per-frame easing with a spec parameter, so a dissolve can be
authored, frozen and replayed like any other project motion
(D-1397). No JavaScript carried over.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/media-particles-dissolve/SKILL.md (~1671 est. tokens)

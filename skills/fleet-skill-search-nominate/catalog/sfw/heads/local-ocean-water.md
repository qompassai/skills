---
name: game-env-author-ocean-water
description: >-
  Open-ocean water for project 3D scenes: a deep-water Gerstner spectrum
  (ocean-spec/1) shaded per pixel from its analytic derivatives, each wave
  faded at its own pixel footprint, Jacobian crest foam, Fresnel sky
  reflection plus a half-resolution planar pass, HDR sun glitter,
  subsurface crest light, Kelvin wakes and buoyancy queries that invert
  the same spectrum the renderer draws — plus the sheltered-water
  (harbour) variant: depth-aware planar reflections, rain rings,
  four-probe hull flotation and turn-following wake trails. Use when a
  torogao/lumen scene, WebGL/WebGPU output, or verdict still needs a sea,
  a horizon, a harbour, boats that float, or water that stays sharp from
  2 m above the waves to the horizon. Trigger keywords: ocean, Gerstner,
  sea state, foam, wake, buoyancy, harbour water, planar reflection.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  origin_lane: mengto-adapt-cluster-a-20261215
  content_label: sfw
---


# Ocean Water — one spectrum, shaded per pixel, queried by hulls

## Provenance

Adapted clean-room from MengTo's `3d-ultra-realistic-water` and
`3d-harbour-water` skills (MengTo/Skills, MIT, © 2026 Meng To;
census of record `~/workspace/mengto-census-lane-20261215/CENSUS.md`,
3d category, verdicts ADAPT-CANDIDATE top-5 #1 and STUDY-fold). The
mechanisms and their measured constants are rprojectd here as project
procedure for the native render surfaces (torogao-render3d, the
WebGL/WebGPU output lane); no JavaScript is carried over. Where the
source is a live web scene, the project form is a frozen spec: the
spectrum, sea state and wake field are data; time enters through the
scene clock only.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-env-author-ocean-water/SKILL.md (~2770 est. tokens)

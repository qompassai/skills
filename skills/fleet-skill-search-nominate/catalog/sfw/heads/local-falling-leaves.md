---
name: game-scene-author-falling-leaves
description: >-
  Falling leaves, petals, blossom or ash that read as leaves rather than confetti: each leaf tumbles on its own axis (face, edge, face again) and its sideways slip is driven by that same tumble, ninety degrees out of phase; both faces are baked and differ; density is set by band area, not count; recycling is ahead of the camera in 3D and across the viewport in 2D. Trigger when an ambient-life scene needs drifting foliage, petals or snowfall shapes with a recognisable silhouette.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  category: animation-motion
  content_label: sfw
---


# Falling Leaves (tumble→slip coupling)

Make the falling thing read as a leaf. Reach for
`game-scene-animate-ambient-life` for generic motes and atmosphere; reach for
this when the shape has to be recognisable — autumn maple, sakura
petals, blossom, ash, shaped snowfall. The mechanism is one
coupling ambient-life did not previously state, plus the budgeting
discipline around it.

## Build the tumble first

Turn each leaf about its own long axis so it shows its face, thins
to nothing edge-on, then opens out on the other side. **That instant
of near-disappearance is what the eye reads as "leaf."** A sprite
that only spins in the picture plane reads as confetti, a coin or a
paper scrap, however good the artwork is.

- Drive two axes, not one: `roll` turns the leaf within the picture
  plane; `spin` turns it through the plane (in 2D, a horizontal
  scale that crosses zero). Each leaf gets its own rate for both.
- In 3D, instance **quads, never point sprites** — a point sprite
  always faces the camera, can never turn away, and can never go
  edge-on. That single constraint decides the whole implementation.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-scene-author-falling-leaves/SKILL.md (~1422 est. tokens)
- skill.yaml — 528 bytes

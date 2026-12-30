---
name: game-env-author-polar-landscape
description: >-
  Environment craft for 3D scene authoring: a landscape that stays quiet behind a subject — a noise heightfield on a polar grid so resolution follows the lens, ground coloured by slope and moisture rather than texture, instanced grass whose wind costs nothing on the CPU, scattered stones from the same height function, a six-stop sky, a star field confined to the reachable band, and time of day as interpolation between full states. Trigger when a scene needs terrain that makes a subject look like it is somewhere.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  content_label: sfw
---


# Polar Landscape

A backdrop has one job: make the subject look like it is somewhere.
Everything here is chosen so the landscape reads at a glance and
then gets out of the way. This is environment craft for the project's
3D scene authoring surface (`game-nsfw-3d-author-scenes`); weather on
top of it is `game-env-build-weather-system`; seasonal re-parameterisation
of environments is the environment lock's season vector (Cluster A/B
territory — do not duplicate it here).

## Ring the camera with a polar grid

Do not build a square heightfield. A long lens sees a narrow wedge,
so a square grid spends most of its triangles behind the camera and
still runs out of resolution at the horizon. Sample on a polar grid
centred under the camera, radial rings spreading as they recede
(`rad ∝ t^2.4`): every ring covers roughly the same number of screen
pixels, so two thousand triangles near the subject beat two hundred
thousand spread evenly. **Watch the winding** — on a polar grid it
is easy to wind every quad the wrong way and end up looking at the
sky through the ground; orbit under the horizon once, deliberately,
before building anything on top.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-env-author-polar-landscape/SKILL.md (~1551 est. tokens)
- skill.yaml — 598 bytes

---
name: game-env-build-weather-system
description: >-
  Weather as a state system for ambient-life and environments, not a pile of effects: rain anchored inside the frustum, a storm that is the same rain leaned on rather than a second system, lightning on its own light with thunder scheduled by distance, a blizzard as a slow envelope, falling snow and settled snow as two separate variables, wet ground, and ambience that loops with no seam. Trigger when a scene needs clear/rain/storm/snow as states a viewer or timeline can turn.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  category: animation-motion
  content_label: sfw
---


# Weather System

Weather fails in two ways: the particles miss the camera entirely,
or every state is a separate system that shares nothing. Both are
avoidable. Weather here is **one state record with modifiers**,
consumed by ambient-life and environments scenes; the ground it
falls on is `game-env-author-polar-landscape`.

## Anchor the volume in the frustum

The first version of any rain system puts a world-sized box of
particles around the origin and looks empty: with a long lens the
camera sees a narrow cone, so almost every drop is off-camera. Build
a small volume (narrow, deep, tall) and carry it in front of the
camera, facing the way the camera faces. Disable frustum culling on
it — it moves every frame and its bounding sphere will fight you.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-env-build-weather-system/SKILL.md (~1601 est. tokens)
- skill.yaml — 535 bytes

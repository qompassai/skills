---
name: game-env-build-weather-systems
description: >-
  Treat weather as a deterministic state system, not a pile of effects:
  a frustum-anchored rain volume, a storm that is the same rain leaned
  and driven harder, lightning on its own light with thunder scheduled
  by distance, snow that blows into blizzards and settles into ground
  cover, wet ground as a ground-state consequence, and seamless looping
  ambience. Trigger when a scene needs clear, rain, storm, or snow as
  a named state a viewer or a title can turn — or when weather is being
  added as separate one-off effects that share nothing.
metadata:
  category: animation-motion
  content_label: sfw
---


# Weather Systems

Weather is a state, not an effect. A scene does not have "a rain
effect", "a storm effect", and "a snow effect" bolted on separately;
it has one weather record, one fixed-step update that advances that
record, and render surfaces that read the record. Change the record
and the whole scene — particles, light, fog, ground, sound — moves
together, because all of it was derived from the same values.

Plain-English version: build the smallest system that can be calm,
then let rain be that system with its dials turned, and a storm be
the rain leaned harder still. If a second system appears, the design
has already failed.

## Provenance

- Source technique: `threejs-weather` (web-design, ADAPT-CANDIDATE,
  census detail #16).
- Subject path:
  `~/workspace/mengto-census-lane-20261215/subject/agent-skills/web-design/threejs-weather/`
- Licence: MIT, © 2026 Meng To.
- Census of record: `~/workspace/mengto-census-lane-20261215/CENSUS.md`
- Project surfaces served: ambient-life (the living-scene layer) and
  environments / Route E (the environment record a scene is built
  from). This skill supplies the weather record and its update rules;
  those surfaces consume it as data.
- Clean-room note: this is an project reformulation in its own words.
  No source prose or code is carried over.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-env-build-weather-systems/SKILL.md (~4272 est. tokens)
- skill.yaml — 752 bytes

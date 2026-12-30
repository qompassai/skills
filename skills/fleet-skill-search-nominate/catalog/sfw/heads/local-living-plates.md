---
name: game-env-animate-living-plates
description: >-
  Make a painted or pixel background plate live as environments Route E data: an alive table written from the plate before any effect, depth bands with parallax and a breathing camera, rain in three depths, sway-from-anchor strips lifted out of the painting, breathing light shafts, flicker sources, and a light post pass — all consumed by the plate compositor under a fixed-step deterministic update. Trigger when a Route E environment plate needs to feel alive instead of static.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  category: animation-motion
  content_label: sfw
---


# Living Plates (Route E ambient layer)

A background feels alive when many small motions run at once, each
with its own clock, at its own depth, and **fixed to something in
the picture**. Never animate the plate as a whole. Cut things out of
it, draw things behind it through masks, and lay things in front of
it in depth. This skill is the data form of that recipe for the
environments Route E plate/band route (`game-env-build-environments`); the
general ambience craft remains in `game-scene-animate-ambient-life` — this skill
is the plate-specific, parameterised layer.

## The alive table comes first

Before any effect is written, read the plate and write its **alive
table** as data, in plate pixels (the painting's own coordinates,
never the screen's): for every region — what would move here, what
is it fixed to, where does the light come from, which surfaces catch
rain and light? Anchors are taken from the plate (scan a column for
the last solid pixel to hang a frond from a canopy's real edge),
never guessed. An anchor-check pass runs at build time and refuses
a pour or leak with nothing painted above it: guessed coordinates
gave hanging fronds floating under a canopy and a waterfall hanging
in front of the sky beside its cliff — both fine in the table, wrong
in the picture. An effect not tied to something in the picture reads
as a sticker on the glass.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-env-animate-living-plates/SKILL.md (~1611 est. tokens)
- skill.yaml — 531 bytes

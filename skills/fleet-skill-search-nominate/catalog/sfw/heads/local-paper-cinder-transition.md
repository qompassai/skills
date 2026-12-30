---
name: game-scene-author-paper-cinder-transition
description: >-
  A burn transition class for the dream-transitions catalogue: one composite pass over a frozen old frame and a live new scene, where a ragged ember front — bright beading thread, luminous ember gradient, torn porous charcoal — sweeps the frame on the timeline clock and the new scene is revealed live behind it. Trigger when a scene or chapter change should be eaten by a line of fire rather than faded, slid or dissolved.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  category: animation-motion
  content_label: sfw
---


# Paper Cinder Transition

A page does not fade into the next one; it is eaten by a line of
fire. This is the burn class the dream-transitions catalogue lacked
(it has bloom, dissolve, iris, match-cut — no burn). It extends
`game-scene-build-dream-transitions`; the catalogue's other classes and the
one-clock discipline (D-1397) still govern. For a burn that is a
loading ornament rather than a scene change, this is the wrong
tool.

## The mechanism

**One composite pass decides, per pixel, whether it belongs to the
frozen old frame (ahead of the line), to the burning zone (the
line), or to the live new scene (behind it), from a single signed
distance to a noisy front.** Remove any of the three layers and it
stops reading as fire: no frozen frame and the old scene keeps
moving under the flame; no live scene and the reveal is a still; no
pixel-true distance and the edge is a soft blotch.

```
xc     = signed distance to the front, in pixels (+ ahead, − burnt)
reveal = clamp(0.5 − xc/aa, 0, 1)        // new scene from the front back, cut to the pixel
col    = mix(frozen, live, reveal)
col    = mix(col, charcoal, bed × pores) // torn, porous char band, alpha-masked
col   += flame(xc) + charGlow(xc)        // additive thread, ember zone, tight glow
```


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-scene-author-paper-cinder-transition/SKILL.md (~1556 est. tokens)
- skill.yaml — 567 bytes

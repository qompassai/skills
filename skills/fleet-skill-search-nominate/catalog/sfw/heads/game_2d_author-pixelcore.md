---
name: game-2d-author-pixelcore
description: >-
  Pixel frames from primitives, not sprite sheets: frames are depth planes;
  surfaces: shape (which pixels), form (facing/depth), material (composition,
  light response), lit by computed deferred-2D operators (key, fill, lamps,
  cast/contact shadow, occlusion, haze, reflection, gloss, bloom, palette
  snap) moved by motion operators (rigid parts on pivots, warps from a held
  edge, shared fields, cycles/states), never painted shading/pasted bitmaps.
  frame spec; gated workflow (clock>blockout>test strip>light
  one-by-one>motion>look rounds>capture>handover); debug views; pixel laws
  (whole-pixel held steps, clusters not speckle, seeded determinism,
  byte-identical loop closure). Use making/reviewing pixel art, pixel
  loops/films/stills, parallax scenes, character sheets, or 2D computed
  lighting for lumen/torogao 2D emission. Trigger keywords: pixel animation,
  pixel art composition, depth planes, deferred 2D lighting, light operators,
  motion operators, no sprite sheets, look rounds, palette snap.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  category: animation-motion
  content_label: sfw
---


# Pixelcore Animation — frames composed, lit, and moved by operators

A pixel frame is not drawn. It is **composed**: a stack of depth planes,
surfaces built from shape + form + material, light computed over the stack,
and motion applied as operators to the painted shapes. Because every frame
is a composition of named primitives, a frame is a spec — animatable by
construction, measurable per operator, and reproducible from a seed. That
is the project's code-as-animation doctrine (D-1397) expressed in the pixel
medium: the spec is the truth, the pixels are its emission.

**Provenance.** Adapted clean-room from xikhar/pixelcore
(github.com/xikhar/pixelcore, MIT, © 2026 Shikhar; seat LICENSE verified
2026-12-16 in the linkwalk2 tranche-1 build — see the programme record).
The method — primitive families, deferred-2D light model, frame spec, and
the round/shot/record gate discipline — is re-expressed here in project
words for the project's pixel medium. **Non-transfers:** the upstream
WebGL2/Node engine and its scripts are *study material only*, not an project
dependency (native-tooling doctrine: the mechanism is re-implemented in
project tooling — lumen's computed-light / WebGPU authoring lane is the
nearest home — never imported as JS); upstream subject kits, gallery
frames, palettes, and page templates are not adopted; no upstream code is
copied into this skill.

## 1. The six primitive families

Every thing in a frame answers six questions. If one has no answer, the
thing is not yet composable.

| Family | What it is | The question it answers |
|---|---|---|
| Plane | A depth band with its own parallax factor, value range, haze share, and detail level | How far away is it? Does it scroll? How dark may its darks go? |
| Shape | A pixel mask — silhouette with its edge treatment decided on purpose | What is its outline? Where is the edge quiet, where broken? |
| Form | Per pixel: surface coordinates (u, v), a facing (normal), a depth offset | Which way does each pixel face? Where would light and shade sit? |
| Material | A colour ramp, a pattern laid in (u, v), wear, emission, and light-response properties | What repeats? Is it matte, glossy, lit-through, mirroring, or unlit? |
| Light operator | One cause in the lit frame, with its own switch and its own debug view | Which operators touch this surface? Which does it cause? |
| Motion operator | One way a painted shape changes over time | What moves it, driven by what, with what phase? Does its light follow? |

A noun is not a primitive. "A roof" cannot be composed; "a pitched plane in
overlapping courses, glossy, casting shadow, behind the play plane" can.
When a brief names a thing, translate it into the six families before
touching pixels (see §4).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-2d-author-pixelcore/SKILL.md (~4033 est. tokens)

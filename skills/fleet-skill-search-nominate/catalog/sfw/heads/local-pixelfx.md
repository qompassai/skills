---
name: game-2d-author-pixelfx
description: >-
  Deterministic code-authored pixel effects asset-free: pure/fixed-step
  functions of t into colour (hard ramp-stepped, dithered/truly translucent
  alpha) + additive light (glow, pools, impact), composited over scene: colour
  + light. `act` block (bodies): pose keys, wind-up pre-t=0, release pose,
  hits {t, stop, shake, amp, push} (hitstop freeze, target reaction), readable
  sans effect code. Loop (1-line direction, draft, contact sheet, look, fix
  worst, rerender; 3+ rounds); lint (spills, seams, unseeded randomness, slow
  frames, act order); quality (lines/light not fills, translucent volumes,
  phased choreography, reads at 1x); sprite-sheet export: transparent grid +
  Aseprite JSON (rects, durations, fps, loop, pivot, act). Use
  creating/reviewing pixel, impact/spell/weather/UI effects, chained moves, or
  game juice for torogao/lumen. Trigger keywords: pixel VFX, pixel effects,
  act model, hitstop, wind-up recovery, two-buffer compositing, light buffer,
  contact sheet, sprite sheet export.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  category: animation-motion
  content_label: sfw
---


# PixelFX — code-authored pixel effects with acted timing

An effect here is a small piece of code, not an image. It can be played
live, recoloured, mirrored, reseeded, chained into a move, and rendered to
a sprite sheet for any engine — because nothing in it is baked. Two ideas
carry the whole method: the **two-buffer frame** (colour + light) and the
**act** (the body's timing around the effect, as data). Everything else is
the discipline that keeps those two honest: seeded determinism, a fixed
simulation step, and a render–look–fix loop with a lint gate.

**Provenance.** Adapted clean-room from patch-gg/pixelfx
(github.com/patch-gg/pixelfx, MIT, © 2026 Patch and © 2026 Hugo Duprez;
seat LICENSE and NOTICE verified 2026-12-16 in the linkwalk2 tranche-1
build — see the programme record). The upstream NOTICE credits the act
mechanism's origin to Hollow Crown (MIT, © 2026 rehan-remade) and the
particle-simulation techniques to Sprite Fusion's open-source pixel VFX
(MIT, © 2026 Hugo Duprez); those credits travel with the mechanisms.
**Non-transfers:** the upstream JS library and its effect catalogue are
not copied or depended on — mechanisms are re-expressed here for project
implementation in torogao/lumen; the upstream installer and publishing
CLI/flow are **never** run or adopted (project distribution is its own
route); the gallery font in the upstream repo is **not** under its MIT
licence (per its NOTICE) and is excluded entirely — no font material was
read for, or is carried by, this skill; no specific game's sprites,
characters, or logos are ever recreated.

## 1. The frame: two buffers

Every effect draws into a frame of two same-size buffers:

- **Colour buffer** — the pixels themselves: opaque, dithered-alpha
  (ordered threshold, e.g. a 4×4 Bayer pattern), or truly translucent.
  Colour is built from **hard ramp steps** (a palette ramp, dark → bright);
  softness lives in the light buffer and in translucent volumes, never in
  smooth colour gradients — gradients are what makes pixel work read as
  vector art.
- **Light buffer** — additive glow only: hot cores, pools on the floor,
  light along arcs and beams, the flare at the moment of impact. Hot
  things look hot because of the light buffer, not because their colour
  pixels are bright.

Compositing is `colour over the scene, plus light`. Draw order supports a
back pass (what goes behind a character, or the far half of a floor ring)
and a front pass, so one effect can wrap a body. Several effects may share
one frame. The frame contract is small and inspectable — width, height,
origin/pivot, colour, light — and is the unit that gets exported (§5).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-2d-author-pixelfx/SKILL.md (~3660 est. tokens)

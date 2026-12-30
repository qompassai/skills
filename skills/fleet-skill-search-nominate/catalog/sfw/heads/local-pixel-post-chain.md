---
name: game-2d-specify-pixel-post-chain
description: >-
  Specify a 2D/pixel post-processing chain as event-driven data for the
  project's 2D render surfaces: shockwave ripples with a ripple history
  buffer, lens bends, chromatic aberration with event kicks, bloom from a
  bright pass plus an emissive layer, a light map for pixel art, heat haze,
  wet-floor shimmer, dithered fog and effect alpha, and a closing
  grade/vignette/grain/flash/fade stage — every effect kicked by named
  events and decayed in a fixed-step deterministic loop. Trigger when the
  user asks for post processing on a 2D or pixel-art surface, a ripple or
  distortion on hit or selection, bloom or a light map for pixel art, heat
  haze, wet-floor shimmer, dithered fog, or wants a scene's post effects
  written down as a record instead of tuned live in a renderer.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  content_label: sfw
---


# Pixel Post Chain

## Purpose

A 2D scene can be fully drawn and still read flat: hits land without a
visible aftermath, selections change without the room reacting, fire
does not bend the air above it. This skill specifies the screen-space
pass that supplies that aftermath — not as renderer code, and not as a
bag of shader tricks, but as one **ordered chain record**: data that
names the input layers, the stages in order, the per-area settings, and
the events that disturb the chain, in a form any project 2D render
surface can consume and replay exactly.

Plain-English version: the game decides *what happened*; the chain
record decides *how the picture carries it, and for how long*. An event
injects an impulse into a named stage; a fixed-step loop then decays
every impulse by a stated rule, so overlapping events blend instead of
cancelling or stacking without bound, and the picture at any frame can
be recomputed from the record alone.

Two disciplines run through everything below:

- **Frozen-spec determinism (D-1397).** Chain state at frame N is a
  pure function of (chain record + event list + N). No wall-clock time,
  no unseeded randomness, no per-rendered-frame decay anywhere in the
  chain. Grain, shake offsets, and flicker are derived from the frame
  index and the record's seed, never sampled live.
- **The chain is data, not a drop-in.** A renderer implements the stage
  semantics once; a title, scene, or area contributes only its record.
  Tuning a scene means editing its record, never forking the chain.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-2d-specify-pixel-post-chain/SKILL.md (~6072 est. tokens)
- skill.yaml — 907 bytes

---
name: game-engine-capture-traps
description: >-
  Use when capturing deterministic screenshots or video from a Godot or
  Bevy game, when a Godot scene builds cleanly but nodes, properties, or
  shadows silently go missing, or when preparing small media utilities:
  Godot headless capture, Godot silent failure traps, Bevy capture from
  an offscreen render target, Bevy silent failure traps, grid slice of a
  sprite sheet into cells, finding a loop frame in a frame sequence, and
  cutting a seamless loop audio file. Trigger keywords: Godot headless
  capture, write-movie, silent failure traps, owner chain, SCRIPT ERROR
  gate, Bevy capture, offscreen render target, screenshot binary, grid
  slice, sprite sheet slice, loop frame, find loop point, loop audio,
  seamless loop, crossfade loop.
license: MIT
metadata:
  origin_lane: x-adoptions-bundle-20261213
  content_label: sfw
---


# Engine capture + silent-trap checklists (Godot, Bevy) and loop/slice scripts

## References index

- `references/godot-capture-traps.md` — the full Godot checklist:
  build gate and project shape, code-built scenes, the serialisation
  silent traps (owner chain, pack validation, script-before-properties),
  runtime/rendering silent traps, and the deterministic movie-writer
  capture recipe. Serves Desperado and all project Godot work.
- `references/bevy-capture-traps.md` — the full Bevy checklist: version
  discipline, the feature/winding/visibility silent traps, and the
  dedicated offscreen capture-binary recipe. Serves torogao and all
  project Bevy work.
- `ATTRIBUTION.md` — upstream source, licence text, what was taken, and
  what was deliberately not taken.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-engine-capture-traps/SKILL.md (~1300 est. tokens)

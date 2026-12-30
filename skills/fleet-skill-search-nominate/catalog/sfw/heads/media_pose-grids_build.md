---
name: media-pose-grids-build
description: "Builds a measured-position pose grid from keyframe PNGs: registers keyframes to the first frame by FFT phase correlation on the body, measures each frame's head position by normalised cross-correlation template matching, picks grid columns by measured head position rather than time, blends the selected frames onto one median plate with a feathered mask, and emits a debug contact sheet with a sidecar annotation JSON. Use when building a pose grid, a cursor rig, or a 2D companion rig or portrait rig whose keyframe grid must be spaced by measured head position, or when keyframes for a pose grid need body registration before compositing."
license: MIT
metadata:
  category: animation-motion
  content_label: sfw
---


# Pose Grid Builder

## References index

- `references/cursor-rig-technique.md` — the technique as the project
  spec of record: registration → measured head-position columns →
  feathered-mask blend onto one plate → contact-sheet check, with
  source attribution (Moh4696/open-3d-skills, MIT).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/media-pose-grids-build/SKILL.md (~1122 est. tokens)
- fixtures/make_fixture.py — 2763 bytes
- references/cursor-rig-technique.md — 3531 bytes
- scripts/pose_grid.py — 11838 bytes

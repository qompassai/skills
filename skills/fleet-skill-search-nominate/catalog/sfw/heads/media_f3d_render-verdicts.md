---
name: media-f3d-render-verdicts
description: "Render cheap, deterministic verdict-pack stills of a mesh with F3D (BSD-3-Clause, upstream binary, hash-pinned via the seat flake): named content-free camera presets (front, three-quarter, profiles, back, top), an 8-frame turntable set, and debug views (edges, normals-as-colour, normal glyphs, depth, armature) — headlessly, with every output PNG pixel-verified before it counts, because raw f3d can exit 0 having written nothing. Use when a torogao/lumen/meister mesh or rig needs a look-check, a verdict pack needs stills, or the user wants a fast by-hand viewer for a GLB/glTF/FBX/OBJ/STL/USD asset. This is the cheap first-look rung only: it does NOT replace Blender or the A10.1/A10.2 gates, does no rig/weight/bend analysis, and edits or exports nothing."
metadata:
  content_label: sfw
---


# F3D Verdict Render — cheap deterministic stills for verdict packs

## Purpose

One job: answer "what does this asset look like, rendered, from a set
camera, reproducibly?" — mechanically, in about a second per still,
without opening Blender. F3D (f3d-app/f3d, BSD-3-Clause) is adopted
as-is and wrapped, never forked: this skill is the wrapper, the preset
table, and the verification discipline around it.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/media-f3d-render-verdicts/SKILL.md (~2906 est. tokens)
- references/MODEL-VIEWER-ATTRIBUTION.md — 1030 bytes
- references/MODEL-VIEWER-LICENCE.txt — 11358 bytes
- references/model-viewer.min.js — 935194 bytes
- references/verdict-pack-template.html — 5809 bytes
- scripts/f3d-verdict.sh — 3963 bytes
- scripts/pngcheck.py — 5068 bytes

---
name: media-scene-build-layers
description: >-
  Image-to-scene: build a camera-projected 2.5D scene from one still
  plus REGISTERED passes — decoded depth, normals, object-ID mattes,
  authored roughness — all sharing the reference camera's UV
  rectangle, split into layers wherever depth jumps, inpainted behind
  occluders out to the declared camera move, so the still gains
  occlusion-correct parallax and camera-matched material response.
  Includes the manifest form (layer record with ranges in scene
  units), the registration discipline (decode before resize, nearest
  for categorical IDs, soft coverage kept separate from binary
  labels), and the relight stage (one raking-key event shown in full
  material and in clay from the same camera). Use beside scene-3d/1
  authoring when a composition exists as a picture and needs depth, a
  camera move, or relighting. Trigger keywords: depth-mapped layers,
  image-to-scene, 2.5D projection, registered passes, disocclusion,
  camera projection, relight layers.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  origin_lane: mengto-adapt-cluster-a-20261215
  content_label: sfw
---


# Depth-Mapped Layers — a still, registered, becomes a scene

## Provenance

Adapted clean-room from MengTo's `project-depth-mapped-layers` with
its Blender sibling `relight-layers-in-blender` folded in as the
lighting stage (MengTo/Skills, MIT, © 2026 Meng To; census of record
`~/workspace/mengto-census-lane-20261215/CENSUS.md`, 3d category,
ADAPT-CANDIDATE + STUDY-fold). Project formulation: the source's
hosted image-model pass generation is replaced by the project's own
intake discipline — passes are *intake artefacts with provenance*,
however produced (measured, estimated, or authored), and the route
itself is renderer-neutral data + projection, consumed by
scene-3d/1 authoring or the WebGPU/WebGL surface. Reference pixels
are study/intake material under the project's standing rule: a
shipped scene carries the derived layer data, and any plate that
ships is an project-authored or keeper-gated artefact.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/media-scene-build-layers/SKILL.md (~2067 est. tokens)

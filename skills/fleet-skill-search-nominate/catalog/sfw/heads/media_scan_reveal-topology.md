---
name: media-scan-reveal-topology
description: >-
  Reveal geometry with a scan sampled from the mesh's actual topology: dots and wireframe travel across the surface, driven by one signed distance field, before the solid resolves — for city survey pulses, staged construction reveals and character handoffs. Trigger when a scene, district or character should be disclosed by a scan rather than a fade or a screen-space effect.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  content_label: sfw
---


# Topology Scan Reveal

A scan reads as a measurement of the thing itself because it is
one: the dots and edges come from the mesh's own topology, and a
single signed distance drives every pass, its sign telling each
pass which side has been scanned. Screen-space sweeps are the named
failure — they slide over the silhouette instead of travelling the
surface. Serves 3D scene authoring reveals and emissive-3D scenes
(`game-nsfw-3d-author-scenes`, `game-nsfw-grammar-author-emissive-3d`).

## Choose the scanner's space first

- **World-latched** (district pulse, construction site): the scan
  stays where it was triggered even as the camera moves.
- **Body-attached** (character handoff): the scan stays attached to
  the turning body, drawn with the same skinning/idle deformation as
  the body, so a turning sleeve and its dots agree.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/media-scan-reveal-topology/SKILL.md (~1191 est. tokens)
- skill.yaml — 517 bytes

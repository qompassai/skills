---
name: game-vfx-author-water-crystal
description: >-
  Water and crystal as one visual language for 3D skill effects: a ray-marched water orb that refracts the frame with an inverted horizon, beaded stream ropes, a whipping lash ending in a torn splash crown, crystals traced against their own half-space planes with dispersion and a climbing resonance band, shattering into Voronoi shards that fall and rest on a heightfield, caustics, and moon-glitter on tidal flats. Trigger when authoring water skills, crystal skills, splash/lash effects or shattering crystals for an project title.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  content_label: sfw
---


# VFX — Water & Crystal Language

Water is what it bends and what it mirrors; crystal is light caught
between planes. Sibling languages: `game-vfx-author-lightning` (family
head — shared clock, composite, impact frames), `game-vfx-author-fire`,
`game-vfx-author-ice`.

## The mechanism (project formulation)

- **Clear water has no colour of its own.** Every water surface
  (orb, streams, splash) refracts a copy of the frame drawn behind
  it, reflects the sky and the lights with Fresnel, and is tinted
  only by its path length (Beer–Lambert). Its look comes from silver
  rims, a dark edge on the unlit side, and sharp highlights of small
  bright sources — never scaled down by the nominal ~2% reflectance.
  A tinted-body shortcut is the named "painted glass" failure; keep
  a failure switch for it.
- **Surfaces evolve in place.** The orb is a sphere-traced field:
  free-drop oscillation modes ride on springs, capillary rings run
  over it, and a warp field drifts *through* its noise. Nothing
  turns rigidly and nothing scrolls (the sliding-texture switch
  shows that failure). Streams are beaded ropes whose ripples move
  with the flow; a lash whips and ends in a torn splash crown.
- **Crystals are their own planes.** Each crystal is a convex hull
  clipped from half-spaces. The fragment shader traces the ray
  inside against those same planes in closed form, so back facets,
  total internal reflection, dispersion and edges show inside the
  stone. A resonance band climbs the crystal as it charges.
- **Shatter is Voronoi, rest is on the heightfield.** Crystals
  shatter into Voronoi shards that fall and come to rest on the
  scene heightfield — the same terrain data the renderer draws, so
  shards and drops land on the surface that is drawn, never through
  it.
- **The ground is a place, not a texture.** A heightfield of wet
  rock banks stands out of one flat water plane. Where the rock is
  below the plane it is the pool floor seen through water. A
  half-resolution mirror pass (oblique-clipped reflected camera)
  puts rock, orb, streams, crystals and drops into the pools; the
  light source arrives as a glitter column of micro-facet glints;
  caustics play where water shallows.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-vfx-author-water-crystal/SKILL.md (~1167 est. tokens)
- skill.yaml — 594 bytes

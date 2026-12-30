---
name: game-vfx-author-ice
description: >-
  Ice and frost as one visual language for 3D skill effects: frost grown as a real dendritic tree from a seed and baked into a distance field the shader reveals by arrival time, faceted ice spikes ray-traced against their own half-space planes, shattering into convex pieces that tumble and rest, freezing mist marched in banks, and diamond dust. Trigger when authoring frost novas, ice spikes or walls, glacial eruptions, shattering ice, blizzards or frozen ground for an project title.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  content_label: sfw
---


# VFX — Ice Language

Frost is grown once and drawn by its arrival time; ice is traced
against its own planes; the air is marched where the cold pools.
Sibling languages: `game-vfx-author-lightning` (family head — shared
clock, composite, impact frames), `game-vfx-author-fire`,
`game-vfx-author-water-crystal`.

## The mechanism (project formulation)

- **Grow the frost, then let the shader reveal it.** A small
  diffusion-limited growth runs once on the CPU from a seed point:
  stems, barbs and sub-barbs advance as events in one time-ordered
  queue, so whichever tip reaches a patch first claims it and later
  tips stop against it — competition is what makes it read as frost
  rather than a painted fern. Every segment carries the time the
  front reached it. The tree is baked once into a distance field;
  the ground shader draws hairline feathers by comparing that
  arrival time with the frost clock, with a bright tip, rime,
  crystal glints and a contact shadow. Nothing is re-rolled or
  scrolled: the pattern *grows*. This growth-to-distance-field step
  is the most algorithmically distinctive mechanism in the family —
  keep it a named, separately testable stage.
- **Ice is a convex hull you can trace exactly.** Each spike is a
  set of half-space planes (sides, tip facets, chips, base) clipped
  from a cube. The fragment shader refracts into the hull, finds the
  exit plane in closed form (Snell), reflects internally while total
  internal reflection holds, absorbs by path length (Beer–Lambert
  blue), and samples a mip-mapped copy of the world pass for what is
  seen through it. Trapped bubbles and a fracture network live
  inside the same plane set.
- **Cracks and shatter use the same planes.** A spike cracks along
  visible planes and shatters along exactly the planes the viewer
  watched crack. Pieces are rigid bodies that keep their hull
  vertices, so the lowest corner is known each substep; an impulse
  with friction lands each piece, and when it slows it tips onto the
  face nearest the ground — nothing ends balanced on a point,
  floating, or sunk.
- **Mist is a ray march in banks, not cards.** Each bank is a
  wind-stretched ellipsoid marched over its own span at reduced
  resolution, with domain-warped fibres advected in two crossfaded
  phases so it churns in place and parts around the ice. Keep a
  mist-only debug view; it is how the banks get calibrated.
- **One wind field moves everything.** A column vortex (foot
  inflow, core lift, top outflow, S-shaped axis) drives the blizzard
  powder on helical strands, the flakes, the streamers and the
  mist's rotation.
- **Spikes erupt along the frost line.** Spike placement reads the
  grown tree's spine (position, arrival time, direction), so the
  eruption front and the frost front agree; each spike rises when
  the eruption clock passes its scheduled time.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-vfx-author-ice/SKILL.md (~1363 est. tokens)
- skill.yaml — 529 bytes

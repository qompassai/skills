---
name: game-vfx-author-fire
description: >-
  Fire and smoke as one visual language for 3D skill effects: ray-marched flame volumes whose turbulence rises with buoyancy instead of scrolling, a temperature field that drives colour, occlusion and soot, smoke lit only by the fire that made it, embers cooling on a curl field, and a world-space heat map the ground remembers. Trigger when authoring fireballs, flame walls, fire whirls, burning ground, wildfire fronts, smoke columns or smouldering aftermath for an project title.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  content_label: sfw
---


# VFX — Fire Language

Fire is a field that rises, cools and lights the world; smoke is what
the fire lights. Every fire effect in an project title is built from
this one language, never as a one-off shader. Sibling languages:
`game-vfx-author-lightning` (the family head — it owns the shared clock,
composite and impact-frame discipline), `game-vfx-author-ice`,
`game-vfx-author-water-crystal`. Readability/telegraph rules still come
from `game-motion-add-game-feel-juice` and the title's VFX budget.

## The mechanism (project formulation)

- **One flame field, three shapes.** Every flame is a ray march
  through a signed field: a profile (plume from a source disc, wall
  along an arc, teardrop ball) minus distance from its axis, displaced
  by noise. Density is a narrow band of the field, so tongues get
  crisp edges and islands above the tips read as detached licks that
  go out.
- **Buoyancy, not scrolling.** The noise height coordinate is
  `y0·ln(1 + h/y0)` minus time: features leave the root slowly and
  accelerate and stretch as they climb. A scrolled texture sliding
  over a flame is the named failure mode — keep a failure switch for
  it in every test scene.
- **Temperature drives everything.** One temperature per sample picks
  the colour from the ramp, decides what hides the background (only
  hot gas does) and where soot absorbs (only a burst's cooling gas).
  The hottest gas along a ray shows through the cooler skin. Blue
  stays well under red in the ramp so highlights roll to warm
  yellow-white, never cream. A blue root band, when wanted, is
  *replaced* at the skin, never added (added blue + orange reads
  pink).
- **Detail is band-limited to the buffer.** Flames march into their
  own reduced-resolution target; every noise octave fades out before
  it gets finer than a few pixels of that target at the sample's
  distance. Detail the buffer cannot hold aliases into a mosaic.
- **One light set for everything.** A small fixed pool of firelights
  (flashes take slot 0; flames and stage lights claim the rest)
  lights ground, smoke and haze. Energy swells fast (τ ≈ 0.09 s) and
  settles slowly (τ ≈ 0.38 s), so firelight breathes and never
  strobes.
- **Smoke is premultiplied "over", lit only by the fire.** Instanced
  camera-facing sprites, sorted far to near, lit per corner by the
  firelight pool. Three kinds: billow (cauliflower lobes for bursts),
  curtain (thin streaked sheet off a fire front), wisp (fibrous
  strands off small fires). A burst's cooling smoke carries ragged
  hot cracks that fade over its life. The additive-smoke look is the
  named grey-haze failure.
- **The ground remembers.** A world-space heat map accumulates
  lasting patches that cool as e^(−t/τ) and leave a burn mark;
  burning fronts re-assert their band each frame, ragged and
  interrupted — never a clean fuse line. Ground detail (needles,
  cracks, pockets) smoulders and breathes where heat passes.
- **Embers cool on a curl field.** Sparks drift on an analytic curl
  field, cool white → orange → red along a fixed ramp, and a cooled
  spark may fall as an ash flake. Pools are fixed-size and
  pre-allocated (sparks, smoke sprites, flames, glints).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-vfx-author-fire/SKILL.md (~1761 est. tokens)
- skill.yaml — 527 bytes

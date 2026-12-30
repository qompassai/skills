# Method — layout, solids, tone, audit, print

Distilled from the upstream skill's craft references during the
2026-12-21 grill intake (see provenance-and-divergences.md). Written
fresh for the project; the geometry rules are the upstream method's,
rprojectd.

## Layout

- Work in world units on a floor plan (x, y on the floor, z up) and
  project once, through one camera: azimuth 45°, elevation 30° is the
  house view. Fit the camera to the extreme points of the whole
  object, including the tallest tip and anything that swings out.
- Lay parts out as a builder would: a base or stand, the body on it,
  fittings on the body. If you cannot say what a part stands on, the
  layout is not finished.

## Solids and tone

- Solids are prisms (a floor outline extruded up) and turned parts
  (a profile revolved around an axis — any axis, not just vertical).
  Four tones bucket every face by how it faces the one light: top
  lightest, then the two sides, then the shade. Curved profiles are
  shaded from interpolated normals so tone boundaries run as true
  curves; flat facets on a curve read as a staircase at zoom.
- A seam, band or weld line on a curved side follows the surface's
  own visible arc and is drawn under the silhouette stroke. A seam
  drawn as a straight chord inset from the corners is the classic
  tell of a fake.
- Texture (knurls, ribs, fins, perforations) fades toward the limb
  of a curved surface instead of stopping on a hard line: each
  member's opacity is a smoothstep of how much it faces the viewer.
- Text sits on faces with the face's own transform — flat on a top
  face, sheared on a side face — never as screen-aligned labels
  pasted over the drawing. The (u, v) pair that lays text on a face
  must be right-handed for that face's orientation as seen from this
  camera; a left-handed pair renders the text mirrored. State the
  pair per face orientation — a title correct on one face is
  backwards on another until its pair is checked. (Correction of
  record, 2026-12-22: SK-0693 P-Stack bundle finding 3 — the plinth
  title rendered mirrored until its v direction was flipped;
  evidence in the bundle's decisions.tsv R10, path in SKILL.md
  step 3's correction note.)

## The geometric audit

Record a shape for everything drawn, in world units, as you build.
Then measure, don't eyeball:

- **Clearance**: no route (pipe, cable) comes closer than half its
  radius to a solid it doesn't mount on; penetrations fail outright.
- **Mounts**: every tube or line end's rim sits within tolerance of
  the shape it mounts on. A flange standing off its port, or a flat
  flange on a curved body (the rim gap), fails.
- **Support**: every solid connects, through contacts, to the
  ground. What hangs in the air fails. A recorded mount is
  *verified*, never trusted: surface samples within contact distance
  (1.0) of the partner, or containment inside the partner's recorded
  shape. An unverified mount does not link the support graph and is
  itself a finding — mounts linked unconditionally make the support
  check unable to ever catch a floated part.
- **Depth order**: for every pair of items whose screen footprints
  overlap, the drawn order must match the geometric order — in the
  rest pose and in every pose the figure can reach. The audit judges
  this per pixel: the face drawn last at a shared pixel must be the
  geometrically nearer surface there, judged only where one of the
  pair is the visible item at that pixel (a per-face painter sort
  legitimately interleaves two items, and a third item covering both
  makes the pair moot there). The painter sort itself is sound only
  with bounded face extent — see the subdivision bounds in SKILL.md
  step 3.
- **Coverage**: the recorded shapes must cover what the item
  actually draws. A sliver recorded for a long part makes every
  other check blind to the rest of it.
- **Sampler discipline**: audit samples are surface points only —
  cylinder axis endpoints, sphere centres and tube centrelines are
  not surface points and produce phantom penetration and clearance
  findings where other parts legitimately pass (centrelines are
  still extracted separately for the clearance rule). A hollow
  shell's caps are sampled on the annulus band only, never as a
  disc-wide grid over the open mouth. (Correction of record,
  2026-12-22: SK-0693 P-Stack bundle finding 2, with the
  mount-verification rule above; evidence in the bundle's
  decisions.tsv R1/R4/R8, path in SKILL.md step 3's correction
  note.)
- **Stand-ins are named**: a shape recorded as a deliberate stand-in
  for a drawn part is listed and excused by name, never silently.

Exploded or multi-pose figures are audited in every reachable pose,
including the frames between poses (springs overshoot and reverse;
the bad windows are at the boundaries).

## Print

- The printed page is the light drawing on white, at a size a reader
  can hold: one figure per page, its caption and key with it.
- Anything that only exists as an effect (a glow, a shimmer) gets a
  printed stand-in drawn in ink, or the print route drops it by
  design and the caption says what the screen version shows.
- Check the print rendering itself, not the screen page: line
  weights, contrast and the key must survive paper.

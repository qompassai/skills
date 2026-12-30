# Motion and turning parts

Distilled from the upstream skill's motion and 3D references during
the 2026-12-21 grill intake. Rprojectd fresh for the project.

## Interaction

- Every control does one thing to the model, and the readout reports
  the model's resulting state. A control that plays an animation
  without changing state is theatre; the grill treats it as a
  defect.
- Hover and idle behaviour never fight the reader: an idle tour or
  hint yields the moment the reader touches anything, and stays
  yielded.
- Dragging maps pointer movement through the camera (screen vector
  per world unit along the dragged axis), so a part moves at the
  speed the hand moves, in the direction the geometry says.

## Motion quality

- Motion is the physical thing's motion: a needle with inertia, a
  carriage with weight, a spring that settles. Springs are
  sub-stepped and critically damped unless the real part overshoots.
- Frame discipline: the loop runs only while something is moving.
  At rest the page draws nothing per frame. A figure that holds
  60 fps idle is a bug.
- Reduced motion: one still, representative frame; state changes
  apply instantly.

## Turning groups (3D mode)

Parts move as rigid groups — turn (about a vertical pivot), slide,
hinge, or free pose — under a fixed camera, re-emitted each frame
from the same recorded geometry the audit uses.

- **The bend rule.** A tube of radius r carried around a bend of
  radius R on a group that turns to θmax, seen from elevation e,
  folds on screen when the projected radius drops under the tube's
  own radius. The safe bound is R ≥ 2r/sin²(e − θmax). At e = 30°:
  θmax 0° → R ≥ 8r; 5° → 11r; 10° → 17r; 15° → 30r; 20° → 66r.
  (Arithmetic verified during the grill.) Past the bound, split the
  route, re-route it, or cap the turn — never ship a fold.
- **Depth order is re-derived per angle**, from geometry: parts are
  emitted back-to-front for the current pose, and the order is
  checked across the whole sweep (fine steps across a fold-prone
  bend, coarse steps elsewhere).
- **Collision honesty**: parts that would pass through each other at
  some angle are found by the audit across the sweep, not by the
  reader. Keep parts disjoint by construction where you can; where
  the real object genuinely interleaves, say so in the build notes.
- **Effects on moving parts** anchor to the part (position and
  direction every frame) or to its surface (the shader receives the
  group's pose). Smoke, sparks in flight and anything that has left
  the part integrate in world space, never in group space. A front
  effect layer is masked by the silhouettes of parts painted after
  the effect's own part, so ink stops at the occluder's stroke.
- **Fallbacks on moving parts** are drawn in viewBox units centred
  on the projected anchor, scaled by the projection's scale at that
  point — a glow sized in world units and written raw draws as a
  pin-dot. Check with effects off, at 4× zoom.

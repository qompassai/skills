---
name: dev-isometric-figure-build-figures
description: >-
  Build interactive isometric SVG technical illustrations — explain a
  technical idea by constructing it as a real physical object (a test rig, a
  dial gauge, a pump, an engine cutaway), with working controls, honest
  readouts, light and dark themes from one drawing, an optional WebGL effect
  layer with full SVG fallback, a turning-parts 3D mode, and a print route.
  The discipline: read the real thing first and work from its dimensions and
  figures; lay the object out as joined geometry (parts meet, mount and are
  supported — nothing floats, nothing clips); depth order derived from the
  geometry, not tuned by eye; every line end landing on a stroke, a dot or an
  outline; a geometric audit and visual verification with a planted control
  before any figure is called done. Use when asked for a technical
  illustration, explainer figure, interactive diagram, cutaway, or a "show me
  how it works" visual. Trigger keywords: isometric figure, technical
  illustration, cutaway, interactive diagram, anatomy of a machine.
compatibility: >
  Requires a browser to open and run the standalone HTML/SVG figure (no server, no build step, no network), and — for the verification pass — the estate driven-browser route over CDP on 127.0.0.1 only (SK-0692 verify-session-evidence) for screenshots, contact sheets, zooms and console capture. WebGL is optional: with it unavailable the SVG alone must still read completely.
metadata:
  origin_lane: qompassai
  content_label: sfw
---

# Isometric figures — build the thing, then draw it

One job: explain a technical idea by **building it as a real object**
and drawing that object in isometric SVG. The figure is not a picture
of the idea; it is a small working model of it — a rig you could
almost touch, with controls that move real parts and readouts that
report the model's actual state.

This skill is the estate adaptation of Ryan's `anatomy` skill
(github.com/wheresryan22/anatomy @ 1482e846, MIT). Provenance, the
grill record and every deliberate divergence are in
`references/provenance-and-divergences.md`. The upstream kit code is
**not** vendored into the estate: figures here are authored as
standalone HTML/SVG, by hand or with helpers written for the figure
at hand. What this skill carries over is the method, which the grill
found sound.

## The working loop

1. **Read the thing first.** Before drawing anything, learn how the
   real object works: its dimensions, its figures, what moves, what
   it connects to. Work from primary material (the maker's docs, the
   standard, the artefact itself), never from a plausible guess. If a
   number appears in the figure, it is a number you can cite.
2. **Plan the object.** Decide the parts, how each part mounts on the
   next, and what the reader does with it (turn it, run it, take it
   apart). Sketch the layout on the floor plan before any detail.
3. **Build in layers, back to front.** Stand and ground first, then
   the body, then what mounts on it, then lines, labels and texture.
   Depth order comes from the geometry (project each part's position,
   sort by depth); never tune draw order by eye against a screenshot.
   The one global far-to-near sort is sound only when every face fed
   to it has bounded depth extent — a tall face keyed by its centroid
   paints over nearer parts at its base. Subdivide before sorting:
   cylinder sides banded at ≤5 units of z, prism faces into ≤6-unit
   cells, tube centrelines densified to ≤6-unit segments, cylinder
   end caps fanned into per-segment wedges. (Correction of record,
   2026-12-22: SK-0693 P-Stack bundle finding 1 — the riser's
   65-unit wall face, centroid-keyed, painted over nearer bolt caps;
   evidence hatch
   `~/workspace/pstack-verification-20261221/rollout/sk0693-bundle/01-filling-arm/`,
   decisions.tsv R6.)
4. **Make it move honestly.** Controls change the model's state;
   readouts report that state. Animation is the model's own motion —
   springs, easing and timing that match the physical thing — never
   decoration pasted on top.
5. **Audit the geometry.** Run a geometric pass over what you built:
   every part supported or mounted, no part sunk into a neighbour,
   no route (pipe, cable, line) passing through a solid, every line
   end landing on something. The audit is a program over recorded
   shapes, not an eyeball pass — see `references/method.md`.
6. **Verify visually, with a planted control.** Capture the figure
   through its whole range of states (a contact sheet: rest, each
   phase change, extremes, stop), at 2×–4× zoom where effects meet
   outlines, in both themes, with effects disabled, and with reduced
   motion. Any automated check runs its planted control first — a
   check that has never been seen to fail is not evidence. This step
   follows the estate verification standard (SK-0692,
   verify-session-evidence).
7. **Ship one standalone file.** The deliverable is a single HTML
   page that works opened from disk: no build step, no external
   requests, no environment reads. Print is a route of the same
   drawing, not a second drawing.

## Rules that do not bend

- **Geometry is real.** Parts join, sit in seats, hang on mounts.
  A part that floats, clips through a neighbour, or ends in mid-air
  is a defect even if the screenshot looks fine at 1×.
- **Nothing is drawn that the model doesn't know.** Every shape you
  draw is recorded as geometry the audit can measure. A stand-in
  sliver recorded for a long part blinds every check downstream.
- **Line ends land.** Every texture line, rule and seam ends on a
  stroke, a dot, an outline, or under a later fill — or is marked as
  deliberately free (a needle's tip, printed-text rules). A line that
  stops on a bare face reads as a mistake at zoom.
- **Two themes, one drawing.** Light and dark are the same geometry
  with different ink. In the light theme, judge effects by the ink
  they lay on white, not by brightness; an effect that only reads on
  a dark ground is unfinished.
- **Effects are a layer, never the figure.** A WebGL layer may add
  glow, heat, flow and atmosphere. With WebGL unavailable the SVG
  alone must still read completely, in both themes, showing the same
  bodies and the same inks.
- **Rest is rest.** When nothing is happening, the page is still:
  no idle loop burning frames, no timer that wakes the figure up
  uninvited. Reduced motion gets one representative still frame.
- **Numbers are the model's.** Readouts show computed state (the
  pressure the model actually reached, the angle the part actually
  turned), rounded for display — never a scripted sequence of
  plausible values.

## Choosing the mode

- **Flat isometric** (the default): prisms and turned parts under one
  fixed camera. Most explainers live here.
- **Turning parts**: rigid groups that rotate, slide or hinge in 3D
  while the camera stays fixed — a dial you can spin, a lid on its
  hinge. Bend geometry has a hard rule: a tube of radius r turning
  through an arc needs bend radius R ≥ 2r/sin²(e − θmax), where e is
  the camera elevation and θmax the group's largest turn; at the
  standard 30° elevation and no turn that is R ≥ 8r. See
  `references/motion-and-3d.md`.
- **WebGL effects**: heat, glow, flow, particles over the SVG. Read
  `references/webgl-effects.md` before adding one; the fallback
  discipline there is the bulk of the work.

## References

- `references/method.md` — the craft method: layout, solids, tones,
  seams and texture, text on faces, the geometric audit, print.
- `references/motion-and-3d.md` — interaction, motion quality,
  turning groups, the bend rule, live-part effects.
- `references/webgl-effects.md` — the shader layer: physical colour,
  theme discipline, fallback parity, verification of effects.
- `references/verification.md` — how a figure is verified in this
  estate: captures, contact sheets, zooms, planted controls.
- `references/provenance-and-divergences.md` — where this came from,
  what the grill found, what was cut and why.
- `references/touch-map.md` — tools, MCPs and paths this skill
  touches.

## Estate boundaries

- **No publish route.** The upstream skill ships a route for
  submitting figures to a public gallery repo with the user's own
  GitHub credentials. That route is cut, entirely: estate figures are
  delivered through estate channels under the estate's own rules.
- **No vendored kit.** The upstream JavaScript kit is not copied into
  this bundle or anywhere else in the estate. If a figure needs a
  helper, write it for that figure, in the open, as estate code.
- **No sandbox-lifting advice.** Nothing in this skill asks for, or
  blesses, running an agent with its sandbox disabled.

## Guardrails

- Preconditions: the real thing has been read first — its dimensions, figures and moving parts learned from primary material — and the object is planned (parts, mounts, reader actions) before any detail is drawn; every number in the figure is a number that can be cited.
- Forbidden: submitting a figure to a third-party gallery or any external publish route; vendoring the upstream kit code into the estate; running any tool with its sandbox disabled on this skill's advice; drawing a part the model does not record as geometry; scripted plausible readouts in place of the model's computed state.
- Stop conditions: the planted control is not caught by the capture/check tooling — verification stops there, the tooling is fixed, and only then is the real figure run; the geometric audit fails (a floating or clipping part, a line end landing on a bare face) — the figure is not called done at any zoom.
- Owner-escalation acts: adopting upstream kit code into the estate, delivering a figure through any non-estate channel, and accepting a figure whose audit or verification leg could not run are the Owner's acts; this skill builds and verifies inside the gates and names failures.

## Outputs

- Artefacts: the figure — one standalone HTML file (SVG, optional WebGL effect layer with full SVG fallback, light and dark themes from one drawing, print route) — plus the verification evidence: the planted-control result, the contact sheet across every transition in both themes, numbers read back from the model's own state, and zooms where ink meets stroke.
- Homes: the figure file in the home the calling brief names; verification evidence in the calling lane's record.
- Formats: the geometric audit (parts joined and mounted, depth order from geometry, line ends landed), the driven-browser capture pass per references/verification.md with its planted control caught first, and readouts checked against the model's computed state — never a re-implementation beside the page.
- Verification: the verification pass of record: planted control caught, contact sheet complete across transitions in both themes (plus the nested dark-in-light case), numbers monotone where the physics is monotone and landing where the citation says, and the SVG reading completely with WebGL unavailable.
- Failure output: the failing check named with its evidence — an uncaught planted control, a floating part, a seam at zoom — never a figure described as verified on a screenshot that merely looks fine at 1x.

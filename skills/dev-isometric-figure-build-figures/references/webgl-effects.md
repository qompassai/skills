# The WebGL effect layer

Distilled from the upstream skill's WebGL reference during the
2026-12-21 grill intake. Rprojectd fresh for the project.

## The contract

- The SVG is the figure. The shader layer adds what SVG cannot:
  volumetric glow, heat shimmer, flowing media, particles, light
  that pools and spills. Everything structural — bodies, outlines,
  labels — stays in SVG.
- One camera, shared exactly: the shader projects with the same
  origin, scale and angles as the SVG, from the same numbers, passed
  in once. Two cameras that almost agree produce seams at every rim.
- With WebGL missing, blocked or failed, the page must not throw,
  must not blank, and must present the complete SVG figure. Detect
  the failure and degrade; never let a shader compile error reach
  the reader as a broken page.

## Physical colour

- Heat reads as a blackbody ramp, in order: dull red, orange,
  yellow, near-white — the rim cooler than the centre, no salmon or
  grey stage. A glow's hue comes from the physical quantity
  (temperature, energy), its alpha from the same quantity, and the
  two never drift apart.
- Sparks and embers over a hotter body are darker than what they
  cross, with a saturated head and a darker tail; a spark thinner
  than about a pixel and a quarter at display size reads as dirt.
- Light that falls on a surface is computed against the same
  geometry the SVG draws, occluders included — light on a face the
  source cannot see is a defect.

## Theme discipline

- In the light theme there is no bloom in empty air and no halo
  staining the paper: glow is ink laid on the page, judged by the
  ink it deposits on white (1 − luminance of the composited pixel),
  which must rise and fall with the physical quantity, monotonically,
  with no hump and no dip at hand-over between fallback and shader.
- The dark theme's build must be pixel-stable when only the light
  level changes: every light-dependent term sits behind the one
  light uniform, so the dark frames match their baseline.
- Theme rules are keyed so a dark plate nested in a light page (and
  vice versa) renders in its own theme: order theme rules so the
  nearer scope wins, and test the nested case explicitly.
- Fallback inks match shader inks: the same bodies, the same tones,
  saturated tokens rather than pale ones at low opacity, tints
  multiplied and cores normal-blended, so the no-WebGL page is the
  same figure, not a washed-out cousin.

## Cost

- Cost is pixels × samples. Bound every march (a cylinder or box),
  start it at the surface it lights, and gate whole terms on
  uniforms so an idle effect costs nothing. Two canvases cost two
  full-screen passes; clear the one with nothing to show.
- Know which GPU a frame time was measured on — a headless software
  rasteriser's number is not a laptop GPU's number, and neither is
  a phone's. Measure in a real browser before shipping heavier.

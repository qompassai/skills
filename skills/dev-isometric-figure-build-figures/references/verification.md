# Verifying a figure

A figure is verified the project way (SK-0692,
verify-session-evidence): run the real thing on the surface where
the outcome shows up, and bring back evidence. For a figure the
surface is a browser, and the evidence is captures.

## The pass

1. **Planted control first.** Whatever capture or check tooling the
   run uses is first pointed at a figure state known to be wrong (a
   deliberately floated part, a cut line end). If the tooling does
   not catch the planted defect, its clean result on the real figure
   is worth nothing — fix the tooling, then run.
2. **Contact sheet across every transition**: rest, each phase
   change, steady state, stop — and for turning figures, across the
   angle sweep. On a heavy page, slow the page's own clock rather
   than accepting sparse real-time frames; hold idle behaviour off
   for the duration of the sheet.
3. **Numbers, not just pictures**, wherever the figure computes:
   read the model's state back at each phase (readouts, angles,
   levels) and check the sequence is monotone where the physics is
   monotone, and lands where the citation says it should.
4. **Zooms where things meet**: 2×–4× crops at every place an
   effect meets the SVG (rims, lips, edges, openings), and 8×+
   where ink meets a stroke in the light theme. Look for seams,
   banding, a pale gap between ink and line, ink painted over a
   line, a double line.
5. **Both themes, and the nested case**: the full sheet in dark and
   in light, plus a dark plate inside a light page.
6. **Fallback**: WebGL disabled — the SVG alone, both themes, first
   frame through steady state; the hand-over from fallback to
   shader must not dip.
7. **Reduced motion**: one still, representative frame.
8. **Console clean.** Any console error during the run fails the
   pass until explained.

## What "done" means

The figure is done when the geometric audit passes, the visual pass
above is clean, and the evidence (contact sheets, crops, readback
numbers) is filed with the figure's build record — not when the
build exits zero. The user's eye is the final verdict on any
figure headed for presentation; mechanical passes never carry that
verdict alone.

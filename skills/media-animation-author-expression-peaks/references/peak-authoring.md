# Peak authoring — the D-1397 pipeline

The adopted route for expression peaks. Script of record:
`scripts/build_peak_code.py` in this bundle (verbatim copy of
the proof piece's builder; sha256 in `touch-map.md`). The
script's keyframe chain, grid and beat counts are the worked
example — re-derive them per piece; the construction is the
method.

## Construction

**Keyframes at the expression beats.** The proof piece's peak
arc, five keyframes on a 128×192 grid under one shared
56-colour palette:

```
kf2 (building) → kf2b (mid-build) → kf3 (peak)
               → kf3b (softening) → kf4 (deep trance / release)
```

kf2b and kf3b were authored as intermediate stills between the
existing beats and pixelized through the same pipeline as the
original keyframes (centre-crop → hard grid → shared-palette
quantize, no dither). A peak with fewer beats needs fewer
keyframes; what is not optional is a keyframe at every point
where the expression *changes kind* (roll begins, tongue
emerges, slackening begins), because dissolves interpolate
pixels, not expressions.

**Bayer ordered-dissolve morphs.** Each transition runs 8
frames: per pixel, an 8×8 Bayer threshold field decides when
the pixel flips from the outgoing to the incoming keyframe,
under a smoothstep-eased progress. The result reads as a
progressive morph at grid scale while remaining strictly
on-palette — every output pixel is one of the two keyframes'
pixels. No blended colours are ever invented.

**Trembling holds.** The peak hold (16 frames in the proof
piece) is the peak keyframe itself under authored integer
grid jitter: sinusoidal dx/dy tremble, a breath-sink offset
window, and two placed shudder jolts (single-frame dx/dy
spikes). Jitter is applied by padded crop, so the frame stays
on-grid. The hold *trembles*; the face does not move — and
does not need to: the expression arrived by dissolve.

**Frame budget of the worked example** (48 frames @24 fps):
8 dissolve in (kf2→kf2b, jitter ramping) + 8 dissolve
(kf2b→kf3) + 16 trembling hold (kf3) + 8 dissolve (kf3→kf3b,
jitter decaying) + 8 dissolve (kf3b→kf4, settles; the final
frame is exactly kf4).

## Join and finish

- The authored peak replaces the I2V peak segment in the
  join. Because it starts exactly on its entry keyframe and
  ends exactly on its exit keyframe, the joins at the peak
  are cleaner than generated-segment joins (the proof piece's
  0.4 s xfades ghost briefly at generated joins; the peak
  joins are near-exact).
- Probe frames outside the peak must be bit-identical to the
  previous version's join when only the peak changed (the v4
  rebuild verified this: joined frames 10 and 140, PSNR inf).
  A peak-only change that moves non-peak frames is a defect.
- Finish is the piece's standard grid + palette finish
  (`scripts/finish_gif.sh`, the proof piece's, verbatim):
  fps reduction → box/NN downscale to the grid → one global
  palette (`palettegen`, `paletteuse dither=none`) → GIF and
  MP4 from the same grid frames. One global palette for the
  whole piece — per-frame palettes flicker.

## Why this out-moves the model

Face-MAD on the proof piece: authored peak **14.95 / 10.95**
vs accepted LTX segments ≈10.4 / 9.1 and the best conditioned
LTX peak 1.32 / 2.27. Generated motion moves the *frame*
(sway, breathing) while protecting the expression; authored
dissolves move the *expression* (eyes roll progressively,
tongue emerges, the face slackens) because each beat is a
real keyframe of that expression. The trade, stated plainly:
no hair physics or secondary learned motion — hair moves
only via whole-frame jitter. For a peak beat, expression
motion is the motion that matters.

## Invariants

- On-grid, on-palette at every step; a blended or off-palette
  pixel is a construction defect.
- The final frame of the peak is exactly the exit keyframe.
- Deterministic: same keyframes + same script = same segment,
  byte for byte. Re-running the script of record must
  reproduce the shipped keyframes/segment hashes before any
  parameter change is trusted (the v4 sweep harness was
  validated exactly this way against v3).

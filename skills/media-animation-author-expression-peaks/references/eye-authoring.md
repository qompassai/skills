# Grid eye authoring — the rolled-up cross-eyed read

Evidence of record: hatch
`~/workspace/solenne-maji-hypno-gif-20261222/RECORD-UPDATE-2.md`
(the cure) and `RECORD-UPDATE-3.md` (the strength sweep).
Scripts of record: `scripts/cure_eyes.py` (shipped cure) and
`scripts/cure_eyes_variants.py` (sweep harness), verbatim
copies in this bundle.

## The defect this cures

The generator still for the proof piece's peak painted the
ahegao eyes with the only iris pixels (2 px per eye) sitting
on the **bottom row** of a white-dominated opening — iris
centroid y=59.0 in a y55–59 opening. That is a *downcast*
pupil under a white field: a different expression from the
one the beat needs. The user's eye caught it on the shipped
GIF ("eyes rolling up and cross eyed not the pupils down",
2026-12-22 18:50 PT). Confirm the defect at grid scale
(ASCII maps / enlarged eye crops) **before** touching
anything — and check the neighbouring keyframes too: the
proof piece's mid-build keyframe already had its irises
above their white rows (beginning-to-roll, as intended) and
was left byte-identical.

## The geometry of the read

Rolled-up + cross-eyed, at pixel-grid scale, is three facts
painted into the eye opening:

1. **Iris mass on top.** The iris band is anchored to the
   top of the opening — the visible top slice of an iris
   that has rolled up under the lid. Band depth per column
   follows a Gaussian profile over the column's interior
   height: `base + peak · exp(−((x − pc) / width)²)`.
2. **Pupil core at the top-inner.** The profile centre `pc`
   is displaced **toward the nose** from the eye's centre,
   and the darkest palette colour is painted as a compact
   core at the top-inner columns around `pc`. Convergence
   is carried by this displacement — both cores sit closer
   to the nose bridge than their eye centres are.
3. **Sclera white below and outer.** Every interior pixel
   under the band is sclera white (the column's bottom pixel
   shaded where depth allows). Lower whites showing is what
   makes the roll read; outer white opening up is what makes
   the cross read harder as strength rises.

Repaint is column-wise over the existing eye-interior mask
(white/iris pixels plus small bracketed gap fills), so the
eye outline and lash lines are untouched.

## Palette discipline

Only colours already in the keyframe's shared palette may
be used — the cure script asserts `after ⊆ before` on the
colour set and fails otherwise. The worked example's palette
entries (from the proof piece's 56-colour palette): sclera
white (251,251,252), lower-lid shade (223,223,227), pupil
(62,58,93), iris body (116,74,161), iris lower edge
(134,87,166). These values are the example's, not constants
of the method — take them from the target keyframe's own
palette.

## Strength is a parameter — sweep it

The v3 cure (profile centres 59/82, base 0.30, peak 0.45,
width 4.5, core |x−pc| ≤ 1 × top 2 rows) read correctly but
subtly. The user ruled "run the cross stronger" and the v4
sweep is the method:

- Render a small variant set from the **pre-cure** keyframes
  (never re-cure a cured keyframe — apply clean, once) and
  judge eye crops + full frames at presentation scale.
- Validate the harness first: its reproduction of the
  currently shipped parameters must come out **byte-identical**
  to the shipped keyframe, or the sweep is not known-faithful.
- v4 shipped set (variant s4): centres 61/80 (cores 19 px
  apart, was 23), base 0.12, peak 0.75, width 3.2, core
  |x−pc| ≤ 2 × top 3 rows with full band depth at |x−pc| ≤ 1
  (~2.5× the dark area). Sclera-white pixels inside the
  openings *grew* (kf3 left 21→30, right 16→27) — the wedge
  at the inner-top plus the opening white is the stronger
  read.
- One step further (s5: centres 62/79, base 0.05, peak 0.85,
  width 2.8) was rejected: marginally whiter, but the outer
  band thins past presence — the eye loses its top line.
  The shipped set is near the legibility ceiling of a
  128×192 grid; that ceiling is a finding, not a failure.

## Verification

- **Iris-centroid measurement** per eye, before and after
  (the metric of `game-face-measure-face-state`): the proof
  piece moved kf3 left 59.0 → 56.3 and right 66.5 → 64.8
  (openings' midlines y57 / y67) — from the bottom row to
  above the midline. A cure whose centroid does not cross
  the midline has not cured the read.
- **Pupil-core map check**: cores verified by pixel map at
  the top-inner of each eye.
- **Shipped-artefact sheets**: frames extracted from the
  final GIF (the proof piece used frames 38/44, the frames
  the melt record sampled) sheeted against the previous
  version's same frames. Keyframe-level correctness does
  not substitute.
- Known residual of the finish: the global-palette
  quantization adds light speckle inside the iris band in
  the GIF; the grid keyframes themselves are clean. Same
  finish discipline across versions — not introduced by the
  cure, and not a reason to change the finish mid-piece.

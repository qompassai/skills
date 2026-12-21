---
name: game-2d-time-terminal-loops
description: >-
  Set and verify animation loop timing as it is actually seen at
  terminal scale: loop period from frame count and held ticks,
  closure measured between the last and first frames, per-frame
  motion magnitude tabled so a bob-only loop cannot pass as
  acting, and pacing chosen for the terminal render arms (ghostty
  kitty protocol, foot sixel, ANSI cell fallback) that the
  project's terminal sprite skill drives. Use when a sprite loop
  stutters, rocks in place, or has never had its timing checked
  at delivery size, or when a new loop's fps is being picked by
  habit. Trigger keywords: loop timing, terminal playback,
  stutter-step, loop closure, held frames, fps at terminal scale,
  frame pacing, bob-only loop.
---

# Time terminal loops — the loop as seen, not as specified

The project's standing animation failure is a loop that is correct
in its files and wrong on the screen: the sprite stutter-steps —
frames unevenly held, a closure jump at the wrap, motion that is
only a 1-px bob — while every file-level check passes. It recurred
across a full day of cure previews in the Maji_Iki / OpenSprite
work. This skill owns the missing gate: timing verified at
delivery scale, through the delivery surface, with the motion
itself measured.

Division of labour: `diver-terminal-render-sprites` owns the
protocols (kitty on ghostty, sixel on foot, cells as the shared
fallback; filmstrip transmitted once, animation by placement).
The micro-loop grammar skills own loop *form* (uniqueness,
period, seam). This skill owns the numbers in between: period,
holds, closure, magnitude — and the rule that fps is never a
frame count.

## 1. The timing model

- A loop is **frames x hold**: each frame's hold is an integer
  number of ticks of the 60 Hz reference clock (the pixelcore
  tick). Loop period = sum of holds / 60 s. An 8-frame loop at
  one tick per frame is 8/60 s of motion at 60 fps cadence; the
  same 8 frames held 7-8 ticks each give the ~8 fps cadence a
  terminal display actually shows.
- **Delivery fps is chosen, then converted to holds.** Worked
  defaults at terminal scale: idle/wait 8 fps (holds of 7-8
  ticks, alternating to total exactly), work/act 10-12 fps,
  accent 12 fps. Non-integer tick splits are written as the
  explicit hold pattern (e.g. 8 fps = 7,8,7,8,...), never as a
  float the renderer rounds privately.
- **fps is a rate, never a count.** The micro-loop record's
  confusion class — a grammar stating 9-17 fps where the bar
  states 8-12 *frames* — is refused on sight: every timing
  statement names frames, holds, and period separately.

## 2. Closure

The wrap is a frame transition like any other and is measured
like one:

- **Position closure** — the subject's anchor (feet/baseline
  centroid of opaque pixels) in the last frame vs the first:
  delta at most 1 px per axis for a loop that claims to be
  in place. A 2+ px snap at the wrap is the stutter-step's
  visible half.
- **Phase closure** — periodic elements (bob offsets, tool
  swing phase) follow a pattern whose last step returns to the
  first frame's value with the same step size as every other
  step. The proof sets  use bob patterns like
  0,0,-1,-1,0,1,1,0 — the step from frame 8 back to frame 1 is
  0, the same as the pattern's own smallest step.
- **Pixel closure is NOT required** — a walk cycle's last frame
  differs from its first by design. What is required is that
  the *transition* is no larger than the loop's own median
  transition, by the magnitude table (§3).

## 3. The magnitude table (the anti-bob gate)

For each consecutive pair, including last-to-first, compute
from the reloaded sheet frames:

- changed opaque pixel count (symmetric difference);
- anchor displacement in px;
- a posture flag: did the silhouette's bounding box or limb
  region change, or only its vertical offset?

A loop **fails as bob-only** when every transition's posture
flag is "offset only" — however smooth its period is. The
project's animation discipline is explicit: posture AND
expression change across a real loop; a looped still with a
breathing shimmer is a fail. Expression change is read from the
face region's changed-pixel count, tabled, not eyeballed by the
agent — the eyeballing is the user's, at the keeper gate.

## 4. Terminal-scale verification

1. Render the loop through the actual delivery arm for the
   target terminal (kitty placement on ghostty, sixel frames
   on foot, cell fallback on both), at the size the surface
   will show — worker sprites at station scale are tens of px;
   a loop that reads at 4x zoom and vanishes at 1x fails here.
2. Capture the played loop frame-exactly
   (`media-capture-frame-exact` discipline) and re-derive the
   hold pattern from the capture: displayed holds must equal
   the spec's holds. A renderer that drops or doubles frames
   under load is found here, not in the files.
3. Record per-arm results separately. The arms do not share a
   pixel protocol (three project tasks have measured this);
   a pass on ghostty says nothing about foot.

## 5. Failure classes

- **TL-1 Stutter-step** — uneven displayed holds or a closure
  snap; named with the offending transition's numbers.
- **TL-2 Bob-only loop** — §3's posture flag is offset-only for
  every transition.
- **TL-3 Rate/count confusion** — fps and frame count used
  interchangeably in a spec or record.
- **TL-4 Private rounding** — a float fps handed to a renderer
  whose rounding is undocumented; holds are integers or the
  loop is unspecified.
- **TL-5 Zoom verdict** — timing judged on an enlarged preview
  the audience never sees; all checks run at delivery size.
- **TL-6 File-truth** — timing claimed from the sheet alone
  when the delivery arm's capture disagrees; the capture
  governs.

## 6. Worked timings

- **Refinery worker, working:** 8 frames, 8 fps, period 1.000 s,
  holds 7,8,7,8,7,8,7,8 ticks; bob pattern amplitude 1 px;
  tool phase advances every frame; closure step 0.
- **Pass agent, active:** 8 frames at 48x64, 10 fps, period
  0.800 s, holds 6 ticks flat; accent state 12 frames at
  12 fps, period 1.000 s.
- **Blocked/jammed (both consumers):** still or 2-frame jitter
  at 4 fps — the *absence* of smooth motion is the signal, and
  it is specified, not a dropped animation.

## 7. Boundary and per-org application

Upstream: sheets and manifests from
`game-2d-assemble-sprite-sheets`; protocol mechanics from
`diver-terminal-render-sprites`; motion grammar from the
sprite-motion and micro-loop skills. Downstream: the measured
timing table is a required page of the keeper pack
(`game-2d-prepare-keeper-gates`). A timing pass is a mechanism
pass — it proves the loop moves as specified. Whether the
motion is *good* is the user's eye on the played loop; this
skill never words a table as a smoothness verdict.

- **the tool :** worker loops at station scale on the
  refinery stage's terminal and web arms.
- **phlow visualizer + lumen (Qompass):** pass-state loops on
  ghostty and foot, both arms verified separately.

---
name: game-2d-time-terminal-loops
description: >-
  Set and verify animation loop timing as it is actually seen at
  terminal scale: loop period from frame count and held ticks,
  closure measured between the last and first frames, per-frame
  motion magnitude tabled so a bob-only loop cannot pass as
  acting, and pacing chosen for the terminal render arms (ghostty
  kitty protocol, foot sixel, ANSI cell fallback) that the
  estate's terminal sprite skill drives. Use when a sprite loop
  stutters, rocks in place, or has never had its timing checked
  at delivery size, or when a new loop's fps is being picked by
  habit. Trigger keywords: loop timing, terminal playback,
  stutter-step, loop closure, held frames, fps at terminal scale,
  frame pacing, bob-only loop.
compatibility: >
  Requires a terminal-equipped verification run on one of the estate's render arms — ghostty (kitty protocol), foot (sixel), or the ANSI cell fallback — or a primo-side capture of the played loop; file-level timing alone does not satisfy the verification leg.
metadata:
  category: game-2d
  content_label: sfw
  phi_handling: none
  origin_lane: shameless-pixel-skills-20261220
---

# Time terminal loops — the loop as seen, not as specified

The estate's standing animation failure is a loop that is correct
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
- **Hold variance is a designed, measured property (added
  2026-12-20, process-gauge axis A11).** Shipped work designs
  its holds: SoulQuest sprites embed duplicate frames
  (Treason_Idle carries 5 unique frames in 8 slots;
  Villager_Idle 3 of 5, by duplication, not ping-pong), and Agnietta's
  frame durations span 1/60 s to 8 s inside one title. A loop
  therefore declares its hold pattern per frame (the §1 model
  already requires this), and the pack tables the pattern's
  VARIANCE: the distinct hold lengths used, the longest hold,
  and the duplicate-frame structure (unique frames vs slots).
  A set whose every loop declares one flat hold is a named
  finding — flatness is a choice shipped work rarely makes,
  and an undeclared flat hold is a spec gap, not a style.

## 1a. The source timing census (what shipped games actually store)

Added 2026-12-20 (capability loop, Stage 1A/1B). The delivery
model above is ours; this census is THEIRS — how the reference
titles store timing, extracted firsthand, so spec choices are
made against shipped practice rather than habit. Two storage
models cover the evidence base:

**GameMaker (SoulQuest; 2,218 sprites, extraction validated
against an independent census route).** Timing lives in the
sprite header, not in sequence data (the title's SEQN chunk
is an empty stub): a playback speed (float) and a speed type
— 0 = frames per second, 1 = frames per game frame. Holds
arise two ways: from the rate, and from DUPLICATION — 352 of
1,377 animated sprites repeat a source rectangle inside their
frame list (1,795 duplicate slots), so a "hold" is often a
repeated frame at a fast rate (Treason_Idle's pattern
AAABCDDE at speed 1.0 type 1 = an AAA hold of ~50 ms and a DD
hold of ~33 ms; Villager_Idle ABCBC at 6 fps). The evidence's
own summaries disagree on the animated denominator (1,374 in
one, 1,377 in the duplicates summary) — the numerator and slot
count are consistent; the denominator is carried as the
duplicates summary's own. Class shape: overworld NPCs are the slow
class (all type 0, 6-15 fps, loop median 0.80 s); battle
classes are overwhelmingly type 1 at speed 1.0 (loop medians
0.117-0.183 s) — their variance lives in frame counts and
duplication, not rate. Attacks: loop median 0.233 s; hurts
0.067 s; entrances 0.433 s. All-class: per-frame median
16.7 ms, loop median 0.183 s, range 0.0033-19 s. Only one
genuine ping-pong loop exists in the title (a spike trap);
ping-pong is not a shipped habit. Scope, stated: these are
ASSET DEFAULTS — runtime per-object overrides exist in the
title's code layer and were not decoded, and type-1 seconds
assume the GameMaker default of 60 game frames per second
(no contrary setting exists in the title's strings).

**PGMMV (Agnietta; 3,563 directions, v1.0.5 build).** A
different model entirely: motion = directions of keyframes,
each keyframe carrying a duration in 300ths of a second
(median 20/300 = 15 fps; range 5/300 to 2400/300 — an 8 s
hold inside the same title) and an interp mode governing the
transition OUT of it, over the frame record's 25 fields, of
which 18 are animatable channels (tile, offset, centre, scale,
rotation, flip, alpha, tint, …; the rest are labels and ids).
Modes, proven by channel signature: 0 = step (no
interpolation; tile swaps and keyed jumps), 1 = interpolate
INCLUDING rotation (the only mode under which rotation
animates), 2 = interpolate EXCLUDING rotation (scale/alpha/
offset centred; rotation is posed, never tweened). Discrete
channels (tile, flips) cut even inside modes 1-2. Keyframes
are not sparse: 98.7% of consecutive keyframes differ, so the
model is keyframe-dense with tweened transitions, not
keyframe-sparse like a Flash timeline. No easing field
exists anywhere in the schema — interpolation is expressible
only as endpoints + duration (a fixed built-in runtime curve
cannot be excluded from data alone). 47.5% of directions are
single-frame (static placements, not loops); loop behaviour
is a motion-level flag (infiniteLoop in 15.9% of motions),
not a per-animation property. A spec declares which model a
loop uses (`game-2d-specify-sprite-sets` §2 item 8); this
skill's frames x hold model governs frame-list loops, and a
keyframe-interp loop is verified by sampling its evaluated
frames through the same §2-§3 gates, with the conversion
recorded.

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
  step. The proof sets of record use bob patterns like
  0,0,-1,-1,0,1,1,0 — the step from frame 8 back to frame 1 is
  0, the same as the pattern's own smallest step.
- **Pixel closure is NOT required** — a walk cycle's last frame
  differs from its first by design.
- **Smoothness is gated on the anchor path, not on transition
  magnitude (re-struck 2026-12-20, process-gauge axes A3/A4).**
  The gate: position closure above, AND the anchor's per-step
  displacement at most 1 px per axis on every step of an
  in-place loop — the anchor path is the axis that names the
  stutter-step failure class, and shipped loops close at
  0.01-1.0 px centroid delta, so the stricter estate form is
  in-family. The transition-magnitude ratio (largest step
  delta / median step delta, §3) is DEMOTED to a diagnostic:
  it is reported in the pack with an advisory of 2.5, and a
  ratio above the advisory is named with its cause (a held
  accent beat, a designed snap) — it is never a failure.
  Shipped loop ratios run 1.01-11.71 (a shipped professional
  idle, Villager_Idle, is 11.71); the former hard gate at 1.6
  would have failed half of shipped work, and is struck.

## 3. The magnitude table (the anti-bob gate)

For each consecutive pair, including last-to-first, compute
from the reloaded sheet frames:

- changed opaque pixel count (symmetric difference);
- the same count as a percentage of the figure's opaque
  pixels (the per-step motion energy the keeper pack gates
  as M1 — `game-2d-prepare-keeper-gates` §1a);
- anchor displacement in px;
- the transition-magnitude ratio (max / median step delta) —
  diagnostic only, advisory 2.5 (§2);
- the hold pattern's variance: distinct hold lengths, longest
  hold, unique frames vs slots (§1);
- a posture flag: did the silhouette's bounding box or limb
  region change, or only its vertical offset?

A loop **fails as bob-only** when every transition's posture
flag is "offset only" — however smooth its period is. The
estate's animation discipline is explicit: posture AND
expression change across a real loop; a looped still with a
breathing shimmer is a fail. Expression change is read from the
face region's changed-pixel count, tabled, not eyeballed by the
agent — the eyeballing is the Owner's, at the keeper gate.

## 4. Terminal-scale verification

**Standing status (2026-12-20): this capture has never been
executed on any estate set — no per-arm results exist.** It
is carried as a named residual (programme gap PG-2: no
terminal emulator on the authoring machine; the unblocking
act is a primo-side capture or a terminal-equipped run, a
separate commission). A pack that implies per-arm results
without a capture on file commits TL-6 with the paperwork
missing.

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
   pixel protocol (three estate lanes have measured this);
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
- **Lane agent, active:** 8 frames at 48x64, 10 fps, period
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
motion is *good* is the Owner's eye on the played loop; this
skill never words a table as a smoothness verdict.

- **shameless (NTRanch):** worker loops at station scale on the
  refinery stage's terminal and web arms.
- **phlow visualizer + lumen (Qompass):** lane-state loops on
  ghostty and foot, both arms verified separately.

## Guardrails

- Preconditions: the sheet and manifest are fixed, and the delivery surface is named (ghostty kitty, foot sixel, or the ANSI cell fallback) before timing is judged.
- Forbidden: picking fps by habit or from frame count alone; passing a bob-only loop as acting (the magnitude table decides); wording a timing table as a smoothness or quality verdict — that judgement is the Owner's eye on the played loop.
- Stop conditions: closure or magnitude fails at delivery size — the loop stops here with the failing measure named, and does not ride into the keeper pack as a pass.
- Owner-escalation acts: none by default; the played-loop quality verdict is the Owner's, and this skill's tables never stand in for it.

## Outputs

- Artefacts: the measured timing table for the loop — period from frame count and held ticks, the closure reading between last and first frames, and the per-frame motion magnitude table — verified at delivery size through the delivery surface.
- Homes: the table lands in the job's record and is a required page of the keeper pack for the set.
- Formats: period, holds per frame, closure step, and per-frame magnitudes as numbers; each terminal arm (ghostty, foot, cells) verified separately where the loop ships to it.
- Verification: timing is measured on the played loop at terminal scale, not read off the files; the magnitude table is what refuses a bob-only loop.
- Failure output: the failing measure (stutter-step, closure jump, bob-only magnitude) named with its values — never a loop passed on file-level checks alone.


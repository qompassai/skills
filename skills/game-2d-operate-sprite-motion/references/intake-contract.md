# Intake contract — sprite-motion

The constants the intake routes run under, verified
against the upstream source in RE-2 §3 (the authoring machine
`records/`).
Intake produces candidate clips only; freezing is
SKILL.md §4.

## Persisted capture settings — `spriterig.capture.v1`

One localStorage object (`src/main.ts:694-720`) holding
exactly seven fields: `smooth, confidence, weight, plant,
tween, fps, quality`. Restore is type-checked per control
kind; every change rewrites the whole object. Defaults:
smooth 55; confidence 50 (range 5–99); weight 60 →
`feel.weight = 0.6`; plant on; tween on; **fps default 30**
from the set `{6,8,10,12,15,20,24,25,30,48,60}`; quality
`'Fast'` (other value `'Detailed'`). Feel presets write
`[smooth, weight·100, plant]` = Direct `[25,0,false]`,
Natural `[55,60,true]`, Fluid `[72,92,true]`.
Calibration is **not** in this object and is not persisted
anywhere — it lives in the in-memory solver only.

## Live camera discipline (`src/tracking.ts:246-256`,
`src/camera.ts:115-165`)

| Constant | Value |
|---|---|
| Camera ideal | 960×540 @ 30 fps (`getUserMedia`) |
| Detection driver | `requestVideoFrameCallback`, single in-flight frame |
| Downscale | long edge ≤640 (Fast) / ≤960 (other) |
| Stale discard | results older than 400 ms are discarded |
| Worker fallback | worker unresponsive 2500 ms → local-model fallback |
| Local throttle | one detection per 38 ms |

`Dynamics::render` runs on the display clock, decoupled
from detection.

## File-video extraction timing (`src/video.ts`)

- Framing: user range `[fromSec, toSec]`; capture fps from
  the same set `{6,8,10,12,15,20,24,25,30,48,60}`
  (`video.ts:87`).
- Frame count `n = max(1, ceil((end−start)·fps − 1e-6))`
  (`video.ts:208-211`); **refused unless range ≤120 s and
  n ≤ 3600** (`video.ts:219-220`).
- Frame `i` is sought at video time `start + i/fps`
  (`video.ts:613`).
- Tracking proceeds outward from the confirmed reference
  frame in both directions (`video.ts:610-640`): per
  frame, detection (IMAGE mode) fused with optical-flow
  propagation; the reference frame itself is inserted
  verbatim when its seek lands within 0.5 ms of the
  reference time (`video.ts:616-617`).
- Re-filtering is chronological through a fresh
  `MotionSolver` calibrated on the reference sample,
  regardless of tracking order; the solver floor is the
  element at index `floor(0.94·count)` of the sorted
  confident ankle heights (`video.ts:397-402` — an index,
  not a percentile interpolation).
- Per frame `i`: solver timestamp `t = 1 + i·1000/fps`
  ms, `Dynamics::render(t, feel, live=false)` (no
  prediction lead); the motion guide is then applied with
  `t = fromSec + i/fps` seconds (`video.ts:403-407`).
- Manual corrections: radius `clamp(round(fps·0.18), 2,
  8)` frames, smoothstep falloff, recomputed from the raw
  samples each time (`video.ts:346-385`).

## Playback / recording timing (context for intake
operators; RE-2 §§2.3–2.4)

- Player step `step = 1000 / clip.fps / speed` ms, `speed
  ∈ {0.25, 0.5, 0.75, 1, 1.5, 2}`; the playhead advances in
  whole steps and the fractional remainder within the
  current frame interval is the Hermite `progress`.
- Fractional sampling runs only under the tween toggle
  (default on); with tween off the pose is `frame(c, idx)`
  — pure flipbook stepping. Export never uses fractional
  sampling: exported frames are whole frames.
- Recording writes a new clip at the capture fps while
  `list.length ≤ floor(time·rec.fps)` (cap 3600): live
  camera resamples by linear/wrap `mix` (not Hermite);
  playback resamples through `between(..., true)` when
  tween is on, else `frame()`.

## Optical flow (`sprite-motion-intake::flow`; RE-2 §6)

Classical template matching — no learned component.

- Grayscale `g = (3R + 4G + B)/8`; pyramid: long edge
  ≤512 px (min dimension 32), 2×2 box halving, ≤4 levels,
  stop when the next level would be <23 px in either
  dimension.
- Match: template radius `r = 7` at level 0, else 5;
  search span ±5 at the coarsest level, ±2 at finer
  levels; a level is skipped if patch contrast
  `max−min < 6`; cost = SAD + prior penalty
  `2·(dx²+dy²)`; score
  `clamp(1 − best/((2r+1)²·58), 0, 0.99)`.
- `warp_points`: joints matched in index order, each
  joint's prior guess is its parent's delta from the same
  frame pair (root prior `{0,0,score 0.55}`); a match
  scoring <0.42 falls back to the prior delta with score
  `min(prior.score, 0.52)`; every non-root joint's
  distance to its placed parent is clamped to
  [0.68, 1.25] × the reference bind length.
- Fusion: detection above the caller's gate
  (`confidence(found) > 0.35`) blends detection +
  confirmed-frame correction (re-expressed in the
  segment's rotated frame) toward the flow point with
  weight `clamp((score−threshold)·2.6, 0.45, 1)` on the
  corrected-detection side; below the gate, or in
  optical-flow-only mode, the sample is the flow points
  alone.
- Snapping (`snapPoint`): nearest supplied landmark
  within tolerance, else the strongest local
  image-gradient point (central differences over RGB,
  threshold score 38, search radius
  `clamp(floor(tol·h·0.65), 2, 22)` px,
  distance-attenuated).

One named port choice (Leg 4): the initial ≤512 scale
uses a deterministic area-average box downscale where
upstream uses unspecified browser canvas resampling; all
matching/scoring arithmetic is the verified arithmetic.

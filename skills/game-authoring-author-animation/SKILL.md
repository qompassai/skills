---
name: game-authoring-author-animation
description: >-
  Author animation across the estate's media — 2D rig,
  sprites/pixel, 3D skeletal, cel, GIF, and composite — under
  one discipline: shipped motion is a frozen deterministic
  spec (never a runtime generation), identity locks before
  motion, expression is whole-body, and no candidate is called
  finished until it has been compared against its source's
  actual motion. Per-medium routes name their format of record
  (torogao-motion-clip/2 for rig/skeletal clips, strip sheets
  for sprites, frame lists for cel/GIF) and their gates
  (sentinel pair, key-level diff, double-run determinism).
  Distilled from the estate's animation lanes including the
  2026-12-17 Godot conversion census. Use when starting any
  animation work, converting animation out of an extracted
  title, or reviewing a motion candidate. Trigger keywords:
  animation authoring, motion clip, freeze, 2D rig, sprite
  strip, skeletal, cel animation, GIF loop, composite,
  storyboard, reads timing sheet, three-zoom review,
  contact sheet, keyed reseeding, boil.
metadata:
  origin_lane: modapp-skills-mcp-20261217
  domain: art-and-media
---

# Animation authoring — one discipline, six media

## The discipline (all media)

- **Frozen spec, not generation.** What ships is a frozen,
  deterministic artefact: the same inputs produce byte-identical
  motion on every run. Generative output is candidate-stage
  material only; it becomes shippable by being frozen into a
  spec and passing the gates below.
- **Identity before motion.** A character's identity lock
  (keeper reference, rig census) is a Step-0 gate. Motion built
  on an unlocked identity is rework.
- **Expression is whole-body.** A face change without the
  body's participation reads as a mask swap. Every expression
  state names its body component.
- **Source-realisation comparison.** Before anything is
  labelled finished-class, compare it against the source's
  actual motion (range, weight, timing) — internal numeric
  gates passing is not evidence the motion matches. The
  estate's standing counterexample: a delivered scene pair
  whose gates passed and whose motion was a fraction of the
  source's full-body movement; the Owner's eye rejected both.
- **Sentinel pair before population runs.** Any converter or
  batch authoring path first runs one engineered-PASS artefact
  and one engineered-FAIL artefact through the identical path.
  If the FAIL converts or the PASS refuses, the run is void.
- **Per-element keyed reseeding.** Wherever a native renderer
  uses seeded stochastic wobble or boil, reseed per element
  from (boil frame, element key) — never let elements draw
  from one shared stream in draw order, because a moving
  element consumes a variable amount of randomness and shifts
  the stream for everything drawn after it, making static
  elements jitter. Stable per-element values come from a hash
  of the element key, never from the shared stream.

## Per-medium routes

### 2D rig (parameter/deformer rigs)

- Census the rig before animating: parameters, groups, parts,
  deformers, art meshes — the counts are the rig's contract
  (a recovered rig on the estate record: 27 parameters /
  8 groups / 28 parts / 50 deformers / 61 art meshes).
- Author against parameters, not pixels; a motion is a
  parameter curve set. Physics (pendulum/spring secondaries)
  is derived from the rig's own settings, never hand-faked
  per clip.

### Sprites / pixel

- The strip is the unit: fixed frame size, fixed count,
  assembled deterministically. A strip passes only if posture
  AND expression visibly change across it — a strip that only
  bobs is a fail, however smooth.
- Palette and frame geometry are locked at intake; a
  mid-strip palette change is a defect, not a style.

### 3D skeletal

- Clips are channel data over a named rig (bone set + hash);
  a clip without its rig definition is unusable. Convert and
  freeze into the clip format of record with the rig census
  attached.
- Bend/physics batteries gate the rig before clips are
  authored on it; expression components pass only from
  judged-size stills with the moving mechanism named and
  probe-verified.

### Cel

- Discrete drawing substitution is the rhythm: hold drawings
  are timed, not padded. The frame list (drawing id + hold
  count) is the frozen spec; interpolation between key
  drawings is a deliberate per-shot decision, never a default.

### GIF

- A GIF is an export of a frozen clip, not a source: loop
  point chosen at a motion zero-crossing, palette derived once
  from the clip's population, frame timings copied from the
  spec. If the GIF differs from the clip, the clip governs.

### Composite

- Layers are authored and gated separately (character, effect,
  environment), then composited under one timing spec. A
  composite candidate is judged at final size, in motion —
  never from layer stills.

## Storyboard — the reads timing sheet

Before any shot is built, the storyboard/spec step carries,
per shot, a **reads table**: the ordered list of things the
viewer must understand from that shot, each with its own
start–end interval in shot time.

| # | Read (what the viewer must understand) | Start–end |
|---|---|---|
| 1 | … | 0.0–1.2 s |

Rules:

- **One important read at a time.** Two important reads may
  not overlap. Minor texture (ambient motion, background
  life) is not a read; anything the story needs the viewer
  to *get* is. A storyboard whose important reads overlap
  fails review — re-time the shot, do not ship the overlap.
- **Shot length is derived from its reads.** A shot lasts
  as long as its reads need, plus the hold after a payoff
  read. A shot length that no reads table justifies is a
  defect found at storyboard time, not at render time.
- **Review reads against the render, not the paper.** Walk
  the finished shot frame by frame at a fixed step and ask,
  for each moment: where is the viewer's eye now, and have
  they understood the current read yet? A read that lands
  while the eye is still on the previous one is an overlap
  the table missed.

## Self-review — the three-zoom budget

The author reviews their own render before anyone else
sees it, at three zooms, with a minimum spend per piece.
The outputs are whatever the native renderer already
produces; no external renderer is introduced for review.

- **Contact sheet — at least one per shot.** The whole shot
  at a fixed sampling step, read in order. Catches read,
  timing, and transition failures.
- **Dense strip — at least one per key motion or
  transition.** Every frame (or a dense fixed step) across
  the motion or seam. Catches motion, boil, and contact
  failures that a sheet's sampling skips over.
- **Full-res crop — at least one per story-carrying face.**
  The face at native resolution. Catches expression and
  text/detail failures invisible at sheet scale. Where the
  native renderer supports it, a **camera-following crop**
  (the crop tracks a world point through the shot's camera
  move) is the form for checking contacts on moving shots.

Checklist, every item, every pass: **read** (does each read
land, in order?), **timing** (do intervals match the reads
table?), **motion** (does the movement carry the read?),
**boil** (is stochastic wobble stable on static elements?),
**contacts** (do touching things actually touch, through
the move?), **transitions** (is every seam motivated and
clean?), **text/3D violations** (no unreadable text, no
projection or perspective breaks the medium forbids),
**colour** (palette discipline holds; no stray colours).

**Fix and re-look.** A defect found at any zoom is fixed
and the same zoom is re-run on the fixed render before the
piece advances. The production record names the spend
(sheets / strips / crops per shot) and every defect the
loop found and fixed — a loop that records no defect is
not evidence the loop ran.

## Converting animation out of an extracted title

- Census first: scene files, animation players, value tracks,
  signal connections (the 2026-12-17 Godot census of record:
  408 scene files, 189 AnimationPlayer nodes, 2,791 value
  tracks, 429 connections over 25 signal names). The census
  sizes the conversion before any clip is written.
- Conversion law is stated before converting (time grid,
  interpolation mapping, name mapping) and verified by an
  independent key-level diff: re-parse the sources and assert
  every converted channel's (frame, value) key multiset equals
  the source keys mapped through the law.
- Determinism: the full conversion runs twice from clean
  roots; the two frozen sets must be byte-identical (file list
  + SHA-256 of every file).

## Failure classes

- FC-1 motion deficit vs source (range/weight a fraction of
  the original) — caught only by source-realisation
  comparison; numeric gates do not see it.
- FC-2 sentinel inversion (FAIL converts or PASS refuses) —
  the batch path is void until cured.
- FC-3 non-determinism between the two freeze runs — find the
  unordered iteration or timestamp; never ship the first run
  and hope.
- FC-4 expression as face-only swap — whole-body rule.
- FC-5 overlapping important reads — two story reads live
  in the same interval; the viewer gets neither. Caught by
  the reads table at storyboard time, or by the frame-step
  walk at review.
- FC-6 stream-coupled boil jitter — static elements jitter
  because a moving element shifted the shared random
  stream. Cure is the per-element keyed reseeding rule
  above, not a smaller wobble amplitude.
- FC-7 unspent review budget — a piece advanced without its
  sheet/strip/crop spend recorded; its review claims are
  void until the spend exists.

## Guardrails

- Preconditions: the medium and its route are named first, and the storyboard's reads timing sheet exists before production frames are spent.
- Forbidden: overlapping two important story reads in one interval; spending frames on a piece whose review budget (sheet/strip/crop) is not recorded; shipping the first of two non-identical freeze runs and hoping; expressing emotion as a face-only swap.
- Stop conditions: a failure class FC-1 to FC-7 fires — the piece stops at that class with its cure named; an unspent review budget voids the piece's review claims until the spend exists.
- Owner-escalation acts: none by default; keeper and finished-class verdicts on a piece belong to the presenting skill's pack and the Owner's eye, not to this skill.

## Outputs

- Artefacts: the authored animation for the medium's route (frames, strip, or clip), its reads timing sheet, and the recorded three-zoom review spend (sheet, strip, crop).
- Homes: artefacts land at the home the job names, with the timing sheet and review record beside them.
- Formats: per-medium route formats under the frozen spec for the piece; static elements keyed to their own random streams (per-element reseeding), never a shared stream.
- Verification: twin freeze runs byte-identical; the reads table checked at storyboard time and by the frame-step walk at review; the review spend recorded before any review claim.
- Failure output: the failure class (FC-1 to FC-7) named with its cure — never a piece advanced on an unspent or unrecorded review.

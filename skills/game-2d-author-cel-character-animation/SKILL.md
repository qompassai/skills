---
name: game-2d-author-cel-character-animation
description: >-
  Author TV-anime-style 2D animation with drawn, code-specified characters: a
  parametric rig (design spec of proportions, hair locks, clothes branches —
  never ad-hoc scene drawing), the cel model (tapered weighted line, flat base
  + one hard shadow by the light-shift rule, rim band), an expression system
  where faces are data (eye/brow/mouth components + marks) changed on a
  drawing, never crossfaded, poses as angle data on a skeleton, animation on
  twos with snap-and-hold timing, and anime staging (establish, react, impact,
  focus-line emotional beats). Every frame is a pure function of the shot spec
  — the estate's code-as-animation law. The shading law is shared with
  game-3d-blender-cel-shading. Use when building or animating a 2D cel
  character in an estate renderer, adding a character or expression to a rig,
  or staging a drawn-anime shot. Trigger keywords: 2D cel character, drawn
  anime rig, character design spec, expression system, on twos, cel shadow
  crescent, anime staging, code-drawn anime.
metadata:
  category: animation-2d
  content_label: sfw
---

# Drawn cel characters — the rig is a spec, the frame is a function

A drawn anime character that animates well is not drawn per scene. It is
*specified* once — proportions, hair, clothes, expressions, poses — and
then rendered by a deterministic function of the shot's time and staging
data. Scenes pose characters; they never draw body parts. This skill is
that discipline for the estate's 2D renderers.

## 0. Lane and provenance

- `content_label = sfw`. SFW tree and repos only. The NSFW application
  sibling is `game-nsfw-2d-author-cel-character-animation` (NTRanch
  tree only).
- Adapted from edenfunf/reelmimic `.claude/skills/anime-cel` (MIT,
  © 2026 ReelMimic contributors; intake 2026-12-23, hatch
  `~/workspace/anime-intake-batch2-20261223/RECORD.md` chapter 3). The
  source is a working JavaScript/Canvas renderer with two built-in
  characters. What is adapted here is its *discipline* — the rig spec
  shape, the cel rule, the timing and staging grammar — rewritten for
  estate renderers. The source engine is **not adopted**: estate
  animation ships on estate engines under the frozen-spec law
  (D-1397), and external engines are study material, not production
  homes. No source code or text is reproduced.
- **Shading folds to the sibling cel skill.** The cel *shading law*
  (flat bands, hard terminator, derived shadow colours, the
  value-census gate) is stated once, in `game-3d-blender-cel-shading`,
  and this skill applies it in 2D rather than restating it. What is
  new here is the drawn-character rig and staging discipline around
  that law.

## 1. The frame is a pure function

- A frame is a pure function of the shot spec and `t`: no runtime
  randomness, no state carried between frames. Random-looking
  variation comes from keyed hash functions of stable IDs.
- Deterministic double-render is the admission test for any rig or
  scene change (estate code-as-animation law): same spec, byte-equal
  frames.
- Springs and follow-through are functions of time (evaluated, not
  simulated statefully), so any frame can be rendered in isolation.

## 2. The character is a design spec

A character is one declarative entry, consumed by the renderer:

- **Proportions in head units** — limb segment lengths, torso rows
  (height, half-width), hand size (≈ face length), head height `u` as
  the unit of the whole system. Reference points from practice:
  fingertips reach mid-thigh on a hanging arm; full body in frame at
  u ≈ 110–150 px (1080p), knees-up 180–260, bust 380–600.
- **Face spec** — skull/face outline keys (front → three-quarter →
  profile morphs), eye construction (iris, pupil, two catch-lights
  toward the light, thick upper lash, thin lower lash, lid shadow),
  nose tick, mouth shapes, blush with hatch lines. Features sit on the
  head form so the far eye clips naturally in three-quarter view.
- **Hair spec** — locks as rooted point chains on the skull (front
  locks over the face, back locks behind), each with width and flex;
  root radii stay inside the skull or the lock pokes out of the
  silhouette as a lobe. Hair casts a hard shadow on the forehead; the
  highlight is a band (the "angel ring"), not a sheen.
- **Clothes branches** — torso/leg/sleeve drawing branches selected by
  the design, with crease behaviour at bent joints.
- **Draw order is part of the spec:** back hair → far arm → legs →
  neck (with the jaw's cast shadow) → torso/clothes → near arms →
  face → front hair → eyes/brows → face marks. Limbs render as grouped
  tubes with ONE outer outline per group — joints never show seams
  except intended clothing seams.

**Rule:** a new character is a new spec entry (+ hair style + clothes
branch). A scene that needs a body part the spec lacks extends the
spec — it never draws ad hoc inside the scene.

## 3. The cel model in 2D

Per shape, with light direction set per shot (a time-of-day preset or
an explicit light vector):

1. **Shadow pass** — the shape in its shadow tone.
2. **Base pass** — the same shape shifted *toward the light* by the
   shadow depth `d`; the unshifted remainder is a hard crescent of
   shadow on the far side. The terminator is geometric, so it tracks
   the form exactly and never boils.
3. **Rim pass** — a thin band of highlight on the light-side edge.
4. **Line pass** — tapered line: thicker on the outer silhouette and
   on the side away from the light, thin and tapered inside (folds,
   strands, lashes). One line colour per character, never pure black.

**Proof of record:** the estate intake driver implemented exactly this
rule and censused the result — 5 distinct values total in frame
(background + line + base + shadow + rim), **zero** intermediate
values, shadow crescent and rim band both present
(`references/touch-map.md`). A drawn render that censuses with
gradient intermediates has left the cel model; find the soft source.

## 4. Expressions are data

- An expression is a component tuple: eye {type, openness, squint,
  iris, tilt, look direction, wetness}, brow {raise, angle}, mouth
  shape, blush level, and face marks (sweat, vein, steam, gloom,
  sparkles). A working set covers the standard reads (neutral, smile,
  happy, laugh, sad, cry, angry, surprised, shocked, scared, love,
  sleepy, deadpan, embarrassed, smug, determined, dizzy…).
- **Faces change on a drawing** — a keyed timeline swaps the whole
  tuple at a frame boundary, with a one-frame blink and a small squash
  "pop". Crossfading expressions is refused: it reads as a mask melt.
- Blinks are automatic (keyed by character seed); lip flap for speech
  is a mouth-shape cycle, not a jaw simulation.
- Eye types are shapes, not textures: open, happy-arc, closed, tight,
  ≥< , dot, line, white (shock), sparkle, half, swirl.

## 5. Poses are angle data

- A pose is joint angles on the skeleton (shoulder, elbow + hand type,
  wrist; hip, knee), a turn value (front 0 → three-quarter ±0.5 →
  profile ±1 for head and body independently), lean/bend/tilt, squash,
  and secondary-motion sway.
- Hand types are named shapes: open, relax (the hanging default),
  fist, point, peace, spread, hold (pinch a flat prop past the
  fingertips), grip (a handle inside the fist), pocket (no hand drawn;
  wrist aims at the hip).
- Shoulders follow the arms: raising an arm lifts and pushes that
  shoulder. A straight arm parallel to the picture plane always reads
  long — bend the elbow 10–20° and foreshorten toward the viewer.
- Default stance has weight: hips and shoulders counter-tilted, the
  free knee relaxed (contrapposto). A symmetric straight stance is a
  deliberate choice, not the default.
- Walk/run are phase functions (phase 0..1 per two steps), blended in
  and out — never hand-keyed per scene.

## 6. Timing — on twos, snap and hold

- **Characters animate on twos** (12 drawings/s); cameras, particles,
  and screen effects may run smooth. (On-threes is the TV default for
  generative work — `media-animation-produce-anime` §3; a drawn rig
  holds on twos because its drawings are cheap and exact.)
- **Snap + hold:** anticipation (small opposite move, 4–8 frames) →
  the action in 2–4 frames (with smear lines) → overshoot/settle by
  spring → hold so the read lands. Nothing moves at constant speed.
- **Moving holds:** a held pose still lives — blinks, hair sway, a
  slow camera push. Wobbling everything is as wrong as freezing it.
- **Reads set shot length:** one read at a time, the eye led; every
  seam carries a transition (wipe, flash, impact cut) or is a
  deliberate cut on action.

## 7. Staging grammar

- **Establish → react.** Emotional peaks cut the background to a flat
  gradient + radial focus lines; hits get an impact frame (2–3 frames,
  inverted/mono) + a snap zoom; fast moves get smear lines.
- **Backgrounds are painted, lineless** — gradient skies, clouds with
  a hard underside and bright rim, simplified architecture — against
  the lined, flat characters (the flat-on-painted contrast).
- **Sizes carry reads:** keep a face at u ≥ 150 px when it carries the
  read; check the shot at phone width (390 px) before accepting.
- **Subtitles** are an overlay concern (drawn after the world, in the
  overlay hook), white with a dark outline; caption glyphs are loaded
  before rendering, never discovered missing at encode time.

## 8. Review loop (the rig is judged from renders, not code)

For every rig or scene change: key-frame sheets, a frame strip of each
action/transition, and full-res stills of every face that carries a
read. Check: face symmetry and far-eye clipping; catch-lights on the
light side in both eyes; hair silhouette (clumps with pointed tips, no
lobes/stubs); limbs continuous, hands attached, props touching the
hand; motion on twos with anticipation → snap → overshoot → hold; no
arm twinning; the read clear at phone width; every seam transitioned.
Known weak angles (profile especially) are used for travel, not for
acting, unless the rig has been proven there.

## Intake addendum 2026-12-24 — Reference-locked colour across poses (for §3)

Technique adapted clean-room from AniDoc (Apache-2.0), link intake 2026-12-24. Record: hatch `~/workspace/link-intake-20261224/RECORD.md`.

**Reference-locked colour across poses.** When a sequence is drawn as sketches first and coloured second, colour is a correspondence problem, not a painting problem. (1) Name, per sketch, which reference region each closed sketch region corresponds to; a region with no named correspondence stays uncoloured and is reported, never guessed. (2) Assign colour only from the character's measured signature palette, keyed by the correspondence, so the same garment carries the same ramp at every pose and scale. (3) Gate the coloured sequence on drift: re-measure signature distance per region per frame; any frame whose distance exceeds the still-frame tolerance fails the sequence, not just that frame. (4) Pose change is never an excuse for palette change — if the drawing cannot hold the correspondence, redraw the sketch; do not re-derive the colours.

## Intake addendum 2026-12-24 — Learned in-betweens, Route C component (for the timing section)

Technique adapted clean-room from ToonCrafter (Apache-2.0), link intake 2026-12-24. Record: hatch `~/workspace/link-intake-20261224/RECORD.md`.

**Learned in-betweens (Route C component).** A learned interpolator may generate frames between two authored keyframes only under these rules. (1) Both endpoint keyframes are authored and frozen first; the interpolator never authors an endpoint. (2) Where the move matters, supply a sparse authored guide sketch for the middle of the move; an unguided interpolation of a story beat is not admissible. (3) Grade every generated span with the motion legs: mean luminance jump of changed pixels ≤0.20, coherent-motion fraction ≥0.20 on every frame pair, transition purity ≤0.98. A span failing any leg is rejected whole — never pick the good frames out of a failed span. (4) Identity is re-measured on generated frames (signature distance, face-region edge density); drift past the still tolerance rejects the span. (5) Record model, checkpoint hash, seed, and guide sketches in the clip's provenance; an unrecorded span is not performable. Determinism here means the recorded artefact is the artefact — regeneration is a new take, not a re-render.

## Guardrails

- Preconditions: the character's design spec exists (proportions, hair locks, clothes branches) and the shot spec names the characters, poses, and expressions it calls.
- Forbidden: drawing body parts ad hoc in a scene; crossfading expressions; running an external engine as the production home; shading with a soft gradient source against the cel rule.
- Stop conditions: a pose or expression the shot needs is absent from the rig — stop and extend the design spec or expression data first, never improvise it in the scene.
- Owner-escalation acts: none by default; identity-bearing design changes follow the character's keeper governance, not this skill.

## Outputs

- Artefacts: the rig additions the job makes (design-spec entries, expression data, pose angle data) and the rendered frames or strips the shot produces, each a pure function of the shot spec.
- Homes: rig data lands in the character's rig home; renders land at the home the job names, with the shot spec beside them.
- Formats: expressions as component data tuples; poses as angle data on the skeleton; timing on twos with snap-and-hold; the cel census at a handful of distinct values with zero intermediates.
- Verification: the review loop — key frames, strips, and face stills judged from renders, plus the determinism admission test (same spec, same frames).
- Failure output: the missing pose, expression, or census violation named — never a frame hand-patched to look right once.


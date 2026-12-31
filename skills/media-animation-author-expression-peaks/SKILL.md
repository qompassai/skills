---
name: media-animation-author-expression-peaks
description: >-
  Defeat the I2V face melt: image-to-video (LTX-Video proven) dissolves
  out-of-distribution expressions — the ahegao class: rolled eyes, open mouth,
  tongue — within ~4 frames: the denoiser corrects toward a canonical face,
  compounding with no anchor after frame 0. The cure is deterministic code
  animation (D-1397): author the segment on the pixel grid from keyframes at
  the beats, Bayer ordered-dissolve morphs and trembling holds — every output
  pixel is a keyframe pixel, so melting is impossible, out-moving every LTX
  variant on the face-MAD metric. Includes grid-level eye authoring for the
  rolled-up cross-eyed read, the four NOT ADAPTED routes with measured
  evidence, and the verification discipline (frame-step 0/2/4/8, hash-named
  versions, before/after sheets). Use when an I2V segment must carry an
  extreme expression, a face dissolves mid-segment, or an expression peak is
  authored for a GIF/clip. Trigger keywords: face melt, ahegao animation,
  expression peak, D-1397, ordered dissolve, LTX melt.
metadata:
  category: animation-motion
compatibility: Requires python3 with numpy and Pillow for the scripts of record (build_peak_code.py, cure_eyes.py, cure_eyes_variants.py) and ffmpeg on PATH for scripts/finish_gif.sh; keyframes and work files live in the piece's own project directory, with grid geometry and palette re-derived per piece.
---

# Expression peaks without the melt — deterministic code animation

One job: deliver an animated facial-expression peak — the beat where
the face goes somewhere a video model cannot follow — with the face
intact. The method is the project's code-as-animation doctrine
(D-1397) applied to faces: **the peak is authored, not generated.**

Provenance: proven end-to-end on the Solenne hypnosis pixel-art GIF
(hatch `~/workspace/solenne-maji-hypno-gif-20261222/`, RECORD.md +
RECORD-UPDATE.md / -2 / -3), user-accepted at v4 on 2026-12-22
("that one works well"). The proof commission was NSFW-lane work;
its artefacts stay in that lane's project directory. This skill
carries the method, which is content-neutral: any
out-of-distribution expression peak is the same problem.

## The melt law

**Free-running I2V melts out-of-distribution facial expressions.**
Frame-stepped evidence (preserved segments, two seeds, one with an
explicit low-motion prompt): frame 0 pixel-perfect, frame 2 clean,
**frame 4 (0.17 s) catastrophically smeared**, frame 8 dissolved,
colour bands by ~1.5 s. Three compounding causes, each measured:

1. **Expression out-of-distribution.** Rolled-white eyes + open
   mouth + tongue sit far outside the model's training
   distribution; the denoiser pulls every frame toward a canonical
   face, and the correction compounds autoregressively. The same
   mechanism *normalizes* when it doesn't smear: eyes close, the
   tongue vanishes, the mouth becomes generic.
2. **Correspondence failure on pixel texture.** A
   nearest-neighbour-upscaled pixel grid is high-frequency noise to
   the VAE/motion prior; with no usable motion cues from the face,
   latent flow smears the dominant colour (hair) across the face
   within ~4 frames.
3. **No anchor after frame 0.** Free-running generation has
   nothing to re-pin to, so per-frame error accumulates — melt is
   a *when*, not an *if*, for this input class.

It is **not prompt-driven** (a "head stays still, subtle motion"
prompt melted on the same schedule) and **not resolution-driven**
(frame 2 at 512×768 is pixel-perfect; the VAE resolves the face
fine). Near-canonical expressions (half-lidded eyes, small/closed
mouth) survive I2V — the law binds at the peak, which is exactly
where the expression matters. Full mechanism and evidence:
`references/melt-law.md`.

## The adopted route — author the peak on the grid (D-1397)

1. **Keyframes at the expression beats.** Still keyframes for each
   beat of the peak arc (approach, mid-build, peak, softening,
   release), pixelized to one hard grid and **one shared palette**
   across all keyframes. Intermediates between existing beats are
   generated as stills and pixelized through the same pipeline.
2. **Bayer ordered-dissolve morphs between keyframes.** Each
   transition pixel takes the incoming keyframe's pixel where the
   Bayer threshold falls below eased progress — strictly on-grid,
   on-palette: **every output pixel is a keyframe pixel**, so
   there is nothing for a melt to be made of.
3. **Trembling holds authored frame by frame.** The peak hold is
   the peak keyframe under authored integer grid jitter
   (sinusoidal tremble + breath sink + placed shudder jolts) —
   motion with zero learned content.
4. **Join and finish deterministically.** The authored peak drops
   into the surrounding (I2V or other) segments at the keyframe
   boundaries — the peak starts exactly on its entry keyframe and
   ends exactly on its exit keyframe — and the whole piece takes
   the standard grid + single-global-palette finish.

Measured on the proof piece: face-MAD (mean absolute frame
difference over a face crop) **14.95 / 10.95** for the authored
peak vs ≈10.4 / 9.1 for the accepted real-LTX segments — the
dissolves animate the expression itself (eyes roll progressively,
tongue emerges, the face slackens), not just the frame position.
Script of record: `scripts/build_peak_code.py` (the proof piece's
builder, verbatim; its keyframe chain and beat counts are the
worked example — re-derive them per piece). Method detail:
`references/peak-authoring.md`.

## Grid-level eye authoring — the rolled-up cross-eyed read

Generator stills get ahegao eyes wrong in a specific way: pupils
painted **down** under a white field (a downcast read, not a roll).
Cure on the grid, never by regeneration roulette:

- **Iris band anchored to the top** of the eye opening — the
  visible top slice of a rolled-up iris; band depth follows a
  Gaussian profile over each column's interior height.
- **Pupil cores at the top-inner** — the profile centre displaced
  toward the nose from each eye's centre, the darkest palette
  colour painted as a compact core at the top-inner columns:
  that displacement *is* the cross.
- **Sclera white below and outer** — lower whites showing is what
  makes both the roll and the cross read.
- **Palette colours only** — repaint uses solely colours already
  in the keyframe's shared palette (asserted in-script; no new
  colour may be introduced), column-wise over the existing
  eye-interior mask so outlines and lash lines are untouched.
- **Strength is a parameter, swept not guessed.** The pc/core
  parameters are the single knob. Render a small variant sweep,
  judge at presentation scale, ship the strongest set that keeps
  each eye inside its own opening; one step past the sweet spot
  thins the outer band past presence (both directions are
  recorded in the proof record).

Verify by **iris-centroid measurement** (the face-state metric of
`game-face-measure-face-state`): before the cure the proof piece's
iris centroids sat on the *bottom row* of each opening; after,
above each opening's midline, cores mapped at the top-inner.
Scripts of record: `scripts/cure_eyes.py` (the shipped cure,
verbatim; its EYES bboxes and palette constants are the worked
example's geometry — re-derive per face) and
`scripts/cure_eyes_variants.py` (the sweep harness). Detail:
`references/eye-authoring.md`.

## Routes tried and NOT ADAPTED

Do not re-litigate these without new evidence; each was measured
on the proof piece (full evidence in `references/melt-law.md`):

- **First/mid/last-frame conditioning** (LTXConditionPipeline):
  a condition at frame_index ≠ 0 is soft context tokens, never a
  latent pin — the span run never reached the peak expression;
  the pinned runs held the face only by holding it near-still
  (face-MAD 1.32 vs ≈10.4 accepted). Conditioning cures the melt
  only by curing the motion. *Retained use:* face-intact LTX
  holds where near-static is acceptable.
- **Short bursts**: falsified by the frame-step evidence — the
  longest clean burst is ~3 frames, an order short of a peak.
- **Higher resolution** (672×1024): delays smearing, does not
  save the read — the tongue was normalized away by ~frame 8.
  The binding constraint is the expression prior, not resolution.
- **Masked composite** (LTX body + protected face): no clean
  substrate exists — the melt is whole-frame (hair, shoulders,
  background smear too), and the only face-protecting LTX mode
  also removes the face's motion.

## Verification discipline

- **Frame-step any suspected melt** at frames 0/2/4/8 before
  diagnosing; melt has a schedule, and the schedule is the
  diagnosis.
- **Preserve every version under hash-named copies**; never
  overwrite a superseded deliverable silently.
- **Before/after sheets come from the shipped artefact** —
  frames extracted from the final GIF/file, sheeted against the
  previous version's same frames. Keyframe-level checks do not
  substitute for shipped-artefact checks.
- **Deliverables render to temp names, verify byte-stable, then
  atomically rename**; hashes on delivery.
- Frame class stays construction/candidate until the user's eye
  rules — numeric gates (face-MAD, centroids) are supporting
  evidence, never the visual verdict.

Detail: `references/verification.md`.

## Division of labour

- `media-img2video-produce` owns the I2V pipeline and carries the
  melt law as its Operating Rule 9, pointing here. Near-canonical
  segments stay on I2V; the peak comes here.
- `game-face-measure-face-state` owns face measurement (iris
  centroid, crossing displacement) — this skill's eye verification
  uses its metrics.
- `game-face-plausibility-gate` gates delivered faces; a melted
  segment fails its temporal-consistency item. The cure for a
  melt conviction is here, not in the gate.
- `media-ffmpeg-apply-tiger-style` owns ffmpeg command
  discipline; `scripts/finish_gif.sh` is the proof piece's finish
  under that discipline.

## References

- `references/melt-law.md` — the mechanism, the frame-step
  evidence, and the four NOT ADAPTED routes with their numbers.
- `references/peak-authoring.md` — the D-1397 peak pipeline:
  keyframes, dissolves, trembling holds, join and finish.
- `references/eye-authoring.md` — grid eye geometry for the
  rolled-up cross-eyed read, the strength sweep, centroid
  verification.
- `references/verification.md` — frame-stepping, version
  preservation, shipped-artefact sheets, delivery discipline.
- `references/touch-map.md` — tools, scripts and paths this
  skill touches, machine-named.

## Project boundaries

- **No re-roll cure.** "Try another seed / a better prompt / more
  resolution" is not a melt cure; the law's evidence says why.
  A lane that hits the melt routes the peak here.
- **Scripts are worked examples, not turnkey tools.** The
  scripts of record carry the proof piece's geometry (grid,
  keyframe names, eye bboxes, palette). Re-derive those per
  piece; the invariants (on-palette, on-grid, palette-only
  repaint, hash-named preservation) do not change.
- **The user's eye is the verdict** on any expression read;
  this skill's numbers exist to make sure what reaches his eye
  is the artefact that was measured.

## Guardrails

- Preconditions: the melt is diagnosed by frame-stepping (frames 0/2/4/8) before any cure is chosen, and the keyframes for the peak arc exist on one shared grid and palette.
- Forbidden: a re-roll cure (another seed, a better prompt, more resolution) presented as a melt cure; shipping a segment whose pixels are not keyframe pixels; attaching a visual verdict to numeric gates (face-MAD, centroids) — they are supporting evidence only.
- Stop conditions: a suspected melt that has not been frame-stepped — stop and step it; the schedule is the diagnosis.
- user-escalation: the user's eye is the verdict on any expression read; frame class stays construction/candidate until he rules.

## Outputs

- Artefacts: the finished peak segment (GIF and phone-playable MP4 from scripts/finish_gif.sh), built only from keyframe pixels — Bayer ordered-dissolve morphs and trembling holds on the shared grid and palette; before/after sheets extracted from the shipped artefact, sheeted against the previous version's same frames.
- Homes: the piece's own project directory; every version is preserved under a hash-named copy and never silently overwritten.
- Formats: deliverables render to temp names, are verified byte-stable, then atomically renamed, with hashes stated on delivery.
- Verification: frame-stepping at 0/2/4/8 on the shipped file, the on-palette invariant (every output pixel is a keyframe pixel), and the face metrics as supporting evidence; the user's eye carries the visual verdict.
- Failure output: the named melt schedule or failed invariant with its frame evidence — never a re-rolled segment presented as the cure.

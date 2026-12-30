# The melt law — mechanism, evidence, and the routes that do not work

Evidence of record: hatch
`~/workspace/solenne-maji-hypno-gif-20261222/RECORD.md` (v1 build)
and `RECORD-UPDATE.md` (the melt investigation, 2026-12-22). All
artefacts named below are preserved in that project directory;
segment hashes are in its records.

## The observation

The proof piece animated four phases with the project LTX route of
record (LTX-Video, diffusers, primo `~/img2video-smoke/.venv`,
torch 2.16.0+cu135; 512×768, 49 frames, 30 steps, 24 fps). Three
phases with near-canonical expressions (half-lidded eyes,
small/closed mouth) survived. The peak phase — ahegao: rolled
eyes, open mouth, tongue out — **melted under every attempt**:

| Segment | Seed | Prompt character | Result |
|---|---|---|---|
| seg3-peak | 44 | standard motion prompt | total melt — face dissolved by 1.0 s, colour bands by 1.9 s |
| seg3b-peak | 144 | "head stays still, subtle motion" | melts on the same schedule, and additionally normalizes the expression away (eyes close, mouth generic) |

## The frame-step evidence

Frame-stepping the preserved segments (frames 0/2/4/8):

- Frame 0 (the conditioning frame): pixel-perfect.
- Frame 2: still clean.
- **Frame 4 (0.17 s): catastrophically smeared** — the dominant
  hair colour bleeds across the whole face.
- Frame 8: total dissolution.
- 1.5–1.9 s: the frame is colour bands.

seg2 (building, near-canonical) shows the same failure in
miniature at its tail: a dark block mouth by 1.9 s — it was
trimmed to its first 30 frames in the shipped piece.

## The mechanism — three compounding causes

1. **Expression out-of-distribution.** The ahegao configuration
   is far outside LTX-Video's training distribution. The
   denoiser pulls each frame toward a canonical face; because
   generation is autoregressive in effect, the correction
   compounds frame over frame. Where it does not smear, it
   *normalizes*: the hires run (below) kept a coherent face but
   deleted the tongue and collapsed the mouth — the read the
   segment existed for was removed by the model's prior.
2. **Correspondence failure on the pixel texture.** The
   nearest-neighbour-upscaled pixel grid is high-frequency noise
   to the VAE/motion prior. The face offers no usable motion
   cues, so latent flow smears the dominant colour across it
   within ~4 frames.
3. **No anchor after frame 0.** Free-running I2V pins only the
   first frame. Per-frame error has nothing to correct against,
   so melt is a *when*, not an *if*, for this input class.

## What the melt is NOT

- **Not prompt-driven.** The explicitly low-motion prompt
  (seg3b) melted identically — and normalized besides.
- **Not resolution-driven.** Frame 2 at 512×768 is
  pixel-perfect; the VAE resolves the face fine. Resolution
  delays smearing (route 3 below) but the binding constraint
  is the expression prior.

## The routes tried — NOT ADAPTED, with their evidence

Motion metric throughout: face-MAD — mean absolute frame
difference over a face crop (y 30–230, x 120–400 of 512×768),
per frame. Reference: the accepted real-LTX segment seg1 scores
≈10.4 (first half) / 9.1 (second half).

### Route 1 — first/mid/last conditioning (LTXConditionPipeline): NOT ADAPTED

Runner built on primo (diffusers 0.41; two upstream
incompatibilities worked around in-script: `mu` never passed
for the dynamic-shifting scheduler, and custom `timesteps`
rejected by FlowMatchEulerDiscreteScheduler). Three brokered
runs, all rc=0:

- **cond-span** (kf2@0, kf3@24, kf4@48): **never reaches the
  peak** — frame 24, which should be the peak keyframe, shows
  only a flushed open-mouth smile. Source-level cause
  (diffusers `pipeline_ltx_condition.py`): a single-image
  condition at frame_index ≠ 0 is NOT written into the main
  latents; it becomes extra context tokens the transformer
  attends to — soft guidance, not a pin. Only frame 0 is
  hard-pinned.
- **cond-peakhold** (kf3@0, kf3@24, kf4@48): face holds all 49
  frames, zero melt — but face-MAD **1.32**, a near-still with
  micro-shimmer (whole-frame MAD 0.47 vs seg1's 19.2 per-4).
- **cond-sink** (kf3@0, kf3@16, kf4@36, kf4@48): the best LTX
  peak artefact — the expression holds frames 0–24, then a
  genuine sink lands on the release keyframe. Face-MAD
  1.32 / 2.27: real motion, ~5× subtler than the accepted
  segments', with the hold half pinned near-static.

Verdict: conditioning **cures the melt** (a banked finding) but
cannot deliver a *genuinely animated* peak — the motion it
permits is a fraction of the accepted segments'. NOT ADAPTED
as the peak route. **Retained use:** face-intact LTX holds
where near-static is acceptable; the runner
(`local_cond.py`) stays in the primo seat of record (primo
`~/.local/share/pax/solenne-hypno-gif-20261222/`).

### Route 2 — short-burst LTX: NOT ADAPTED

Falsified by preserved evidence, no new run needed: the
segment is already smeared at frame 4 and dissolved at
frame 8. The longest clean burst is ~3 frames — an order
short of a peak hold. Any burst long enough to read as a
peak contains melted frames.

### Route 3 — higher-resolution LTX + re-pixelation: NOT ADAPTED

Free I2V from the peak keyframe at 672×1024, low-motion
prompt. No colour-band dissolution — resolution does delay
smearing — but the model still normalizes the expression:
**the tongue is gone by ~frame 8**, the mouth collapses to a
dark oval then a small pursed mouth, colours wash out,
identity softens. Re-pixelation cannot restore what
generation removed. Confirms the binding constraint is the
expression prior, not resolution.

### Route 4 — deterministic code animation (D-1397): ADOPT

See `peak-authoring.md`. Face-MAD **14.95 / 10.95** — the
highest facial motion of any route trialled, above the
accepted LTX segments — because the dissolves animate the
expression itself. Every output pixel is a keyframe pixel;
melting is mathematically impossible.

### Route 5 — masked composite (LTX body + protected face): NOT ADAPTED

No clean substrate exists: the melt frames show the
dissolution is **whole-frame** (hair mass, shoulders and
background smear along with the face), so there is no intact
LTX footage to composite a protected face onto. Route 1
further shows the only LTX mode that protects the face also
removes its motion. A composite would reduce to route 4 for
the face plus a mask-boundary seam risk, for no gain.

# Production grammar — worked shapes

Companion to `media-animation-produce-anime`. Structures are the
transferable part; prompt wording is tuned to the local model in use.

## Shape A — action beat (spend-fluidity-then-hold)

1. 0.0–2.0 s — anticipation: hero drops into a wind-up stance, slow
   push-in, near-held (on threes feel), speed lines starting.
2. The strike (~0.5 s) — fast smear in-between, on ones, radial focus
   lines.
3. Impact — 2–3 frames of high-contrast inverted flash on the connect,
   then hold.
4. Settle — hold on the follow-through; a ~0.7 s reaction insert; slow
   zoom out.
Post: step the non-strike shots (§3 of the SKILL), keep the strike
fluid, insert the impact frame, layer SFX with the loudest hit on the
impact frame, drop a beat of ma just before the strike.
Likely failures: whole clip too smooth (step it); face drift between
shots (re-anchor, shorten); impact reads mushy (real impact frame +
hold); palette drift (rproject hex colours).

## Shape B — dialogue shot, retro-OVA register

Method: strong painted-background still with cel characters (flat-on-
painted contrast), then a slow parallax push + mouth flaps; cut to a
1 s reaction insert. This reproduces the hold-plus-camera-move
convention directly and is more controllable than full text→video.
Tag stack: cel-shaded slice-of-life, 90s OVA look, hand-painted
background, hard-edge cel shadow, chunky hair highlights, heavy line
weight, warm golden-hour rim light, muted limited palette (faded
mustard, smoky teal), film grain, slight gate weave. Negatives: clean
modern digital, 3d.
Finish: light grain + warm white point across the whole sequence;
gentle piano under forward dialogue; one beat of ma on a pause.
Failure mode: grain/aberration overdone → meme-VHS look. Dial back.

## Shape C — episodic consistency across a scene

1. Finalise the model sheet + palette. 2. Train a local character
LoRA/embedding on the sheet for cross-episode reuse, or keep the sheet
as the persistent multi-image reference. 3. Generate each shot
anchored to the sheet AND one style-anchor hero frame. 4. Chain tight
cuts last-frame → first-frame. 5. QC every shot against the sheet;
regenerate off-model shots. 6. Reuse the exact sheet/LoRA/palette next
episode.
Failure modes: drift over long single generations (shorten shots);
scene context silently altering the character (re-assert tags);
cross-episode palette drift (lock exact colours, reuse assets).

## Delivery shapes

- Vertical social: 9:16, 1080×1920, H.264/H.265, 24–30 fps container
  (cadence ≠ container rate), captions safe-area aware, hook in ~2 s.
- Horizontal streaming: 16:9, 1080p/4K, 24 fps container, stereo.
- Music video: cut to the beat grid; sakuga/impact beats on musical
  hits; typography respects the anime palette.

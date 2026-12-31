---
name: media-animation-produce-anime
description: >-
  Produce anime and stylised 2D animation as a craft discipline on
  project-local routes: the cel visual grammar (flat colour, hard-edged shadow,
  weighted line), limited animation and framerate modulation (on
  ones/twos/threes, enforced by frame stepping in post, not by prompt hope),
  sakuga/impact/smear vocabulary, prompting vocabulary for the look,
  model-sheet consistency workflow, anime shot grammar, and anime-specific QC.
  Generative output is candidate material only — what ships is frozen into a
  deterministic spec under game-authoring-author-animation. Generation is
  project-local only (wai stills, local LTX video on primo, rose-served local
  models); no hosted video or image API is a route. Use when a deliverable
  should read as anime (cel-shaded, limited-animation, sakuga), not photoreal,
  3D-CG or Western-cartoon. Trigger keywords: anime production, limited
  animation, on twos, on threes, sakuga, impact frame, cel look, framerate
  modulation, anime shot planning, model sheet consistency.
metadata:
  category: animation-production
compatibility: Requires the project generation stack on primo — wai txt2img and iris for stills, the local LTX image-to-video build and rose-served local models for motion and drafting, ffmpeg for assembly, and the project engines for fully controlled motion; no hosted generation API is a production route.
---

# Anime production grammar — the grammar is the skill

Anime is a set of production conventions from hand-drawn cel work under
tight schedules: flat colour, hard-edged shading, deliberately uneven
frame timing, and a shot grammar that spends motion where it matters and
freezes everywhere else. Generative tools reproduce the *surface* easily
and the *grammar* almost never by default. This skill is the grammar,
plus the project routes that execute it locally.

## 0. Lane and provenance

- `content_label = sfw`. SFW tree and repos only. NSFW scene production
  lives in the sibling `game-nsfw-animation-produce-anime-scenes`
  (NTRanch tree only).
- Adapted from calesthio/generative-media-skills
  `anime-animation-production` (MIT, © 2026 generative-media-skills
  contributors; intake 2026-12-23, hatch
  `~/workspace/anime-intake-batch2-20261223/RECORD.md` chapter 2). The
  source is provider-neutral craft knowledge and wires no API itself,
  but its worked examples assume hosted generative services. Per the
  user's rule of 2026-12-23 ("adjust these skills to use free /local
  models/apps in lieu of paid api"), every generative step below is
  bound to an project-local route of record (§1); hosted models named in
  the source survive only as history in the intake record, never as
  procedure. Craft substance is rewritten in project words; no source
  text is reproduced.

## 1. Routes of record (the only routes)

| Step | Route |
|------|-------|
| Keyframe / model-sheet stills | **wai** txt2img (origination); **iris** for face/eye unification |
| Motion candidates from stills | Local image→video stack on primo (**LTX**, torch build of record) |
| Fully controlled motion | Project engines (torogao / lumen) under the frozen-spec discipline — `game-authoring-author-animation` |
| Script, shot lists, prompt drafting | **rose**-served local models |
| Frame stepping, holds, assembly | Local ffmpeg / project tooling (deterministic) |

Refused: any hosted video/image generation API as a production step.
A candidate that exists only because a hosted service made it is not
project work product.

## 2. The cel surface (non-negotiables)

- **Flat colour, hard shadow.** One or two discrete shadow tones with a
  crisp boundary. Soft airbrushed shading on a character is a QC
  failure, not a style choice (unless the brief explicitly wants a
  painterly soft look, which is then a different production).
- **Weighted line.** Continuous outline, usually a brown-black or a
  colour hold rather than pure black; weight varies by era register
  (heavy for OVA register, thin/uniform for modern TV).
- **Chunky specular hair highlights** — geometric blocks, not sheen.
- **Flat characters on painted backgrounds.** The contrast is the look;
  hold it deliberately.

The Blender-side statement of the same law (with the value-census gate)
is `game-3d-blender-cel-shading`; the 2D drawn-character statement is
`game-2d-author-cel-character-animation`.

## 3. Limited animation and framerate modulation

Unique drawings per second against a 24 fps base: **on ones** 24,
**on twos** 12, **on threes** 8 (the TV-anime default), **on fours** 6.

- **Modulation is meaning.** Rate changes *within* a cut: a thrown
  weapon snaps on ones, a giant crawls on threes, an impact holds one
  drawing for several frames. Element-wise rates steer the eye.
- **Generative video defaults to on-ones-everywhere** — smooth,
  liquid, "AI-smooth", un-anime. Countermeasures, in order of
  reliability:
  1. **Step in post (the load-bearing technique).** Render at the
     model's native rate, then hold each drawing k frames
     (k=2 → on twos, k=3 → on threes). Proven mechanically in the
     intake: project driver censused 12 / 8 / 6 unique drawings per
     second with uniform holds for k = 2 / 3 / 4
     (`references/touch-map.md` cites the proof).
  2. Prompt for limited cadence ("animate on twos", "held frames",
     "stepped animation") — helps some models, never sufficient alone.
- **Spend fluidity.** Reserve true on-ones motion for one or two
  sakuga beats; everything around them stays limited so the beat lands.
- **Container ≠ cadence.** Encode stepped animation into a standard
  24/25/30 fps container; decimation happens at the drawing layer.

## 4. Effects and beat vocabulary

- **Sakuga** — the virtuoso burst; works only by contrast with limited
  surroundings.
- **Impact frame** — 1–3 frames of extreme (inverted / monochrome /
  abstract) drawing at the moment of contact, produced as an inserted
  still or hard cut, then a hold on the connect.
- **Smear frames** — deliberately distorted in-betweens that live a
  frame or two to sell speed.
- **Speed / focus lines** — graphic overlays for velocity and reaction
  emphasis; structural, not decoration.
- **Bank shots and held cels** — reused motion and long holds with a
  camera move or mouth flap; the economy workhorses, and easy to
  reproduce honestly (a strong still + a slow move).

## 5. Genre registers (style by demographic grammar)

| Register | Line / palette / feel | Tag stack core |
|----------|----------------------|----------------|
| Shonen | bold line, saturated high contrast, kinetic FX | cel-shaded, dynamic pose, bold outlines, speed lines, impact frame |
| Shojo | delicate line, pastel, emotive environment FX | soft pastel palette, delicate linework, large sparkling eyes, floral bokeh |
| Seinen | near-real proportions, muted palette, restrained expression | realistic proportions, muted desaturated palette, detailed shading |
| Josei | grounded elegance, naturalistic palette | naturalistic palette, refined realistic features |
| Slice-of-life | clean designs, detailed everyday backgrounds, warm light | soft natural lighting, detailed realistic background, gentle palette |
| Mecha | hard-surface detail, panel lines, metallic cel highlights | mechanical detail, hard-surface shading, panel lines |
| Chibi / SD | 2–3 heads, simplified features, comedy inserts | chibi, super deformed, simplified |
| Retro-90s OVA | a *stack*, not a word: heavy line, chunky highlights, hand-painted BG + film grain (reads 90s; VHS skews 80s), slight gate weave, warm white point, faded limited palette | cel paint, hard-edge cel shadow, film grain, faded mustard / smoky teal |

Never name a living studio or artist as the style target; reach the
feel through the register grammar (see §9).

## 6. Prompting vocabulary (four stacks, re-asserted per shot)

1. **Medium tag** — "cel-shaded" is the load-bearing word; add "flat
   colours, hard-edge shadows, clean lineart".
2. **Register tag** — from §5.
3. **Palette and light** — explicit colours; hair/eyes/costume in named
   or hex colours, identical in every prompt of a sequence.
4. **Line and shading specifics** — line weight, two-tone cel shadow,
   chunky hair highlights.
Negative direction where supported: photorealistic, 3d render, blurry
gradients, soft airbrush, lineless. Do not stack contradictory eras.
Prompt shape follows the local model in use: tag lists for booru-style
checkpoints, prose scene descriptions for large general models.

## 7. Consistency workflow (model sheet discipline)

1. **Model sheet first** — front / three-quarter / profile / back,
   neutral + one expressive face, full-body turnaround, in the final
   style. No sheet, no sequence.
2. **Small diverse anchor set** — 2–4 distinct angles/expressions beat
   5–6 redundant ones.
3. **Anchor every generation** to the sheet (image reference,
   first-frame conditioning, or a character LoRA/embedding for
   recurring work — trained and run locally).
4. **Style anchor** — one hero frame the whole sequence conditions
   toward.
5. **Chain tight cuts** — last good frame of shot N becomes the
   first-frame reference of shot N+1.
6. **Shorter shots over long generations** when identity matters;
   drift grows with clip length.
7. **Validate every shot against the sheet (§8); regenerate off-model
   shots — never fix identity in the edit.**

Drift traps: scene context ("in the rain", "at night") silently softens
edges and mutes colours — re-assert core tags per prompt; palette drift
across a batch is normal — colour-pick key frames in QC.

## 8. QC — anime-specific failure modes

- **On-model:** face (eye shape/spacing, catchlights), hair
  (silhouette, parting, highlight shape, *colour*), proportions,
  costume/insignia, hands and small props — against the sheet.
- **Line stability:** boiling / crawling / doubling outlines are the
  #1 AI-anime tell. Reject.
- **Cel integrity:** shadows hard-edged and flat; drift into airbrush
  gradient = reject (unless the brief is the soft look).
- **Palette consistency:** colour-pick key frames across the sequence.
- **AI-smooth test:** motion that feels liquid and on-ones everywhere
  fails the limited-animation feel — step it (§3) or re-plan.
- **Motion artefacts:** warping/melting mid-move, background pop,
  interpolation ghosting. Reject.
- **Continuity:** light direction, time of day, background, and an
  anime cut rhythm (holds + reactions + spent fluidity), not a
  continuous drifting clip.

## 9. Law that rides along

- **Original characters and generic register grammar** are the default.
  Protected franchise characters are never reproduced for public or
  commercial output; a named living-studio/artist style request gets
  the concern surfaced plus an original-design alternative in the same
  register.
- **Consent:** no real identifiable person is animated without consent,
  and never deceptively.
- **Disclosure/originality at publish:** destination platform rules are
  checked at publish time (volatile); human authorship — story, edit,
  direction — is part of the deliverable, not a garnish.
- **Freeze before ship:** accepted candidates are frozen into the
  project's deterministic spec formats and re-gated under
  `game-authoring-author-animation`. A generative clip is a candidate,
  never the shipped artefact.

## 10. Shot grammar and audio (summary)

- **Hold + camera move** — a still with a slow pan/zoom and a mouth
  flap carries dialogue and establishing beats; generate the still,
  move the camera.
- **Reaction inserts** — 0.5–1 s static beats (eyes widen, sweat drop,
  focus lines) carry emotion and pace.
- **Three-hit action beat** — anticipation pose (hold) → smear on ones
  → impact frame + hold.
- **Audio:** dialogue forward and intelligible first; exaggerated
  layered SFX with the loudest hit synced to the impact frame; music
  as a mood bed; **ma** — deliberate near-silence — planned, not
  accidental.

## Guardrails

- Preconditions: the model sheet exists and is gated before any sequence is generated (no sheet, no sequence), and every generative step is bound to a §1 project-local route.
- Forbidden: any hosted video or image generation API as a production step; fixing identity in the edit instead of regenerating an off-model shot; reproducing protected franchise characters for public or commercial output; animating a real identifiable person without consent.
- Stop conditions: a shot fails §8 QC (off-model, line boiling, cel drift, AI-smooth motion) — it is regenerated or re-planned, never patched over and shipped.
- user-escalation: a named living-studio or artist style request gets the concern surfaced plus an original-design alternative in the same register; publish-time disclosure and platform rules are checked at publish, with the user.

## Outputs

- Artefacts: the model sheet (front / three-quarter / profile / back, neutral plus one expressive face, full-body turnaround), the style anchor hero frame, per-shot candidates chained from the last good frame, and the assembled sequence with its audio plan (dialogue forward, SFX synced to impact frames, ma planned).
- Homes: the production's own project home in the SFW tree; accepted candidates are frozen into the project's deterministic spec formats and re-gated under game-authoring-author-animation before anything ships.
- Formats: the §3 framerate grammar (holds, stepped motion, spent fluidity on the beats that earn it) and the §2 cel surface — hard-edged flat shadows, stable line, consistent palette colour-picked across key frames.
- Verification: every shot is validated against the model sheet under §8 QC (on-model, line stability, cel integrity, palette, AI-smooth test, continuity); off-model shots are regenerated, never fixed in the edit.
- Failure output: the named QC failure class for the shot — a rejected candidate with its reason, never a drifted shot patched over and presented as accepted.

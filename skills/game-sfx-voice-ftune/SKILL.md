---
name: game-sfx-voice-ftune
description: >-
  Fine-tune a character's voice effects: shape her (or his)
  performed voice along the scene's emotion arc by writing a
  performance sheet (per-segment level targets and dynamic-range
  bands, crest placement, floor discipline), verifying the
  generation seat before any take (model snapshot present and
  hashed, runtime importable, output seat exists, pins recorded),
  running directed continuous takes on estate-local voice routes
  under the character's locked voice of record, and accepting or
  re-taking by measured per-second RMS against the sheet — never by
  ear alone and never by gain-riding. This is per-character effect
  tuning, not stem assembly: the sheet is the tuning target and the
  take is tuned until it measures on it. Trigger when a character's
  voice effects need tuning to a scene's emotion arc, when an arc
  measures flat, when staging continuous takes after a sound-design
  sheet, or when the request is vague — "she sounds bored", "the
  scene feels flat", "tune his voice".
compatibility: Requires a project-local voice seat verified per sitting — the character's locked voice of record on its project-local TTS route (Qwen3-TTS VoiceDesign, Kokoro, or Chatterbox), model snapshot present at its pinned revision and hash-checked, runtime importable, and a writable output seat; no hosted voice API route.
metadata:
  content_label: sfw
  category: game-voice
---

# Voice Effects — fine-tune the character's voice, don't assemble the arc

Provenance: authored 2026-12-19 under the Owner ruling of
2026-12-19 06:28 PT commissioning this lane's game version of the
estate's voice fine-tuning discipline. Every route named below is
estate-local; no hosted voice API is a load-bearing part of this
skill.

## 1. Plain-English version

Assembling a character's voice from catalogue stems — a line here,
a reaction there, levels matched in the mix — produces flat scenes:
the assembled arc has almost no dynamic range, its quiet floor sits
too hot, and nothing in it *can* swell, dip, or land. Flatness is
not a mixing miss; it is the absence of tuning. Nobody wrote the
target contour for the character's voice, so the voice never
performed it. This skill is the fine-tuning discipline: a sheet per
character, a verified seat, continuous takes, and acceptance by
measurement.

## 2. The arc model

The tuning target is the scene's **emotion arc**, broken into
segments by the owning scene. The standing five-stage shape (rename
the stages to the scene's own beats; the shape is what matters):

- **E0 settled** — the character at rest: baseline level, baseline
  pace. This stage sets the floor.
- **E1 stirring** — the first lift: interest, unease, amusement —
  the arc leaves baseline and does not return until E4.
- **E2 engaged** — full involvement: the argument, the chase, the
  confession underway. Sustained energy above steady.
- **E3 peak** — the crest: the shout, the laugh, the sob, the
  revelation. One named second carries the maximum.
- **E4 release** — the decay: aftermath, relief, exhaustion. Levels
  fall to the tail band and end there; they never cut.

Other arc shapes (a slow grief swell E0→E3 with no E2 plateau, a
comic double-peak) are written the same way: stages named from the
scene, each with its own band. What is not optional is the sheet
itself — no sheet, no takes.

## 3. The performance sheet (the tuning target)

Before any generation, the arc is written as a sheet of
**per-segment level targets** at 48 kHz mono, per-second RMS:

- **Floor discipline.** The quiet segments set the range. An arc
  whose floor is hot has no range left; quieter overall, louder at
  the surge — that inversion *is* the dynamic range. The sheet names
  the floor band from the character's E0 material before any other
  band is set.
- **Surge/crest bands.** The surge (E2–E3) mean sits at ≥ 5.0× the
  steady (E0–E1) mean; crest placement is named to the second, with
  crest/early ≥ 4×. A crest that lands early or late is a miss, not
  a variant.
- **Holes are defects.** No second below 0.004 inside a voiced
  segment; the tail decays to ≤ 0.02, never cuts to silence
  mid-phrase.
- **No gain-riding.** The sheet is met by performance (the take) and
  whole-take constant gain only. Riding gain segment-by-segment to
  fake the contour is the assembly failure this skill replaces —
  tuning adjusts the take's direction, never the fader.

## 4. Routes (estate-local; NO-SPEND binds)

- **Locked voice of record, local TTS** — the character's admitted
  voice rendered by the estate-local TTS route of record for that
  character (Qwen3-TTS VoiceDesign, Kokoro, and the Chatterbox path
  each serve the characters whose voices live there). Identity is
  locked: no substitute voice, no timbre processing to fake range —
  if the locked voice cannot hit the sheet's contour, that is a
  finding for the record, not a reason to change the instrument.
  Fine-tuning works on direction and take selection, never on the
  voice's identity.
- **Catalogue stems are ingredients, not the arc** — reaction lines,
  breaths, and efforts from the voice/SFX catalogue support the
  performed takes; they never substitute for them.
- **Never** a hosted voice API route or any new paid signup as a
  load-bearing leg.

## 5. Seat verification (before any take, every sitting)

A generation seat that is silently absent produces a sitting that
launches nothing and learns nothing. Verification is therefore a
step of this skill, not a hope:

1. Model snapshot present at its pinned revision, hash-checked.
2. Runtime importable in the env that will run (name the import).
3. Output seat exists and is writable by the lane.
4. Environment pins (model, snapshot, seed, sampling, env versions)
   written into the sitting's record *before* generation.

Any leg failing stops the sitting; the restore is its own act with
its own record (seat, runtime, download, model gate PASS, wedge
pre-flight, then one detached brokered job).

## 6. Takes and acceptance (the tuning loop)

- **Continuous takes** per the sheet — the performance is one pass
  per segment arc, not a stem collage. Seed discipline holds: the
  sitting's pinned seed and sampling, design brief verbatim.
- **Acceptance is measured**: per-second RMS of each take against
  the sheet's bands, segment by segment. PASS / MISS per segment,
  numbers in the record.
- **One re-take lever**: a missed contour earns at most one re-render
  with a strengthened direction delta; the seed stays. A second miss
  is a finding (voice/sheet mismatch), escalated — not a loop. The
  finding is per character: the tuned sheet records what the locked
  voice can and cannot reach.
- **The Owner's ear is the final gate.** Measurement admits a take
  to the verdict set; it does not pass it. Audio files only, always:
  nothing is played aloud on any device, ever.

## 7. Boundaries

- This skill owns only the fine-tune loop for character voice
  effects: sheet → verified seat → takes → measured acceptance.
  Voice lock and admission, scene authoring, and SFX catalogue
  governance live in their own skills.
- Synthetic per-character voices only; no real-person cloning, ever.
- Content stays inside the title's scope; this skill never
  widens it.

## Outputs

- Artefacts: the per-character performance sheet (per-segment level targets at 48 kHz mono, per-second RMS bands, floor and crest placement), the sitting's seat-verification record with environment pins, and the accepted continuous takes with per-segment PASS/MISS measurements.
- Homes: the sheet and sitting record in the character/title's record set; takes as audio files only — nothing is played aloud on any device, ever.
- Formats: per-second RMS numbers against the sheet's bands, segment by segment; the tuned sheet records what the locked voice can and cannot reach.
- Verification: measured acceptance only — per-segment RMS vs the sheet, PASS/MISS by number; measurement admits a take to the verdict set, it does not pass it.
- Failure output: a second consecutive miss recorded as a voice/sheet-mismatch finding for that character, escalated — never a gain-ridden fake of the contour, and never a substitute voice.

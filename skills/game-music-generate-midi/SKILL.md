---
name: game-music-generate-midi
description: "Generate MIDI files as chart-source music for the project's games: compose melodies, chord progressions, and rhythm patterns with proper music theory using the vendored, audited MIDI Generation bundle (MIT, tubone24 via mcprush). Use when creating or prototyping music for light-show (chart extraction), Strobe's D6 music layer (beat charts), or as design input to atelier S3 (Aria) — notation work, not rendered audio. Do NOT use for trailer-music selection (tabled) or for generating finished audio (that is ACE-Step/Aria's pass)."
compatibility: Requires Python run through uv with the vendored bundle's pinned requirements (midiutil 1.2.1) for the MIDI scripts, and, only for the optional WAV preview, a system fluidsynth and an A320U.sf2 SoundFont, neither of which is vendored.
metadata:
  domain: art-and-media
---

# MIDI Generation (project adaptation)

**Adapted and installed 2026-10-21**. Upstream
bundle vendored and audited before any execution; see
`PROVENANCE.md` in this folder for source, hash pin, and the audit
record.

## What this is

Symbolic music generation: note-level MIDI with GM instruments, built
on the vendored bundle in `vendor/midi-generation/` — 8 Python scripts
over the single pinned dependency `midiutil==1.2.1`, plus 7
music-theory references (chord progressions, counterpoint,
modes/scales, music theory, orchestration, rhythm patterns, voice
leading).

MIDI is **notation, not audio**. That is why it earns its place: a
`.mid` file is chart-source material. light-show is a music game whose
charts derive from note timing; Strobe's D6 music layer runs off beat
charts (pulses from the chart, strength from track intensity). This
skill complements atelier's Aria (ACE-Step renders audio); it never
competes with it.

## Project deviation — read first

The upstream SKILL.md orders: *"Use the provided Python scripts. Do
NOT write custom code."* **That rule is dropped in this adaptation.**
The vendored scripts are reference implementations and a working
starting point. Writing project code against `midi_types` or `midiutil`
directly is allowed and often cleaner, under the usual Tiger Style
discipline (explicit contracts, bounded work, tests where the output
feeds a game chart). Everything else in the upstream method stands:
consult the theory references, follow the dissonance rules (no
semitone clashes, bass on root/fifth, voices spread across octaves,
one track per MIDI channel).

## Workflow

1. **Frame the piece for its consumer.** Tempo (BPM), length in bars,
   mode/scale, and intensity arc first — a game chart needs a stated
   BPM and beat grid, not just a pleasant melody. For Strobe, note
   which D6 layer the chart feeds (music-layer baseline vs judgement
   accents).
2. **Compose** with the vendored scripts
   (`vendor/midi-generation/skills/generate_midi.py`, then
   `normalize_composition.py` / `refine_composition.py` as needed) or
   with project code per the deviation above. Run Python with `uv run`
   and the bundle's pinned `requirements.txt`; never install into the
   system interpreter.
3. **Deliver the `.mid` plus a chart note**: BPM, bar/beat count,
   track list with GM instruments, and where the intensity peaks sit.
   A MIDI file without its tempo map stated is not a finished
   deliverable for chart work.
4. **WAV preview is optional** (`convert_to_wav.py`): it needs a
   system `fluidsynth` and an A320U.sf2 SoundFont, neither vendored.
   Skip it unless a listener actually needs the preview; the `.mid`
   is the artifact.

## Tasks

The output is notation — no imagery, no adult content transits
anything — so one artifact serves any project's pass. Keep the
deliverables in each project's own tree as usual.
## Guardrails

- Preconditions: the piece is framed for its consumer first (tempo in BPM, length in bars, mode or scale, intensity arc, and which chart layer it feeds), and the vendored bundle's audit record in PROVENANCE.md stands as read.
- Forbidden: delivering finished audio from this skill (rendered audio is ACE-Step and Aria's pass); using it for trailer-music selection (tabled); installing into the system interpreter instead of running through uv with the pinned requirements; semitone clashes and the other dissonance-rule violations the theory references name.
- Stop conditions: a composition cannot state its tempo map, or a chart consumer cannot read the track layout - the piece stops at that defect with it named, rather than shipping a pleasant but unusable file.
- user-escalation acts: none by default; trailer-music selection stays tabled for the user and is never revived by this skill.
## Outputs

- Artefacts: the MIDI file (note-level, GM instruments, one track per MIDI channel) plus its chart note - BPM, bar and beat count, the track list with GM instruments, and where the intensity peaks sit.
- Homes: deliverables land in each project's own tree (the SFW pass for light-show, the NTRanch pass for Strobe), as the Passs section states.
- Formats: .mid as chart-source notation, never rendered audio; the optional WAV preview only where a listener actually needs it.
- Verification: the chart note's tempo map is stated and matches the file, and the composition follows the dissonance rules (no semitone clashes, bass on root or fifth, voices spread across octaves).
- Failure output: the missing piece named (no tempo map, unreadable track layout) - never a MIDI file delivered as finished without its chart note.

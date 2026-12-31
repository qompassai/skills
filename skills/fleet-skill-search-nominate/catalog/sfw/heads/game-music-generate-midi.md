---
name: game-music-generate-midi
description: "Generate MIDI files as chart-source music for the project's games: compose melodies, chord progressions, and rhythm patterns with proper music theory using the vendored, audited MIDI Generation bundle (MIT, tubone24 via mcprush). Use when creating or prototyping music for light-show (chart extraction), Strobe's D6 music layer (beat charts), or as design input to atelier S3 (Aria) — notation work, not rendered audio. Do NOT use for trailer-music selection (tabled) or for generating finished audio (that is ACE-Step/Aria's lane)."
metadata:
  content_label: sfw
---


# MIDI Generation (project adaptation)

**Adapted and installed 2026-10-21** (user ruling: "adapt all that
you've recommended" on the mcprush media-studio review). Upstream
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


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-music-generate-midi/SKILL.md (~914 est. tokens)

---
name: media-panel-video-produce
description: >-
  Turn a finished, flattened manga chapter (PNG/JPG/PDF/ZIP) into a
  narrated, captioned vertical panel video, locally and
  deterministically: intake detects panels, reading order, OCR text
  units, and speaker attribution into an editable panel-video/1 spec;
  a constrained director edits the spec through named reversible
  operations; narration is synthesised once per line+voice+settings
  and cached forever; a structure stage derives beat/cue sheets and
  trailer/recap variants; a local ffmpeg compiler renders the MP4
  from the spec with a byte-identical render plan. Use when the
  user wants a chapter trailer, narrated chapter cut, or recap from
  existing pages. Never regenerates panel art; not the LTX route.
metadata:
  category: animation-motion
compatibility: Requires primo, the project CV seat — python3 with OpenCV and Tesseract for intake, Kokoro locally (or the torori/Qwen command adapter) for narration, and ffmpeg/ffprobe for compile; hatch has neither OpenCV nor Tesseract, so intake runs on primo only.
---

# Panel Video — flattened chapter → spec → narrated MP4

Built 2026-12-27 as the M2W programme (user commission, from the
m2w census). Code and gates of record: hatch
`~/workspace/m2w-programme-20261227/` (`DESIGN.md` freezes the
format; `ACCOUNT.md` carries the gate evidence). The package is
`src/panel_video/` in that tree; run it as
`PYTHONPATH=src python3 -m panel_video.cli …`.

## The spine

One editable artefact, **`panel-video/1`** (canonical JSON, SHA-256
in `meta.spec_hash`): shots in reading order with panel boxes,
camera, transitions, effects, speaker-attributed text units,
captions, cues, and beats. Every stage reads or edits this file;
nothing is a hidden side channel. Fix output by editing the spec,
never by hand-editing media.

## Stages

1. **Intake (C1)** — `cli intake chapter.zip --out-dir work --cast cast.json`.
   Local OpenCV panel detection + Tesseract OCR (runs on primo, the
   project CV seat; hatch has neither). Geometry classifies
   dialogue/narration/caption/SFX; speaker attribution is
   evidence-tiered and stays `unknown` rather than guessed.
   Companion stage to `media-manga-produce-pages` (which authors
   pages spec-first; intake recovers the spec from flattened pages).
2. **Director (C3)** — `cli propose|apply|revert-op|revert-revision`.
   Plain-language requests become named, listed, reversible
   operations on the spec, with hash-chained history and full
   snapshots. No free-form mutation.
3. **Narration (C4)** — `cli narrate spec.json --out-dir takes --write-back spec-voiced.json`.
   Kokoro locally; torori/Qwen through the command adapter for
   admitted synthetic character voices (Aria discipline;
   ElevenLabs and real-person cloning are absent, not optional).
   Cache key = script line + language + voice + settings: a second
   run generates zero new audio. Captions derive from the approved
   script and measured take durations.
4. **Structure (C5)** — `cli structure spec.json --out-dir structure`.
   Sparse beat/cue sheet (emphasis only where the source does),
   deterministic procedural music/SFX WAVs, and trailer/recap
   variant specs produced through director operations (trailer =
   one question, cut before the payoff, end card).
5. **Compile (C2)** — `cli plan` then `cli compile … --out final.mp4`.
   A distinct deterministic route beside `media-img2video-produce`,
   NOT inside the LTX route: panels are crop/camera-transformed by
   local ffmpeg, never regenerated. The render plan is a pure
   function of the spec — twin runs byte-identical. Presets:
   vertical-1080x1920, vertical-720x1280, landscape-1920x1080.

## Rules

- Source panels are the creator's finished art: preserve, never
  redraw, never pass through a generative model.
- OCR is evidence, not truth: low-confidence units carry
  `needs_review`; the spec is the correction surface.
- No audio playback by agents; no sample is presented to the user
  from this pipeline — files and measured evidence only.
- ffprobe + hash evidence for every render, per
  `media-ffmpeg-apply-tiger-style`.

## Outputs

- Artefacts: the panel-video/1 spec (canonical JSON, SHA-256 in meta.spec_hash) after each stage; narration takes cached per line+voice+settings; the structure stage's beat/cue sheets and trailer/recap variant specs; the compiled MP4 at a named preset (vertical-1080x1920, vertical-720x1280, landscape-1920x1080) with its byte-identical render plan.
- Homes: the production's work directory named at intake (--out-dir and stage outputs); the spec is the single editable artefact — fixes land in the spec, never in rendered media.
- Formats: spec as canonical panel-video/1 JSON; audio as cached takes; video as MP4 rendered by local ffmpeg from the spec alone.
- Verification: ffprobe plus hash evidence for every render, twin-run byte-identity of the render plan, and a second narration run generating zero new audio as the cache proof.
- Failure output: the named stage failure with its spec state — low-confidence OCR units stay needs_review in the spec, never silently corrected or voiced as certain.
---
name: game-nsfw-mechanism-design-audio-mechanisms
description: >-
  Design guidance for the project's two studied audio mechanisms: RVQ audio
  tokenization (EnCodec mechanism — prefix-nested codebook grids as an
  project-internal analysis/census representation, spec shape audio-token/1)
  and localized audio watermarking (AudioSeal mechanism — a tiled 16-bit
  in-band provenance payload with per-sample detection, spec shape
  audio-mark/1). Use when designing torori storage/transmission for audio,
  planning a corpus audio census representation, deciding whether a token
  grid or a watermark belongs in a flow, or scoping a clean-room build of
  either mechanism. Companion to game-nsfw-library-operate-torori-catalogue (torori operations)
  and game-nsfw-voice-build-voice-pipeline (Aria voice admission); this skill is the
  mechanism/design layer, not an operating skill. Trigger keywords: EnCodec,
  RVQ, audio tokenizer, codebook grid, audio-token/1, AudioSeal, watermark,
  provenance marking, audio-mark/1, stem census representation.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ntranch
  content_label: nsfw
---


# Audio Mechanisms — RVQ token grids + localized watermarking (design layer)

Two mechanisms studied clean-room from the audiocraft lineage (link-review
RECORD §2, STUDY-ONLY for generation; studies of record:
`~/workspace/audiocraft-mechanisms-20261216/STUDY-encodec.md` and
`STUDY-audioseal.md`). Both are **BUILD-LATER**: the specs below are settled
enough to design against; neither mechanism is built, and no audiocraft
artefact is in any project tree.

## Standing fences (read first, every time)

1. **Weights are CC-BY-NC.** EnCodec and AudioSeal pretrained weights are
   never downloaded, loaded, or run — not for evaluation, not "just to
   check". Any project instance of either mechanism is a clean-room build
   trained on project-legal data. (The *code* is MIT and may be read as
   study material; mechanisms here are stated in the project's own words.)
2. **Generation is not on the table.** This skill covers tokenization as a
   *representation* and watermarking as *provenance*. MusicGen/AudioGen
   generation stays fenced (CC-BY-NC weights, D-145, ACE-Step incumbent).
3. **Audio Silence Rule** (from the torori skills) governs every flow
   designed here: files, hashes, metrics only; no playback path; ear
   verdicts are the user's acts.
4. **Canon is never lossy.** Locked references, admitted voices, and
   bit-exact DSP SFX are stored lossless. Token grids and watermarks are
   working/in-band layers around canon, never replacements for it.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-nsfw-mechanism-design-audio-mechanisms/SKILL.md (~1893 est. tokens)

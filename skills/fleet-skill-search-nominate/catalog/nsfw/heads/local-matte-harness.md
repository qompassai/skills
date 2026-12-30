---
name: game-nsfw-image-matte-harness
description: >-
  The project matting harness (matte, D-747) on primo: neural
  background removal (character stills/cel sources) under pinned,
  licence-cleared weights. Refusal discipline (banned weights refused
  by name at request layer; hosted/cloud sessions refused via same
  gate, no-egress rule); edge-mode ladder, colour decontamination as
  default; output-contract cures proven 2026-12-16: never take
  library's default cutout (premultiplies RGB against black);
  background colour estimated from SOURCE border ring, never a cutout;
  guarantee probability alpha (sigmoid on out-of-range arrays) before
  normalisation. A/B fixture protocol: hash-verified fixtures of
  record, coverage vs recorded numbers, semi-band definitions stated
  before any share compared. Use: matting stills, changing harness,
  judging models/rungs, reviewing outputs for edge defects. Trigger
  keywords: matte, matting, rembg, birefnet, background removal,
  cutout, premultiplied alpha, edge mode, decontaminate, cloud session
  refusal, A/B fixtures.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: rembg-followons-20261216
  content_label: nsfw
---


# Matte — the project matting harness (D-747)

Canonical harness: primo `~/.local/share/pax/matting/`
(`bin/matte` wrapper → `matte.py`, `model_pins.json`,
`MODELS.md`). Document of record: `MODELS.md` in the harness
home (hatch copy: `~/workspace/matting-ab-20261103/MODELS.md`).
This skill is the operating protocol; MODELS.md carries the
licence texts and pin table. Current harness: **matte/2**
(2026-12-16). Proof of record: hatch
`~/workspace/rembg-followons-20261216/RECORD.md` (sealed
`672551e0…`); A/B evidence: hatch
`~/workspace/matting-ab-20261103/` (AB-NOTES.md, stats.json).

**There must never be a bare `rembg` call in project work.**
Upstream rembg's default session is BRIA RMBG-2.0
(non-commercial weights, D-747 ban) — a naive invocation mattes
with banned weights without naming them. Always call `matte`.

## Pins, models, GPU

- Models of record, pin-enforced at run time from
  `model_pins.json` (SHA-256 mismatch = refusal):
  `birefnet-general` (MIT; the production model — user's A/B
  verdict D-788) and `isnet-anime` (Apache-2.0; retired as the
  cel option, kept as a control). Any other model name gets the
  allow-list error (exit 2).
- GPU is pinned **by UUID** in the wrapper (the 4070 Laptop).
  Never pin by index on primo: CUDA enumeration puts the A6000
  first, so an index pin silently runs on the wrong card — the
  first A/B pass did exactly this, was caught, discarded, and
  re-run. Verify the card from the session's allocation, not
  from the pin you intended.
- Every output PNG carries provenance text chunks
  (`matting:model`, `matting:weights_sha256`,
  `matting:source_sha256`, `matting:edge_mode`,
  `matting:edge_background_rgb`, …) plus a `.provenance.json`
  sidecar. An unstamped matte is not an project matte.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-nsfw-image-matte-harness/SKILL.md (~2153 est. tokens)

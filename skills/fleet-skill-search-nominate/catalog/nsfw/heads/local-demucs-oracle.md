---
name: game-nsfw-music-run-demucs-oracle
description: >-
  Run Demucs (adefossez/demucs, MIT) as an oracle in its isolated
  primo seat for music source separation: four-stem separation
  (drums / bass / other / vocals) of project and extracted game
  audio under a fixed deterministic harness, with the pretrained
  weights gated by model_gate before any load. Use for vocal
  isolation ahead of viseme / lip-sync source prep, BGM/vocal
  splits for trailer stem work, accompaniment extraction, and
  per-stem census of extracted corpus audio. Trigger keywords:
  demucs, source separation, stem separation, vocal isolation,
  two-stems, htdemucs, separate this track, stem census.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: ntranch
  content_label: nsfw
---


# Demucs oracle — source separation in the primo seat

Demucs is a **third-party oracle** (MIT, `adefossez/demucs`),
run under the project's third-party spike allowance inside
authorised work. It is never adopted into project trees, never
trained here, and its outputs are analysis artefacts — files
plus metrics, never shipped audio in themselves. The project
route for anything product-shaped is a clean-room mechanism
built on what this seat measures (see the mechanism notes).

Why this shape: training a competitive separator is
programme-sized with no project dataset advantage; the reusable
project value is (1) the separations themselves as RE/finishing
inputs and (2) the deterministic inference harness below, which
is the pattern for wrapping any stochastic-adjacent model into
a reproducible tool.

## The seat

- Primo `~/.local/share/pax/demucs-rung-20261216/` — venv
  (uv, Python 3.12.16), **`demucs==4.1.0`** pinned,
  torch 2.15.0+cu132; exact set frozen in the seat's
  `requirements.lock.txt`. Scripts in the seat's `scripts/`
  (`demucs_harness.py`, `make_control.py`, `score_control.py`;
  copies of record in hatch
  `~/workspace/demucs-rung-20261216/`).
- Proof record: hatch
  `~/workspace/demucs-rung-20261216/RECORD.md`.
- GPU: on primo, **torch `cuda:0` is the RTX A6000**
  (nvidia-smi shows it at index 1 — torch enumeration is the
  opposite of nvidia-smi's; verify with a torch probe, never
  assume). CPU is the determinism surface (below).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-nsfw-music-run-demucs-oracle/SKILL.md (~2004 est. tokens)

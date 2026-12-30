---
name: models-lora-extract
description: >-
  Extract a small LoRA from a trained LoRA stack member: for each MLP module,
  keep the smallest rank (floor 4, cap 8) whose cumulative
  squared-singular-value energy reaches the threshold (0.995 of record), and
  drop every attention module entirely — the TenStrip MLP-energy method,
  project-side, measured on the project's MiniMax-H3 LoRAs (1,956 MB → 44.8 MB;
  2,386 MB → 86.0 MB). Use when a pipeline wants a LoRA's MLP-borne
  character/motion seasoning without its attention behaviour, at a fraction of
  the size, and accepts the measured fidelity cost — or when asked to shrink,
  downrank, or make a LoRA stackable. Verification: three-arm render (base /
  original stack / extracted stack), frame metrics as diagnostics, user's eye
  as gate: effect-retention correlation (Pearson 0.528 of record) never
  carries the usability verdict. Trigger keywords: MLP energy LoRA, extract a
  small LoRA from a full stack, energy downrank, resize_lora energy mode,
  attention-free LoRA patch, LoRA stackability.
metadata:
  origin_lane: mlp-energy-lora-study-20261214
  content_label: nsfw
---


# MLP-Energy LoRA Extraction

One job: turn a big trained LoRA into a small, attention-free patch
that keeps the LoRA's MLP-borne character — and prove, by render,
what the extraction kept and what it cost.

Banked 2026-12-14 under the user's ruling ("bank it as a reusable
extraction skill") from the method study of record:
`~/workspace/mlp-energy-lora-study-20261214/` (`STUDY.md`, including
the user's eye verdict appended 2026-12-14). The method is
TenStrip's, described on their MMH3 Sulphur3Eros model card and
cross-checked against kohya-ss/sd-scripts `networks/resize_lora.py`
(`index_sv_fro` / `rank_resize`); TenStrip's own weights were not
downloaded or used (their card states no licence). All study
artefacts are project-held and were `model_gate.py` PASS before load.

## References index

Load this body first; open references on demand.

- `references/measured-results.md` — the study's full measured
  record: the regime (base, LoRAs, multipliers, render settings),
  the extraction table (sizes, capture, energy retained), the
  weight-space interference check, and the three-arm render metrics.
- `references/limits-and-verdict.md` — where the extraction loses
  (the unreachable 0.995 threshold at rank 8, the 49–57% total-energy
  retention, name-based category risk), the regime where the
  stackability benefit was NOT demonstrated numerically, what the
  extracts are already good for, and the user's eye verdict
  ("this works", 2026-12-14) as the usability ruling of record.
- `references/sample-reports/` — the study's own JSON reports,
  verbatim: `extract_turbo4.json` and `extract_s3cal.json`
  (per-module ranks and capture from `extract_energy.py`),
  `pair_orig.json` (the pair interference report).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/models-lora-extract/SKILL.md (~2770 est. tokens)
- references/limits-and-verdict.md — 4030 bytes
- references/measured-results.md — 4913 bytes
- references/sample-reports/extract_s3cal.json — 47670 bytes
- references/sample-reports/extract_turbo4.json — 48890 bytes
- references/sample-reports/pair_orig.json — 379 bytes
- scripts/extract_energy.py — 5944 bytes
- scripts/frame_metrics.py — 3182 bytes
- scripts/pair_analysis.py — 3530 bytes
- scripts/render.sh — 1813 bytes
- skill.yaml — 598 bytes

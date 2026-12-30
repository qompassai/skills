---
name: sam3rs-segmentation-operate
description: >-
  sam3rs, the project's SAM 3 segmentation rung (Rust seat over the
  pinned model weights) — RETIRED from primo /opt on 2026-12-16 and
  published whole to Hugging Face (qompass/sam3rs). This skill is
  the revival path: fetch the seat + weights from HF, verify
  against the repo's MANIFEST.sha256, reinstall, and run under the
  primo CUDA device law (PCI_BUS_ID order, verify the device BY
  NAME), with the self-check of record (planted-disc IoU 0.9882).
  Use when a lane needs segmentation masks from sam3rs, revives
  the seat, runs its self-check, or cites its verified surface.
  Trigger keywords: sam3rs, SAM 3, seat, selfcheck, IoU,
  segment-text, CUDA_DEVICE_ORDER, revival.
metadata:
  origin_lane: qompassai
  content_label: sfw
---


# sam3rs — SAM 3 seat (RETIRED locally; HF is the home of record)

## State of record — 2026-12-16

- The primo seat at `/opt/sam3rs` was **retired 2026-12-16**
  (user ruling: upload to Hugging Face, then remove the local).
  The seat's contents were removed; the empty `/opt/sam3rs`
  directory shell remains pending an user `sudo rmdir` (the
  directory is read-only and `/opt` is root-owned).
- **Home of record: https://huggingface.co/qompass/sam3rs**
  (public, qompass org). The complete tree — 293 files,
  3,751,709,055 B — is published there: `weights/` (safetensors
  + vocab + merges + the SAM License text at
  `weights/LICENSE-SAM.txt`), `seat/` (examples, harness, proof,
  selfcheck, assets, logs, specs incl. the agent card, bin),
  repo card `README.md`, `LICENSE-APACHE-2.0.txt`, and
  `MANIFEST.sha256`. Final batch commit:
  `6bdefe227f81027a6b9b431920e54564f6342811`. Read-back verified
  2026-12-16: all 293 names present, weights size
  3,439,938,512 B and sha256 `6d06f0a5…` matching the manifest,
  all LFS hashes and sampled file hashes verified.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/sam3rs-segmentation-operate/SKILL.md (~812 est. tokens)

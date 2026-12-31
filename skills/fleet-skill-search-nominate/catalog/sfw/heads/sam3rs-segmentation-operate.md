---
name: sam3rs-segmentation-operate
description: >-
  sam3rs, the project's SAM 3 segmentation rung (Rust seat over the
  pinned model weights) — RETIRED from primo /opt on 2026-12-16,
  published whole to Hugging Face (qompass/sam3rs), and REVIVED
  2026-12-18 to the XDG data home primo ~/.local/share/sam3rs with
  the CWD-relative model-path defect cured at source. Run it from
  any working directory under the primo CUDA device law
  (PCI_BUS_ID order, verify the device BY NAME), with the
  self-check of record (planted-disc IoU 0.9882, reproduced
  bit-exact at revival).
  Use when a lane needs segmentation masks from sam3rs, revives
  the seat, runs its self-check, or cites its verified surface.
  Trigger keywords: sam3rs, SAM 3, seat, selfcheck, IoU,
  segment-text, CUDA_DEVICE_ORDER, revival.
metadata:
  origin_lane: qompassai
  content_label: sfw
---


# sam3rs — SAM 3 seat (REVIVED 2026-12-18; XDG home primo ~/.local/share/sam3rs)

## State of record — 2026-12-18 (revival)

- **REVIVED 2026-12-18** (user clearance 10:58 PT "process the
  sam3rs content anyway"; record hatch
  `~/workspace/sam3rs-revival-20261218/RECORD.md`). Home: primo
  `~/.local/share/sam3rs/` — `repo/` (upstream avencera/sam3rs
  @ `0ff21ce` + project examples seat.rs/trial_probe.rs),
  `models/sam3/` (weights, sha256 `6d06f0a5…`, model-gate PASS
  VERIFIED at revival), `bin/seat` (cured build, sha256
  `6d8a6422…`), harness/assets/proof/selfcheck of record.
- **XDG path cure at source:** `--model` in seat.rs and
  trial_probe.rs is now optional; resolution is explicit --model
  > $SAM3RS_MODEL_DIR > $XDG_DATA_HOME/sam3rs/models/sam3
  (fallback ~/.local/share/sam3rs/models/sam3). The binary no
  longer depends on the caller's working directory; the fleet
  probe UNREACHABLE mechanism is cured. Acceptance: the full
  self-check ran from /tmp with no --model and reproduced the
  record bit-exact (disc IoU 0.9881607841889183, mask 31,053 px,
  score 0.6717745661735535; hair 0.9401, skirt 0.9683, hand
  0.8954/0.8899; A6000 = ordinal 1 under PCI_BUS_ID, encode
  78.39 ms vs 373.01 ms on the 4070).
- The empty `/opt/sam3rs` shell no longer stands: the
  between-games pass census of 2026-12-23 found `/opt/sam3rs`
  ABSENT on primo (no such directory). The `sudo rmdir` user
  act this section previously carried is discharged by events;
  no rmdir remains outstanding. (This sentence replaces the
  earlier "shell still stands" claim in place, 2026-12-23.)
  The revived seat does not depend on it.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/sam3rs-segmentation-operate/SKILL.md (~1310 est. tokens)

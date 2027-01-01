---
name: sam3rs-segmentation-operate
description: >-
  sam3rs, the project's SAM 3 segmentation rung (Rust seat over the
  pinned model weights) — RETIRED from the workstation /opt on 2026-12-16,
  published whole to Hugging Face (qompass/sam3rs), and REVIVED
  2026-12-18 to the XDG data home the workstation ~/.local/share/sam3rs with
  the CWD-relative model-path defect cured at source. Run it from
  any working directory under the the workstation CUDA device law
  (PCI_BUS_ID order, verify the device BY NAME), with the
  self-check  (planted-disc IoU 0.9882, reproduced
  bit-exact at revival).
  Use when a task needs segmentation masks from sam3rs, revives
  the seat, runs its self-check, or cites its verified surface.
  Trigger keywords: sam3rs, SAM 3, seat, selfcheck, IoU,
  segment-text, CUDA_DEVICE_ORDER, revival.
compatibility: Requires the revived sam3rs seat on primo under the XDG data home (~/.local/share/sam3rs) with the SAM 3 weights in its model store and a primo GPU under the skill's device law; segmentation is run only from that seat, never from a laptop-side copy.
metadata:
  domain: art-and-media
  content_label: privileged-ops
---

# sam3rs — SAM 3 seat (REVIVED 2026-12-18; XDG home the workstation ~/.local/share/sam3rs)

## State  — 2026-12-18 (revival)

- **REVIVED 2026-12-18** (user clearance 10:58 PT "process the
  sam3rs content anyway"; record the authoring machine
  `records/`). Home: the workstation
  `~/.local/share/sam3rs/` — `repo/` (upstream avencera/sam3rs
  @ `0ff21ce` + project examples seat.rs/trial_probe.rs),
  `models/sam3/` (weights, sha256 `6d06f0a5…`, model-gate PASS
  VERIFIED at revival), `bin/seat` (cured build, sha256
  `6d8a6422…`), harness/assets/proof/selfcheck .
- **XDG path cure at source:** `--model` in seat.rs and
  trial_probe.rs is now optional; resolution is explicit --model
  > $SAM3RS_MODEL_DIR > $XDG_DATA_HOME/sam3rs/models/sam3
  (fallback ~/.local/share/sam3rs/models/sam3). The binary no
  longer depends on the caller's working directory; the collection
  probe UNREACHABLE mechanism is cured. Acceptance: the full
  self-check ran from /tmp with no --model and reproduced the
  record bit-exact (disc IoU 0.9881607841889183, mask 31,053 px,
  score 0.6717745661735535; hair 0.9401, skirt 0.9683, hand
  0.8954/0.8899; A6000 = ordinal 1 under PCI_BUS_ID, encode
  78.39 ms vs 373.01 ms on the 4070).
- The empty `/opt/sam3rs` shell has since been removed. The
  revived seat does not depend on it.

## State  — 2026-12-16 (retirement, superseded above)

- The the workstation seat at `/opt/sam3rs` was **retired 2026-12-16**.
  The seat's contents were removed; the empty `/opt/sam3rs`
  directory shell has since been removed as well.
- **Home : https://huggingface.co/qompass/sam3rs**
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

## Revival

1. Download the repo tree from HF (weights are Meta SAM 3 under
   the SAM License — §1(b)(i): the licence text must accompany
   any redistribution; it ships in the repo at
   `weights/LICENSE-SAM.txt`).
2. Verify every file against the repo's `MANIFEST.sha256`
   before first load; run the project model gates
   (gguf-radar / model_gate) per standing intake discipline.
3. Reinstall as a directory install at `/opt/sam3rs` (user act
   — `/opt` is root-owned). Seat binary: `bin/seat` in the repo
   tree (crate sam3rs 0.4.0, upstream SAM 3 source at `0ff21ce`,
   Apache-2.0). Weights : `weights/model.safetensors`,
   sha256 `6d06f0a5…`.

## Surface (of the revived seat)

`seat run|selfcheck|segment-text`, flags `--model`,
`--device`, `--precision`. Self-check :
planted-disc IoU **0.9881607841889183**, reproduced
bit-identical from the /opt seat on 2026-12-08 (T-SAM3RS
trial); the part-segmentation case matched exactly.

## Device law (the workstation)

Always run with `CUDA_DEVICE_ORDER=PCI_BUS_ID` and
verify the device BY NAME in the run output: under PCI
order, ordinal 0 is the RTX 4070 Laptop and ordinal 1
is the RTX A6000. The A6000 is the seat's working card.
Hardware bounds from the adoption record: RTX 2080 is
blocked hard (PTX floor compute_80); RTX 4090 works by
spec; Jetson targets need JetPack 7.2 + an ARM64 build
(unverified).

## Guardrails

- Preconditions: the revived seat's state of record is read first (the 2026-12-18 revival supersedes the retirement record), and the weights are confirmed present in the seat's model store before a run is promised.
- Forbidden: running segmentation from any copy other than the primo seat of record; treating the retired 2026-12-16 state as current; claiming a mask correct on the tool's say-so without the run's own verification.
- Stop conditions: the seat binary, weights, or GPU are absent or disagree with the state of record — the run is reported as not run, with the missing leg named.
- user-escalation: reviving, retiring, or relocating the seat is the user's ruling; this skill operates the seat as it stands.

## Outputs

- Artefacts: segmentation masks and overlays for the inputs the run was given, produced by the revived primo seat.
- Homes: outputs land in the commissioning task's named home; the seat's own tree holds only the tool and its weights.
- Formats: the seat's mask/overlay files are the contract — downstream consumers read the files, not a prose description of them.
- Verification: each output is checked against its input (dimensions match, mask non-empty where an object was named, overlay renders) before it is reported.
- Failure output: the failed leg named (seat, weights, device, or input) with the run's own error — never a mask reported from a run that did not complete.
